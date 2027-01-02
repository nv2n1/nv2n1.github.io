---
title: "constant::defer(3)"
name: "constant-defer"
section: "3"
letter: "c"
url: "/docs/linux/man/3-constant-defer/"
description: "constant::defer – constant subs with deferred value calculation"
---

<p>constant::defer -- constant subs with deferred value calculation</p> <h2>SYNOPSIS</h2>
<pre><code> use constant::defer FOO =&gt; sub { return $some + $thing; },
                     BAR =&gt; sub { return $an * $other; };
 use constant::defer MYOBJ =&gt; sub { require My::Class;
                                    return My::Class-&gt;new_thing; }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;constant::defer&quot; creates a subroutine which on the first call runs given code to calculate its value, and on any subsequent calls just returns that value, like a constant. The value code is discarded once run, allowing it to be garbage collected.</p>
<p>Deferring a calculation is good if it might take a lot of work or produce a big result but is only needed sometimes or only well into a program run. If it's never needed then the value code never runs.</p>
<p>A deferred constant is generally not inlined or folded (see &quot;Constant Folding&quot; in perlop) since it's not a single scalar value. In the current implementation a deferred constant becomes a plain constant after the first use, so may inline etc in code compiled after that (see &quot;IMPLEMENTATION&quot; below).</p>
<p>See <i>examples/simple.pl</i> in the constant-defer source code for a complete sample program.</p> <h3>Uses</h3>
<p>Here are some typical uses.</p>
<ul> <li>A big value or slow calculation only sometimes needed,  <pre>    use constant::defer SLOWVALUE =&gt; sub {
                          long calculation ...;
                          return $result;
                        };
    if ($option) {
      print &quot;s=&quot;, SLOWVALUE, &quot;\n&quot;;
    }
    </pre> </li> <li>A shared object instance created when needed then re-used,  <pre>    use constant::defer FORMATTER =&gt;
          sub { return My::Formatter-&gt;new };
    if ($something) {
      FORMATTER()-&gt;format ...
    }
    </pre> </li> <li>The value code might load requisite modules too, again deferring that until actually needed,  <pre>    use constant::defer big =&gt; sub {
      require Some::Big::Module;
      return Some::Big::Module-&gt;create_something(...);
    };
    </pre> </li> <li>Once-only setup code can be created with no return value. The code is garbage collected after the first run and becomes a do-nothing. Remember to have an empty or &quot;undef&quot; return value so as not to keep the last expression result alive forever.  <pre>    use constant::defer MY_INIT =&gt; sub {
      many lines of setup code ...;
      return;
    };
    sub new {
      MY_INIT();
      ...
    }
    </pre> </li>
</ul> <h2>IMPORTS</h2>
<p>There are no functions as such, everything works through the &quot;use&quot; import.</p>
<dl> 
<dt>&quot;use constant::defer NAME1=&gt;SUB1, NAME2=&gt;SUB2, ...;&quot;</dt> 
<dd>The parameters are name/subroutine pairs. For each one a sub called &quot;NAME&quot; is created, running the given &quot;SUB&quot; the first time its value is needed. <p>&quot;NAME&quot; defaults to the caller's package, or a fully qualified name can be given. Remember that bareword stringizing of &quot;=&gt;&quot; doesn't act on a fully qualified name, so add quotes in that case.</p>  <pre>    use constant::defer 'Other::Package::BAR' =&gt; sub { ... };
    </pre> <p>For compatibility with the &quot;constant&quot; module a hash of name/sub arguments is accepted too. But &quot;constant::defer&quot; doesn't need this style since there's only ever one thing (a sub) following each name.</p>  <pre>    use constant::defer { FOO =&gt; sub { ... },
                          BAR =&gt; sub { ... } };
    # works without the hashref too
    use constant::defer FOO =&gt; sub { ... },
                        BAR =&gt; sub { ... };
    </pre> </dd>
</dl> <h2>MULTIPLE VALUES</h2>
<p>The value sub can return multiple values to make an array style constant sub.</p>

<pre>    use constant::defer NUMS =&gt; sub { return ('one', 'two') };
    foreach (NUMS) {
       print $_,&quot;\n&quot;;
    }
</pre>
<p>The value sub is always run in array context, for consistency, irrespective how the constant is used. The return from the new constant sub is an array style</p>

<pre>    sub () { return @result }
</pre>
<p>If the value sub was a list-style return like &quot;NUMS&quot; shown above, then this array-style return is slightly different. In scalar context a list return means the last value (like a comma operator), but an array return in scalar context means the number of elements. A multi-value constant won't normally be used in scalar context, so the difference shouldn't arise. The array style is easier for &quot;constant::defer&quot; to implement and is the same as the plain &quot;constant&quot; module does.</p> <h2>ARGUMENTS</h2>
<p>If the constant is called with arguments then they're passed on to the value sub. This can be good for constants used as object or class methods. Passing anything to plain constants would be unusual.</p>
<p>A cute use for a class method style is to make a &quot;singleton&quot; instance of the class. See <i>examples/instance.pl</i> in the constant-defer source code for a complete program.</p>

<pre>    package My::Class;
    use constant::defer INSTANCE =&gt; sub { my ($class) = @_;
                                          return $class-&gt;new };
    package main;
    $obj = My::Class-&gt;INSTANCE;
</pre>
<p>Some care might be needed if letting a subclass object become the parent &quot;INSTANCE&quot;, though if a program only ever used the subclass then that might in fact be desirable.</p>
<p>Subs created by &quot;constant::defer&quot; always have prototype &quot;()&quot;, ensuring they always parse the same way. The prototype has no effect when called as a method like above, but if you want to make a plain call with arguments then use &quot;&amp;&quot; to bypass the prototype (see perlsub).</p>

<pre>    &amp;MYCONST ('Some value');
</pre> <h2>IMPLEMENTATION</h2>
<p>Currently &quot;constant::defer&quot; creates a sub under the requested name and when called it replaces that with a new constant sub the same as &quot;use constant&quot; would make. This is compact and means that later loaded code might be able to inline it.</p>
<p>It's fine to keep a reference to the initial sub and in fact that happens quite normally if importing into another module (with the usual &quot;Exporter&quot;), or an explicit &quot;\&amp;foo&quot;, or a &quot;$package-&gt;can('foo')&quot;. The initial sub changes itself to jump to the new constant, it doesn't re-run the value code.</p>
<p>The jump is currently done by a &quot;goto&quot; to the new coderef, so it's a touch slower than the new constant sub directly. A spot of XS would no doubt make the difference negligible, perhaps to the point where there'd be no need for a new sub, just have the initial transform itself. If the new form looked enough like a plain constant it might inline in later loaded code.</p>
<p>For reference, &quot;Package::Constants&quot; (as of its version 0.06) considers &quot;constant::defer&quot; subrs as constants, both before and after the first call which runs the value code. &quot;Package::Constants&quot; just looks for prototype &quot;sub foo () { }&quot; functions, so any such subr rates as a constant.</p> <h2>OTHER WAYS TO DO IT</h2>
<p>There's many ways to do &quot;deferred&quot; or &quot;lazy&quot; calculations.</p>
<ul> <li>&quot;Memoize&quot; makes a function repeat its return. Results are cached against the arguments, so it keeps the original code, whereas &quot;constant::defer&quot; discards after the first run.</li> <li>&quot;Class::Singleton&quot; and its friends make a create-once &quot;My::Class-&gt;instance&quot; method. &quot;constant::defer&quot; can go close with the fakery shown under &quot;ARGUMENTS&quot; above, though without a &quot;has_instance()&quot; to query.</li> <li>&quot;Sub::Become&quot; offers some syntactic sugar for redefining the running subroutine, including to a constant.</li> <li>&quot;Sub::SingletonBuilder&quot; can create an instance function for a class. It's designed for objects and so doesn't allow 0 or &quot;undef&quot; as the return value.</li> <li>&quot;Sub::StopCalls&quot; mangles the code in its caller to put a value as a constant there. The effect is to run a function just once at each caller location, replacing it with the return value, though the function can also choose to constant-ize only sometimes, based on circumstances, arguments, etc.</li> <li>A $foo scalar variable can be rigged up to run code on its first access. &quot;Data::Lazy&quot; uses a &quot;tie&quot;. &quot;Scalar::Defer&quot; and &quot;Scalar::Lazy&quot; use &quot;overload&quot; on an object. &quot;Data::Thunk&quot; optimizes out the object from &quot;Scalar::Defer&quot; after the first run. &quot;Variable::Lazy&quot; uses XS magic (removed after the first fetch) and some parsing for syntactic sugar. <p>The advantage of a variable is that it interpolates in strings. The disadvantages are it won't inline in later loaded code; bad XS code might bypass the magic; and package variables aren't very friendly when subclassing.</p> </li> <li>&quot;Object::Lazy&quot; and &quot;Object::Trampoline&quot; rig up an object wrapper to load and create an actual object only when a method is called, dispatching to it and replacing the caller's $_[0]. The advantage is you can pass the wrapper object around, etc, deferring creation to an even later time than a sub or scalar can.</li> <li>&quot;Object::Realize::Later&quot;, &quot;Class::LazyObject&quot; and &quot;Class::LazyFactory&quot; help make a defer class which transforms lazy stub objects to real ones when a method call is made. A separate defer class is required for each real class.</li> <li>&quot;once.pm&quot; sets up a run-once code block, but with no particular return value and not discarding the code after run.</li> <li>&quot;Class::LazyLoad&quot; and &quot;deferred.pm&quot; load code on a class method call such as object creation. They're mainly to defer module loading rather than calculation of a particular value.</li> <li>&quot;Tie::LazyList&quot; and &quot;Tie::Array::Lazy&quot; makes array elements calculated on-demand from a generator function. &quot;Hash::Lazy&quot; does a similar thing for hashes. &quot;Tie::LazyFunction&quot; hides a function behind a scalar; its laziness is in the arguments which are not evaluated until used.</li>
</ul> <h2>SEE ALSO</h2>
<p>constant, perlsub, constant::lexical</p>
<p>Memoize, Attribute::Memoize, Memoize::Attrs, Class::Singleton, Data::Lazy, Scalar::Defer, Scalar::Lazy, Data::Thunk, Variable::Lazy, Sub::Become, Sub::SingletonBuilder, Sub::StopCalls, Object::Lazy, Object::Trampoline, Object::Realize::Later, once, Class::LazyLoad, deferred</p> <h2>HOME PAGE</h2>
<p>http://user42.tuxfamily.org/constant-defer/index.html</p> <h2>COPYRIGHT</h2>
<p>Copyright 2009, 2010, 2011, 2012, 2015 Kevin Ryde</p>
<p>constant-defer is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>constant-defer is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with constant-defer. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>

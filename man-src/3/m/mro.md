---
title: "mro(3)"
name: "mro"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mro/"
description: "mro – Method Resolution Order"
---

<p>mro – Method Resolution Order</p> <h2>SYNOPSIS</h2>
<pre><code>  use mro; # enables next::method and friends globally
  use mro 'dfs'; # enable DFS MRO for this class (Perl default)
  use mro 'c3'; # enable C3 MRO for this class</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;mro&quot; namespace provides several utilities for dealing with method resolution order and method caching in general.</p>
<p>These interfaces are only available in Perl 5.9.5 and higher. See MRO::Compat on CPAN for a mostly forwards compatible implementation for older Perls.</p> <h2>OVERVIEW</h2>
<p>It's possible to change the MRO of a given class either by using &quot;use mro&quot; as shown in the synopsis, or by using the &quot;mro::set_mro&quot; function below.</p>
<p>The special methods &quot;next::method&quot;, &quot;next::can&quot;, and &quot;maybe::next::method&quot; are not available until this &quot;mro&quot; module has been loaded via &quot;use&quot; or &quot;require&quot;.</p> <h2>The C3 MRO</h2>
<p>In addition to the traditional Perl default MRO (depth first search, called &quot;DFS&quot; here), Perl now offers the C3 MRO as well. Perl's support for C3 is based on the work done in Stevan Little's module Class::C3, and most of the C3-related documentation here is ripped directly from there.</p> <h3>What is C3?</h3>
<p>C3 is the name of an algorithm which aims to provide a sane method resolution order under multiple inheritance. It was first introduced in the language Dylan (see links in the &quot;SEE ALSO&quot; section), and then later adopted as the preferred MRO (Method Resolution Order) for the new-style classes in Python 2.3. Most recently it has been adopted as the &quot;canonical&quot; MRO for Raku classes.</p> <h3>How does C3 work</h3>
<p>C3 works by always preserving local precedence ordering. This essentially means that no class will appear before any of its subclasses. Take, for instance, the classic diamond inheritance pattern:</p>

<pre>     &lt;A&gt;
    /   \
  &lt;B&gt;   &lt;C&gt;
    \   /
     &lt;D&gt;
</pre>
<p>The standard Perl 5 MRO would be (D, B, A, C). The result being that <b>A</b> appears before <b>C</b>, even though <b>C</b> is the subclass of <b>A</b>. The C3 MRO algorithm however, produces the following order: (D, B, C, A), which does not have this issue.</p>
<p>This example is fairly trivial; for more complex cases and a deeper explanation, see the links in the &quot;SEE ALSO&quot; section.</p> <h2>Functions</h2> <h3>mro::get_linear_isa($classname[, $type])</h3>
<p>Returns an arrayref which is the linearized MRO of the given class. Uses whichever MRO is currently in effect for that class by default, or the given MRO (either &quot;c3&quot; or &quot;dfs&quot; if specified as $type).</p>
<p>The linearized MRO of a class is an ordered array of all of the classes one would search when resolving a method on that class, starting with the class itself.</p>
<p>If the requested class doesn't yet exist, this function will still succeed, and return &quot;[ $classname ]&quot;</p>
<p>Note that &quot;UNIVERSAL&quot; (and any members of &quot;UNIVERSAL&quot;'s MRO) are not part of the MRO of a class, even though all classes implicitly inherit methods from &quot;UNIVERSAL&quot; and its parents.</p> <h3>mro::set_mro ($classname, $type)</h3>
<p>Sets the MRO of the given class to the $type argument (either &quot;c3&quot; or &quot;dfs&quot;).</p> <h3>mro::get_mro($classname)</h3>
<p>Returns the MRO of the given class (either &quot;c3&quot; or &quot;dfs&quot;).</p> <h3>mro::get_isarev($classname)</h3>
<p>Gets the &quot;mro_isarev&quot; for this class, returned as an arrayref of class names. These are every class that &quot;isa&quot; the given class name, even if the isa relationship is indirect. This is used internally by the MRO code to keep track of method/MRO cache invalidations.</p>
<p>As with &quot;mro::get_linear_isa&quot; above, &quot;UNIVERSAL&quot; is special. &quot;UNIVERSAL&quot; (and parents') isarev lists do not include every class in existence, even though all classes are effectively descendants for method inheritance purposes.</p> <h3>mro::is_universal($classname)</h3>
<p>Returns a boolean status indicating whether or not the given classname is either &quot;UNIVERSAL&quot; itself, or one of &quot;UNIVERSAL&quot;'s parents by @ISA inheritance.</p>
<p>Any class for which this function returns true is &quot;universal&quot; in the sense that all classes potentially inherit methods from it.</p> <h3><b>mro::invalidate_all_method_caches()</b></h3>
<p>Increments &quot;PL_sub_generation&quot;, which invalidates method caching in all packages.</p> <h3>mro::method_changed_in($classname)</h3>
<p>Invalidates the method cache of any classes dependent on the given class. This is not normally necessary. The only known case where pure perl code can confuse the method cache is when you manually install a new constant subroutine by using a readonly scalar value, like the internals of constant do. If you find another case, please report it so we can either fix it or document the exception here.</p> <h3>mro::get_pkg_gen($classname)</h3>
<p>Returns an integer which is incremented every time a real local method in the package $classname changes, or the local @ISA of $classname is modified.</p>
<p>This is intended for authors of modules which do lots of class introspection, as it allows them to very quickly check if anything important about the local properties of a given class have changed since the last time they looked. It does not increment on method/@ISA changes in superclasses.</p>
<p>It's still up to you to seek out the actual changes, and there might not actually be any. Perhaps all of the changes since you last checked cancelled each other out and left the package in the state it was in before.</p>
<p>This integer normally starts off at a value of 1 when a package stash is instantiated. Calling it on packages whose stashes do not exist at all will return 0. If a package stash is completely deleted (not a normal occurrence, but it can happen if someone does something like &quot;undef %PkgName::&quot;), the number will be reset to either 0 or 1, depending on how completely the package was wiped out.</p> <h3>next::method</h3>
<p>This is somewhat like &quot;SUPER&quot;, but it uses the C3 method resolution order to get better consistency in multiple inheritance situations. Note that while inheritance in general follows whichever MRO is in effect for the given class, &quot;next::method&quot; only uses the C3 MRO.</p>
<p>One generally uses it like so:</p>

<pre>  sub some_method {
    my $self = shift;
    my $superclass_answer = $self-&gt;next::method(@_);
    return $superclass_answer + 1;
  }
</pre>
<p>Note that you don't (re-)specify the method name. It forces you to always use the same method name as the method you started in.</p>
<p>It can be called on an object or a class, of course.</p>
<p>The way it resolves which actual method to call is:</p>
<dl> 
<dt>1.</dt> 
<dd>First, it determines the linearized C3 MRO of the object or class it is being called on.</dd> 
<dt>2.</dt> 
<dd>Then, it determines the class and method name of the context it was invoked from.</dd> 
<dt>3.</dt> 
<dd>Finally, it searches down the C3 MRO list until it reaches the contextually enclosing class, then searches further down the MRO list for the next method with the same name as the contextually enclosing method.</dd>
</dl>
<p>Failure to find a next method will result in an exception being thrown (see below for alternatives).</p>
<p>This is substantially different than the behavior of &quot;SUPER&quot; under complex multiple inheritance. (This becomes obvious when one realizes that the common superclasses in the C3 linearizations of a given class and one of its parents will not always be ordered the same for both.)</p>
<p><b>Caveat</b>: Calling &quot;next::method&quot; from methods defined outside the class:</p>
<p>There is an edge case when using &quot;next::method&quot; from within a subroutine which was created in a different module than the one it is called from. It sounds complicated, but it really isn't. Here is an example which will not work correctly:</p>

<pre>  *Foo::foo = sub { (shift)-&gt;next::method(@_) };
</pre>
<p>The problem exists because the anonymous subroutine being assigned to the *Foo::foo glob will show up in the call stack as being called &quot;__ANON__&quot; and not &quot;foo&quot; as you might expect. Since &quot;next::method&quot; uses &quot;caller&quot; to find the name of the method it was called in, it will fail in this case.</p>
<p>But fear not, there's a simple solution. The module &quot;Sub::Name&quot; will reach into the perl internals and assign a name to an anonymous subroutine for you. Simply do this:</p>

<pre>  use Sub::Name 'subname';
  *Foo::foo = subname 'Foo::foo' =&gt; sub { (shift)-&gt;next::method(@_) };
</pre>
<p>and things will Just Work.</p> <h3>next::can</h3>
<p>This is similar to &quot;next::method&quot;, but just returns either a code reference or &quot;undef&quot; to indicate that no further methods of this name exist.</p> <h3>maybe::next::method</h3>
<p>In simple cases, it is equivalent to:</p>

<pre>   $self-&gt;next::method(@_) if $self-&gt;next::can;
</pre>
<p>But there are some cases where only this solution works (like &quot;goto &amp;maybe::next::method&quot;);</p> <h2>SEE ALSO</h2> <h3>The original Dylan paper</h3>
<dl> 
<dt>&lt;http://citeseerx.ist.psu.edu/viewdoc/download?doi=10.1.1.19.3910&amp;rep=rep1&amp;type=pdf&gt;</dt> 

</dl> <h3>Python 2.3 MRO</h3>
<dl> 
<dt>&lt;https://www.python.org/download/releases/2.3/mro/&gt;</dt> 

</dl> <h3>Class::C3</h3>
<dl> 
<dt>Class::C3</dt> 

</dl> <h2>AUTHOR</h2>
<p>Brandon L. Black, &lt;blblack@gmail.com&gt;</p>
<p>Based on Stevan Little's Class::C3</p>

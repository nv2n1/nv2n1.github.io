---
title: "Want(3)"
name: "want"
section: "3"
letter: "w"
url: "/docs/linux/man/3-want/"
description: "Want – A generalisation of \"wantarray\""
---

<p>Want – A generalisation of &quot;wantarray&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>  use Want;
  sub foo :lvalue {
      if    (want(qw'LVALUE ASSIGN')) {
        print "We have been assigned ", want('ASSIGN');
        lnoreturn;
      }
      elsif (want('LIST')) {
        rreturn (1, 2, 3);
      }
      elsif (want('BOOL')) {
        rreturn 0;
      }
      elsif (want(qw'SCALAR !REF')) {
        rreturn 23;
      }
      elsif (want('HASH')) {
        rreturn { foo =&gt; 17, bar =&gt; 23 };
      }
      return;  # You have to put this at the end to keep the compiler happy
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module generalises the mechanism of the <b>wantarray</b> function, allowing a function to determine in some detail how its return value is going to be immediately used.</p> <h3>Top-level contexts:</h3>
<p>The three kinds of top-level context are well known:</p>
<dl> 
<dt><b>VOID</b></dt> 
<dd>The return value is not being used in any way. It could be an entire statement like &quot;foo();&quot;, or the last component of a compound statement which is itself in void context, such as &quot;$test || foo();&quot;n. Be warned that the last statement of a subroutine will be in whatever context the subroutine was called in, because the result is implicitly returned.</dd> 
<dt><b>SCALAR</b></dt> 
<dd>The return value is being treated as a scalar value of some sort:  <pre>  my $x = foo();
  $y += foo();
  print &quot;123&quot; x foo();
  print scalar foo();
  warn foo()-&gt;{23};
  ...etc...
    </pre> </dd> 
<dt><b>LIST</b></dt> 
<dd>The return value is treated as a list of values:  <pre>  my @x = foo();
  my ($x) = foo();
  () = foo();           # even though the results are discarded
  print foo();
  bar(foo());           # unless the bar subroutine has a prototype
  print @hash{foo()};   # (hash slice)
  ...etc...
    </pre> </dd>
</dl> <h3>Lvalue subroutines:</h3>
<p>The introduction of <b>lvalue subroutines</b> in Perl 5.6 has created a new type of contextual information, which is independent of those listed above. When an lvalue subroutine is called, it can either be called in the ordinary way (so that its result is treated as an ordinary value, an <b>rvalue</b>); or else it can be called so that its result is considered updatable, an <b>lvalue</b>.</p>
<p>These rather arcane terms (lvalue and rvalue) are easier to remember if you know why they are so called. If you consider a simple assignment statement &quot;left = right&quot;, then the <b>l</b>eft-hand side is an <b>l</b>value and the <b>r</b>ight-hand side is an <b>r</b>value.</p>
<p>So (for lvalue subroutines only) there are two new types of context:</p>
<dl> 
<dt><b>RVALUE</b></dt> 
<dd>The caller is definitely not trying to assign to the result:  <pre>  foo();
  my $x = foo();
  ...etc...
    </pre> <p>If the sub is declared without the &quot;:lvalue&quot; attribute, then it will <i>always</i> be in RVALUE context.</p> <p>If you need to return values from an lvalue subroutine in RVALUE context, you should use the &quot;rreturn&quot; function rather than an ordinary &quot;return&quot;. Otherwise you'll probably get a compile-time error in perl 5.6.1 and later.</p> </dd> 
<dt><b>LVALUE</b></dt> 
<dd>Either the caller is directly assigning to the result of the sub call:  <pre>  foo() = $x;
  foo() = (1, 1, 2, 3, 5, 8);
    </pre> <p>or the caller is making a reference to the result, which might be assigned to later:</p>  <pre>  my $ref = \(foo());   # Could now have: $$ref = 99;
  
  # Note that this example imposes LIST context on the sub call.
  # So we're taking a reference to the first element to be
  # returned _in list context_.
  # If we want to call the function in scalar context, we can
  # do it like this:
  my $ref = \(scalar foo());
    </pre> <p>or else the result of the function call is being used as part of the argument list for <i>another</i> function call:</p>  <pre>  bar(foo());   # Will *always* call foo in lvalue context,
                # (provided that foo is an C&lt;:lvalue&gt; sub)
                # regardless of what bar actually does.
    </pre> <p>The reason for this last case is that bar might be a sub which modifies its arguments. They're rare in contemporary Perl code, but perfectly possible:</p>  <pre>  sub bar {
    $_[0] = 23;
  }
    </pre> <p>(This is really a throwback to Perl 4, which didn't support explicit references.)</p> </dd>
</dl> <h3>Assignment context:</h3>
<p>The commonest use of lvalue subroutines is with the assignment statement:</p>

<pre>  size() = 12;
  (list()) = (1..10);
</pre>
<p>A useful motto to remember when thinking about assignment statements is <i>context comes from the left</i>. Consider code like this:</p>

<pre>  my ($x, $y, $z);
  sub list () :lvalue { ($x, $y, $z) }
  list = (1, 2, 3);
  print &quot;\$x = $x; \$y = $y; \$z = $z\n&quot;;
</pre>
<p>This prints &quot;$x = ; $y = ; $z = 3&quot;, which may not be what you were expecting. The reason is that the assignment is in scalar context, so the comma operator is in scalar context too, and discards all values but the last. You can fix it by writing &quot;(list) = (1,2,3);&quot; instead.</p>
<p>If your lvalue subroutine is used on the left of an assignment statement, it's in <b>ASSIGN</b> context. If ASSIGN is the only argument to want(), then it returns a reference to an array of the value(s) of the right-hand side.</p>
<p>In this case, you should return with the &quot;lnoreturn&quot; function, rather than an ordinary &quot;return&quot;.</p>
<p>This makes it very easy to write lvalue subroutines which do clever things:</p>

<pre>  use Want;
  use strict;
  sub backstr :lvalue {
    if (want(qw'LVALUE ASSIGN')) {
      my ($a) = want('ASSIGN');
      $_[0] = reverse $a;
      lnoreturn;
    }
    elsif (want('RVALUE')) {
      rreturn scalar reverse $_[0];
    }
    else {
      carp(&quot;Not in ASSIGN context&quot;);
    }
    return
  }
 
  print &quot;foo -&gt; &quot;, backstr(&quot;foo&quot;), &quot;\n&quot;;        # foo -&gt; oof
  backstr(my $robin) = &quot;nibor&quot;;
  print &quot;\$robin is now $robin\n&quot;;              # $robin is now robin
</pre>
<p>Notice that you need to put a (meaningless) return statement at the end of the function, otherwise you will get the error <i>Can't modify non-lvalue subroutine call in lvalue subroutine return</i>.</p>
<p>The only way to write that &quot;backstr&quot; function without using Want is to return a tied variable which is tied to a custom class.</p> <h3>Reference context:</h3>
<p>Sometimes in scalar context the caller is expecting a reference of some sort to be returned:</p>

<pre>    print foo()-&gt;();     # CODE reference expected
    print foo()-&gt;{bar};  # HASH reference expected
    print foo()-&gt;[23];   # ARRAY reference expected
    print ${foo()};      # SCALAR reference expected
    print foo()-&gt;bar();  # OBJECT reference expected
    
    my $format = *{foo()}{FORMAT} # GLOB reference expected
</pre>
<p>You can check this using conditionals like &quot;if (want('CODE'))&quot;. There is also a function wantref() which returns one of the strings &quot;CODE&quot;, &quot;HASH&quot;, &quot;ARRAY&quot;, &quot;GLOB&quot;, &quot;SCALAR&quot; or &quot;OBJECT&quot;; or the empty string if a reference is not expected.</p>
<p>Because want('SCALAR') is already used to select ordinary scalar context, you have to use want('REFSCALAR') to find out if a SCALAR reference is expected. Or you could use &quot;want('REF') eq 'SCALAR'&quot; of course.</p>
<p>Be warned that want('ARRAY') is a <b>very</b> different thing from wantarray().</p> <h3>Item count</h3>
<p>Sometimes in list context the caller is expecting a particular number of items to be returned:</p>

<pre>    my ($x, $y) = foo();   # foo is expected to return two items
</pre>
<p>If you pass a number to the &quot;want&quot; function, then it will return true or false according to whether at least that many items are wanted. So if we are in the definition of a sub which is being called as above, then:</p>

<pre>    want(1) returns true
    want(2) returns true
    want(3) returns false
</pre>
<p>Sometimes there is no limit to the number of items that might be used:</p>

<pre>    my @x = foo();
    do_something_with( foo() );
</pre>
<p>In this case, want(2), want(100), want(1E9) and so on will all return true; and so will want('Infinity').</p>
<p>The &quot;howmany&quot; function can be used to find out how many items are wanted. If the context is scalar, then want(1) returns true and howmany() returns 1. If you want to check whether your result is being assigned to a singleton list, you can say &quot;if (want('LIST', 1)) { ... }&quot;.</p> <h3>Boolean context</h3>
<p>Sometimes the caller is only interested in the truth or falsity of a function's return value:</p>

<pre>    if (everything_is_okay()) {
        # Carry on
    }
    
    print (foo() ? &quot;ok\n&quot; : &quot;not ok\n&quot;);
</pre>
<p>In the following example, all subroutine calls are in BOOL context:</p>

<pre>    my $x = ( (foo() &amp;&amp; !bar()) xor (baz() || quux()) );
</pre>
<p>Boolean context, like the reference contexts above, is considered to be a subcontext of SCALAR.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>want(SPECIFIERS)</dt> 
<dd>This is the primary interface to this module, and should suffice for most purposes. You pass it a list of context specifiers, and the return value is true whenever all of the specifiers hold.  <pre>    want('LVALUE', 'SCALAR');   # Are we in scalar lvalue context?
    want('RVALUE', 3);          # Are at least three rvalues wanted?
    want('ARRAY');      # Is the return value used as an array ref?
    </pre> <p>You can also prefix a specifier with an exclamation mark to indicate that you <b>don't</b> want it to be true</p>  <pre>    want(2, '!3');              # Caller wants exactly two items.
    want(qw'REF !CODE !GLOB');  # Expecting a reference that
                                #   isn't a CODE or GLOB ref.
    want(100, '!Infinity');     # Expecting at least 100 items,
                                #   but there is a limit.
    </pre> <p>If the <i>REF</i> keyword is the only parameter passed, then the type of reference will be returned. This is just a synonym for the &quot;wantref&quot; function: it's included because you might find it useful if you don't want to pollute your namespace by importing several functions, and to conform to Damian Conway's suggestion in RFC 21.</p> <p>Finally, the keyword <i>COUNT</i> can be used, provided that it's the only keyword you pass. Mixing COUNT with other keywords is an error. This is a synonym for the &quot;howmany&quot; function.</p> <p>A full list of the permitted keyword is in the <b>ARGUMENTS</b> section below.</p> </dd> 
<dt>rreturn</dt> 
<dd>Use this function instead of &quot;return&quot; from inside an lvalue subroutine when you know that you're in RVALUE context. If you try to use a normal &quot;return&quot;, you'll get a compile-time error in Perl 5.6.1 and above unless you return an lvalue. (Note: this is no longer true in Perl 5.16, where an ordinary return will once again work.)</dd> 
<dt>lnoreturn</dt> 
<dd>Use this function instead of &quot;return&quot; from inside an lvalue subroutine when you're in ASSIGN context and you've used want('ASSIGN') to carry out the appropriate action. <p>If you use &quot;rreturn&quot; or &quot;lnoreturn&quot;, then you have to put a bare &quot;return;&quot; at the very end of your lvalue subroutine, in order to stop the Perl compiler from complaining. Think of it as akin to the &quot;1;&quot; that you have to put at the end of a module. (Note: this is no longer true in Perl 5.16.)</p> </dd> 
<dt><b>howmany()</b></dt> 
<dd>Returns the <i>expectation count</i>, i.e. the number of items expected. If the expectation count is undefined, that indicates that an unlimited number of items might be used (e.g. the return value is being assigned to an array). In void context the expectation count is zero, and in scalar context it is one. <p>The same as want('COUNT').</p> </dd> 
<dt><b>wantref()</b></dt> 
<dd>Returns the type of reference which the caller is expecting, or the empty string if the caller isn't expecting a reference immediately. <p>The same as want('REF').</p> </dd>
</dl> <h2>EXAMPLES</h2>
<pre>    use Carp 'croak';
    use Want 'howmany';
    sub numbers {
        my $count = howmany();
        croak(&quot;Can't make an infinite list&quot;) if !defined($count);
        return (1..$count);
    }
    my ($one, $two, $three) = numbers();
    
    
    use Want 'want';
    sub pi () {
        if    (want('ARRAY')) {
            return [3, 1, 4, 1, 5, 9];
        }
        elsif (want('LIST')) {
            return (3, 1, 4, 1, 5, 9);
        }
        else {
            return 3;
        }
    }
    print pi-&gt;[2];      # prints 4
    print ((pi)[3]);    # prints 1
</pre> <h2>ARGUMENTS</h2>
<p>The permitted arguments to the &quot;want&quot; function are listed below. The list is structured so that sub-contexts appear below the context that they are part of.</p>
<ul> <li>VOID</li> <li>SCALAR</li>
</ul> <dl> 
<dt>•</dt> 
<dd>REF</dd>
</dl> <ul> <li>REFSCALAR</li> <li>CODE</li> <li>HASH</li> <li>ARRAY</li> <li>GLOB</li> <li>OBJECT</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>BOOL</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>LIST</dd>
</dl> <ul> <li>COUNT</li> <li>&lt;number&gt;</li> <li>Infinity</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>LVALUE</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>ASSIGN</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>RVALUE</dd>
</dl> <h2>EXPORT</h2>
<p>The &quot;want&quot; and &quot;rreturn&quot; functions are exported by default. The &quot;wantref&quot; and/or &quot;howmany&quot; functions can also be imported:</p>

<pre>  use Want qw'want howmany';
</pre>
<p>If you don't import these functions, you must qualify their names as (e.g.) &quot;Want::wantref&quot;.</p> <h2>INTERFACE</h2>
<p>This module is still under development, and the public interface may change in future versions. The &quot;want&quot; function can now be regarded as stable.</p>
<p>I'd be interested to know how you're using this module.</p> <h2>SUBTLETIES</h2>
<p>There are two different levels of <b>BOOL</b> context. <i>Pure</i> boolean context occurs in conditional expressions, and the operands of the &quot;xor&quot; and &quot;!&quot;/&quot;not&quot; operators. Pure boolean context also propagates down through the &quot;&amp;&amp;&quot; and &quot;||&quot; operators.</p>
<p>However, consider an expression like &quot;my $x = foo() &amp;&amp; &quot;yes&quot;&quot;. The subroutine is called in <i>pseudo</i>-boolean context - its return value isn't <b>entirely</b> ignored, because the undefined value, the empty string and the integer 0 are all false.</p>
<p>At the moment want('BOOL') is true in either pure or pseudo boolean context. Let me know if this is a problem.</p> <h2>BUGS</h2>
<pre> * Doesn't work from inside a tie-handler.
</pre> <h2>AUTHOR</h2>
<p>Robin Houston, &lt;robin@cpan.org&gt;</p>
<p>Thanks to Damian Conway for encouragement and good suggestions, and Father Chrysostomos for a patch.</p> <h2>SEE ALSO</h2>
<ul> <li>&quot;wantarray&quot; in perlfunc</li> <li>Perl6 RFC 21, by Damian Conway. http://dev.perl.org/rfc/21.html</li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001-2012, Robin Houston. All Rights Reserved. This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>

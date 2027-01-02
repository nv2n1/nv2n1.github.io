---
title: "namespace::sweep(3)"
name: "namespace-sweep"
section: "3"
letter: "n"
url: "/docs/linux/man/3-namespace-sweep/"
description: "namespace::sweep – Sweep up imported subs in your classes"
---

<p>namespace::sweep – Sweep up imported subs in your classes</p> <h2>VERSION</h2>
<p>version 0.006</p> <h2>SYNOPSIS</h2>
<pre><code>    package Foo;
    use namespace::sweep;
    use Some::Module qw(some_function);
    sub my_method { 
         my $foo = some_function();
         ...
    }
    package main;
    Foo-&gt;my_method;      # ok
    Foo-&gt;some_function;  # ERROR!</code></pre><h2>DESCRIPTION</h2>
<p>Because Perl methods are just regular subroutines, it's difficult to tell what's a method and what's just an imported function. As a result, imported functions can be called as methods on your objects. This pragma will delete imported functions from your class's symbol table, thereby ensuring that your interface is as you specified it. However, code inside your module will still be able to use the imported functions without any problems.</p> <h2>ARGUMENTS</h2>
<p>The following arguments may be passed on the &quot;use&quot; line:</p>
<dl> 
<dt>-cleanee</dt> 
<dd>If you want to clean a different class than the one importing this pragma, you can specify it with this flag. Otherwise, the importing class is assumed.  <pre>    package Foo;
    use namespace::sweep -cleanee =&gt; 'Bar'   # sweep up Bar.pm
    </pre> </dd> 
<dt>-also</dt> 
<dd>This lets you provide a mechanism to specify other subs to sweep up that would not normally be caught. (For example, private helper subs in your module's class that should not be called as methods.)  <pre>    package Foo;
    use namespace::sweep -also =&gt; '_helper';          # sweep up single sub
    use namespace::sweep -also =&gt; [qw/foo bar baz/];  # list of subs
    use namespace::sweep -also =&gt; qr/^secret_/;       # subs matching regex
    </pre> <p>You can also specify a subroutine reference which will receive the symbol name as $_. If the sub returns true, the symbol will be swept.</p>  <pre>    # sweep up those rude four-letter subs
    use namespace::sweep -also =&gt; sub { return 1 if length $_ == 4 }
    </pre> <p>You can also combine these methods into an array reference:</p>  <pre>    use namespace::sweep -also =&gt; [ 'string', sub { 1 if /$pat/ and $_ !~ /$other/ }, qr/^foo_.+/ ];
    </pre> </dd>
</dl> <h2>RATIONALE</h2>
<p>This pragma was written to address some problems with the excellent namespace::autoclean. In particular, namespace::autoclean will remove special symbols that are installed by overload, so you can't use namespace::autoclean on objects that overload Perl operators.</p>
<p>Additionally, namespace::autoclean relies on Class::MOP to figure out the list of methods provided by your class. This pragma does not depend on Class::MOP or Moose, so you can use it for non-Moose classes without worrying about heavy dependencies.</p>
<p>However, if your class has a Moose (or Moose-compatible) &quot;meta&quot; object, then that will be used to find e.g. methods from composed roles that should not be deleted.</p>
<p>In most cases, namespace::sweep should work as a drop-in replacement for namespace::autoclean. Upon release, this pragma passes all of namespace::autoclean's tests, in addition to its own.</p> <h2>CAVEATS</h2>
<p>This is an early release and there are bound to be a few hiccups along the way.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks Florian Ragwitz and Tomas Doran for writing and maintaining namespace::autoclean.</p>
<p>Thanks to Toby Inkster for submitting some better code for finding &quot;meta&quot; objects.</p> <h2>SEE ALSO</h2>
<p>namespace::autoclean, namespace::clean, overload</p> <h2>AUTHOR</h2>
<p>Mike Friedman &lt;friedo@friedo.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Mike Friedman.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

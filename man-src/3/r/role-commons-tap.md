---
title: "Role::Commons::Tap(3)"
name: "role-commons-tap"
section: "3"
letter: "r"
url: "/docs/linux/man/3-role-commons-tap/"
description: "Role::Commons::Tap – an object method which helps with chaining, inspired by Ruby"
---

<p>Role::Commons::Tap – an object method which helps with chaining, inspired by Ruby</p> <h2>SYNOPSIS</h2>
<pre><code>   # This fails because the "post" method doesn't return
   # $self; it returns an HTTP::Request object.
   #
   LWP::UserAgent
      -&gt; new
      -&gt; post('http://www.example.com/submit', \%data)
      -&gt; get('http://www.example.com/status');
   
   # The 'tap' method runs some code and always returns $self.
   #
   LWP::UserAgent
      -&gt; new
      -&gt; tap(post =&gt; [ 'http://www.example.com/submit', \%data ])
      -&gt; get('http://www.example.com/status');
   
   # Or use a coderef...
   #
   LWP::UserAgent
      -&gt; new
      -&gt; tap(sub { $_-&gt;post('http://www.example.com/submit', \%data) })
      -&gt; get('http://www.example.com/status');</code></pre><h2>DESCRIPTION</h2>
<p><b>DO NOT USE THIS MODULE!</b> Use Object::Tap or Object::Util instead. They are not drop-in replacements, but a far more sensible way to have a &quot;tap&quot; method.</p>
<p>This module has nothing to do with the Test Anything Protocol (TAP, see Test::Harness).</p>
<p>This module is a role for your class, providing it with a &quot;tap&quot; method. The &quot;tap&quot; method is an aid to chaining. You can do for example:</p>

<pre>   $object
      -&gt;tap( sub{ $_-&gt;foo(1) } )
      -&gt;tap( sub{ $_-&gt;bar(2) } )
      -&gt;tap( sub{ $_-&gt;baz(3) } );
</pre>
<p>... without worrying about what the &quot;foo&quot;, &quot;bar&quot; and &quot;baz&quot; methods return, because &quot;tap&quot; always returns its invocant.</p>
<p>The &quot;tap&quot; method also provides a few shortcuts, so that the above can actually be written:</p>

<pre>   $object-&gt;tap(foo =&gt; [1], bar =&gt; [2], baz =&gt; [3]);
</pre>
<p>... but more about that later. Anyway, this module provides one method for your class - &quot;tap&quot; - which is described below.</p> <h3>tap(@arguments)</h3>
<p>This can be called as an object or class method, but is usually used as an object method.</p>
<p>Each argument is processed in the order given. It is processed differently, depending on the kind of argument it is.</p>
<p><i>Coderef arguments</i></p>
<p>An argument that is a coderef (or a blessed argument that overloads &quot;&amp;{}&quot; - see overload) will be executed in a context where $_ has been set to the invocant of the tap method &quot;tap&quot;. The return value of the coderef is ignored. For example:</p>

<pre>   {
      package My::Class;
      use Role::Commons qw(Tap);
   }
   print My::Class-&gt;tap(
      sub { warn uc $_; return 'X' },
   );
</pre>
<p>... will warn &quot;MY::CLASS&quot; and then print &quot;My::Class&quot;.</p>
<p>Because each argument to &quot;tap&quot; is processed in order, you can provide multiple coderefs:</p>

<pre>   print My::Class-&gt;tap(
      sub { warn uc $_; return 'X' },
      sub { warn lc $_; return 'Y' },
   );
</pre>
<p><i>String arguments</i></p>
<p>A non-reference argument (i.e. a string) is treated as a shortcut for a method call on the invocant. That is, the following two taps are equivalent:</p>

<pre>   $object-&gt;tap( sub{$_-&gt;foo(@_)} );
   $object-&gt;tap( 'foo' );
</pre>
<p><i>Arrayref arguments</i></p>
<p>An arrayref is dereferenced yielding a list. This list is passed as an argument list when executing the previous coderef argument (or string argument). The following three taps are equivalent:</p>

<pre>   $object-&gt;tap(
      sub { $_-&gt;foo('bar', 'baz') },
   );
   $object-&gt;tap(
      sub { $_-&gt;foo(@_) },
      ['bar', 'baz'],
   );
   $object-&gt;tap(
      foo =&gt; ['bar', 'baz'],
   );
</pre>
<p><i>Scalar ref arguments</i></p>
<p>There are a handful of special scalar ref arguments that are supported:</p>
<dl> 
<dt>&quot;\&quot;EVAL&quot;&quot;</dt> 
<dd>This indicates that you wish for all subsequent coderefs to be wrapped in an &quot;eval&quot;, making any errors that occur within it non-fatal.  <pre>   $object-&gt;tap(\&quot;EVAL&quot;, sub {...});
    </pre> </dd> 
<dt>&quot;\&quot;NO_EVAL&quot;&quot;</dt> 
<dd>Switches back to the default behaviour of not wrapping coderefs in &quot;eval&quot;.  <pre>   $object-&gt;tap(
      \&quot;EVAL&quot;,
      sub {...},   # any fatal errors will be caught and ignored
      \&quot;NO_EVAL&quot;,
      sub {...},   # fatal errors are properly fatal again.
   );
    </pre> </dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=Role-Commons&gt;.</p> <h2>SEE ALSO</h2>
<p>Object::Tap, Object::Util.</p>
<p>Role::Commons.</p>
<p>&lt;http://tea.moertel.com/articles/2007/02/07/ruby-1-9-gets-handy-new-method-object-tap&gt;, &lt;http://prepan.org/module/3Yz7PYrBLN&gt;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2012, 2014 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>

---
title: "Dancer::Exception::Base(3)"
name: "dancer-exception-base"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-exception-base/"
description: "Dancer::Exception::Base – the base class of all Dancer exceptions"
---

<p>Dancer::Exception::Base – the base class of all Dancer exceptions</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>DESCRIPTION</h2>
<p>Dancer::Exception::Base is the base class of all Dancer exception. All core exceptions, and all custom exception registered using &quot;Dancer::Exception::register_exception&quot; inherits of &quot;Dancer::Exception::Base&quot;.</p> <h2>METHODS</h2> <h3>throw</h3>
<p>Throws an exception. It's what &quot;raise&quot; (from Dancer::Exception) uses. Any arguments is set as raising parameters. You should not use this method directly, but instead, use &quot;raise&quot; from Dancer::Exception.</p>
<p><b>Warning</b>, if you want to rethrow an exception, use &quot;rethrow&quot;.</p> <h3>rethrow</h3>
<p>Re-throw the exception, without touching its parameters. Useful if you've caught and exception but don't want to handle it, and want to rethrow it.</p>

<pre>  try { ... }
  catch {
    my ($e) = @_;
    $e-&gt;does('InvalidLogin')
      or $e-&gt;rethrow;
    ...
  };
</pre> <h3>does</h3>
<p>Given an exception type, returns true if the exception is of the same type.</p>

<pre>  try { raise InvalidLogin =&gt; 'foo'; }
  catch {
    my ($e) = @_;
    $e-&gt;does('InvalidLogin') # true
    ...
  };
</pre>
<p>It can receive more than one type, useful for composed exception, or checking multiple types at once. &quot;does&quot; performs a logical OR between them:</p>

<pre>  try { raise InvalidPassword =&gt; 'foo'; }
  catch {
    my ($e) = @_;
    $e-&gt;does('InvalidLogin', 'InvalidPassword') # true
    ...
  };
</pre> <h3>get_composition</h3>
<p>Returns the composed types of an exception. As every exception inherits of Dancer::Exception::Base, the returned list contains at least 'Base', and the exception class name.</p>
<p><b>Warning</b>, the result is a list, so you should call this method in list context.</p>

<pre>  try { raise InvalidPassword =&gt; 'foo'; }
  catch {
    my ($e) = @_;
    my @list = $e-&gt;get_composition()
    # @list contains ( 'InvalidPassword', 'Base', ... )
  };
</pre> <h3>message</h3>
<p>Computes and returns the message associated to the exception. It'll apply the parameters that were set at throw time to the message pattern of the exception.</p> <h2>STRINGIFICATION</h2> <h3>string overloading</h3>
<p>All Dancer exceptions properly stringify. When evaluated to a string, they return their message, concatenated with their stack trace (see below).</p> <h3>cmp overloading</h3>
<p>The &quot;cmp&quot; operator is also overloaded, thus all the string operations can be done on Dancer's exceptions, as they will all be based on the overloaded &quot;cmp&quot; operator. Dancer exceptions will be compared <b>without</b> their stacktraces.</p> <h2>STACKTRACE</h2>
<p>Similarly to Carp, Dancer exceptions stringification appends a string stacktrace to the exception message.</p>
<p>The stacktrace can be a short one, or a long one. Actually the implementation internally uses Carp.</p>
<p>To enable long stack trace (for debugging purpose), you can use the global variable &quot;Dancer::Exception::Verbose&quot; (see below).</p>
<p>The short and long stacktrace snippets are stored within &quot;$self-&quot;{_shortmess}&gt; and &quot;$self-&quot;{_longmess}&gt;. Don't touch them or rely on them, they are internals, and will change soon.</p> <h2>GLOBAL VARIABLE</h2> <h3>$Dancer::Exception::Verbose</h3>
<p>When set to 1, exceptions will stringify with a long stack trace. This variable is similar to $Carp::Verbose. I recommend you use it like that:</p>

<pre>  local $Dancer::Exception::Verbose;
  $Dancer::Exception::Verbose = 1;
</pre>
<p>All the Carp global variables can also be used to alter the stacktrace generation.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

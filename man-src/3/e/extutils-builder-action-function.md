---
title: "ExtUtils::Builder::Action::Function(3)"
name: "extutils-builder-action-function"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-builder-action-function/"
description: "ExtUtils::Builder::Action::Function – Actions for perl function calls"
---

<p>ExtUtils::Builder::Action::Function – Actions for perl function calls</p> <h2>VERSION</h2>
<p>version 0.020</p> <h2>SYNOPSIS</h2>
<pre><code> my $action = ExtUtils::Builder::Action::Function-&gt;new(
     module    =&gt; 'Frob',
     function  =&gt; 'nicate',
     arguments =&gt; [ target =&gt; 'bar' ],
 );
 $action-&gt;execute();
 say "Executed: ", join ' ', @$_, target =&gt; 'bar' for $action-&gt;to_command;</code></pre><h2>DESCRIPTION</h2>
<p>This Action class is a specialization of Action::Perl that makes the common case of calling a simple function easier. The first statement in the synopsis is roughly equivalent to:</p>

<pre> my $action = ExtUtils::Builder::Action::Code-&gt;new(
     code       =&gt; 'Frob::nicate(target =&gt; 'bar')',
     module     =&gt; ['Frob'],
     message    =&gt; 'Calling Frob::nicate',
 );
</pre>
<p>Except that it serializes more cleanly.</p> <h2>ATTRIBUTES</h2> <h3>arguments</h3>
<p>These are additional arguments to the action, that are passed on regardless of how the action is run. This attribute is optional.</p> <h3>module</h3>
<p>The module to be loaded.</p> <h3>function</h3>
<p>The name of the function to be called.</p> <h3>exports</h3>
<p>If &quot;always&quot;, the function is assumed to be exported by the module. If &quot;explicit&quot;, it's assumed to need explicit exporting (e.g. &quot;use Module 'function';&quot;).</p> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

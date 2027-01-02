---
title: "ExtUtils::Builder::Action::Code(3)"
name: "extutils-builder-action-code"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-builder-action-code/"
description: "ExtUtils::Builder::Action::Code – Action objects for perl code"
---

<p>ExtUtils::Builder::Action::Code – Action objects for perl code</p> <h2>VERSION</h2>
<p>version 0.020</p> <h2>SYNOPSIS</h2>
<pre><code> my $action = ExtUtils::Builder::Action::Code-&gt;new(
     code      =&gt; 'Frob::nicate(@_)',
     modules   =&gt; ['Frob'],
     message   =&gt; 'frobnicateing foo',
 );
 $action-&gt;execute(target =&gt; 'bar');
 say "Executed: ", join ' ', @$_, target =&gt; 'bar' for $action-&gt;to_command;</code></pre><h2>DESCRIPTION</h2>
<p>This is a primitive action object wrapping a piece of perl code. The easiest way to use it is to execute it immediately. For more information on using actions, see ExtUtils::Builder::Action. The core attributes are code and serialized, though only one of them must be given, both is strongly recommended.</p> <h2>ATTRIBUTES</h2> <h3>code</h3>
<p>This is a code-ref containing the action. On execution, it is passed the arguments of the execute method; when run as command it is passed @ARGV. In either case, &quot;arguments&quot; is also passed. Of not given, it is &quot;eval&quot;ed from &quot;serialized&quot;.</p> <h3>modules</h3>
<p>This is an optional list of modules that will be dynamically loaded before the action is run in any way. This attribute is optional.</p> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

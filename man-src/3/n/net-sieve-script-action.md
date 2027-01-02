---
title: "Net::Sieve::Script::Action(3)"
name: "net-sieve-script-action"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-sieve-script-action/"
description: "Net::Sieve::Script::Action – parse and write actions in sieve scripts"
---

<p>Net::Sieve::Script::Action – parse and write actions in sieve scripts</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::Sieve::Script::Action;
  $action = Net::Sieve::Script::Action-&gt;new('redirect "bart@example.edu"');</code></pre><p>or</p><pre><code>  $action = Net::Sieve::Script::Action-&gt;new();
  $action-&gt;command('redirect');
  $action-&gt;param('"bart@example.edu"');</code></pre><h2>DESCRIPTION</h2>
<p>Action object for Net::Sieve::Script, with command and optional param.</p>
<p>Support RFC 5228, RFC 5230 (vacation), regex draft</p> <h2>METHODS</h2> <h3>CONSTRUCTOR new</h3>
<pre> Argument : &quot;command param&quot; string,
</pre>
<p>parse valid commands from RFCs, param are not validate.</p> <h3>command</h3>
<p>read command : &quot;$action-&gt;command()&quot;</p>
<p>set command : &quot;$action-&gt;command('stop')&quot;</p> <h3>param</h3>
<p>read param : &quot;$action-&gt;param()&quot;</p>
<p>set param : &quot;$action-&gt;param(' :days 3 &quot;I am away this week.&quot;')&quot;</p> <h3>equals</h3>
<p>return 1 if actions are equals</p> <h2>AUTHOR</h2>
<p>Yves Agostini - &lt;yvesago@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>

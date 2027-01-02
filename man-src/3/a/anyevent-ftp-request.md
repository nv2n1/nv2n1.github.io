---
title: "AnyEvent::FTP::Request(3)"
name: "anyevent-ftp-request"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-ftp-request/"
description: "AnyEvent::FTP::Request – Request class for asynchronous ftp server"
---

<p>AnyEvent::FTP::Request – Request class for asynchronous ftp server</p> <h2>VERSION</h2>
<p>version 0.20</p> <h2>DESCRIPTION</h2>
<p>Instances of this class represent client requests.</p> <h2>ATTRIBUTES</h2> <h3>command</h3>
<pre> my $command = $req-&gt;command;
</pre>
<p>The command, usually something like &quot;USER&quot;, &quot;PASS&quot;, &quot;HELP&quot;, etc.</p> <h3>args</h3>
<pre> my $args = $res-&gt;args;
</pre>
<p>The arguments passed in with the command</p> <h3>raw</h3>
<pre> my $raw = $res-&gt;raw;
</pre>
<p>The raw, unparsed request.</p> <h2>METHODS</h2> <h3>as_string</h3>
<pre> my $str = $res-&gt;as_string
 my $str = &quot;$res&quot;;
</pre>
<p>Returns a string representation of the request. This may not be exactly the same as what was actually sent to the server (see &quot;raw&quot; attribute for that). You can also call this by treating the object like a string (using string operators, or including it in a double quoted string), so</p>

<pre> print &quot;$req&quot;;
</pre>
<p>is the same as</p>

<pre> print $req-&gt;as_string;
</pre> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Ryo Okamoto</p>
<p>Shlomi Fish</p>
<p>José Joaquín Atria</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

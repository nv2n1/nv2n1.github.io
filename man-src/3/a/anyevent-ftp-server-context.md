---
title: "AnyEvent::FTP::Server::Context(3)"
name: "anyevent-ftp-server-context"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-ftp-server-context/"
description: "AnyEvent::FTP::Server::Context – FTP Server client context class"
---

<p>AnyEvent::FTP::Server::Context – FTP Server client context class</p> <h2>VERSION</h2>
<p>version 0.20</p> <h2>METHODS</h2> <h3>cmd_quit</h3>
<pre> $ctx-&gt;cmd_quit($con, $req);
</pre>
<p>Sends a quit command through $con ($req is unused.). Returns the $ctx object.</p> <h3>done</h3>
<pre> $ctx-&gt;done;
</pre>
<p><b>TODO</b>: document. Returns the $ctx object.</p> <h3>help_quit</h3>
<pre> my $quit_str = $ctx-&gt;help_quit;
</pre>
<p>Returns the string &quot;QUIT&quot;.</p> <h3>invalid_command</h3>
<pre> $ctx-&gt;invalid_command($con, $req);
</pre>
<p>Sends an invalid command due to the request $req through $con.</p> <h3>invalid_syntax</h3>
<pre> $ctx-&gt;invalid_syntax($con, $raw);
</pre>
<p>Sends a command not understood response through $con.</p> <h3>process_queue</h3>
<pre> $ctx-&gt;process_queue;
</pre>
<p>Processes the request queue.</p> <h3>push_request</h3>
<pre> $ctx-&gt;push_request($con, $req);
</pre>
<p>Pushes the request to the queue.</p> <h3>ready</h3>
<pre> my $bool = $ctx-&gt;ready;
 $ctx-&gt;ready($bool)
</pre>
<p>Gets or sets the &quot;is ready&quot; status, which is a boolean.</p> <h3>ascii_layer</h3>
<pre> $ctx-&gt;ascii_layer;
</pre>
<p>The PerlIO layer to apply for writing (&quot;STOR&quot;, &quot;STOU&quot;, &quot;APPE&quot;) and reading (&quot;RETR&quot;) when operating under ASCII file transfer mode. By default a layer that takes &quot;CRLF&quot; and emits native line endings is used for writing and a takes native line endings and emits &quot;CRLF&quot; when reading is used.</p> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Ryo Okamoto</p>
<p>Shlomi Fish</p>
<p>José Joaquín Atria</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

---
title: "Mojo::IOLoop::ReadWriteProcess::Exception(3)"
name: "mojo-ioloop-readwriteprocess-exception"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-ioloop-readwriteprocess-exception/"
description: "Mojo::IOLoop::ReadWriteProcess::Exception – Exception object for Mojo::IOLoop::ReadWriteProcess."
---

<p>Mojo::IOLoop::ReadWriteProcess::Exception – Exception object for Mojo::IOLoop::ReadWriteProcess.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mojo::IOLoop::ReadWriteProcess::Exception;
    my $e = Mojo::IOLoop::ReadWriteProcess::Exception-&gt;new("Errored!");
    print "Error $e";
    my $string_error = $e-&gt;to_string;</code></pre><h2>METHODS</h2>
<p>Mojo::IOLoop::ReadWriteProcess::Exception inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>to_string</h3>
<pre>    my $e = Mojo::IOLoop::ReadWriteProcess::Exception-&gt;new(&quot;Errored!&quot;);
    my $string_error = $e-&gt;to_string;
</pre>
<p>Returns stringified version of the error message.</p> <h2>LICENSE</h2>
<p>Copyright (C) Ettore Di Giacinto.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Ettore Di Giacinto &lt;edigiacinto@suse.com&gt;</p>

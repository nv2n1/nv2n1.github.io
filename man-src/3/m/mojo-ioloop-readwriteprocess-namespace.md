---
title: "Mojo::IOLoop::ReadWriteProcess::Namespace(3)"
name: "mojo-ioloop-readwriteprocess-namespace"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-ioloop-readwriteprocess-namespace/"
description: "Mojo::IOLoop::ReadWriteProcess::Namespace – Namespace object for Mojo::IOLoop::ReadWriteProcess."
---

<p>Mojo::IOLoop::ReadWriteProcess::Namespace – Namespace object for Mojo::IOLoop::ReadWriteProcess.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mojo::IOLoop::ReadWriteProcess::Namespace qw(CLONE_ALL);
    my $ns = Mojo::IOLoop::ReadWriteProcess::Namespace-&gt;new();
    $ns-&gt;unshare(CLONE_ALL);
    $ns-&gt;mount("proc", "/proc", "proc");
    $ns-&gt;isolate();</code></pre><h2>METHODS</h2>
<p>Mojo::IOLoop::ReadWriteProcess::Namespace inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>unshare</h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess::Namespace qw(CLONE_ALL);
    my $ns = Mojo::IOLoop::ReadWriteProcess::Namespace-&gt;new();
    $ns-&gt;unshare(CLONE_ALL);
</pre>
<p>Wrapper around the unshare syscall, accepts the same arguments, constants can be exported from Mojo::IOLoop::ReadWriteProcess::Namespace.</p> <h3>mount</h3>
<pre>    my $ns = Mojo::IOLoop::ReadWriteProcess::Namespace-&gt;new();
    $ns-&gt;mount(&quot;proc&quot;, &quot;/proc&quot;, &quot;proc&quot;);
</pre>
<p>Wrapper around the mount syscall, accepts the same arguments.</p> <h3>isolate</h3>
<pre>    my $ns = Mojo::IOLoop::ReadWriteProcess::Namespace-&gt;new();
    $ns-&gt;isolate();
</pre>
<p>Mount appropriately /proc to achieve process isolation during process containment, see Mojo::IOLoop::ReadWriteProcess::Container.</p> <h2>LICENSE</h2>
<p>Copyright (C) Ettore Di Giacinto.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Ettore Di Giacinto &lt;edigiacinto@suse.com&gt;</p>

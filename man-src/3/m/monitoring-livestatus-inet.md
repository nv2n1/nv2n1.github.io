---
title: "Monitoring::Livestatus::INET(3)"
name: "monitoring-livestatus-inet"
section: "3"
letter: "m"
url: "/docs/linux/man/3-monitoring-livestatus-inet/"
description: "Monitoring::Livestatus::INET – connector with tcp sockets"
---

<p>Monitoring::Livestatus::INET – connector with tcp sockets</p> <h2>SYNOPSIS</h2>
<pre><code>    use Monitoring::Livestatus;
    my $nl = Monitoring::Livestatus::INET-&gt;new( 'localhost:9999' );
    my $hosts = $nl-&gt;selectall_arrayref("GET hosts");</code></pre><h2>CONSTRUCTOR</h2> <h3>new ( [ARGS] )</h3>
<p>Creates an &quot;Monitoring::Livestatus::INET&quot; object. &quot;new&quot; takes at least the server. Arguments are the same as in &quot;Monitoring::Livestatus&quot;. If the constructor is only passed a single argument, it is assumed to be a the &quot;server&quot; specification. Use either socker OR server.</p>  <h2>AUTHOR</h2>
<p>Sven Nierlein, 2009-present, &lt;sven@nierlein.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) by Sven Nierlein</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

---
title: "Mojo::IOLoop::ReadWriteProcess::CGroup::v1::Cpuacct(3)"
name: "mojo-ioloop-readwriteprocess-cgroup-v1-cpuacct"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-ioloop-readwriteprocess-cgroup-v1-cpuacct/"
description: "Mojo::IOLoop::ReadWriteProcess::CGroup::v1::Cpuacct – CGroups v1 Cpuacct Controller."
---

<p>Mojo::IOLoop::ReadWriteProcess::CGroup::v1::Cpuacct – CGroups v1 Cpuacct Controller.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mojo::IOLoop::ReadWriteProcess::CGroup::v1;
    my $cgroup = Mojo::IOLoop::ReadWriteProcess::CGroup::v1-&gt;new( name =&gt; "test" );
    $cgroup-&gt;cpuacct-&gt;current;</code></pre><h2>DESCRIPTION</h2>
<p>This module uses features that are only available on Linux, and requires cgroups and capability for unshare syscalls to achieve pid isolation.</p> <h2>METHODS</h2>
<p>Mojo::IOLoop::ReadWriteProcess::CGroup::v1::PID inherits all methods from Mojo::Base and implements the following new ones.</p> <h2>LICENSE</h2>
<p>Copyright (C) Ettore Di Giacinto.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Ettore Di Giacinto &lt;edigiacinto@suse.com&gt;</p>

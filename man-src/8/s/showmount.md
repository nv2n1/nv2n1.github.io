---
title: "showmount(8)"
name: "showmount"
section: "8"
letter: "s"
url: "/docs/linux/man/8-showmount/"
description: "showmount – show mount information for an NFS server"
---

<p>showmount – show mount information for an NFS server</p> <h2>SYNOPSIS</h2>
<pre><code>showmount [ -adehv ]
    [ --all ] [ --directories ]
    [ --exports ] [ --help ]
    [ --version ] [ host ]</code></pre><h2>DESCRIPTION</h2>
<p><b>showmount</b> queries the mount daemon on a remote host for information about the state of the NFS server on that machine. With no options <b>showmount</b> lists the set of clients who are mounting from that host. The output from <b>showmount</b> is designed to appear as though it were processed through ``sort -u''.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b> or <b>--all</b></dt> 
<dd>List both the client hostname or IP address and mounted directory in host:dir format. This info should not be considered reliable. See the notes on rmtab in <b>rpc.mountd</b>(8).</dd> 
<dt><b>-d</b> or <b>--directories</b></dt> 
<dd>List only the directories mounted by some client.</dd> 
<dt><b>-e</b> or <b>--exports</b></dt> 
<dd>Show the NFS server's export list.</dd> 
<dt><b>-h</b> or <b>--help</b></dt> 
<dd>Provide a short help summary.</dd> 
<dt><b>-v</b> or <b>--version</b></dt> 
<dd>Report the current version number of the program.</dd> 
<dt><b>--no-headers</b></dt> 
<dd>Suppress the descriptive headings from the output.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>rpc.mountd</b>(8), <b>rpc.nfsd</b>(8)</p> <h2>BUGS</h2>
<p>The completeness and accuracy of the information that <b>showmount</b> displays varies according to the NFS server's implementation.</p>
<p>Because <b>showmount</b> sorts and uniqs the output, it is impossible to determine from the output whether a client is mounting the same directory more than once.</p>
<p><b>showmount</b> works by contacting the server's MNT service directly. NFSv4-only servers have no need to advertise their exported root filehandles via this method, and may not expose their MNT service to clients.</p> <h2>AUTHOR</h2>
<p>Rick Sladkey &lt;jrs@world.std.com&gt;</p>

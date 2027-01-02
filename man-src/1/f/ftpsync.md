---
title: "ftpsync(1)"
name: "ftpsync"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ftpsync/"
description: "ftpsync – Mirror Debian and Debian-like repositories of packages"
---

<p>ftpsync – Mirror Debian and Debian-like repositories of packages</p> <h2>SYNOPSIS</h2>
<pre><code>ftpsync [OPTION]... [SYNC-FLAG]...</code></pre><h2>DESCRIPTION</h2>
<p><b>ftpsync</b> is part of the ftpsync suite for mirroring Debian and Debian-like repositories of packages. As there are way too many mirrors of Debian to populate them all from the machine that generates the archive (“ftp-master”), mirrors are organized in a tree-shaped hierarchy. Thus, every mirror has exactly one upstream from which it syncs, and each mirror can have any number of downstreams which in turn sync from it.</p> <h2>SYNC FLAGS</h2>
<p>Sync flags can be specified on the command-line or via a ssh forced command from the remote side.</p>
<dl> 
<dt><b>sync:archive:</b><b><i>foo</i></b><b></b></dt> 
<dd>Select archive <i>foo</i> for syncing. A config needs to be available.</dd> 
<dt><b>sync:all</b></dt> 
<dd>Do a complete sync.</dd> 
<dt><b>sync:stage1</b></dt> 
<dd>Only do a stage 1 sync.</dd> 
<dt><b>sync:stage2</b></dt> 
<dd>Only do a stage 2 sync.</dd> 
<dt><b>sync:mhop</b></dt> 
<dd>Do a special multi-hop sync, usually additionally to stage 1.</dd> 
<dt><b>sync:callback</b></dt> 
<dd>Call back when done.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-T</b></dt> 
<dd>Information about the used trigger.</dd>
</dl> <p>If undefined the following values are automatically set:</p>
<dl> 
<dt>•</dt> 
<dd><b>ssh</b> if called from a ssh forced command.</dd> 
<dt>•</dt> 
<dd><b>cron</b> if called via <b>ftpsyn-cron</b>(1).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>ftpsync.conf</b>(5) +</p> <h2>AUTHORS</h2>
<p>Debian mirror team.</p>

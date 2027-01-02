---
title: "swupdate-client(1)"
name: "swupdate-client"
section: "1"
letter: "s"
url: "/docs/linux/man/1-swupdate-client/"
description: "client – SWUpdate client tool"
---

<p>client – SWUpdate client tool</p>
<p>swupdate-client is a small tool that sends a SWU image to a running instance of SWUpdate. It can be used if the update package (SWU) is downloaded by another application external to SWUpdate. It is an example how to use the IPC to forward an image to SWUpdate.</p> <h2>SYNOPSIS</h2>
<pre><code>swupdate-client [OPTIONS] &lt;image.swu to be installed&gt;...</code></pre><h2>DESCRIPTION</h2> <dl> 
<dt><b>-h</b></dt> 
<dd>print help and exit</dd> 
<dt><b>-d</b></dt> 
<dd>ask the server to only perform a dry-run</dd> 
<dt><b>-e</b></dt> 
<dd>&lt;software&gt;,&lt;mode&gt; select software image set and source (for example: stable,main)</dd> 
<dt><b>-s</b></dt> 
<dd>path to SWUpdate's IPC socket</dd> 
<dt><b>-g</b></dt> 
<dd>path to SWUpdate's progress socket</dd> 
<dt><b>-q</b></dt> 
<dd>go quiet, resets verbosity</dd> 
<dt><b>-v</b></dt> 
<dd>go verbose, essentially print upgrade status messages from server</dd> 
<dt><b>-p</b></dt> 
<dd>ask the server to run post-update commands if upgrade succeeds</dd>
</dl><h2>Copyright</h2>
<p>2013-2026, Stefano Babic</p>

---
title: "fs_precache(1)"
name: "fs_precache"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_precache/"
description: "fs_precache – Set precache size"
---

<p>fs_precache – Set precache size</p> <h2>SYNOPSIS</h2>
<p>fs precache -blocks &lt;size in 1K blocks&gt; [-help]</p><p>fs p -b &lt;size in 1K blocks&gt; [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fs precache</b> command configures to what degree the Cache Manager will attempt to prefetch cache blocks when an application opens a file for reading. If this behavior is enabled, whenever a file is opened for reading, the Cache Manager will immediately initiate an asynchronous fetch request for that file. This fetch request will fetch the configured amount of data for that file, and store the data in the cache. In some scenarios, this can improve performance.</p>
<p>Note that this prefetching behavior is done by the Cache Manager itself. The underlying Operating System may also perform its own prefetching behavior, depending on various settings or application hints.</p>
<p>This command was introduced in OpenAFS 1.5.37.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-blocks</b> &lt;<i>size in 1K blocks</i>&gt;</dt> 
<dd>Specifies how much data to prefetch for each applicable file, in 1024-byte blocks. Specify 0 to disable prefetching behavior. By default, prefetching is disabled.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>If the specified precache size has been set successfully, the following message will be printed:</p>

<pre>   New precache size set.
</pre> <h2>EXAMPLES</h2>
<p>The following command configures the Cache Manager to prefetch the first 100 kilobytes of any file that's opened for reading:</p>

<pre>   % fs precache -blocks 100
   New precache size set.
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be logged in as the local superuser &quot;root&quot;.</p> <h2>SEE ALSO</h2>
<p><b>afsd</b>(8)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2013 Sine Nomine Associates</p>
<p>This documentation is covered by the BSD License as written in the doc/LICENSE file. This man page was written by Andrew Deason for OpenAFS.</p>

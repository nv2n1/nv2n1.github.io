---
title: "fs_bypassthreshold(1)"
name: "fs_bypassthreshold"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_bypassthreshold/"
description: "fs_bypassthreshold – get/set Cache Bypass file size threshold"
---

<p>fs_bypassthreshold – get/set Cache Bypass file size threshold</p> <h2>SYNOPSIS</h2>
<p>fs bypassthreshold [-size &lt;file size&gt;] [-help]</p><p>fs bypassthresh [-s &lt;file size&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fs bypassthreshold</b> command either changes the AFS client Cache Bypass file size threshold, or reports the current threshold. Normally, when an application tries to read data via the OpenAFS client, the client will fetch the required data from the fileserver, store the results in the local cache, and then serve the application request from the local cache. When the Cache Bypass feature is enabled, certain files will be read directly from the network, and the data will not be saved to the local cache. In some scenarios, this can provide a significant performance improvement, especially if the data is only read once.</p>
<p>Currently, the only way to specify which files should bypass the cache and which files should not, is by file size. In the future, different mechanisms may exist for specifying which files should bypass the local cache and which should not.</p>
<p>If <b>-size</b> is not specified, <b>fs bypassthreshold</b> just reports the current threshold and exits.</p> <h2>CAUTIONS</h2>
<p>Cache Bypass is still considered an experimental feature. Even in stable releases of OpenAFS, it is not considered as stable as the rest of OpenAFS.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-size</b> &lt;<i>file size</i>&gt;</dt> 
<dd>Specifies how large a file must be in order to enable Cache Bypass mode. If a file is larger than the specified file size (in bytes), reading from that file will bypass the local cache and be read directly from the network. A file size of -1 indicates that Cache Bypass should be disabled complete, so no files will enable Cache Bypass mode, no matter how large they are. <p>By default, Cache Bypass is disabled.</p> </dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>The output format is identical whether or not <b>-size</b> was specified. If <b>-size</b> is specified, the bypass threshold is changed, and the output represents the new, changed, threshold. Otherwise the output represents the current threshold.</p> <h2>EXAMPLES</h2>
<p>The following example turns on Cache Bypass with a threshold of 4KiB:</p>

<pre>   % fs bypassthreshold 4096
   Cache bypass threshold 4096
</pre>
<p>The following example disables Cache Bypass:</p>

<pre>   % fs bypassthreshold -1
   Cache bypass threshold -1 (disabled)
</pre>
<p>The following example examines the current Cache Bypass threshold:</p>

<pre>   % fs bypassthreshold
   Cache bypass threshold 4096
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>To set the bypass threshold, the issuer must be logged in as the local superuser &quot;root&quot;. Otherwise, no privilege is required.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2012 Sine Nomine Associates</p>
<p>This documentation is covered by the BSD License as written in the doc/LICENSE file. This man page was written by Andrew Deason for OpenAFS.</p>

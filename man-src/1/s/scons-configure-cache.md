---
title: "scons-configure-cache(1)"
name: "scons-configure-cache"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scons-configure-cache/"
description: "scons-configure-cache – Configure Scons cache."
---

<p>scons-configure-cache – Configure Scons cache.</p> <h2>DESCRIPTION</h2>
<p>usage: scons-configure-cache [-h] [--prefix-len &lt;number&gt;] [--version]</p>
<dl> 
 
<dd>cache-dir</dd>
</dl>
<p>Modify the configuration of an scons cache directory</p> <h3>positional arguments:</h3>
<dl> 
<dt>cache-dir</dt> 
<dd>Path to scons cache directory</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--prefix-len</b> &lt;number&gt;</dt> 
<dd>Length of cache file name used as subdirectory prefix</dd> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd>
</dl>
<p>Unless you specify an option, it will not be changed (if it is already set in the cache config), or changed to an appropriate default (it it is not set).</p>

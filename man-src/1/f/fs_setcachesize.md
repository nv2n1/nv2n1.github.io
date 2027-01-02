---
title: "fs_setcachesize(1)"
name: "fs_setcachesize"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_setcachesize/"
description: "fs_setcachesize – Sets the size of the disk cache"
---

<p>fs_setcachesize – Sets the size of the disk cache</p> <h2>SYNOPSIS</h2>
<p>fs setcachesize [-blocks &lt;size (0 = reset)&gt;&gt;] [-reset] [-help]</p><p>fs setca [-b &lt;size (0 = reset)&gt;&gt;] [-r] [-h]</p><p>fs cachesize [-b &lt;size (0 = reset)&gt;&gt;] [-r] [-h]</p><p>fs ca [-b &lt;size (0 = reset)&gt;&gt;] [-r] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fs setcachesize</b> command changes the number of kilobyte blocks of local disk space available to the Cache Manager for its data cache, on machines that use a disk cache. The command is not operative on machines that use a memory cache.</p>
<p>To return the cache size to the default value specified in the third field of the local <i>/etc/openafs/cacheinfo</i> file, provide a value of 0 to the <b>-blocks</b> argument.</p>
<p>To return the cache size to the value set when the machine was last rebooted, use the <b>-reset</b> flag instead of the <b>-blocks</b> argument. This is normally the amount specified in the <i>cacheinfo</i> file, unless the <b>-blocks</b> argument was included on the <b>afsd</b> command to override the <b>cacheinfo</b> value.</p>
<p>To display the current cache size and amount of cache in use, for both disk and memory caches, use the <b>fs getcacheparms</b> command.</p> <h2>CAUTIONS</h2>
<p>This command is not operative on machines using a memory cache, and results in an error message. To change memory cache size, edit the <b>cacheinfo</b> file and reboot, or reboot and provide the <b>-blocks</b> argument to the <b>afsd</b> command.</p>
<p>On machines using a disk cache, do not set the cache size to exceed 85% to 90% of the actual disk space available for the cache directory. The cache implementation itself requires a small amount of space on the partition.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-blocks</b> &lt;<i>size</i>&gt;</dt> 
<dd>Specifies the amount of disk space available for the Cache Manager to devote to the cache. The size should be a positive integer followed by an optional suffix: &quot;K&quot; for kibibytes (1024 bytes, the default), &quot;M&quot; for mebibytes (1024 kibibytes), &quot;G&quot; for gibibytes (1024 mebibytes), and &quot;T&quot; for tebibytes (1024 gibibytes). Provide a value of 0 to set cache size to the default specified in the <i>cacheinfo</i> file.</dd> 
<dt><b>-reset</b></dt> 
<dd>Returns the cache size to the value set when the machine was last booted. This agrees with the value in the <i>cacheinfo</i> file unless the <b>-blocks</b> argument was used on the <b>afsd</b> command.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command sets the disk cache size to 25000 kilobyte blocks.</p>

<pre>   % fs setcachesize -blocks 25000
</pre>
<p>Both of the following commands reset the disk cache size to the value in the <i>cacheinfo</i> file, assuming that the <b>-blocks</b> argument to the <b>afsd</b> command was not used.</p>

<pre>   % fs setcachesize -blocks 0
   % fs setcachesize -reset
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be logged in as the local superuser root.</p> <h2>SEE ALSO</h2>
<p><b>cacheinfo</b>(5), <b>afsd</b>(8), <b>fs_getcacheparms</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>

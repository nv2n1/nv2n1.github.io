---
title: "xfs_estimate(8)"
name: "xfs_estimate"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xfs_estimate/"
description: "xfs_estimate – estimate the space that an XFS filesystem will take"
---

<p>xfs_estimate – estimate the space that an XFS filesystem will take</p> <h2>SYNOPSIS</h2>
<pre><code>xfs_estimate [ -h ] [ -b blocksize ] [ -i logsize ]
		   [ -e logsize ] [ -v ] directory ...
xfs_estimate -V</code></pre><h2>DESCRIPTION</h2>
<p>For each <i>directory</i> argument, <i>xfs_estimate</i> estimates the space that directory would take if it were copied to an XFS filesystem. <i>xfs_estimate</i> does not cross mount points. The following definitions are used:</p>
<dl> 
 
<dd>KB = *1024</dd> 
 
<dd>MB = *1024*1024</dd> 
 
<dd>GB = *1024*1024*1024</dd>
</dl>
<p>The <i>xfs_estimate</i> options are:</p>
<dl> 
<dt><b>-b</b> <i>blocksize</i></dt> 
<dd>Use <i>blocksize</i> instead of the default blocksize of 4096 bytes. The modifier <b>k</b> can be used after the number to indicate multiplication by 1024. For example,  </dd>
</dl>
<p><b><i>xfs_estimate -b 64k /</i></b></p>
<dl> 
 
<dd>requests an estimate of the space required by the directory / on an XFS filesystem using a blocksize of 64K (65536) bytes.</dd>
</dl>
<dl> 
<dt><b>-v</b></dt> 
<dd>Display more information, formatted.</dd> 
<dt><b>-h</b></dt> 
<dd>Display usage message.</dd> 
<dt><b>-i, -e</b> <i>logsize</i></dt> 
<dd>Use <i>logsize</i> instead of the default log size of 1000 blocks. <b>-i</b> refers to an internal log, while <b>-e</b> refers to an external log. The modifiers <b>k</b> or <b>m</b> can be used after the number to indicate multiplication by 1024 or 1048576, respectively.</dd>
<dd>For example,  </dd></dl>
<p><b><i>xfs_estimate -i 1m /</i></b></p>
<dl> 
 
<dd>requests an estimate of the space required by the directory / on an XFS filesystem using an internal log of 1 megabyte.</dd>
</dl>
<dl> 
<dt><b>-V</b></dt> 
<dd>Print the version number and exits.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>% <b><i>xfs_estimate -e 10m /var/tmp</i></b>
/var/tmp will take about 4.2 megabytes
        with the external log using 2560 blocks or about 10.0 megabytes</pre>
<pre>% <b><i>xfs_estimate -v -e 10m /var/tmp</i></b>
directory                     bsize   blocks    megabytes    logsize
/var/tmp                       4096      792        4.0MB   10485760</pre>
<pre>% <b><i>xfs_estimate -v /var/tmp</i></b>
directory                     bsize   blocks    megabytes    logsize
/var/tmp                       4096     3352       14.0MB   10485760</pre>
<pre>% <b><i>xfs_estimate /var/tmp</i></b>
/var/tmp will take about 14.0 megabytes</pre>

---
title: "glusterd(8)"
name: "glusterd"
section: "8"
letter: "g"
url: "/docs/linux/man/8-glusterd/"
description: "glusterd – Gluster elastic volume management daemon"
---

<p>Glusterd – Gluster elastic volume management daemon</p> <h2>SYNOPSIS</h2>
<pre><code>glusterd [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p>The glusterd daemon is used for elastic volume management. The daemon must be run on all export servers.</p>
 <h2>OPTIONS</h2> <h3>Basic options</h3>
<dl> 
<dt><b>-l &lt;LOGFILE&gt;, </b><b>--log-file=&lt;LOGFILE&gt;</b></dt> 
<dd>File to use for logging.</dd> 
<dt><b>-L &lt;LOGLEVEL&gt;, </b><b>--log-level=&lt;LOGLEVEL&gt;</b></dt> 
<dd>Logging severity. Valid options are TRACE, DEBUG, INFO, WARNING, ERROR and CRITICAL (the default is INFO).</dd> 
<dt><b>--localtime-logging</b></dt> 
<dd>Enable localtime log timestamps.</dd> 
<dt><b>--debug</b></dt> 
<dd>Run the program in debug mode. This option sets <b>--no-daemon</b>, <b>--log-level</b> to DEBUG and <b>--log-file</b> to console.</dd> 
<dt><b>-N, </b><b>--no-daemon</b></dt> 
<dd>Run the program in the foreground.  </dd>
</dl> <h3>Miscellaneous Options:</h3>
<dl> 
<dt><b>-?, </b><b>--help</b></dt> 
<dd>Display this help.</dd> 
<dt><b>--usage</b></dt> 
<dd>Display a short usage message.</dd> 
<dt><b>-V, </b><b>--version</b></dt> 
<dd>Print the program version.  </dd>
</dl> <h2>FILES</h2>
<p>/var/lib/glusterd/*</p>
 <h2>SEE ALSO</h2>
<pre><b>fusermount</b>(1), <b>mount.glusterfs</b>(8), <b>glusterfs</b>(8), <b>gluster</b>(8)
</pre> <h2>COPYRIGHT</h2>
<pre>Copyright(c) 2006-2011  Gluster, Inc.  &lt;http://www.gluster.com&gt;
</pre>

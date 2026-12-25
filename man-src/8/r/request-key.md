---
title: "request-key(8)"
name: "request-key"
section: "8"
letter: "r"
url: "/docs/linux/man/8-request-key/"
description: "request-key – handle key instantiation callback requests from the kernel"
---

<p>request-key – handle key instantiation callback requests from the kernel</p> <h2>SYNOPSIS</h2>
<pre><code>/sbin/request-key &lt;op&gt; &lt;key&gt; &lt;uid&gt;
    &lt;gid&gt; &lt;threadring&gt; &lt;processring&gt; 	&lt;sessionring&gt;
    [&lt;info&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>This program is invoked by the kernel when the kernel is asked for a key that it doesn't have immediately available. The kernel creates a partially set up key and then calls out to this program to instantiate it. It is not intended to be called directly.</p>
<p>However, for debugging purposes, it can be given some options on the command line:</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>Turn on debugging mode. In this mode, no attempts are made to access any keys and, if a handler program is selected, it won't be executed; instead, this program will print a message and exit 0.</dd> 
<dt><b>-D &lt;description&gt;</b></dt> 
<dd>In debugging mode, use the proposed key description specified with this rather than the sample (&quot;user;0;0;1f0000;debug:1234&quot;) built into the program.</dd> 
<dt><b>-l</b></dt> 
<dd>Use configuration from the current directory. The program will use <i>request-key.d/*</i> and <i>request-key.conf</i> from the current directory rather than from <i>/etc</i>.</dd> 
<dt><b>-n</b></dt> 
<dd>Don't log to the system log. Ordinarily, error messages and debugging messages will be copied to the system log - this will prevent that.</dd> 
<dt><b>-v</b></dt> 
<dd>Turn on debugging output. This may be specified multiple times to produce increasing levels of verbosity.</dd> 
<dt><b>--version</b></dt> 
<dd>Print the program version and exit.</dd>
</dl> <h2>ERRORS</h2>
<p>All errors will be logged to the syslog.</p> <h2>FILES</h2>
<p>/etc/request-key.d/*.conf Individual configuration files.</p>
<p>/etc/request-key.conf Fallback configuration file.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1), <b>request-key.conf</b>(5), <b><a href="/docs/linux/man/7-keyrings/">keyrings</a></b>(7)</p>

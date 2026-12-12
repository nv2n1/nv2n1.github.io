---
title: "ifstat(8)"
name: "ifstat"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ifstat/"
description: "ifstat – handy utility to read network interface statistics"
---

<p>ifstat &#8211; handy utility to read network interface statistics</p>
<h2>Synopsis</h2>
<p><code>ifstat</code> [ <i>OPTIONS</i> ] [ <i>INTERFACE_LIST</i> ] </p>
<pre><code>INTERFACE_LIST := INTERFACE_LIST | interface</code></pre>
<h2>Description</h2>
<p><code>ifstat</code> neatly prints out network interface statistics. The utility keeps records of the previous data displayed in history files and by default only shows difference between the last and the current call. Location of the history files defaults to /tmp/.ifstat.u$UID but may be overridden with the IFSTAT_HISTORY environment variable. Similarly, the default location for xstat (extended stats) is /tmp/.&lt;xstat name&gt;_ifstat.u$UID.</p>
<h2>Options</h2>
<dl>
<dt><code>-h, --help</code></dt>
<dd>Show summary of options.</dd>
<dt><code>-V, --version</code></dt>
<dd>Show version of program.</dd>
<dt><code>-a, --ignore</code></dt>
<dd>Ignore the history file.</dd>
<dt><code>-d, --scan=SECS</code></dt>
<dd>Sample statistics every SECS second.</dd>
<dt><code>-e, --errors</code></dt>
<dd>Show errors.</dd>
<dt><code>-n, --nooutput</code></dt>
<dd>Don&#8217;t display any output. Update the history file only.</dd>
<dt><code>-r, --reset</code></dt>
<dd>Reset history.</dd>
<dt><code>-s, --noupdate</code></dt>
<dd>Don&#8217;t update the history file.</dd>
<dt><code>-t, --interval=SECS</code></dt>
<dd>Report average over the last SECS seconds.</dd>
<dt><code>-z, --zeros</code></dt>
<dd>Show entries with zero activity.</dd>
<dt><code>-x, --extended=TYPE</code></dt>
<dd>Show extended stats of TYPE. Supported types are: </dd>
<p> <code>cpu_hits</code> &#8211; Counts only packets that went via the CPU. </p>
</dl>
<h2>Environment</h2>
<dl>
<dt><code>IFSTAT_HISTORY</code></dt>
<dd>If set, it&#8217;s value is interpreted as alternate history file path.</dd></dl>
<h2>See Also</h2>
<p><code><a href="/docs/linux/man/8-ip/">ip</a></code>(8)</p>
<h2>Author</h2>
<p>ifstat was written by Alexey Kuznetsov &lt;kuznet [at] ms2.inr.ac.ru&gt;. </p>
<p> This manual page was written by Petr Sabata &lt;contyk [at] redhat.com&gt;.</p>

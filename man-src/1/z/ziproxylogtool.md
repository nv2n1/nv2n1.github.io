---
title: "ziproxylogtool(1)"
name: "ziproxylogtool"
section: "1"
letter: "z"
url: "/docs/linux/man/1-ziproxylogtool/"
description: "ziproxylogtool – is a low-level log analyser"
---

<p>ziproxylogtool – is a low-level log analyser</p> <h2>SYNOPSIS</h2>
<pre><code>ziproxylogtool [general_options] [filtering_options]</code></pre><h2>DESCRIPTION</h2>
<p><b>ziproxylogtool</b> is a low-level log analyser, its purpose is to be invoked by scripts. It is expected to be reasonably fast and generic.</p>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p> <h2>GENERAL OPTIONS</h2>
<dl> 
<dt><b>-m</b>, <b>--mode</b> mode</dt> 
<dd>Output mode: <pre>&quot;g&quot; - Global stats
&quot;h&quot; - Per host stats (accesses, in_bytes, out_bytes, compression %, hostname)
&quot;f&quot; - Filter mode (filter log entries according to filtering options)</pre> </dd> 
<dt><b>-i</b>, <b>--in-file</b> filename</dt> 
<dd>Input file (Ziproxy log file). If unspecified, uses stdin.</dd> 
<dt><b>-o</b>, <b>--out-file</b> filename</dt> 
<dd>Output file (stats output). If unspecified, uses stdout.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display summarized help</dd>
</dl> <h2>FILTERING OPTIONS</h2>
<p>If omitted, won't apply.</p>
<dl> 
<dt><b>-1</b>, <b>--epoch-min</b> unix_epoch</dt> 
<dd>Filter entries starting from that epoch.</dd> 
<dt><b>-2</b>, <b>--epoch-max</b> unix_epoch</dt> 
<dd>Filter entries older than that epoch.</dd> 
<dt><b>-3</b>, <b>--bytes-in-min</b> bytes</dt> 
<dd>Filter entries which incoming_bytes &gt;= &lt;bytes&gt;</dd> 
<dt><b>-4</b>, <b>--bytes-in-max</b> bytes</dt> 
<dd>Filter entries which incoming_bytes &lt; &lt;bytes&gt;</dd> 
<dt><b>-5</b>, <b>--bytes-out-min</b> bytes</dt> 
<dd>Filter entries which outgoing_bytes &gt;= &lt;bytes&gt;</dd> 
<dt><b>-6</b>, <b>--bytes-out-max</b> bytes</dt> 
<dd>Filter entries which outgoing_bytes &lt; &lt;bytes&gt;</dd> 
<dt><b>-7</b>, <b>--delay-min</b> mili_seconds</dt> 
<dd>Filter entries which delay &gt;= &lt;mili_seconds&gt;</dd> 
<dt><b>-8</b>, <b>--delay-max</b> mili_seconds</dt> 
<dd>Filter entries which delay &lt; &lt;mili_seconds&gt;</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>ziproxy(1)</b></p> <h2>AUTHOR</h2>
<p>ziproxylogtool was written by Daniel Mealha Cabrita.</p>
<p>This manual page was written by Marcos Talau &lt;marcostalau@gmail.com&gt;.</p>

---

title: "raconvert(1)"
name: "raconvert"
section: "1"
letter: "r"
url: "/docs/linux/man/1-raconvert/"
description: "raconvert – convert comma-separated ASCII argus(8) data, to binary argus(8) data."
---

<p><b>raconvert</b> - convert comma-separated ASCII <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data, to binary <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data.</p> <h2>SYNOPSIS</h2>
<pre><code>raconvert -r input -w output</code></pre><h2>DESCRIPTION</h2>
<p><b>Raconvert</b> reads ASCII based files, either CSV, or Json <b>argus</b> data from a file or stdin, and converts the ASCII representation to binary argus format. In order for <b>raconvert</b> to process the data correctly, the file should be created by <b>ra.1</b> like programs, using the &quot;-c &lt;char&gt;&quot; option or the &quot;-M json&quot; mode, to specify the ASCII format. In the case of CSV files, column delimiters can be any non-ambiguous character, and are automatically discovered from the files title string.</p>
<p>In the case of CSV files, because <b>raconvert.1</b> expects the first valid string in the file to be a <b>ra.1</b> column title line, the <b>ra.1</b> program must use the equivalent of the &quot;-L 0&quot; option.</p>
<p>The file can present its column oriented data in any order, and <b>raconvert</b> will accomodate. Duplicate columns on the same line are allowed, but the final value in the resulting argus record with be the last value encountered.</p>
<p><b>raconvert.1</b> can read gzip and bzip2 compressed files, based on the file extension.</p>
 <h2>USES</h2>
<p><b>Raconvert</b> is predominately used for reading ASCII represented archive data. Argus data is routinely converted to ASCII for inspection and archiving, due to the good compressibility offered by gzip and others. Argus data is also converted from binary to ASCII and back to binary, as a routine process to enforce content policies. The conversion, with ASCII inspection ensures that specific data of interest isn't leaked.</p>
 <h2>INVOCATION</h2>
<pre><b>ra</b> -L0 -c , -r argusfile &gt; argus.ascii.csv 
<b>raconvert</b> -r argus.ascii.csv -w argusfile</pre>

<pre><b>ra</b> -M json -r argusfile &gt; argus.json
<b>raconvert</b> -r argus.json -w argusfile</pre>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2024 QoSient. All rights reserved.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ra/">ra</a>(1),</b> <b><a href="/docs/linux/man/5-rarc/">rarc</a>(5),</b> <b><a href="/docs/linux/man/8-argus/">argus</a>(8),</b></p>  <h2>AUTHORS</h2>
<pre>Carter Bullard (carter@qosient.com).</pre>

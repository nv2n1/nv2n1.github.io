---

title: "rasqltimeindex(1)"
name: "rasqltimeindex"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rasqltimeindex/"
description: "rasqltimeindex – read argus(8) data from mysql database."
---

<p><b>rasqltimeindex</b> - read <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data from mysql database.</p> <h2>SYNOPSIS</h2>
<pre><code>rasqltimeindex -r argus.data.file -w mysql://user@host/db</code></pre><h2>DESCRIPTION</h2>
<p><b>Rasqltimeindex</b> index <b>argus</b> data files by time.</p>
<p>The principal function of rasqltimeindex is to provide fast access to indexed argus data files based on time.</p>
<p>Rasqltimeindex, like all ra based clients, supports a number of <b>ra options</b> <b><a href="/docs/linux/man/1-rasqltimeindex/">rasqltimeindex</a>(1)</b> specific options are:</p>
 <h2>RASQLTIMEINDEX SPECIFIC OPTIONS</h2>
<dl> 
<dt><b>-w &lt;mysql://[user[:pass]@]host[:port]/db&gt;</b></dt> 
<dd>Specify the mysql database to use in maintaining the 'Seconds', 'Probe', and 'Filename' database index tables.   </dd>
</dl> <h2>INVOCATION</h2>
<p>This invocation reads <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data from the <i>file</i> argus.file and creates an index of every second in the file in the <i>db</i> database, using the <i>user</i> database account.</p>
<pre> 
   <b>rasqltimeindex</b> -r argus.file -w mysql://user@localhost/db
 </pre>
<p>To take advantage of the speedup provided by the time indexing, use <b>rasql</b> to read the mysql database, with a time filter. This example will read from the database that contains the 'Seconds', 'Probe', and 'Filename' database index tables, and search for all flow records from 00:00:00 - 00:00:25, 20 days ago.</p>
<pre>   <b>rasql</b> -r mysql://user@localhost/db -t -20d+25s
</pre>

 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2024 QoSient. All rights reserved.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ra/">ra</a>(1),</b> <b><a href="/docs/linux/man/1-rasql/">rasql</a>(1),</b> <b><a href="/docs/linux/man/5-rarc/">rarc</a>(5),</b> <b><a href="/docs/linux/man/8-argus/">argus</a>(8),</b></p>
 <h2>AUTHORS</h2>
<pre>Carter Bullard (carter@qosient.com).</pre>

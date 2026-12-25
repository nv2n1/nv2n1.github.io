---

title: "dbilogstrip(1)"
name: "dbilogstrip"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dbilogstrip/"
description: "dbilogstrip – filter to normalize DBI trace logs for diff'ing"
---

<p>dbilogstrip – filter to normalize DBI trace logs for diff'ing</p> <h2>SYNOPSIS</h2>
<p>Read DBI trace file "dbitrace.log" and write out a stripped version to "dbitrace_stripped.log"</p><pre><code>  dbilogstrip dbitrace.log &gt; dbitrace_stripped.log
Run "yourscript.pl" twice, each
    with different sets of arguments, with DBI_TRACE enabled. Filter the output
    and trace through "dbilogstrip" into a
    separate file for each run. Then compare using diff. (This example assumes
    you're using a standard shell.)
  DBI_TRACE=2 perl yourscript.pl ...args1... 2&gt;&amp;1 | dbilogstrip &gt; dbitrace1.log
  DBI_TRACE=2 perl yourscript.pl ...args2... 2&gt;&amp;1 | dbilogstrip &gt; dbitrace2.log
  diff -u dbitrace1.log dbitrace2.log</code></pre><h2>DESCRIPTION</h2>
<p>Replaces any hex addresses, e.g, 0x128f72ce with &quot;0xN&quot;.</p>
<p>Replaces any references to process id or thread id, like &quot;pid#6254&quot; with &quot;pidN&quot;.</p>
<p>So a DBI trace line like this:</p>

<pre>  -&gt; STORE for DBD::DBM::st (DBI::st=HASH(0x19162a0)~0x191f9c8 'f_params' ARRAY(0x1922018)) thr#1800400
</pre>
<p>will look like this:</p>

<pre>  -&gt; STORE for DBD::DBM::st (DBI::st=HASH(0xN)~0xN 'f_params' ARRAY(0xN)) thrN
</pre>

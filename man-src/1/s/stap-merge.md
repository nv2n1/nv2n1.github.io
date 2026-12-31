---

title: "stap-merge(1)"
name: "stap-merge"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stap-merge/"
description: "stap-merge – systemtap per-cpu binary merger"
---

<p>stap-merge – systemtap per-cpu binary merger</p>

 <h2>SYNOPSIS</h2>
<pre><code>stap-merge [ OPTIONS ] [ INPUT FILENAMES ]</code></pre><h2>DESCRIPTION</h2>
<p>The stap-merge executable applies when the -b option has been used while running a <i>stap</i> script. The -b option will generate files per-cpu, based on the timestamp field. Then stap-merge will merge and sort through the per-cpu files based on the timestamp field.</p>
 <h2>OPTIONS</h2>
<p>The systemtap merge executable supports the following options.</p>
<dl> 
<dt><b>-v</b></dt> 
<dd>Verbose mode, displays three extra fields per set of collected data.  </dd>
</dl> <pre><b>[cpu</b>number,<b>sequence</b>number<b>of</b>data,<b>the</b>length<b>of</b>the<b>data</b>set]</pre>
<dl> 
<dt><b>-o</b><i> OUTPUT_FILENAME</i></dt> 
<dd> <p>Specify the name of the file you would like the output to be redirected into. If this option is not specified than the output will be pushed to standard out.</p>  </dd>
</dl> <h2>EXAMPLES</h2> <pre>$ stap -v -b -e 'probe syscall.open { printf(&quot;%s(%d) open\n&quot;,
execname(), pid()) }' 
</pre>
<p>This should result in several <i>stpd_cpu</i> files (each labled with a number representing which cpu the file was produced from).</p>

 <pre>$ stap-merge -v stpd_cpu0 stpd_cpu1
</pre>
<p>Running the stap-merge program in the same directory as the stap script earlier in the example, will produce an ordered sequence of packets with the three part label for each set of data. This result will be pushed through the standard output. An output file could have been specified using the &quot;-o&quot; option.</p>
 <h2>FILES</h2>
<dl> 
<dt>Important files and their corresponding paths can be located in the</dt> 
<dd>stappaths (7) manual page.  </dd>
</dl> <h2>SEE ALSO</h2>
<pre><i>stapprobes</i>(3stap),
<i>stappaths</i>(7),
<i>staprun</i>(8),
<i>stapvars</i>(3stap),
<i>stapex</i>(3stap),
<i>stap-server</i>(8),
<i>gdb</i>(1)
</pre> <h2>BUGS</h2>
<p>Use the Bugzilla link of the project web page or our mailing list. <b>http://sourceware.org/systemtap/</b>,<b>&lt;systemtap@sourceware.org&gt;</b>.</p>

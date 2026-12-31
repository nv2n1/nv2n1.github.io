---

title: "shtool-prop(1)"
name: "shtool-prop"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shtool-prop/"
description: "shtool-prop – GNU shtool propeller processing indication"
---

<p>shtool-prop – GNU shtool propeller processing indication</p> <h2>SYNOPSIS</h2>
<pre><code>shtool prop [-p|--prefix str]</code></pre><h2>DESCRIPTION</h2>
<p>This command displays a processing indication though a running propeller. It is intended to be run at the end of a pipe (&quot;&quot;|&quot;&quot;) sequence where on &quot;stdin&quot; logging/processing information found. For every line on &quot;stdin&quot; the propeller advances one step clock-wise.</p> <h2>OPTIONS</h2>
<p>The following command line options are available.</p>
<dl> 
<dt><b>-p</b>, <b>--prefix</b> <i>str</i></dt> 
<dd>Set a particular prefix <i>str</i> which is displayed in front of the propeller. The default is no prefix string.</dd>
</dl> <h2>EXAMPLE</h2>
<pre> #   shell script
 configure 2&gt;&amp;1 |\
     tee logfile |\
     shtool prop -p &quot;Configuring sources&quot;
</pre> <h2>HISTORY</h2>
<p>The <b>GNU shtool</b> <b>prop</b> command was originally written by Ralf S. Engelschall &lt;rse@engelschall.com&gt; in 1998 for <b>mod_ssl</b>. It was later taken over into <b>GNU shtool</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-shtool/">shtool</a></b>(1).</p>

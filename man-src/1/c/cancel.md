---

title: "cancel(1)"
name: "cancel"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cancel/"
description: "cancel – cancel jobs"
---

<p>cancel – cancel jobs</p> <h2>SYNOPSIS</h2>
<pre><code>cancel [ -h hostname[:port] ] [ -E ] [
    -U username ] [ -a ] [ -u username ] [
    -x ] [ id ] [ destination ] [ destination-id
  ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cancel</b> command cancels print jobs. If no <i>destination</i> or <i>id</i> is specified, the currently printing job on the default destination is canceled.</p> <h2>OPTIONS</h2>
<p>The following options are recognized by <b>cancel</b>:</p>
<dl> 
<dt><b>-a</b></dt> 
<dd>Cancel all jobs on the named destination, or all jobs on all destinations if none is provided.</dd> 
<dt><b>-E</b></dt> 
<dd>Forces encryption when connecting to the server.</dd> 
<dt><b>-h </b><i>hostname</i>[<i>:port</i>]</dt> 
<dd>Specifies an alternate server. Note: This option must occur before all others.</dd> 
<dt><b>-U </b><i>username</i></dt> 
<dd>Specifies the username to use when connecting to the server.</dd> 
<dt><b>-u </b><i>username</i></dt> 
<dd>Cancels jobs owned by <i>username</i>.</dd> 
<dt><b>-x</b></dt> 
<dd>Deletes job data files in addition to canceling.</dd>
</dl> <h2>CONFORMING TO</h2>
<p>Unlike the System V printing system, CUPS allows printer names to contain any printable character except SPACE, TAB, &quot;/&quot;, or &quot;#&quot;. Also, printer and class names are <i>not</i> case-sensitive.</p> <h2>EXAMPLES</h2>
<p>Cancel the current print job:</p>
<pre>    cancel
</pre>
<p>Cancel job &quot;myprinter-42&quot;:</p>
<pre>    cancel myprinter-42
</pre>
<p>Cancel all jobs:</p>
<pre>    cancel -a</pre> <h2>NOTES</h2>
<p>Administrators wishing to prevent unauthorized cancellation of jobs via the <i>-u</i> option should require authentication for Cancel-Jobs operations in <b>cupsd.conf</b>(5).</p> <h2>SEE ALSO</h2>
<p><b>cupsd.conf</b>(5), <b><a href="/docs/linux/man/1-lp/">lp</a></b>(1), <b><a href="/docs/linux/man/8-lpmove/">lpmove</a></b>(8), <b><a href="/docs/linux/man/1-lpstat/">lpstat</a></b>(1), CUPS Online Help (http://localhost:631/help)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020-2024 by OpenPrinting.</p>

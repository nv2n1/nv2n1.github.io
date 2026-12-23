---

title: "lprm(1)"
name: "lprm"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lprm/"
description: "lprm – cancel print jobs"
---

<p>lprm – cancel print jobs</p> <h2>SYNOPSIS</h2>
<pre><code>lprm [ -h hostname[:port] ] [
    -E ] [ -U username ] [ -P
    destination[/instance] ] [ - ] [ job-id(s) ]</code></pre><h2>DESCRIPTION</h2>
<p><b>lprm</b> cancels print jobs that have been queued for printing. If no arguments are supplied, the current job on the default destination is canceled. You can specify one or more job ID numbers to cancel those jobs or use the <i>-</i> option to cancel all jobs.</p> <h2>OPTIONS</h2>
<p>The <b>lprm</b> command supports the following options:</p>
<dl> 
<dt><b>-E</b></dt> 
<dd>Forces encryption when connecting to the server.</dd> 
<dt><b>-P </b><i>destination</i>[<i>/instance</i>]</dt> 
<dd>Specifies the destination printer or class.</dd> 
<dt><b>-U </b><i>username</i></dt> 
<dd>Specifies an alternate username.</dd> 
<dt><b>-h </b><i>server</i>[<i>:port</i>]</dt> 
<dd>Specifies an alternate server. Note: This option must occur before all others.</dd>
</dl> <h2>CONFORMING TO</h2>
<p>The CUPS version of <b>lprm</b> is compatible with the standard Berkeley command of the same name.</p> <h2>EXAMPLES</h2>
<p>Cancel the current job on the default printer:</p>
<pre>    lprm
</pre>
<p>Cancel job 1234:</p>
<pre>    lprm 1234
</pre>
<p>Cancel all jobs:</p>
<pre>    lprm -</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cancel/">cancel</a></b>(1), <b><a href="/docs/linux/man/1-lp/">lp</a></b>(1), <b><a href="/docs/linux/man/1-lpq/">lpq</a></b>(1), <b><a href="/docs/linux/man/1-lpr/">lpr</a></b>(1), <b><a href="/docs/linux/man/1-lpstat/">lpstat</a></b>(1), CUPS Online Help (http://localhost:631/help)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020-2024 by OpenPrinting.</p>

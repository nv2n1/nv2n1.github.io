---

title: "lpq(1)"
name: "lpq"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lpq/"
description: "lpq – show printer queue status"
---

<p>lpq – show printer queue status</p> <h2>SYNOPSIS</h2>
<pre><code>lpq [ -h server[:port] ] [
    -E ] [ -U username ] [ -P
    destination[/instance] ] [ -a ] [ -l
    ] [ +interval ]</code></pre><h2>DESCRIPTION</h2>
<p><b>lpq</b> shows the current print queue status on the named printer. Jobs queued on the default destination will be shown if no printer or class is specified on the command-line.</p>
<p>The <i>+interval</i> option allows you to continuously report the jobs in the queue until the queue is empty; the list of jobs is shown once every <i>interval</i> seconds.</p> <h2>OPTIONS</h2>
<p><b>lpq</b> supports the following options:</p>
<dl> 
<dt><b>-E</b></dt> 
<dd>Forces encryption when connecting to the server.</dd> 
<dt><b>-P </b><i>destination</i>[<b>/</b><i>instance</i>]</dt> 
<dd>Specifies an alternate printer or class name.</dd> 
<dt><b>-U </b><i>username</i></dt> 
<dd>Specifies an alternate username.</dd> 
<dt><b>-a</b></dt> 
<dd>Reports jobs on all printers.</dd> 
<dt><b>-h </b><i>server</i>[<b>:</b><i>port</i>]</dt> 
<dd>Specifies an alternate server. Note: This option must occur before all others.</dd> 
<dt><b>-l</b></dt> 
<dd>Requests a more verbose (long) reporting format.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cancel/">cancel</a></b>(1), <b><a href="/docs/linux/man/1-lp/">lp</a></b>(1), <b><a href="/docs/linux/man/1-lpr/">lpr</a></b>(1), <b><a href="/docs/linux/man/1-lprm/">lprm</a></b>(1), <b><a href="/docs/linux/man/1-lpstat/">lpstat</a></b>(1), CUPS Online Help (http://localhost:631/help)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020-2024 by OpenPrinting.</p>

---

title: "lpstat(1)"
name: "lpstat"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lpstat/"
description: "lpstat – print cups status information"
---

<p>lpstat – print cups status information</p> <h2>SYNOPSIS</h2>
<pre><code>lpstat [ -h hostname[:port] ] [
    -E ] [ -H ] [ -U username ] [ -l ] [
    -W which-jobs ] [ -a [ destination(s) ] ] [
    -c [ class(es) ] ] [ -d ] [ -e ] [ -o [
    destination(s) ] ] [ -p [ printer(s) ] ] [ -r ]
    [ -R ] [ -s ] [ -t ] [ -u [ user(s) ] ] [
    -v [ printer(s) ] ]</code></pre><h2>DESCRIPTION</h2>
<p><b>lpstat</b> displays status information about the current classes, jobs, and printers. When run with no arguments, <b>lpstat</b> will list active jobs queued by the current user.</p> <h2>OPTIONS</h2>
<p>The <b>lpstat</b> command supports the following options:</p>
<dl> 
<dt><b>-E</b></dt> 
<dd>Forces encryption when connecting to the server.</dd> 
<dt><b>-H</b></dt> 
<dd>Shows the server hostname and port.</dd> 
<dt><b>-R</b></dt> 
<dd>Shows the ranking of print jobs.</dd> 
<dt><b>-U </b><i>username</i></dt> 
<dd>Specifies an alternate username.</dd> 
<dt><b>-W </b><i>which-jobs</i></dt> 
<dd>Specifies which jobs to show, &quot;all&quot;, &quot;successful&quot;, &quot;completed&quot; or &quot;not-completed&quot; (the default). This option <i>must</i> appear before the <i>-o</i> option and/or any printer names, otherwise the default (&quot;not-completed&quot;) value will be used in the request to the scheduler.</dd> 
<dt><b>-a </b>[<i>printer(s)</i>]</dt> 
<dd>Shows the accepting state of printer queues. If no printers are specified then all printers are listed.</dd> 
<dt><b>-c </b>[<i>class(es)</i>]</dt> 
<dd>Shows the printer classes and the printers that belong to them. If no classes are specified then all classes are listed.</dd> 
<dt><b>-d</b></dt> 
<dd>Shows the current default destination.</dd> 
<dt><b>-e</b></dt> 
<dd>Shows all available destinations on the local network.</dd> 
<dt><b>-h </b><i>server</i>[<b>:</b><i>port</i>]</dt> 
<dd>Specifies an alternate server. Note: This option must occur before all others.</dd> 
<dt><b>-l</b></dt> 
<dd>Shows a long listing of printers, classes, or jobs.</dd> 
<dt><b>-o </b>[<i>destination(s)</i>]</dt> 
<dd>Shows the jobs queued on the specified destinations. If no destinations are specified all jobs are shown.</dd> 
<dt><b>-p </b>[<i>printer(s)</i>]</dt> 
<dd>Shows the printers and whether they are enabled for printing. If no printers are specified then all printers are listed.</dd> 
<dt><b>-r</b></dt> 
<dd>Shows whether the CUPS server is running.</dd> 
<dt><b>-s</b></dt> 
<dd>Shows a status summary, including the default destination, a list of classes and their member printers, and a list of printers and their associated devices. This is equivalent to using the <i>-d</i>, <i>-c</i>, and <i>-v</i> options.</dd> 
<dt><b>-t</b></dt> 
<dd>Shows all status information. This is equivalent to using the <i>-r</i>, <i>-d</i>, <i>-c</i>, <i>-v</i>, <i>-a</i>, <i>-p</i>, and <i>-o</i> options.</dd> 
<dt><b>-u </b>[<i>user(s)</i>]</dt> 
<dd>Shows a list of print jobs queued by the specified users. If no users are specified, lists the jobs queued by the current user.</dd> 
<dt><b>-v </b>[<i>printer(s)</i>]</dt> 
<dd>Shows the printers and what device they are attached to. If no printers are specified then all printers are listed.</dd>
</dl> <h2>CONFORMING TO</h2>
<p>Unlike the System V printing system, CUPS allows printer names to contain any printable character except SPACE, TAB, &quot;/&quot;, and &quot;#&quot;. Also, printer and class names are <i>not</i> case-sensitive.</p>
<p>The <i>-h</i>, <i>-e</i>, <i>-E</i>, <i>-U</i>, and <i>-W</i> options are unique to CUPS.</p>
<p>The Solaris <i>-f</i>, <i>-P</i>, and <i>-S</i> options are silently ignored.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cancel/">cancel</a></b>(1), <b><a href="/docs/linux/man/1-lp/">lp</a></b>(1), <b><a href="/docs/linux/man/1-lpq/">lpq</a></b>(1), <b><a href="/docs/linux/man/1-lpr/">lpr</a></b>(1), <b><a href="/docs/linux/man/1-lprm/">lprm</a></b>(1), CUPS Online Help (http://localhost:631/help)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020-2024 by OpenPrinting.</p>

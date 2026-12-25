---
title: "cupsdisable(8)"
name: "cupsdisable"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cupsdisable/"
description: "cupsdisable, cupsenable – stop/start printers and classes"
---

<p>cupsdisable, cupsenable – stop/start printers and classes</p> <h2>SYNOPSIS</h2>
<pre><code>cupsdisable [ -E ] [ -U username ] [
    -c ] [ -h server[:port] ] [ -r
    reason ] [ --hold ] destination(s)
  
  cupsenable [ -E ] [ -U username ] [ -c ] [
    -h server[:port] ] [ --release ]
    destination(s)</code></pre><h2>DESCRIPTION</h2>
<p><b>cupsenable</b> starts the named printers or classes while <b>cupsdisable</b> stops the named printers or classes.</p> <h2>OPTIONS</h2>
<p>The following options may be used:</p>
<dl> 
<dt><b>-E</b></dt> 
<dd>Forces encryption of the connection to the server.</dd> 
<dt><b>-U </b><i>username</i></dt> 
<dd>Uses the specified username when connecting to the server.</dd> 
<dt><b>-c</b></dt> 
<dd>Cancels all jobs on the named destination.</dd> 
<dt><b>-h </b><i>server</i>[<b>:</b><i>port</i>]</dt> 
<dd>Uses the specified server and port.</dd> 
<dt><b>--hold</b></dt> 
<dd>Holds remaining jobs on the named printer. Useful for allowing the current job to complete before performing maintenance.</dd> 
<dt><b>-r &quot;</b><i>reason</i><b>&quot;</b></dt> 
<dd>Sets the message associated with the stopped state. If no reason is specified then the message is set to &quot;Reason Unknown&quot;.</dd> 
<dt><b>--release</b></dt> 
<dd>Releases pending jobs for printing. Use after running <b>cupsdisable</b> with the <i>--hold</i> option to resume printing.</dd>
</dl> <h2>CONFORMING TO</h2>
<p>Unlike the System V printing system, CUPS allows printer names to contain any printable character except SPACE, TAB, &quot;/&quot;, or &quot;#&quot;. Also, printer and class names are <i>not</i> case-sensitive.</p>
<p>The System V versions of these commands are <b>disable</b> and <b>enable</b>, respectively. They have been renamed to avoid conflicts with the <b><a href="/docs/linux/man/1-bash/">bash</a></b>(1) built-in commands of the same names.</p>
<p>The CUPS versions of <b>disable</b> and <b>enable</b> may ask the user for an access password depending on the printing system configuration. This differs from the System V versions which require the root user to execute these commands.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-cupsaccept/">cupsaccept</a></b>(8), <b><a href="/docs/linux/man/8-cupsreject/">cupsreject</a></b>(8), <b><a href="/docs/linux/man/1-cancel/">cancel</a></b>(1), <b><a href="/docs/linux/man/1-lp/">lp</a></b>(1), <b><a href="/docs/linux/man/8-lpadmin/">lpadmin</a></b>(8), <b><a href="/docs/linux/man/1-lpstat/">lpstat</a></b>(1), CUPS Online Help (http://localhost:631/help)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020-2024 by OpenPrinting.</p>

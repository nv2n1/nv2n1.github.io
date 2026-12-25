---
title: "lpc(8)"
name: "lpc"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lpc/"
description: "lpc – line printer control program (deprecated)"
---

<p>lpc – line printer control program (deprecated)</p> <h2>SYNOPSIS</h2>
<pre><code>lpc [ command [ parameter(s) ] ]</code></pre><h2>DESCRIPTION</h2>
<p><b>lpc</b> provides limited control over printer and class queues provided by CUPS. It can also be used to query the state of queues.</p>
<p>If no command is specified on the command-line, <b>lpc</b> displays a prompt and accepts commands from the standard input.</p> <h3>COMMANDS</h3>
<p>The <b>lpc</b> program accepts a subset of commands accepted by the Berkeley <b>lpc</b> program of the same name:</p>
<dl> 
<dt><b>exit</b></dt> 
<dd>Exits the command interpreter.</dd> 
<dt><b>help </b>[<i>command</i>]</dt> 
 
<dt><b>? </b>[<i>command</i>]</dt> 
<dd>Displays a short help message.</dd> 
<dt><b>quit</b></dt> 
<dd>Exits the command interpreter.</dd> 
<dt><b>status </b>[<i>queue</i>]</dt> 
<dd>Displays the status of one or more printer or class queues.</dd>
</dl> <h2>NOTES</h2>
<p>This program is deprecated and will be removed in a future feature release of CUPS.</p>
<p>Since <b>lpc</b> is geared towards the Berkeley printing system, it is impossible to use <b>lpc</b> to configure printer or class queues provided by CUPS. To configure printer or class queues you must use the <b><a href="/docs/linux/man/8-lpadmin/">lpadmin</a></b>(8) command or another CUPS-compatible client with that functionality.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cancel/">cancel</a></b>(1), <b><a href="/docs/linux/man/8-cupsaccept/">cupsaccept</a></b>(8), <b><a href="/docs/linux/man/8-cupsenable/">cupsenable</a></b>(8), <b><a href="/docs/linux/man/1-lp/">lp</a></b>(1), <b><a href="/docs/linux/man/8-lpadmin/">lpadmin</a></b>(8), <b><a href="/docs/linux/man/1-lpr/">lpr</a></b>(1), <b><a href="/docs/linux/man/1-lprm/">lprm</a></b>(1), <b><a href="/docs/linux/man/1-lpstat/">lpstat</a></b>(1), CUPS Online Help (http://localhost:631/help)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020-2024 by OpenPrinting.</p>

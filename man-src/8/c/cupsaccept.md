---
title: "cupsaccept(8)"
name: "cupsaccept"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cupsaccept/"
description: "cupsaccept/cupsreject – accept/reject jobs sent to a destination"
---

<p>cupsaccept/cupsreject – accept/reject jobs sent to a destination</p> <h2>SYNOPSIS</h2>
<pre><code>cupsaccept [ -E ] [ -U username ] [
    -h hostname[:port] ] destination(s)
  
  cupsreject [ -E ] [ -U username ] [ -h
    hostname[:port] ] [ -r reason ]
  destination(s)</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cupsaccept</b> command instructs the printing system to accept print jobs to the specified destinations.</p>
<p>The <b>cupsreject</b> command instructs the printing system to reject print jobs to the specified destinations. The <i>-r</i> option sets the reason for rejecting print jobs. If not specified, the reason defaults to &quot;Reason Unknown&quot;.</p> <h2>OPTIONS</h2>
<p>The following options are supported by both <b>cupsaccept</b> and <b>cupsreject</b>:</p>
<dl> 
<dt><b>-E</b></dt> 
<dd>Forces encryption when connecting to the server.</dd> 
<dt><b>-U </b><i>username</i></dt> 
<dd>Sets the username that is sent when connecting to the server.</dd> 
<dt><b>-h </b><i>hostname[:port]</i></dt> 
<dd>Chooses an alternate server.</dd> 
<dt><b>-r </b>&quot;<i>reason</i>&quot;</dt> 
<dd>Sets the reason string that is shown for a printer that is rejecting jobs.</dd>
</dl> <h2>CONFORMING TO</h2>
<p>The <b>cupsaccept</b> and <b>cupsreject</b> commands correspond to the System V printing system commands &quot;accept&quot; and &quot;reject&quot;, respectively. Unlike the System V printing system, CUPS allows printer names to contain any printable character except SPACE, TAB, &quot;/&quot;, or &quot;#&quot;. Also, printer and class names are <i>not</i> case-sensitive.</p>
<p>Finally, the CUPS versions may ask the user for an access password depending on the printing system configuration.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cancel/">cancel</a></b>(1), <b><a href="/docs/linux/man/8-cupsenable/">cupsenable</a></b>(8), <b><a href="/docs/linux/man/1-lp/">lp</a></b>(1), <b><a href="/docs/linux/man/8-lpadmin/">lpadmin</a></b>(8), <b><a href="/docs/linux/man/1-lpstat/">lpstat</a></b>(1), <br/> CUPS Online Help (http://localhost:631/help)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020-2024 by OpenPrinting.</p>

---
title: "tirex-status(1)"
name: "tirex-status"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tirex-status/"
description: "tirex-status – show status of tirex master"
---

<p>tirex-status – show status of tirex master</p> <h2>SYNOPSIS</h2>
<pre><code>tirex-status [OPTIONS]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help message.</dd> 
<dt><b>-o</b>, <b>--once</b></dt> 
<dd>Show status only once, default is to show it once per second.</dd> 
<dt><b>-t</b>, <b>--times</b></dt> 
<dd>Show a table of rendering times by style and zoom level. Implies --once.</dd> 
<dt><b>-n</b>, <b>--numbers</b></dt> 
<dd>Show a table of rendering counts by style and zoom level. Implies --once.</dd> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>Return status in raw JSON format instead of in ANSI coloured human readable form. Implies --once.</dd> 
<dt><b>-e</b>, <b>--extended</b></dt> 
<dd>Show renderer and map config, too.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Reads out the status of the running tirex-master process through shared memory and displays it. The display is formatted for human consumption on a terminal and uses ANSI control codes for colour, unless you specify the --raw option.</p> <h2>DIAGNOSTICS</h2>
<p>tirex-status returns 1 if there was an error, 0 otherwise.</p> <h2>SEE ALSO</h2>
<p>&lt;http://wiki.openstreetmap.org/wiki/Tirex&gt;</p> <h2>AUTHORS</h2>
<p>Frederik Ramm &lt;frederik.ramm@geofabrik.de&gt;, Jochen Topf &lt;jochen.topf@geofabrik.de&gt; and possibly others.</p>

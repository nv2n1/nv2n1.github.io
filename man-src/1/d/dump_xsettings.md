---
title: "dump_xsettings(1)"
name: "dump_xsettings"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dump_xsettings/"
description: "dump_xsettings – prints X11 application settings from an XSETTINGS provider"
---

<p>dump_xsettings – prints X11 application settings from an XSETTINGS provider</p> <h2>SYNOPSIS</h2>
<pre><code>dump_xsettings [options]</code></pre><h2>DESCRIPTION</h2>
<p>The XSETTINGS specification provides a method to notify X11 applications about changes to system settings. <b>dump_xsettings</b> prints an X screen's current settings using <i>xsettingsd</i>(1)'s configuration file format.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a help message and exit.</dd> 
<dt><b>-s</b>, <b>--screen</b>=<i>SCREEN</i></dt> 
<dd>Use the X screen numbered <i>SCREEN</i> (default is 0).</dd>
</dl> <h2>BUGS</h2>
<p><i>https://github.com/derat/xsettingsd/issues</i></p> <h2>SEE ALSO</h2>
<p><i>xsettingsd</i>(1)</p> <h2>AUTHOR</h2>
<p>dump_xsettings was written by Daniel Erat &lt;dan@erat.org&gt;.</p>

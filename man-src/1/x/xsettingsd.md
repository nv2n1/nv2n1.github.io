---
title: "xsettingsd(1)"
name: "xsettingsd"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xsettingsd/"
description: "xsettingsd – provides settings to X11 applications"
---

<p>xsettingsd – provides settings to X11 applications</p> <h2>SYNOPSIS</h2>
<pre><code>xsettingsd [options]</code></pre><h2>DESCRIPTION</h2>
<p>xsettingsd is a daemon that implements the XSETTINGS specification. The typical invocation is from a user's <b>~/.xsession</b> file.</p>
<p>It is intended to be small, fast, and minimally dependent on other libraries. It can serve as an alternative to gnome-settings-daemon for users who are not using the GNOME desktop environment but who still run GTK+ applications and want to configure things such as themes, font antialiasing/hinting, and UI sound effects.</p>
<p>Additional documentation is available at the project's website: <i>https://github.com/derat/xsettingsd</i></p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--config</b>=<i>FILE</i></dt> 
<dd>Load settings from <i>FILE</i> (default is <b>~/.xsettingsd</b>).</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a help message and exit.</dd> 
<dt><b>-s</b>, <b>--screen</b>=<i>SCREEN</i></dt> 
<dd>Use the X screen numbered <i>SCREEN</i> (default of -1 means all screens).</dd>
</dl> <h2>BUGS</h2>
<p><i>https://github.com/derat/xsettingsd/issues</i></p> <h2>EXAMPLE</h2>
<p>Running <i>dump_xsettings</i>(1) while another XSETTINGS daemon, such as <b>gnome-settings-daemon</b>, is already running will print your current settings in <b>xsettingsd</b>'s configuration file format.</p>
<p>Here is a short example <b>~/.xsettingsd</b> file:</p>

<pre>Net/ThemeName &quot;Human&quot;
Xft/Antialias 1
Xft/DPI 100352
Xft/HintStyle &quot;hintfull&quot;
Xft/Hinting 1
Xft/RGBA &quot;none&quot;
Xft/lcdfilter &quot;none&quot;</pre> <h2>SEE ALSO</h2>
<p><i>dump_xsettings</i>(1)</p> <h2>AUTHOR</h2>
<p>xsettingsd was written by Daniel Erat &lt;dan@erat.org&gt;.</p>

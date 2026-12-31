---

title: "dzen2(1)"
name: "dzen2"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dzen2/"
description: "dzen2 – general-purpose messaging and notification for X11"
---

<p>dzen2 – general-purpose messaging and notification for X11</p> <h2>SYNOPSIS</h2>
<pre><code>dzen2 [-v] [-p [seconds]] [-m [v|h]] [-ta &lt;l|c|r&gt;] [-sa &lt;l|c|r&gt;]
[-x &lt;pixel&gt;] [-y &lt;pixel&gt;] [-w &lt;pixel&gt;] [-tw &lt;pixel&gt;] [-u]
[-e &lt;string&gt;] [-l &lt;lines&gt;] [-fn &lt;font&gt;] [-bg &lt;color&gt;]
[-fg &lt;color&gt;] [-xs &lt;screen&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>Dzen</b> is a general-purpose messaging and notification program for X11, desigend to be scriptable in any language and integrate well with window managers like dwm, wmii and xmonad though it will work with any windowmanger.</p>
<p><b>Dzen</b> expects the status message on its standard input, and uses a custom formatting language for colors and several other features (like bar meters and such). See README for detailed usage and scripting instructions.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-fg &lt;color&gt;</b></dt> 
<dd>Set foreground color. The &lt;color&gt; can be specified either as symbolic name (e.g. red, darkgreen, etc.) or as #rrggbb hex-value (e.g. #ffffaa).</dd> 
<dt><b>-bg &lt;color&gt;</b></dt> 
<dd>Set background color (same format as -fg).</dd> 
<dt><b>-fn &lt;font&gt;</b></dt> 
<dd>Set font (using the format of xlsfonts and xfontsel).</dd> 
<dt><b>-ta &lt;l|c|r&gt;</b></dt> 
<dd>Set alignment of title window content: l(eft), c(center) or r(ight).</dd> 
<dt><b>-tw &lt;pixels&gt;</b></dt> 
<dd>Set title window width.</dd> 
<dt><b>-sa &lt;l|c|r&gt;</b></dt> 
<dd>Set alignment of slave window (see <b>-ta</b> ).</dd> 
<dt><b>-l &lt;lines&gt;</b></dt> 
<dd>Number of lines to display in slave window (see (1) in README).</dd> 
<dt><b>-e &lt;event1=action1:option1:...,action2;event2=...&gt;</b></dt> 
<dd>Set up events and actions, eg. responses to mouse clicks (see (2) in README).</dd> 
<dt><b>-m</b></dt> 
<dd>Start up in menu mode (see (3) in README).</dd> 
<dt><b>-u</b></dt> 
<dd>Update contents of title and slave window simultaneously, see (see (4) in README).</dd> 
<dt><b>-p [&lt;timeout&gt;]</b></dt> 
<dd>Persist EOF (optional timeout in seconds).</dd> 
<dt><b>-x &lt;pixels&gt;</b></dt> 
<dd>Set x position on the screen.</dd> 
<dt><b>-y &lt;pixels&gt;</b></dt> 
<dd>Set y position on the screen.</dd> 
<dt><b>-h &lt;pixels&gt;</b></dt> 
<dd>Set line height (defaults to fontheight + 2 pixels).</dd> 
<dt><b>-w &lt;pixels&gt;</b></dt> 
<dd>width</dd> 
<dt><b>-xs &lt;n&gt;</b></dt> 
<dd>Set the Xinerama screen number where dzen should appear.</dd> 
<dt><b>-v</b></dt> 
<dd>Display version information.  </dd>
</dl> <h2>AUTHOR</h2>
<p><b>Dzen2</b> has been written by <b>Robert Manea.</b> This manpage has been written, based on dzen documentation, by Petr Ročkai, for Debian GNU/Linux, but may be used by others. This manpage falls under the same licence as Dzen2 itself, see /usr/share/doc/dzen2/copyright.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dzen2-dbar/">dzen2-dbar</a></b>(1), <b><a href="/docs/linux/man/1-dzen2-gcpubar/">dzen2-gcpubar</a></b>(1), <b><a href="/docs/linux/man/1-dzen2-gdbar/">dzen2-gdbar</a></b>(1), and <b><a href="/docs/linux/man/1-dzen2-textwidth/">dzen2-textwidth</a></b>(1). More detailed documentation (especially on the formatting language of dzen2) is available in /usr/share/doc/dzen2/README.gz.</p>

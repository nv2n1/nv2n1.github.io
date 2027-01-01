---

title: "onboard(1)"
name: "onboard"
section: "1"
letter: "o"
url: "/docs/linux/man/1-onboard/"
description: "onboard – On-screen Keyboard"
---

<p>onboard – On-screen Keyboard</p> <h2>SYNOPSIS</h2>
<pre><code>onboard
[ options ]</code></pre><h2>DESCRIPTION</h2>
<p><b>onboard</b> is an on-screen keyboard that can be useful for tablet PC users, as well as for mobility impaired people.</p>
<p><b>onboard</b> supports macros, easy layout creation and word suggestion.</p>
 <h2>OPTIONS</h2>
<p><b>onboard</b> accepts the following command-line options:</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display a help with all available command line options and exit.</dd> 
<dt><b>-l &lt;LAYOUT&gt;, --layout=&lt;LAYOUT&gt;</b></dt> 
<dd>Layout file (.onboard) or name</dd> 
<dt><b>-t &lt;THEME&gt;, --theme=&lt;THEME&gt;</b></dt> 
<dd>Theme file (.theme) or name</dd> 
<dt><b>-x &lt;X&gt;</b></dt> 
<dd>Window x position</dd> 
<dt><b>-y &lt;Y&gt;</b></dt> 
<dd>Window y position</dd> 
<dt><b>-s &lt;SIZE&gt;, --size=&lt;SIZE&gt;</b></dt> 
<dd>Window size, widthxheight</dd> 
<dt><b>-e, --xid</b></dt> 
<dd>Start in XEmbed mode, e.g. for gnome-screensaver</dd> 
<dt><b>-a, --keep-aspect</b></dt> 
<dd>Keep aspect ratio when resizing the window</dd> 
<dt><b>-d &lt;DEBUG&gt;, --debug=&lt;DEBUG&gt;</b></dt> 
<dd>&lt;DEBUG&gt;={notset|debug|info|warning|error|critical}</dd> 
<dt><b>-m, --allow-multiple-instances</b></dt> 
<dd>Allow multiple Onboard instances</dd> 
<dt><b>-q &lt;QUIRKS&gt;, --quirks=&lt;QUIRKS&gt;</b></dt> 
<dd>Override auto-detection and manually select quirks QUIRKS={metacity|compiz|mutter}</dd> 
<dt><b>--not-show-in=&lt;DESKTOPS&gt;</b></dt> 
<dd>Silently fail to start in the given desktop environments. &lt;DESKTOPS&gt; is a comma-separated list of XDG desktop names, e.g. GNOME for GNOME Shell.</dd> 
<dt><b>-g, --log-learning</b></dt> 
<dd>log all learned text; off by default</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>/usr/share/doc/onboard</b></p> <h2>AUTHOR</h2>
<p>This manual has been written by Mike Gabriel &lt;mike.gabriel@das-netzwerkteam.de&gt; by using the options from Config.py (see COPYING file for authors of options). It is distributed under the GPL-3+ license.</p>

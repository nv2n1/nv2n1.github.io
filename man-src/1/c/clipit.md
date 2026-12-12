---

title: "clipit(1)"
name: "clipit"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clipit/"
description: "ClipIt – Lightweight GTK+ Clipboard Manager"
---

<p> ClipIt &#8211; Lightweight GTK+ Clipboard Manager</p>
<h2>SYNOPSIS</h2>
<p> <code>clipit</code> [<i>OPTION</i>]</p>
<h2>DESCRIPTION</h2>
<p> <code>ClipIt</code> is a lightweight GTK+ clipboard manager. </p>
<p> <code>ClipIt</code> features a clipboard CLI. Unrecognized options and the contents of your standard input get copied to your clipboard. See <code>CLI EXAMPLES</code>.</p>
<h2><code>OPTIONS</code></h2>
<dl>
<dt><code>-?</code>, <code>--help</code></dt>
<dd> Show help options.</dd>
<dt><code>-d</code>, <code>--daemon</code></dt>
<dd> Run as daemon. Use this mode if you just want <code>ClipIt</code> to keep your clipboard and primary contents safe.</dd>
<dt><code>-n</code>, <code>--no-icon</code></dt>
<dd> Do not use status icon.</dd>
<dt><code>-c</code>, <code>--clipboard</code></dt>
<dd> Print clipboard contents.</dd>
<dt><code>-p</code>, <code>--primary</code></dt>
<dd> Print primary contents.</dd></dl>
<h2>NOTES</h2>
<h3>ACTIONS</h3>
<p> <code>ClipIt&#8217;s</code> actions perform commands using the contents of your clipboard. &quot;<code>%s</code>&quot; in the command is replaced with the clipboard contents.</p>
<h3>CLI EXAMPLES</h3>
<dl>
<dt>Put text in the clipboard</dt>
<dd>
&nbsp;echo&nbsp;&quot;copied to clipboard&quot;&nbsp;| clipit<br/>
&nbsp;clipit&nbsp;&quot;copied to clipboard&quot;</dd>
<dt>Put text in the clipboard and print the clipboard contents</dt>
<dd>
&nbsp;echo&nbsp;&quot;copied to clipboard&quot;&nbsp;| clipit -c</dd></dl>
<h3>Hotkeys</h3>
<p>&nbsp;The available hotkey modifiers are&nbsp;&lt;Ctrl&gt;,&nbsp;&lt;Alt&gt;&nbsp;&lt;Shift&gt;,&nbsp;&lt;Release&gt;,&nbsp;&lt;Meta&gt;,&nbsp;&lt;Super&gt;,&nbsp;&lt;Hyper&gt;,&nbsp;&lt;Mod[1-5]&gt;</p>
<h2>SEE ALSO</h2>
<p> Website: <a rel="nofollow" href="http://sourceforge.net/projects/gtkclipit/">http://sourceforge.net/projects/gtkclipit/</a></p>
<h2>AUTHOR</h2>
<p> Maintained by Cristian Henzel &lt;oss [at] rspwn.com&gt;. Forked from parcellite, which was written by Gilberto &quot;Xyhthyx&quot; Miralla &lt;xyhthyx [at] gmail.com&gt;. </p>

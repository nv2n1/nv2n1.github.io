---

title: "clipit(1)"
name: "clipit"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clipit/"
description: "ClipIt – Lightweight GTK+ Clipboard Manager"
---

<p>ClipIt – Lightweight GTK+ Clipboard Manager</p> <h2>SYNOPSIS</h2>
<pre><code>clipit [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p><b>ClipIt</b> is a lightweight GTK+ clipboard manager.</p>
<p><b>ClipIt</b> features a clipboard CLI. Unrecognized options and the contents of your standard input get copied to your clipboard. See <b>CLI EXAMPLES</b>.</p> <h2><b>OPTIONS</b></h2>
<dl> 
<dt><b>-?, <b>--help</b></b></dt> 
<dd>Show help options.</dd> 
<dt><b>-d, <b>--daemon</b></b></dt> 
<dd>Run as daemon. Use this mode if you just want <b>ClipIt</b> to keep your clipboard and primary contents safe.</dd> 
<dt><b>-n, <b>--no-icon</b></b></dt> 
<dd>Do not use status icon.</dd> 
<dt><b>-c, <b>--clipboard</b></b></dt> 
<dd>Print clipboard contents.</dd> 
<dt><b>-p, <b>--primary</b></b></dt> 
<dd>Print primary contents.</dd>
</dl> <h2>NOTES</h2> <h3>ACTIONS</h3>
<p><b>ClipIt's</b> actions perform commands using the contents of your clipboard. &quot;<b>%s</b>&quot; in the command is replaced with the clipboard contents.</p> <h3>CLI EXAMPLES</h3>
<dl> 
<dt>Put text in the clipboard</dt> 
<dd>echo &quot;copied to clipboard&quot; | clipit <br/> clipit &quot;copied to clipboard&quot;</dd> 
<dt>Put text in the clipboard and print the clipboard contents</dt> 
<dd>echo &quot;copied to clipboard&quot; | clipit -c</dd>
</dl> <h3>Hotkeys</h3><p> The available hotkey modifiers are &lt;Ctrl&gt;, &lt;Alt&gt; &lt;Shift&gt;, &lt;Release&gt;, &lt;Meta&gt;, &lt;Super&gt;, &lt;Hyper&gt;, &lt;Mod[1-5]&gt;</p> <h2>SEE ALSO</h2>
<p>Website: https://github.com/CristianHenzel/ClipIt</p> <h2>AUTHOR</h2>
<p>Maintained by Cristian Henzel &lt;oss@rspwn.com&gt;. Forked from parcellite, which was written by Gilberto &quot;Xyhthyx&quot; Miralla &lt;xyhthyx@gmail.com&gt;.</p>

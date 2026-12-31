---

title: "wordview(1)"
name: "wordview"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wordview/"
description: "wordview – displays text contained in MS-Word file in X window"
---

<p>wordview – displays text contained in MS-Word file in X window</p>
 <h2>SYNOPSIS</h2>
<pre><code>wordview [ filename]</code></pre><h2>DESCRIPTION</h2>
<p><b>wordview</b> is simple GUI wrapper around <b><a href="/docs/linux/man/1-catdoc/">catdoc</a></b>(1) which allows to browse through word file interactively. It doesn't allow to edit file, but allows to save plain text representation (or version with some TeX commands) into the file.</p>
<p>If for some reason <b>catdoc</b> doesn't recognize file encoding properly, <b>wordview</b> allows to specify encoding interactively.</p>
 <h2>OPTIONS</h2>
<p><b>wordview</b> supports standard X options, supported by <b><a href="/docs/linux/man/1-wish/">wish</a></b>(1)</p>
 <h2>X RESOURCES</h2>
<p>Following X resources can be used to customize <b>wordview</b>look:</p>

<dl> 
<dt><b>Wordview.Text.Background</b></dt> 
<dd>background color for main window</dd> 
<dt><b>Wordview.Text.Foreground</b></dt> 
<dd>Foreground color for main window</dd> 
<dt><b>Wordview.Text.selectBackground</b></dt> 
<dd>Background color of selected text</dd> 
<dt><b>Wordview.Text.selectForeground</b></dt> 
<dd>Foreground color of selected text</dd> 
<dt><b>Wordview.Text.Font</b></dt> 
<dd>Font to display text. We recommend to use fixed-width font, such as Courier, becouse <b><a href="/docs/linux/man/1-catdoc/">catdoc</a></b>(1) is intended to convert Word into text. Either XLFD font names or Tk-style font specifications like <b>{Courier 12pt}</b> can be used for specifying font. If you use XLFD font names, usage of unicode (iso10646-1) fonts is recommended.</dd> 
<dt><b>Wordview.Text.findMode</b></dt> 
<dd>How to search text. This option can have value either <b>exact</b> or <b>regexp</b> and specifis whether text is searched for exact match or for regular expression by default. This behavoir can be toggled interactively via checkbox in the search dialog.</dd> 
<dt><b>Wordview.Text.findCase</b></dt> 
<dd>This boolean option controls whether search is case-sensitive. Default is no.</dd> 
<dt><b>Wordview.Menu.highlightBackground</b></dt> 
<dd>Background color for highlighted menu item</dd> 
<dt><b>Wordview.Menu.highlightThickness</b></dt> 
 
<dt><b>Wordview.Menu.activeBackground</b></dt> 
<dd>Background color of active menu item.</dd> 
<dt><b>Wordview.Menu.activeBorderWidth</b></dt> 
<dd>Width (in pixels) of border around highlighted menu item. Default is 0, which differs from Tk global default. See <b>options</b>(n) for more details.</dd>
</dl>
<p>A lot of other resource options which affect behavoir of standard Tk widgets can affect wordview. See Tcl/Tk manual pages for more information.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-catdoc/">catdoc</a></b>(1),<b><a href="/docs/linux/man/1-wish/">wish</a></b>(1),<b>options</b>(n)</p>
 <h2>AUTHOR</h2>
<p>Victor Wagner &lt;vitus@45.free.net&gt;.</p>

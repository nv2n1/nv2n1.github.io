---
title: "tk_chooseColor(3)"
name: "tk_choosecolor"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_choosecolor/"
description: "tk_chooseColor – pops up a dialog box for the user to select a color."
---

<p>tk_chooseColor – pops up a dialog box for the user to select a color.</p> <h2>SYNOPSIS</h2>
<p>tk_chooseColor ?option value ...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The procedure <b>tk_chooseColor</b> pops up a dialog box for the user to select a color. The following <i>option-value</i> pairs are possible as command line arguments:</p>
<dl> 
<dt><b>-initialcolor</b> <i>color</i></dt> 
<dd>Specifies the color to display in the color dialog when it pops up. <i>color</i> must be in a form acceptable to the <b>Tk_GetColor</b> function.</dd> 
<dt><b>-parent</b> <i>window</i></dt> 
<dd>Makes <i>window</i> the logical parent of the color dialog. The color dialog is displayed on top of its parent window.</dd> 
<dt><b>-title</b> <i>titleString</i></dt> 
<dd>Specifies a string to display as the title of the dialog box. If this option is not specified, then a default title will be displayed.</dd>
</dl>
<p>If the user selects a color, <b>tk_chooseColor</b> will return the name of the color in a form acceptable to <b>Tk_GetColor</b>. If the user cancels the operation, both commands will return the empty string.</p> <h2>EXAMPLE</h2> <pre>button .b -bg [tk_chooseColor -initialcolor gray -title &quot;Choose color&quot;]</pre> <h2>KEYWORDS</h2>
<p>color, color selection, dialog</p>

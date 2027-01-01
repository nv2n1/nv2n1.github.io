---
title: "Tk::chooseColor(3)"
name: "tk-choosecolor"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-choosecolor/"
description: "Tk::chooseColor – pops up a dialog box for the user to select a color."
---

<p>Tk::chooseColor – pops up a dialog box for the user to select a color.</p> <h2>SYNOPSIS</h2>
<pre><code>$color = $widget-&gt;chooseColor?(-option=&gt;value, ...)?;</code></pre><h2>DESCRIPTION</h2>
<p>The method <b>chooseColor</b> is implemented as a perl wrapper on the core tk &quot;command&quot; <b>tk_chooseColor</b>, and <i>$widget</i><i></i> is passed as the argument to the hidden <b>-parent</b> option. The implementation of internal <b>tk_chooseColor</b> is platform specific, on Win32 it is a native dialog, and on UNIX/X11 it is implemented in terms of Tk::ColorEditor.</p>
<p>The <b>chooseColor</b> method pops up a dialog box for the user to select a color. The following <i>option-value</i> pairs are possible as command line arguments:</p>
<dl> 
<dt><b>-initialcolor</b>=&gt;<i>color</i></dt> 
<dd>Specifies the color to display in the color dialog when it pops up. <i>color</i> must be in a form acceptable to the <b>Tk_GetColor</b> function.</dd> 
<dt><b>-parent</b>=&gt;$widget</dt> 
<dd>Makes $widget the logical parent of the color dialog. The color dialog is displayed on top of its parent window.</dd> 
<dt><b>-title</b>=&gt;<i>titleString</i></dt> 
<dd>Specifies a string to display as the title of the dialog box. If this option is not specified, then a default title will be displayed.</dd>
</dl>
<p>If the user selects a color, <b>tk_chooseColor</b> will return the name of the color in a form acceptable to <b>Tk_GetColor</b>. If the user cancels the operation, the command will return <b>undef</b>.</p> <h2>EXAMPLE</h2>
<pre> $widget-&gt;configure(-fg =&gt; $parent-&gt;chooseColor(-initialcolor =&gt; 'gray',
                                                -title =&gt; &quot;Choose color&quot;));
</pre> <h2>KEYWORDS</h2>
<p>color selection dialog</p>

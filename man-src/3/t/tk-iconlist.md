---
title: "Tk::IconList(3)"
name: "tk-iconlist"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-iconlist/"
description: "Tk::IconList – an icon list widget"
---

<p>Tk::IconList – an icon list widget</p> <h2>SYNOPSIS</h2>
<pre><code>    use Tk::IconList;
    $il = $mw-&gt;IconList(-browsecmd =&gt; sub { ... },
                        -command   =&gt; sub { ... })-&gt;pack;
    $il-&gt;Add($icon1, $text1);
    $il-&gt;Add($icon2, $text2);
    $il-&gt;Arrange;
    ...
    $il-&gt;DeleteAll;</code></pre><h2>DESCRIPTION</h2> <h3>OPTIONS</h3>
<dl> 
<dt>-browsecmd</dt> 
 
<dt>-command</dt> 
 
<dt>-font</dt> 
<dd>-item -foreground|-fg</dd>
</dl> <h3>METHODS</h3>
<dl> 
<dt>DeleteAll</dt> 
<dd>Deletes all the items inside the canvas subwidget and reset the IconList's state.</dd> 
<dt>Add($image, $text)</dt> 
<dd>Adds an icon into the IconList with the designated image and text.</dd> 
<dt>Arrange</dt> 
<dd>Places the icons in a column-major arrangement.</dd> 
<dt>Get</dt> 
<dd>Return the selected item.</dd> 
<dt>Invoke</dt> 
<dd>Gets called when the user invokes the IconList (usually by double-clicking or pressing the Return key) (internal method).</dd> 
<dt>See($tag)</dt> 
<dd>If the item is not (completely) visible, scroll the canvas so that it becomes visible (internal method).</dd>
</dl> <h2>COPYRIGHT</h2>
<p>The original tkfbox.tcl from Tcl/Tk is:</p>
<p>Copyright (c) 1994-1996 Sun Microsystems, Inc.</p>
<p>See the file &quot;license.terms&quot; for information on usage and redistribution of this file, and for a DISCLAIMER OF ALL WARRANTIES.</p>
<p>Translated to Perl/Tk by Slaven Rezic &lt;srezic@cpan.org&gt;.</p> <h2>SEE ALSO</h2>
<p>Tk::FBox.</p>

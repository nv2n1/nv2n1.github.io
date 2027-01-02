---
title: "Tk::ObjEditorDialog(3)"
name: "tk-objeditordialog"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-objeditordialog/"
description: "Tk::ObjEditorDialog – Tk composite widget obj editor popup dialog"
---

<p>Tk::ObjEditorDialog – Tk composite widget obj editor popup dialog</p> <h2>SYNOPSIS</h2>
<pre><code>  use Tk::ObjEditorDialog;
  
  my $editor = $mw-&gt;ObjEditorDialog( caller =&gt; $object, 
                                      direct =&gt; [1|0],
                                      [title=&gt;"windows"]) ;
  $editor -&gt; Show;</code></pre><h2>DESCRIPTION</h2>
<p>This widget is a ObjEditor within a DialogBox widget. I.e. it will appear in its own toplevel window when you invoke the <b>Show()</b> method like the FileDialog widget.</p> <h2>Constructor parameters</h2>
<ul> <li>caller: The ref of the object or hash or array to edit (mandatory).</li> <li>title: the title of the menu created by the editor (optional)</li> <li>direct: Set to 1 if you want to perform direct edition.</li>
</ul> <h2>Method</h2> <h3>Show(grab)</h3>
<p>As in Tk::DialogBox, this method displays the dialog box, until user invokes one of the buttons in the bottom frame. If the grab type is specified in grab, then Show uses that grab; otherwise it uses a local grab. Returns the name of the button invoked.</p> <h2>CAVEATS</h2>
<p>Like Tk::ObjScanner ObjEditor does not detect recursive data structures. It will just keep on displaying the tree until the user gets tired of clicking on the HList items.</p> <h2>AUTHOR</h2>
<p>Dominique Dumont.</p>
<p>Copyright (c) 2001 Dominique Dumont. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), Tk, Tk::HList, Tk::ObjScanner, Tk::ObjEditor, Tk::DialogBox</p>

---
title: "Tk::ObjEditor(3)"
name: "tk-objeditor"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-objeditor/"
description: "Tk::ObjEditor – Tk composite widget Obj editor"
---

<p>Tk::ObjEditor – Tk composite widget Obj editor</p> <h2>SYNOPSIS</h2>
<pre><code>  use Tk::ObjEditor;
  
  my $editor = $mw-&gt;ObjEditor( caller =&gt; $object, 
                                direct =&gt; [1|0],
                                [title=&gt;"windows"]) -&gt; pack ;</code></pre><h2>DESCRIPTION</h2>
<p>This widget provides a GUI to edit the attributes of an object or the elements of a simple hash or array.</p>
<p>The editor is a Tk::ObjScanner with additional function to edit data. The editor can be used in an autonomous way with the &quot;edit_object&quot; function.</p>
<p>When the user double clicks (with left button) on an item, the value of the item will be displayed in the HList.</p>
<p>If the value is a scalar, the scalar will be displayed in the text window. (Which is handy if the value is a multi-line string)</p>
<p>If you use the middle button and the item (either hash, array or scalar) is tied to an object , you will open the object hidden behind the tied variable.</p>
<p>Use the right button of the mouse of an element to modify its value. Depending on the context, you will also be able to delete the element or to add a sub-element.</p>
<p>This may be not clear. If yes, I think that trying this widget will be much clearer than any explanation I can write. So run the Tk widget demo and you'll find the Obj editor demo in the &quot;User Contributed Demonstration&quot; section.</p> <h2>Direct or undirect edit</h2>
<p>As the constructor will pass a reference to the data structure to be edited, the data can be edited :</p>
<dl> 
<dt>not directly</dt> 
<dd>In this case, the data structure is cloned. The widget will edit the cloned version of the data structure. This enable the user to cancel the edition. This means that any reference to the internals of old data structure will stay on the old datastructure and will not be aware of the new values entered with this widget. <p>Unforunately, undirect edition will break if the cloned data structure contains code reference.</p> </dd> 
<dt>directly</dt> 
<dd>In this case, the data structure is not cloned. The edition is performed on the passed reference. Any reference to the internals of old data structure will be updated on-line. The drawback is that the user cannot cancel (or undo) the edition.</dd>
</dl> <h2>Constructor parameters</h2>
<ul> <li>-caller: The ref of the object or hash or array to edit (mandatory).</li> <li>-title: the title of the menu created by the editor (optional)</li> <li>-direct: Set to 1 if you want to perform direct edition.</li>
</ul> <h2>Autonomous widget</h2> <h3>edit_object( data )</h3>
<p>This function is not exported and must be called this way:</p>

<pre>  Tk::ObjEditor::edit_object($data);
</pre>
<p>This function will load Tk and pop up an editor widget. When the user destroy the widget (with &quot;File -&quot; destroy&gt; menu), the user code is resumed.</p> <h2>CAVEATS</h2>
<p>Like Tk::ObjScanner ObjEditor does not detect recursive data structures. It will just keep on displaying the tree until the user gets tired of clicking on the HList items.</p>
<p>ObjEditor cannot edit code reference. The module will break if you try undirect edition of data containing code references.</p> <h2>AUTHOR</h2>
<p>Dominique Dumont (ddumont at cpan.org), Guillaume Degremont.</p> <h2>LICENSE</h2>
<p>Copyright (c) 1997-2004,2007,2014 Dominique Dumont, Guillaume Degremont. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), Tk, Tk::HList, Tk::ObjScanner</p>

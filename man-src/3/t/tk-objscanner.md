---
title: "Tk::ObjScanner(3)"
name: "tk-objscanner"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-objscanner/"
description: "Tk::ObjScanner – a GUI to scan any perl data structure or object"
---

<p>Tk::ObjScanner – a GUI to scan any perl data structure or object</p> <h2>SYNOPSIS</h2>
<pre><code>    # regular use
    use Tk::ObjScanner;
    my $mw  = MainWindow-&gt;new;
    my $scanner1 = $mw-&gt;ObjScanner(
        -caller =&gt; $object,
        -title=&gt;"windows"
    )-&gt;pack;
    my $scanner2 = $mw-&gt;ObjScanner(
        -caller             =&gt; $object,
        -title              =&gt; 'demo setting the scanner options',
        -background         =&gt; 'white',
        -selectbackground   =&gt; 'beige',
        -foldImage          =&gt; $mw-&gt;Photo(-file =&gt; Tk-&gt;findINC('folder.xpm')),
        -openImage          =&gt; $mw-&gt;Photo(-file =&gt; Tk-&gt;findINC('openfolder.xpm')),
        -itemImage          =&gt; $mw-&gt;Photo(-file =&gt; Tk-&gt;findINC('textfile.xpm')),
    )-&gt;pack( -expand =&gt; 1, -fill =&gt; 'both' ) ;
    # non-intrusive scan style
    # user code to produce data
    Tk::ObjScanner::scan_object($mydata) ;
    # resume user code</code></pre><h2>DESCRIPTION</h2>
<p>The scanner provides a GUI to scan the attributes of an object. It can also be used to scan the elements of a hash or an array.</p>
<p>This widget can be used as a regular widget in a Tk application or can be used as an autonomous popup widget that will display the content of a data structure. The latter is like a call to a graphical Data::Dumper. The scanner can be used in an autonomous way with the &quot;scan_object&quot; function.</p>
<p>The scanner is a composite widget made of a menubar and Tk::HList. This widget acts as a scanner to the object (or hash ref) passed with the 'caller' parameter. The scanner will retrieve all keys of the hash/object and insert them in the HList.</p>
<p>When the user double clicks on a key, the corresponding value will be added in the HList.</p>
<p>If the value is a multi-line scalar, the scalar will be displayed in a popup text window. Code ref will be deparsed and shown also in the pop-up window.</p>
<p>Tied scalar, hash or array internal can also be scanned by clicking on the <i>middle</i> button to open them.</p>
<p>Weak references are recognized (See WeakRef for details)</p> <h2>Autonomous widget</h2> <h3>scan_object( data )</h3>
<p>This function is not exported and must be called this way:</p>

<pre>  Tk::ObjScanner::scan_object($data);
</pre>
<p>This function will load Tk and pop up a scanner widget. When the user destroy the widget (with &quot;File -&quot; destroy&gt; menu), the user code is resumed.</p> <h2>Constructor parameters</h2>
<dl> 
<dt>&quot;caller&quot;</dt> 
<dd>The ref of the object or hash or array to scan (mandatory). (you can also use '&quot;-caller&quot;')</dd> 
<dt>&quot;-title&quot;</dt> 
<dd>The title of the menu created by the scanner (optional)</dd> 
<dt>&quot;-background&quot;</dt> 
<dd>The background color for subwidgets (optional)</dd> 
<dt>&quot;-selectbackground&quot;</dt> 
<dd>The select background color for HList (optional)</dd> 
<dt>&quot;-itemImage&quot;</dt> 
<dd>The image for a scalar item (optional, default 'file.xbm')</dd> 
<dt>&quot;-foldImage&quot;</dt> 
<dd>The image for a composite item (array or hash) when closed (optional, default 'folder.xbm')</dd> 
<dt>&quot;-openImage&quot;</dt> 
<dd>The image for a composite item (array or hash) when open (optional, default 'openfolder.xbm')</dd> 
<dt>&quot;-show_menu&quot;</dt> 
<dd>ObjScanner can feature a menu with 'reload' button, 'show tied info'. (optional default 0).</dd> 
<dt>&quot;-destroyable&quot;</dt> 
<dd>If set, a menu entry will allow the user to destroy the scanner widget. (optional, default 1) . You may want to set this parameter to 0 if the destroy can be managed by a higher level object. This parameter is ignored if show_menu is unset.</dd> 
<dt>&quot;-destroy_label&quot;</dt> 
<dd>Label to be used for &quot;destroy&quot; menu entry.</dd> 
<dt>&quot;-show_tied&quot;</dt> 
<dd>If set, will indicate if a variable is a tied variable. You can see the internal data of the tied variable by double clicking on the middle button. (default 1)</dd>
</dl> <h2>WIDGET-SPECIFIC METHODS</h2> <h3>updateListBox</h3>
<p>Update the keys of the listbox. This method may be handy if the scanned object wants to update the listbox of the scanner when the scanned object gets new attributes.</p> <h2>CAVEATS</h2>
<p>The name of the widget is misleading as any data (not only object) may be scanned. This widget is in fact a DataScanner.</p>
<p>ObjScanner may fail if an object involves a lot of internal perl magic. In this case, I'd be glad to hear about and I'll try to fix the problem.</p>
<p>ObjScanner does not detect recursive data structures. It will just keep on displaying the tree until the user gets tired of clicking on the HList items.</p>
<p>The icon used for tied scalar changes from scalar icon to folder icon when opening the object hidden behind the tied scalar (using the middle button). I sure could use a better icon for tied items. (hint hint)</p> <h2>THANKS</h2>
<p>To Rudi Farkas for all the improvements provided to ObjScanner.</p>
<p>To Slaven Rezic for:</p>
<dl> 
<dt>•</dt> 
<dd>The idea to use B::Deparse to view code ref.</dd>
</dl> <h2>CONTRIBUTORS</h2>
<p>Many thanks to Achim Bohnet for all the tests, patches (and reports) he made. Many improvements were made thanks to his efforts.</p>
<p>Thanks to Rudi Farkas for the 'watch' patch.</p>
<p>Thanks to heytitle for the documentation fixes</p> <h2>AUTHOR</h2>
<p>Dominique Dumont, ddumont@cpan.org</p> <h2>SEE ALSO</h2>
<p>perl, Tk, Tk::HList, B::Deparse, data_viewer</p>

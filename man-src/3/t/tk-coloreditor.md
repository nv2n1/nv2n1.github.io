---
title: "Tk::ColorEditor(3)"
name: "tk-coloreditor"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-coloreditor/"
description: "Tk::ColorEditor – a general purpose Tk widget Color Editor"
---

<p>Tk::ColorEditor – a general purpose Tk widget Color Editor</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tk::ColorEditor;
   $cref = $mw-&gt;ColorEditor(-title =&gt; $title, -cursor =&gt; @cursor);
   $cref-&gt;Show;</code></pre><h2>DESCRIPTION</h2>
<p>ColorEditor is implemented as an object with various methods, described below. First, create your ColorEditor object during program initialization (one should be sufficient), and then configure it by specifying a list of Tk widgets to colorize. When it's time to use the editor, invoke the <b>Show()</b> method.</p>
<p>ColorEditor allows some customization: you may alter the color attribute menu by adding and/or deleting menu items and/or separators, turn the status window on or off, alter the configurator's list of color widgets, or even supply your own custom color configurator callback.</p>
<dl> 
<dt>1.</dt> 
<dd>Call the constructor to create the editor object, which in turn returns a blessed reference to the new object:  <pre>   use Tk::ColorEditor;
   $cref = $mw-&gt;ColorEditor(
       -title  =&gt; $title,
       -cursor =&gt; @cursor,
   );
      mw     - a window reference, usually the result of a MainWindow-&gt;new
               call.  As the default root of a widget tree, $mw and all
               descendant widgets at object-creation-time are configured
               by the default color configurator procedure.  (You probably
               want to change this though or you might end up colorizing
               ColorEditor!)
      title  - Toplevel title, default = ' '.
      cursor - a valid Tk '-cursor' specification (default is
               'top_left_arrow').  This cursor is used over all ColorEditor
               &quot;hot spots&quot;.
    </pre> </dd> 
<dt>2.</dt> 
<dd>Invoke the <b>configure()</b> method to change editor characteristics:  <pre>   $cref-&gt;configure(-option =&gt; value, ..., -option-n =&gt; value-n);
      options:
        -command             : a callback to a  `set_colors' replacement.
        -widgets             : a reference to a list of widget references
                               for the color configurator.
        -display_status      : TRUE IFF display the ColorEditor status
                               window when applying colors.
        -add_menu_item       : 'SEP', or a color attribute menu item.
        -delete_menu_item    : 'SEP', a color attribute menu item, or color
                               attribute menu ordinal.
   For example:
      $cref-&gt;configure(-delete_menu_item   =&gt; 3,
          -delete_menu_item   =&gt; 'disabledforeground',
          -add_menu_item      =&gt; 'SEP',
          -add_menu_item      =&gt; 'New color attribute',
          -widgets            =&gt; [$ce, $qu, $f2b2],
          -widgets            =&gt; [$f2-&gt;Descendants],
          -command            =&gt; [\&amp;my_special_configurator, some, args ]
      );
    </pre> </dd> 
<dt>3.</dt> 
<dd>Invoke the <b>Show()</b> method on the editor object, say, by a button or menu press:  <pre>   $cref-&gt;Show;
    </pre> </dd> 
<dt>4.</dt> 
<dd>The cget(-widgets) method returns a reference to a list of widgets that are colorized by the configurator. Typically, you add new widgets to this list and then use it in a subsequent <b>configure()</b> call to expand your color list.  <pre>   $cref-&gt;configure(
       -widgets =&gt; [
           @{$Filesystem_ref-&gt;cget(-widgets)}, @{$cref-&gt;cget(-widgets)},
       ]
   );
    </pre> </dd> 
<dt>5.</dt> 
<dd>The <b>delete_widgets()</b> method expects a reference to a list of widgets which are then removed from the current color list.  <pre>   $cref-&gt;delete_widgets($OBJTABLE{$objname}-&gt;{'-widgets'})
    </pre> </dd>
</dl> <h2>AUTHORS</h2>
<p>Stephen O. Lidie, Lehigh University Computing Center. 95/03/05 lusol@Lehigh.EDU</p>
<p>Many thanks to Guy Decoux (decoux@moulon.inra.fr) for doing the initial translation of tcolor.tcl to TkPerl, from which this code has been derived.</p>

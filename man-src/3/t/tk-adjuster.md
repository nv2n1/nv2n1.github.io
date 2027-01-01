---
title: "Tk::Adjuster(3)"
name: "tk-adjuster"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-adjuster/"
description: "Tk::Adjuster – Allow size of packed widgets to be adjusted by user"
---

<p>Tk::Adjuster – Allow size of packed widgets to be adjusted by user</p> <h2>SYNOPSIS</h2>
<pre><code>use Tk::Adjuster;
$adjuster = $widget-&gt;Adjuster(?options?);</code></pre><h2>WIDGET-SPECIFIC OPTIONS</h2>
<dl> 
<dt>Name: <b>restore</b></dt> 
 
<dt>Class: <b>Restore</b></dt> 
 
<dt>Switch: <b>-restore</b></dt> 
<dd>Specifies a boolean value that determines whether the Adjuster should forcibly attempt to make room for itself (by reducing the size of its managed widget) when it is unmapped (for example, due to a size change in a top level window). The default value is 1.</dd> 
<dt>Name: <b>side</b></dt> 
 
<dt>Class: <b>Side</b></dt> 
 
<dt>Switch: <b>-side</b></dt> 
<dd>Specifies the side on which the managed widget lies relative to the Adjuster. In conjunction with the pack geometry manager, this relates to the side of the master against which the managed widget and the Adjuster are packed. Must be <b>left</b>, <b>right</b>, <b>top</b>, or <b>bottom</b>. Defaults to <b>top</b>.</dd> 
<dt>Name: <b>widget</b></dt> 
 
<dt>Class: <b>Widget</b></dt> 
 
<dt>Switch: <b>-widget</b></dt> 
<dd>Specifies the widget which is to be managed by the Adjuster.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tk::Adjuster</b> is a Frame containing a &quot;line&quot; and a &quot;blob&quot;.</p>
<p>Dragging with Mouse Button-1 results in a line being dragged to indicate new size. Releasing Button-1 submits GeometryRequests on behalf of the managed widget which will cause the packer to change the widget's size.</p>
<p>If Drag is done with Shift button down, then GeometryRequests are made in &quot;real time&quot; so that text-flow effects can be seen, but as a lot more work is done behaviour may be sluggish.</p>
<p>If widget is packed with -side =&gt; left or -side =&gt; right then width is adjusted. If packed -side =&gt; top or -side =&gt; bottom then height is adjusted.</p>
<p><b>packPropagate</b> is turned off for the master window to prevent adjustment changing overall window size. Similarly <b>packPropagate</b> is turned off for the managed widget if it has things packed inside it. This is so that the GeometryRequests made by <b>Tk::Adjuster</b> are not overridden by pack.</p>
<p>In addition, the managed widget is made non-expandable to prevent the geometry manager reallocating freed space in the master back to the managed widget. Note however that expansion is turned off only after the Adjuster is mapped, which allows the managed widget to expand naturally on window creation.</p>
<p>The Tk::Widget method, <b>packAdjust</b>, calls pack on the widget, then creates an instance of <b>Tk::Adjuster</b>, and packs that &quot;after&quot; the widget. Its use has two disadvantages however: the Adjuster widget is not made available to the caller, and options cannot be set on the Adjuster. For these reasons, the Tk::Adjuster method, <b>packAfter</b> is preferred, but <b>packAdjust</b> is retained for backwards compatibility.</p> <h2>WIDGET METHODS</h2>
<dl> 
<dt><i>$adjuster</i><i></i>-&gt;<b>packAfter</b>(<i>managed_widget, ?pack_options?</i>)</dt> 
<dd>This command configures the Adjuster's <b>-widget</b> and <b>-side</b> options respectively to <i>managed_widget</i> and the <b>-side</b> value specified in <i>pack_options</i> (<b>top</b> if not specified). It then packs the Adjuster after <i>managed_widget</i>, with <b>-fill</b> set to <b>x</b> or <b>y</b> as appropriate.</dd> 
<dt><i>$adjuster</i><i></i>-&gt;<b>packForget</b><i>?(boolean)?</i></dt> 
<dd>This command calls <b>Tk::Widget::packForget</b> on the Adjuster. If a parameter is provided and it has a true boolean value, then <b>packForget</b> is also called on the managed widget.</dd> 
<dt><i>$adjuster</i><i></i>-&gt;<b>slave</b></dt> 
<dd>This command returns the value <i>$adjuster</i><i></i>-&gt;<i>cget('-widget')</i>, ie. the reference to the managed widget.</dd>
</dl> <h2>EXAMPLES</h2>
<p><b>Using an Adjuster to separate two widgets, whereby the left widget</b> <b>is managed, and right widget expands to fill space on a window resize</b></p>
<p>a) Using packAfter (preferred interface)</p>

<pre>  use Tk;
  use Tk::Adjuster;
  my $f = MainWindow-&gt;new;
  my $lst1 = $f-&gt;Listbox();
  my $adj1 = $f-&gt;Adjuster();
  my $lst2 = $f-&gt;Listbox();
  my $side = 'left';
  $lst1-&gt;pack(-side =&gt; $side, -fill =&gt; 'both', -expand =&gt; 1);
  $adj1-&gt;packAfter($lst1, -side =&gt; $side);
  $lst2-&gt;pack(-side =&gt; $side, -fill =&gt; 'both', -expand =&gt; 1);
  MainLoop;
</pre>
<p>b) Using packAdjust</p>

<pre>  use Tk;
  use Tk::Adjuster;
  my $f = MainWindow-&gt;new;
  my $lst1 = $f-&gt;Listbox();
  my $lst2 = $f-&gt;Listbox();
  my $side = 'left';
  $lst1-&gt;packAdjust(-side =&gt; $side, -fill =&gt; 'both');
  $lst2-&gt;pack      (-side =&gt; $side, -fill =&gt; 'both', -expand =&gt; 1);
  MainLoop;
</pre>
<p>c) Using the standard Tk::Widget::pack</p>

<pre>  use Tk;
  use Tk::Adjuster;
  my $f = MainWindow-&gt;new;
  my $side = 'left';
  my $lst1 = $f-&gt;Listbox();
  my $adj  = $f-&gt;Adjuster(-widget =&gt; $lst1, -side =&gt; $side);
  my $lst2 = $f-&gt;Listbox();
  $lst1-&gt;pack(-side =&gt; $side, -fill =&gt; 'both', -expand =&gt; 1);
  $adj-&gt;pack (-side =&gt; $side, -fill =&gt; 'y');
  $lst2-&gt;pack(-side =&gt; $side, -fill =&gt; 'both', -expand =&gt; 1);
  MainLoop;
</pre>
<p>Changing the above examples so that $side has the value 'right' means the left widget expands to fill space on a window resize.</p>
<p>Changing the above examples so that $side has the value 'top' produces a testcase with a horizontal Adjuster. Here the bottom widget expands to fill space on a window resize. Packing to the 'bottom' makes the top widget expand to fill space on window resize.</p>
<p><b>Using -restore =&gt; 0 for multiple columns</b></p>
<p>In the case of multiple columns (or rows) the &quot;restore&quot; functionality of the Adjuster can be inconvenient. When the user adjusts the width of one column and thereby pushes the Adjuster of another column off the window, this adjuster tries to restore itself by reducing the size of its managed widget. This has the effect that column widths shrink; and the original size is not restored when the user reverses the originating change. The <b>-restore</b> option can be used to turn off this functionality. (It makes some sense, however, to leave <b>-restore</b> turned on for the first-packed Adjuster, so that at least one Adjuster always remains visible.)</p>

<pre>  use Tk;
  use Tk::Adjuster;
  my $f = MainWindow-&gt;new;
  my $lst1 = $f-&gt;Listbox();
  my $adj1 = $f-&gt;Adjuster();
  my $lst2 = $f-&gt;Listbox();
  my $adj2 = $f-&gt;Adjuster(-restore =&gt; 0);
  my $lst3 = $f-&gt;Listbox();
  my $side = 'left';
  $lst1-&gt;pack(-side =&gt; $side, -fill =&gt; 'both', -expand =&gt; 1);
  $adj1-&gt;packAfter($lst1, -side =&gt; $side);
  $lst2-&gt;pack(-side =&gt; $side, -fill =&gt; 'both', -expand =&gt; 1);
  $adj2-&gt;packAfter($lst2, -side =&gt; $side);
  $lst3-&gt;pack(-side =&gt; $side, -fill =&gt; 'both', -expand =&gt; 1);
  MainLoop;
</pre> <h2>BUGS</h2>
<p>It is currently not possible to configure the appearance of the Adjuster. It would be nice to be able to set the width and relief of the Adjuster &quot;line&quot; and the presence/absence of the &quot;blob&quot; on the Adjuster.</p>
<p>Tk::Adjuster works theoretically with the grid geometry manager but there are currently some problems which seem to be due to bugs in grid:</p>

<pre>  a) There's never an Unmap event for the adjuster, so the &quot;restore&quot;
     functionality has no effect.
  b) After adjusting, widgets protrude into the border of the master.
  c) grid('Propagate', 0) on MainWindow has no effect - window shrinks/grows
     when widgets are adjusted.
  d) Widgets shuffle to correct position on startup
</pre>

---
title: "Curses::Widgets::ListBox::MultiColumn(3)"
name: "curses-widgets-listbox-multicolumn"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curses-widgets-listbox-multicolumn/"
description: "Curses::Widgets::ListBox::MultiColumn – Multi-Column List Box Widgets"
---

<p>Curses::Widgets::ListBox::MultiColumn – Multi-Column List Box Widgets</p> <h2>MODULE VERSION</h2>
<p>$Id: MultiColumn.pm,v 0.1 2002/11/14 01:28:49 corliss Exp corliss $</p> <h2>SYNOPSIS</h2>
<pre><code>  use Curses::Widgets::ListBox::MultiColumn;
  $lb = Curses::Widgets::ListBox::MultiColumn-&gt;new({
    COLUMNS     =&gt; [0, 5, 10, 3, 3],
    LISTITEMS   =&gt; [@list],
    });
  $lb-&gt;draw($mwh, 1);
  See the Curses::Widgets pod for other methods.</code></pre><h2>REQUIREMENTS</h2>
<dl> 
<dt>Curses</dt> 
 
<dt>Curses::Widgets</dt> 
 
<dt>Curses::Widgets::ListBox</dt> 

</dl> <h2>DESCRIPTION</h2>
<p>Curses::Widgets::ListBox::MultiColumn is an extension of the standard Curses::Widgets::ListBox that allows a list of columns, with each column a specified width.</p> <h2>METHODS</h2> <h3>new (inherited from Curses::Widgets)</h3>
<pre>  $tm = Curses::Widgets::ListBox-&gt;new({
    COLUMNS     =&gt; [0, 5, 10, 3, 3],
    LISTITEMS   =&gt; [@list],
    HEADERS     =&gt; [@headers],
    HEADERCOLFG =&gt; 'white',
    HEADERCOLBG =&gt; 'green',
    BIGHEADER   =&gt; 1,
    });
</pre>
<p>All of the same key values apply here as they do for the parent class Curses::Widgets::ListBox. In addition, the following new keys are defined:</p>

<pre>  Key           Default   Description
  ============================================================
  COLUMNS            []   Column widths
  LISTITEMS          []   List of list values
  HEADERS            []   Column header labels
  HEADERFGCOL     undef   Header foreground colour
  HEADERBGCOL     undef   Header background colour
  BIGHEADER           0   Use more graphics for the header
  KEYINDX             0   Index of key column
</pre>
<p>If headers are defined but one or both of the header colours are not, then they will default to the widget fore and background.</p>
<p><b>NOTE</b>: Headers take up more lines in addition to the border (one line for the normal, small header, two lines for the larger). You need to take that into account when setting the geometry. If no labels are passed in the HEADERS array, no space will be used for the headers.</p>
<p>The <b>KEYINDX</b> value is currently only used to match keystrokes against for quick navigation.</p> <h3>draw</h3>
<pre>  $lb-&gt;draw($mwh, 1);
</pre>
<p>The draw method renders the list box in its current state. This requires a valid handle to a curses window in which it will render itself. The optional second argument, if true, will cause the field's text cursor to be rendered as well.</p> <h2>HISTORY</h2>
<dl> 
<dt>1999/12/29 -- Original list box widget in functional model</dt> 
 
<dt>2001/07/05 -- First incarnation in OO architecture</dt> 

</dl> <h2>AUTHOR/COPYRIGHT</h2>
<p>(c) 2001 Arthur Corliss (corliss@digitalmages.com)</p>

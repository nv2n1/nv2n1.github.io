---
title: "Tk::TableMatrix::Spreadsheet(3)"
name: "tk-tablematrix-spreadsheet"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-tablematrix-spreadsheet/"
description: "Tk::TableMatrix::Spreadsheet – Table Display with Spreadsheet-like bindings."
---

<p>Tk::TableMatrix::Spreadsheet – Table Display with Spreadsheet-like bindings.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Tk;
  use Tk::TableMatrix::Spreadsheet;
  my $t = $top-&gt;Scrolled('Spreadsheet',
    -rows =&gt; 21, -cols =&gt; 11, 
    -width =&gt; 6, -height =&gt; 6,
    -titlerows =&gt; 1, -titlecols =&gt; 1,
    -variable =&gt; $arrayVar,
    -selectmode =&gt; 'extended',
    -bg =&gt; 'white',
  );</code></pre><h2>DESCRIPTION</h2>
<p>Tk::TableMatrix::Spreadsheet is a Tk::TableMatrix-derived widget that implements some bindings so the resulting widget behaves more like a spreadsheet.</p>
<p><b>Bindings Added:</b></p>
<ul> <li>Row/Col resize handles appear when the cursor is placed over a row/col border line in the rol/col title area. <p>Dragging these handles will resize the row or column. If multiple rows or columns are selected, then the new row/col size will apply to all row/cols selected.</p> <p>Note: With the base Tk::TableMatrix, it is possible to resize the row/cols by dragging on any cell border. To be more spreadsheet-like, Tk::TableMatrix::Spreadsheet defaults to enable row/col resizing only thru the title row/col dragging. To override this default behavior, set the -resizeborder option to 'both' at startup.</p> </li> <li>A popup menu for row/col insert/delete appears when the mouse is right-clicked in the row/col title areas.</li> <li>Cells activate (i.e. the contents become edit-able) only when the cell is double-clicked or the F2 button is pressed. The default Tk::TableMatrix behavior is for the cell to be activated when the cell is single-clicked.</li> <li>The Escape key causes any changes made to a cell to be canceled and the current selection cleared.</li> <li>The return key causes the the current cell to move down.</li> <li>The tab (or shift tab) key causes the current cell to be moved to the right (left).</li> <li>The delete key will delete the current selection, if no cell is currently active.</li> <li>The Mouse button 2 (middle button) paste from the PRIMARY. (Control-v pastes from the clipboard).</li>
</ul> <h2>Additional Information</h2>
<p>Widget methods, options, etc, are inherited from the Tk::TableMatrix widget. See its docs for additional information.</p>

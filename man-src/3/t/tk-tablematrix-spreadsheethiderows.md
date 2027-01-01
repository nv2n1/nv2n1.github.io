---
title: "Tk::TableMatrix::SpreadsheetHideRows(3)"
name: "tk-tablematrix-spreadsheethiderows"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-tablematrix-spreadsheethiderows/"
description: "Tk::TableMatrix::SpreadsheetHideRows – Table Display with selectable hide/un-hide of rows"
---

<p>Tk::TableMatrix::SpreadsheetHideRows – Table Display with selectable hide/un-hide of rows</p> <h2>SYNOPSIS</h2>
<pre><code>  use Tk;
  use Tk::TableMatrix::SpreadsheetHideRows
  my $t = $top-&gt;Scrolled('SpreadsheetHideRows', 
    -selectorCol =&gt; 3,
    -expandData =&gt; $hashRef,
    -rows =&gt; 21, -cols =&gt; 11, 
    -width =&gt; 6, -height =&gt; 6,
    -titlerows =&gt; 1, -titlecols =&gt; 1,
    -variable =&gt; $arrayVar,
    -selectmode =&gt; 'extended',
    -resizeborders =&gt; 'both',
    -bg =&gt; 'white',
  );</code></pre><h2>DESCRIPTION</h2>
<p>Tk::TableMatrix::SpreadsheetHideRows is a Tk::TableMatrix::Spreadsheet-derived widget that implements a Spreadsheet-like display of tabular information, where some of the rows in the table can be expanded/hidden by clicking a '+/-' selector in the row. This can be used to display top-level information in a table, while allowing the user to expand certain table rows to view detail-level information.</p>
<p>See demos/SpreadsheetHideRows in the source distribution for a simple example of this widget</p> <h2>Widget-specific Options</h2>
<p>In addition the standard Tk::TableMatrix widget options. The following options are implemented:</p>
<dl> 
<dt>-selectorCol</dt> 
<dd>Column number where the +/- selector will appear. Clicking on the +/- selector will expand/hide the detail information in the table for a particular row.</dd> 
<dt>-selectorColWidth</dt> 
<dd>Width of the column used to display the +/- selector. Defaults to 2</dd> 
<dt>-expandData</dt> 
<dd>Hash ref defining the detail-level data displayed when a row is expanded (by clicking the +/- selector). This hash ref should have the following structure:  <pre>  $expandData = {  
        row1 =&gt; {  tag  =&gt; 'detailDataTag',
                   data =&gt; $detailData,
                   spans=&gt; $spanData,
                   expandData =&gt; $subLevelData
                },
        row2 =&gt; { 
           .
           .
  }
  
  Where: 
    row1, row2, ...         Row numbers that will be expandable.
    tag =&gt; 'detailDataTag'  Tag name that will be applied to the detail data.
                            (optional)
    $detailData              2D Array of detail-data to be displayed when 
                             the row is expanded.
                             e.g. [ [ r1c1, r1c2, r1c3 ],
                                    [ r2c1, r2c2, r2,c3] ]
    $spans                   1D array of span information (optional) to be 
                             used for display of the detail information.
                             e.g.  [ col2 =&gt;  &quot;rows,cols&quot;, col4 =&gt;  &quot;rows,cols&quot;, ... ]
    $subLevelData            Optional Recursive expandData used to hold detail-data of detail-data.
    </pre> </dd>
</dl> <h2>MEMBER DATA</h2>
<p>The following items are stored as member data</p>
<dl> 
<dt>defaultCursor</dt> 
<dd>Name of the mouse cursor pointer that is used for normal (i.e. non-title, non-indicator) cells in the widget. This is set to the value of the $widget-&gt;cget(-cursor) option when the widget is created.</dd> 
<dt>indRowCols</dt> 
<dd>Hash ref of Row/Cols indexes where there are indicators stores. This is a quick lookup hash built from <i>_expandData</i>.</dd> 
<dt>_expandData</dt> 
<dd>Internal version of the <i>expandData</i> hash. Any sub-detail data (i.e. expand data that is at lower levels of <i>expandData</i>) that is visible is placed at the top level of this hash, for keeping track of the visible <i>expandData</i>.</dd>
</dl> <h2>Widget Methods</h2>
<p>In addition the standard Tk::TableMatrix widget method. The following methods are implemented:</p> <h3>showDetail</h3>
<p>Shows (i.e. expands the table) the detail data for a given row. This method is called when a user clicks on an indicator that is not already expanded.</p>
<p><b>Usage:</b></p>

<pre> $widget-&gt;showDetail($row);  
 
 # Shows the detail data for row number $row
</pre> <h3>hideDetail</h3>
<p>Hides the detail data for a given row. This method is called when a user clicks on an indicator that is already expanded.</p>
<p><b>Usage:</b></p>

<pre> $widget-&gt;hideDetail($row);  
 
 # Hides the detail data for row number $row
</pre>

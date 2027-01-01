---
title: "Excel::Writer::XLSX::Shape(3)"
name: "excel-writer-xlsx-shape"
section: "3"
letter: "e"
url: "/docs/linux/man/3-excel-writer-xlsx-shape/"
description: "Shape – A class for creating Excel Drawing shapes"
---

<p>Shape – A class for creating Excel Drawing shapes</p> <h2>SYNOPSIS</h2>
<p>To create a simple Excel file containing shapes using Excel::Writer::XLSX:</p><pre><code>    #!/usr/bin/perl
    use strict;
    use warnings;
    use Excel::Writer::XLSX;
    my $workbook  = Excel::Writer::XLSX-&gt;new( 'shape.xlsx' );
    my $worksheet = $workbook-&gt;add_worksheet();
    # Add a default rectangle shape.
    my $rect = $workbook-&gt;add_shape();
    # Add an ellipse with centered text.
    my $ellipse = $workbook-&gt;add_shape(
        type =&gt; 'ellipse',
        text =&gt; "Hello\nWorld"
    );
    # Add a plus shape.
    my $plus = $workbook-&gt;add_shape( type =&gt; 'plus');
    # Insert the shapes in the worksheet.
    $worksheet-&gt;insert_shape( 'B3', $rect );
    $worksheet-&gt;insert_shape( 'C3', $ellipse );
    $worksheet-&gt;insert_shape( 'D3', $plus );</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Excel::Writer::XLSX::Shape&quot; module is used to create Shape objects for Excel::Writer::XLSX.</p>
<p>A Shape object is created via the Workbook add_shape() method:</p>

<pre>    my $shape_rect = $workbook-&gt;add_shape( type =&gt; 'rect' );
</pre>
<p>Once the object is created it can be inserted into a worksheet using the insert_shape() method:</p>

<pre>    $worksheet-&gt;insert_shape('A1', $shape_rect);
</pre>
<p>A Shape can be inserted multiple times if required.</p>

<pre>    $worksheet-&gt;insert_shape('A1', $shape_rect);
    $worksheet-&gt;insert_shape('B2', $shape_rect, 20, 30);
</pre> <h2>METHODS</h2> <h3>add_shape( %properties )</h3>
<p>The add_shape() Workbook method specifies the properties of the Shape in hash &quot;property =&gt; value&quot; format:</p>

<pre>    my $shape = $workbook-&gt;add_shape( %properties );
</pre>
<p>The available properties are shown below.</p> <h3>insert_shape( $row, $col, $shape, $x, $y, $scale_x, $scale_y )</h3>
<p>The insert_shape() Worksheet method sets the location and scale of the shape object within the worksheet.</p>

<pre>    # Insert the shape into the worksheet.
    $worksheet-&gt;insert_shape( 'E2', $shape );
</pre>
<p>Using the cell location and the $x and $y cell offsets it is possible to position a shape anywhere on the canvas of a worksheet.</p>
<p>A more detailed explanation of the insert_shape() method is given in the main Excel::Writer::XLSX documentation.</p> <h2>SHAPE PROPERTIES</h2>
<p>Any shape property can be queried or modified by the corresponding get/set method:</p>

<pre>    my $ellipse = $workbook-&gt;add_shape( %properties );
    $ellipse-&gt;set_type( 'plus' );    # No longer an ellipse!
    my $type = $ellipse-&gt;get_type();  # Find out what it really is.
</pre>
<p>Multiple shape properties may also be modified in one go by using the set_properties() method:</p>

<pre>    $shape-&gt;set_properties( type =&gt; 'ellipse', text =&gt; 'Hello' );
</pre>
<p>The properties of a shape object that can be defined via add_shape() are shown below.</p> <h3>name</h3>
<p>Defines the name of the shape. This is an optional property and the shape will be given a default name if not supplied. The name is generally only used by Excel Macros to refer to the object.</p> <h3>type</h3>
<p>Defines the type of the object such as &quot;rect&quot;, &quot;ellipse&quot; or &quot;triangle&quot;:</p>

<pre>    my $ellipse = $workbook-&gt;add_shape( type =&gt; 'ellipse' );
</pre>
<p>The default type is &quot;rect&quot;.</p>
<p>The full list of available shapes is shown below.</p>
<p>See also the &quot;shapes_all.pl&quot; program in the &quot;examples&quot; directory of the distro. It creates an example workbook with all supported shapes labelled with their shape names.</p>
<ul> <li>Basic Shapes  <pre>    blockArc              can            chevron       cube          decagon
    diamond               dodecagon      donut         ellipse       funnel
    gear6                 gear9          heart         heptagon      hexagon
    homePlate             lightningBolt  line          lineInv       moon
    nonIsoscelesTrapezoid noSmoking      octagon       parallelogram pentagon
    pie                   pieWedge       plaque        rect          round1Rect
    round2DiagRect        round2SameRect roundRect     rtTriangle    smileyFace
    snip1Rect             snip2DiagRect  snip2SameRect snipRoundRect star10
    star12                star16         star24        star32        star4
    star5                 star6          star7         star8         sun
    teardrop              trapezoid      triangle
    </pre> </li> <li>Arrow Shapes  <pre>    bentArrow        bentUpArrow       circularArrow     curvedDownArrow
    curvedLeftArrow  curvedRightArrow  curvedUpArrow     downArrow
    leftArrow        leftCircularArrow leftRightArrow    leftRightCircularArrow
    leftRightUpArrow leftUpArrow       notchedRightArrow quadArrow
    rightArrow       stripedRightArrow swooshArrow       upArrow
    upDownArrow      uturnArrow
    </pre> </li> <li>Connector Shapes  <pre>    bentConnector2   bentConnector3   bentConnector4
    bentConnector5   curvedConnector2 curvedConnector3
    curvedConnector4 curvedConnector5 straightConnector1
    </pre> </li> <li>Callout Shapes  <pre>    accentBorderCallout1  accentBorderCallout2  accentBorderCallout3
    accentCallout1        accentCallout2        accentCallout3
    borderCallout1        borderCallout2        borderCallout3
    callout1              callout2              callout3
    cloudCallout          downArrowCallout      leftArrowCallout
    leftRightArrowCallout quadArrowCallout      rightArrowCallout
    upArrowCallout        upDownArrowCallout    wedgeEllipseCallout
    wedgeRectCallout      wedgeRoundRectCallout
    </pre> </li> <li>Flow Chart Shapes  <pre>    flowChartAlternateProcess  flowChartCollate        flowChartConnector
    flowChartDecision          flowChartDelay          flowChartDisplay
    flowChartDocument          flowChartExtract        flowChartInputOutput
    flowChartInternalStorage   flowChartMagneticDisk   flowChartMagneticDrum
    flowChartMagneticTape      flowChartManualInput    flowChartManualOperation
    flowChartMerge             flowChartMultidocument  flowChartOfflineStorage
    flowChartOffpageConnector  flowChartOnlineStorage  flowChartOr
    flowChartPredefinedProcess flowChartPreparation    flowChartProcess
    flowChartPunchedCard       flowChartPunchedTape    flowChartSort
    flowChartSummingJunction   flowChartTerminator
    </pre> </li> <li>Action Shapes  <pre>    actionButtonBackPrevious actionButtonBeginning actionButtonBlank
    actionButtonDocument     actionButtonEnd       actionButtonForwardNext
    actionButtonHelp         actionButtonHome      actionButtonInformation
    actionButtonMovie        actionButtonReturn    actionButtonSound
    </pre> </li> <li>Chart Shapes <p>Not to be confused with Excel Charts.</p>  <pre>    chartPlus chartStar chartX
    </pre> </li> <li>Math Shapes  <pre>    mathDivide mathEqual mathMinus mathMultiply mathNotEqual mathPlus
    </pre> </li> <li>Stars and Banners  <pre>    arc            bevel          bracePair  bracketPair chord
    cloud          corner         diagStripe doubleWave  ellipseRibbon
    ellipseRibbon2 foldedCorner   frame      halfFrame   horizontalScroll
    irregularSeal1 irregularSeal2 leftBrace  leftBracket leftRightRibbon
    plus           ribbon         ribbon2    rightBrace  rightBracket
    verticalScroll wave
    </pre> </li> <li>Tab Shapes  <pre>    cornerTabs plaqueTabs squareTabs
    </pre> </li>
</ul> <h3>text</h3>
<p>This property is used to make the shape act like a text box.</p>

<pre>    my $rect = $workbook-&gt;add_shape( type =&gt; 'rect', text =&gt; &quot;Hello\nWorld&quot; );
</pre>
<p>The text is super-imposed over the shape. The text can be wrapped using the newline character &quot;\n&quot;.</p> <h3>id</h3>
<p>Identification number for internal identification. This number will be auto-assigned, if not assigned, or if it is a duplicate.</p> <h3>format</h3>
<p>Workbook format for decorating the shape text (font family, size, and decoration).</p> <h3>start, start_index</h3>
<p>Shape indices of the starting point for a connector and the index of the connection. Index numbers are zero-based, start from the top dead centre and are counted clockwise.</p>
<p>Indices are typically created for vertices and centre points of shapes. They are the blue connection points that appear when connection shapes are selected manually in Excel.</p> <h3>end, end_index</h3>
<p>Same as above but for end points and end connections.</p> <h3>start_side, end_side</h3>
<p>This is either the letter &quot;b&quot; or &quot;r&quot; for the bottom or right side of the shape to be connected to and from.</p>
<p>If the &quot;start&quot;, &quot;start_index&quot;, and &quot;start_side&quot; parameters are defined for a connection shape, the shape will be auto located and linked to the starting and ending shapes respectively. This can be very useful for flow and organisation charts.</p> <h3>flip_h, flip_v</h3>
<p>Set this value to 1, to flip the shape horizontally and/or vertically.</p> <h3>rotation</h3>
<p>Shape rotation, in degrees, from 0 to 360.</p> <h3>line, fill</h3>
<p>Shape colour for the outline and fill. Colours may be specified as a colour index, or in RGB format, i.e. &quot;AA00FF&quot;.</p>
<p>See &quot;COLOURS IN EXCEL&quot; in the main documentation for more information.</p> <h3>line_type</h3>
<p>Line type for shape outline. The default is solid. The list of possible values is:</p>

<pre>    dash, sysDot, dashDot, lgDash, lgDashDot, lgDashDotDot, solid
</pre> <h3>valign, align</h3>
<p>Text alignment within the shape.</p>
<p>Vertical alignment can be:</p>

<pre>    Setting     Meaning
    =======     =======
    t           Top
    ctr         Centre
    b           Bottom
</pre>
<p>Horizontal alignment can be:</p>

<pre>    Setting     Meaning
    =======     =======
    l           Left
    r           Right
    ctr         Centre
    just        Justified
</pre>
<p>The default is to centre both horizontally and vertically.</p> <h3>scale_x, scale_y</h3>
<p>Scale factor in x and y dimension, for scaling the shape width and height. The default value is 1.</p>
<p>Scaling may be set on the shape object or via insert_shape().</p> <h3>adjustments</h3>
<p>Adjustment of shape vertices. Most shapes do not use this. For some shapes, there is a single adjustment to modify the geometry. For instance, the plus shape has one adjustment to control the width of the spokes.</p>
<p>Connectors can have a number of adjustments to control the shape routing. Typically, a connector will have 3 to 5 handles for routing the shape. The adjustment is in percent of the distance from the starting shape to the ending shape, alternating between the x and y dimension. Adjustments may be negative, to route the shape away from the endpoint.</p> <h3>stencil</h3>
<p>Shapes work in stencil mode by default. That is, once a shape is inserted, its connection is separated from its master. The master shape may be modified after an instance is inserted, and only subsequent insertions will show the modifications.</p>
<p>This is helpful for Org charts, where an employee shape may be created once, and then the text of the shape is modified for each employee.</p>
<p>The insert_shape() method returns a reference to the inserted shape (the child).</p>
<p>Stencil mode can be turned off, allowing for shape(s) to be modified after insertion. In this case the insert_shape() method returns a reference to the inserted shape (the master). This is not very useful for inserting multiple shapes, since the x/y coordinates also gets modified.</p> <h2>TIPS</h2>
<p>Use &quot;$worksheet-&gt;hide_gridlines(2)&quot; to prepare a blank canvas without gridlines.</p>
<p>Shapes do not need to fit on one page. Excel will split a large drawing into multiple pages if required. Use the page break preview to show page boundaries superimposed on the drawing.</p>
<p>Connected shapes will auto-locate in Excel if you move either the starting shape or the ending shape separately. However, if you select both shapes (lasso or control-click), the connector will move with it, and the shape adjustments will not re-calculate.</p> <h2>EXAMPLE</h2>
<pre>    #!/usr/bin/perl
    use strict;
    use warnings;
    use Excel::Writer::XLSX;
    my $workbook  = Excel::Writer::XLSX-&gt;new( 'shape.xlsx' );
    my $worksheet = $workbook-&gt;add_worksheet();
    # Add a default rectangle shape.
    my $rect = $workbook-&gt;add_shape();
    # Add an ellipse with centered text.
    my $ellipse = $workbook-&gt;add_shape(
        type =&gt; 'ellipse',
        text =&gt; &quot;Hello\nWorld&quot;
    );
    # Add a plus shape.
    my $plus = $workbook-&gt;add_shape( type =&gt; 'plus');
    # Insert the shapes in the worksheet.
    $worksheet-&gt;insert_shape( 'B3', $rect );
    $worksheet-&gt;insert_shape( 'C3', $ellipse );
    $worksheet-&gt;insert_shape( 'D3', $plus );
</pre>
<p>See also the &quot;shapes_*.pl&quot; program in the &quot;examples&quot; directory of the distro.</p> <h2>TODO</h2>
<ul> <li>Add shapes which have custom geometries.</li> <li>Provide better integration of workbook formats for shapes.</li> <li>Add further validation of shape properties to prevent creation of workbooks that will not open.</li> <li>Auto connect shapes that are not anchored to cell A1.</li> <li>Add automatic shape connection to shape vertices besides the object centre.</li> <li>Improve automatic shape connection to shapes with concave sides (e.g. chevron).</li>
</ul> <h2>AUTHOR</h2>
<p>Dave Clarke dclarke@cpan.org</p> <h2>COPYRIGHT</h2>
<p>(c) MM-MMXXV, John McNamara.</p>
<p>All Rights Reserved. This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>

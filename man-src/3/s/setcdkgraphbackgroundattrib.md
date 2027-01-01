---
title: "setCDKGraphBackgroundAttrib(3)"
name: "setcdkgraphbackgroundattrib"
section: "3"
letter: "s"
url: "/docs/linux/man/3-setcdkgraphbackgroundattrib/"
description: "cdk_graph – Cdk graph widget"
---

<p>cdk_graph – <i>Cdk</i> graph widget</p> <h2>SYNOPSIS</h2>
<p>cc [ flag ... ] file ... -lcdk [ library ... ]</p><pre><code>#include &lt;cdk.h&gt;</code></pre><dl> 
<dt><b>void activateCDKGraph (</b></dt> 
<dd> <pre><b>CDKGRAPH *</b><i>graph</i><b>,</b>
<b>chtype *</b><i>unused</i><b>);</b></pre> </dd> 
<dt><b>void destroyCDKGraph (</b></dt> 
<dd> <pre><b>CDKGRAPH *</b><i>graph</i><b>);</b></pre> </dd> 
<dt><b>void drawCDKGraph (</b></dt> 
<dd> <pre><b>CDKGRAPH *</b><i>graph</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void eraseCDKGraph (</b></dt> 
<dd> <pre><b>CDKGRAPH *</b><i>graph</i><b>);</b></pre> </dd> 
<dt><b>boolean getCDKGraphBox (</b></dt> 
<dd> <pre><b>CDKGRAPH *</b><i>graph</i><b>);</b></pre> </dd> 
<dt><b>chtype getCDKGraphCharacter (</b></dt> 
<dd> <pre><b>CDKGRAPH *</b><i>graph</i><b>,</b>
<b>int </b><i>index</i><b>);</b></pre> </dd> 
<dt><b>chtype *getCDKGraphCharacters (</b></dt> 
<dd> <pre><b>CDKGRAPH *</b><i>graph</i><b>);</b></pre> </dd> 
<dt><b>EGraphDisplayType getCDKGraphDisplayType (</b></dt> 
<dd> <pre><b>CDKGRAPH *</b><i>graph</i><b>);</b></pre> </dd> 
<dt><b>int getCDKGraphValue (</b></dt> 
<dd> <pre><b>CDKGRAPH *</b><i>graph</i><b>,</b>
<b>int </b><i>index</i><b>);</b></pre> </dd> 
<dt><b>int *getCDKGraphValues (</b></dt> 
<dd> <pre><b>CDKGRAPH *</b><i>graph</i><b>,</b>
<b>int *</b><i>size</i><b>);</b></pre> </dd> 
<dt><b>void moveCDKGraph (</b></dt> 
<dd> <pre><b>CDKGRAPH *</b><i>graph</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>boolean </b><i>relative</i><b>,</b>
<b>boolean </b><i>refresh</i><b>);</b></pre> </dd> 
<dt><b>CDKGRAPH *newCDKGraph (</b></dt> 
<dd> <pre><b>CDKSCREEN *</b><i>cdkscreen</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>int </b><i>height</i><b>,</b>
<b>int </b><i>width</i><b>,</b>
<b>const char *</b><i>title</i><b>,</b>
<b>const char *</b><i>xtitle</i><b>,</b>
<b>const char *</b><i>ytitle</i><b>);</b></pre> </dd> 
<dt><b>void positionCDKGraph (</b></dt> 
<dd> <pre><b>CDKGRAPH *</b><i>graph</i><b>);</b></pre> </dd> 
<dt><b>int setCDKGraph (</b></dt> 
<dd> <pre><b>CDKGRAPH *</b><i>graph</i><b>,</b>
<b>int *</b><i>values</i><b>,</b>
<b>int </b><i>valueCount</i><b>,</b>
<b>const char *</b><i>graphCharacters</i><b>,</b>
<b>boolean </b><i>startAtZero</i><b>,</b>
<b>EGraphDisplayType </b><i>displayType</i><b>);</b></pre> </dd> 
<dt><b>void setCDKGraphBackgroundAttrib (</b></dt> 
<dd> <pre><b>CDKGRAPH *</b><i>graph</i><b>,</b>
<b>chtype </b><i>attribute</i><b>);</b></pre> </dd> 
<dt><b>void setCDKGraphBackgroundColor (</b></dt> 
<dd> <pre><b>CDKGRAPH *</b><i>graph</i><b>,</b>
<b>const char * </b><i>color</i><b>);</b></pre> </dd> 
<dt><b>void setCDKGraphBox (</b></dt> 
<dd> <pre><b>CDKGRAPH *</b><i>graph</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void setCDKGraphBoxAttribute (</b></dt> 
<dd> <pre><b>CDKGRAPH *</b><i>graph</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>int setCDKGraphCharacter (</b></dt> 
<dd> <pre><b>CDKGRAPH *</b><i>graph</i><b>,</b>
<b>int </b><i>index</i><b>,</b>
<b>const char *</b><i>graphCharacter</i><b>);</b></pre> </dd> 
<dt><b>int setCDKGraphCharacters (</b></dt> 
<dd> <pre><b>CDKGRAPH *</b><i>graph</i><b>,</b>
<b>const char *</b><i>graphCharacters</i><b>);</b></pre> </dd> 
<dt><b>void setCDKGraphDisplayType (</b></dt> 
<dd> <pre><b>CDKGRAPH *</b><i>graph</i><b>,</b>
<b>EGraphDisplayType </b><i>type</i><b>);</b></pre> </dd> 
<dt><b>void setCDKGraphHorizontalChar (</b></dt> 
<dd> <pre><b>CDKGRAPH *</b><i>graph</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKGraphLLChar (</b></dt> 
<dd> <pre><b>CDKGRAPH *</b><i>graph</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKGraphLRChar (</b></dt> 
<dd> <pre><b>CDKGRAPH *</b><i>graph</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKGraphULChar (</b></dt> 
<dd> <pre><b>CDKGRAPH *</b><i>graph</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKGraphURChar (</b></dt> 
<dd> <pre><b>CDKGRAPH *</b><i>graph</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>int setCDKGraphValue (</b></dt> 
<dd> <pre><b>CDKGRAPH *</b><i>graph</i><b>,</b>
<b>int </b><i>index</i><b>,</b>
<b>int </b><i>value</i><b>,</b>
<b>boolean </b><i>startAtZero</i><b>);</b></pre> </dd> 
<dt><b>int setCDKGraphValues (</b></dt> 
<dd> <pre><b>CDKGRAPH *</b><i>graph</i><b>,</b>
<b>int *</b><i>values</i><b>,</b>
<b>int </b><i>valueCount</i><b>,</b>
<b>boolean </b><i>startAtZero</i><b>);</b></pre> </dd> 
<dt><b>void setCDKGraphVerticalChar (</b></dt> 
<dd> <pre><b>CDKGRAPH *</b><i>graph</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The Cdk graph widget creates a graph in either X/Y plot or line mode. The following functions create or manipulate the Cdk graph box widget.</p> <h2>AVAILABLE FUNCTIONS</h2>
<dl> 
<dt><b>activateCDKGraph</b></dt> 
<dd>this is an obsolete function that calls <b>drawCDKGraph</b>.</dd> 
<dt><b>destroyCDKGraph</b></dt> 
<dd>removes the widget from the screen and frees memory the object used.</dd> 
<dt><b>drawCDKGraph</b></dt> 
<dd>draws the graph widget on the screen. The <b>box</b> option tells whether to draw the widget with a box.</dd> 
<dt><b>eraseCDKGraph</b></dt> 
<dd>removes the widget from the screen. This does <i>NOT</i> destroy the widget.</dd> 
<dt><b>getCDKGraphBox</b></dt> 
<dd>returns true if the widget will be drawn with a box around it.</dd> 
<dt><b>getCDKGraphCharacter</b></dt> 
<dd>returns the character in the graph at the given index.</dd> 
<dt><b>getCDKGraphCharacters</b></dt> 
<dd>returns all the characters currently in the graph widget.</dd> 
<dt><b>getCDKGraphDisplayType</b></dt> 
<dd>returns the current display type of the widget.</dd> 
<dt><b>getCDKGraphValue</b></dt> 
<dd>returns the value in the graph at the given index.</dd> 
<dt><b>getCDKGraphValues</b></dt> 
<dd>returns all the values currently in the graph widget.</dd> 
<dt><b>moveCDKGraph</b></dt> 
<dd>moves the given widget to the given position.</dd>
</dl> <ul> <li>The parameters <b>xpos</b> and <b>ypos</b> are the new position of the widget. The parameter <b>xpos</b> may be an integer or one of the pre-defined values <i>TOP</i>, <i>BOTTOM</i>, and <i>CENTER</i>. The parameter <b>ypos</b> may be an integer or one of the pre-defined values <i>LEFT</i>, <i>RIGHT</i>, and <i>CENTER</i>.</li> <li>The parameter <b>relative</b> states whether the <b>xpos</b>/<b>ypos</b> pair is a relative move or an absolute move.</li>
</ul>
<dl> 
 
<dd>For example, if <b>xpos</b> = 1 and <b>ypos</b> = 2 and <b>relative</b> = <b>TRUE</b>, then the widget would move one row down and two columns right. If the value of <b>relative</b> was <b>FALSE</b>, then the widget would move to the position (1,2). Do not use the values <i>TOP</i>, <i>BOTTOM</i>, <i>LEFT</i>, <i>RIGHT</i>, or <i>CENTER</i> when <b>relative</b> = <i>TRUE</i>. (weird things may happen).</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>The final parameter <b>refresh</b> is a boolean value which states whether the widget will get refreshed after the move.</dd>
</dl> <dl> 
<dt><b>newCDKGraph</b></dt> 
<dd>creates a pointer to a graph widget. Parameters:</dd>
</dl> <dl> 
<dt><b>screen</b></dt> 
<dd>is the screen you wish this widget to be placed in.</dd> 
<dt><b>xpos</b></dt> 
<dd>controls the placement of the object along the horizontal axis. It may be an integer or one of the pre-defined values <i>LEFT</i>, <i>RIGHT</i>, and <i>CENTER</i>.</dd> 
<dt><b>ypos</b></dt> 
<dd>controls the placement of the object along the vertical axis. It may be an integer or one of the pre-defined values <i>TOP</i>, <i>BOTTOM</i>, and <i>CENTER</i>.</dd> 
<dt><b>height</b> and</dt> 
 
<dt><b>width</b></dt> 
<dd>control the height and width of the widget. If you provide a zero for either of the height or the width, the widget will be created with the full width and height of the screen. If you provide a negative value, the widget will be created the full height or width minus the value provided.</dd> 
<dt><b>title</b>,</dt> 
 
<dt><b>xtitle</b> and</dt> 
 
<dt><b>ytitle</b></dt> 
<dd>are the graph title, the X axis title, and the Y axis title respectively. The graph title may be more than one line by providing a carriage return character at the line break.</dd>
<dd>If the widget could not be created then a <i>NULL</i> pointer is returned.</dd></dl>
<dl> 
<dt><b>positionCDKGraph</b></dt> 
<dd>allows the user to move the widget around the screen via the cursor/keypad keys. See <b>cdk_position (3)</b> for key bindings.</dd> 
<dt><b>setCDKGraph</b></dt> 
<dd>lets the programmer set the specific values of the graph widget.</dd>
</dl> <ul> <li>The parameter <b>values</b> is an integer array of the values to display in the widget; <b>valueCount</b> is the number of values in the array.</li> <li>The parameter <b>graphCharacters</b> is an array of the characters to use for each graph point.</li> <li>The parameter <b>startAtZero</b> states whether you want the graph to start at zero or the lowest values of the X and Y axis'.</li> <li>The parameter <b>displayType</b> may be <i>vPLOT</i>, to make the graph draw the values as a plot graph, or <i>vLINE</i> to draw the values as a line graph.</li>
</ul> <dl> 
<dt><b>setCDKGraphBackgroundAttrib</b></dt> 
<dd>sets the background attribute of the widget. The parameter <b>attribute</b> is a curses attribute, e.g., A_BOLD.</dd> 
<dt><b>setCDKGraphBackgroundColor</b></dt> 
<dd>sets the background color of the widget. The parameter <b>color</b> is in the format of the Cdk format strings. See <b>cdk_display (3)</b>.</dd> 
<dt><b>setCDKGraphBox</b></dt> 
<dd>sets whether the widget will be drawn with a box around it.</dd> 
<dt><b>setCDKGraphBoxAttribute</b></dt> 
<dd>function sets the attribute of the box.</dd> 
<dt><b>setCDKGraphCharacter</b></dt> 
<dd>lets the programmer set a specific character of the graph widget. The parameter <b>character</b> is the new character, while <b>index</b> is the index where the new character will be stored.</dd> 
<dt><b>setCDKGraphCharacters</b></dt> 
<dd>lets the programmer set the specific characters of the graph widget. The parameter <b>characters</b> is a char pointer array of the characters to display in the widget.</dd> 
<dt><b>setCDKGraphDisplayType</b></dt> 
<dd>allows the programmer tochange the way the graph draws itself. The parameter <b>displayType</b> may be <i>vPLOT</i>, to make the graph draw the values as a plot graph, or <i>vLINE</i> to draw the values as a line graph.</dd> 
<dt><b>setCDKGraphHorizontalChar</b></dt> 
<dd>sets the horizontal drawing character for the box to the given character.</dd> 
<dt><b>setCDKGraphLLChar</b></dt> 
<dd>sets the lower left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKGraphLRChar</b></dt> 
<dd>sets the lower right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKGraphULChar</b></dt> 
<dd>sets the upper left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKGraphURChar</b></dt> 
<dd>sets the upper right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKGraphValue</b></dt> 
<dd>lets the programmer set a specific value of the graph widget.</dd>
</dl> <ul> <li>The parameter <b>value</b> is the new value, while <b>index</b> is the index where the new value will be stored.</li> <li>The parameter <b>startAtZero</b> states whether you want the graph to start at zero or the lowest values of the X and Y axis.</li>
</ul> <dl> 
<dt><b>setCDKGraphValues</b></dt> 
<dd>lets the programmer set the specific values of the graph widget.</dd>
</dl> <ul> <li>The parameter <b>values</b> is an integer array of the values to display in the widget.</li> <li><b>valueCount</b> is the number of values in the array.</li> <li>The parameter <b>startAtZero</b> states whether you want the graph to start at zero or the lowest values of the X and Y axis'.</li>
</ul> <dl> 
<dt><b>setCDKGraphVerticalChar</b></dt> 
<dd>sets the vertical drawing character for the box to the given character.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cdk/">cdk</a></b>(3), <b><a href="/docs/linux/man/3-cdk_binding/">cdk_binding</a></b>(3), <b><a href="/docs/linux/man/3-cdk_display/">cdk_display</a></b>(3), <b><a href="/docs/linux/man/3-cdk_position/">cdk_position</a></b>(3), <b><a href="/docs/linux/man/3-cdk_screen/">cdk_screen</a></b>(3)</p>

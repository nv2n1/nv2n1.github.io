---
title: "setCDKHistogramBackgroundAttrib(3)"
name: "setcdkhistogrambackgroundattrib"
section: "3"
letter: "s"
url: "/docs/linux/man/3-setcdkhistogrambackgroundattrib/"
description: "cdk_histogram – Cdk histogram widget"
---

<p>cdk_histogram – <i>Cdk</i> histogram widget</p> <h2>SYNOPSIS</h2>
<p>cc [ flag ... ] file ... -lcdk [ library ... ]</p><pre><code>#include &lt;cdk.h&gt;</code></pre><dl> 
<dt><b>void activateCDKHistogram (</b></dt> 
<dd> <pre><b>CDKHISTOGRAM *</b><i>histogram</i><b>,</b>
<b>chtype </b><i>unused</i><b>);</b></pre> </dd> 
<dt><b>void destroyCDKHistogram (</b></dt> 
<dd> <pre><b>CDKHISTOGRAM *</b><i>histogram</i><b>);</b></pre> </dd> 
<dt><b>void drawCDKHistogram (</b></dt> 
<dd> <pre><b>CDKHISTOGRAM *</b><i>histogram</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void eraseCDKHistogram (</b></dt> 
<dd> <pre><b>CDKHISTOGRAM *</b><i>histogram</i><b>);</b></pre> </dd> 
<dt><b>boolean getCDKHistogramBox (</b></dt> 
<dd> <pre><b>CDKHISTOGRAM *</b><i>histogram</i><b>);</b></pre> </dd> 
<dt><b>chtype getCDKHistogramFillerChar (</b></dt> 
<dd> <pre><b>CDKHISTOGRAM *</b><i>histogram</i><b>);</b></pre> </dd> 
<dt><b>int getCDKHistogramHighValue (</b></dt> 
<dd> <pre><b>CDKHISTOGRAM *</b><i>histogram</i><b>);</b></pre> </dd> 
<dt><b>int getCDKHistogramLowValue (</b></dt> 
<dd> <pre><b>CDKHISTOGRAM *</b><i>histogram</i><b>);</b></pre> </dd> 
<dt><b>chtype getCDKHistogramStatsAttr (</b></dt> 
<dd> <pre><b>CDKHISTOGRAM *</b><i>histogram</i><b>);</b></pre> </dd> 
<dt><b>int getCDKHistogramStatsPos (</b></dt> 
<dd> <pre><b>CDKHISTOGRAM *</b><i>histogram</i><b>);</b></pre> </dd> 
<dt><b>int getCDKHistogramValue (</b></dt> 
<dd> <pre><b>CDKHISTOGRAM *</b><i>histogram</i><b>);</b></pre> </dd> 
<dt><b>EHistogramDisplayType getCDKHistogramViewType (</b></dt> 
<dd> <pre><b>CDKHISTOGRAM *</b><i>histogram</i><b>);</b></pre> </dd> 
<dt><b>void moveCDKHistogram (</b></dt> 
<dd> <pre><b>CDKHISTOGRAM *</b><i>histogram</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>boolean </b><i>relative</i><b>,</b>
<b>boolean </b><i>refresh</i><b>);</b></pre> </dd> 
<dt><b>CDKHISTOGRAM *newCDKHistogram (</b></dt> 
<dd> <pre><b>CDKSCREEN *</b><i>cdkscreen</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>int </b><i>height</i><b>,</b>
<b>int </b><i>width</i><b>,</b>
<b>int </b><i>orient</i><b>,</b>
<b>const char *</b><i>title</i><b>,</b>
<b>boolean </b><i>box</i><b>,</b>
<b>boolean </b><i>shadow</i><b>);</b></pre> </dd> 
<dt><b>void positionCDKHistogram (</b></dt> 
<dd> <pre><b>CDKHISTOGRAM *</b><i>histogram</i><b>);</b></pre> </dd> 
<dt><b>void setCDKHistogram (</b></dt> 
<dd> <pre><b>CDKHISTOGRAM *</b><i>histogram</i><b>,</b>
<b>EHistogramDisplayType </b><i>viewType</i><b>,</b>
<b>int </b><i>statsPos</i><b>,</b>
<b>chtype </b><i>statsAttribute</i><b>,</b>
<b>int </b><i>lowValue</i><b>,</b>
<b>int </b><i>highValue</i><b>,</b>
<b>int </b><i>currentValue</i><b>,</b>
<b>chtype </b><i>fillerCharacter</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void setCDKHistogramBackgroundAttrib (</b></dt> 
<dd> <pre><b>CDKHISTOGRAM *</b><i>histogram</i><b>,</b>
<b>chtype </b><i>attribute</i><b>);</b></pre> </dd> 
<dt><b>void setCDKHistogramBackgroundColor (</b></dt> 
<dd> <pre><b>CDKHISTOGRAM *</b><i>histogram</i><b>,</b>
<b>const char * </b><i>color</i><b>);</b></pre> </dd> 
<dt><b>void setCDKHistogramBox (</b></dt> 
<dd> <pre><b>CDKHISTOGRAM *</b><i>histogram</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void setCDKHistogramBoxAttribute (</b></dt> 
<dd> <pre><b>CDKHISTOGRAM *</b><i>histogram</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKHistogramDisplayType (</b></dt> 
<dd> <pre><b>CDKHISTOGRAM *</b><i>histogram</i><b>,</b>
<b>EHistogramDisplayType </b><i>viewtype</i><b>);</b></pre> </dd> 
<dt><b>void setCDKHistogramFillerChar (</b></dt> 
<dd> <pre><b>CDKHISTOGRAM *</b><i>histogram</i><b>,</b>
<b>chtype </b><i>fillerCharacter</i><b>);</b></pre> </dd> 
<dt><b>void setCDKHistogramHorizontalChar (</b></dt> 
<dd> <pre><b>CDKHISTOGRAM *</b><i>histogram</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKHistogramLLChar (</b></dt> 
<dd> <pre><b>CDKHISTOGRAM *</b><i>histogram</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKHistogramLRChar (</b></dt> 
<dd> <pre><b>CDKHISTOGRAM *</b><i>histogram</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKHistogramStatsAttr (</b></dt> 
<dd> <pre><b>CDKHISTOGRAM *</b><i>histogram</i><b>,</b>
<b>chtype </b><i>statsAttribute</i><b>);</b></pre> </dd> 
<dt><b>void setCDKHistogramStatsPos (</b></dt> 
<dd> <pre><b>CDKHISTOGRAM *</b><i>histogram</i><b>,</b>
<b>int </b><i>statsPosition</i><b>);</b></pre> </dd> 
<dt><b>void setCDKHistogramULChar (</b></dt> 
<dd> <pre><b>CDKHISTOGRAM *</b><i>histogram</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKHistogramURChar (</b></dt> 
<dd> <pre><b>CDKHISTOGRAM *</b><i>histogram</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKHistogramValue (</b></dt> 
<dd> <pre><b>CDKHISTOGRAM *</b><i>histogram</i><b>,</b>
<b>int </b><i>lowValue</i><b>,</b>
<b>int </b><i>highValue</i><b>,</b>
<b>int </b><i>currentValue</i><b>);</b></pre> </dd> 
<dt><b>void setCDKHistogramVerticalChar (</b></dt> 
<dd> <pre><b>CDKHISTOGRAM *</b><i>histogram</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKHistogramViewType (</b></dt> 
<dd> <pre><b>CDKHISTOGRAM *</b><i>histogram</i><b>,</b>
<b>EHistogramDisplayType </b><i>viewType</i><b>);</b></pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The Cdk histogram widget creates a histogram widget. This widget can draw a vertical or horizontal histogram. The functions create or manipulate the Cdk histogram box widget.</p> <h2>AVAILABLE FUNCTIONS</h2>
<dl> 
<dt><b>activateCDKHistogram</b></dt> 
<dd>obsolete entrypoint which calls <b>drawCDKHistogram</b>.</dd> 
<dt><b>destroyCDKHistogram</b></dt> 
<dd>removes the widget from the screen and frees memory the object used.</dd> 
<dt><b>drawCDKHistogram</b></dt> 
<dd>draws the histogram widget on the screen. If the <b>box</b> parameter is true, the widget is drawn with a box.</dd> 
<dt><b>eraseCDKHistogram</b></dt> 
<dd>removes the widget from the screen. This does <i>NOT</i> destroy the widget.</dd> 
<dt><b>getCDKHistogramBox</b></dt> 
<dd>returns true if the widget will be drawn with a box around it.</dd> 
<dt><b>getCDKHistogramFillerChar</b></dt> 
<dd>returns the character being used to draw the histogram bar.</dd> 
<dt><b>getCDKHistogramHighValue</b></dt> 
<dd>returns the high value of the histogram.</dd> 
<dt><b>getCDKHistogramLowValue</b></dt> 
<dd>returns the low value of the histogram.</dd> 
<dt><b>getCDKHistogramStatsAttr</b></dt> 
<dd>returns the attribute of the statistics of the histogram.</dd> 
<dt><b>getCDKHistogramStatsPos</b></dt> 
<dd>returns where the histogram will draw the statistics.</dd> 
<dt><b>getCDKHistogramValue</b></dt> 
<dd>returns the current value of the histogram.</dd> 
<dt><b>getCDKHistogramViewType</b></dt> 
<dd>returns the view type of the histogram widget.</dd> 
<dt><b>moveCDKHistogram</b></dt> 
<dd>moves the given widget to the given position.</dd>
</dl> <ul> <li>The parameters <b>xpos</b> and <b>ypos</b> are the new position of the widget.</li> <li>The parameter <b>xpos</b> may be an integer or one of the pre-defined values <i>TOP</i>, <i>BOTTOM</i>, and <i>CENTER</i>.</li> <li>The parameter <b>ypos</b> can be an integer or one of the pre-defined values <i>LEFT</i>, <i>RIGHT</i>, and <i>CENTER</i>.</li> <li>The parameter <b>relative</b> states whether the <b>xpos</b>/<b>ypos</b> pair is a relative move or an absolute move.</li>
</ul>
<dl> 
 
<dd>For example if <b>xpos</b> = 1 and <b>ypos</b> = 2 and <b>relative</b> = <b>TRUE</b>, then the widget would move one row down and two columns right. If the value of <b>relative</b> was <b>FALSE</b>, then the widget would move to the position (1,2).</dd> 
 
<dd>Do not use the values <i>TOP</i>, <i>BOTTOM</i>, <i>LEFT</i>, <i>RIGHT</i>, or <i>CENTER</i> when <b>relative</b> = <i>TRUE</i>. (weird things may happen).</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>The final parameter <b>refresh</b> is a boolean value which states whether the widget will get refreshed after the move.</dd>
</dl> <dl> 
<dt><b>newCDKHistogram</b></dt> 
<dd>creates a histogram widget and returns a pointer to it. Parameters:</dd>
</dl> <dl> 
<dt><b>screen</b></dt> 
<dd>is the screen you wish this widget to be placed in.</dd> 
<dt><b>xpos</b></dt> 
<dd>controls the placement of the object along the horizontal axis. It may be an integer or one of the pre-defined values <i>LEFT</i>, <i>RIGHT</i>, and <i>CENTER</i>.</dd> 
<dt><b>ypos</b></dt> 
<dd>controls the placement of the object along the vertical axis. It may be an integer or one of the pre-defined values <i>TOP</i>, <i>BOTTOM</i>, and <i>CENTER</i>.</dd> 
<dt><b>title</b></dt> 
<dd>is the string which will be displayed at the top of the widget. The title can be more than one line; just provide a carriage return character at the line break.</dd> 
<dt><b>height</b> and</dt> 
 
<dt><b>width</b></dt> 
<dd>control the height and width of the widget. If you provide a value of zero for either of the height or the width, the widget will be created with the full width and height of the screen. If you provide a negative value, the widget will be created the full height or width minus the value provided.</dd> 
<dt><b>orient</b></dt> 
<dd>specifies the orientation of the histogram. It is one of these pre-defined values: <i>VERTICAL</i> and <i>HORIZONTAL</i>.</dd> 
<dt><b>label</b></dt> 
<dd>is the string to use as the label of the histogram.</dd> 
<dt><b>box</b></dt> 
<dd>is true if the widget should be drawn with a box around it.</dd> 
<dt><b>shadow</b></dt> 
<dd>turns the shadow on or off around this widget.</dd>
<dd>If the widget could not be created then a <i>NULL</i> pointer is returned.</dd></dl>
<dl> 
<dt><b>positionCDKHistogram</b></dt> 
<dd>allows the user to move the widget around the screen via the cursor/keypad keys. See <b>cdk_position (3)</b> for key bindings.</dd> 
<dt><b>setCDKHistogram</b></dt> 
<dd>lets the programmer set the specific values of the histogram widget.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The parameter <b>viewType</b> specifies the type of histogram to draw. The following table lists the valid values and the results.</dd>
</dl>

<table border="1" style="border-style: solid;"> <tr> <td><b>Display_Type</b></td> <td>Result</td> </tr> <tr> <td>vNONE</td> <td>Displays no information about the current values.</td> </tr> <tr> <td>vPERCENT</td> <td>Displays the current value as a percentage.</td> </tr> <tr> <td>vFRACTION</td> <td>Displays the current value as a fraction.</td> </tr> <tr> <td>vREAL</td> <td>Displays the current value.</td> </tr>
</table>

<ul> <li>The <b>statsPosition</b> parameter states where the statistics will be displayed. It accepts <i>TOP</i>, <i>BOTTOM</i>, and <i>CENTER</i>.</li> <li>The parameter <b>statsAttribute</b> sets the attributes of the statistics.</li> <li>The parameters <b>lowValue</b>, <b>highValue</b>, and <b>currentValue</b> are the low, high, and current values respectively.</li> <li>The <b>filler</b> character is the character to use in the unused space in the histogram.</li> <li>If the <b>box</b> parameter is true, the widget is drawn with a box.</li>
</ul> <dl> 
<dt><b>setCDKHistogramBackgroundAttrib</b></dt> 
<dd>the background color attribute the widget. The parameter <b>attribute</b> is a curses attribute, e.g., A_BOLD.</dd> 
<dt><b>setCDKHistogramBackgroundColor</b></dt> 
<dd>the background color of the widget. The parameter <b>color</b> is in the format of the Cdk format strings. See <b>cdk_display (3)</b>.</dd> 
<dt><b>setCDKHistogramBox</b></dt> 
<dd>sets whether the widget will be drawn with a box around it.</dd> 
<dt><b>setCDKHistogramBoxAttribute</b></dt> 
<dd>sets the attribute of the box.</dd> 
<dt><b>setCDKHistogramDisplayType</b></dt> 
<dd>sets the display type (see <b>getCDKHistogramViewType</b>).</dd> 
<dt><b>setCDKHistogramFillerChar</b></dt> 
<dd>sets the character to use when drawing the histogram bar.</dd> 
<dt><b>setCDKHistogramHorizontalChar</b></dt> 
<dd>sets the horizontal drawing character for the box to the given character.</dd> 
<dt><b>setCDKHistogramLLChar</b></dt> 
<dd>sets the lower left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKHistogramLRChar</b></dt> 
<dd>sets the lower right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKHistogramStatsAttr</b></dt> 
<dd>sets the attribute to use when drawing the histogram statistics.</dd> 
<dt><b>setCDKHistogramStatsPos</b></dt> 
<dd>sets where the statistics will be drawn on the widget. See the <b>setCDKHistogram</b> description for more details.</dd> 
<dt><b>setCDKHistogramULChar</b></dt> 
<dd>sets the upper left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKHistogramURChar</b></dt> 
<dd>sets the upper right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKHistogramValue</b></dt> 
<dd>sets the low, high, and current value of the histogram.</dd> 
<dt><b>setCDKHistogramVerticalChar</b></dt> 
<dd>sets the vertical drawing character for the box to the given character.</dd> 
<dt><b>setCDKHistogramViewType</b></dt> 
<dd>sets the view type of the histogram. Look at the <b>setCDKHistogram</b> description for more details.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cdk/">cdk</a></b>(3), <b><a href="/docs/linux/man/3-cdk_binding/">cdk_binding</a></b>(3), <b><a href="/docs/linux/man/3-cdk_display/">cdk_display</a></b>(3), <b><a href="/docs/linux/man/3-cdk_position/">cdk_position</a></b>(3), <b><a href="/docs/linux/man/3-cdk_screen/">cdk_screen</a></b>(3)</p>

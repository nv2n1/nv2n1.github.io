---
title: "setCDKButtonboxBackgroundAttrib(3)"
name: "setcdkbuttonboxbackgroundattrib"
section: "3"
letter: "s"
url: "/docs/linux/man/3-setcdkbuttonboxbackgroundattrib/"
description: "cdk_buttonbox – Cdk buttonbox widget"
---

<p>cdk_buttonbox – <i>Cdk</i> buttonbox widget</p> <h2>SYNOPSIS</h2>
<p>cc [ flag ... ] file ... -lcdk [ library ... ]</p><pre><code>#include &lt;cdk.h&gt;</code></pre><dl> 
<dt><b>int activateCDKButtonbox (</b></dt> 
<dd> <pre><b>CDKBUTTONBOX *</b><i>buttonbox</i><b>,</b>
<b>chtype * </b><i>actions</i><b>);</b></pre> </dd> 
<dt><b>void destroyCDKButtonbox (</b></dt> 
<dd> <pre><b>CDKBUTTONBOX *</b><i>buttonbox</i><b>);</b></pre> </dd> 
<dt><b>void drawCDKButtonbox (</b></dt> 
<dd> <pre><b>CDKBUTTONBOX *</b><i>buttonbox</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void drawCDKButtonboxButtons (</b></dt> 
<dd> <pre><b>CDKBUTTONBOX *</b><i>buttonbox</i><b>);</b></pre> </dd> 
<dt><b>void eraseCDKButtonbox (</b></dt> 
<dd> <pre><b>CDKBUTTONBOX *</b><i>buttonbox</i><b>);</b></pre> </dd> 
<dt><b>boolean getCDKButtonboxBox (</b></dt> 
<dd> <pre><b>CDKBUTTONBOX *</b><i>buttonbox</i><b>);</b></pre> </dd> 
<dt><b>int getCDKButtonboxButtonCount (</b></dt> 
<dd> <pre><b>CDKBUTTONBOX *</b><i>buttonbox</i><b>);</b></pre> </dd> 
<dt><b>int getCDKButtonboxCurrentButton (</b></dt> 
<dd> <pre><b>CDKBUTTONBOX *</b><i>buttonbox</i><b>);</b></pre> </dd> 
<dt><b>chtype getCDKButtonboxHighlight (</b></dt> 
<dd> <pre><b>CDKBUTTONBOX *</b><i>buttonbox</i><b>);</b></pre> </dd> 
<dt><b>int injectCDKButtonbox (</b></dt> 
<dd> <pre><b>CDKBUTTONBOX *</b><i>buttonbox</i><b>,</b>
<b>chtype </b><i>input</i><b>);</b></pre> </dd> 
<dt><b>void moveCDKButtonbox (</b></dt> 
<dd> <pre><b>CDKBUTTONBOX *</b><i>buttonbox</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>boolean </b><i>relative</i><b>,</b>
<b>boolean </b><i>refresh</i><b>);</b></pre> </dd> 
<dt><b>CDKBUTTONBOX *newCDKButtonbox (</b></dt> 
<dd> <pre><b>CDKSCREEN *</b><i>cdkscreen</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>int </b><i>height</i><b>,</b>
<b>int </b><i>width</i><b>,</b>
<b>const char * </b><i>title</i><b>,</b>
<b>int </b><i>rows</i><b>,</b>
<b>int </b><i>cols</i><b>,</b>
<b>CDK_CONST char ** </b><i>buttons</i><b>,</b>
<b>int </b><i>buttonCount</i><b>,</b>
<b>chtype </b><i>highlight</i><b>,</b>
<b>boolean </b><i>box</i><b>,</b>
<b>boolean </b><i>shadow</i><b>);</b></pre> </dd> 
<dt><b>void positionCDKButtonbox (</b></dt> 
<dd> <pre><b>CDKBUTTONBOX *</b><i>buttonbox</i><b>);</b></pre> </dd> 
<dt><b>void setCDKButtonbox (</b></dt> 
<dd> <pre><b>CDKBUTTONBOX *</b><i>buttonbox</i><b>,</b>
<b>chtype </b><i>highlight</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void setCDKButtonboxBackgroundAttrib (</b></dt> 
<dd> <pre><b>CDKBUTTONBOX *</b><i>buttonbox</i><b>,</b>
<b>chtype </b><i>attribute</i><b>);</b></pre> </dd> 
<dt><b>void setCDKButtonboxBackgroundColor (</b></dt> 
<dd> <pre><b>CDKBUTTONBOX *</b><i>buttonbox</i><b>,</b>
<b>const char * </b><i>color</i><b>);</b></pre> </dd> 
<dt><b>void setCDKButtonboxBox (</b></dt> 
<dd> <pre><b>CDKBUTTONBOX *</b><i>buttonbox</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void setCDKButtonboxBoxAttribute (</b></dt> 
<dd> <pre><b>CDKBUTTONBOX *</b><i>buttonbox</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKButtonboxCurrentButton (</b></dt> 
<dd> <pre><b>CDKBUTTONBOX *</b><i>buttonbox</i><b>,</b>
<b>int </b><i>button</i><b>);</b></pre> </dd> 
<dt><b>void setCDKButtonboxHighlight (</b></dt> 
<dd> <pre><b>CDKBUTTONBOX *</b><i>buttonbox</i><b>,</b>
<b>chtype </b><i>highlight</i><b>);</b></pre> </dd> 
<dt><b>void setCDKButtonboxHorizontalChar (</b></dt> 
<dd> <pre><b>CDKBUTTONBOX *</b><i>buttonbox</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKButtonboxLLChar (</b></dt> 
<dd> <pre><b>CDKBUTTONBOX *</b><i>buttonbox</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKButtonboxLRChar (</b></dt> 
<dd> <pre><b>CDKBUTTONBOX *</b><i>buttonbox</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKButtonboxPostProcess (</b></dt> 
<dd> <pre><b>CDKBUTTONBOX *</b><i>buttonbox</i><b>,</b>
<b>PROCESSFN </b><i>callback</i><b>,</b>
<b>void * </b><i>data</i><b>);</b></pre> </dd> 
<dt><b>void setCDKButtonboxPreProcess (</b></dt> 
<dd> <pre><b>CDKBUTTONBOX *</b><i>buttonbox</i><b>,</b>
<b>PROCESSFN </b><i>callback</i><b>,</b>
<b>void * </b><i>data</i><b>);</b></pre> </dd> 
<dt><b>void setCDKButtonboxULChar (</b></dt> 
<dd> <pre><b>CDKBUTTONBOX *</b><i>buttonbox</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKButtonboxURChar (</b></dt> 
<dd> <pre><b>CDKBUTTONBOX *</b><i>buttonbox</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKButtonboxVerticalChar (</b></dt> 
<dd> <pre><b>CDKBUTTONBOX *</b><i>buttonbox</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The Cdk buttonbox widget creates a buttonbox box with a message and a varied number of buttons to choose from. The following functions create or manipulate the Cdk buttonbox box widget.</p> <h2>AVAILABLE FUNCTIONS</h2>
<dl> 
<dt><b>activateCDKButtonbox</b></dt> 
<dd>activates the buttonbox widget and lets the user interact with the widget.</dd>
</dl> <ul> <li>The parameter <b>buttonbox</b> is a pointer to a non-NULL buttonbox widget.</li> <li>If the <b>actions</b> parameter is passed with a non-NULL value, the characters in the array will be injected into the widget.</li>
</ul>
<dl> 
 
<dd>To activate the widget interactively pass in a <i>NULL</i> pointer for <b>actions</b>.</dd>
<dd>If the character entered into this widget is <i>RETURN</i> or <i>TAB</i> then this function will return a value from 0 to the number of buttons -1, representing the button selected. It will also set the widget data <i>exitType</i> to <i>vNORMAL</i>.</dd> 
 
<dd>If the character entered into this widget was <i>ESCAPE</i> then the widget will return a value of -1 and the widget data <i>exitType</i> will be set to <i>vESCAPE_HIT</i>.</dd></dl>
<dl> 
<dt><b>destroyCDKButtonbox</b></dt> 
<dd>removes the widget from the screen and releases any memory the object used.</dd> 
<dt><b>drawCDKButtonbox</b></dt> 
<dd>draws the buttonbox widget on the screen.</dd>
<dd>If the <b>box</b> parameter is true, the widget is drawn with a box.</dd></dl>
<dl> 
<dt><b>drawCDKButtonboxButtons</b></dt> 
<dd>draws the buttons.</dd> 
<dt><b>eraseCDKButtonbox</b></dt> 
<dd>removes the widget from the screen. This does <i>NOT</i> destroy the widget.</dd> 
<dt><b>getCDKButtonboxBox</b></dt> 
<dd>returns true if the widget will be drawn with a box around it.</dd> 
<dt><b>getCDKButtonboxButtonCount</b></dt> 
<dd>returns the number of buttons in the button box.</dd> 
<dt><b>getCDKButtonboxCurrentButton</b></dt> 
<dd>returns the current button-number.</dd> 
<dt><b>getCDKButtonboxHighlight</b></dt> 
<dd>returns the highlight attribute of the widget.</dd> 
<dt><b>injectCDKButtonbox</b></dt> 
<dd>injects a single character into the widget.</dd>
</dl> <ul> <li>The parameter <b>buttonbox</b> is a pointer to a non-NULL buttonbox widget.</li> <li>The parameter <b>character</b> is the character to inject into the widget.</li>
</ul> <dl> 
 
<dd>The return value and side-effect (setting the widget data <i>exitType</i>) depend upon the injected character:</dd>
</dl> <dl> 
<dt><i>RETURN</i> or <i>TAB</i></dt> 
<dd>the function returns a value ranging from zero to one less than the number of buttons, representing the button selected. The widget data <i>exitType</i> is set to <i>vNORMAL</i>.</dd> 
<dt><i>ESCAPE</i></dt> 
<dd>the function returns -1. <i>vESCAPE_HIT</i>. The widget data <i>exitType</i> is set to <i>vESCAPE_HIT</i>.</dd> 
<dt>Otherwise</dt> 
<dd>unless modified by preprocessing, postprocessing or key bindings, the function returns -1. The widget data <i>exitType</i> is set to <i>vEARLY_EXIT</i>.</dd>
</dl> <dl> 
<dt><b>moveCDKButtonbox</b></dt> 
<dd>moves the given widget to the given position.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The parameters <b>xpos</b> and <b>ypos</b> are the new position of the widget.</dd>
<dd>The parameter <b>xpos</b> may be an integer or one of the pre-defined values <i>TOP</i>, <i>BOTTOM</i>, and <i>CENTER</i>.</dd> 
 
<dd>The parameter <b>ypos</b> may be an integer or one of the pre-defined values <i>LEFT</i>, <i>RIGHT</i>, and <i>CENTER</i>.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>The parameter <b>relative</b> states whether the <b>xpos</b>/<b>ypos</b> pair is a relative move or an absolute move.</dd>
<dd>For example, if <b>xpos</b> = 1 and <b>ypos</b> = 2 and <b>relative</b> = <b>TRUE</b>, then the widget would move one row down and two columns right. If the value of <b>relative</b> was <b>FALSE</b>, then the widget would move to the position (1,2).</dd> 
 
<dd>Do not use the values <i>TOP</i>, <i>BOTTOM</i>, <i>LEFT</i>, <i>RIGHT</i>, or <i>CENTER</i> when <b>relative</b> = <i>TRUE</i>. (weird things may happen).</dd></dl>
<dl> 
<dt>•</dt> 
<dd>The final parameter <b>refresh</b> is a boolean value which states whether the widget will get refreshed after the move.</dd>
</dl> <dl> 
<dt><b>newCDKButtonbox</b></dt> 
<dd>creates a pointer to a buttonbox widget. Parameters:</dd>
</dl> <dl> 
<dt><b>screen</b></dt> 
<dd>is the screen you wish this widget to be placed in.</dd> 
<dt><b>xpos</b></dt> 
<dd>controls the placement of the object along the horizontal axis. It may be an integer or one of the pre-defined values <i>LEFT</i>, <i>RIGHT</i>, and <i>CENTER</i>.</dd> 
<dt><b>ypos</b></dt> 
<dd>controls the placement of the object along the vertical axis. It be an integer value or one of the pre-defined values <i>TOP</i>, <i>BOTTOM</i>, and <i>CENTER</i>.</dd> 
<dt><b>height</b> and</dt> 
 
<dt><b>width</b></dt> 
<dd>control the height and width of the widget.</dd> 
<dt><b>title</b></dt> 
<dd>is the title of the widget.</dd> 
<dt><b>rows</b></dt> 
<dd>is the number of rows of buttons.</dd> 
<dt><b>cols</b></dt> 
<dd>sets the number of columns.</dd> 
<dt><b>buttons</b></dt> 
<dd>is an array containing the button labels.</dd> 
<dt><b>buttonCount</b></dt> 
<dd>is the number of elements in the <b>buttons</b> array.</dd> 
<dt><b>highlight</b></dt> 
<dd>is the attribute of the currently highlighted button.</dd> 
<dt><b>box</b></dt> 
<dd>is true if the widget should be drawn with a box around it.</dd> 
<dt><b>shadow</b></dt> 
<dd>turns the shadow on or off around this widget.</dd>
<dd>If the widget could not be created then a <i>NULL</i> pointer is returned.</dd></dl>
<dl> 
<dt><b>positionCDKButtonbox</b></dt> 
<dd>allows the user to move the widget around the screen via the cursor/keypad keys. See <b>cdk_position (3)</b> for key bindings.</dd> 
<dt><b>setCDKButtonbox</b></dt> 
<dd>lets the programmer modify certain elements of an existing buttonbox widget.</dd>
<dd>The parameter names correspond to the same parameter names listed in the <b>newCDKButtonbox</b> function.</dd></dl>
<dl> 
<dt><b>setCDKButtonboxBackgroundAttrib</b></dt> 
<dd>sets the background attribute of the widget.</dd>
<dd>The parameter <b>attribute</b> is a curses attribute, e.g., A_BOLD.</dd></dl>
<dl> 
<dt><b>setCDKButtonboxBackgroundColor</b></dt> 
<dd>sets the background color of the widget.</dd>
<dd>The parameter <b>color</b> is in the format of the Cdk format strings. (See <i>cdk_display</i>).</dd></dl>
<dl> 
<dt><b>setCDKButtonboxBox</b></dt> 
<dd>sets true if the widget will be drawn with a box around it.</dd> 
<dt><b>setCDKButtonboxBoxAttribute</b></dt> 
<dd>sets the attribute of the box.</dd> 
<dt><b>setCDKButtonboxCurrentButton</b></dt> 
<dd>sets the current button-number for the box.</dd> 
<dt><b>setCDKButtonboxHighlight</b></dt> 
<dd>sets the highlight attribute of the selected button.</dd> 
<dt><b>setCDKButtonboxHorizontalChar</b></dt> 
<dd>sets the horizontal drawing character for the box to the given character.</dd> 
<dt><b>setCDKButtonboxLLChar</b></dt> 
<dd>sets the lower left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKButtonboxLRChar</b></dt> 
<dd>sets the lower right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKButtonboxPostProcess</b></dt> 
<dd>allows the user to have the widget call a function after the key has been applied to the widget.</dd>
<dd>The parameter <b>function</b> is the callback function. (See <i>cdk_process</i>).</dd></dl>
<dl> 
<dt><b>setCDKButtonboxPreProcess</b></dt> 
<dd>allows the user to have the widget call a function after a key is hit and before the key is applied to the widget.</dd>
<dd>The parameter <b>function</b> is the callback function. (See <i>cdk_process</i>).</dd></dl>
<dl> 
<dt><b>setCDKButtonboxULChar</b></dt> 
<dd>sets the upper left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKButtonboxURChar</b></dt> 
<dd>sets the upper right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKButtonboxVerticalChar</b></dt> 
<dd>sets the vertical drawing character for the box to the given character.</dd>
</dl> <h2>KEY BINDINGS</h2>
<p>When the widget is activated there are several default key bindings which will help the user enter or manipulate the information quickly. The following table outlines the keys and their actions for this widget.</p>

<table border="1" style="border-style: solid;"> <tr style="border-bottom-style: double;"> <td><b>Key Action</b></td> </tr> <tr> <td>Left Arrow</td> <td>Selects the button to the left of the current button.</td> </tr> <tr> <td>Right Arrow</td> <td>Selects the button to the right of the current button.</td> </tr> <tr> <td>Tab</td> <td>Selects the button to the right of the current button.</td> </tr> <tr> <td>Space</td> <td>Selects the button to the right of the current button.</td> </tr> <tr> <td>Return</td> <td>Exits the widget and returns the index of the selected button. This also sets the widget data <i>exitType</i> to <i>vNORMAL</i>.</td> </tr> <tr> <td>Tab</td> <td>Exits the widget and returns the index of the selected button. This also sets the widget data <i>exitType</i> to <i>vNORMAL</i>.</td> </tr> <tr> <td>Escape</td> <td>Exits the widget and returns -1. This also sets the widget data <i>exitType</i> to <i>vESCAPE_HIT</i>.</td> </tr> <tr> <td>Ctrl-L</td> <td>Refreshes the screen.</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cdk/">cdk</a></b>(3), <b><a href="/docs/linux/man/3-cdk_binding/">cdk_binding</a></b>(3), <b><a href="/docs/linux/man/3-cdk_display/">cdk_display</a></b>(3), <b><a href="/docs/linux/man/3-cdk_position/">cdk_position</a></b>(3), <b><a href="/docs/linux/man/3-cdk_process/">cdk_process</a></b>(3), <b><a href="/docs/linux/man/3-cdk_screen/">cdk_screen</a></b>(3)</p>

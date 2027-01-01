---
title: "setCDKDialogBackgroundAttrib(3)"
name: "setcdkdialogbackgroundattrib"
section: "3"
letter: "s"
url: "/docs/linux/man/3-setcdkdialogbackgroundattrib/"
description: "cdk_dialog – Cdk dialog widget"
---

<p>cdk_dialog – <i>Cdk</i> dialog widget</p> <h2>SYNOPSIS</h2>
<p>cc [ flag ... ] file ... -lcdk [ library ... ]</p><pre><code>#include &lt;cdk.h&gt;</code></pre><dl> 
<dt><b>int activateCDKDialog (</b></dt> 
<dd> <pre><b>CDKDIALOG *</b><i>dialog</i><b>,</b>
<b>chtype * </b><i>actions</i><b>);</b></pre> </dd> 
<dt><b>void destroyCDKDialog (</b></dt> 
<dd> <pre><b>CDKDIALOG *</b><i>dialog</i><b>);</b></pre> </dd> 
<dt><b>void drawCDKDialog (</b></dt> 
<dd> <pre><b>CDKDIALOG *</b><i>dialog</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void drawCDKDialogButtons (</b></dt> 
<dd> <pre><b>CDKDIALOG *</b><i>dialog</i><b>);</b></pre> </dd> 
<dt><b>void eraseCDKDialog (</b></dt> 
<dd> <pre><b>CDKDIALOG *</b><i>dialog</i><b>);</b></pre> </dd> 
<dt><b>boolean getCDKDialog (</b></dt> 
<dd> <pre><b>CDKDIALOG *</b><i>dialog</i><b>);</b></pre> </dd> 
<dt><b>boolean getCDKDialogBox (</b></dt> 
<dd> <pre><b>CDKDIALOG *</b><i>dialog</i><b>);</b></pre> </dd> 
<dt><b>chtype getCDKDialogHighlight (</b></dt> 
<dd> <pre><b>CDKDIALOG *</b><i>dialog</i><b>);</b></pre> </dd> 
<dt><b>boolean getCDKDialogSeparator (</b></dt> 
<dd> <pre><b>CDKDIALOG *</b><i>dialog</i><b>);</b></pre> </dd> 
<dt><b>int injectCDKDialog (</b></dt> 
<dd> <pre><b>CDKDIALOG *</b><i>dialog</i><b>,</b>
<b>chtype </b><i>input</i><b>);</b></pre> </dd> 
<dt><b>void moveCDKDialog (</b></dt> 
<dd> <pre><b>CDKDIALOG *</b><i>dialog</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>boolean </b><i>relative</i><b>,</b>
<b>boolean </b><i>refresh</i><b>);</b></pre> </dd> 
<dt><b>CDKDIALOG *newCDKDialog (</b></dt> 
<dd> <pre><b>CDKSCREEN *</b><i>cdkscreen</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>CDK_CONST char ** </b><i>message</i><b>,</b>
<b>int </b><i>rows</i><b>,</b>
<b>CDK_CONST char ** </b><i>buttons</i><b>,</b>
<b>int </b><i>buttonCount</i><b>,</b>
<b>chtype </b><i>highlight</i><b>,</b>
<b>boolean </b><i>separator</i><b>,</b>
<b>boolean </b><i>box</i><b>,</b>
<b>boolean </b><i>shadow</i><b>);</b></pre> </dd> 
<dt><b>void positionCDKDialog (</b></dt> 
<dd> <pre><b>CDKDIALOG *</b><i>dialog</i><b>);</b></pre> </dd> 
<dt><b>void setCDKDialogBox (</b></dt> 
<dd> <pre><b>CDKDIALOG *</b><i>dialog</i><b>,</b>
<b>boolean </b><i>boxWidget</i><b>);</b></pre> </dd> 
<dt><b>void setCDKDialog (</b></dt> 
<dd> <pre><b>CDKDIALOG *</b><i>dialog</i><b>,</b>
<b>chtype </b><i>highlight</i><b>,</b>
<b>boolean </b><i>separator</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void setCDKDialogBackgroundAttrib (</b></dt> 
<dd> <pre><b>CDKDIALOG *</b><i>dialog</i><b>,</b>
<b>chtype </b><i>attribute</i><b>);</b></pre> </dd> 
<dt><b>void setCDKDialogBackgroundColor (</b></dt> 
<dd> <pre><b>CDKDIALOG *</b><i>dialog</i><b>,</b>
<b>const char * </b><i>color</i><b>);</b></pre> </dd> 
<dt><b>void setCDKDialogBox (</b></dt> 
<dd> <pre><b>CDKDIALOG *</b><i>dialog</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void setCDKDialogBoxAttribute (</b></dt> 
<dd> <pre><b>CDKDIALOG *</b><i>dialog</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKDialogHighlight (</b></dt> 
<dd> <pre><b>CDKDIALOG *</b><i>dialog</i><b>,</b>
<b>chtype </b><i>highlight</i><b>);</b></pre> </dd> 
<dt><b>void setCDKDialogHorizontalChar (</b></dt> 
<dd> <pre><b>CDKDIALOG *</b><i>dialog</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKDialogLLChar (</b></dt> 
<dd> <pre><b>CDKDIALOG *</b><i>dialog</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKDialogLRChar (</b></dt> 
<dd> <pre><b>CDKDIALOG *</b><i>dialog</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKDialogPostProcess (</b></dt> 
<dd> <pre><b>CDKDIALOG *</b><i>dialog</i><b>,</b>
<b>PROCESSFN </b><i>callback</i><b>,</b>
<b>void * </b><i>data</i><b>);</b></pre> </dd> 
<dt><b>void setCDKDialogPreProcess (</b></dt> 
<dd> <pre><b>CDKDIALOG *</b><i>dialog</i><b>,</b>
<b>PROCESSFN </b><i>callback</i><b>,</b>
<b>void * </b><i>data</i><b>);</b></pre> </dd> 
<dt><b>void setCDKDialogSeparator (</b></dt> 
<dd> <pre><b>CDKDIALOG *</b><i>dialog</i><b>,</b>
<b>boolean </b><i>separator</i><b>);</b></pre> </dd> 
<dt><b>void setCDKDialogULChar (</b></dt> 
<dd> <pre><b>CDKDIALOG *</b><i>dialog</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKDialogURChar (</b></dt> 
<dd> <pre><b>CDKDIALOG *</b><i>dialog</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKDialogVerticalChar (</b></dt> 
<dd> <pre><b>CDKDIALOG *</b><i>dialog</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The Cdk dialog widget creates a dialog box with a message and a varied number of buttons to choose from. The following functions create or manipulate the Cdk dialog box widget.</p> <h2>AVAILABLE FUNCTIONS</h2>
<dl> 
<dt><b>activateCDKDialog</b></dt> 
<dd>activates the dialog widget and lets the user interact with the widget.</dd>
</dl> <ul> <li>The parameter <b>dialog</b> is a pointer to a non-NULL dialog widget.</li> <li>If the <b>actions</b> parameter is passed with a non-NULL value, the characters in the array will be injected into the widget.</li>
</ul>
<dl> 
 
<dd>To activate the widget interactively pass in a <i>NULL</i> pointer for <b>actions</b>.</dd>
<dd>If the character entered into this widget is <i>RETURN</i> or <i>TAB</i> then this function will return a value from 0 to the number of buttons -1, representing the button selected. It also sets the widget data <i>exitType</i> to <i>vNORMAL</i>.</dd> 
 
<dd>If the character entered into this widget was <i>ESCAPE</i>, then the widget returns a value of -1 and the widget data <i>exitType</i> will be set to <i>vESCAPE_HIT</i>.</dd></dl>
<dl> 
<dt><b>destroyCDKDialog</b></dt> 
<dd>removes the widget from the screen and frees memory the object used.</dd> 
<dt><b>drawCDKDialog</b></dt> 
<dd>draws the dialog widget on the screen.</dd>
<dd>If the <b>box</b> parameter is true, the widget is drawn with a box.</dd></dl>
<dl> 
<dt><b>drawCDKDialogButtons</b></dt> 
<dd>draws the dialog buttons and the separation line.</dd> 
<dt><b>eraseCDKDialog</b></dt> 
<dd>removes the widget from the screen. This does <i>NOT</i> destroy the widget.</dd> 
<dt><b>getCDKDialog</b></dt> 
<dd>returns true if the list will be drawn with a box around it.</dd> 
<dt><b>getCDKDialogBox</b></dt> 
<dd>returns true if the dialog will be drawn with a box around it.</dd> 
<dt><b>getCDKDialogHighlight</b></dt> 
<dd>returns the highlight attribute of the widget.</dd> 
<dt><b>getCDKDialogSeparator</b></dt> 
<dd>returns the state of the separator flag.</dd> 
<dt><b>injectCDKDialog</b></dt> 
<dd>injects a single character into the widget.</dd>
</dl> <ul> <li>The parameter <b>dialog</b> is a pointer to a non-NULL dialog widget.</li> <li>The parameter <b>character</b> is the character to inject into the widget.</li>
</ul> <dl> 
 
<dd>The return value and side-effect (setting the widget data <i>exitType</i>) depend upon the injected character:</dd>
</dl> <dl> 
<dt><i>RETURN</i> or <i>TAB</i></dt> 
<dd>the function returns a value from zero to one less than the number of buttons, representing the button selected. The widget data <i>exitType</i> is set to <i>vNORMAL</i>.</dd> 
<dt><i>ESCAPE</i></dt> 
<dd>the function returns -1. The widget data <i>exitType</i> is set to <i>vESCAPE_HIT</i>.</dd> 
<dt>Otherwise</dt> 
<dd>unless modified by preprocessing, postprocessing or key bindings, the function returns -1. The widget data <i>exitType</i> is set to <i>vEARLY_EXIT</i>.</dd>
</dl> <dl> 
<dt><b>moveCDKDialog</b></dt> 
<dd>moves the given widget to the given position.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The parameters <b>xpos</b> and <b>ypos</b> are the new position of the widget.</dd>
<dd>The parameter <b>xpos</b> may be an integer or one of the pre-defined values <i>TOP</i>, <i>BOTTOM</i>, and <i>CENTER</i>.</dd> 
 
<dd>The parameter <b>ypos</b> may be an integer or one of the pre-defined values <i>LEFT</i>, <i>RIGHT</i>, and <i>CENTER</i>.</dd> 
 
<dd>The parameter <b>relative</b> states whether the <b>xpos</b>/<b>ypos</b> pair is a relative move or an absolute move.</dd> 
 
<dd>For example, if <b>xpos</b> = 1 and <b>ypos</b> = 2 and <b>relative</b> = <b>TRUE</b>, then the widget would move one row down and two columns right. If the value of <b>relative</b> was <b>FALSE</b>, then the widget would move to the position (1,2).</dd> 
 
<dd>Do not use the values <i>TOP</i>, <i>BOTTOM</i>, <i>LEFT</i>, <i>RIGHT</i>, or <i>CENTER</i> when <b>relative</b> = <i>TRUE</i>. (weird things may happen).</dd></dl>
<dl> 
<dt>•</dt> 
<dd>The final parameter <b>refresh</b> is a boolean value which states whether the widget will get refreshed after the move.</dd>
</dl> <dl> 
<dt><b>newCDKDialog</b></dt> 
<dd>creates a dialog widget and returns a pointer to it. Parameters:</dd>
</dl> <dl> 
<dt><b>screen</b></dt> 
<dd>is the screen you wish this widget to be placed in.</dd> 
<dt><b>xpos</b></dt> 
<dd>controls the placement of the object along the horizontal axis. It may be integer or one of the pre-defined values <i>LEFT</i>, <i>RIGHT</i>, and <i>CENTER</i>.</dd> 
<dt><b>ypos</b></dt> 
<dd>controls the placement of the object along the vertical axis. It may be an integer or one of the pre-defined values <i>TOP</i>, <i>BOTTOM</i>, and <i>CENTER</i>.</dd> 
<dt><b>message</b></dt> 
<dd>is the text to be displayed in the message region of the dialog box.</dd> 
<dt><b>rows</b></dt> 
<dd>is the number of elements in the <b>message</b> list.</dd> 
<dt><b>buttons</b></dt> 
<dd>is an array containing the button labels to be displayed on the bottom of the dialog box.</dd> 
<dt><b>buttonCount</b></dt> 
<dd>is the number of elements in the <b>buttons</b> array.</dd> 
<dt><b>highlight</b></dt> 
<dd>is the attribute of the currently highlighted button.</dd> 
<dt><b>box</b></dt> 
<dd>is true if the widget should be drawn with a box around it.</dd> 
<dt><b>separator</b></dt> 
<dd>is true if a separator line should be drawn between the message region and the buttons.</dd> 
<dt><b>shadow</b></dt> 
<dd>turns the shadow on or off around this widget.</dd>
<dd>If the widget could not be created then a <i>NULL</i> pointer is returned.</dd></dl>
<dl> 
<dt><b>positionCDKDialog</b></dt> 
<dd>allows the user to move the widget around the screen via the cursor/keypad keys. See <b>cdk_position (3)</b> for key bindings.</dd> 
<dt><b>setCDKDialogBox</b></dt> 
<dd>sets whether the widget will be drawn with a box around it.</dd> 
<dt><b>setCDKDialog</b></dt> 
<dd>lets the programmer modify certain elements of an existing dialog widget.</dd>
<dd>The parameter names correspond to the same parameter names listed in the <b>newCDKDialog</b> function.</dd></dl>
<dl> 
<dt><b>setCDKDialogBackgroundAttrib</b></dt> 
<dd>sets the background attribute of the widget.</dd>
<dd>The parameter <b>attribute</b> is a curses attribute, e.g., A_BOLD.</dd></dl>
<dl> 
<dt><b>setCDKDialogBackgroundColor</b></dt> 
<dd>sets the background color of the widget.</dd>
<dd>The parameter <b>color</b> is in the format of the Cdk format strings.</dd> 
 
<dd>See <b>cdk_display (3)</b>. <b>setCDKDialogBox</b> sets the box attribute of the dialog widget.</dd></dl>
<dl> 
<dt><b>setCDKDialogBoxAttribute</b></dt> 
<dd>function sets the attribute of the box.</dd> 
<dt><b>setCDKDialogHighlight</b></dt> 
<dd>sets the highlight attribute of the selected button.</dd> 
<dt><b>setCDKDialogHorizontalChar</b></dt> 
<dd>sets the horizontal drawing character for the box to the given character.</dd> 
<dt><b>setCDKDialogLLChar</b></dt> 
<dd>sets the lower left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKDialogLRChar</b></dt> 
<dd>sets the lower right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKDialogPreProcess</b></dt> 
<dd>allows the user to have the widget call a function after a key is hit and before the key is applied to the widget.</dd>
</dl> <ul> <li>The parameter <b>function</b> is the callback function.</li> <li>The parameter <b>data</b> is a pointer to <i>void</i>.</li>
</ul> <dl> 
 
<dd>To learn more about pre-processing see <b><a href="/docs/linux/man/3-cdk_process/">cdk_process</a></b>(3).</dd>
</dl>
<dl> 
<dt><b>setCDKDialogPostProcess</b></dt> 
<dd>allows the user to have the widget call a function after the key has been applied to the widget.</dd>
</dl> <ul> <li>The parameter <b>function</b> is the callback function.</li> <li>The parameter <b>data</b> points to data passed to the callback function.</li>
</ul> <dl> 
 
<dd>To learn more about post-processing see <b><a href="/docs/linux/man/3-cdk_process/">cdk_process</a></b>(3).</dd>
</dl>
<dl> 
<dt><b>setCDKDialogSeparator</b></dt> 
<dd>sets the boolean flag whether the widget will be drawn with the separator bar between the buttons and the message area.</dd> 
<dt><b>setCDKDialogULChar</b></dt> 
<dd>function sets the upper left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKDialogURChar</b></dt> 
<dd>sets the upper right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKDialogVerticalChar</b></dt> 
<dd>sets the vertical drawing character for the box to the given character.</dd>
</dl> <h2>KEY BINDINGS</h2>
<p>When the widget is activated there are several default key bindings which will help the user enter or manipulate the information quickly. The following table outlines the keys and their actions for this widget.</p>

<table border="1" style="border-style: solid;"> <tr style="border-bottom-style: double;"> <td><b>Key</b></td> <td>Action</td> </tr> <tr> <td>Left Arrow</td> <td>Selects the button to the left of the current button.</td> </tr> <tr> <td>Right Arrow</td> <td>Selects the button to the right of the current button.</td> </tr> <tr> <td>Tab</td> <td>Selects the button to the right of the current button.</td> </tr> <tr> <td>Space</td> <td>Selects the button to the right of the current button.</td> </tr> <tr> <td>Return</td> <td>Exits the widget and returns the index of the selected button. This also sets the widget data <i>exitType</i> to <i>vNORMAL</i>.</td> </tr> <tr> <td>Tab</td> <td>Exits the widget and returns the index of the selected button. This also sets the widget data <i>exitType</i> to <i>vNORMAL</i>.</td> </tr> <tr> <td>Escape</td> <td>Exits the widget and returns -1. This also sets the widget data <i>exitType</i> to <i>vESCAPE_HIT</i>.</td> </tr> <tr> <td>Ctrl-L</td> <td>Refreshes the screen.</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cdk/">cdk</a></b>(3), <b><a href="/docs/linux/man/3-cdk_binding/">cdk_binding</a></b>(3), <b><a href="/docs/linux/man/3-cdk_display/">cdk_display</a></b>(3), <b><a href="/docs/linux/man/3-cdk_position/">cdk_position</a></b>(3), <b><a href="/docs/linux/man/3-cdk_process/">cdk_process</a></b>(3), <b><a href="/docs/linux/man/3-cdk_screen/">cdk_screen</a></b>(3)</p>

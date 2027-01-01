---
title: "setCDKItemlistBackgroundAttrib(3)"
name: "setcdkitemlistbackgroundattrib"
section: "3"
letter: "s"
url: "/docs/linux/man/3-setcdkitemlistbackgroundattrib/"
description: "cdk_itemlist – Cdk itemlist widget."
---

<p>cdk_itemlist – <i>Cdk</i> itemlist widget.</p> <h2>SYNOPSIS</h2>
<p>cc [ flag ... ] file ... -lcdk [ library ... ]</p><pre><code>#include &lt;cdk.h&gt;</code></pre><dl> 
<dt><b>int activateCDKItemlist (</b></dt> 
<dd> <pre><b>CDKITEMLIST *</b><i>itemlist</i><b>,</b>
<b>chtype *</b><i>actions</i><b>);</b></pre> </dd> 
<dt><b>void destroyCDKItemlist (</b></dt> 
<dd> <pre><b>CDKITEMLIST *</b><i>itemlist</i><b>);</b></pre> </dd> 
<dt><b>void drawCDKItemlist (</b></dt> 
<dd> <pre><b>CDKITEMLIST *</b><i>itemlist</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void drawCDKItemlistField (</b></dt> 
<dd> <pre><b>CDKITEMLIST *</b><i>itemlist</i><b>,</b>
<b>boolean </b><i>highlight</i><b>);</b></pre> </dd> 
<dt><b>void eraseCDKItemlist (</b></dt> 
<dd> <pre><b>CDKITEMLIST *</b><i>itemlist</i><b>);</b></pre> </dd> 
<dt><b>boolean getCDKItemlistBox (</b></dt> 
<dd> <pre><b>CDKITEMLIST *</b><i>itemlist</i><b>);</b></pre> </dd> 
<dt><b>int getCDKItemlistCurrentItem (</b></dt> 
<dd> <pre><b>CDKITEMLIST *</b><i>itemlist</i><b>);</b></pre> </dd> 
<dt><b>int getCDKItemlistDefaultItem (</b></dt> 
<dd> <pre><b>CDKITEMLIST *</b><i>itemlist</i><b>);</b></pre> </dd> 
<dt><b>chtype **getCDKItemlistValues (</b></dt> 
<dd> <pre><b>CDKITEMLIST *</b><i>itemlist</i><b>,</b>
<b>int *</b><i>listSize</i><b>);</b></pre> </dd> 
<dt><b>int injectCDKItemlist (</b></dt> 
<dd> <pre><b>CDKITEMLIST *</b><i>itemlist</i><b>,</b>
<b>chtype </b><i>input</i><b>);</b></pre> </dd> 
<dt><b>void moveCDKItemlist (</b></dt> 
<dd> <pre><b>CDKITEMLIST *</b><i>itemlist</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>boolean </b><i>relative</i><b>,</b>
<b>boolean </b><i>refresh</i><b>);</b></pre> </dd> 
<dt><b>CDKITEMLIST *newCDKItemlist (</b></dt> 
<dd> <pre><b>CDKSCREEN *</b><i>cdkscreen</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>const char *</b><i>title</i><b>,</b>
<b>const char *</b><i>label</i><b>,</b>
<b>CDK_CONST char **</b><i>itemList</i><b>,</b>
<b>int </b><i>itemCount</i><b>,</b>
<b>int </b><i>defaultItem</i><b>,</b>
<b>boolean </b><i>box</i><b>,</b>
<b>boolean </b><i>shadow</i><b>);</b></pre> </dd> 
<dt><b>void positionCDKItemlist (</b></dt> 
<dd> <pre><b>CDKITEMLIST *</b><i>itemlist</i><b>);</b></pre> </dd> 
<dt><b>void setCDKItemlist (</b></dt> 
<dd> <pre><b>CDKITEMLIST *</b><i>itemlist</i><b>,</b>
<b>CDK_CONST char **</b><i>itemList</i><b>,</b>
<b>int </b><i>itemCount</i><b>,</b>
<b>int </b><i>currentSelection</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void setCDKItemlistBackgroundAttrib (</b></dt> 
<dd> <pre><b>CDKITEMLIST *</b><i>itemlist</i><b>,</b>
<b>chtype</b><i>attribute</i><b>);</b></pre> </dd> 
<dt><b>void setCDKItemlistBackgroundColor (</b></dt> 
<dd> <pre><b>CDKITEMLIST *</b><i>itemlist</i><b>,</b>
<b>const char *</b><i>color</i><b>);</b></pre> </dd> 
<dt><b>void setCDKItemlistBox (</b></dt> 
<dd> <pre><b>CDKITEMLIST *</b><i>itemlist</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void setCDKItemlistBoxAttribute (</b></dt> 
<dd> <pre><b>CDKITEMLIST *</b><i>itemlist</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKItemlistCurrentItem (</b></dt> 
<dd> <pre><b>CDKITEMLIST *</b><i>itemlist</i><b>,</b>
<b>int </b><i>currentItem</i><b>);</b></pre> </dd> 
<dt><b>void setCDKItemlistDefaultItem (</b></dt> 
<dd> <pre><b>CDKITEMLIST *</b><i>itemlist</i><b>,</b>
<b>int </b><i>defaultItem</i><b>);</b></pre> </dd> 
<dt><b>void setCDKItemlistHorizontalChar (</b></dt> 
<dd> <pre><b>CDKITEMLIST *</b><i>itemlist</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKItemlistLLChar (</b></dt> 
<dd> <pre><b>CDKITEMLIST *</b><i>itemlist</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKItemlistLRChar (</b></dt> 
<dd> <pre><b>CDKITEMLIST *</b><i>itemlist</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKItemlistPostProcess (</b></dt> 
<dd> <pre><b>CDKITEMLIST *</b><i>itemlist</i><b>,</b>
<b>PROCESSFN </b><i>callback</i><b>,</b>
<b>void *</b><i>data</i><b>);</b></pre> </dd> 
<dt><b>void setCDKItemlistPreProcess (</b></dt> 
<dd> <pre><b>CDKITEMLIST *</b><i>itemlist</i><b>,</b>
<b>PROCESSFN </b><i>callback</i><b>,</b>
<b>void *</b><i>data</i><b>);</b></pre> </dd> 
<dt><b>void setCDKItemlistULChar (</b></dt> 
<dd> <pre><b>CDKITEMLIST *</b><i>itemlist</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKItemlistURChar (</b></dt> 
<dd> <pre><b>CDKITEMLIST *</b><i>itemlist</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKItemlistValues (</b></dt> 
<dd> <pre><b>CDKITEMLIST *</b><i>itemlist</i><b>,</b>
<b>CDK_CONST char **</b><i>itemList</i><b>,</b>
<b>int </b><i>itemCount</i><b>);</b></pre> </dd> 
<dt><b>void setCDKItemlistVerticalChar (</b></dt> 
<dd> <pre><b>CDKITEMLIST *</b><i>itemlist</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The Cdk itemlist widget creates a widget which allows a user to select from a list of preset character strings such as the days of the week or the months of the year. The following functions create or manipulate the Cdk itemlist widget.</p> <h2>AVAILABLE FUNCTIONS</h2>
<dl> 
<dt><b>activateCDKItemlist</b></dt> 
<dd>activates the itemlist widget and lets the user interact with the widget.</dd>
</dl> <ul> <li>The parameter <b>itemlist</b> is a pointer to a non-NULL itemlist widget.</li> <li>If the <b>actions</b> parameter is passed with a non-NULL value, the characters in the array will be injected into the widget.</li>
</ul>
<dl> 
 
<dd>To activate the widget interactively pass in a <i>NULL</i> pointer for <b>actions</b>.</dd> 
 
<dd>If the character entered into this widget is <i>RETURN</i> or <i>TAB</i> then this function will return a value from 0 to the number of buttons -1, representing the button selected. It will also set the widget data <i>exitType</i> to <i>vNORMAL</i>.</dd> 
 
<dd>If the character entered into this widget was <i>ESCAPE</i> then the widget will return a -1 and the widget data <i>exitType</i> will be set to <i>vESCAPE_HIT</i>.</dd>
</dl> <dl> 
<dt><b>destroyCDKItemlist</b></dt> 
<dd>removes the widget from the screen and frees memory the object used.</dd> 
<dt><b>drawCDKItemlist</b></dt> 
<dd>draws the itemlist widget on the screen. The <b>box</b> option is true if the widget is drawn with a box.</dd> 
<dt><b>drawCDKItemlistField</b></dt> 
<dd>draws the contents of the field.</dd> 
<dt><b>eraseCDKItemlist</b></dt> 
<dd>removes the widget from the screen. This does <i>NOT</i> destroy the widget.</dd> 
<dt><b>getCDKItemlistBox</b></dt> 
<dd>returns true if the widget will be drawn with a box around it.</dd> 
<dt><b>getCDKItemlistCurrentItem</b></dt> 
<dd>returns the index of the currently displayed item in the widget.</dd> 
<dt><b>getCDKItemlistDefaultItem</b></dt> 
<dd>returns the index of the default item in the widget.</dd> 
<dt><b>getCDKItemlistValues</b></dt> 
<dd>returns the list of pointers to the items. The parameter <b>size</b> points to a location which receives the item count.</dd> 
<dt><b>injectCDKItemlist</b></dt> 
<dd>injects a single character into the widget.</dd>
</dl> <ul> <li>The parameter <b>itemlist</b> is a pointer to a non-NULL itemlist widget.</li> <li>The parameter <b>character</b> is the character to inject into the widget. The return value and side-effect (setting the widget data <i>exitType</i>) depend upon the injected character:</li>
</ul> <dl> 
<dt><i>RETURN</i> or <i>TAB</i></dt> 
<dd>the function returns a value ranging from zero to one less than the number of buttons, representing the button selected. The widget data <i>exitType</i> is set to <i>vNORMAL</i>.</dd> 
<dt><i>ESCAPE</i></dt> 
<dd>the function returns -1. The widget data <i>exitType</i> is set to <i>vESCAPE_HIT</i>.</dd> 
<dt>Otherwise</dt> 
<dd>unless modified by preprocessing, postprocessing or key bindings, the function returns -1. The widget data <i>exitType</i> is set to <i>vEARLY_EXIT</i>.</dd>
</dl> <dl> 
<dt><b>moveCDKItemlist</b></dt> 
<dd>moves the given widget to the given position.</dd>
</dl> <ul> <li>The parameters <b>xpos</b> and <b>ypos</b> are the new position of the widget.</li> <li>The parameter <b>xpos</b> may be an integer or one of the pre-defined values <i>TOP</i>, <i>BOTTOM</i>, and <i>CENTER</i>.</li> <li>The parameter <b>ypos</b> may be an integer or one of the pre-defined values <i>LEFT</i>, <i>RIGHT</i>, and <i>CENTER</i>.</li> <li>The parameter <b>relative</b> states whether the <b>xpos</b>/<b>ypos</b> pair is a relative move or an absolute move.</li>
</ul>
<dl> 
 
<dd>For example, if <b>xpos</b> = 1 and <b>ypos</b> = 2 and <b>relative</b> = <b>TRUE</b>, then the widget would move one row down and two columns right. If the value of <b>relative</b> was <b>FALSE</b>, then the widget would move to the position (1,2).</dd> 
 
<dd>Do not use the values <i>TOP</i>, <i>BOTTOM</i>, <i>LEFT</i>, <i>RIGHT</i>, or <i>CENTER</i> when <b>relative</b> = <i>TRUE</i>. (weird things may happen).</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>The final parameter <b>refresh</b> is a boolean value which states whether the widget will get refreshed after the move.</dd>
</dl> <dl> 
<dt><b>newCDKItemlist</b></dt> 
<dd>creates a pointer to an itemlist widget. Parameters:</dd>
</dl> <dl> 
<dt><b>screen</b></dt> 
<dd>is the screen you wish this widget to be placed in.</dd> 
<dt><b>xpos</b></dt> 
<dd>controls the placement of the object along the horizontal axis. It may be an integer or one of the pre-defined values <i>LEFT</i>, <i>RIGHT</i>, and <i>CENTER</i>.</dd> 
<dt><b>ypos</b></dt> 
<dd>controls the placement of the object along the vertical axis. It may be an integer or one of the pre-defined values <i>TOP</i>, <i>BOTTOM</i>, and <i>CENTER</i>.</dd> 
<dt><b>title</b></dt> 
<dd>is the string which will be displayed at the top of the widget. The title can be more than one line; just provide a carriage return character at the line break.</dd> 
<dt><b>label</b></dt> 
<dd>is the string to use as the label of the itemlist field.</dd> 
<dt><b>itemList</b></dt> 
<dd>is the list of the strings which will be displayed in the widget.</dd> 
<dt><b>itemCount</b></dt> 
<dd>is the number of elements in the list.</dd> 
<dt><b>defaultItem</b></dt> 
<dd>is the index of the default item for the list.</dd> 
<dt><b>box</b></dt> 
<dd>is true if widget should be drawn with a box around it.</dd> 
<dt><b>shadow</b></dt> 
<dd>turns the shadow on or off around this widget.</dd>
<dd>If the widget could not be created then a <i>NULL</i> pointer is returned.</dd></dl>
<dl> 
<dt><b>positionCDKItemlist</b></dt> 
<dd>allows the user to move the widget around the screen via the cursor/keypad keys. See <b>cdk_position (3)</b> for key bindings.</dd> 
<dt><b>setCDKItemlist</b></dt> 
<dd>lets the programmer modify certain elements of an existing itemlist widget. The parameter names correspond to the same parameter names listed in the <b>newCDKItemlist</b> function.</dd> 
<dt><b>setCDKItemlistBackgroundAttrib</b></dt> 
<dd>the background color attribute the widget. The parameter <b>attribute</b> is a curses attribute, e.g., A_BOLD.</dd> 
<dt><b>setCDKItemlistBackgroundColor</b></dt> 
<dd>sets the background color of the widget. The parameter <b>color</b> is in the format of the Cdk format strings. See <b>cdk_display (3)</b>.</dd> 
<dt><b>setCDKItemlistBox</b></dt> 
<dd>sets whether the widget will be drawn with a box around it.</dd> 
<dt><b>setCDKItemlistBoxAttribute</b></dt> 
<dd>sets the attribute of the box.</dd> 
<dt><b>setCDKItemlistCurrentItem</b></dt> 
<dd>sets the currently displayed item in the widget.</dd> 
<dt><b>setCDKItemlistDefaultItem</b></dt> 
<dd>sets the default item in the widget.</dd> 
<dt><b>setCDKItemlistHorizontalChar</b></dt> 
<dd>sets the horizontal drawing character for the box to the given character.</dd> 
<dt><b>setCDKItemlistLLChar</b></dt> 
<dd>sets the lower left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKItemlistLRChar</b></dt> 
<dd>sets the lower right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKItemlistPostProcess</b></dt> 
<dd>allows the user to have the widget call a function after the key has been applied to the widget.</dd>
</dl> <ul> <li>The parameter <b>function</b> is the callback function.</li> <li>The parameter <b>data</b> points to data passed to the callback function.</li>
</ul>
<dl> 
 
<dd>To learn more about post-processing see <b><a href="/docs/linux/man/3-cdk_process/">cdk_process</a></b>(3).</dd>
</dl> <dl> 
<dt><b>setCDKItemlistPreProcess</b></dt> 
<dd>allows the user to have the widget call a function after a key is hit and before the key is applied to the widget.</dd>
</dl> <ul> <li>The parameter <b>function</b> is the callback function.</li> <li>The parameter <b>data</b> points to data passed to the callback function.</li>
</ul>
<dl> 
 
<dd>To learn more about pre-processing see <b><a href="/docs/linux/man/3-cdk_process/">cdk_process</a></b>(3).</dd>
</dl> <dl> 
<dt><b>setCDKItemlistULChar</b></dt> 
<dd>sets the upper left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKItemlistURChar</b></dt> 
<dd>sets the upper right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKItemlistValues</b></dt> 
<dd>sets the contents of the list from an array of string pointers <b>item</b> whose final index is given by <b>count</b>. If <b>defaultItem</b> is in the range 0..<b>count</b>, that sets the default item value for the list.</dd> 
<dt><b>setCDKItemlistVerticalChar</b></dt> 
<dd>sets the vertical drawing character for the box to the given character.</dd>
</dl> <h2>KEY BINDINGS</h2>
<p>When the widget is activated there are several default key bindings which will help the user enter or manipulate the information quickly. The following table outlines the keys and their actions for this widget.</p>

<table style="border-style: solid;"> <tr style="border-bottom-style: double;"> <td><b>Key</b></td> <td>Action</td> </tr> <tr> <td>Left Arrow</td> </tr> <tr> <td>Down Arrow</td> </tr> <tr> <td>-</td> </tr> <tr style="border-bottom-style: solid;"> <td>p</td> <td>Shift the list one column to the left.</td> </tr> <tr> <td>Right Arrow</td> </tr> <tr> <td>Up Arrow</td> </tr> <tr> <td>Space</td> </tr> <tr> <td>+</td> </tr> <tr style="border-bottom-style: solid;"> <td>n</td> <td>Shift the list one column to the right.</td> </tr> <tr> <td>d</td> </tr> <tr style="border-bottom-style: solid;"> <td>D</td> <td>Display the default item.</td> </tr> <tr> <td>0</td> <td>Display the first item in the list.</td> </tr> <tr style="border-bottom-style: solid;"> <td>$</td> <td>Display the last item in the list.</td> </tr> <tr> <td>Return</td> <td>Exit the widget and return an integer representing the current selection. Also set the widget data <i>exitType</i> to <i>vNORMAL</i>.</td> </tr> <tr> <td>Tab</td> <td>Exit the widget and return an integer representing the current selection. Also set the widget data <i>exitType</i> to <i>vNORMAL</i>.</td> </tr> <tr> <td>Escape</td> <td>Exit the widget and return -1. Also set the widget data <i>exitType</i> to <i>vESCAPE_HIT</i>.</td> </tr> <tr> <td>Ctrl-L</td> <td>Refreshes the screen.</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cdk/">cdk</a></b>(3), <b><a href="/docs/linux/man/3-cdk_binding/">cdk_binding</a></b>(3), <b><a href="/docs/linux/man/3-cdk_display/">cdk_display</a></b>(3), <b><a href="/docs/linux/man/3-cdk_position/">cdk_position</a></b>(3), <b><a href="/docs/linux/man/3-cdk_process/">cdk_process</a></b>(3), <b><a href="/docs/linux/man/3-cdk_screen/">cdk_screen</a></b>(3)</p>

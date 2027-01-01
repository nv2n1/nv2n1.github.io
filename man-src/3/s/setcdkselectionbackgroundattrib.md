---
title: "setCDKSelectionBackgroundAttrib(3)"
name: "setcdkselectionbackgroundattrib"
section: "3"
letter: "s"
url: "/docs/linux/man/3-setcdkselectionbackgroundattrib/"
description: "cdk_selection – Cdk selection list widget"
---

<p>cdk_selection – <i>Cdk</i> selection list widget</p> <h2>SYNOPSIS</h2>
<p>cc [ flag ... ] file ... -lcdk [ library ... ]</p><pre><code>#include &lt;cdk.h&gt;</code></pre><dl> 
<dt><b>int activateCDKSelection (</b></dt> 
<dd> <pre><b>CDKSELECTION *</b><i>selection</i><b>,</b>
<b>chtype * </b><i>actions</i><b>);</b></pre> </dd> 
<dt><b>void destroyCDKSelection (</b></dt> 
<dd> <pre><b>CDKSELECTION *</b><i>selection</i><b>);</b></pre> </dd> 
<dt><b>void drawCDKSelection (</b></dt> 
<dd> <pre><b>CDKSELECTION *</b><i>selection</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void eraseCDKSelection (</b></dt> 
<dd> <pre><b>CDKSELECTION *</b><i>selection</i><b>);</b></pre> </dd> 
<dt><b>boolean getCDKSelectionBox (</b></dt> 
<dd> <pre><b>CDKSELECTION *</b><i>selection</i><b>);</b></pre> </dd> 
<dt><b>int getCDKSelectionChoice (</b></dt> 
<dd> <pre><b>CDKSELECTION *</b><i>selection</i><b>,</b>
<b>int </b><i>index</i><b>);</b></pre> </dd> 
<dt><b>int *getCDKSelectionChoices (</b></dt> 
<dd> <pre><b>CDKSELECTION *</b><i>selection</i><b>);</b></pre> </dd> 
<dt><b>int getCDKSelectionCurrent (</b></dt> 
<dd> <pre><b>CDKSELECTION *</b><i>selection</i><b>);</b></pre> </dd> 
<dt><b>chtype getCDKSelectionHighlight (</b></dt> 
<dd> <pre><b>CDKSELECTION *</b><i>selection</i><b>);</b></pre> </dd> 
<dt><b>int getCDKSelectionItems (</b></dt> 
<dd> <pre><b>CDKSELECTION *</b><i>selection</i><b>,</b>
<b>char **</b><i>list</i><b>);</b></pre> </dd> 
<dt><b>int getCDKSelectionMode (</b></dt> 
<dd> <pre><b>CDKSELECTION *</b><i>selection</i><b>,</b>
<b>int </b><i>index</i><b>);</b></pre> </dd> 
<dt><b>int *getCDKSelectionModes (</b></dt> 
<dd> <pre><b>CDKSELECTION *</b><i>selection</i><b>);</b></pre> </dd> 
<dt><b>char *getCDKSelectionTitle (</b></dt> 
<dd> <pre><b>CDKSELECTION *</b><i>selection</i><b>);</b></pre> </dd> 
<dt><b>int injectCDKSelection (</b></dt> 
<dd> <pre><b>CDKSELECTION *</b><i>selection</i><b>,</b>
<b>chtype </b><i>input</i><b>);</b></pre> </dd> 
<dt><b>void moveCDKSelection (</b></dt> 
<dd> <pre><b>CDKSELECTION *</b><i>selection</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>boolean </b><i>relative</i><b>,</b>
<b>boolean </b><i>refresh</i><b>);</b></pre> </dd> 
<dt><b>CDKSELECTION *newCDKSelection (</b></dt> 
<dd> <pre><b>CDKSCREEN *</b><i>cdkscreen</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>int </b><i>spos</i><b>,</b>
<b>int </b><i>height</i><b>,</b>
<b>int </b><i>width</i><b>,</b>
<b>const char *</b><i>title</i><b>,</b>
<b>CDK_CONST char **</b><i>selectionList</i><b>,</b>
<b>int </b><i>selectionListLength</i><b>,</b>
<b>CDK_CONST char **</b><i>choiceList</i><b>,</b>
<b>int </b><i>choiceListLength</i><b>,</b>
<b>chtype </b><i>highlight</i><b>,</b>
<b>boolean </b><i>box</i><b>,</b>
<b>boolean </b><i>shadow</i><b>);</b></pre> </dd> 
<dt><b>void positionCDKSelection (</b></dt> 
<dd> <pre><b>CDKSELECTION *</b><i>selection</i><b>);</b></pre> </dd> 
<dt><b>void setCDKSelection (</b></dt> 
<dd> <pre><b>CDKSELECTION *</b><i>selection</i><b>,</b>
<b>chtype </b><i>highlight</i><b>,</b>
<b>int *</b><i>defChoices</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void setCDKSelectionBackgroundAttrib (</b></dt> 
<dd> <pre><b>CDKSELECTION *</b><i>selection</i><b>,</b>
<b>chtype </b><i>attribute</i><b>);</b></pre> </dd> 
<dt><b>void setCDKSelectionBackgroundColor (</b></dt> 
<dd> <pre><b>CDKSELECTION *</b><i>selection</i><b>,</b>
<b>const char * </b><i>color</i><b>);</b></pre> </dd> 
<dt><b>void setCDKSelectionBox (</b></dt> 
<dd> <pre><b>CDKSELECTION *</b><i>selection</i><b>,</b>
<b>boolean </b><i>boxWidget</i><b>);</b></pre> </dd> 
<dt><b>void setCDKSelectionBoxAttribute (</b></dt> 
<dd> <pre><b>CDKSELECTION *</b><i>selection</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKSelectionChoice (</b></dt> 
<dd> <pre><b>CDKSELECTION *</b><i>selection</i><b>,</b>
<b>int </b><i>index</i><b>,</b>
<b>int </b><i>choice</i><b>);</b></pre> </dd> 
<dt><b>void setCDKSelectionChoices (</b></dt> 
<dd> <pre><b>CDKSELECTION *</b><i>selection</i><b>,</b>
<b>int *</b><i>choices</i><b>);</b></pre> </dd> 
<dt><b>void setCDKSelectionCurrent (</b></dt> 
<dd> <pre><b>CDKSELECTION *</b><i>selection</i><b>,</b>
<b>int</b><i>index</i><b>);</b></pre> </dd> 
<dt><b>void setCDKSelectionHighlight (</b></dt> 
<dd> <pre><b>CDKSELECTION *</b><i>selection</i><b>,</b>
<b>chtype </b><i>highlight</i><b>);</b></pre> </dd> 
<dt><b>void setCDKSelectionHorizontalChar (</b></dt> 
<dd> <pre><b>CDKSELECTION *</b><i>selection</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKSelectionItems (</b></dt> 
<dd> <pre><b>CDKSELECTION *</b><i>selection</i><b>,</b>
<b>CDK_CONST char **</b><i>list</i><b>,</b>
<b>int </b><i>listSize</i><b>);</b></pre> </dd> 
<dt><b>void setCDKSelectionLLChar (</b></dt> 
<dd> <pre><b>CDKSELECTION *</b><i>selection</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKSelectionLRChar (</b></dt> 
<dd> <pre><b>CDKSELECTION *</b><i>selection</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKSelectionMode (</b></dt> 
<dd> <pre><b>CDKSELECTION *</b><i>selection</i><b>,</b>
<b>int </b><i>index</i><b>,</b>
<b>int </b><i>mode</i><b>);</b></pre> </dd> 
<dt><b>void setCDKSelectionModes (</b></dt> 
<dd> <pre><b>CDKSELECTION *</b><i>selection</i><b>,</b>
<b>int *</b><i>modes</i><b>);</b></pre> </dd> 
<dt><b>void setCDKSelectionPostProcess (</b></dt> 
<dd> <pre><b>CDKSELECTION *</b><i>selection</i><b>,</b>
<b>PROCESSFN </b><i>callback</i><b>,</b>
<b>void * </b><i>data</i><b>);</b></pre> </dd> 
<dt><b>void setCDKSelectionPreProcess (</b></dt> 
<dd> <pre><b>CDKSELECTION *</b><i>selection</i><b>,</b>
<b>PROCESSFN </b><i>callback</i><b>,</b>
<b>void * </b><i>data</i><b>);</b></pre> </dd> 
<dt><b>void setCDKSelectionTitle (</b></dt> 
<dd> <pre><b>CDKSELECTION *</b><i>selection</i><b>,</b>
<b>const char *</b><i>title</i><b>);</b></pre> </dd> 
<dt><b>void setCDKSelectionULChar (</b></dt> 
<dd> <pre><b>CDKSELECTION *</b><i>selection</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKSelectionURChar (</b></dt> 
<dd> <pre><b>CDKSELECTION *</b><i>selection</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKSelectionVerticalChar (</b></dt> 
<dd> <pre><b>CDKSELECTION *</b><i>selection</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The Cdk selection widget creates a selection list. The following functions create or manipulate the Cdk selection list widget.</p> <h2>AVAILABLE FUNCTIONS</h2>
<dl> 
<dt><b>activateCDKSelection</b></dt> 
<dd>activates the selection widget and lets the user interact with the widget.</dd>
</dl> <ul> <li>The parameter <b>selection</b> is a pointer to a non-NULL selection widget.</li> <li>If the <b>actions</b> parameter is passed with a non-NULL value, the characters in the array will be injected into the widget.</li>
</ul>
<dl> 
 
<dd>To activate the widget interactively pass in a <i>NULL</i> pointer for <b>actions</b>.</dd>
<dd>If the character entered into this widget is <i>RETURN</i> or <i>TAB</i> then this function will return 1. It will also set the widget data <i>exitType</i> to <i>vNORMAL</i>. If the character entered into this widget was <i>ESCAPE</i> then the widget will return a value of -1 and the widget data <i>exitType</i> will be set to <i>vESCAPE_HIT</i>.</dd></dl>
<dl> 
<dt><b>destroyCDKSelection</b></dt> 
<dd>removes the widget from the screen and frees memory the object used.</dd> 
<dt><b>drawCDKSelection</b></dt> 
<dd>draws the selection widget on the screen. If the <b>box</b> parameter is true, the widget is drawn with a box.</dd> 
<dt><b>eraseCDKSelection</b></dt> 
<dd>removes the widget from the screen. This does <i>NOT</i> destroy the widget.</dd> 
<dt><b>getCDKSelectionBox</b></dt> 
<dd>returns true if the widget will be drawn with a box around it.</dd> 
<dt><b>getCDKSelectionChoice</b></dt> 
<dd>returns the selection choice at the given index.</dd> 
<dt><b>getCDKSelectionChoices</b></dt> 
<dd>returns an array of the current selection choices for the widget.</dd> 
<dt><b>getCDKSelectionCurrent</b></dt> 
<dd>returns the current selection index.</dd> 
<dt><b>getCDKSelectionHighlight</b></dt> 
<dd>returns the attribute of the highlight bar.</dd> 
<dt><b>getCDKSelectionItems</b></dt> 
<dd>optionally copies the selection-list items into the caller's list, which must be large enough since this function does not allocate it. If the <i>list</i> parameter is null, no copying is done. It returns the list size whether or not the <i>list</i> parameter is null.</dd> 
<dt><b>getCDKSelectionMode</b></dt> 
<dd>returns the selection mode at the given index.</dd> 
<dt><b>getCDKSelectionModes</b></dt> 
<dd>returns an array of the current modes for the widget.</dd> 
<dt><b>getCDKSelectionTitle</b></dt> 
<dd>returns the first line of the title of the selection widget. The caller must free the returned value.</dd> 
<dt><b>injectCDKSelection</b></dt> 
<dd>injects a single character into the widget.</dd>
</dl> <ul> <li>The parameter <b>selection</b> is a pointer to a non-NULL selection widget.</li> <li>The parameter <b>character</b> is the character to inject into the widget.</li>
</ul> <dl> 
 
<dd>The return value and side-effect (setting the widget data <i>exitType</i>) depend upon the injected character:</dd>
</dl> <dl> 
<dt><i>RETURN</i> or <i>TAB</i></dt> 
<dd>the function returns 1. The widget data <i>exitType</i> is set to <i>vNORMAL</i>.</dd> 
<dt><i>ESCAPE</i></dt> 
<dd>the function returns -1. <i>vESCAPE_HIT</i>. The widget data <i>exitType</i> is set to <i>vESCAPE_HIT</i>.</dd> 
<dt>Otherwise</dt> 
<dd>unless modified by preprocessing, postprocessing or key bindings, the function returns -1. The widget data <i>exitType</i> is set to <i>vEARLY_EXIT</i>.</dd>
</dl> <dl> 
<dt><b>moveCDKSelection</b></dt> 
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
<dt><b>newCDKSelection</b></dt> 
<dd>creates a selection widget and returns a pointer to it. Parameters:</dd>
</dl> <dl> 
<dt><b>screen</b></dt> 
<dd>is the screen you wish this widget to be placed in.</dd> 
<dt><b>xpos</b></dt> 
<dd>controls the placement of the object along the horizontal axis. It may be an integer or one of the pre-defined values <i>LEFT</i>, <i>RIGHT</i>, and <i>CENTER</i>.</dd> 
<dt><b>ypos</b></dt> 
<dd>controls the placement of the object along the vertical axis. It may be an integer or one of the pre-defined values <i>TOP</i>, <i>BOTTOM</i>, and <i>CENTER</i>.</dd> 
<dt><b>spos</b></dt> 
<dd>is where the scroll bar is to be placed. It may be one of three values:</dd>
</dl> <dl> 
<dt><i>LEFT</i></dt> 
<dd>puts the scroll bar on the left of the scrolling list. <i>RIGHT</i> puts the scroll bar on the right side of the list, and</dd> 
<dt><i>NONE</i></dt> 
<dd>does not add a scroll bar.</dd>
</dl> <dl> 
<dt><b>height</b> and</dt> 
 
<dt><b>width</b></dt> 
<dd>control the height and width of the widget. If you provide a value of zero for either of the height or the width, the widget will be created with the full width and height of the screen. If you provide a negative value, the widget will be created the full height or width minus the value provided.</dd> 
<dt><b>title</b></dt> 
<dd>is the string which to display at the top of the widget. The title can be more than one line; just provide a carriage return character at the line break.</dd> 
<dt><b>selectionList</b></dt> 
<dd>is the list of items to display in the selection list</dd> 
<dt><b>selectionListLength</b></dt> 
<dd>is the number of elements in the given list.</dd> 
<dt><b>choiceList</b></dt> 
<dd>is the list of choices that will be selected when the user presses the space bar.</dd> 
<dt><b>choiceListLength</b></dt> 
<dd>is the length of this list.</dd> 
<dt><b>highlight</b></dt> 
<dd>specifies the display attribute of the currently selected item.</dd> 
<dt><b>box</b></dt> 
<dd>is true if the widget should be drawn with a box around it.</dd> 
<dt><b>shadow</b></dt> 
<dd>turns the shadow on or off around this widget.</dd>
<dd>If the widget could not be created then a <i>NULL</i> pointer is returned.</dd></dl>
<dl> 
<dt><b>positionCDKSelection</b></dt> 
<dd>allows the user to move the widget around the screen via the cursor/keypad keys. See <b>cdk_position (3)</b> for key bindings.</dd> 
<dt><b>setCDKSelection</b></dt> 
<dd>lets the programmer modify certain elements of an existing selection widget. The parameter names correspond to the same parameter names listed in the <b>newCDKSelection</b> function.</dd> 
<dt><b>setCDKSelectionBackgroundAttrib</b></dt> 
<dd>sets the background attribute of the widget. The parameter <b>attribute</b> is a curses attribute, e.g., A_BOLD.</dd> 
<dt><b>setCDKSelectionBackgroundColor</b></dt> 
<dd>sets the background color of the widget. The parameter <b>color</b> is in the format of the Cdk format strings. See <b>cdk_display (3)</b>.</dd> 
<dt><b>setCDKSelectionBox</b></dt> 
<dd>sets whether the widget will be drawn with a box around it.</dd> 
<dt><b>setCDKSelectionBoxAttribute</b></dt> 
<dd>sets the attribute of the box.</dd> 
<dt><b>setCDKSelectionChoice</b></dt> 
<dd>sets the selection choice value at the given index.</dd> 
<dt><b>setCDKSelectionChoices</b></dt> 
<dd>sets the selection choice values of the widget.</dd> 
<dt><b>setCDKSelectionCurrent</b></dt> 
<dd>sets the current selection index.</dd> 
<dt><b>setCDKSelectionHighlight</b></dt> 
<dd>sets the attribute of the highlight bar.</dd> 
<dt><b>setCDKSelectionHorizontalChar</b></dt> 
<dd>sets the horizontal drawing character for the box to the given character.</dd> 
<dt><b>setCDKSelectionItems</b></dt> 
<dd>sets the selection list items. The previous selection list items stored in the widget are freed.</dd> 
<dt><b>setCDKSelectionLLChar</b></dt> 
<dd>sets the lower left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKSelectionLRChar</b></dt> 
<dd>sets the lower right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKSelectionMode</b></dt> 
<dd>sets the selection mode at the given index.</dd> 
<dt><b>setCDKSelectionModes</b></dt> 
<dd>sets the selection mode of the elements of the widget. There are two acceptable values for the modes:</dd>
</dl> <dl> 
<dt>0</dt> 
<dd>which allows the user to change the selection value at the given index; and</dd> 
<dt>1</dt> 
<dd>which sets the element to a read-only state.</dd>
</dl> <dl> 
<dt><b>setCDKSelectionPostProcess</b></dt> 
<dd>allows the user to have the widget call a function after the key has been applied to the widget. The parameter <b>function</b> is the callback function. The parameter <b>data</b> points to data passed to the callback function. To learn more about post-processing see <b><a href="/docs/linux/man/3-cdk_process/">cdk_process</a></b>(3).</dd> 
<dt><b>setCDKSelectionPreProcess</b></dt> 
<dd>allows the user to have the widget call a function after a key is hit and before the key is applied to the widget. The parameter <b>function</b> is the callback function. The parameter <b>data</b> is a pointer to <i>void</i>. To learn more about pre-processing see <b><a href="/docs/linux/man/3-cdk_process/">cdk_process</a></b>(3).</dd> 
<dt><b>setCDKSelectionTitle</b></dt> 
<dd>set the selection list's title.</dd> 
<dt><b>setCDKSelectionULChar</b></dt> 
<dd>sets the upper left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKSelectionURChar</b></dt> 
<dd>sets the upper right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKSelectionVerticalChar</b></dt> 
<dd>sets the vertical drawing character for the box to the given character.</dd>
</dl> <h2>KEY BINDINGS</h2>
<p>When the widget is activated there are several default key bindings which help the user enter or manipulate the information quickly:</p>

<table style="border-style: solid;"> <tr style="border-bottom-style: double;"> <td><b>Key</b></td> <td>Action</td> </tr> <tr> <td>Left Arrow</td> <td>Shift the whole list left one column.</td> </tr> <tr> <td>Right Arrow</td> <td>Shift the whole list right one column.</td> </tr> <tr> <td>Up Arrow</td> <td>Select the previous item in the list.</td> </tr> <tr style="border-bottom-style: solid;"> <td>Down Arrow</td> <td>Select the next item in the list.</td> </tr> <tr> <td>Prev Page</td> </tr> <tr style="border-bottom-style: solid;"> <td>Ctrl-B</td> <td>Scroll one page backward.</td> </tr> <tr> <td>Next Page</td> </tr> <tr style="border-bottom-style: solid;"> <td>Ctrl-F</td> <td>Scroll one page forward.</td> </tr> <tr> <td>1</td> </tr> <tr> <td>&lt;</td> </tr> <tr> <td>g</td> </tr> <tr style="border-bottom-style: solid;"> <td>Home</td> <td>Move to the first element in the list.</td> </tr> <tr> <td>&gt;</td> </tr> <tr> <td>G</td> </tr> <tr style="border-bottom-style: solid;"> <td>End</td> <td>Move to the last element in the list.</td> </tr> <tr> <td>$</td> <td>Shift the whole list to the far right.</td> </tr> <tr style="border-bottom-style: solid;"> <td>|</td> <td>Shift the whole list to the far left.</td> </tr> <tr> <td>Space</td> <td>Cycles to the next choice on the current item.</td> </tr> <tr> <td>Return</td> <td>Exit the widget and return 1. Also set the widget data <i>exitType</i> to <i>vNORMAL</i>.</td> </tr> <tr> <td>Tab</td> <td>Exit the widget and return 1. Also set the widget data <i>exitType</i> to <i>vNORMAL</i>.</td> </tr> <tr> <td>Escape</td> <td>Exit the widget and return -1. Also set the widget data <i>exitType</i> to <i>vESCAPE_HIT</i>.</td> </tr> <tr> <td>Ctrl-L</td> <td>Refreshes the screen.</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cdk/">cdk</a></b>(3), <b><a href="/docs/linux/man/3-cdk_binding/">cdk_binding</a></b>(3), <b><a href="/docs/linux/man/3-cdk_display/">cdk_display</a></b>(3), <b><a href="/docs/linux/man/3-cdk_position/">cdk_position</a></b>(3), <b><a href="/docs/linux/man/3-cdk_screen/">cdk_screen</a></b>(3)</p>

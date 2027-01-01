---
title: "setCDKRadioBackgroundAttrib(3)"
name: "setcdkradiobackgroundattrib"
section: "3"
letter: "s"
url: "/docs/linux/man/3-setcdkradiobackgroundattrib/"
description: "cdk_radio – Cdk radio list widget"
---

<p>cdk_radio – <i>Cdk</i> radio list widget</p> <h2>SYNOPSIS</h2>
<p>cc [ flag ... ] file ... -lcdk [ library ... ]</p><pre><code>#include &lt;cdk.h&gt;</code></pre><dl> 
<dt><b>int activateCDKRadio (</b></dt> 
<dd> <pre><b>CDKRADIO *</b><i>radio</i><b>,</b>
<b>chtype *</b><i>actions</i><b>);</b></pre> </dd> 
<dt><b>void destroyCDKRadio (</b></dt> 
<dd> <pre><b>CDKRADIO *</b><i>radio</i><b>);</b></pre> </dd> 
<dt><b>void drawCDKRadio (</b></dt> 
<dd> <pre><b>CDKRADIO *</b><i>radio</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void eraseCDKRadio (</b></dt> 
<dd> <pre><b>CDKRADIO *</b><i>radio</i><b>);</b></pre> </dd> 
<dt><b>boolean getCDKRadioBox (</b></dt> 
<dd> <pre><b>CDKRADIO *</b><i>radio</i><b>);</b></pre> </dd> 
<dt><b>chtype getCDKRadioChoiceCharacter (</b></dt> 
<dd> <pre><b>CDKRADIO *</b><i>radio</i><b>);</b></pre> </dd> 
<dt><b>int getCDKRadioCurrentItem (</b></dt> 
<dd> <pre><b>CDKRADIO *</b><i>radio</i><b>);</b></pre> </dd> 
<dt><b>chtype getCDKRadioHighlight (</b></dt> 
<dd> <pre><b>CDKRADIO *</b><i>radio</i><b>);</b></pre> </dd> 
<dt><b>int getCDKRadioItems (</b></dt> 
<dd> <pre><b>CDKRADIO *</b><i>radio</i><b>,</b>
<b>char **</b><i>list</i><b>);</b></pre> </dd> 
<dt><b>chtype getCDKRadioLeftBrace (</b></dt> 
<dd> <pre><b>CDKRADIO *</b><i>radio</i><b>);</b></pre> </dd> 
<dt><b>chtype getCDKRadioRightBrace (</b></dt> 
<dd> <pre><b>CDKRADIO *</b><i>radio</i><b>);</b></pre> </dd> 
<dt><b>int getCDKRadioSelectedItem (</b></dt> 
<dd> <pre><b>CDKRADIO *</b><i>radio</i><b>);</b></pre> </dd> 
<dt><b>int injectCDKRadio (</b></dt> 
<dd> <pre><b>CDKRADIO *</b><i>radio</i><b>,</b>
<b>chtype </b><i>input</i><b>);</b></pre> </dd> 
<dt><b>void moveCDKRadio (</b></dt> 
<dd> <pre><b>CDKRADIO *</b><i>radio</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>boolean </b><i>relative</i><b>,</b>
<b>boolean </b><i>refresh</i><b>);</b></pre> </dd> 
<dt><b>CDKRADIO *newCDKRadio (</b></dt> 
<dd> <pre><b>CDKSCREEN *</b><i>cdkscreen</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>int </b><i>spos</i><b>,</b>
<b>int </b><i>height</i><b>,</b>
<b>int </b><i>width</i><b>,</b>
<b>const char *</b><i>title</i><b>,</b>
<b>CDK_CONST char **</b><i>radioList</i><b>,</b>
<b>int </b><i>radioListLength</i><b>,</b>
<b>chtype </b><i>choiceCharacter</i><b>,</b>
<b>int </b><i>defaultItem</i><b>,</b>
<b>chtype </b><i>highlight</i><b>,</b>
<b>boolean </b><i>box</i><b>,</b>
<b>boolean </b><i>shadow</i><b>);</b></pre> </dd> 
<dt><b>void positionCDKRadio (</b></dt> 
<dd> <pre><b>CDKRADIO *</b><i>radio</i><b>);</b></pre> </dd> 
<dt><b>void setCDKRadio (</b></dt> 
<dd> <pre><b>CDKRADIO *</b><i>radio</i><b>,</b>
<b>chtype </b><i>highlight</i><b>,</b>
<b>chtype </b><i>choiceCharacter</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void setCDKRadioBackgroundAttrib (</b></dt> 
<dd> <pre><b>CDKRADIO *</b><i>radio</i><b>,</b>
<b>chtype </b><i>attribute</i><b>);</b></pre> </dd> 
<dt><b>void setCDKRadioBackgroundColor (</b></dt> 
<dd> <pre><b>CDKRADIO *</b><i>radio</i><b>,</b>
<b>const char * </b><i>color</i><b>);</b></pre> </dd> 
<dt><b>void setCDKRadioBox (</b></dt> 
<dd> <pre><b>CDKRADIO *</b><i>radio</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void setCDKRadioBoxAttribute (</b></dt> 
<dd> <pre><b>CDKRADIO *</b><i>radio</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKRadioChoiceCharacter (</b></dt> 
<dd> <pre><b>CDKRADIO *</b><i>radio</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKRadioCurrentItem (</b></dt> 
<dd> <pre><b>CDKRADIO *</b><i>radio</i><b>,</b>
<b>int</b><i>index</i><b>);</b></pre> </dd> 
<dt><b>void setCDKRadioHighlight (</b></dt> 
<dd> <pre><b>CDKRADIO *</b><i>radio</i><b>,</b>
<b>chtype </b><i>highlight</i><b>);</b></pre> </dd> 
<dt><b>void setCDKRadioHorizontalChar (</b></dt> 
<dd> <pre><b>CDKRADIO *</b><i>radio</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKRadioItems (</b></dt> 
<dd> <pre><b>CDKRADIO *</b><i>radio</i><b>,</b>
<b>CDK_CONST char **</b><i>list</i><b>,</b>
<b>int </b><i>listSize</i><b>);</b></pre> </dd> 
<dt><b>void setCDKRadioLLChar (</b></dt> 
<dd> <pre><b>CDKRADIO *</b><i>radio</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKRadioLRChar (</b></dt> 
<dd> <pre><b>CDKRADIO *</b><i>radio</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKRadioLeftBrace (</b></dt> 
<dd> <pre><b>CDKRADIO *</b><i>radio</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKRadioPostProcess (</b></dt> 
<dd> <pre><b>CDKRADIO *</b><i>radio</i><b>,</b>
<b>PROCESSFN </b><i>callback</i><b>,</b>
<b>void * </b><i>data</i><b>);</b></pre> </dd> 
<dt><b>void setCDKRadioPreProcess (</b></dt> 
<dd> <pre><b>CDKRADIO *</b><i>radio</i><b>,</b>
<b>PROCESSFN </b><i>callback</i><b>,</b>
<b>void * </b><i>data</i><b>);</b></pre> </dd> 
<dt><b>void setCDKRadioRightBrace (</b></dt> 
<dd> <pre><b>CDKRADIO *</b><i>radio</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKRadioSelectedItem (</b></dt> 
<dd> <pre><b>CDKRADIO *</b><i>radio</i><b>,</b>
<b>int </b><i>item</i><b>);</b></pre> </dd> 
<dt><b>void setCDKRadioULChar (</b></dt> 
<dd> <pre><b>CDKRADIO *</b><i>radio</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKRadioURChar (</b></dt> 
<dd> <pre><b>CDKRADIO *</b><i>radio</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKRadioVerticalChar (</b></dt> 
<dd> <pre><b>CDKRADIO *</b><i>radio</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The Cdk radio widget creates a radio list. The following are functions which create or manipulate the Cdk radio box widget.</p> <h2>AVAILABLE FUNCTIONS</h2>
<dl> 
<dt><b>activateCDKRadio</b></dt> 
<dd>activates the radio widget and lets the user interact with the widget.</dd>
</dl> <ul> <li>The parameter <b>radio</b> is a pointer to a non-NULL radio widget.</li> <li>If the <b>actions</b> parameter is passed with a non-NULL value, the characters in the array will be injected into the widget. IP To activate the widget interactively pass in a <i>NULL</i> pointer for <b>actions</b>.</li>
</ul> <dl> 
 
<dd>If the character entered into this widget is <i>RETURN</i> or <i>TAB</i> then this function will return a value from 0 to the number of items -1, representing the item selected. It will also set the widget data <i>exitType</i> to <i>vNORMAL</i>.</dd> 
 
<dd>If the character entered into this widget was <i>ESCAPE</i> then the widget will return a value of -1 and the widget data <i>exitType</i> will be set to <i>vESCAPE_HIT</i>.</dd>
</dl>
<dl> 
<dt><b>destroyCDKRadio</b></dt> 
<dd>removes the widget from the screen and frees memory the object used.</dd> 
<dt><b>drawCDKRadio</b></dt> 
<dd>draws the radio widget on the screen.</dd>
<dd>If the <b>box</b> parameter is true, the widget is drawn with a box.</dd></dl>
<dl> 
<dt><b>eraseCDKRadio</b></dt> 
<dd>removes the widget from the screen. This does <i>NOT</i> destroy the widget.</dd> 
<dt><b>getCDKRadioBox</b></dt> 
<dd>returns true if the widget will be drawn with a box around it.</dd> 
<dt><b>getCDKRadioChoiceCharacter</b></dt> 
<dd>returns the character being used to draw the selected element in the list.</dd> 
<dt><b>getCDKRadioCurrentItem</b></dt> 
<dd>returns the index of the current item.</dd> 
<dt><b>getCDKRadioHighlight</b></dt> 
<dd>returns the attribute of the highlight bar.</dd> 
<dt><b>getCDKRadioItems</b></dt> 
<dd>optionally copies the radio-box items into the caller's list, which must be large enough since this function does not allocate it. If the <i>list</i> parameter is null, no copying is done. It returns the list size whether or not the <i>list</i> parameter is null.</dd> 
<dt><b>getCDKRadioLeftBrace</b></dt> 
<dd>returns the character being used to draw the left brace of the selection box.</dd> 
<dt><b>getCDKRadioRightBrace</b></dt> 
<dd>returns the character being used to draw the right brace of the selection box.</dd> 
<dt><b>getCDKRadioSelectedItem</b></dt> 
<dd>returns the selected item of the widget.</dd> 
<dt><b>injectCDKRadio</b></dt> 
<dd>function injects a single character into the widget.</dd>
</dl> <ul> <li>The parameter <b>radio</b> is a pointer to a non-NULL radio widget.</li> <li>The parameter <b>character</b> is the character to inject into the widget.</li>
</ul> <dl> 
 
<dd>The return value and side-effect (setting the widget data <i>exitType</i>) depend upon the injected character:</dd>
</dl> <dl> 
<dt><i>RETURN</i> or <i>TAB</i></dt> 
<dd>the function returns a value ranging from zero to one less than the number of items, representing the items selected. The widget data <i>exitType</i> is set to <i>vNORMAL</i>.</dd> 
<dt><i>ESCAPE</i></dt> 
<dd>the function returns -1. The widget data <i>exitType</i> is set to <i>vESCAPE_HIT</i>.</dd> 
<dt>Otherwise</dt> 
<dd>unless modified by preprocessing, postprocessing or key bindings, the function returns -1. The widget data <i>exitType</i> is set to <i>vEARLY_EXIT</i>.</dd>
</dl> <dl> 
<dt><b>moveCDKRadio</b></dt> 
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
<dt><b>newCDKRadio</b></dt> 
<dd>creates a radio widget and returns a pointer to it. Parameters:</dd>
</dl> <dl> 
<dt><b>screen</b></dt> 
<dd>is the screen you wish this widget to be placed in.</dd> 
<dt><b>xpos</b></dt> 
<dd>controls the placement of the object along the horizontal axis. It may be an integer or one of the pre-defined values <i>LEFT</i>, <i>RIGHT</i>, and <i>CENTER</i>.</dd> 
<dt><b>ypos</b></dt> 
<dd>controls the placement of the object along the vertical axis. It may be an integer or one of the pre-defined values <i>TOP</i>, <i>BOTTOM</i>, and <i>CENTER</i>.</dd> 
<dt><b>spos</b></dt> 
<dd>tells where the scroll bar is to be placed. This may be one of three values:</dd>
</dl> <dl> 
<dt><i>LEFT</i></dt> 
<dd>puts the scroll bar on the left of the scrolling list.</dd> 
<dt><i>RIGHT</i></dt> 
<dd>puts the scroll bar on the right side of the list, and</dd> 
<dt><i>NONE</i></dt> 
<dd>does not add a scroll bar.</dd>
</dl> <dl> 
<dt><b>height</b> and</dt> 
<dd><b>width</b> control the height and width of the widget. If you provide a value of zero for either of the height or the width, the widget will be created with the full width and height of the screen. If you provide a negative value, the widget will be created the full height or width minus the value provided.</dd> 
<dt><b>title</b></dt> 
<dd>is the string which will be displayed at the top of the widget. The title can be more than one line; just provide a carriage return character at the line break.</dd> 
<dt><b>radioList</b></dt> 
<dd>is the list of items to display in the radio list.</dd> 
<dt><b>radioListLength</b></dt> 
<dd>is the number of elements in the given list.</dd> 
<dt><b>choiceCharacter</b></dt> 
<dd>is the character to use to highlight the current selection.</dd> 
<dt><b>highlight</b></dt> 
<dd>specifies the display attribute of the currently selected item.</dd> 
<dt><b>defaultItem</b></dt> 
<dd>is the index in the list of the default selection.</dd> 
<dt><b>box</b></dt> 
<dd>is true if widget should be drawn with a box around it.</dd> 
<dt><b>shadow</b></dt> 
<dd>turns the shadow on or off around this widget.</dd>
<dd>If the widget could not be created then a <i>NULL</i> pointer is returned.</dd></dl>
<dl> 
<dt><b>positionCDKRadio</b></dt> 
<dd>allows the user to move the widget around the screen via the cursor/keypad keys. See cdk_position (3) for key bindings.</dd> 
<dt><b>setCDKRadio</b></dt> 
<dd>lets the programmer modify certain elements of an existing radio widget.</dd>
<dd>The parameter names correspond to the same parameter names listed in the <b>newCDKRadio</b> function.</dd></dl>
<dl> 
<dt><b>setCDKRadioBackgroundAttrib</b></dt> 
<dd>sets the background attribute of the widget.</dd>
<dd>The parameter <b>attribute</b> is a curses attribute, e.g., A_BOLD.</dd></dl>
<dl> 
<dt><b>setCDKRadioBackgroundColor</b></dt> 
<dd>sets the background color of the widget.</dd>
<dd>The parameter <b>color</b> is in the format of the Cdk format strings.</dd> 
 
<dd>See <b>cdk_display (3)</b>.</dd></dl>
<dl> 
<dt><b>setCDKRadioBox</b></dt> 
<dd>sets whether the widget will be drawn with a box around it.</dd> 
<dt><b>setCDKRadioBoxAttribute</b></dt> 
<dd>function sets the attribute of the box.</dd> 
<dt><b>setCDKRadioChoiceCharacter</b></dt> 
<dd>sets the character to use to draw the selected element in the list.</dd> 
<dt><b>setCDKRadioCurrentItem</b></dt> 
<dd>sets the current item by its index in the list.</dd> 
<dt><b>setCDKRadioHighlight</b></dt> 
<dd>sets the attribute of the highlight bar.</dd> 
<dt><b>setCDKRadioHorizontalChar</b></dt> 
<dd>sets the horizontal drawing character for the box to the given character.</dd> 
<dt><b>setCDKRadioItems</b></dt> 
<dd>set the radio list items and display the result. The current item is set to the beginning of the list. The previous radio list items stored in the widget are freed.</dd> 
<dt><b>setCDKRadioLLChar</b></dt> 
<dd>sets the lower left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKRadioLRChar</b></dt> 
<dd>sets the lower right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKRadioLeftBrace</b></dt> 
<dd>sets the character to use to draw the left brace of the selection box.</dd> 
<dt><b>setCDKRadioPostProcess</b></dt> 
<dd>allows the user to have the widget call a function after the key has been applied to the widget.</dd>
</dl> <ul> <li>The parameter <b>function</b> is the callback function.</li> <li>The parameter <b>data</b> points to data passed to the callback function.</li>
</ul> <dl> 
 
<dd>To learn more about post-processing see <b><a href="/docs/linux/man/3-cdk_process/">cdk_process</a></b>(3).</dd>
</dl>
<dl> 
<dt><b>setCDKRadioPreProcess</b></dt> 
<dd>allows the user to have the widget call a function after a key is hit and before the key is applied to the widget.</dd>
</dl> <ul> <li>The parameter <b>function</b> is the callback function.</li> <li>The parameter <b>data</b> points to data passed to the callback function.</li>
</ul> <dl> 
 
<dd>To learn more about pre-processing see <b><a href="/docs/linux/man/3-cdk_process/">cdk_process</a></b>(3).</dd>
</dl>
<dl> 
<dt><b>setCDKRadioRightBrace</b></dt> 
<dd>sets the character to use to draw the right brace of the selection box.</dd> 
<dt><b>setCDKRadioSelectedItem</b></dt> 
<dd>sets the selected item.</dd> 
<dt><b>setCDKRadioULChar</b></dt> 
<dd>function sets the upper left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKRadioURChar</b></dt> 
<dd>function sets the upper right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKRadioVerticalChar</b></dt> 
<dd>function sets the vertical drawing character for the box to the given character.</dd>
</dl> <h2>KEY BINDINGS</h2>
<p>When the widget is activated there are several default key bindings which will help the user enter or manipulate the information quickly. The following table outlines the keys and their actions for this widget.</p>

<table style="border-style: solid;"> <tr style="border-bottom-style: double;"> <td><b>Key</b></td> <td>Action</td> </tr> <tr> <td>Left Arrow</td> <td>Shifts the whole list left one character.</td> </tr> <tr> <td>Right Arrow</td> <td>Shifts the whole list right one character.</td> </tr> <tr> <td>Up Arrow</td> <td>Selects the next item up in the list.</td> </tr> <tr style="border-bottom-style: solid;"> <td>Down Arrow</td> <td>Selects the next item down in the list.</td> </tr> <tr> <td>Prev Page</td> </tr> <tr style="border-bottom-style: solid;"> <td>Ctrl-B</td> <td>Scroll one page backward.</td> </tr> <tr> <td>Next Page</td> </tr> <tr style="border-bottom-style: solid;"> <td>Ctrl-F</td> <td>Scroll one page forward.</td> </tr> <tr> <td>1</td> </tr> <tr> <td>&lt;</td> </tr> <tr> <td>g</td> </tr> <tr style="border-bottom-style: solid;"> <td>Home</td> <td>Move to the first element in the list.</td> </tr> <tr> <td>&gt;</td> </tr> <tr> <td>G</td> </tr> <tr style="border-bottom-style: solid;"> <td>End</td> <td>Move to the last element in the list.</td> </tr> <tr> <td>$</td> <td>Shifts the whole list to the far right.</td> </tr> <tr style="border-bottom-style: solid;"> <td>|</td> <td>Shifts the whole list to the far left.</td> </tr> <tr> <td>Space</td> <td>Selects or deselects the current choice.</td> </tr> <tr> <td>Return</td> <td>Exits the widget and returns the index of the selected item. This also sets the widget data <i>exitType</i> to <i>vNORMAL</i>.</td> </tr> <tr> <td>Tab</td> <td>Exit the widget and return the index of the selected item. Set the widget data <i>exitType</i> to <i>vNORMAL</i>.</td> </tr> <tr> <td>Escape</td> <td>Exit the widget and return -1. Set the widget data <i>exitType</i> to <i>vESCAPE_HIT</i>.</td> </tr> <tr style="border-bottom-style: solid;"> <td>Ctrl-L</td> <td>Refreshes the screen.</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cdk/">cdk</a></b>(3), <b><a href="/docs/linux/man/3-cdk_binding/">cdk_binding</a></b>(3), <b><a href="/docs/linux/man/3-cdk_display/">cdk_display</a></b>(3), <b><a href="/docs/linux/man/3-cdk_position/">cdk_position</a></b>(3), <b><a href="/docs/linux/man/3-cdk_screen/">cdk_screen</a></b>(3)</p>

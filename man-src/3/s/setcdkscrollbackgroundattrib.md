---
title: "setCDKScrollBackgroundAttrib(3)"
name: "setcdkscrollbackgroundattrib"
section: "3"
letter: "s"
url: "/docs/linux/man/3-setcdkscrollbackgroundattrib/"
description: "cdk_scroll – Cdk scrolling list widget"
---

<p>cdk_scroll – <i>Cdk</i> scrolling list widget</p> <h2>SYNOPSIS</h2>
<p>cc [ flag ... ] file ... -lcdk [ library ... ]</p><pre><code>#include &lt;cdk.h&gt;</code></pre><dl> 
<dt><b>int activateCDKScroll (</b></dt> 
<dd> <pre><b>CDKSCROLL *</b><i>scroll</i><b>,</b>
<b>chtype * </b><i>actions</i><b>);</b></pre> </dd> 
<dt><b>void addCDKScrollItem (</b></dt> 
<dd> <pre><b>CDKSCROLL *</b><i>scroll</i><b>,</b>
<b>const char *</b><i>item</i><b>);</b></pre> </dd> 
<dt><b>void deleteCDKScrollItem (</b></dt> 
<dd> <pre><b>CDKSCROLL *</b><i>scroll</i><b>,</b>
<b>int </b><i>position</i><b>);</b></pre> </dd> 
<dt><b>void destroyCDKScroll (</b></dt> 
<dd> <pre><b>CDKSCROLL *</b><i>scroll</i><b>);</b></pre> </dd> 
<dt><b>void drawCDKScroll (</b></dt> 
<dd> <pre><b>CDKSCROLL *</b><i>scroll</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void eraseCDKScroll (</b></dt> 
<dd> <pre><b>CDKSCROLL *</b><i>scroll</i><b>);</b></pre> </dd> 
<dt><b>boolean getCDKScrollBox (</b></dt> 
<dd> <pre><b>CDKSCROLL *</b><i>scroll</i><b>);</b></pre> </dd> 
<dt><b>int getCDKScrollCurrent(</b></dt> 
<dd> <pre><b>CDKSCROLL *</b><i>scroll</i><b>);</b></pre> </dd> 
<dt><b>int getCDKScrollCurrentItem (</b></dt> 
<dd> <pre><b>CDKSCROLL *</b><i>widget</i><b>);</b></pre> </dd> 
<dt><b>chtype getCDKScrollHighlight (</b></dt> 
<dd> <pre><b>CDKSCROLL *</b><i>scroll</i><b>,</b>
<b>chtype </b><i>highlight</i><b>);</b></pre> </dd> 
<dt><b>int getCDKScrollCurrentTop (</b></dt> 
<dd> <pre><b>CDKSCROLL *</b><i>widget</i><b>);</b></pre> </dd> 
<dt><b>int getCDKScrollItems (</b></dt> 
<dd> <pre><b>CDKSCROLL *</b><i>scroll</i><b>,</b>
<b>char **</b><i>list</i><b>);</b></pre> </dd> 
<dt><b>int injectCDKScroll (</b></dt> 
<dd> <pre><b>CDKSCROLL *</b><i>scroll</i><b>,</b>
<b>chtype </b><i>input</i><b>);</b></pre> </dd> 
<dt><b>void insertCDKScrollItem (</b></dt> 
<dd> <pre><b>CDKSCROLL *</b><i>scroll</i><b>,</b>
<b>const char *</b><i>item</i><b>);</b></pre> </dd> 
<dt><b>void moveCDKScroll (</b></dt> 
<dd> <pre><b>CDKSCROLL *</b><i>scroll</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>boolean </b><i>relative</i><b>,</b>
<b>boolean </b><i>refresh</i><b>);</b></pre> </dd> 
<dt><b>CDKSCROLL *newCDKScroll (</b></dt> 
<dd> <pre><b>CDKSCREEN *</b><i>cdkscreen</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>int </b><i>spos</i><b>,</b>
<b>int </b><i>height</i><b>,</b>
<b>int </b><i>width</i><b>,</b>
<b>const char *</b><i>title</i><b>,</b>
<b>CDK_CONST char **</b><i>itemList</i><b>,</b>
<b>int </b><i>items</i><b>,</b>
<b>boolean </b><i>numbers</i><b>,</b>
<b>chtype </b><i>highlight</i><b>,</b>
<b>boolean </b><i>box</i><b>,</b>
<b>boolean </b><i>shadow</i><b>);</b></pre> </dd> 
<dt><b>void positionCDKScroll (</b></dt> 
<dd> <pre><b>CDKSCROLL *</b><i>scroll</i><b>);</b></pre> </dd> 
<dt><b>void setCDKScroll (</b></dt> 
<dd> <pre><b>CDKSCROLL *</b><i>scroll</i><b>,</b>
<b>CDK_CONST char **</b><i>itemList</i><b>,</b>
<b>int </b><i>items</i><b>,</b>
<b>boolean </b><i>numbers</i><b>,</b>
<b>chtype </b><i>highlight</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void setCDKScrollBackgroundAttrib (</b></dt> 
<dd> <pre><b>CDKSCROLL *</b><i>scroll</i><b>,</b>
<b>chtype </b><i>attribute</i><b>);</b></pre> </dd> 
<dt><b>void setCDKScrollBackgroundColor (</b></dt> 
<dd> <pre><b>CDKSCROLL *</b><i>scroll</i><b>,</b>
<b>const char * </b><i>color</i><b>);</b></pre> </dd> 
<dt><b>void setCDKScrollBox (</b></dt> 
<dd> <pre><b>CDKSCROLL *</b><i>scroll</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void setCDKScrollBoxAttribute (</b></dt> 
<dd> <pre><b>CDKSCROLL *</b><i>scroll</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKScrollCurrent(</b></dt> 
<dd> <pre><b>CDKSCROLL *</b><i>scroll</i><b>,</b>
<b>int</b><i>item</i><b>);</b></pre> </dd> 
<dt><b>void setCDKScrollCurrentItem (</b></dt> 
<dd> <pre><b>CDKSCROLL *</b><i>widget</i><b>,</b>
<b>int</b><i>item</i><b>);</b></pre> </dd> 
<dt><b>void setCDKScrollHighlight (</b></dt> 
<dd> <pre><b>CDKSCROLL *</b><i>scroll</i><b>,</b>
<b>chtype </b><i>highlight</i><b>);</b></pre> </dd> 
<dt><b>void setCDKScrollHorizontalChar (</b></dt> 
<dd> <pre><b>CDKSCROLL *</b><i>scroll</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKScrollItems (</b></dt> 
<dd> <pre><b>CDKSCROLL *</b><i>scroll</i><b>,</b>
<b>CDK_CONST char **</b><i>itemList</i><b>,</b>
<b>int </b><i>listSize</i><b>,</b>
<b>boolean </b><i>numbers</i><b>);</b></pre> </dd> 
<dt><b>void setCDKScrollLLChar (</b></dt> 
<dd> <pre><b>CDKSCROLL *</b><i>scroll</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKScrollLRChar (</b></dt> 
<dd> <pre><b>CDKSCROLL *</b><i>scroll</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKScrollPosition (</b></dt> 
<dd> <pre><b>CDKSCROLL *</b><i>scroll</i><b>,</b>
<b>int</b><i>item</i><b>);</b></pre> </dd> 
<dt><b>void setCDKScrollPostProcess (</b></dt> 
<dd> <pre><b>CDKSCROLL *</b><i>scroll</i><b>,</b>
<b>PROCESSFN </b><i>callback</i><b>,</b>
<b>void * </b><i>data</i><b>);</b></pre> </dd> 
<dt><b>void setCDKScrollPreProcess (</b></dt> 
<dd> <pre><b>CDKSCROLL *</b><i>scroll</i><b>,</b>
<b>PROCESSFN </b><i>callback</i><b>,</b>
<b>void * </b><i>data</i><b>);</b></pre> </dd> 
<dt><b>void setCDKScrollULChar (</b></dt> 
<dd> <pre><b>CDKSCROLL *</b><i>scroll</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKScrollURChar (</b></dt> 
<dd> <pre><b>CDKSCROLL *</b><i>scroll</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKScrollVerticalChar (</b></dt> 
<dd> <pre><b>CDKSCROLL *</b><i>scroll</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The Cdk scroll widget creates a scrolling list. The following are functions which create or manipulate the Cdk scrolling list widget.</p> <h2>AVAILABLE FUNCTIONS</h2>
<dl> 
<dt><b>activateCDKScroll</b></dt> 
<dd>activates the scroll widget and lets the user interact with the widget.</dd>
</dl> <ul> <li>The parameter <b>scroll</b> points to a non-NULL scroll widget.</li> <li>If the <b>actions</b> parameter is passed with a non-NULL value, the characters in the array will be injected into the widget.</li>
</ul>
<dl> 
 
<dd>To activate the widget interactively pass in a <i>NULL</i> pointer for <b>actions</b>.</dd>
<dd>If the character entered into this widget is <i>RETURN</i> or <i>TAB</i> then this function will return a value from 0 to the number of items-1, representing the item selected. It will also set the widget data <i>exitType</i> to <i>vNORMAL</i>.</dd> 
 
<dd>If the character entered into this widget was <i>ESCAPE</i>, then the widget will return a value of -1 and the widget data <i>exitType</i> will be set to <i>vESCAPE_HIT</i>.</dd></dl>
<dl> 
<dt><b>addCDKScrollItem</b></dt> 
<dd>allows the user to add an item into an existing scrolling list.</dd>
</dl> <ul> <li>The <b>scroll</b> parameter points to the scrolling list to add the item to.</li> <li>The parameter <b>item</b> is a <i>char *</i> representing the new item to add. The item is always added to the end of the list.</li>
</ul> <dl> 
<dt><b>deleteCDKScrollItem</b></dt> 
<dd>allows the user to add an item into an existing scrolling list.</dd>
</dl> <ul> <li>The <b>scroll</b> parameter points to the scrolling list to add the item to.</li> <li>The parameter <b>f2position</b> is an <i>int</i> which specifies which element to remove.</li>
</ul> <dl> 
<dt><b>destroyCDKScroll</b></dt> 
<dd>removes the widget from the screen and frees memory the object used.</dd> 
<dt><b>drawCDKScroll</b></dt> 
<dd>draws the scroll widget on the screen. If the <b>box</b> option is true, the widget is drawn with a box.</dd> 
<dt><b>eraseCDKScroll</b></dt> 
<dd>removes the widget from the screen. This does <i>NOT</i> destroy the widget.</dd> 
<dt><b>getCDKScrollBox</b></dt> 
<dd>returns true if the widget will be drawn with a box around it.</dd> 
<dt><b>getCDKScrollCurrent</b></dt> 
<dd>returns the current item's index.</dd>
<dd>This is deprecated because the name is inconsistent with other widgets: use <b>getCDKScrollCurrentItem</b>.</dd></dl>
<dl> 
<dt><b>getCDKScrollCurrentItem</b></dt> 
<dd>returns the current item's index in the scroller.</dd> 
<dt><b>getCDKScrollHighlight</b></dt> 
<dd>returns the attribute of the highlight bar.</dd> 
<dt><b>getCDKScrollCurrentTop</b></dt> 
<dd>returns the top line of the scroller, counting from zero.</dd> 
<dt><b>getCDKScrollItems</b></dt> 
<dd>optionally copies the scrolling-list items into the caller's list, which must be large enough since this function does not allocate it. If the <i>list</i> parameter is null, no copying is done. It returns the list size whether or not the <i>list</i> parameter is null.</dd> 
<dt><b>injectCDKScroll</b></dt> 
<dd>injects a single character into the widget.</dd>
</dl> <ul> <li>The parameter <b>scroll</b> points to a non-NULL scroll widget.</li> <li>The parameter <b>character</b> is the character to inject into the widget.</li>
</ul> <dl> 
 
<dd>The return value and side-effect (setting the widget data <i>exitType</i>) depend upon the injected character:</dd>
</dl> <dl> 
<dt><i>RETURN</i> or <i>TAB</i></dt> 
<dd>the function returns a value ranging from zero to one less than the number of items, representing the item selected. The widget data <i>exitType</i> is set to <i>vNORMAL</i>.</dd> 
<dt><i>ESCAPE</i></dt> 
<dd>the function returns -1. The widget data <i>exitType</i> is set to <i>vESCAPE_HIT</i>.</dd> 
<dt>Otherwise</dt> 
<dd>unless modified by preprocessing, postprocessing or key bindings, the function returns -1. The widget data <i>exitType</i> is set to <i>vEARLY_EXIT</i>.</dd>
</dl> <dl> 
<dt><b>insertCDKScrollItem</b></dt> 
<dd>allows the user to add an item into an existing scrolling list.</dd>
</dl> <ul> <li>The <b>scroll</b> parameter points to the scrolling list to add the item to.</li> <li>The parameter <b>item</b> is a <i>char *</i> representing the new item to add.</li>
</ul> <dl> 
 
<dd>The item is always added before the current item in the list.</dd>
</dl>
<dl> 
<dt><b>moveCDKScroll</b></dt> 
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
<dt><b>newCDKScroll</b></dt> 
<dd>creates a scroll widget and returns a pointer to it. Parameters:</dd>
</dl> <ul> <li>The <b>screen</b> parameter is the screen you wish this widget to be placed in.</li> <li>The parameter <b>xpos</b> controls the placement of the object along the horizontal axis. This parameter may be an integer or one of the pre-defined values <i>LEFT</i>, <i>RIGHT</i>, and <i>CENTER</i>.</li> <li><b>ypos</b> controls the placement of the object along the vertical axis. This parameter may be an integer value or one of the pre-defined values <i>TOP</i>, <i>BOTTOM</i>, and <i>CENTER</i>.</li> <li><b>spos</b> is where the scroll bar is to be placed. This may be one of three values:</li>
</ul> <dl> 
<dt><i>LEFT</i>,</dt> 
<dd>which puts the scroll bar on the left of the scrolling list.</dd> 
<dt><i>RIGHT</i></dt> 
<dd>which puts the scroll bar on the right side of the list, and</dd> 
<dt><i>NONE</i> which does not add a scroll bar.</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>height</b> and <b>width</b> control the height and width of the widget.</dd>
<dd>If you provide a value of zero for either of the height or the width, the widget will be created with the full width and height of the screen. If you provide a negative value, the widget will be created the full height or width minus the value provided.</dd></dl>
<ul> <li><b>title</b> is the string which will be displayed at the top of the widget. The title can be more than one line; just provide a carriage return character at the line break.</li> <li><b>itemList</b> is the list of items to be displayed in the scrolling list.</li> <li><b>items</b> is the number of elements in the given list.</li> <li><b>numbers</b> is true if you want the items in the list to have a number attached to the front of the list items.</li> <li><b>highlight</b> specifies the display attribute of the currently selected item.</li> <li><b>box</b> is true if the widget should be drawn with a box around it.</li> <li><b>shadow</b> is true to turn the shadow on around this widget.</li>
</ul> <dl> 
 
<dd>If the widget could not be created then a <i>NULL</i> pointer is returned.</dd>
</dl>
<dl> 
<dt><b>positionCDKScroll</b></dt> 
<dd>allows the user to move the widget around the screen via the cursor/keypad keys. See <b>cdk_position (3)</b> for key bindings.</dd> 
<dt><b>setCDKScroll</b></dt> 
<dd>lets the programmer modify certain elements of an existing scroll widget.</dd>
<dd>The parameter names correspond to the same parameter names listed in the <b>newCDKScroll</b> function.</dd></dl>
<dl> 
<dt><b>setCDKScrollBackgroundAttrib</b></dt> 
<dd>sets the background attribute of the widget.</dd>
<dd>The parameter <b>attribute</b> is a curses attribute, e.g., A_BOLD.</dd></dl>
<dl> 
<dt><b>setCDKScrollBackgroundColor</b></dt> 
<dd>sets the background color of the widget.</dd>
<dd>The parameter <b>color</b> is in the format of the Cdk format strings.</dd> 
 
<dd>See <b>cdk_display (3)</b>.</dd></dl>
<dl> 
<dt><b>setCDKScrollBox</b></dt> 
<dd>sets whether the widget will be drawn with a box around it.</dd> 
<dt><b>setCDKScrollBoxAttribute</b></dt> 
<dd>sets the attribute of the box.</dd> 
<dt><b>setCDKScrollCurrent</b></dt> 
<dd>sets the index for the current item.</dd> 
<dt><b>setCDKScrollCurrentItem</b></dt> 
<dd>set the current item number in the scroller.</dd> 
<dt><b>setCDKScrollCurrentTop</b></dt> 
<dd>set the top line number of the scroller.</dd> 
<dt><b>setCDKScrollHighlight</b></dt> 
<dd>sets the attribute of the highlight bar.</dd> 
<dt><b>setCDKScrollHorizontalChar</b></dt> 
<dd>sets the horizontal drawing character for the box to the given character.</dd> 
<dt><b>setCDKScrollItems</b></dt> 
<dd>sets the contents of the scrolling list. The previous contents of the scrolling list stored in the widget are freed.</dd> 
<dt><b>setCDKScrollLLChar</b></dt> 
<dd>sets the lower left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKScrollLRChar</b></dt> 
<dd>sets the lower right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKScrollPosition</b></dt> 
<dd>sets the current item in the widget to the given position.</dd> 
<dt><b>setCDKScrollPostProcess</b></dt> 
<dd>allows the user to have the widget call a function after the key has been applied to the widget.</dd>
</dl> <ul> <li>The parameter <b>function</b> is the callback function.</li> <li>The parameter <b>data</b> points to data passed to the callback function.</li>
</ul> <dl> 
 
<dd>To learn more about post-processing see <b><a href="/docs/linux/man/3-cdk_process/">cdk_process</a></b>(3).</dd>
</dl>
<dl> 
<dt><b>setCDKScrollPreProcess</b></dt> 
<dd>allows the user to have the widget call a function after a key is hit and before the key is applied to the widget.</dd>
</dl> <ul> <li>The parameter <b>function</b> is the callback function.</li> <li>The parameter <b>data</b> points to data passed to the callback function.</li>
</ul> <dl> 
 
<dd>To learn more about pre-processing see <b><a href="/docs/linux/man/3-cdk_process/">cdk_process</a></b>(3).</dd>
</dl>
<dl> 
<dt><b>setCDKScrollULChar</b></dt> 
<dd>sets the upper left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKScrollURChar</b></dt> 
<dd>sets the upper right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKScrollVerticalChar</b></dt> 
<dd>sets the vertical drawing character for the box to the given character.</dd>
</dl> <h2>KEY BINDINGS</h2>
<p>When the widget is activated there are several default key bindings which will help the user enter or manipulate the information quickly. The following table outlines the keys and their actions for this widget.</p>

<table style="border-style: solid;"> <tr style="border-bottom-style: double;"> <td><b>Key</b></td> <td>Action</td> </tr> <tr> <td>Left Arrow</td> <td>Shift the list left one column.</td> </tr> <tr> <td>Right Arrow</td> <td>Shift the list right one column.</td> </tr> <tr> <td>Up Arrow</td> <td>Select the previous item in the list.</td> </tr> <tr style="border-bottom-style: solid;"> <td>Down Arrow</td> <td>Select the next item in the list.</td> </tr> <tr> <td>Prev Page</td> </tr> <tr> <td>Ctrl-B</td> <td>Scroll one page backward.</td> </tr> <tr> <td>Next Page</td> </tr> <tr style="border-bottom-style: solid;"> <td>Ctrl-F</td> <td>Scroll one page forward.</td> </tr> <tr> <td>1</td> </tr> <tr> <td>&lt;</td> </tr> <tr> <td>g</td> </tr> <tr style="border-bottom-style: solid;"> <td>Home</td> <td>Move to the first element in the list.</td> </tr> <tr> <td>&gt;</td> </tr> <tr> <td>G</td> </tr> <tr style="border-bottom-style: solid;"> <td>End</td> <td>Move to the last element in the list.</td> </tr> <tr> <td>$</td> <td>Shift the list to the far right.</td> </tr> <tr style="border-bottom-style: solid;"> <td>|</td> <td>Shift the list to the far left.</td> </tr> <tr> <td>Return</td> <td>Exit the widget and return the index of the selected item. Also set the widget data <i>exitType</i> to <i>vNORMAL</i>.</td> </tr> <tr> <td>Tab</td> <td>Exit the widget and return the index of the selected item. Also set the widget data <i>exitType</i> to <i>vNORMAL</i>.</td> </tr> <tr> <td>Escape</td> <td>Exit the widget and return -1. Also set the widget data <i>exitType</i> to <i>vESCAPE_HIT</i>.</td> </tr> <tr> <td>Ctrl-L</td> <td>Refreshes the screen.</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cdk/">cdk</a></b>(3), <b><a href="/docs/linux/man/3-cdk_binding/">cdk_binding</a></b>(3), <b><a href="/docs/linux/man/3-cdk_display/">cdk_display</a></b>(3), <b><a href="/docs/linux/man/3-cdk_position/">cdk_position</a></b>(3), <b><a href="/docs/linux/man/3-cdk_screen/">cdk_screen</a></b>(3)</p>

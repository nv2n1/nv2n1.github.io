---
title: "setCDKAlphalistBackgroundAttrib(3)"
name: "setcdkalphalistbackgroundattrib"
section: "3"
letter: "s"
url: "/docs/linux/man/3-setcdkalphalistbackgroundattrib/"
description: "cdk_alphalist – Cdk sorted list widget."
---

<p>cdk_alphalist – <i>Cdk</i> sorted list widget.</p> <h2>SYNOPSIS</h2>
<p>cc [ flag ... ] file ... -lcdk [ library ... ]</p><pre><code>#include &lt;cdk.h&gt;</code></pre><dl> 
<dt><b>char *activateCDKAlphalist (</b></dt> 
<dd> <pre><b>CDKALPHALIST *</b><i>alphalist</i><b>,</b>
<b>chtype *</b><i>actions</i><b>);</b></pre> </dd> 
<dt><b>void destroyCDKAlphalist (</b></dt> 
<dd> <pre><b>CDKALPHALIST *</b><i>alphalist</i><b>);</b></pre> </dd> 
<dt><b>void drawCDKAlphalist (</b></dt> 
<dd> <pre><b>CDKALPHALIST *</b><i>alphalist</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void eraseCDKAlphalist (</b></dt> 
<dd> <pre><b>CDKALPHALIST *</b><i>alphalist</i><b>);</b></pre> </dd> 
<dt><b>boolean getCDKAlphalistBox (</b></dt> 
<dd> <pre><b>CDKALPHALIST *</b><i>alphalist</i><b>);</b></pre> </dd> 
<dt><b>char **getCDKAlphalistContents (</b></dt> 
<dd> <pre><b>CDKALPHALIST *</b><i>alphalist</i><b>,</b>
<b>int *</b><i>size</i><b>);</b></pre> </dd> 
<dt><b>int getCDKAlphalistCurrentItem (</b></dt> 
<dd> <pre><b>CDKALPHALIST *</b><i>widget</i><b>);</b></pre> </dd> 
<dt><b>chtype getCDKAlphalistFillerChar (</b></dt> 
<dd> <pre><b>CDKALPHALIST *</b><i>alphalist</i><b>);</b></pre> </dd> 
<dt><b>chtype getCDKAlphalistHighlight (</b></dt> 
<dd> <pre><b>CDKALPHALIST *</b><i>alphalist</i><b>);</b></pre> </dd> 
<dt><b>char *injectCDKAlphalist (</b></dt> 
<dd> <pre><b>CDKALPHALIST *</b><i>alphalist</i><b>,</b>
<b>chtype </b><i>input</i><b>);</b></pre> </dd> 
<dt><b>void moveCDKAlphalist (</b></dt> 
<dd> <pre><b>CDKALPHALIST *</b><i>alphalist</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>boolean </b><i>relative</i><b>,</b>
<b>boolean </b><i>refresh</i><b>);</b></pre> </dd> 
<dt><b>CDKALPHALIST *newCDKAlphalist (</b></dt> 
<dd> <pre><b>CDKSCREEN *</b><i>cdkscreen</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>int </b><i>height</i><b>,</b>
<b>int </b><i>width</i><b>,</b>
<b>const char * </b><i>title</i><b>,</b>
<b>const char * </b><i>label</i><b>,</b>
<b>CDK_CONST char ** </b><i>list</i><b>,</b>
<b>int </b><i>listSize</i><b>,</b>
<b>chtype </b><i>fillerCharacter</i><b>,</b>
<b>chtype </b><i>highlight</i><b>,</b>
<b>boolean </b><i>box</i><b>,</b>
<b>boolean </b><i>shadow</i><b>);</b></pre> </dd> 
<dt><b>void positionCDKAlphalist (</b></dt> 
<dd> <pre><b>CDKALPHALIST *</b><i>alphalist</i><b>);</b></pre> </dd> 
<dt><b>void setCDKAlphalist (</b></dt> 
<dd> <pre><b>CDKALPHALIST *</b><i>alphalist</i><b>,</b>
<b>CDK_CONST char ** </b><i>list</i><b>,</b>
<b>int </b><i>listSize</i><b>,</b>
<b>chtype </b><i>fillerCharacter</i><b>,</b>
<b>chtype </b><i>highlight</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void setCDKAlphalistBackgroundAttrib (</b></dt> 
<dd> <pre><b>CDKALPHALIST *</b><i>alphalist</i><b>,</b>
<b>chtype </b><i>attribute</i><b>);</b></pre> </dd> 
<dt><b>void setCDKAlphalistBackgroundColor (</b></dt> 
<dd> <pre><b>CDKALPHALIST *</b><i>alphalist</i><b>,</b>
<b>const char * </b><i>color</i><b>);</b></pre> </dd> 
<dt><b>void setCDKAlphalistBox (</b></dt> 
<dd> <pre><b>CDKALPHALIST *</b><i>alphalist</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void setCDKAlphalistBoxAttribute (</b></dt> 
<dd> <pre><b>CDKALPHALIST *</b><i>alphalist</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKAlphalistContents (</b></dt> 
<dd> <pre><b>CDKALPHALIST *</b><i>alphalist</i><b>,</b>
<b>CDK_CONST char ** </b><i>list</i><b>,</b>
<b>int </b><i>listSize</i><b>);</b></pre> </dd> 
<dt><b>void setCDKAlphalistCurrentItem (</b></dt> 
<dd> <pre><b>CDKALPHALIST *</b><i>widget</i><b>,</b>
<b>int </b><i>item</i><b>);</b></pre> </dd> 
<dt><b>void setCDKAlphalistFillerChar (</b></dt> 
<dd> <pre><b>CDKALPHALIST *</b><i>alphalist</i><b>,</b>
<b>chtype </b><i>fillerCharacter</i><b>);</b></pre> </dd> 
<dt><b>void setCDKAlphalistHighlight (</b></dt> 
<dd> <pre><b>CDKALPHALIST *</b><i>alphalist</i><b>,</b>
<b>chtype </b><i>highlight</i><b>);</b></pre> </dd> 
<dt><b>void setCDKAlphalistHorizontalChar (</b></dt> 
<dd> <pre><b>CDKALPHALIST *</b><i>alphalist</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKAlphalistLLChar (</b></dt> 
<dd> <pre><b>CDKALPHALIST *</b><i>alphalist</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKAlphalistLRChar (</b></dt> 
<dd> <pre><b>CDKALPHALIST *</b><i>alphalist</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKAlphalistPostProcess (</b></dt> 
<dd> <pre><b>CDKALPHALIST *</b><i>alphalist</i><b>,</b>
<b>PROCESSFN </b><i>callback</i><b>,</b>
<b>void * </b><i>data</i><b>);</b></pre> </dd> 
<dt><b>void setCDKAlphalistPreProcess (</b></dt> 
<dd> <pre><b>CDKALPHALIST *</b><i>alphalist</i><b>,</b>
<b>PROCESSFN </b><i>callback</i><b>,</b>
<b>void * </b><i>data</i><b>);</b></pre> </dd> 
<dt><b>void setCDKAlphalistULChar (</b></dt> 
<dd> <pre><b>CDKALPHALIST *</b><i>alphalist</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKAlphalistURChar (</b></dt> 
<dd> <pre><b>CDKALPHALIST *</b><i>alphalist</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKAlphalistVerticalChar (</b></dt> 
<dd> <pre><b>CDKALPHALIST *</b><i>alphalist</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The Cdk alphalist allows a user to select from a list of alphabetically sorted words. The user can use the arrow keys to traverse through the list or type in the beginning of the word and the list will automatically adjust itself in the correct place in the scrolling list. This widget, like the file selector widget, is a compound widget of both the entry field widget and the scrolling list widget.</p> <h2>AVAILABLE FUNCTIONS</h2>
<dl> 
<dt><b>activateCDKAlphalist</b></dt> 
<dd>activates the alphalist widget and lets the user interact with the widget.</dd>
</dl> <ul> <li>The parameter <b>alphalist</b> is a pointer to a non-NULL alphalist widget.</li> <li>If the <b>actions</b> parameter is passed with a non-NULL value, the characters in the array will be injected into the widget.</li>
</ul>
<dl> 
 
<dd>To activate the widget interactively pass in a <i>NULL</i> pointer for <b>actions</b>.</dd>
<dd>If the character entered into this widget is <i>RETURN</i> then this function will return a <i>char *</i> of the information which was typed in the field.</dd> 
 
<dd>If the <i>TAB</i> character is hit then the widget will try to complete the word in the entry field.</dd> 
 
<dd>If the widget is exited with the <i>RETURN</i> character then the widget data <i>exitType</i> will be set to <i>vNORMAL</i>.</dd> 
 
<dd>If the widget was exited with the <i>ESCAPE</i> key then the widget data <i>exitType</i> will be set to <i>vESCAPE_HIT</i> and the widget returns <i>NULL</i>.</dd></dl>
<dl> 
<dt><b>destroyCDKAlphalist</b></dt> 
<dd>removes the widget from the screen and frees memory the object used.</dd> 
<dt><b>drawCDKAlphalist</b></dt> 
<dd>draws the alphalist widget on the screen.</dd>
<dd>If the <b>box</b> parameter is true, the widget is drawn with a box.</dd></dl>
<dl> 
<dt><b>eraseCDKAlphalist</b></dt> 
<dd>removes the widget from the screen. This does <i>NOT</i> destroy the widget.</dd> 
<dt><b>getCDKAlphalistBox</b></dt> 
<dd>returns true if the widget will be drawn with a box around it.</dd> 
<dt><b>getCDKAlphalistContents</b></dt> 
<dd>returns the contents of the alphalist.</dd> 
<dt><b>getCDKAlphalistCurrentItem</b></dt> 
<dd>returns the current position in the scroll-widget.</dd> 
<dt><b>getCDKAlphalistFillerChar</b></dt> 
<dd>returns the character being used as the filler character in the entry field portion of the widget.</dd> 
<dt><b>getCDKAlphalistHighlight</b></dt> 
<dd>returns the attribute of the highlight bar of the scrolling list portion of the widget.</dd> 
<dt><b>injectCDKAlphalist</b></dt> 
<dd>injects a single character into the widget (actually the entry widget).</dd>
</dl> <ul> <li>The parameter <b>alphalist</b> is a pointer to a non-NULL alphalist widget.</li> <li>The parameter <b>character</b> is the character to inject into the widget.</li>
</ul> <dl> 
 
<dd>The return value and side-effect (setting the widget data <i>exitType</i>) depend upon the injected character:</dd>
</dl> <dl> 
<dt><i>RETURN</i> or <i>TAB</i></dt> 
<dd>the function returns the information in the entry field. The widget data <i>exitType</i> is set to <i>vNORMAL</i>.</dd> 
<dt><i>ESCAPE</i></dt> 
<dd>the function returns a <i>NULL</i> pointer. The widget data <i>exitType</i> is set to <i>vESCAPE_HIT</i>.</dd> 
<dt>Otherwise</dt> 
<dd>unless modified by preprocessing, postprocessing or key bindings, the function returns a <i>NULL</i> pointer. The widget data <i>exitType</i> is set to <i>vEARLY_EXIT</i>.</dd>
</dl> <dl> 
<dt><b>moveCDKAlphalist</b></dt> 
<dd>moves the given widget to the given position.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The parameters <b>xpos</b> and <b>ypos</b> are the new position of the widget.</dd>
<dd>The parameter <b>xpos</b> may be an integer or one of the pre-defined values <i>TOP</i>, <i>BOTTOM</i>, and <i>CENTER</i>.</dd> 
 
<dd>The parameter <b>ypos</b> may be an integer, or one of the pre-defined values <i>LEFT</i>, <i>RIGHT</i>, and <i>CENTER</i>.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>The parameter <b>relative</b> states whether the <b>xpos</b>/<b>ypos</b> pair is a relative move or an absolute move.</dd>
<dd>For example, if <b>xpos</b> = 1 and <b>ypos</b> = 2 and <b>relative</b> = <b>TRUE</b>, then the widget would move one row down and two columns right. If the value of <b>relative</b> was <b>FALSE</b>, then the widget would move to the position (1,2).</dd> 
 
<dd>Do not use the values <i>TOP</i>, <i>BOTTOM</i>, <i>LEFT</i>, <i>RIGHT</i>, or <i>CENTER</i> when <b>relative</b> = <i>TRUE</i>. (weird things may happen). The final parameter <b>refresh</b> is a boolean value which states whether the widget will get refreshed after the move.</dd></dl>
<dl> 
<dt><b>newCDKAlphalist</b></dt> 
<dd>creates a pointer to an alphalist widget. Parameters:</dd>
</dl> <ul> <li><b>screen</b> is the screen you wish this widget to be placed in.</li> <li><b>xpos</b> controls the placement of the object along the horizontal axis. This parameter can take an integer or one of the pre-defined values <i>LEFT</i>, <i>RIGHT</i>, and <i>CENTER</i>.</li> <li><b>ypos</b> controls the placement of the object along the vertical axis. This parameter may be an integer value, or one of the pre-defined values <i>TOP</i>, <i>BOTTOM</i>, and <i>CENTER</i>.</li> <li><b>height</b> and <b>width</b> control the height and width of the widget. If you provide a value of zero for either of the height or the width, the widget will be created with the full width and height of the screen. If you provide a negative value, the widget will be created the full height or width minus the value provided.</li> <li><b>title</b> is the string which will be displayed at the top of the scrolling list. The title can be more than one line; just provide a carriage return character at the line break.</li> <li><b>label</b> is the string which will be displayed in the label of the entry field.</li> <li><b>list</b> is the list of words which will be displayed in the scrolling list. This list does not have to be sorted, this widget automatically sorts the list (note that it modifies the caller's copy of the list to do this).</li> <li><b>listSize</b> tells the widget how large the word list is.</li> <li><b>fillerCharacter</b> is the character which is to be displayed in an empty space in the entry field.</li> <li><b>highlight</b> is the attribute of the highlight bar in the scrolling list.</li> <li><b>box</b> is true if the widget should be drawn with a box around it.</li> <li><b>shadow</b> is true to turn the shadow on around this widget.</li>
</ul> <dl> 
 
<dd>If the widget could not be created then a <i>NULL</i> pointer is returned.</dd>
</dl>
<dl> 
<dt><b>positionCDKAlphalist</b></dt> 
<dd>allows the user to move the widget around the screen via the cursor/keypad keys. See <b><a href="/docs/linux/man/3-cdk_position/">cdk_position</a></b>(3) for key bindings.</dd> 
<dt><b>setCDKAlphalist</b></dt> 
<dd>lets the programmer modify certain elements of an existing alphalist widget.</dd>
<dd>The parameter names correspond to the same parameter names listed in the <b>newCDKAlphalist</b> function.</dd></dl>
<dl> 
<dt><b>setCDKAlphalistBackgroundAttrib</b></dt> 
<dd>sets the background attribute of the widget.</dd>
<dd>The parameter <b>attribute</b> is a curses attribute, e.g., A_BOLD.</dd></dl>
<dl> 
<dt><b>setCDKAlphalistBackgroundColor</b></dt> 
<dd>sets the background color of the widget.</dd>
<dd>The parameter <b>color</b> is in the format of the Cdk format strings. See <b><a href="/docs/linux/man/3-cdk_display/">cdk_display</a></b>(3).</dd></dl>
<dl> 
<dt><b>setCDKAlphalistBox</b></dt> 
<dd>sets whether the widget will be drawn with a box around it.</dd> 
<dt><b>setCDKAlphalistBoxAttribute</b></dt> 
<dd>sets the attribute of the box.</dd> 
<dt><b>setCDKAlphalistContents</b></dt> 
<dd>sets the contents of the alphalist widget (note that it sorts the caller's copy of the list).</dd> 
<dt><b>setCDKAlphalistCurrentItem</b></dt> 
<dd>set the current position in the scroll-widget.</dd> 
<dt><b>setCDKAlphalistFillerChar</b></dt> 
<dd>sets the character to use when drawing the entry field portion of the widget.</dd> 
<dt><b>setCDKAlphalistHighlight</b></dt> 
<dd>sets the attribute of the highlight bar of the scrolling list portion of the widget.</dd> 
<dt><b>setCDKAlphalistHorizontalChar</b></dt> 
<dd>sets the horizontal drawing character for the box to the given character.</dd> 
<dt><b>setCDKAlphalistLLChar</b></dt> 
<dd>sets the lower left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKAlphalistLRChar</b></dt> 
<dd>sets the lower right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKAlphalistPostProcess</b></dt> 
<dd>allows the user to have the widget call a function after the key has been applied to the widget.</dd>
</dl> <ul> <li>The parameter <b>function</b> is the callback function.</li> <li>The parameter <b>data</b> points to data passed to the callback function.</li>
</ul> <dl> 
 
<dd>To learn more about post-processing see <b><a href="/docs/linux/man/3-cdk_process/">cdk_process</a></b>(3).</dd>
</dl>
<dl> 
<dt><b>setCDKAlphalistPreProcess</b></dt> 
<dd>allows the user to have the widget call a function after a key is hit and before the key is applied to the widget.</dd>
</dl> <ul> <li>The parameter <b>function</b> is the callback function.</li> <li>The parameter <b>data</b> points to data passed to the callback function.</li>
</ul> <dl> 
 
<dd>To learn more about pre-processing see <b><a href="/docs/linux/man/3-cdk_process/">cdk_process</a></b>(3).</dd>
</dl>
<dl> 
<dt><b>setCDKAlphalistULChar</b></dt> 
<dd>sets the upper left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKAlphalistURChar</b></dt> 
<dd>sets the upper right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKAlphalistVerticalChar</b></dt> 
<dd>sets the vertical drawing character for the box to the given character.</dd>
</dl> <h2>KEY BINDINGS</h2>
<p>When the widget is activated there are several default key bindings which will help the user enter or manipulate the information quickly. Since this widget is built from both the scrolling list widget and the entry field widget, the key bindings are the same for the respective fields. The extra key bindings are listed below.</p>

<table border="1" style="border-style: solid;"> <tr style="border-bottom-style: double;"> <td><b>Key</b></td> <td>Action</td> </tr> <tr> <td>Up Arrow</td> <td>Scrolls the scrolling list up one line.</td> </tr> <tr> <td>Down Arrow</td> <td>Scrolls the scrolling list down one line.</td> </tr> <tr> <td>Page Up</td> <td>Scrolls the scrolling list up one page.</td> </tr> <tr> <td>CTRL-B</td> <td>Scrolls the scrolling list up one page. Page Down/Scrolls the scrolling list down one page.</td> </tr> <tr> <td>CTRL-F</td> <td>Scrolls the scrolling list down one page.</td> </tr> <tr> <td>Tab</td> <td>Tries to complete the word in the entry field. If the word segment is not unique then the widget will beep and present a list of close matches.</td> </tr> <tr> <td>Return</td> <td>Returns the word in the entry field. It also sets the widget data <i>exitType</i> to <i>vNORMAL</i>.</td> </tr> <tr> <td>Escape</td> <td>Exits the widget and returns a <i>NULL</i> pointer. It also sets the widget data <i>exitType</i> to <i>vESCAPE_HIT</i>.</td> </tr>
</table> <h2>NOTES</h2>
<p>This widget is created from the scrolling list widget and the entry field widget. This is a good example on how to build your own widgets using the base widgets provided in this distribution.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cdk/">cdk</a></b>(3), <b><a href="/docs/linux/man/3-cdk_binding/">cdk_binding</a></b>(3), <b><a href="/docs/linux/man/3-cdk_display/">cdk_display</a></b>(3), <b><a href="/docs/linux/man/3-cdk_position/">cdk_position</a></b>(3), <b><a href="/docs/linux/man/3-cdk_screen/">cdk_screen</a></b>(3)</p>

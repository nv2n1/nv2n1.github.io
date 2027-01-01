---
title: "setCDKViewerBackgroundAttrib(3)"
name: "setcdkviewerbackgroundattrib"
section: "3"
letter: "s"
url: "/docs/linux/man/3-setcdkviewerbackgroundattrib/"
description: "cdk_viewer – Cdk viewer list widget"
---

<p>cdk_viewer – <i>Cdk</i> viewer list widget</p> <h2>SYNOPSIS</h2>
<p>cc [ flag ... ] file ... -lcdk [ library ... ]</p><pre><code>#include &lt;cdk.h&gt;</code></pre><dl> 
<dt><b>int activateCDKViewer (</b></dt> 
<dd> <pre><b>CDKVIEWER *</b><i>viewer</i><b>);</b></pre> </dd> 
<dt><b>void cleanCDKViewer (</b></dt> 
<dd> <pre><b>CDKVIEWER *</b><i>viewer</i><b>);</b></pre> </dd> 
<dt><b>void destroyCDKViewer (</b></dt> 
<dd> <pre><b>CDKVIEWER *</b><i>viewer</i><b>);</b></pre> </dd> 
<dt><b>void drawCDKViewer (</b></dt> 
<dd> <pre><b>CDKVIEWER *</b><i>viewer</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void eraseCDKViewer (</b></dt> 
<dd> <pre><b>CDKVIEWER *</b><i>viewer</i><b>);</b></pre> </dd> 
<dt><b>boolean getCDKViewerBox (</b></dt> 
<dd> <pre><b>CDKVIEWER *</b><i>viewer</i><b>);</b></pre> </dd> 
<dt><b>chtype getCDKViewerHighlight (</b></dt> 
<dd> <pre><b>CDKVIEWER *</b><i>viewer</i><b>);</b></pre> </dd> 
<dt><b>chtype **getCDKViewerInfo (</b></dt> 
<dd> <pre><b>CDKVIEWER *</b><i>viewer</i><b>,</b>
<b>char **</b><i>itemList</i><b>);</b></pre> </dd> 
<dt><b>boolean getCDKViewerInfoLine (</b></dt> 
<dd> <pre><b>CDKVIEWER *</b><i>viewer</i><b>);</b></pre> </dd> 
<dt><b>chtype **getCDKViewerTitle (</b></dt> 
<dd> <pre><b>CDKVIEWER *</b><i>viewer</i><b>);</b></pre> </dd> 
<dt><b>void moveCDKViewer (</b></dt> 
<dd> <pre><b>CDKVIEWEE *</b><i>viewer</i><b>,</b>
<b>int </b><i>box</i><b>,</b>
<b>int </b><i>box</i><b>,</b>
<b>boolean </b><i>relative</i><b>,</b>
<b>boolean </b><i>refresh</i><b>);</b></pre> </dd> 
<dt><b>CDKVIEWER *newCDKViewer (</b></dt> 
<dd> <pre><b>CDKSCREEN *</b><i>cdkscreen</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>int </b><i>height</i><b>,</b>
<b>int </b><i>width</i><b>,</b>
<b>CDK_CONST char **</b><i>buttonList</i><b>,</b>
<b>int </b><i>buttonCount</i><b>,</b>
<b>chtype </b><i>buttonHighlight</i><b>,</b>
<b>boolean </b><i>box</i><b>,</b>
<b>boolean </b><i>shadow</i><b>);</b></pre> </dd> 
<dt><b>void positionCDKViewer (</b></dt> 
<dd> <pre><b>CDKVIEWER *</b><i>viewer</i><b>);</b></pre> </dd> 
<dt><b>void setCDKViewer (</b></dt> 
<dd> <pre><b>CDKVIEWER *</b><i>viewer</i><b>,</b>
<b>const char *</b><i>title</i><b>,</b>
<b>CDK_CONST char **</b><i>list</i><b>,</b>
<b>int </b><i>listSize</i><b>,</b>
<b>chtype </b><i>buttonAttribute</i><b>,</b>
<b>boolean </b><i>interpret</i><b>,</b>
<b>boolean </b><i>showLineInfo</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void setCDKViewerBackgroundAttrib (</b></dt> 
<dd> <pre><b>CDKVIEWER *</b><i>viewer</i><b>,</b>
<b>chtype </b><i>attribute</i><b>);</b></pre> </dd> 
<dt><b>void setCDKViewerBackgroundColor (</b></dt> 
<dd> <pre><b>CDKVIEWER *</b><i>viewer</i><b>,</b>
<b>const char * </b><i>color</i><b>);</b></pre> </dd> 
<dt><b>void setCDKViewerBox (</b></dt> 
<dd> <pre><b>CDKVIEWER *</b><i>viewer</i><b>,</b>
<b>boolean </b><i>Box</i><b>);</b></pre> </dd> 
<dt><b>void setCDKViewerBoxAttribute (</b></dt> 
<dd> <pre><b>CDKVIEWER *</b><i>viewer</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKViewerHighlight (</b></dt> 
<dd> <pre><b>CDKVIEWER *</b><i>viewer</i><b>,</b>
<b>chtype </b><i>highlight</i><b>);</b></pre> </dd> 
<dt><b>void setCDKViewerHorizontalChar (</b></dt> 
<dd> <pre><b>CDKVIEWER *</b><i>viewer</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKViewerInfo (</b></dt> 
<dd> <pre><b>CDKVIEWER *</b><i>viewer</i><b>,</b>
<b>CDK_CONST char **</b><i>list</i><b>,</b>
<b>int </b><i>listSize</i><b>,</b>
<b>boolean </b><i>interpret</i><b>);</b></pre> </dd> 
<dt><b>void setCDKViewerInfoLine (</b></dt> 
<dd> <pre><b>CDKVIEWER *</b><i>viewer</i><b>,</b>
<b>boolean </b><i>showInfoLine</i><b>);</b></pre> </dd> 
<dt><b>void setCDKViewerLLChar (</b></dt> 
<dd> <pre><b>CDKVIEWER *</b><i>viewer</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKViewerLRChar (</b></dt> 
<dd> <pre><b>CDKVIEWER *</b><i>viewer</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKViewerTitle (</b></dt> 
<dd> <pre><b>CDKVIEWER *</b><i>viewer</i><b>,</b>
<b>const char *</b><i>title</i><b>);</b></pre> </dd> 
<dt><b>void setCDKViewerULChar (</b></dt> 
<dd> <pre><b>CDKVIEWER *</b><i>viewer</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKViewerURChar (</b></dt> 
<dd> <pre><b>CDKVIEWER *</b><i>viewer</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKViewerVerticalChar (</b></dt> 
<dd> <pre><b>CDKVIEWER *</b><i>viewer</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The Cdk viewer widget creates a file viewer widget. This widget allows a user to interact with a file. It does <i>NOT</i> allow editing, this is view only. The following are functions which create or manipulate the Cdk viewer list widget.</p> <h2>AVAILABLE FUNCTIONS</h2>
<dl> 
<dt><b>activateCDKViewer</b></dt> 
<dd>activates the viewer widget and lets the user interact with the widget.</dd>
</dl> <ul> <li>The parameter <b>viewer</b> is a pointer to a non-NULL viewer widget.</li> <li>If the <b>actions</b> parameter is passed with a non-NULL value, the characters in the array will be injected into the widget.</li>
</ul>
<dl> 
 
<dd>To activate the widget interactively pass in a <i>NULL</i> pointer for <b>actions</b>.</dd>
<dd>If the character entered into this widget is <i>RETURN</i> then this function will return a value from 0 to the number of buttons -1, representing the button selected. It will also set the widget data <i>exitType</i> to <i>vNORMAL</i>.</dd> 
 
<dd>If the character entered into this widget was <i>ESCAPE</i>, then the widget will return a value of -1 and the widget data <i>exitType</i> will be set to <i>vESCAPE_HIT</i>.</dd></dl>
<dl> 
<dt><b>cleanCDKViewer</b></dt> 
<dd>clears the information from the window.</dd> 
<dt><b>destroyCDKViewer</b></dt> 
<dd>removes the widget from the screen and frees memory the object used.</dd> 
<dt><b>drawCDKViewer</b></dt> 
<dd>draws the viewer widget on the screen. If the <b>box</b> option is true, the widget is drawn with a box.</dd> 
<dt><b>eraseCDKViewer</b></dt> 
<dd>removes the widget from the screen. This does <i>NOT</i> destroy the widget.</dd> 
<dt><b>getCDKViewerBox</b></dt> 
<dd>returns true if the widget will be drawn with a box around it.</dd> 
<dt><b>getCDKViewerHighlight</b></dt> 
<dd>returns the attribute of the buttons.</dd> 
<dt><b>getCDKViewerInfo</b></dt> 
<dd>returns the contents of the viewer widget.</dd> 
<dt><b>getCDKViewerInfoLine</b></dt> 
<dd>returns true if the information line is on.</dd> 
<dt><b>getCDKViewerTitle</b></dt> 
<dd>returns the title of the widget.</dd> 
<dt><b>moveCDKViewer</b></dt> 
<dd>function moves the given widget to the given position.</dd>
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
<dt><b>*newCDKViewer</b></dt> 
<dd>function creates a viewer widget and returns a pointer to it. Parameters:</dd>
</dl> <dl> 
<dt><b>screen</b></dt> 
<dd>is the screen you wish this widget to be placed in.</dd> 
<dt><b>xpos</b></dt> 
<dd>controls the placement of the object along the horizontal axis. It may be an integer or one of the pre-defined values <i>LEFT</i>, <i>RIGHT</i>, and <i>CENTER</i>.</dd> 
<dt><b>ypos</b></dt> 
<dd>controls the placement of the object along the vertical axis. It may be an integer or one of the pre-defined values <i>TOP</i>, <i>BOTTOM</i>, and <i>CENTER</i>.</dd> 
<dt><b>height</b> and</dt> 
 
<dt><b>width</b></dt> 
<dd>are the height and width of the viewer window.</dd> 
<dt><b>buttons</b></dt> 
<dd>is an array of the button labels which are to be attached to the viewer on the bottom.</dd> 
<dt><b>buttonCount</b></dt> 
<dd>is the number of buttons in <b>buttons</b>.</dd> 
<dt><b>buttonHighlight</b></dt> 
<dd>is the highlight attribute of the currently selected button.</dd> 
<dt><b>box</b></dt> 
<dd>is true if the widget should be drawn with a box around it.</dd> 
<dt><b>shadow</b></dt> 
<dd>turns the shadow on or off around this widget.</dd>
<dd>If the widget could not be created then a <i>NULL</i> pointer is returned.</dd></dl>
<dl> 
<dt><b>positionCDKViewer</b></dt> 
<dd>allows the user to move the widget around the screen via the cursor/keypad keys. See <b>cdk_position (3)</b> for key bindings.</dd> 
<dt><b>setCDKViewer</b></dt> 
<dd>lets the programmer modify several elements of an existing viewer widget.</dd>
</dl> <ul> <li><b>title</b> is the title to be displayed on the top of the viewer.</li> <li><b>list</b> is the information to display,</li> <li><b>listSize</b> states how many rows there are in the <b>list</b> array. If <b>listSize</b> is negative, <b>list</b> is scanned to find its length, including files which will be included via embedded links.</li> <li><b>buttonAttribute</b> states the attribute of the current highlighted button.</li> <li>The boolean parameter <b>interpret</b> tells the viewer to interpret the contents of <b>list</b> for Cdk display command.</li> <li>The <b>showLineInfo</b> boolean flag tells the viewer to show to show the line number and percentage in the top left corner of the viewer window.</li> <li>The parameters <b>box</b> and <b>shadow</b> are the same as in the function description of <b>newCDKViewer</b>.</li>
</ul> <dl> 
<dt><b>setCDKViewerBackgroundAttrib</b></dt> 
<dd>sets the background attribute of the widget.</dd>
<dd>The parameter <b>attribute</b> is a curses attribute, e.g., A_BOLD.</dd></dl>
<dl> 
<dt><b>setCDKViewerBackgroundColor</b></dt> 
<dd>sets the background color of the widget.</dd>
<dd>The parameter <b>color</b> is in the format of the Cdk format strings.</dd> 
 
<dd>See <b>cdk_display (3)</b>.</dd></dl>
<dl> 
<dt><b>setCDKViewerBox</b></dt> 
<dd>sets whether the widget will be drawn with a box around it.</dd> 
<dt><b>setCDKViewerBoxAttribute</b></dt> 
<dd>sets the attribute of the box.</dd> 
<dt><b>setCDKViewerHighlight</b></dt> 
<dd>sets the highlight attribute of the buttons on the widget.</dd> 
<dt><b>setCDKViewerHorizontalChar</b></dt> 
<dd>sets the horizontal drawing character for the box to the given character.</dd> 
<dt><b>setCDKViewerInfo</b></dt> 
<dd>sets the contents of the viewer widget.</dd>
<dd>See <b>setCDKViewer</b> for parameter descriptions.</dd></dl>
<dl> 
<dt><b>setCDKViewerInfoLine</b></dt> 
<dd>turns on/off the information line in the top left hand corner of the widget. If the value of <b>showInfoLine</b> is <i>TRUE</i>, the information line will be displayed. If it is <i>FALSE</i> it won't.</dd> 
<dt><b>setCDKViewerLLChar</b></dt> 
<dd>sets the lower left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKViewerLRChar</b></dt> 
<dd>sets the lower right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKViewerTitle</b></dt> 
<dd>sets the title of the widget.</dd> 
<dt><b>setCDKViewerULChar</b></dt> 
<dd>sets the upper left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKViewerURChar</b></dt> 
<dd>sets the upper right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKViewerVerticalChar</b></dt> 
<dd>sets the vertical drawing character for the box to the given character.</dd>
</dl> <h2>KEY BINDINGS</h2>
<p>When the widget is activated there are several default key bindings which will help the user enter or manipulate the information quickly. The following table outlines the keys and their actions for this widget.</p>

<table style="border-style: solid;"> <tr style="border-bottom-style: double;"> <td><b>Key</b></td> <td>Action</td> </tr> <tr> <td>Left Arrow</td> <td>Shifts the viewport one column left.</td> </tr> <tr> <td>Right Arrow</td> <td>Shifts the viewport one column left</td> </tr> <tr> <td>Up Arrow</td> <td>Scrolls the viewport one line up.</td> </tr> <tr style="border-bottom-style: solid;"> <td>Down Arrow</td> <td>Scrolls the viewport one line down.</td> </tr> <tr> <td>Prev Page</td> </tr> <tr> <td>Ctrl-B</td> </tr> <tr> <td>B</td> </tr> <tr style="border-bottom-style: solid;"> <td>b</td> <td>Scroll one page backward.</td> </tr> <tr> <td>Next Page</td> </tr> <tr> <td>Ctrl-F</td> </tr> <tr> <td>Space</td> </tr> <tr> <td>F</td> </tr> <tr style="border-bottom-style: solid;"> <td>f</td> <td>Scroll one page forward.</td> </tr> <tr> <td>Home</td> </tr> <tr style="border-bottom-style: solid;"> <td>|</td> <td>Shift the whole list to the far left.</td> </tr> <tr> <td>End</td> </tr> <tr style="border-bottom-style: solid;"> <td>$</td> <td>Shift the whole list to the far right.</td> </tr> <tr> <td>1</td> </tr> <tr> <td>&lt;</td> </tr> <tr style="border-bottom-style: solid;"> <td>g</td> <td>Moves to the first line in the viewer.</td> </tr> <tr> <td>&gt;</td> </tr> <tr style="border-bottom-style: solid;"> <td>G</td> <td>Moves to the last line in the viewer.</td> </tr> <tr> <td>L</td> <td>Moves half the distance to the end of the viewer.</td> </tr> <tr style="border-bottom-style: solid;"> <td>l</td> <td>Moves half the distance to the top of the viewer.</td> </tr> <tr> <td>?</td> <td>Searches up for a pattern.</td> </tr> <tr> <td>/</td> <td>Searches down for a pattern.</td> </tr> <tr> <td>n</td> <td>Repeats last search.</td> </tr> <tr> <td>N</td> <td>Repeats last search, reversed direction.</td> </tr> <tr style="border-bottom-style: solid;"> <td>:</td> <td>Jumps to a given line.</td> </tr> <tr> <td>i</td> <td>Displays file statistics.</td> </tr> <tr style="border-bottom-style: solid;"> <td>s</td> <td>Displays file statistics.</td> </tr> <tr> <td>Tab</td> <td>Switches buttons.</td> </tr> <tr> <td>Return</td> <td>Exit the widget and return the index of the selected button. Set the widget data <i>exitType</i> to <i>vNORMAL</i>.</td> </tr> <tr> <td>Escape</td> <td>Exit the widget and return -1. Set the widget data <i>exitType</i> to <i>vESCAPE_HIT</i>.</td> </tr> <tr> <td>Ctrl-L</td> <td>Refreshes the screen.</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cdk/">cdk</a></b>(3), <b><a href="/docs/linux/man/3-cdk_binding/">cdk_binding</a></b>(3), <b><a href="/docs/linux/man/3-cdk_display/">cdk_display</a></b>(3), <b><a href="/docs/linux/man/3-cdk_position/">cdk_position</a></b>(3), <b><a href="/docs/linux/man/3-cdk_screen/">cdk_screen</a></b>(3)</p>

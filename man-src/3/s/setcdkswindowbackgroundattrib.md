---
title: "setCDKSwindowBackgroundAttrib(3)"
name: "setcdkswindowbackgroundattrib"
section: "3"
letter: "s"
url: "/docs/linux/man/3-setcdkswindowbackgroundattrib/"
description: "cdk_swindow – Cdk scrolling window widget"
---

<p>cdk_swindow – <i>Cdk</i> scrolling window widget</p> <h2>SYNOPSIS</h2>
<p>cc [ flag ... ] file ... -lcdk [ library ... ]</p><pre><code>#include &lt;cdk.h&gt;</code></pre><dl> 
<dt><b>void activateCDKSwindow (</b></dt> 
<dd> <pre><b>CDKSWINDOW *</b><i>swindow</i><b>,</b>
<b>chtype * </b><i>actions</i><b>);</b></pre> </dd> 
<dt><b>void addCDKSwindow (</b></dt> 
<dd> <pre><b>CDKSWINDOW *</b><i>swindow</i><b>,</b>
<b>const char *</b><i>info</i><b>,</b>
<b>int </b><i>insertPosition</i><b>);</b></pre> </dd> 
<dt><b>void cleanCDKSwindow (</b></dt> 
<dd> <pre><b>CDKSWINDOW *</b><i>swindow</i><b>);</b></pre> </dd> 
<dt><b>int execCDKSwindow (</b></dt> 
<dd> <pre><b>CDKSWINDOW *</b><i>swindow</i><b>,</b>
<b>const char * </b><i>command</i><b>,</b>
<b>int </b><i>insertPosition</i><b>);</b></pre> </dd> 
<dt><b>void destroyCDKSwindow (</b></dt> 
<dd> <pre><b>CDKSWINDOW *</b><i>swindow</i><b>);</b></pre> </dd> 
<dt><b>void drawCDKSwindow (</b></dt> 
<dd> <pre><b>CDKSWINDOW *</b><i>swindow</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void dumpCDKSwindow (</b></dt> 
<dd> <pre><b>CDKSWINDOW *</b><i>swindow</i><b>,</b>
<b>const char *</b><i>filename</i><b>);</b></pre> </dd> 
<dt><b>void eraseCDKSwindow (</b></dt> 
<dd> <pre><b>CDKSWINDOW *</b><i>swindow</i><b>);</b>
<b>void execCDKSwindow (</b>
<b>CDKSWINDOW *</b><i>swindow,</i>
<b>char *</b><i>command,</i>
<b>int </b><i>insertPosition);</i>
<b>boolean getCDKSwindowBox (</b>
<b>CDKSWINDOW *</b><i>swindow);</i></pre> </dd> 
<dt><b>chtype **getCDKSwindowContents (</b></dt> 
<dd> <pre><b>CDKSWINDOW *</b><i>swindow</i><b>);</b></pre> </dd> 
<dt><b>int injectCDKSwindow (</b></dt> 
<dd> <pre><b>CDKSWINDOW *</b><i>swindow</i><b>,</b>
<b>chtype </b><i>input</i><b>);</b></pre> </dd> 
<dt><b>void jumpToLineCDKSwindow (</b></dt> 
<dd> <pre><b>CDKSWINDOW *</b><i>swindow</i><b>,</b>
<b>int </b><i>line</i><b>);</b></pre> </dd> 
<dt><b>void loadCDKSwindowInformation (</b></dt> 
<dd> <pre><b>CDKSWINDOW *</b><i>swindow</i><b>);</b></pre> </dd> 
<dt><b>void moveCDKSwindow (</b></dt> 
<dd> <pre><b>CDKSWINDOW *</b><i>swindow</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>boolean </b><i>relative</i><b>,</b>
<b>boolean </b><i>refresh</i><b>);</b></pre> </dd> 
<dt><b>CDKSWINDOW *newCDKSwindow (</b></dt> 
<dd> <pre><b>CDKSCREEN *</b><i>cdkscreen</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>int </b><i>height</i><b>,</b>
<b>int </b><i>width</i><b>,</b>
<b>const char *</b><i>title</i><b>,</b>
<b>int </b><i>saveLines</i><b>,</b>
<b>boolean </b><i>box</i><b>,</b>
<b>boolean </b><i>shadow</i><b>);</b></pre> </dd> 
<dt><b>void positionCDKSwindow (</b></dt> 
<dd> <pre><b>CDKSWINDOW *</b><i>swindow</i><b>);</b></pre> </dd> 
<dt><b>void saveCDKSwindowInformation (</b></dt> 
<dd> <pre><b>CDKSWINDOW *</b><i>swindow</i><b>);</b></pre> </dd> 
<dt><b>void setCDKSwindow (</b></dt> 
<dd> <pre><b>CDKSWINDOW *</b><i>swindow</i><b>,</b>
<b>CDK_CONST char **</b><i>info</i><b>,</b>
<b>int </b><i>lines</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void setCDKSwindowBackgroundAttrib (</b></dt> 
<dd> <pre><b>CDKSWINDOW *</b><i>swindow</i><b>,</b>
<b>chtype </b><i>attribute</i><b>);</b></pre> </dd> 
<dt><b>void setCDKSwindowBackgroundColor (</b></dt> 
<dd> <pre><b>CDKSWINDOW *</b><i>swindow</i><b>,</b>
<b>const char * </b><i>color</i><b>);</b></pre> </dd> 
<dt><b>void setCDKSwindowBox (</b></dt> 
<dd> <pre><b>CDKSWINDOW *</b><i>swindow,</i>
<b>boolean </b><i>boxWidget);</i></pre> </dd> 
<dt><b>void setCDKSwindowBoxAttribute (</b></dt> 
<dd> <pre><b>CDKSWINDOW *</b><i>swindow</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKSwindowContents (</b></dt> 
<dd> <pre><b>CDKSWINDOW *</b><i>swindow</i><b>,</b>
<b>char **</b><i>info</i><b>,</b>
<b>int </b><i>lines</i><b>);</b></pre> </dd> 
<dt><b>void setCDKSwindowHorizontalChar (</b></dt> 
<dd> <pre><b>CDKSWINDOW *</b><i>swindow</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKSwindowLLChar (</b></dt> 
<dd> <pre><b>CDKSWINDOW *</b><i>swindow</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKSwindowLRChar (</b></dt> 
<dd> <pre><b>CDKSWINDOW *</b><i>swindow</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKSwindowPostProcess (</b></dt> 
<dd> <pre><b>CDKSWINDOW *</b><i>swindow</i><b>,</b>
<b>PROCESSFN </b><i>callback</i><b>,</b>
<b>void * </b><i>data</i><b>);</b></pre> </dd> 
<dt><b>void setCDKSwindowPreProcess (</b></dt> 
<dd> <pre><b>CDKSWINDOW *</b><i>swindow</i><b>,</b>
<b>PROCESSFN </b><i>callback</i><b>,</b>
<b>void * </b><i>data</i><b>);</b></pre> </dd> 
<dt><b>void setCDKSwindowULChar (</b></dt> 
<dd> <pre><b>CDKSWINDOW *</b><i>swindow</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKSwindowURChar (</b></dt> 
<dd> <pre><b>CDKSWINDOW *</b><i>swindow</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKSwindowVerticalChar (</b></dt> 
<dd> <pre><b>CDKSWINDOW *</b><i>swindow</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void trimCDKSwindow (</b></dt> 
<dd> <pre><b>CDKSWINDOW *</b><i>swindow</i><b>,</b>
<b>int </b><i>start</i><b>,</b>
<b>int </b><i>finish</i><b>);</b></pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The Cdk scrolling window (swindow) widget can be used to display messages. The following functions create or manipulate the Cdk swindow box widget.</p> <h2>AVAILABLE FUNCTIONS</h2>
<dl> 
<dt><b>activateCDKSwindow</b></dt> 
<dd>function activates the swindow widget and lets the user interact with the widget.</dd>
</dl> <ul> <li>The parameter <b>swindow</b> is a pointer to a non-NULL swindow widget.</li> <li>If the <b>actions</b> parameter is passed with a non-NULL value, the characters in the array will be injected into the widget.</li>
</ul>
<dl> 
 
<dd>To activate the widget interactively pass in a <i>NULL</i> pointer for <b>actions</b>.</dd>
<dd>If the character entered into this widget is <i>RETURN</i> or <i>TAB</i> then this function will return 1. It will also set the widget data <i>exitType</i> to <i>vNORMAL</i>.</dd> 
 
<dd>If the character entered into this widget was <i>ESCAPE</i> then the widget will return a value of -1 and the widget data <i>exitType</i> will be set to <i>vESCAPE_HIT</i>.</dd></dl>
<dl> 
<dt><b>addCDKSwindow</b></dt> 
<dd>adds information to a scrolling window.</dd>
</dl> <ul> <li>The information is supplied by the <b>info</b> parameter. The information is immediately added to the scrolling window.</li> <li>The position of the new information is governed by the value of the parameter <b>insertPosition</b>. This parameter may be two values: <i>TOP</i> or <i>BOTTOM</i>.</li>
</ul> <dl> 
<dt><b>cleanCDKSwindow</b></dt> 
<dd>clears the information from the window.</dd> 
<dt><b>destroyCDKSwindow</b></dt> 
<dd>removes the widget from the screen and frees memory the object used.</dd> 
<dt><b>drawCDKSwindow</b></dt> 
<dd>draws the swindow widget on the screen.</dd>
<dd>If the <b>box</b> parameter is true, the widget is drawn with a box.</dd></dl>
<dl> 
<dt><b>dumpCDKSwindow</b></dt> 
<dd>saves the contents of the scrolling window into the file specified by the <b>filename</b> parameter. It returns -1 on failure, and the number of lines saved if the dump was successful.</dd> 
<dt><b>eraseCDKSwindow</b></dt> 
<dd>removes the widget from the screen. This does <i>NOT</i> destroy the widget.</dd> 
<dt><b>execCDKSwindow</b></dt> 
<dd>allows the user to execute a shell command and have the output of the shell command direct itself to the scrolling window.</dd>
</dl> <ul> <li>The <b>command</b> parameter is the command to execute.</li> <li>The <b>insertPosition</b> parameter tells where the output will be inserted within the scrolling window.</li>
</ul> <dl> 
<dt><b>getCDKSwindowBox</b></dt> 
<dd>returns true if the widget will be drawn with a box around it.</dd> 
<dt><b>getCDKSwindowContents</b></dt> 
<dd>returns the contents of the scrolling window.</dd>
<dd>The parameter <b>lines</b> will be set to the number of lines returned.</dd></dl>
<dl> 
<dt><b>injectCDKSwindow</b></dt> 
<dd>injects a single character into the widget.</dd>
</dl> <ul> <li>The parameter <b>swindow</b> is a pointer to a non-NULL swindow widget.</li> <li>The parameter <b>character</b> is the character to inject into the widget.</li>
</ul> <dl> 
 
<dd>The return value and side-effect (setting the widget data <i>exitType</i>) depend upon the injected character:</dd>
</dl> <dl> 
<dt><i>RETURN</i> or <i>TAB</i></dt> 
<dd>the function returns 1. The widget data <i>exitType</i> is set to <i>vNORMAL</i>.</dd> 
<dt><i>ESCAPE</i></dt> 
<dd>the function returns -1. The widget data <i>exitType</i> is set to <i>vESCAPE_HIT</i>.</dd> 
<dt>Otherwise</dt> 
<dd>unless modified by preprocessing, postprocessing or key bindings, the function returns -1. The widget data <i>exitType</i> is set to <i>vEARLY_EXIT</i>.</dd>
</dl> <dl> 
<dt><b>jumpToLineCDKSwindow</b></dt> 
<dd>moves the scrolling window to the given line.</dd>
<dd>The parameter <b>line</b> may be an integer or one of the two predefined values <i>TOP</i> and <i>BOTTOM</i>.</dd></dl>
<dl> 
<dt><b>loadCDKSwindowInformation</b></dt> 
<dd>allows the user to load the contents of a file into the scrolling window. This function is interactive, and will ask for a filename.</dd> 
<dt><b>moveCDKSwindow</b></dt> 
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
 
<dd>Do not use the values <i>TOP</i>, <i>BOTTOM</i>, <i>LEFT</i>, <i>RIGHT</i>, or <i>CENTER</i> when <b>relative</b> = <i>TRUE</i> (weird things may happen).</dd></dl>
<dl> 
<dt>•</dt> 
<dd>The final parameter <b>refresh</b> is a boolean value which states whether the widget will get refreshed after the move.</dd>
</dl> <dl> 
<dt><b>newCDKSwindow</b></dt> 
<dd>creates a swindow widget and returns a pointer to it. Parameters:</dd>
</dl> <dl> 
<dt><b>screen</b></dt> 
<dd>is the screen you wish this widget to be placed in.</dd> 
<dt><b>xpos</b></dt> 
<dd>controls the placement of the object along the horizontal axis. It may be an integer or one of the pre-defined values <i>LEFT</i>, <i>RIGHT</i>, and <i>CENTER</i>.</dd> 
<dt><b>ypos</b></dt> 
<dd>controls the placement of the object along the vertical axis. It may be an integer or one of the pre-defined values <i>TOP</i>, <i>BOTTOM</i>, and <i>CENTER</i>.</dd> 
<dt><b>height</b> and</dt> 
 
<dt><b>width</b></dt> 
<dd>control the height and width of the widget. If you provide a value of zero for either of the height or the width, the widget will be created with the full width and height of the screen. If you provide a negative value, the widget will be created the full height or width minus the value provided.</dd> 
<dt><b>title</b></dt> 
<dd>is the string to display at the top of the widget. The title can be more than one line; just provide a carriage return character at the line break.</dd> 
<dt><b>saveLines</b></dt> 
<dd>is the number of lines to save before throwing information away.</dd> 
<dt><b>box</b></dt> 
<dd>is true if the widget should be drawn with a box around it.</dd> 
<dt>The <b>shadow</b></dt> 
<dd>turns the shadow on or off around this widget.</dd>
<dd>If the widget could not be created then a <i>NULL</i> pointer is returned.</dd></dl>
<dl> 
<dt><b>positionCDKSwindow</b></dt> 
<dd>allows the user to move the widget around the screen via the cursor/keypad keys. See <b>cdk_position (3)</b> for key bindings.</dd> 
<dt><b>saveCDKSwindowInformation</b></dt> 
<dd>allows the user to save the contents of the scrolling window into a file. This function is interactive, and will ask for a filename.</dd> 
<dt><b>setCDKSwindow</b></dt> 
<dd>lets the programmer modify certain elements of an existing swindow widget.</dd>
</dl> <ul> <li>The parameter <b>info</b> is a <i>char **</i> of the information to set in the scrolling window; <b>lines</b> is the number of lines being added.</li> <li>The other parameter names correspond to the same parameter names listed in the <b>newCDKSwindow</b> function.</li>
</ul> <dl> 
<dt><b>setCDKSwindowBackgroundAttrib</b></dt> 
<dd>sets the background attribute of the widget.</dd>
<dd>The parameter <b>attribute</b> is a curses attribute, e.g., A_BOLD.</dd></dl>
<dl> 
<dt><b>setCDKSwindowBackgroundColor</b></dt> 
<dd>sets the background color of the widget.</dd>
<dd>The parameter <b>color</b> is in the format of the Cdk format strings.</dd> 
 
<dd>See <b>cdk_display (3)</b>.</dd></dl>
<dl> 
<dt><b>setCDKSwindowBox</b></dt> 
<dd>sets whether the widget will be drawn with a box around it.</dd> 
<dt><b>setCDKSwindowBoxAttribute</b></dt> 
<dd>sets the attribute of the box.</dd> 
<dt><b>setCDKSwindowContents</b></dt> 
<dd>lets the programmer modify certain elements of an existing swindow widget.</dd>
</dl> <ul> <li>The parameter <b>info</b> is a <i>char **</i> of the information to set in the scrolling window.</li> <li><b>lines</b> is the number of lines being added.</li>
</ul> <dl> 
<dt><b>setCDKSwindowHorizontalChar</b></dt> 
<dd>sets the horizontal drawing character for the box to the given character.</dd> 
<dt><b>setCDKSwindowLLChar</b></dt> 
<dd>sets the lower left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKSwindowLRChar</b></dt> 
<dd>sets the lower right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKSwindowPostProcess</b></dt> 
<dd>allows the user to have the widget call a function after the key has been applied to the widget.</dd>
</dl> <ul> <li>The parameter <b>function</b> is the callback function.</li> <li>The parameter <b>data</b> points to data passed to the callback function.</li>
</ul> <dl> 
 
<dd>To learn more about post-processing see <b><a href="/docs/linux/man/3-cdk_process/">cdk_process</a></b>(3).</dd>
</dl>
<dl> 
<dt><b>setCDKSwindowPreProcess</b></dt> 
<dd>allows the user to have the widget call a function after a key is hit and before the key is applied to the widget.</dd>
</dl> <ul> <li>The parameter <b>function</b> is the callback function.</li> <li>The parameter <b>data</b> points to data passed to the callback function.</li>
</ul> <dl> 
 
<dd>To learn more about pre-processing see <b><a href="/docs/linux/man/3-cdk_process/">cdk_process</a></b>(3).</dd>
</dl>
<dl> 
<dt><b>setCDKSwindowULChar</b></dt> 
<dd>sets the upper left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKSwindowURChar</b></dt> 
<dd>sets the upper right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKSwindowVerticalChar</b></dt> 
<dd>sets the vertical drawing character for the box to the given character.</dd> 
<dt><b>trimCDKSwindow</b></dt> 
<dd>removes information from a scrolling window.</dd>
<dd>The parameters <b>start</b> and <b>end</b> state where to start cutting from and where to stop.</dd> 
 
<dd>The first element in the scrolling window starts at index 0.</dd></dl> <h2>KEY BINDINGS</h2>
<p>When the widget is activated there are several default key bindings which will help the user enter or manipulate the information quickly. The following table outlines the keys and their actions for this widget.</p>

<table style="border-style: solid;"> <tr style="border-bottom-style: double;"> <td><b>Key</b></td> <td>Action</td> </tr> <tr> <td>Left Arrow</td> <td>Scrolls the window left one column.</td> </tr> <tr> <td>Right Arrow</td> <td>Scrolls the window right one column.</td> </tr> <tr> <td>Up Arrow</td> <td>Scrolls the window up one row.</td> </tr> <tr style="border-bottom-style: solid;"> <td>Down Arrow</td> <td>Scrolls the window down one row.</td> </tr> <tr> <td>Prev Page</td> </tr> <tr> <td>Ctrl-B</td> </tr> <tr> <td>b</td> </tr> <tr style="border-bottom-style: solid;"> <td>B</td> <td>Scroll the window backward one page.</td> </tr> <tr> <td>Next Page</td> </tr> <tr> <td>Ctrl-F</td> </tr> <tr> <td>Space</td> </tr> <tr> <td>f</td> </tr> <tr style="border-bottom-style: solid;"> <td>F</td> <td>Scroll the window forward one page.</td> </tr> <tr> <td>Home</td> </tr> <tr style="border-bottom-style: solid;"> <td>|</td> <td>Scroll the list to the left margin.</td> </tr> <tr> <td>End</td> </tr> <tr style="border-bottom-style: solid;"> <td>$</td> <td>Scroll the list to the right margin.</td> </tr> <tr> <td>1</td> </tr> <tr> <td>&lt;</td> </tr> <tr> <td>g</td> <td>Move to the top of the scrolling window.</td> </tr> <tr> <td>&gt;</td> </tr> <tr style="border-bottom-style: solid;"> <td>G</td> <td>Move to the bottom of the scrolling window.</td> </tr> <tr> <td>l</td> </tr> <tr style="border-bottom-style: solid;"> <td>L</td> <td>Load a file into the scrolling window.</td> </tr> <tr> <td>s</td> </tr> <tr style="border-bottom-style: solid;"> <td>S</td> <td>Save the contents of the scrolling window into a file.</td> </tr> <tr> <td>Return</td> <td>Set the widget's <i>exitType</i> to <i>vNORMAL</i>, exit the widget and return 1.</td> </tr> <tr> <td>Tab</td> <td>Set the widget's <i>exitType</i> to <i>vNORMAL</i>, exit the widget and return 1.</td> </tr> <tr> <td>Escape</td> <td>Set the widget's <i>exitType</i> to <i>vESCAPE_HIT</i>, exit the widget and return -1.</td> </tr> <tr style="border-bottom-style: double;"> <td>Ctrl-L</td> <td>Refreshes the screen.</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cdk/">cdk</a></b>(3), <b><a href="/docs/linux/man/3-cdk_binding/">cdk_binding</a></b>(3), <b><a href="/docs/linux/man/3-cdk_display/">cdk_display</a></b>(3), <b><a href="/docs/linux/man/3-cdk_position/">cdk_position</a></b>(3), <b><a href="/docs/linux/man/3-cdk_screen/">cdk_screen</a></b>(3)</p>

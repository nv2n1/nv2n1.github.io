---
title: "setCDKEntryBackgroundAttrib(3)"
name: "setcdkentrybackgroundattrib"
section: "3"
letter: "s"
url: "/docs/linux/man/3-setcdkentrybackgroundattrib/"
description: "cdk_entry – Cdk text-entry widget."
---

<p>cdk_entry – <i>Cdk</i> text-entry widget.</p> <h2>SYNOPSIS</h2>
<p>cc [ flag ... ] file ... -lcdk [ library ... ]</p><pre><code>#include &lt;cdk.h&gt;</code></pre><dl> 
<dt><b>char *activateCDKEntry (</b></dt> 
<dd> <pre><b>CDKENTRY *</b><i>entry</i><b>,</b>
<b>chtype *</b><i>actions</i><b>);</b></pre> </dd> 
<dt><b>void cleanCDKEntry (</b></dt> 
<dd> <pre><b>CDKENTRY *</b><i>entry</i><b>);</b></pre> </dd> 
<dt><b>void destroyCDKEntry (</b></dt> 
<dd> <pre><b>CDKENTRY *</b><i>entry</i><b>);</b></pre> </dd> 
<dt><b>void drawCDKEntry (</b></dt> 
<dd> <pre><b>CDKENTRY *</b><i>entry</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void eraseCDKEntry (</b></dt> 
<dd> <pre><b>CDKENTRY *</b><i>entry</i><b>);</b></pre> </dd> 
<dt><b>boolean getCDKEntryBox (</b></dt> 
<dd> <pre><b>CDKENTRY *</b><i>entry</i><b>);</b></pre> </dd> 
<dt><b>chtype getCDKEntryFillerChar (</b></dt> 
<dd> <pre><b>CDKENTRY *</b><i>entry</i><b>);</b></pre> </dd> 
<dt><b>chtype getCDKEntryHiddenChar (</b></dt> 
<dd> <pre><b>CDKENTRY *</b><i>entry</i><b>);</b></pre> </dd> 
<dt><b>int getCDKEntryMax (</b></dt> 
<dd> <pre><b>CDKENTRY *</b><i>entry</i><b>);</b></pre> </dd> 
<dt><b>int getCDKEntryMin (</b></dt> 
<dd> <pre><b>CDKENTRY *</b><i>entry</i><b>);</b></pre> </dd> 
<dt><b>char *getCDKEntryValue (</b></dt> 
<dd> <pre><b>CDKENTRY *</b><i>entry</i><b>);</b></pre> </dd> 
<dt><b>int injectCDKEntry (</b></dt> 
<dd> <pre><b>CDKENTRY *</b><i>entry</i><b>,</b>
<b>chtype </b><i>input</i><b>);</b></pre> </dd> 
<dt><b>void moveCDKEntry (</b></dt> 
<dd> <pre><b>CDKENTRY *</b><i>entry</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>boolean </b><i>relative</i><b>,</b>
<b>boolean </b><i>refresh</i><b>);</b></pre> </dd> 
<dt><b>CDKENTRY *newCDKEntry (</b></dt> 
<dd> <pre><b>CDKSCREEN *</b><i>cdkscreen</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>const char *</b><i>title</i><b>,</b>
<b>const char *</b><i>label</i><b>,</b>
<b>chtype </b><i>fieldAttribute</i><b>,</b>
<b>chtype </b><i>fillerCharacter</i><b>,</b>
<b>EDisplayType </b><i>displayType</i><b>,</b>
<b>int </b><i>fieldWidth</i><b>,</b>
<b>int </b><i>minimumLength</i><b>,</b>
<b>int </b><i>maximumLength</i><b>,</b>
<b>boolean </b><i>box</i><b>,</b>
<b>boolean </b><i>shadow</i><b>);</b></pre> </dd> 
<dt><b>void positionCDKEntry (</b></dt> 
<dd> <pre><b>CDKENTRY *</b><i>entry</i><b>);</b></pre> </dd> 
<dt><b>void setCDKEntry (</b></dt> 
<dd> <pre><b>CDKENTRY *</b><i>entry</i><b>,</b>
<b>const char *</b><i>value</i><b>,</b>
<b>int </b><i>minimumLength</i><b>,</b>
<b>int </b><i>maximumLength</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void setCDKEntryBackgroundAttrib (</b></dt> 
<dd> <pre><b>CDKENTRY *</b><i>entry</i><b>,</b>
<b>chtype </b><i>attribute</i><b>);</b></pre> </dd> 
<dt><b>void setCDKEntryBackgroundColor (</b></dt> 
<dd> <pre><b>CDKENTRY *</b><i>entry</i><b>,</b>
<b>const char * </b><i>color</i><b>);</b></pre> </dd> 
<dt><b>void setCDKEntryBox (</b></dt> 
<dd> <pre><b>CDKENTRY *</b><i>entry</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void setCDKEntryBoxAttribute (</b></dt> 
<dd> <pre><b>CDKENTRY *</b><i>entry</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKEntryCB (</b></dt> 
<dd> <pre><b>CDKENTRY *</b><i>entry</i><b>,</b>
<b>ENTRYCB </b><i>callBackFunction</i><b>);</b></pre> </dd> 
<dt><b>void setCDKEntryFillerChar (</b></dt> 
<dd> <pre><b>CDKENTRY *</b><i>entry</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKEntryHiddenChar (</b></dt> 
<dd> <pre><b>CDKENTRY *</b><i>entry</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKEntryHighlight (</b></dt> 
<dd> <pre><b>CDKENTRY *</b><i>entry</i><b>,</b>
<b>chtype </b><i>highlight</i><b>,</b>
<b>boolean </b><i>cursor</i><b>);</b></pre> </dd> 
<dt><b>void setCDKEntryHorizontalChar (</b></dt> 
<dd> <pre><b>CDKENTRY *</b><i>entry</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKEntryLLChar (</b></dt> 
<dd> <pre><b>CDKENTRY *</b><i>entry</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKEntryLRChar (</b></dt> 
<dd> <pre><b>CDKENTRY *</b><i>entry</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKEntryMax (</b></dt> 
<dd> <pre><b>CDKENTRY *</b><i>entry</i><b>,</b>
<b>int </b><i>maximum</i><b>);</b></pre> </dd> 
<dt><b>void setCDKEntryMin (</b></dt> 
<dd> <pre><b>CDKENTRY *</b><i>entry</i><b>,</b>
<b>int </b><i>minimum</i><b>);</b></pre> </dd> 
<dt><b>void setCDKEntryPostProcess (</b></dt> 
<dd> <pre><b>CDKENTRY *</b><i>entry</i><b>,</b>
<b>PROCESSFN </b><i>callback</i><b>,</b>
<b>void * </b><i>data</i><b>);</b></pre> </dd> 
<dt><b>void setCDKEntryPreProcess (</b></dt> 
<dd> <pre><b>CDKENTRY *</b><i>entry</i><b>,</b>
<b>PROCESSFN </b><i>callback</i><b>,</b>
<b>void * </b><i>data</i><b>);</b></pre> </dd> 
<dt><b>void setCDKEntryULChar (</b></dt> 
<dd> <pre><b>CDKENTRY *</b><i>entry</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKEntryURChar (</b></dt> 
<dd> <pre><b>CDKENTRY *</b><i>entry</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKEntryValue (</b></dt> 
<dd> <pre><b>CDKENTRY *</b><i>entry</i><b>,</b>
<b>const char *</b><i>value</i><b>);</b></pre> </dd> 
<dt><b>void setCDKEntryVerticalChar (</b></dt> 
<dd> <pre><b>CDKENTRY *</b><i>entry</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The Cdk entry widget creates a text-entry box with a label and an entry field. The following functions create or manipulate the Cdk entry box widget.</p> <h2>AVAILABLE FUNCTIONS</h2>
<dl> 
<dt><b>activateCDKEntry</b></dt> 
<dd>activates the entry widget and lets the user interact with the widget.</dd>
</dl> <ul> <li>The parameter <b>entry</b> is a pointer to a non-NULL entry widget.</li> <li>If the <b>actions</b> parameter is passed with a non-NULL value, the characters in the array will be injected into the widget.</li>
</ul>
<dl> 
 
<dd>To activate the widget interactively pass in a <i>NULL</i> pointer for <b>actions</b>.</dd>
<dd>If the character entered into this widget is <i>RETURN</i> or <i>TAB</i> then this function will return a <i>char *</i> representing the information typed into the widget and the widget data <i>exitType</i> will be set to <i>vNORMAL</i>.</dd> 
 
<dd>If the character entered was <i>ESCAPE</i> then the function will return <i>NULL</i> pointer and the widget data <i>exitType</i> is set to <i>vESCAPE_HIT</i>.</dd></dl>
<dl> 
<dt><b>cleanCDKEntry</b></dt> 
<dd>clears the information from the field.</dd> 
<dt><b>destroyCDKEntry</b></dt> 
<dd>removes the widget from the screen and frees memory the object used.</dd> 
<dt><b>drawCDKEntry</b></dt> 
<dd>draws the entry widget on the screen.</dd>
<dd>If the <b>box</b> parameter is true, the widget is drawn with a box.</dd></dl>
<dl> 
<dt><b>eraseCDKEntry</b></dt> 
<dd>removes the widget from the screen. This does <i>NOT</i> destroy the widget.</dd> 
<dt><b>getCDKEntryBox</b></dt> 
<dd>returns true if the widget will be drawn with a box around it.</dd> 
<dt><b>getCDKEntryFillerChar</b></dt> 
<dd>returns the character being used to draw unused space in the widget.</dd> 
<dt><b>getCDKEntryHiddenChar</b></dt> 
<dd>returns the character being used to draw the hidden character type.</dd> 
<dt><b>getCDKEntryMax</b></dt> 
<dd>returns the maximum length of a string the widget will allow.</dd> 
<dt><b>getCDKEntryMin</b></dt> 
<dd>returns the minimum length of a string the widget will allow.</dd> 
<dt><b>getCDKEntryValue</b></dt> 
<dd>returns the current value of the widget.</dd> 
<dt><b>injectCDKEntry</b></dt> 
<dd>injects a single character into the widget.</dd>
</dl> <ul> <li>The parameter <b>entry</b> is a pointer to a non-NULL entry widget.</li> <li>The parameter <b>character</b> is the character to inject into the widget.</li>
</ul> <dl> 
 
<dd>The return value and side-effect (setting the widget data <i>exitType</i>) depend upon the injected character:</dd>
</dl> <dl> 
<dt><i>RETURN</i> or <i>TAB</i></dt> 
<dd>the function returns a <i>char *</i> representing the information typed into the widget. The widget data <i>exitType</i> is set to <i>vNORMAL</i>.</dd> 
<dt><i>ESCAPE</i></dt> 
<dd>the function returns a <i>NULL</i> pointer. The widget data <i>exitType</i> is set to <i>vESCAPE_HIT</i>.</dd> 
<dt>Otherwise</dt> 
<dd>unless modified by preprocessing, postprocessing or key bindings, the function returns a <i>NULL</i> pointer. The widget data <i>exitType</i> is set to <i>vEARLY_EXIT</i>.</dd>
</dl> <dl> 
<dt><b>moveCDKEntry</b></dt> 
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
<dt><b>newCDKEntry</b></dt> 
<dd>creates a pointer to an entry widget. Parameters:</dd>
</dl> <ul> <li>The <b>screen</b> parameter is the screen you wish this widget to be placed in.</li> <li><b>xpos</b> controls the placement of the object along the horizontal axis. It may be an integer or one of the pre-defined values <i>LEFT</i>, <i>RIGHT</i>, and <i>CENTER</i>.</li> <li><b>ypos</b> controls the placement of the object along the vertical axis. It may be an integer or one of the pre-defined values <i>TOP</i>, <i>BOTTOM</i>, and <i>CENTER</i>.</li> <li><b>title</b> is the string which will be displayed at the top of the widget. The title can be more than one line; just provide a carriage return character at the line break.</li> <li><b>label</b> is the string which will be displayed in the label of the entry field.</li> <li><b>fieldAttribute</b> is the attribute of the characters which are typed in.</li> <li><b>filler</b> is the character which is to be displayed in an empty space in the entry field.</li> <li><b>displayType</b> tells how the entry field will behave when a character is entered into the field. See <b>cdk_display (3)</b> for valid values for this field.</li> <li><b>fieldWidth</b> denotes the width of the field:</li>
</ul> <ul> <li>If a value of zero is provided, the field will be made as wide as possible on the screen.</li> <li>If a negative value is given, then the field width will be the maximum width minus the value provided.</li>
</ul> <ul> <li><b>minimumLength</b> controls the number of characters which must be entered before the user can exit the entry field.</li> <li><b>maximumLength</b> sets the maximum number of characters that can be entered.</li> <li><b>box</b> is true if the widget should be drawn with a box around it.</li> <li><b>shadow</b> turns the shadow on around this widget.</li>
</ul> <dl> 
 
<dd>If the widget could not be created then a <i>NULL</i> pointer is returned.</dd>
</dl>
<dl> 
<dt><b>positionCDKEntry</b></dt> 
<dd>allows the user to move the widget around the screen via the cursor/keypad keys. The following key bindings can be used to move the widget around the screen. See <b>cdk_position (3)</b> for key bindings.</dd> 
<dt><b>setCDKEntry</b></dt> 
<dd>lets the programmer modify certain elements of an existing entry widget.</dd>
</dl> <ul> <li>The <b>value</b> parameter sets the value of the contents of the entry field.</li> <li>The other parameter names correspond to the same parameter names listed in the <b>newCDKEntry</b> function.</li>
</ul> <dl> 
<dt><b>setCDKEntryBackgroundAttrib</b></dt> 
<dd>sets the background attribute of the widget.</dd>
<dd>The parameter <b>attribute</b> is a curses attribute, e.g., A_BOLD.</dd></dl>
<dl> 
<dt><b>setCDKEntryBackgroundColor</b></dt> 
<dd>sets the background color of the widget.</dd>
<dd>The parameter <b>color</b> is in the format of the Cdk format strings. See <b>cdk_display (3)</b>.</dd></dl>
<dl> 
<dt><b>setCDKEntryBox</b></dt> 
<dd>sets whether the widget will be drawn with a box around it.</dd> 
<dt><b>setCDKEntryBoxAttribute</b></dt> 
<dd>function sets the attribute of the box.</dd> 
<dt><b>setCDKEntryCB</b></dt> 
<dd>allows the programmer to set a different widget input handler.</dd>
<dd>The parameter <b>callbackFunction</b> is of type <i>ENTRYCB</i>.</dd> 
 
<dd>The default function is <i>CDKEntryCallBack</i>.</dd></dl>
<dl> 
<dt><b>setCDKEntryFillerChar</b></dt> 
<dd>sets the character to use when drawing unused space in the field.</dd> 
<dt><b>setCDKEntryHiddenChar</b></dt> 
<dd>sets the character to use when using a hidden character type.</dd> 
<dt><b>setCDKEntryHighlight</b></dt> 
<dd>sets the attribute of the entry field.</dd> 
<dt><b>setCDKEntryHorizontalChar</b></dt> 
<dd>sets the horizontal drawing character for the box to the given character.</dd> 
<dt><b>setCDKEntryLLChar</b></dt> 
<dd>sets the lower left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKEntryLRChar</b></dt> 
<dd>sets the lower right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKEntryMax</b></dt> 
<dd>sets the maximum length of the string that the widget will allow.</dd> 
<dt><b>setCDKEntryMin</b></dt> 
<dd>sets the minimum length of the string that the widget will allow.</dd> 
<dt><b>setCDKEntryPostProcess</b></dt> 
<dd>allows the user to have the widget call a function after the key has been applied to the widget.</dd>
</dl> <ul> <li>The parameter <b>function</b> is the callback function.</li> <li>The parameter <b>data</b> points to data passed to the callback function.</li>
</ul> <dl> 
 
<dd>To learn more about post-processing see <b><a href="/docs/linux/man/3-cdk_process/">cdk_process</a></b>(3).</dd>
</dl>
<dl> 
<dt><b>setCDKEntryPreProcess</b></dt> 
<dd>allows the user to have the widget call a function after a key is hit and before the key is applied to the widget.</dd>
</dl> <ul> <li>The parameter <b>function</b> is the callback function.</li> <li>The parameter <b>data</b> points to data passed to the callback function.</li>
</ul> <dl> 
 
<dd>To learn more about pre-processing see <b><a href="/docs/linux/man/3-cdk_process/">cdk_process</a></b>(3).</dd>
</dl>
<dl> 
<dt><b>setCDKEntryULChar</b></dt> 
<dd>sets the upper left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKEntryURChar</b></dt> 
<dd>sets the upper right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKEntryValue</b></dt> 
<dd>sets the current value of the widget.</dd> 
<dt><b>setCDKEntryVerticalChar</b></dt> 
<dd>sets the vertical drawing character for the box to the given character.</dd>
</dl> <h2>KEY BINDINGS</h2>
<p>When the widget is activated there are several default key bindings which will help the user enter or manipulate the information quickly. The following table outlines the keys and their actions for this widget.</p>

<table> <tr style="border-bottom-style: double;"> <td><b>Key</b></td> <td>Action</td> </tr> <tr> <td>Left Arrow</td> <td>Moves the cursor to the left.</td> </tr> <tr> <td>CTRL-B</td> <td>Moves the cursor to the left.</td> </tr> <tr> <td>Right Arrow</td> <td>Moves the cursor to the right.</td> </tr> <tr> <td>CTRL-F</td> <td>Moves the cursor to the right.</td> </tr> <tr> <td>Delete</td> <td>Deletes the character at the cursor.</td> </tr> <tr> <td>Backspace</td> <td>Deletes the character before cursor, moves cursor left.</td> </tr> <tr> <td>CTRL-V</td> <td>Pastes whatever is in the paste buffer, into the widget.</td> </tr> <tr> <td>CTRL-X</td> <td>Cuts the contents from the widget and saves a copy in the paste buffer.</td> </tr> <tr> <td>CTRL-Y</td> <td>Copies the contents of the widget into the paste buffer.</td> </tr> <tr> <td>CTRL-U</td> <td>Erases the contents of the widget.</td> </tr> <tr> <td>CTRL-A</td> <td>Moves the cursor to the beginning of the entry field.</td> </tr> <tr> <td>CTRL-E</td> <td>Moves the cursor to the end of the entry field.</td> </tr> <tr> <td>CTRL-T</td> <td>Transposes the character under the cursor with the character to the right.</td> </tr> <tr> <td>Return</td> <td>Exits the widget and returns a <i>char *</i> representing the information which was typed into the field. It also sets the widget data <i>exitType</i> to <i>vNORMAL</i>.</td> </tr> <tr> <td>Tab</td> <td>Exits the widget and returns a <i>char *</i> representing the information which was typed into the field. It also sets the widget data <i>exitType</i> to <i>vNORMAL</i>.</td> </tr> <tr> <td>Escape</td> <td>Exits the widget and returns a <i>NULL</i> pointer. It also sets the widget data <i>exitType</i> to <i>vESCAPE_HIT</i>.</td> </tr> <tr style="border-bottom-style: double;"> <td>Ctrl-L</td> <td>Refreshes the screen.</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cdk/">cdk</a></b>(3), <b><a href="/docs/linux/man/3-cdk_binding/">cdk_binding</a></b>(3), <b><a href="/docs/linux/man/3-cdk_display/">cdk_display</a></b>(3), <b><a href="/docs/linux/man/3-cdk_position/">cdk_position</a></b>(3), <b><a href="/docs/linux/man/3-cdk_process/">cdk_process</a></b>(3), <b><a href="/docs/linux/man/3-cdk_screen/">cdk_screen</a></b>(3)</p>

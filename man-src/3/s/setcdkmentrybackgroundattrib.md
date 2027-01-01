---
title: "setCDKMentryBackgroundAttrib(3)"
name: "setcdkmentrybackgroundattrib"
section: "3"
letter: "s"
url: "/docs/linux/man/3-setcdkmentrybackgroundattrib/"
description: "cdk_mentry – Cdk multiple line entry widget"
---

<p>cdk_mentry – <i>Cdk</i> multiple line entry widget</p> <h2>SYNOPSIS</h2>
<p>cc [ flag ... ] file ... -lcdk [ library ... ]</p><pre><code>#include &lt;cdk.h&gt;</code></pre><dl> 
<dt><b>char *activateCDKMentry (</b></dt> 
<dd> <pre><b>CDKMENTRY *</b><i>mentry</i><b>,</b>
<b>chtype *</b><i>actions</i><b>);</b></pre> </dd> 
<dt><b>void cleanCDKMentry (</b></dt> 
<dd> <pre><b>CDKMENTRY *</b><i>mentry</i><b>);</b></pre> </dd> 
<dt><b>void destroyCDKMentry (</b></dt> 
<dd> <pre><b>CDKMENTRY *</b><i>mentry</i><b>);</b></pre> </dd> 
<dt><b>void drawCDKMentry (</b></dt> 
<dd> <pre><b>CDKMENTRY *</b><i>mentry</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void drawCDKMentryField (</b></dt> 
<dd> <pre><b>CDKMENTRY *</b><i>mentry</i><b>);</b></pre> </dd> 
<dt><b>void eraseCDKMentry (</b></dt> 
<dd> <pre><b>CDKMENTRY *</b><i>mentry</i><b>);</b></pre> </dd> 
<dt><b>boolean getCDKMentryBox (</b></dt> 
<dd> <pre><b>CDKMENTRY *</b><i>mentry</i><b>);</b></pre> </dd> 
<dt><b>chtype getCDKMentryFillerChar (</b></dt> 
<dd> <pre><b>CDKMENTRY *</b><i>mentry</i><b>);</b></pre> </dd> 
<dt><b>chtype getCDKMentryHiddenChar (</b></dt> 
<dd> <pre><b>CDKMENTRY *</b><i>mentry</i><b>);</b></pre> </dd> 
<dt><b>int getCDKMentryMin (</b></dt> 
<dd> <pre><b>CDKMENTRY *</b><i>mentry</i><b>);</b></pre> </dd> 
<dt><b>char *getCDKMentryValue (</b></dt> 
<dd> <pre><b>CDKMENTRY *</b><i>mentry</i><b>);</b></pre> </dd> 
<dt><b>char *injectCDKMentry (</b></dt> 
<dd> <pre><b>CDKMENTRY *</b><i>mentry</i><b>,</b>
<b>chtype </b><i>input</i><b>);</b></pre> </dd> 
<dt><b>void moveCDKMentry (</b></dt> 
<dd> <pre><b>CDKMENTRY *</b><i>mentry</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>boolean </b><i>relative</i><b>,</b>
<b>boolean </b><i>refresh</i><b>);</b></pre> </dd> 
<dt><b>CDKMENTRY *newCDKMentry (</b></dt> 
<dd> <pre><b>CDKSCREEN *</b><i>cdkscreen</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>const char *</b><i>title</i><b>,</b>
<b>const char *</b><i>label</i><b>,</b>
<b>chtype </b><i>fieldAttribute</i><b>,</b>
<b>chtype </b><i>fillerCharacter</i><b>,</b>
<b>EDisplayType </b><i>displayType</i><b>,</b>
<b>int </b><i>fieldWidth</i><b>,</b>
<b>int </b><i>fieldRows</i><b>,</b>
<b>int </b><i>logicalRows</i><b>,</b>
<b>int </b><i>minimumLength</i><b>,</b>
<b>boolean </b><i>box</i><b>,</b>
<b>boolean </b><i>shadow</i><b>);</b></pre> </dd> 
<dt><b>void positionCDKMentry (</b></dt> 
<dd> <pre><b>CDKMENTRY *</b><i>mentry</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMentry (</b></dt> 
<dd> <pre><b>CDKMENTRY *</b><i>mentry</i><b>,</b>
<b>const char *</b><i>value</i><b>,</b>
<b>int </b><i>minimumLength</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMentryBackgroundAttrib (</b></dt> 
<dd> <pre><b>CDKMENTRY *</b><i>mentry</i><b>,</b>
<b>chtype </b><i>attribute</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMentryBackgroundColor (</b></dt> 
<dd> <pre><b>CDKMENTRY *</b><i>mentry</i><b>,</b>
<b>const char * </b><i>color</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMentryBox (</b></dt> 
<dd> <pre><b>CDKMENTRY *</b><i>mentry</i><b>,</b>
<b>boolean </b><i>boxWidget</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMentryBoxAttribute (</b></dt> 
<dd> <pre><b>CDKMENTRY *</b><i>mentry</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMentryCB (</b></dt> 
<dd> <pre><b>CDKMENTRY *</b><i>mentry</i><b>,</b>
<b>MENTRYCB </b><i>callBackFunction</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMentryFillerChar (</b></dt> 
<dd> <pre><b>CDKMENTRY *</b><i>mentry</i><b>,</b>
<b>chtype </b><i>filler</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMentryHiddenChar (</b></dt> 
<dd> <pre><b>CDKMENTRY *</b><i>mentry</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMentryHorizontalChar (</b></dt> 
<dd> <pre><b>CDKMENTRY *</b><i>mentry</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMentryLLChar (</b></dt> 
<dd> <pre><b>CDKMENTRY *</b><i>mentry</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMentryLRChar (</b></dt> 
<dd> <pre><b>CDKMENTRY *</b><i>mentry</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMentryMin (</b></dt> 
<dd> <pre><b>CDKMENTRY *</b><i>mentry</i><b>,</b>
<b>int </b><i>maximum</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMentryPostProcess (</b></dt> 
<dd> <pre><b>CDKMENTRY *</b><i>mentry</i><b>,</b>
<b>PROCESSFN </b><i>callback</i><b>,</b>
<b>void * </b><i>data</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMentryPreProcess (</b></dt> 
<dd> <pre><b>CDKMENTRY *</b><i>mentry</i><b>,</b>
<b>PROCESSFN </b><i>callback</i><b>,</b>
<b>void * </b><i>data</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMentryULChar (</b></dt> 
<dd> <pre><b>CDKMENTRY *</b><i>mentry</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMentryURChar (</b></dt> 
<dd> <pre><b>CDKMENTRY *</b><i>mentry</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMentryValue (</b></dt> 
<dd> <pre><b>CDKMENTRY *</b><i>mentry</i><b>,</b>
<b>const char *</b><i>value</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMentryVerticalChar (</b></dt> 
<dd> <pre><b>CDKMENTRY *</b><i>mentry</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The Cdk mentry widget creates a multiple line entry box with a label and an entry field. The following are functions which create or manipulate the Cdk mentry box widget.</p> <h2>AVAILABLE FUNCTIONS</h2>
<dl> 
<dt><b>activateCDKMentry</b></dt> 
<dd>activates the mentry widget and lets the user interact with the widget.</dd>
</dl> <ul> <li>The parameter <b>mentry</b> is a pointer to a non-NULL mentry widget.</li> <li>If the <b>actions</b> parameter is passed with a non-NULL value, the characters in the array will be injected into the widget.</li>
</ul>
<dl> 
 
<dd>To activate the widget interactively pass in a <i>NULL</i> pointer for <b>actions</b>.</dd>
<dd>If the character entered into this widget is <i>RETURN</i> or <i>TAB</i> then this function will return a <i>char *</i> representing the information typed into the widget and the widget data <i>exitType</i> will be set to <i>vNORMAL</i>.</dd> 
 
<dd>If the character entered was <i>ESCAPE</i> then the function will return <i>NULL</i> pointer and the widget data <i>exitType</i> is set to <i>vESCAPE_HIT</i>.</dd></dl>
<dl> 
<dt><b>cleanCDKMentry</b></dt> 
<dd>clears the information from the field.</dd> 
<dt><b>destroyCDKMentry</b></dt> 
<dd>removes the widget from the screen and frees memory the object used.</dd> 
<dt><b>drawCDKMentry</b></dt> 
<dd>draws the widget on the screen. If the <b>box</b> parameter is true, the widget is drawn with a box.</dd> 
<dt><b>drawCDKMentryField</b></dt> 
<dd>redraws the multiple line entry field.</dd> 
<dt><b>eraseCDKMentry</b></dt> 
<dd>removes the widget from the screen. This does <i>NOT</i> destroy the widget.</dd> 
<dt><b>getCDKMentryBox</b></dt> 
<dd>returns true if the widget will be drawn with a box around it.</dd> 
<dt><b>getCDKMentryFillerChar</b></dt> 
<dd>returns the character being used to draw unused space in the widget.</dd> 
<dt><b>getCDKMentryHiddenChar</b></dt> 
<dd>returns the character being used to draw hidden characters in the widget (obsolete).</dd> 
<dt><b>getCDKMentryMin</b></dt> 
<dd>returns the minimum length of a string the widget will allow.</dd> 
<dt><b>getCDKMentryValue</b></dt> 
<dd>returns the current value of the widget.</dd> 
<dt><b>injectCDKMentry</b></dt> 
<dd>injects a single character into the widget.</dd>
</dl> <ul> <li>The parameter <b>mentry</b> is a pointer to a non-NULL mentry.</li> <li>The parameter <b>character</b> is the character to inject into the widget.</li>
</ul>
<dl> 
 
<dd>The return value and side-effect (setting the widget data <i>exitType</i>) depend upon the injected character:</dd>
</dl> <dl> 
<dt><i>RETURN</i> or <i>TAB</i></dt> 
<dd>the function returns a <i>char *</i> representing the information typed into the widget. The widget data <i>exitType</i> is set to <i>vNORMAL</i>.</dd> 
<dt><i>ESCAPE</i></dt> 
<dd>the function returns a <i>NULL</i> pointer. The widget data <i>exitType</i> is set to <i>vESCAPE_HIT</i>.</dd> 
<dt>Otherwise</dt> 
<dd>unless modified by preprocessing, postprocessing or key bindings, the function returns a <i>NULL</i> pointer.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The widget data <i>exitType</i> is set to <i>vEARLY_EXIT</i>.</dd>
</dl> <dl> 
<dt><b>moveCDKMentry</b></dt> 
<dd>moves the given widget to the given position.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The parameters <b>xpos</b> and <b>ypos</b> are the new position of the widget.</dd>
<dd>The parameter <b>xpos</b> may be an integer or one of the pre-defined values <i>TOP</i>, <i>BOTTOM</i>, and <i>CENTER</i>.</dd> 
 
<dd>The parameter <b>ypos</b> may be an integer or one of the pre-defined values <i>LEFT</i>, <i>RIGHT</i>, and <i>CENTER</i>.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>The parameter <b>relative</b> states whether the <b>xpos</b>/<b>ypos</b> pair is a relative move or an absolute move.</dd>
<dd>For example, if <b>xpos</b> = 1 and <b>ypos</b> = 2 and <b>relative</b> = <b>TRUE</b>, then the widget would move one row down and two columns right.</dd> 
 
<dd>If the value of <b>relative</b> was <b>FALSE</b>, then the widget would move to the position (1,2).</dd> 
 
<dd>Do not use the values <i>TOP</i>, <i>BOTTOM</i>, <i>LEFT</i>, <i>RIGHT</i>, or <i>CENTER</i> when <b>relative</b> = <i>TRUE</i>. (weird things may happen).</dd></dl>
<dl> 
<dt>•</dt> 
<dd>The final parameter <b>refresh</b> is a boolean value which states whether the widget will get refreshed after the move.</dd>
</dl> <dl> 
<dt><b>newCDKMentry</b></dt> 
<dd>creates a mentry widget and returns a pointer to it. Parameters:</dd>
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
<dd>is the string which will be displayed in the label of the mentry field.</dd> 
<dt><b>fieldAttribute</b></dt> 
<dd>is the attribute of the characters to be displayed when they are typed in.</dd> 
<dt><b>filler</b></dt> 
<dd>is the character which is to display in an empty space in the mentry field.</dd> 
<dt><b>displayType</b></dt> 
<dd>tells how the mentry field will behave when a character is entered into the field. The following table outlines valid values for this field and what they mean:</dd>
</dl>

<table> <tr style="border-bottom-style: double;"> <td><b>Display_Type</b></td> <td>Meaning</td> </tr> <tr> <td>vCHAR</td> <td>Only accepts alphabetic characters.</td> </tr> <tr> <td>vLCHAR</td> <td>Only accepts alphabetic characters. Maps the character to lower case when a character has been accepted.</td> </tr> <tr> <td>vUCHAR</td> <td>Only accepts alphabetic characters. Maps the character to upper case when a character has been accepted.</td> </tr> <tr> <td>vHCHAR</td> <td>Only accepts alphabetic characters. Displays a <i>.</i> when a character has been accepted.</td> </tr> <tr> <td>vUHCHAR</td> <td>Only accepts alphabetic characters. Displays a <i>.</i> and maps the character to upper case when a character has been accepted.</td> </tr> <tr> <td>vLHCHAR</td> <td>Only accepts alphabetic characters. Displays a <i>.</i> and maps the character to lower case when a character has been accepted.</td> </tr> <tr> <td>vINT</td> <td>Only accepts numeric characters.</td> </tr> <tr> <td>vHINT</td> <td>Only accepts numeric characters. Displays a <i>.</i> when a character has been accepted.</td> </tr> <tr> <td>vMIXED</td> <td>Accepts any character types.</td> </tr> <tr> <td>vLMIXED</td> <td>Accepts any character types. Maps the character to lower case when an alphabetic character has been accepted.</td> </tr> <tr> <td>vUMIXED</td> <td>Accepts any character types. Maps the character to upper case when an alphabetic character has been accepted.</td> </tr> <tr> <td>vHMIXED</td> <td>Accepts any character types. Displays a <i>.</i> when a character has been accepted.</td> </tr> <tr> <td>vLHMIXED</td> <td>Accepts any character types. Displays a <i>.</i> and maps the character to lower case when a character has been accepted.</td> </tr> <tr> <td>vUHMIXED</td> <td>Accepts any character types. Displays a <i>.</i> and maps the character to upper case when a character has been accepted.</td> </tr> <tr style="border-bottom-style: double;"> <td>vVIEWONLY</td> <td>Uneditable field.</td> </tr>
</table>
<dl> 
<dt><b>fieldRows</b> and</dt> 
 
<dt><b>fieldWidth</b></dt> 
<dd>control the height and width of the field of the widget. If you provide a value of zero for either of the values, the field in the widget will be made as large as it can both in width and in height. If you provide a negative value, the field will be created the full height or width minus the value provided.</dd> 
<dt><b>logicalRows</b></dt> 
<dd>is the number of rows for the mentry field.</dd> 
<dt><b>minimumLength</b></dt> 
<dd>is the number of characters which must be entered before the use can exit the mentry field.</dd> 
<dt><b>callBackFunction</b></dt> 
<dd>allows the user to override the key processing element of the widget.</dd> 
<dt><b>box</b></dt> 
<dd>is true if widget should be drawn with a box around it.</dd> 
<dt><b>shadow</b></dt> 
<dd>turns the shadow on or off around this widget.</dd>
<dd>If the widget could not be created then a <i>NULL</i> pointer is returned.</dd></dl>
<dl> 
<dt><b>positionCDKMentry</b></dt> 
<dd>allows the user to move the widget around the screen via the cursor/keypad keys. See <b>cdk_position (3)</b> for key bindings.</dd> 
<dt><b>setCDKMentry</b></dt> 
<dd>lets the programmer modify certain elements of an existing entry widget. The parameter names correspond to the same parameter names listed in the <b>newCDKMentry</b> function.</dd> 
<dt><b>setCDKMentryBackgroundAttrib</b></dt> 
<dd>sets the background attribute of the widget. The parameter <b>attribute</b> is a curses attribute, e.g., A_BOLD.</dd> 
<dt><b>setCDKMentryBackgroundColor</b></dt> 
<dd>sets the background color of the widget. The parameter <b>color</b> is in the format of the Cdk format strings. See <b>cdk_display (3)</b>.</dd> 
<dt><b>setCDKMentryBox</b></dt> 
<dd>sets whether the widget will be drawn with a box around it.</dd> 
<dt><b>setCDKMentryBoxAttribute</b></dt> 
<dd>function sets the attribute of the box.</dd> 
<dt><b>setCDKMentryCB</b></dt> 
<dd>function allows the programmer to set a different widget input handler. The parameter <b>callbackFunction</b> is of type <i>MENTRYCB</i>. The default function is <i>CDKMentryCallBack</i>.</dd> 
<dt><b>setCDKMentryFillerChar</b></dt> 
<dd>sets the character to use when drawing unused space in the field.</dd> 
<dt><b>setCDKMentryHiddenChar</b></dt> 
<dd>sets the character to use when a hidden character type is used (obsolete).</dd> 
<dt><b>setCDKMentryHorizontalChar</b></dt> 
<dd>function sets the horizontal drawing character for the box to the given character.</dd> 
<dt><b>setCDKMentryLLChar</b></dt> 
<dd>function sets the lower left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKMentryLRChar</b></dt> 
<dd>function sets the lower right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKMentryMin</b></dt> 
<dd>sets the minimum length of the string that the widget will allow.</dd> 
<dt><b>setCDKMentryPostProcess</b></dt> 
<dd>allows the user to have the widget call a function after the key has been applied to the widget.</dd>
</dl> <ul> <li>The parameter <b>function</b> is the callback function.</li> <li>The parameter <b>data</b> points to data passed to the callback function.</li>
</ul> <dl> 
 
<dd>To learn more about post-processing see <b><a href="/docs/linux/man/3-cdk_process/">cdk_process</a></b>(3).</dd>
</dl>
<dl> 
<dt><b>setCDKMentryPreProcess</b></dt> 
<dd>allows the user to have the widget call a function after a key is hit and before the key is applied to the widget.</dd>
</dl> <ul> <li>The parameter <b>function</b> is the callback function.</li> <li>The parameter <b>data</b> points to data passed to the callback function.</li>
</ul> <dl> 
 
<dd>To learn more about pre-processing see <b><a href="/docs/linux/man/3-cdk_process/">cdk_process</a></b>(3).</dd>
</dl>
<dl> 
<dt><b>setCDKMentryULChar</b></dt> 
<dd>sets the upper left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKMentryURChar</b></dt> 
<dd>sets the upper right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKMentryValue</b></dt> 
<dd>sets the current value of the widget.</dd> 
<dt><b>setCDKMentryVerticalChar</b></dt> 
<dd>sets the vertical drawing character for the box to the given character.</dd>
</dl> <h2>KEY BINDINGS</h2>
<p>When the widget is activated there are several default key bindings which will help the user enter or manipulate the information quickly. The following table outlines the keys and their actions for this widget.</p>

<table style="border-style: solid;"> <tr style="border-bottom-style: double;"> <td><b>Key</b></td> <td>Action</td> </tr> <tr> <td>Left Arrow</td> <td>Moves the cursor to the left.</td> </tr> <tr> <td>CTRL-B</td> <td>Moves the cursor to the left.</td> </tr> <tr> <td>Right Arrow</td> <td>Moves the cursor to the right.</td> </tr> <tr> <td>CTRL-F</td> <td>Moves the cursor to the right.</td> </tr> <tr> <td>Up Arrow</td> <td>Moves the cursor one row down.</td> </tr> <tr> <td>Down Arrow</td> <td>Moves the cursor one row up.</td> </tr> <tr> <td>Delete</td> <td>Deletes the character at the cursor.</td> </tr> <tr> <td>Backspace</td> <td>Deletes the character before cursor, moves cursor left.</td> </tr> <tr> <td>CTRL-V</td> <td>Pastes whatever is in the paste buffer, into the widget.</td> </tr> <tr> <td>CTRL-X</td> <td>Cuts the contents from the widget and saves a copy in the paste buffer.</td> </tr> <tr> <td>CTRL-Y</td> <td>Copies the contents of the widget into the paste buffer.</td> </tr> <tr> <td>CTRL-U</td> <td>Erases the contents of the widget.</td> </tr> <tr> <td>CTRL-A</td> <td>Moves the cursor to the beginning of the entry field.</td> </tr> <tr> <td>CTRL-E</td> <td>Moves the cursor to the end of the entry field.</td> </tr> <tr> <td>CTRL-T</td> <td>Transposes the character under the cursor with the character to the right.</td> </tr> <tr> <td>Return</td> <td>Exits the widget and returns a <i>char *</i> representing the information which was typed into the field. It also sets the widget data <i>exitType</i> in the widget pointer to <i>vNORMAL</i>.</td> </tr> <tr> <td>Tab</td> <td>Exits the widget and returns a <i>char *</i> representing the information which was typed into the field. It also sets the widget data <i>exitType</i> in the widget pointer to <i>vNORMAL</i>.</td> </tr> <tr> <td>Escape</td> <td>Exits the widget and returns a <i>NULL</i> pointer. It also sets the widget data <i>exitType</i> to <i>vESCAPE_HIT</i>.</td> </tr> <tr> <td>Ctrl-L</td> <td>Refreshes the screen.</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cdk/">cdk</a></b>(3), <b><a href="/docs/linux/man/3-cdk_binding/">cdk_binding</a></b>(3), <b><a href="/docs/linux/man/3-cdk_display/">cdk_display</a></b>(3), <b><a href="/docs/linux/man/3-cdk_position/">cdk_position</a></b>(3), <b><a href="/docs/linux/man/3-cdk_screen/">cdk_screen</a></b>(3)</p>

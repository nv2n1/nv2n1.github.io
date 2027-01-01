---
title: "setCDKTemplateBackgroundAttrib(3)"
name: "setcdktemplatebackgroundattrib"
section: "3"
letter: "s"
url: "/docs/linux/man/3-setcdktemplatebackgroundattrib/"
description: "cdk_template – Cdk template widget"
---

<p>cdk_template – <i>Cdk</i> template widget</p> <h2>SYNOPSIS</h2>
<p>cc [ flag ... ] file ... -lcdk [ library ... ]</p><pre><code>#include &lt;cdk.h&gt;</code></pre><dl> 
<dt><b>char *activateCDKTemplate (</b></dt> 
<dd> <pre><b>CDKTEMPLATE *</b><i>template</i><b>,</b>
<b>chtype * </b><i>actions</i><b>);</b></pre> </dd> 
<dt><b>void cleanCDKTemplate (</b></dt> 
<dd> <pre><b>CDKTEMPLATE *</b><i>template</i><b>);</b></pre> </dd> 
<dt><b>void destroyCDKTemplate (</b></dt> 
<dd> <pre><b>CDKTEMPLATE *</b><i>template</i><b>);</b></pre> </dd> 
<dt><b>void drawCDKTemplate (</b></dt> 
<dd> <pre><b>CDKTEMPLATE *</b><i>template</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void eraseCDKTemplate (</b></dt> 
<dd> <pre><b>CDKTEMPLATE *</b><i>template</i><b>);</b></pre> </dd> 
<dt><b>boolean getCDKTemplateBox (</b></dt> 
<dd> <pre><b>CDKTEMPLATE *</b><i>template</i><b>);</b></pre> </dd> 
<dt><b>int getCDKTemplateMin (</b></dt> 
<dd> <pre><b>CDKTEMPLATE *</b><i>template</i><b>);</b></pre> </dd> 
<dt><b>char *getCDKTemplateValue (</b></dt> 
<dd> <pre><b>CDKTEMPLATE *</b><i>template</i><b>);</b></pre> </dd> 
<dt><b>char *injectCDKTemplate (</b></dt> 
<dd> <pre><b>CDKTEMPLATE *</b><i>template</i><b>,</b>
<b>chtype </b><i>input</i><b>);</b></pre> </dd> 
<dt><b>char *mixCDKTemplate (</b></dt> 
<dd> <pre><b>CDKTEMPLATE *</b><i>template</i><b>);</b></pre> </dd> 
<dt><b>void moveCDKTemplate (</b></dt> 
<dd> <pre><b>CDKTEMPLATE *</b><i>template</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>boolean </b><i>relative</i><b>,</b>
<b>boolean </b><i>refresh</i><b>);</b></pre> </dd> 
<dt><b>CDKTEMPLATE *newCDKTemplate (</b></dt> 
<dd> <pre><b>CDKSCREEN *</b><i>cdkscreen</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>const char *</b><i>title</i><b>,</b>
<b>const char *</b><i>label</i><b>,</b>
<b>const char *</b><i>plate</i><b>,</b>
<b>const char *</b><i>overlay</i><b>,</b>
<b>boolean </b><i>box</i><b>,</b>
<b>boolean </b><i>shadow</i><b>);</b></pre> </dd> 
<dt><b>void positionCDKTemplate (</b></dt> 
<dd> <pre><b>CDKTEMPLATE *</b><i>template</i><b>);</b></pre> </dd> 
<dt><b>void setCDKTemplate (</b></dt> 
<dd> <pre><b>CDKTEMPLATE *</b><i>template</i><b>,</b>
<b>const char *</b><i>value</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void setCDKTemplateBackgroundAttrib (</b></dt> 
<dd> <pre><b>CDKTEMPLATE *</b><i>template</i><b>,</b>
<b>chtype </b><i>attribute</i><b>);</b></pre> </dd> 
<dt><b>void setCDKTemplateBackgroundColor (</b></dt> 
<dd> <pre><b>CDKTEMPLATE *</b><i>template</i><b>,</b>
<b>const char * </b><i>color</i><b>);</b></pre> </dd> 
<dt><b>void setCDKTemplateBox (</b></dt> 
<dd> <pre><b>CDKTEMPLATE *</b><i>template</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void setCDKTemplateBoxAttribute (</b></dt> 
<dd> <pre><b>CDKTEMPLATE *</b><i>template</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKTemplateCB (</b></dt> 
<dd> <pre><b>CDKTEMPLATE *</b><i>template</i><b>,</b>
<b>TEMPLATECB </b><i>callbackFunction</i><b>);</b></pre> </dd> 
<dt><b>void setCDKTemplateHorizontalChar (</b></dt> 
<dd> <pre><b>CDKTEMPLATE *</b><i>template</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKTemplateLLChar (</b></dt> 
<dd> <pre><b>CDKTEMPLATE *</b><i>template</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKTemplateLRChar (</b></dt> 
<dd> <pre><b>CDKTEMPLATE *</b><i>template</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKTemplateMin (</b></dt> 
<dd> <pre><b>CDKTEMPLATE *</b><i>template</i><b>,</b>
<b>int </b><i>minimum</i><b>);</b></pre> </dd> 
<dt><b>void setCDKTemplatePostProcess (</b></dt> 
<dd> <pre><b>CDKTEMPLATE *</b><i>template</i><b>,</b>
<b>PROCESSFN </b><i>callback</i><b>,</b>
<b>void * </b><i>data</i><b>);</b></pre> </dd> 
<dt><b>void setCDKTemplatePreProcess (</b></dt> 
<dd> <pre><b>CDKTEMPLATE *</b><i>template</i><b>,</b>
<b>PROCESSFN </b><i>callback</i><b>,</b>
<b>void * </b><i>data</i><b>);</b></pre> </dd> 
<dt><b>void setCDKTemplateULChar (</b></dt> 
<dd> <pre><b>CDKTEMPLATE *</b><i>template</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKTemplateURChar (</b></dt> 
<dd> <pre><b>CDKTEMPLATE *</b><i>template</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKTemplateValue (</b></dt> 
<dd> <pre><b>CDKTEMPLATE *</b><i>template</i><b>,</b>
<b>const char *</b><i>value</i><b>);</b></pre> </dd> 
<dt><b>void setCDKTemplateVerticalChar (</b></dt> 
<dd> <pre><b>CDKTEMPLATE *</b><i>template</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>char *unmixCDKTemplate (</b></dt> 
<dd> <pre><b>CDKTEMPLATE *</b><i>template</i><b>,</b>
<b>const char *</b><i>string</i><b>);</b></pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The Cdk template widget creates a template widget which allows a user to type information into an entry field with a pre-set field format. Typical uses for this widget would be a date field or a time field. The following are functions which create or manipulate the Cdk template box widget.</p> <h2>AVAILABLE FUNCTIONS</h2>
<dl> 
<dt><b>activateCDKTemplate</b></dt> 
<dd>activates the template widget and lets the user interact with the widget.</dd>
</dl> <ul> <li>The parameter <b>template</b> is a pointer to a non-NULL template widget.</li> <li>If the <b>actions</b> parameter is passed with a non-NULL value, the characters in the array will be injected into the widget.</li>
</ul>
<dl> 
 
<dd>To activate the widget interactively pass in a <i>NULL</i> pointer for <b>actions</b>.</dd>
<dd>If the character entered into this widget is <i>RETURN</i> or <i>TAB</i> then this function will return a <i>char *</i> representing the information typed into the widget and the widget data <i>exitType</i> will be set to <i>vNORMAL</i>.</dd> 
 
<dd>If the character entered was <i>ESCAPE</i> then the function will return <i>NULL</i> pointer and the widget data <i>exitType</i> is set to <i>vESCAPE_HIT</i>.</dd></dl>
<dl> 
<dt><b>cleanCDKTemplate</b></dt> 
<dd>clears the information from the field.</dd> 
<dt><b>destroyCDKTemplate</b></dt> 
<dd>removes the widget from the screen and frees any memory the object used.</dd> 
<dt><b>drawCDKTemplate</b></dt> 
<dd>draws the template widget on the screen. If <b>box</b> is true, the widget is drawn with a box.</dd> 
<dt><b>eraseCDKTemplate</b></dt> 
<dd>removes the widget from the screen. This does <b>NOT</b> destroy the widget.</dd> 
<dt><b>getCDKTemplateBox</b></dt> 
<dd>returns true if the widget will be drawn with a box around it.</dd> 
<dt><b>getCDKTemplateMin</b></dt> 
<dd>returns the minimum characters that must be entered before the widget will exit.</dd> 
<dt><b>getCDKTemplateValue</b></dt> 
<dd>returns the current value of the widget.</dd> 
<dt><b>injectCDKTemplate</b></dt> 
<dd>injects a single character into the widget.</dd>
</dl> <ul> <li>The parameter <b>template</b> is a pointer to a non-NULL template widget.</li> <li>The parameter <b>character</b> is the character to inject into the widget.</li>
</ul> <dl> 
 
<dd>The return value and side-effect (setting the widget data <i>exitType</i>) depend upon the injected character:</dd>
</dl> <dl> 
<dt><i>RETURN</i> or <i>TAB</i></dt> 
<dd>the function returns a <i>char *</i> representing the information typed into the widget. The widget data <i>exitType</i> is set to <i>vNORMAL</i>.</dd> 
<dt><i>ESCAPE</i></dt> 
<dd>the function returns a <i>NULL</i> pointer. The widget data <i>exitType</i> is set to <i>vESCAPE_HIT</i>.</dd> 
<dt>Otherwise</dt> 
<dd>unless modified by preprocessing, postprocessing or key bindings, the function returns a <i>NULL</i> pointer. The widget data <i>exitType</i> is set to <i>vEARLY_EXIT</i>.</dd>
</dl> <dl> 
<dt><b>mixCDKTemplate</b></dt> 
<dd>returns a <i>char*</i> pointer to the field value and the plate.</dd> 
<dt><b>moveCDKTemplate</b></dt> 
<dd>moves the given widget to the given position.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The parameters <b>xpos</b> and <b>ypos</b> are the new position of the widget.</dd>
<dd>The parameter <b>xpos</b> is an integer or one of the predefined values <i>TOP</i>, <i>BOTTOM</i>, and <i>CENTER</i>.</dd> 
 
<dd>The parameter <b>ypos</b> may be an integer or one of the pre-defined values <i>LEFT</i>, <i>RIGHT</i>, and <i>CENTER</i>.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>The parameter <b>relative</b> states whether the <b>xpos</b>/<b>ypos</b> pair is a relative move or an absolute move.</dd>
<dd>For example, if <b>xpos</b> = 1 and <b>ypos</b> = 2 and <b>relative</b> = <b>TRUE</b>, then the widget would move one row down and two columns right. If the value of <b>relative</b> was <b>FALSE</b>, then the widget would move to the position (1,2).</dd> 
 
<dd>Do not use the values <i>TOP</i>, <i>BOTTOM</i>, <i>LEFT</i>, <i>RIGHT</i>, or <i>CENTER</i> when <b>relative</b> = <i>TRUE</i> (weird things may happen).</dd></dl>
<dl> 
<dt>•</dt> 
<dd>The final parameter <b>refresh</b> is a boolean value which states whether the widget will be repainted after the move.</dd>
</dl> <dl> 
<dt><b>newCDKTemplate</b></dt> 
<dd>creates a template widget, returning a pointer to it. Parameters:</dd>
</dl> <dl> 
<dt><b>screen</b></dt> 
<dd>is the screen you wish this widget to be placed in.</dd> 
<dt><b>xpos</b></dt> 
<dd>controls the placement of the object along the horizontal axis. It may be an integer or one of the pre-defined values <i>LEFT</i>, <i>RIGHT</i>, and <i>CENTER</i>.</dd> 
<dt><b>ypos</b></dt> 
<dd>controls the placement of the object along the vertical axis. It may be an integer or one of the pre-defined values <i>TOP</i>, <i>BOTTOM</i>, and <i>CENTER</i>.</dd> 
<dt><b>title</b></dt> 
<dd>is the string to display at the top of the widget. The title can be more than one line; just provide a carriage return character at the line break.</dd> 
<dt><b>label</b></dt> 
<dd>is the string to display in the label of the template field.</dd> 
<dt><b>plate</b></dt> 
<dd>defines the character to allow at each position in the template field. This is done by creating a character plate by using special format character to tell the template widget what type of character is allowed where in the template widget. The following table lists the format types.</dd>
</dl>

<table> <tr style="border-bottom-style: double;"> <td><b>Plate_Character</b></td> <td>Effect</td> </tr> <tr> <td>#</td> <td>Accepts an integer.</td> </tr> <tr> <td>A</td> <td>Accepts an alphabetic value.</td> </tr> <tr> <td>C</td> <td>Accepts an alphabetic value. Automatically converts the character to upper case.</td> </tr> <tr> <td>c</td> <td>Accepts an alphabetic value. Automatically converts the character to lower case.</td> </tr> <tr> <td>M</td> <td>Accepts alphanumeric characters.</td> </tr> <tr> <td>X</td> <td>Accepts alphanumeric characters. Automatically converts the character to upper case.</td> </tr> <tr> <td>x</td> <td>Accepts alphanumeric characters. Automatically converts the character to upper case.</td> </tr> <tr style="border-bottom-style: double;"> <td>Anything else</td> <td>Ignored and assumed a non-editable position.</td> </tr>
</table>
<dl> 
<dt><b>overlay</b></dt> 
<dd>is the overlay of the template field. If the field needs some sort of overlay, this parameter supplies this. A date field could have YY/MM/DD, the overlay parameter would display YY/MM/DD on an empty template field.</dd> 
<dt><b>box</b></dt> 
<dd>is true if the widget should be drawn with a box around it.</dd> 
<dt><b>shadow</b></dt> 
<dd>turns the shadow on or off around this widget.</dd>
<dd>If the widget could not be created then a <i>NULL</i> pointer is returned.</dd></dl>
<dl> 
<dt><b>positionCDKTemplate</b></dt> 
<dd>allows the user to move the widget around the screen via the single keystroke commands. See <b>cdk_position (3)</b> for key bindings.</dd> 
<dt><b>setCDKTemplate</b></dt> 
<dd>lets the programmer modify certain elements of an existing template widget.</dd>
<dd>The parameter names correspond to the same parameter names listed in the <b>newCDKTemplate</b> function.</dd></dl>
<dl> 
<dt><b>setCDKTemplateBackgroundAttrib</b></dt> 
<dd>sets the background attribute of the widget.</dd>
<dd>The parameter <b>attribute</b> is a curses attribute, e.g., A_BOLD.</dd></dl>
<dl> 
<dt><b>setCDKTemplateBackgroundColor</b></dt> 
<dd>sets the background color of the widget.</dd>
<dd>The parameter <b>color</b> is in the format of the Cdk format strings.</dd> 
 
<dd>For more information, see the <b><a href="/docs/linux/man/3-cdk_display/">cdk_display</a></b>(3).</dd></dl>
<dl> 
<dt><b>setCDKTemplateBox</b></dt> 
<dd>sets a flag, true if the widget will be drawn with a box around it.</dd> 
<dt><b>setCDKTemplateBoxAttribute</b></dt> 
<dd>sets the attribute of the box.</dd> 
<dt><b>setCDKTemplateCB</b></dt> 
<dd>allows the programmer to set a different widget input handler.</dd>
<dd>The parameter <b>callbackFunction</b> is of type <i>TEMPLATECB</i>.</dd> 
 
<dd>The default input handler is <i>CDKTemplateCallBack</i>.</dd></dl>
<dl> 
<dt><b>setCDKTemplateHorizontalChar</b></dt> 
<dd>sets the horizontal drawing character for the box to the given character.</dd> 
<dt><b>setCDKTemplateLLChar</b></dt> 
<dd>sets the lower left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKTemplateLRChar</b></dt> 
<dd>sets the lower right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKTemplateMin</b></dt> 
<dd>sets the minimum number of characters that must be entered before the widget will exit.</dd> 
<dt><b>setCDKTemplatePostProcess</b></dt> 
<dd>allows the user to have the widget call a function after the key has been applied to the widget. To learn more about post-processing see <b><a href="/docs/linux/man/3-cdk_process/">cdk_process</a></b>(3).</dd> 
<dt><b>setCDKTemplatePreProcess</b></dt> 
<dd>allows the user to have the widget call a function after a key is hit and before the key is applied to the widget. To learn more about preprocessing see <b><a href="/docs/linux/man/3-cdk_process/">cdk_process</a></b>(3).</dd> 
<dt><b>setCDKTemplateULChar</b></dt> 
<dd>sets the upper left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKTemplateURChar</b></dt> 
<dd>sets the upper right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKTemplateValue</b></dt> 
<dd>sets a value in the widget.</dd> 
<dt><b>setCDKTemplateVerticalChar</b></dt> 
<dd>sets the vertical drawing character for the box to the given character.</dd> 
<dt><b>unmixCDKTemplate</b></dt> 
<dd>returns a <i>char*</i> pointer to the field value without any plate characters.</dd>
</dl> <h2>KEY BINDINGS</h2>
<p>When the widget is activated there are several default key bindings which will help the user enter or manipulate the information quickly. The following table outlines the keys and their actions for this widget.</p>
<table border="1" style="border-style: solid;"> <tr style="border-bottom-style: double;"> <td><b>Key</b></td> <td>Action</td> </tr> <tr> <td>Delete</td> <td>Deletes the character at the cursor.</td> </tr> <tr> <td>Backspace</td> <td>Deletes the character before cursor, moves cursor left.</td> </tr> <tr> <td>Ctrl-P</td> <td>Pastes whatever is in the paste buffer, into the widget.</td> </tr> <tr> <td>Ctrl-K</td> <td>Cuts the contents from the widget and saves a copy in the paste buffer.</td> </tr> <tr> <td>Ctrl-T</td> <td>Copies the contents of the widget into the paste buffer.</td> </tr> <tr> <td>Ctrl-E</td> <td>Erases the contents of the widget.</td> </tr> <tr> <td>Return</td> <td>Exits the widget and returns a <i>char*</i> representing the information which was typed into the field. It also sets the widget data <i>exitType</i> to <i>vNORMAL</i>.</td> </tr> <tr> <td>Tab</td> <td>Exits the widget and returns a <i>char*</i> representing the information which was typed into the field. It also sets the widget data <i>exitType</i> to <i>vNORMAL</i>.</td> </tr> <tr> <td>Escape</td> <td>Exits the widget and returns a <i>NULL</i> pointer. It also sets the widget data <i>exitType</i> to <i>vESCAPE_HIT</i>.</td> </tr> <tr> <td>Ctrl-L</td> <td>Refreshes the screen.</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cdk/">cdk</a></b>(3), <b><a href="/docs/linux/man/3-cdk_binding/">cdk_binding</a></b>(3), <b><a href="/docs/linux/man/3-cdk_display/">cdk_display</a></b>(3), <b><a href="/docs/linux/man/3-cdk_screen/">cdk_screen</a></b>(3)</p>

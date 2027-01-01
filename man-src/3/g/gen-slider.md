---
title: "gen-slider(3)"
name: "gen-slider"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gen-slider/"
description: "cdk_<MODEL>slider – Cdk slider widget (type <CTYPE>)"
---

<p>cdk_&lt;MODEL&gt;slider – <i>Cdk</i> slider widget (type &lt;CTYPE&gt;)</p> <h2>SYNOPSIS</h2>
<p>cc [ flag ... ] file ... -lcdk [ library ... ]</p><pre><code>#include &lt;cdk.h&gt;</code></pre><dl> 
<dt><b>int activateCDK&lt;MIXED&gt; (</b></dt> 
<dd> <pre><b>CDK&lt;UPPER&gt; *</b><i>slider</i><b>,</b>
<b>chtype *</b><i>actions</i><b>);</b></pre> </dd> 
<dt><b>void destroyCDK&lt;MIXED&gt; (</b></dt> 
<dd> <pre><b>CDK&lt;UPPER&gt; *</b><i>slider</i><b>);</b></pre> </dd> 
<dt><b>void drawCDK&lt;MIXED&gt; (</b></dt> 
<dd> <pre><b>CDK&lt;UPPER&gt; *</b><i>slider</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void eraseCDK&lt;MIXED&gt; (</b></dt> 
<dd> <pre><b>CDK&lt;UPPER&gt; *</b><i>slider</i><b>);</b></pre> </dd> 
<dt><b>boolean getCDK&lt;MIXED&gt;Box (</b></dt> 
<dd> <pre><b>CDK&lt;UPPER&gt; *</b><i>slider</i><b>);</b>
#if &lt;FLOAT&gt;</pre> </dd> 
<dt><b>int getCDK&lt;MIXED&gt;Digits (</b></dt> 
<dd> <pre><b>CDK&lt;UPPER&gt; *</b><i>scale</i><b>);</b>
#endif &lt;FLOAT&gt;</pre> </dd> 
<dt><b>&lt;CTYPE&gt; getCDK&lt;MIXED&gt;HighValue (</b></dt> 
<dd> <pre><b>CDK&lt;UPPER&gt; *</b><i>slider</i><b>);</b></pre> </dd> 
<dt><b>&lt;CTYPE&gt; getCDK&lt;MIXED&gt;LowValue (</b></dt> 
<dd> <pre><b>CDK&lt;UPPER&gt; *</b><i>slider</i><b>);</b></pre> </dd> 
<dt><b>&lt;CTYPE&gt; getCDK&lt;MIXED&gt;Value (</b></dt> 
<dd> <pre><b>CDK&lt;UPPER&gt; *</b><i>slider</i><b>);</b></pre> </dd> 
<dt><b>&lt;CTYPE&gt; injectCDK&lt;MIXED&gt; (</b></dt> 
<dd> <pre><b>CDK&lt;UPPER&gt; *</b><i>slider</i><b>,</b>
<b>chtype </b><i>input</i><b>);</b></pre> </dd> 
<dt><b>void moveCDK&lt;MIXED&gt; (</b></dt> 
<dd> <pre><b>CDK&lt;UPPER&gt; *</b><i>slider</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>boolean </b><i>relative</i><b>,</b>
<b>boolean </b><i>refresh</i><b>);</b></pre> </dd> 
<dt><b>CDK&lt;UPPER&gt; *newCDK&lt;MIXED&gt; (</b></dt> 
<dd> <pre><b>CDKSCREEN *</b><i>cdkscreen</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>const char *</b><i>title</i><b>,</b>
<b>const char *</b><i>label</i><b>,</b>
<b>chtype </b><i>fillerCharacter</i><b>,</b>
<b>int </b><i>fieldWidth</i><b>,</b>
<b>int </b><i>currentValue</i><b>,</b>
<b>&lt;CTYPE&gt; </b><i>lowValue</i><b>,</b>
<b>&lt;CTYPE&gt; </b><i>highValue</i><b>,</b>
<b>&lt;CTYPE&gt; </b><i>increment</i><b>,</b>
<b>&lt;CTYPE&gt; </b><i>fastIncrement</i><b>,</b>
#if &lt;FLOAT&gt;
<b>int </b><i>digits</i><b>,</b>
#endif &lt;FLOAT&gt;
<b>boolean </b><i>box</i><b>,</b>
<b>boolean </b><i>shadow</i><b>);</b></pre> </dd> 
<dt><b>void positionCDK&lt;MIXED&gt; (</b></dt> 
<dd> <pre><b>CDK&lt;UPPER&gt; *</b><i>slider</i><b>);</b></pre> </dd> 
<dt><b>void setCDK&lt;MIXED&gt; (</b></dt> 
<dd> <pre><b>CDK&lt;UPPER&gt; *</b><i>slider</i><b>,</b>
<b>&lt;CTYPE&gt; </b><i>lowValue</i><b>,</b>
<b>&lt;CTYPE&gt; </b><i>highValue</i><b>,</b>
<b>&lt;CTYPE&gt; </b><i>currentValue</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void setCDK&lt;MIXED&gt;BackgroundAttrib (</b></dt> 
<dd> <pre><b>CDK&lt;UPPER&gt; *</b><i>slider</i><b>,</b>
<b>chtype </b><i>attribute</i><b>);</b></pre> </dd> 
<dt><b>void setCDK&lt;MIXED&gt;BackgroundColor (</b></dt> 
<dd> <pre><b>CDK&lt;UPPER&gt; *</b><i>slider</i><b>,</b>
<b>const char * </b><i>color</i><b>);</b></pre> </dd> 
<dt><b>void setCDK&lt;MIXED&gt;Box (</b></dt> 
<dd> <pre><b>CDK&lt;UPPER&gt; *</b><i>slider</i><b>,</b>
<b>boolean </b><i>boxWidget</i><b>);</b></pre> </dd> 
<dt><b>void setCDK&lt;MIXED&gt;BoxAttribute (</b></dt> 
<dd> <pre><b>CDK&lt;UPPER&gt; *</b><i>slider</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b>
#if &lt;FLOAT&gt;</pre> </dd> 
<dt><b>void setCDK&lt;MIXED&gt;Digits (</b></dt> 
<dd> <pre><b>CDK&lt;UPPER&gt; *</b><i>scale</i><b>,</b>
<b>int </b><i>digits</i><b>);</b>
#endif &lt;FLOAT&gt;</pre> </dd> 
<dt><b>void setCDK&lt;MIXED&gt;HorizontalChar (</b></dt> 
<dd> <pre><b>CDK&lt;UPPER&gt; *</b><i>slider</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDK&lt;MIXED&gt;LLChar (</b></dt> 
<dd> <pre><b>CDK&lt;UPPER&gt; *</b><i>slider</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDK&lt;MIXED&gt;LRChar (</b></dt> 
<dd> <pre><b>CDK&lt;UPPER&gt; *</b><i>slider</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDK&lt;MIXED&gt;LowHigh (</b></dt> 
<dd> <pre><b>CDK&lt;UPPER&gt; *</b><i>slider</i><b>,</b>
<b>&lt;CTYPE&gt; </b><i>lowValue</i><b>,</b>
<b>&lt;CTYPE&gt; </b><i>highValue</i><b>);</b></pre> </dd> 
<dt><b>void setCDK&lt;MIXED&gt;PostProcess (</b></dt> 
<dd> <pre><b>CDK&lt;UPPER&gt; *</b><i>slider</i><b>,</b>
<b>PROCESSFN </b><i>callback</i><b>,</b>
<b>void * </b><i>data</i><b>);</b></pre> </dd> 
<dt><b>void setCDK&lt;MIXED&gt;PreProcess (</b></dt> 
<dd> <pre><b>CDK&lt;UPPER&gt; *</b><i>slider</i><b>,</b>
<b>PROCESSFN </b><i>callback</i><b>,</b>
<b>void * </b><i>data</i><b>);</b></pre> </dd> 
<dt><b>void setCDK&lt;MIXED&gt;ULChar (</b></dt> 
<dd> <pre><b>CDK&lt;UPPER&gt; *</b><i>slider</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDK&lt;MIXED&gt;URChar (</b></dt> 
<dd> <pre><b>CDK&lt;UPPER&gt; *</b><i>slider</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDK&lt;MIXED&gt;Value (</b></dt> 
<dd> <pre><b>CDK&lt;UPPER&gt; *</b><i>slider</i><b>,</b>
<b>&lt;CTYPE&gt; </b><i>value</i><b>);</b></pre> </dd> 
<dt><b>void setCDK&lt;MIXED&gt;VerticalChar (</b></dt> 
<dd> <pre><b>CDK&lt;UPPER&gt; *</b><i>slider</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The Cdk slider widget creates a visual slider box with a label and a slider field. The following are functions which create or manipulate the Cdk slider box widget.</p> <h2>AVAILABLE FUNCTIONS</h2>
<dl> 
<dt><b>activateCDK&lt;MIXED&gt;</b></dt> 
<dd>activates the slider widget and lets the user interact with the widget.</dd>
</dl> <ul> <li>The parameter <b>slider</b> is a pointer to a non-NULL slider widget.</li> <li>If the <b>actions</b> parameter is passed with a non-NULL value, the characters in the array will be injected into the widget.</li>
</ul>
<dl> 
 
<dd>To activate the widget interactively pass in a <i>NULL</i> pointer for <b>actions</b>.</dd>
<dd>If the character entered into this widget is <i>RETURN</i> or <i>TAB</i> then this function will return a value from the low value to the high value. It will also set the widget data <i>exitType</i> to <i>vNORMAL</i>.</dd> 
 
<dd>If the character entered into this widget was <i>ESCAPE</i> then the widget returns the unknown&lt;DTYPE&gt; value (see the cdk_objs.h header file). The widget data <i>exitType</i> is set to <i>vESCAPE_HIT</i>.</dd></dl>
<dl> 
<dt><b>destroyCDK&lt;MIXED&gt;</b></dt> 
<dd>removes the widget from the screen and frees memory the object used.</dd> 
<dt><b>drawCDK&lt;MIXED&gt;</b></dt> 
<dd>draws the slider widget on the screen. If the <b>box</b> option is true, the widget is drawn with a box.</dd> 
<dt><b>eraseCDK&lt;MIXED&gt;</b></dt> 
<dd>removes the widget from the screen. This does <i>NOT</i> destroy the widget.</dd> 
<dt><b>getCDK&lt;MIXED&gt;Box</b></dt> 
<dd>returns true if the widget will be drawn with a box around it. #if &lt;FLOAT&gt;</dd> 
<dt><b>getCDK&lt;MIXED&gt;Digits</b></dt> 
<dd>returns the number of digits shown after the decimal point for the box value. #endif &lt;FLOAT&gt;</dd> 
<dt><b>getCDK&lt;MIXED&gt;HighValue</b></dt> 
<dd>returns the high value of the slider widget.</dd> 
<dt><b>getCDK&lt;MIXED&gt;LowValue</b></dt> 
<dd>returns the low value of the slider widget.</dd> 
<dt><b>getCDK&lt;MIXED&gt;Value</b></dt> 
<dd>returns the current value of the widget.</dd> 
<dt><b>injectCDK&lt;MIXED&gt;</b></dt> 
<dd>injects a single character into the widget.</dd>
</dl> <ul> <li>The parameter <b>slider</b> is a pointer to a non-NULL slider widget.</li> <li>The parameter <b>character</b> is the character to inject into the widget.</li>
</ul>
<dl> 
 
<dd>The return value and side-effect (setting the widget data <i>exitType</i>) depend upon the injected character:</dd>
</dl> <dl> 
<dt><i>RETURN</i> or <i>TAB</i></dt> 
<dd>the function returns a value ranging from the slider's low value to the slider's high value. The widget data <i>exitType</i> is set to <i>vNORMAL</i>.</dd> 
<dt><i>ESCAPE</i></dt> 
<dd>the function returns the unknown&lt;DTYPE&gt; value (see the cdk_objs.h header file). The widget data <i>exitType</i> is set to <i>vESCAPE_HIT</i>.</dd>
<dd>Otherwise unless modified by preprocessing, postprocessing or key bindings, the function returns the unknown&lt;DTYPE&gt; value (see the cdk_objs.h header file). The widget data <i>exitType</i> is set to <i>vEARLY_EXIT</i>.</dd></dl>
<dl> 
<dt><b>moveCDK&lt;MIXED&gt;</b></dt> 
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
<dt><b>newCDK&lt;MIXED&gt;</b></dt> 
<dd>function creates a slider widget and returns a pointer to it.. Parameters:</dd>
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
<dd>is the string to display in the label of the slider field.</dd> 
<dt><b>fillerCharacter</b></dt> 
<dd>is the character to be used to draw the slider bar in the field.</dd> 
<dt><b>fieldWidth</b></dt> 
<dd>controls the width of the widget. If you provide a value of zero the widget will be created with the full width of the screen. If you provide a negative value, the widget will be created the full width minus the value provided.</dd> 
<dt><b>currentValue</b></dt> 
<dd>is the value of the slider field when the widget is activated.</dd> 
<dt><b>lowValue</b> and</dt> 
 
<dt><b>highValue</b></dt> 
<dd>are the low and high values of the widget respectively.</dd> 
<dt><b>increment</b></dt> 
<dd>is the regular increment value</dd> 
<dt><b>fastIncrement</b></dt> 
<dd>is the accelerated increment value.</dd> 
<dt><b>box</b></dt> 
<dd>is true if the widget should be drawn with a box around it.</dd> 
<dt><b>shadow</b></dt> 
<dd>turns the shadow on or off around this widget.</dd>
<dd>If the widget could not be created then a <i>NULL</i> pointer is returned.</dd></dl>
<dl> 
<dt><b>positionCDK&lt;MIXED&gt;</b></dt> 
<dd>allows the user to move the widget around the screen via the cursor/keypad keys. See <b>cdk_position (3)</b> for key bindings.</dd> 
<dt><b>setCDK&lt;MIXED&gt;</b></dt> 
<dd>lets the programmer modify certain elements of an existing slider widget. The parameter names correspond to the same parameter names listed in the <i>newCDK&lt;MIXED&gt;</i> function.</dd> 
<dt><b>setCDK&lt;MIXED&gt;BackgroundAttrib</b></dt> 
<dd>sets the background attribute of the widget.</dd>
<dd>The parameter <b>attribute</b> is a curses attribute, e.g., A_BOLD.</dd></dl>
<dl> 
<dt><b>setCDK&lt;MIXED&gt;BackgroundColor</b></dt> 
<dd>sets the background color of the widget.</dd>
<dd>The parameter <b>color</b> is in the format of the Cdk format strings.</dd> 
 
<dd>See <b>cdk_display (3)</b>.</dd></dl>
<dl> 
<dt><b>setCDK&lt;MIXED&gt;Box</b></dt> 
<dd>sets whether the widget will be drawn with a box around it.</dd> 
<dt><b>setCDK&lt;MIXED&gt;BoxAttribute</b></dt> 
<dd>function sets the attribute of the box. #if &lt;FLOAT&gt;</dd> 
<dt><b>setCDK&lt;MIXED&gt;Digits</b></dt> 
<dd>sets the number of digits shown after the decimal point for the box value. #endif &lt;FLOAT&gt;</dd> 
<dt><b>setCDK&lt;MIXED&gt;HorizontalChar</b></dt> 
<dd>sets the horizontal drawing character for the box to the given character.</dd> 
<dt><b>setCDK&lt;MIXED&gt;LLChar</b></dt> 
<dd>sets the lower left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDK&lt;MIXED&gt;LRChar</b></dt> 
<dd>sets the lower right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDK&lt;MIXED&gt;LowHigh</b></dt> 
<dd>sets the low and high values of the widget.</dd> 
<dt><b>setCDK&lt;MIXED&gt;PostProcess</b></dt> 
<dd>allows the user to have the widget call a function after the key has been applied to the widget.</dd>
</dl> <ul> <li>The parameter <b>function</b> is the callback function.</li> <li>The parameter <b>data</b> points to data passed to the callback function.</li>
</ul> <dl> 
 
<dd>To learn more about post-processing see <b><a href="/docs/linux/man/3-cdk_process/">cdk_process</a></b>(3).</dd>
</dl>
<dl> 
<dt><b>setCDK&lt;MIXED&gt;PreProcess</b></dt> 
<dd>allows the user to have the widget call a function after a key is hit and before the key is applied to the widget.</dd>
</dl> <ul> <li>The parameter <b>function</b> is the callback function.</li> <li>The parameter <b>data</b> points to data passed to the callback function.</li>
</ul> <dl> 
 
<dd>To learn more about pre-processing see <b><a href="/docs/linux/man/3-cdk_process/">cdk_process</a></b>(3).</dd>
</dl>
<dl> 
<dt><b>setCDK&lt;MIXED&gt;ULChar</b></dt> 
<dd>sets the upper left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDK&lt;MIXED&gt;URChar</b></dt> 
<dd>sets the upper right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDK&lt;MIXED&gt;Value</b></dt> 
<dd>sets the current value of the widget.</dd> 
<dt><b>setCDK&lt;MIXED&gt;VerticalChar</b></dt> 
<dd>sets the vertical drawing character for the box to the given character.</dd>
</dl> <h2>KEY BINDINGS</h2>
<p>When the widget is activated there are several default key bindings which will help the user enter or manipulate the information quickly. The following table outlines the keys and their actions for this widget.</p>

<table style="border-style: solid;"> <tr style="border-bottom-style: double;"> <td><b>Key</b></td> <td>Action</td> </tr> <tr> <td>Down Arrow</td> <td>Decrements the field by the normal decrement value.</td> </tr> <tr> <td>Up Arrow</td> <td>Increments the field by the normal increment value.</td> </tr> <tr> <td>u</td> <td>Increments the field by the normal increment value.</td> </tr> <tr> <td>Prev Page</td> <td>Decrements the field by the accelerated decrement value.</td> </tr> <tr> <td>U</td> <td>Decrements the field by the accelerated decrement value.</td> </tr> <tr> <td>Ctrl-B</td> <td>Decrements the field by the accelerated decrement value.</td> </tr> <tr> <td>Next Page</td> <td>Increments the field by the accelerated increment value.</td> </tr> <tr> <td>D</td> <td>Increments the field by the accelerated increment value.</td> </tr> <tr> <td>Ctrl-F</td> <td>Increments the field by the accelerated increment value.</td> </tr> <tr> <td>Home</td> <td>Sets the value to the low value.</td> </tr> <tr> <td>g</td> <td>Sets the value to the low value.</td> </tr> <tr> <td>End</td> <td>Sets the value to the high value.</td> </tr> <tr> <td>G</td> <td>Sets the value to the high value.</td> </tr> <tr> <td>$</td> <td>Sets the value to the high value.</td> </tr> <tr> <td>Return</td> <td>Exits the widget and returns the current value. This also sets the widget data <i>exitType</i> to <i>vNORMAL</i>.</td> </tr> <tr> <td>Tab</td> <td>Exits the widget and returns the current value. This also sets the widget data <i>exitType</i> to <i>vNORMAL</i>.</td> </tr> <tr> <td>Escape</td> <td>Exits the widget and returns the unknown&lt;DTYPE&gt; value (see the cdk_objs.h header file). This also sets the widget data <i>exitType</i> to <i>vESCAPE_HIT</i>.</td> </tr> <tr> <td>Ctrl-R</td> <td>Refreshes the screen.</td> </tr>
</table>
<p>If the cursor is not pointing to the field's value, the following key bindings apply. You may use the left/right arrows to move the cursor onto the field's value and modify it by typing characters to replace the digits and sign.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: double;"> <td><b>Key</b></td> <td>Action</td> </tr> <tr> <td>Left Arrow</td> <td>Decrements the scale by the normal value.</td> </tr> <tr style="border-bottom-style: double;"> <td>Right Arrow</td> <td>Increments the scale by the normal value.</td> </tr> <tr> <td>d</td> <td>Decrements the scale by the normal value.</td> </tr> <tr> <td>D</td> <td>Increments the scale by the accelerated value.</td> </tr> <tr> <td>-</td> <td>Decrements the scale by the normal value.</td> </tr> <tr> <td>+</td> <td>Increments the scale by the normal value.</td> </tr> <tr> <td>0</td> <td>Sets the scale to the low value.</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cdk/">cdk</a></b>(3), <b><a href="/docs/linux/man/3-cdk_binding/">cdk_binding</a></b>(3), <b><a href="/docs/linux/man/3-cdk_display/">cdk_display</a></b>(3), <b><a href="/docs/linux/man/3-cdk_position/">cdk_position</a></b>(3), <b><a href="/docs/linux/man/3-cdk_screen/">cdk_screen</a></b>(3)</p>

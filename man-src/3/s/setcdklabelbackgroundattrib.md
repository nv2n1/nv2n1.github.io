---
title: "setCDKLabelBackgroundAttrib(3)"
name: "setcdklabelbackgroundattrib"
section: "3"
letter: "s"
url: "/docs/linux/man/3-setcdklabelbackgroundattrib/"
description: "cdk_label – Cdk label widget"
---

<p>cdk_label – <i>Cdk</i> label widget</p> <h2>SYNOPSIS</h2>
<p>cc [ flag ... ] file ... -lcdk [ library ... ]</p><pre><code>#include &lt;cdk.h&gt;</code></pre><dl> 
<dt><b>void activateCDKLabel (</b></dt> 
<dd> <pre><b>CDKLABEL *</b><i>label</i><b>,</b>
<b>chtype </b><i>unused</i><b>);</b></pre> </dd> 
<dt><b>void destroyCDKLabel (</b></dt> 
<dd> <pre><b>CDKLABEL *</b><i>label</i><b>);</b></pre> </dd> 
<dt><b>void drawCDKLabel (</b></dt> 
<dd> <pre><b>CDKLABEL *</b><i>label</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void eraseCDKLabel (</b></dt> 
<dd> <pre><b>CDKLABEL *</b><i>label</i><b>);</b></pre> </dd> 
<dt><b>boolean getCDKLabelBox (</b></dt> 
<dd> <pre><b>CDKLABEL *</b><i>label</i><b>);</b></pre> </dd> 
<dt><b>chtype **getCDKLabelMessage (</b></dt> 
<dd> <pre><b>CDKLABEL *</b><i>label</i>
<b>int *</b><i>messageLines</i><b>);</b></pre> </dd> 
<dt><b>void moveCDKLabel (</b></dt> 
<dd> <pre><b>CDKLABEL *</b><i>label</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>boolean </b><i>relative</i><b>,</b>
<b>boolean </b><i>refresh</i><b>);</b></pre> </dd> 
<dt><b>CDKLABEL *newCDKLabel (</b></dt> 
<dd> <pre><b>CDKSCREEN *</b><i>cdkscreen</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>CDK_CONST char **</b><i>message</i><b>,</b>
<b>int </b><i>messageLines</i><b>,</b>
<b>boolean </b><i>box</i><b>,</b>
<b>boolean </b><i>shadow</i><b>);</b></pre> </dd> 
<dt><b>void positionCDKLabel (</b></dt> 
<dd> <pre><b>CDKLABEL *</b><i>label</i><b>);</b></pre> </dd> 
<dt><b>void setCDKLabel (</b></dt> 
<dd> <pre><b>CDKLABEL *</b><i>label</i><b>,</b>
<b>CDK_CONST char **</b><i>message</i><b>,</b>
<b>int </b><i>messageLines</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void setCDKLabelBackgroundAttrib (</b></dt> 
<dd> <pre><b>CDKLABEL *</b><i>label</i><b>,</b>
<b>chtype </b><i>attribute</i><b>);</b></pre> </dd> 
<dt><b>void setCDKLabelBackgroundColor (</b></dt> 
<dd> <pre><b>CDKLABEL *</b><i>label</i><b>,</b>
<b>const char * </b><i>color</i><b>);</b></pre> </dd> 
<dt><b>void setCDKLabelBox (</b></dt> 
<dd> <pre><b>CDKLABEL *</b><i>label</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void setCDKLabelBoxAttribute (</b></dt> 
<dd> <pre><b>CDKLABEL *</b><i>label</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKLabelHorizontalChar (</b></dt> 
<dd> <pre><b>CDKLABEL *</b><i>label</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKLabelLLChar (</b></dt> 
<dd> <pre><b>CDKLABEL *</b><i>label</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKLabelLRChar (</b></dt> 
<dd> <pre><b>CDKLABEL *</b><i>label</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKLabelMessage (</b></dt> 
<dd> <pre><b>CDKLABEL *</b><i>label</i><b>,</b>
<b>CDK_CONST char **</b><i>message</i><b>,</b>
<b>int </b><i>messageLines</i><b>);</b></pre> </dd> 
<dt><b>void setCDKLabelULChar (</b></dt> 
<dd> <pre><b>CDKLABEL *</b><i>label</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKLabelURChar (</b></dt> 
<dd> <pre><b>CDKLABEL *</b><i>label</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKLabelVerticalChar (</b></dt> 
<dd> <pre><b>CDKLABEL *</b><i>label</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>char waitCDKLabel (</b></dt> 
<dd> <pre><b>CDKLABEL *</b><i>label</i><b>,</b>
<b>char </b><i>key</i><b>);</b></pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The Cdk label widget creates a pop-up label window. The following functions create or manipulate the Cdk label widget.</p> <h2>AVAILABLE FUNCTIONS</h2>
<dl> 
<dt><b>activateCDKLabel</b></dt> 
<dd>obsolete entrypoint which calls <b>drawCDKLabel</b>.</dd> 
<dt><b>destroyCDKLabel</b></dt> 
<dd>removes the widget from the screen and frees memory the object used.</dd> 
<dt><b>drawCDKLabel</b></dt> 
<dd>draws the label widget on the screen. If the <b>box</b> parameter is true, the widget is drawn with a box.</dd> 
<dt><b>eraseCDKLabel</b></dt> 
<dd>removes the widget from the screen. This does <i>NOT</i> destroy the widget.</dd> 
<dt><b>getCDKLabelBox</b></dt> 
<dd>returns true if the widget will be drawn with a box around it.</dd> 
<dt><b>getCDKLabelMessage</b></dt> 
<dd>returns the contents of the label widget. The parameter <b>messageLines</b> points to the location which will be given the number of message-lines.</dd> 
<dt><b>moveCDKLabel</b></dt> 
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
<dt><b>newCDKLabel</b></dt> 
<dd>creates a label widget and returns a pointer to it. Parameters:</dd>
</dl> <dl> 
<dt><b>screen</b></dt> 
<dd>is the screen you wish this widget to be placed in.</dd> 
<dt><b>xpos</b></dt> 
<dd>controls the placement of the object along the horizontal axis. It may be an integer or one of the pre-defined values <i>LEFT</i>, <i>RIGHT</i>, and <i>CENTER</i>.</dd> 
<dt><b>ypos</b></dt> 
<dd>controls the placement of the object along the vertical axis. It may be an integer or one of the pre-defined values <i>TOP</i>, <i>BOTTOM</i>, and <i>CENTER</i>.</dd> 
<dt><b>message</b></dt> 
<dd>is the message to be displayed in the window. It may contain any of the standard Cdk display format commands. To learn more about this see <b><a href="/docs/linux/man/3-cdk_display/">cdk_display</a></b>(3).</dd> 
<dt><b>rows</b></dt> 
<dd>is the number of message rows that were passed in the <b>message</b> parameter.</dd> 
<dt><b>box</b></dt> 
<dd>is true if widget should be drawn with a box around it.</dd> 
<dt><b>shadow</b></dt> 
<dd>turns the shadow on or off around this widget.</dd>
<dd>If the widget could not be created then a <i>NULL</i> pointer is returned.</dd></dl>
<dl> 
<dt><b>positionCDKLabel</b></dt> 
<dd>allows the user to move the widget around the screen via the cursor/keypad keys. See <b>cdk_position (3)</b> for key bindings.</dd> 
<dt><b>setCDKLabel</b></dt> 
<dd>allows the user to change the contents of the label widget. The parameters are the same as the <b>newCDKLabel</b>.</dd> 
<dt><b>setCDKLabelBackgroundAttrib</b></dt> 
<dd>sets the background attribute of the widget. The parameter <b>attribute</b> is a curses attribute, e.g., A_BOLD.</dd> 
<dt><b>setCDKLabelBackgroundColor</b></dt> 
<dd>sets the background color of the widget. The parameter <b>color</b> is in the format of the Cdk format strings. For more information see <b><a href="/docs/linux/man/3-cdk_display/">cdk_display</a></b>(3).</dd> 
<dt><b>setCDKLabelBox</b></dt> 
<dd>sets whether the widget will be drawn with a box around it.</dd> 
<dt><b>setCDKLabelBoxAttribute</b></dt> 
<dd>sets the attribute of the box.</dd> 
<dt><b>setCDKLabelHorizontalChar</b></dt> 
<dd>sets the horizontal drawing character for the box to the given character.</dd> 
<dt><b>setCDKLabelLLChar</b></dt> 
<dd>sets the lower left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKLabelLRChar</b></dt> 
<dd>sets the lower right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKLabelMessage</b></dt> 
<dd>This sets the contents of the label widget.</dd> 
<dt><b>setCDKLabelULChar</b></dt> 
<dd>sets the upper left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKLabelURChar</b></dt> 
<dd>sets the upper right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKLabelVerticalChar</b></dt> 
<dd>sets the vertical drawing character for the box to the given character.</dd> 
<dt><b>waitCDKLabel</b></dt> 
<dd>waits for a user to press a key. The <b>label</b> parameter is the pointer to a label widget, and <b>key</b> is the key to wait for. If no specific key is desired, use <i>(char)0</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cdk/">cdk</a></b>(3), <b><a href="/docs/linux/man/3-cdk_binding/">cdk_binding</a></b>(3), <b><a href="/docs/linux/man/3-cdk_display/">cdk_display</a></b>(3), <b><a href="/docs/linux/man/3-cdk_position/">cdk_position</a></b>(3), <b><a href="/docs/linux/man/3-cdk_screen/">cdk_screen</a></b>(3)</p>

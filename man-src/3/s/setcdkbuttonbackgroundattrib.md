---
title: "setCDKButtonBackgroundAttrib(3)"
name: "setcdkbuttonbackgroundattrib"
section: "3"
letter: "s"
url: "/docs/linux/man/3-setcdkbuttonbackgroundattrib/"
description: "cdk_button – create and manage a Cdk button widget"
---

<p>cdk_button – create and manage a <i>Cdk</i> button widget</p> <h2>SYNOPSIS</h2>
<p>cc [ flag ... ] file ... -lcdk [ library ... ]</p><pre><code>#include &lt;cdk.h&gt;
typedef void (*tButtonCallback)(struct SButton *button);</code></pre><dl> 
<dt><b>int activateCDKButton (</b></dt> 
<dd> <pre><b>CDKBUTTON *</b><i>button</i><b>,</b>
<b>chtype * </b><i>actions</i><b>);</b></pre> </dd> 
<dt><b>void destroyCDKButton (</b></dt> 
<dd> <pre><b>CDKBUTTON *</b><i>button</i><b>);</b></pre> </dd> 
<dt><b>void drawCDKButton (</b></dt> 
<dd> <pre><b>CDKBUTTON *</b><i>b</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void eraseCDKButton (</b></dt> 
<dd> <pre><b>CDKBUTTON *</b><i>button</i><b>);</b></pre> </dd> 
<dt><b>boolean getCDKButtonBox (</b></dt> 
<dd> <pre><b>CDKBUTTON *</b><i>b</i><b>);</b></pre> </dd> 
<dt><b>chtype *getCDKButtonMessage (</b></dt> 
<dd> <pre><b>CDKBUTTON *</b><i>b</i><b>);</b></pre> </dd> 
<dt><b>int injectCDKButtonbox (</b></dt> 
<dd> <pre><b>CDKBUTTON *</b><i>buttonbox</i><b>,</b>
<b>chtype </b><i>input</i><b>);</b></pre> </dd> 
<dt><b>CDKBUTTON *newCDKButton(</b></dt> 
<dd> <pre><b>CDKSCREEN *</b><i>cdkscreen</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>const char *</b><i>message</i><b>,</b>
<b>tButtonCallback </b><i>callback</i><b>,</b>
<b>boolean </b><i>box</i><b>,</b>
<b>boolean </b><i>shadow</i><b>);</b></pre> </dd> 
<dt><b>void setCDKButton(</b></dt> 
<dd> <pre><b>CDKBUTTON *</b><i>b</i><b>,</b>
<b>const char *</b><i>message</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void setCDKButtonBackgroundAttrib (</b></dt> 
<dd> <pre><b>CDKBUTTON *</b><i>b</i><b>,</b>
<b>chtype </b><i>attribute</i><b>);</b></pre> </dd> 
<dt><b>void setCDKButtonBackgroundColor (</b></dt> 
<dd> <pre><b>CDKBUTTON *</b><i>b</i><b>,</b>
<b>const char * </b><i>color</i><b>);</b></pre> </dd> 
<dt><b>void setCDKButtonBox (</b></dt> 
<dd> <pre><b>CDKBUTTON *</b><i>button</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void setCDKButtonBoxAttribute (</b></dt> 
<dd> <pre><b>CDKBUTTON *</b><i>b</i><b>,</b>
<b>chtype </b><i>c</i><b>);</b></pre> </dd> 
<dt><b>void setCDKButtonHorizontalChar (</b></dt> 
<dd> <pre><b>CDKBUTTON *</b><i>b</i><b>,</b>
<b>chtype </b><i>c</i><b>);</b></pre> </dd> 
<dt><b>void setCDKButtonLLChar (</b></dt> 
<dd> <pre><b>CDKBUTTON *</b><i>b</i><b>,</b>
<b>chtype </b><i>c</i><b>);</b></pre> </dd> 
<dt><b>void setCDKButtonLRChar (</b></dt> 
<dd> <pre><b>CDKBUTTON *</b><i>b</i><b>,</b>
<b>chtype </b><i>c</i><b>);</b></pre> </dd> 
<dt><b>void setCDKButtonMessage (</b></dt> 
<dd> <pre><b>CDKBUTTON *</b><i>b</i><b>,</b>
<b>const char *</b><i>message</i><b>);</b></pre> </dd> 
<dt><b>void setCDKButtonULChar (</b></dt> 
<dd> <pre><b>CDKBUTTON *</b><i>b</i><b>,</b>
<b>chtype </b><i>c</i><b>);</b></pre> </dd> 
<dt><b>void setCDKButtonURChar (</b></dt> 
<dd> <pre><b>CDKBUTTON *</b><i>b</i><b>,</b>
<b>chtype </b><i>c</i><b>);</b></pre> </dd> 
<dt><b>void setCDKButtonVerticalChar (</b></dt> 
<dd> <pre><b>CDKBUTTON *</b><i>b</i><b>,</b>
<b>chtype </b><i>c</i><b>);</b></pre> </dd> 
<dt><b>void moveCDKButton(</b></dt> 
<dd> <pre><b>CDKBUTTON *</b><i>b</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>boolean </b><i>relative</i><b>,</b>
<b>boolean </b><i>refresh</i><b>);</b></pre> </dd> 
<dt><b>void positionCDKButton (</b></dt> 
<dd> <pre><b>CDKBUTTON *</b><i>b</i><b>);</b></pre> </dd> 
<dt><b>void waitCDKButton (</b></dt> 
<dd> <pre><b>CDKBUTTON *</b><i>button</i><b>,</b>
<b>char </b><i>key</i><b>);</b></pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The Cdk button widget displays a message string and executes a callback when the user presses enter or space. As such, it is only useful on a screen that is being managed by some external screen traversal engine such as <b>traverseCDKScreen()</b>. The button will be highlighted when the widget has the focus. The following functions create or manipulate the Cdk button widget.</p> <h2>AVAILABLE FUNCTIONS</h2>
<dl> 
<dt><b>activateCDKButton</b></dt> 
<dd>activates the button widget and lets the user interact with the widget.</dd>
</dl> <ul> <li>The parameter <b>button</b> is a pointer to a non-NULL button widget.</li> <li>If the <b>actions</b> parameter is passed with a non-NULL value, the characters in the array will be injected into the widget.</li>
</ul>
<dl> 
 
<dd>To activate the widget interactively pass in a <i>NULL</i> pointer for <b>actions</b>.</dd>
<dd>If the character entered into this widget is <i>RETURN</i> or <i>TAB</i> then this function will return a value from 0 to the number of buttons -1, representing the button selected. It will also set the widget data <i>exitType</i> to <i>vNORMAL</i>.</dd> 
 
<dd>If the character entered into this widget was <i>ESCAPE</i> then the widget will return a value of -1 and the widget data <i>exitType</i> will be set to <i>vESCAPE_HIT</i>.</dd></dl>
<dl> 
<dt><b>destroyCDKButton</b></dt> 
<dd>removes the widget from the screen and frees up any memory the object used.</dd> 
<dt><b>drawCDKButton</b></dt> 
<dd>draws the button widget on the screen.</dd>
<dd>If the <b>box</b> parameter is true, the widget is drawn with a box.</dd></dl>
<dl> 
<dt><b>eraseCDKButton</b></dt> 
<dd>removes the widget from the screen. This does <i>NOT</i> destroy the widget.</dd> 
<dt><b>getCDKButtonBox</b></dt> 
<dd>returns true if the widget will be drawn with a box around it.</dd> 
<dt><b>getCDKButtonMessage</b></dt> 
<dd>returns the contents of the button widget.</dd> 
<dt><b>injectCDKButton</b></dt> 
<dd>injects a single character into the widget.</dd>
</dl> <ul> <li>The parameter <b>button</b> is a pointer to a non-NULL button widget.</li> <li>The parameter <b>character</b> is the character to inject into the widget.</li>
</ul> <dl> 
 
<dd>The return value and side-effect (setting the widget data <i>exitType</i>) depend upon the injected character:</dd>
</dl> <dl> 
<dt><i>RETURN</i> or <i>TAB</i></dt> 
<dd>this function returns 0, representing the button selected. The widget data <i>exitType</i> is set to <i>vNORMAL</i>.</dd> 
<dt><i>ESCAPE</i></dt> 
<dd>the function returns -1. The widget data <i>exitType</i> is set to <i>vESCAPE_HIT</i>.</dd> 
<dt>Otherwise</dt> 
<dd>unless modified by preprocessing, postprocessing or key bindings, the function returns -1. The widget data <i>exitType</i> is set to <i>vEARLY_EXIT</i>.</dd>
</dl> <dl> 
<dt><b>moveCDKButton</b></dt> 
<dd>moves the given widget to the given position.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The parameters <b>xpos</b> and <b>ypos</b> are the new position of the widget.</dd>
<dd>The parameter <b>xpos</b> may be an integer or one of the pre-defined values <i>TOP</i>, <i>BOTTOM</i>, and <i>CENTER</i>.</dd> 
 
<dd>The parameter <b>ypos</b> may be an integer or one of the pre-defined values <i>LEFT</i>, <i>RIGHT</i>, and <i>CENTER</i>.</dd> 
 
<dd>The parameter <b>relative</b> states whether the <b>xpos</b>/<b>ypos</b> pair is a relative move or an absolute move.</dd> 
 
<dd>For example, if <b>xpos</b> = 1 and <b>ypos</b> = 2 and <b>relative</b> = <b>TRUE</b>, then the widget would move one row down and two columns right. If the value of <b>relative</b> was <b>FALSE</b>, then the widget would move to the position (1,2).</dd> 
 
<dd>Do not use the values <i>TOP</i>, <i>BOTTOM</i>, <i>LEFT</i>, <i>RIGHT</i>, or <i>CENTER</i> when <b>relative</b> = <i>TRUE</i>. (weird things may happen).</dd></dl>
<dl> 
<dt>•</dt> 
<dd>The final parameter <b>refresh</b> is a boolean value which states whether the widget will get refreshed after the move.</dd>
</dl> <dl> 
<dt><b>newCDKButton</b></dt> 
<dd>creates a pointer to a buttonbox widget. Parameters:</dd>
</dl> <ul> <li>The <b>screen</b> parameter is the screen you wish this widget to be placed in.</li> <li><b>xpos</b> controls the placement of the object along the horizontal axis. It may be an integer or one of the pre-defined values <i>LEFT</i>, <i>RIGHT</i>, and <i>CENTER</i>.</li> <li><b>ypos</b> controls the placement of the object along the vertical axis. It be an integer or one of the pre-defined values <i>TOP</i>, <i>BOTTOM</i>, and <i>CENTER</i>.</li> <li><b>message</b> is the message to display in the button window, formatted as described in <i>cdk_display</i>.</li> <li><b>callback</b> is an optional pointer to a callback function that will be executed when the user activates the button by pressing space or enter.</li> <li><b>box</b> is true if the widget should be drawn with a box around it.</li> <li><b>shadow</b> turns the shadow on or off around this widget.</li>
</ul> <dl> 
 
<dd>If the widget could not be created then a <i>NULL</i> pointer is returned.</dd>
</dl>
<dl> 
<dt><b>positionCDKButton</b></dt> 
<dd>allows the user to move the widget around the screen via the cursor/keypad keys. See <b>cdk_position (3)</b> for key bindings.</dd> 
<dt><b>setCDKButton</b></dt> 
<dd>lets the programmer modify certain elements of an existing buttonbox widget.</dd>
<dd>The parameter names correspond to the same parameter names listed in the <b>newCDKButton</b> function.</dd></dl>
<dl> 
<dt><b>setCDKButtonBackgroundAttrib</b></dt> 
<dd>sets the background attribute of the widget.</dd>
<dd>The parameter <b>attribute</b> is a curses attribute, e.g., A_BOLD.</dd></dl>
<dl> 
<dt><b>setCDKButtonBackgroundColor</b></dt> 
<dd>sets the background color of the widget.</dd>
<dd>The parameter <b>color</b> is in the format of the Cdk format strings. (See <i>cdk_display</i>).</dd></dl>
<dl> 
<dt><b>setCDKButtonBox</b></dt> 
<dd>sets true if the widget will be drawn with a box around it.</dd> 
<dt><b>setCDKButtonBoxAttribute</b></dt> 
<dd>sets the attribute of the box.</dd> 
<dt><b>setCDKButtonHorizontalChar</b></dt> 
<dd>sets the horizontal drawing character for the box to the given character.</dd> 
<dt><b>setCDKButtonLLChar</b></dt> 
<dd>sets the lower left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKButtonLRChar</b></dt> 
<dd>sets the lower right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKButtonMessage</b></dt> 
<dd>This sets the contents of the label widget.</dd> 
<dt><b>setCDKButtonULChar</b></dt> 
<dd>sets the upper left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKButtonURChar</b></dt> 
<dd>sets the upper right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKButtonVerticalChar</b></dt> 
<dd>sets the vertical drawing character for the box to the given character.</dd>
</dl> <h2>BUGS</h2>
<p>Changing the Box attribute after the widget has been created probably does not work right. None of the positioning/movement code has been tested.</p> <h2>AUTHORS</h2>
<p>Grant Edwards, Aspen Research Corporation</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cdk/">cdk</a></b>(3), <b><a href="/docs/linux/man/3-cdk_binding/">cdk_binding</a></b>(3), <b><a href="/docs/linux/man/3-cdk_display/">cdk_display</a></b>(3), <b><a href="/docs/linux/man/3-cdk_position/">cdk_position</a></b>(3), <b><a href="/docs/linux/man/3-cdk_process/">cdk_process</a></b>(3), <b><a href="/docs/linux/man/3-cdk_screen/">cdk_screen</a></b>(3), <b><a href="/docs/linux/man/3-cdk_traverse/">cdk_traverse</a></b>(3)</p>

---
title: "setCDKMarqueeBackgroundAttrib(3)"
name: "setcdkmarqueebackgroundattrib"
section: "3"
letter: "s"
url: "/docs/linux/man/3-setcdkmarqueebackgroundattrib/"
description: "cdk_marquee – Cdk marquee widget"
---

<p>cdk_marquee – <i>Cdk</i> marquee widget</p> <h2>SYNOPSIS</h2>
<p>cc [ flag ... ] file ... -lcdk [ library ... ]</p><pre><code>#include &lt;cdk.h&gt;</code></pre><dl> 
<dt><b>int activateCDKMarquee (</b></dt> 
<dd> <pre><b>CDKMARQUEE *</b><i>marquee</i><b>,</b>
<b>const char *</b><i>message</i><b>,</b>
<b>int </b><i>delay</i><b>,</b>
<b>int </b><i>repeat</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void deactivateCDKMarquee (</b></dt> 
<dd> <pre><b>CDKMARQUEE *</b><i>marquee</i><b>);</b></pre> </dd> 
<dt><b>void destroyCDKMarquee (</b></dt> 
<dd> <pre><b>CDKMARQUEE *</b><i>marquee</i><b>);</b></pre> </dd> 
<dt><b>void drawCDKMarquee (</b></dt> 
<dd> <pre><b>CDKMARQUEE *</b><i>marquee</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void eraseCDKMarquee (</b></dt> 
<dd> <pre><b>CDKMARQUEE *</b><i>marquee</i><b>);</b></pre> </dd> 
<dt><b>boolean getCDKMarqueeBox (</b></dt> 
<dd> <pre><b>CDKMENTRY *</b><i>mentry</i><b>);</b></pre> </dd> 
<dt><b>void moveCDKMarquee (</b></dt> 
<dd> <pre><b>CDKMARQUEE *</b><i>marquee</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>boolean </b><i>relative</i><b>,</b>
<b>boolean </b><i>refresh</i><b>);</b></pre> </dd> 
<dt><b>CDKMARQUEE *newCDKMarquee (</b></dt> 
<dd> <pre><b>CDKSCREEN *</b><i>cdkscreen</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>int </b><i>fieldWidth</i><b>,</b>
<b>boolean </b><i>box</i><b>,</b>
<b>boolean </b><i>shadow</i><b>);</b></pre> </dd> 
<dt><b>void positionCDKMarquee (</b></dt> 
<dd> <pre><b>CDKMARQUEE *</b><i>marquee</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMarqueeBackgroundAttrib (</b></dt> 
<dd> <pre><b>CDKMARQUEE *</b><i>marquee</i><b>,</b>
<b>chtype </b><i>attribute</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMarqueeBackgroundColor (</b></dt> 
<dd> <pre><b>CDKMARQUEE *</b><i>marquee</i><b>,</b>
<b>const char * </b><i>color</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMarqueeBox (</b></dt> 
<dd> <pre><b>CDKMENTRY *</b><i>mentry</i><b>,</b>
<b>boolean </b><i>boxWidget</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMarqueeBoxAttribute (</b></dt> 
<dd> <pre><b>CDKMARQUEE *</b><i>marquee</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMarqueeHorizontalChar (</b></dt> 
<dd> <pre><b>CDKMARQUEE *</b><i>marquee</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMarqueeLLChar (</b></dt> 
<dd> <pre><b>CDKMARQUEE *</b><i>marquee</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMarqueeLRChar (</b></dt> 
<dd> <pre><b>CDKMARQUEE *</b><i>marquee</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMarqueeULChar (</b></dt> 
<dd> <pre><b>CDKMARQUEE *</b><i>marquee</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMarqueeURChar (</b></dt> 
<dd> <pre><b>CDKMARQUEE *</b><i>marquee</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void setCDKMarqueeVerticalChar (</b></dt> 
<dd> <pre><b>CDKMARQUEE *</b><i>marquee</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The Cdk marquee widget creates a pop-up marquee window. The following functions create or manipulate the Cdk marquee widget.</p> <h2>AVAILABLE FUNCTIONS</h2>
<dl> 
<dt><b>activateCDKMarquee</b></dt> 
<dd>activates the marquee widget.</dd>
</dl> <ul> <li>The <b>marquee</b> parameter is a pointer to a defined marquee widget.</li> <li>The <b>delay</b> parameter states how long to wait between movements. This value is highly dependent on each machine the program runs on.</li> <li>The <b>repeat</b> value tells the marquee widget how many times to display the given message.</li> <li>The <b>box</b> option draws the widget with or without a box. This function returns -1 if the message passed is <i>NULL</i>, 0 otherwise.</li>
</ul> <dl> 
<dt><b>deactivateCDKMarquee</b></dt> 
<dd>deactivates the marquee widget.</dd> 
<dt><b>destroyCDKMarquee</b></dt> 
<dd>removes the widget from the screen and frees memory the object used.</dd> 
<dt><b>drawCDKMarquee</b></dt> 
<dd>draws the marquee widget on the screen. If the <b>box</b> parameter is true, the widget is drawn with a box.</dd> 
<dt><b>eraseCDKMarquee</b></dt> 
<dd>removes the widget from the screen. This does <i>NOT</i> destroy the widget.</dd> 
<dt><b>getCDKMarqueeBox</b></dt> 
<dd>returns true if the widget will be drawn with a box around it.</dd> 
<dt><b>moveCDKMarquee</b></dt> 
<dd>moves the given widget to the given position.</dd>
</dl> <ul> <li>The parameters <b>xpos</b> and <b>ypos</b> are the new position of the widget.</li> <li>The parameter <b>xpos</b> may be an integer or one of the pre-defined values <i>TOP</i>, <i>BOTTOM</i>, and <i>CENTER</i>.</li> <li>The parameter <b>ypos</b> may be an integer or one of the pre-defined values <i>LEFT</i>, <i>RIGHT</i>, and <i>CENTER</i>.</li> <li>The parameter <b>relative</b> states whether the <b>xpos</b>/<b>ypos</b> pair is a relative move or an absolute move.</li>
</ul>
<dl> 
 
<dd>For example, if <b>xpos</b> = 1 and <b>ypos</b> = 2 and <b>relative</b> = <b>TRUE</b>, then the widget would move one row down and two columns right. If the value of <b>relative</b> was <b>FALSE</b>, then the widget would move to the position (1,2).</dd> 
 
<dd>Do not use the values <i>TOP</i>, <i>BOTTOM</i>, <i>LEFT</i>, <i>RIGHT</i>, or <i>CENTER</i> when <b>relative</b> = <i>TRUE</i>. (weird things may happen).</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>The final parameter <b>refresh</b> is a boolean value which states whether the widget will get refreshed after the move.</dd>
</dl> <dl> 
<dt><b>newCDKMarquee</b></dt> 
<dd>creates a marquee widget and returns a pointer to it. Parameters:</dd>
</dl> <dl> 
<dt><b>screen</b></dt> 
<dd>is the screen you wish this widget to be placed in.</dd> 
<dt><b>xpos</b></dt> 
<dd>controls the placement of the object along the horizontal axis. It may be an integer or one of the pre-defined values <i>LEFT</i>, <i>RIGHT</i>, and <i>CENTER</i>.</dd> 
<dt><b>ypos</b></dt> 
<dd>controls the placement of the object along the vertical axis. It may be an integer or one of the pre-defined values <i>TOP</i>, <i>BOTTOM</i>, and <i>CENTER</i>.</dd> 
<dt><b>width</b></dt> 
<dd>controls the width of the field. If you provide a value of zero for the width, the widget uses the width of the screen. If a negative value is provided, then the widget uses the width of the screen less the value provided.</dd> 
<dt><b>shadow</b></dt> 
<dd>turns the shadow on or off around this widget.</dd>
<dd>If the widget could not be created then a <i>NULL</i> pointer is returned.</dd></dl>
<dl> 
<dt><b>positionCDKMarquee</b></dt> 
<dd>allows the user to move the widget around the screen via the cursor/keypad keys. See <b>cdk_position (3)</b> for key bindings.</dd> 
<dt><b>setCDKMarqueeBackgroundAttrib</b></dt> 
<dd>sets the background attribute of the widget. The parameter <b>attribute</b> is a curses attribute, e.g., A_BOLD.</dd> 
<dt><b>setCDKMarqueeBackgroundColor</b></dt> 
<dd>sets the background color of the widget. The parameter <b>color</b> is in the format of the Cdk format strings. For more information see <b><a href="/docs/linux/man/3-cdk_display/">cdk_display</a></b>(3).</dd> 
<dt><b>setCDKMarqueeBox</b></dt> 
<dd>sets whether the widget will be drawn with a box around it.</dd> 
<dt><b>setCDKMarqueeBoxAttribute</b></dt> 
<dd>sets the attribute of the box.</dd> 
<dt><b>setCDKMarqueeHorizontalChar</b></dt> 
<dd>sets the horizontal drawing character for the box to the given character.</dd> 
<dt><b>setCDKMarqueeLLChar</b></dt> 
<dd>sets the lower left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKMarqueeLRChar</b></dt> 
<dd>sets the lower right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKMarqueeULChar</b></dt> 
<dd>sets the upper left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKMarqueeURChar</b></dt> 
<dd>sets the upper right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKMarqueeVerticalChar</b></dt> 
<dd>sets the vertical drawing character for the box to the given character.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cdk/">cdk</a></b>(3), <b><a href="/docs/linux/man/3-cdk_binding/">cdk_binding</a></b>(3), <b><a href="/docs/linux/man/3-cdk_display/">cdk_display</a></b>(3), <b><a href="/docs/linux/man/3-cdk_position/">cdk_position</a></b>(3), <b><a href="/docs/linux/man/3-cdk_screen/">cdk_screen</a></b>(3)</p>

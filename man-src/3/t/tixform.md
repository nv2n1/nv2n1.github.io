---
title: "tixForm(3)"
name: "tixform"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tixform/"
description: "tixForm – Geometry manager based on attachment rules"
---

<p>See the file man.macros.</p>
 <h2>NAME</h2>
<p>tixForm - Geometry manager based on attachment rules</p> <h2>SYNOPSIS</h2>
<pre><code>tixForm option arg ?arg ...?</code></pre><h2>DESCRIPTION</h2>
<p>The <b>tixForm</b> command is used to communicate with the <b>tixForm</b> Geometry Manager, a geometry manager that arranges the geometry of the children in a parent window according to attachment rules. The <b>tixForm</b> geometry manager is very flexible and powerful; it can be used to emulate all the existing features of the Tk packer and placer geometry managers (see <b>pack(n)</b>, <b>place(n)</b>). The <b>tixForm</b> command can have any of several forms, depending on the <i>option</i> argument:</p>
<dl> 
<dt><b>tixForm</b><i> slave </i>?<i>options</i>?</dt> 
<dd>If the first argument to <b>tixForm</b> is a window name (any value starting with ``.''), then the command is processed in the same way as <b>tixForm configure</b>.</dd> 
<dt><b>tixForm check </b><i>master</i></dt> 
<dd>This command checks whether there is circular dependency in the attachments of the master's slaves (see the section <b>CIRCULAR</b> <b>DEPENDENCY</b> below). It returns the Boolean value <b>TRUE</b> if it discover circular dependency and <b>FALSE</b> otherwise.</dd> 
<dt><b>tixForm configure</b><i> slave </i>?<i>-option value ...</i>?</dt> 
<dd>Sets or adjusts the attachment values of the slave window according to the <i>-option value</i> argument pairs.</dd>
</dl> <dl> 
<dt><b>-b</b> <i>attachment</i></dt> 
<dd>Abbreviation for the <b>-bottom</b> option.</dd> 
<dt><b>-bottom</b> <i>attachment</i></dt> 
<dd>Specifies an attachment for the bottom edge of the slave window. The attachment must specied according to the section <b>SPECIFYING</b> <b>ATTACHMENTS</b> below.</dd> 
<dt><b>-bottomspring</b> <i>weight</i></dt> 
<dd>Specifies the weight of the spring at the bottom edge of the slave window. See the section <b>USING SPRINGS</b> below.</dd> 
<dt><b>-bp</b> <i>value</i></dt> 
<dd>Abbreviation for the <b>-padbottom</b> option.</dd> 
<dt><b>-bs</b> <i>weight</i></dt> 
<dd>Abbreviation for the <b>-bottomspring</b> option.</dd> 
<dt><b>-fill</b> <i>master</i></dt> 
<dd>Specifies the fillings when springs are used for this widget. The value must be <b>x</b>, <b>y</b>, <b>both</b> or <b>none</b>.</dd> 
<dt><b>-in</b> <i>master</i></dt> 
<dd>Places the slave window into the specified master window. If the slave was originally in another master window, all attachment values with respect to the original master window are discarded. Even if the attachment values are the same as in the original master window, they need to be specified again. The <b>-in</b> flag, when needed, must appear as the first flag after the name of the slave. Otherwise an error is generated.</dd> 
<dt><b>-l</b> <i>attachment</i></dt> 
<dd>Abbreviation for the <b>-left</b> option.</dd> 
<dt><b>-left</b> <i>attachment</i></dt> 
<dd>Specifies an attachment for the left edge of the slave window. The attachment must specied according to the section <b>SPECIFYING</b> <b>ATTACHMENTS</b> below.</dd> 
<dt><b>-leftspring</b> <i>weight</i></dt> 
<dd>Specifies the weight of the spring at the left edge of the slave window. See the section <b>USING SPRINGS</b> below.</dd> 
<dt><b>-lp</b> <i>value</i></dt> 
<dd>Abbreviation for the <b>-padleft</b> option.</dd> 
<dt><b>-ls</b> <i>weight</i></dt> 
<dd>Abbreviation for the <b>-leftspring</b> option.</dd> 
<dt><b>-padbottom</b> <i>value</i></dt> 
<dd>Specifies the amount of external padding to leave on the bottom side of the slave. The <i>value</i> may have any of the forms acceptable to <b><a href="/docs/linux/man/3-tk_getpixels/">Tk_GetPixels</a>(3)</b>.</dd> 
<dt><b>-padleft</b> <i>value</i></dt> 
<dd>Specifies the amount of external padding to leave on the left side of the slave.</dd> 
<dt><b>-padright</b> <i>value</i></dt> 
<dd>Specifies the amount of external padding to leave on the right side of the slave.</dd> 
<dt><b>-padtop</b> <i>value</i></dt> 
<dd>Specifies the amount of external padding to leave on the top side of the slave.</dd> 
<dt><b>-padx</b> <i>value</i></dt> 
<dd>Specifies the amount of external padding to leave on both the left and the right sides of the slave.</dd> 
<dt><b>-pady</b> <i>value</i></dt> 
<dd>Specifies the amount of external padding to leave on both the top and the bottom sides of the slave.</dd> 
<dt><b>-r</b> <i>attachment</i></dt> 
<dd>Abbreviation for the <b>-right</b> option.</dd> 
<dt><b>-right</b> <i>attachment</i></dt> 
<dd>Specifies an attachment for the right edge of the slave window. The attachment must specied according to the section <b>SPECIFYING</b> <b>ATTACHMENTS</b> below.</dd> 
<dt><b>-rightspring</b> <i>weight</i></dt> 
<dd>Specifies the weight of the spring at the right edge of the slave window. See the section <b>USING SPRINGS</b> below.</dd> 
<dt><b>-rp</b> <i>value</i></dt> 
<dd>Abbreviation for the <b>-padright</b> option.</dd> 
<dt><b>-rs</b> <i>weight</i></dt> 
<dd>Abbreviation for the <b>-rightspring</b> option.</dd> 
<dt><b>-t</b> <i>attachment</i></dt> 
<dd>Abbreviation for the <b>-top</b> option.</dd> 
<dt><b>-top</b> <i>attachment</i></dt> 
<dd>Specifies an attachment for the top edge of the slave window. The attachment must specied according to the section <b>SPECIFYING</b> <b>ATTACHMENTS</b> below.</dd> 
<dt><b>-topspring</b> <i>weight</i></dt> 
<dd>Specifies the weight of the spring at the top edge of the slave window. See the section <b>USING SPRINGS</b> below.</dd> 
<dt><b>-tp</b> <i>value</i></dt> 
<dd>Abbreviation for the <b>-padtop</b> option.</dd> 
<dt><b>-ts</b> <i>weight</i></dt> 
<dd>Abbreviation for the <b>-topspring</b> option.</dd>
</dl> <dl> 
<dt><b>tixForm forget</b><i> slave </i>?<i>slave ...</i>?</dt> 
<dd>Removes each of the slaves from its master and unmaps their windows. The slaves will no longer be managed by tixForm. All attachment values with respect to their master windows are discarded. If another slave is attached to this slave, then the attachment of the other slave will be changed to grid attachment based on its geometry.</dd> 
<dt><b>tixForm grid </b><i>master </i>?<i>x_size y_size</i>?</dt> 
<dd>When <i>x_size</i> and <i>y_size</i> are given, this command returns the number of grids of the master window in a pair of integers of the form {<i>x_size y_size</i>}. When both <i>x_size</i> and <i>y_size</i> are given, this command changes the number of horizontal and vertical grids on the master window.</dd> 
<dt><b>tixForm info</b><i> slave</i> ?<i>option</i>?</dt> 
<dd>Queries the attachment options of a slave window. <i>option</i> can be any of the options accepted by the <b>tixForm configure</b> command. If <i>option</i> is given, only the value of that option is returned. Otherwise, this command returns a list whose elements are the current configuration state of the slave given in the same <i>option-value</i> form that might be specified to <b>tixForm configure</b>. The first two elements in this list list are &quot;<b>-in</b><i> master</i>&quot; where <i>master</i> is the slave's master window.</dd> 
<dt><b>tixForm slaves </b><i>master</i></dt> 
<dd>Returns a list of all of the slaves for the master window. The order of the slaves in the list is the same as their order in the packing order. If master has no slaves then an empty string is returned.</dd>
</dl> <h2>SPECIFYING ATTACHMENTS</h2>
<p>One can specify an attachment for each side of a slave window managed by tixForm. An attachment is specified in the the form &quot;-<i>side</i> {<i>anchor_point</i> <i>offset</i>}&quot;. -<i>side</i> can be one of <b>-top</b>, <b>-bottom</b>, <b>-left</b> or <b>-right</b>.</p>
<p><i>Offset</i> is given in screen units (i.e. any of the forms acceptable to <b>Tk_GetPixels</b>). A positive offset indicates shifting to a position to the right or bottom of an anchor point. A negative offset indicates shifting to a position to the left or top of an anchor point.</p>
<p><i>Anchor_point</i> can be given in one of the following forms:</p> <dl> 
<dt><b>Grid Attachment</b></dt> 
<dd>The master window is divided into a number of horizontal and vertical grids. By default the master window is divided into 100x100 grids; the number of grids can be adjusted by the <b>tixForm grid</b> command. A grid attachment anchor point is given by a <b>%</b> sign followed by an <b>integer</b> value. For example, <b>%0</b> spceifies the first grid line (the top or left edge of the master window). <b>%100</b> spceifies the last grid line (the bottom or right edge of the master window).</dd> 
<dt><b>Opposite Side Attachment</b></dt> 
<dd>Opposite attachment specifies an anchor point located on the <b>opposite</b> side of another slave widget, which must be managed by tixForm in the same master window. An opposite attachment anchor point is given by the name of another widget. For example, &quot;tixForm .b -top {.a 0}&quot; attaches the <b>top</b> side of the widget <b>.b</b> to the <b>bottom</b> of the widget <b>.a</b>.</dd> 
<dt><b>Parallel Side Attachment</b></dt> 
<dd>Opposite attachment specifies an anchor point located on the <b>same</b> side of another slave widget, which must be managed by tixForm in the same master window. An parallel attachment anchor point is given by the sign <b>&amp;</b> follwed by the name of another widget. For example, &quot;tixForm .b -top {&amp;.a 0}&quot; attaches the <b>top</b> side of the widget <b>.b</b> to the <b>top</b> of the widget <b>.a</b>, making the <b>top</b> sides of these two widgets at the same vertical position in their parent window.</dd> 
<dt><b>No Attachment</b></dt> 
<dd>Specifies a side of the slave to be attached to nothing, indicated by the keyword <b>none</b>. When the <b>none</b> anchor point is given, the offser must be zero. <p>When a side of a slave is attached to <b>{none 0}</b>, the position of this side is calculated by the position of the other side and the natural size of the slave. For example, if a the <b>left</b> side of a widget is attached to <b>{%0 100}</b>, its <b>right</b> side attached to <b>{none 0}</b>, and the natural size of the widget is <b>50</b> pixels, the <b>right</b> side of the widget will be positioned at pixel <b>{%0</b> <b>149}</b>.</p> <p>When both <b>-top</b> and <b>-bottom</b> are attached to <b>none</b>, then by default <b>-top</b> will be attached to <b>{%0 0}</b>. When both <b>-left</b> and <b>-right</b> are attached to none, then by default <b>-left</b> will be attached to <b>{%0 0}</b>.</p> </dd>
</dl> <p>Shifting effects can be achieved by specifying a non-zero offset with an anchor point. In the following example, the <b>top</b> side of widget <b>.b</b> is attached to the <b>bottom</b> of <b>.a</b>; hence <b>.b</b> always appears below <b>.a</b>. Also, the left edge of <b>.b</b> is attached to the <b>left</b> side of <b>.a</b> with a 10 pixel offest. Therefore, the <b>left</b> edge of <b>.b</b> is always shifted 10 pixels to the right of <b>.a</b>'s <b>left</b> edge:</p>
<p>tixForm .b -left {.a 10} -top {.a 0}</p>
<p><b>ABBREVIATIONS:</b> Certain abbreviations can be made on the attachment specifications: First an offset of zero can be omitted. Thus, the following two lines are equivalent:</p>
<p>tixForm .b -top {.a 0} -right {%100 0} tixForm .b -top {.a} -right {%100}</p>
<p>Also, because of the way TCL handles lists, when you omit the offset, you can also leave out the braces. So you can further simplify the above to:</p>
<p>tixForm .b -top .a -right %100</p>
<p>In the second case, when the anchor point is omitted, the offset must be given. A default anchor point is chosen according to the value of the offset. If the anchor point is <b>0</b> or positive, the default anchor point %0 is used; thus, &quot;tixForm .b -top 15&quot; attaches the top edge of <b>.b</b> to a position 15 pixels below the top edge of the master window. If the anchor point is &quot;<b>-0</b>&quot; or negative, the default anchor point <b>%100</b> is used; thus, &quot;tixForm .a -right -2&quot; attaches the right edge of <b>.a</b> to a position 2 pixels to the left of the master window's <b>right</b> edge. An further example below shows a command with its equivalent abbreviation. tixForm .b -top {%0 10} -bottom {%100 0} tixForm .b -top 10 -bottom -0</p> <h2>USING SPRINGS</h2>
<p>To be written.</p> <h2>ALGORITHM OF TIXFORM</h2>
<p>TixForm starts with any slave in the list of slaves of the master window. Then it tries to determine the position of each side of the slave.</p>
<p>If the attachment of a side of the slave is grid attachment, the position of the side is readily determined.</p>
<p>If the attachment of this side is <b>none</b>, then tixForm tries to determine the position of the opposite side first, and then use the position of the opposite side and the natural size of the slave to determine the position of this side.</p>
<p>If the attachment is opposite or parallel widget attachments, then tixForm tries to determine the positions of the other widget first, and then use the positions of the other widget and the natural size of the slave determine the position of this side. This recursive algorithmis carried on until the positions of all slaves are determined.</p> <h2>CIRCULAR DEPENDENCY</h2>
<p>The algorithm of tixForm will fail if a circular dependency exists in the attachments of the slaves. For example:</p>
<p>tixForm .c -left .b tixForm .b -right .c</p>
<p>In this example, the position of the left side of <b>.b</b> depends on the right side of <b>.c</b>, which in turn depends on the left side of <b>.b</b>.</p>
<p>When a circular dependency is discovered during the execution of the tixForm algorithm, tixForm will generate a background error and the geometry of the slaves are undefined (and will be arbitrary). Notice that tixForm only executes the algorithm when the specification of the slaves' attachments is complete. Therefore, it allows intermediate states of circular dependency during the specification of the slaves' attachments. Also, unlike the Motif Form manager widget, tixForm defines circular dependency as &quot;<i>dependency in the same</i> <i>dimension</i>&quot;. Therefore, the following code fragment will does not have circular dependency because the two widgets do not depend on each other in the same dimension (<b>.b</b> depends <b>.c</b> in the horizontal dimension and <b>.c</b> depends on <b>.b</b> in the vertical dimension):</p>
<p>tixForm .b -left .c tixForm .c -top .b</p> <h2>BUGS</h2>
<p>Springs have not been fully implemented yet.</p> <h2>KEYWORDS</h2>
<p>Tix(n), Form, Geometry Management</p>

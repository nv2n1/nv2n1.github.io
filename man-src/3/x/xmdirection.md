---
title: "xmdirection(3)"
name: "xmdirection"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmdirection/"
description: "XmDirection – Data type for the direction of widget components \"XmDirection\" \"data types\" \"XmDirection\""
---

<p><b>XmDirection</b> – Data type for the direction of widget components &quot;XmDirection&quot; &quot;data types&quot; &quot;XmDirection&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>XmDirection</b> is the data type specifying the direction in which the system displays subwidgets, children of widgets, or other visual components that are to be laid out. This data type also affects traversal order within tab groups.</p>
<p><b>XmDirection</b> is implemented as an unsigned char bit mask. The horizontal and vertical directions can be specified independent of each other. <b>XmDirection</b> also specifies the precedence of the horizontal and vertical directions relative to each other. For example, a value of <b>XmRIGHT_TO_LEFT_TOP_TO_BOTTOM</b> lays out a component horizontally from right to left first, then vertically top to bottom.</p>
<p><b>XmDirection</b> provides the following masks, each of which corresponds to a particular bit in <b>XmDirection</b>:</p>
<dl> 
<dt> •</dt> 
<dd><b>XmRIGHT_TO_LEFT_MASK</b></dd> 
<dt> •</dt> 
<dd><b>XmLEFT_TO_RIGHT_MASK</b></dd> 
<dt> •</dt> 
<dd><b>XmTOP_TO_BOTTOM_MASK</b></dd> 
<dt> •</dt> 
<dd><b>XmBOTTOM_TO_TOP_MASK</b></dd> 
<dt> •</dt> 
<dd><b>XmPRECEDENCE_HORIZ_MASK</b></dd> 
<dt> •</dt> 
<dd><b>XmPRECEDENCE_VERT_MASK</b></dd>
</dl>
<p>In addition to the preceding single bit masks, <b>XmDirection</b> also provides the following multiple bit masks. These multiple bit masks are particularly useful as arguments to <b>XmDirectionMatchPartial</b>:</p>
<dl> 
<dt> •</dt> 
<dd><b>XmHORIZONTAL_MASK</b></dd> 
<dt> •</dt> 
<dd><b>XmPRECEDENCE_MASK</b></dd> 
<dt> •</dt> 
<dd><b>XmVERTICAL_MASK</b></dd>
</dl>
<p>Motif also provides the following enumerated constants for specifying various combinations of directions:</p>
<dl> 
<dt><b>XmRIGHT_TO_LEFT_TOP_TO_BOTTOM</b></dt> 
<dd>Specifies that the components are laid out from right to left first, then top to bottom.</dd> 
<dt><b>XmLEFT_TO_RIGHT_TOP_TO_BOTTOM</b></dt> 
<dd>Specifies that the components are laid out from left to right first, then top to bottom.</dd> 
<dt><b>XmRIGHT_TO_LEFT_BOTTOM_TO_TOP</b></dt> 
<dd>Specifies that the components are laid out from right to left first, then bottom to top.</dd> 
<dt><b>XmLEFT_TO_RIGHT_BOTTOM_TO_TOP</b></dt> 
<dd>Specifies that the components are laid out from left to right first, then bottom to top.</dd> 
<dt><b>XmTOP_TO_BOTTOM_RIGHT_TO_LEFT</b></dt> 
<dd>Specifies that the components are laid out from top to bottom first, then right to left.</dd> 
<dt><b>XmTOP_TO_BOTTOM_LEFT_TO_RIGHT</b></dt> 
<dd>Specifies that the components are laid out from top to bottom first, then left to right.</dd> 
<dt><b>XmBOTTOM_TO_TOP_RIGHT_TO_LEFT</b></dt> 
<dd>Specifies that the components are laid out from bottom to top first, then right to left.</dd> 
<dt><b>XmBOTTOM_TO_TOP_LEFT_TO_RIGHT</b></dt> 
<dd>Specifies that the components are laid out from bottom to top first, then left to right.</dd> 
<dt><b>XmTOP_TO_BOTTOM</b></dt> 
<dd>Specifies that the components are laid out from top to bottom. If horizontal direction is important, do not use this constant.</dd> 
<dt><b>XmBOTTOM_TO_TOP</b></dt> 
<dd>Specifies that the components are laid out from bottom to top. If horizontal direction is important, do not use this constant.</dd> 
<dt><b>XmDEFAULT_DIRECTION</b></dt> 
<dd>Specifies that the components are laid out according to the default direction. (This constant is primarily for widget writers.)</dd> 
<dt><b>XmLEFT_TO_RIGHT</b></dt> 
<dd>Specifies that the components are laid out from left to right. If vertical direction is important, do not use this constant.</dd> 
<dt><b>XmRIGHT_TO_LEFT</b></dt> 
<dd>Specifies that the components are laid out from right to left. If vertical direction is important, do not use this constant.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmdirectionmatch/">XmDirectionMatch</a></b>(3), <b><a href="/docs/linux/man/3-xmdirectionmatchpartial/">XmDirectionMatchPartial</a></b>(3), <b><a href="/docs/linux/man/3-xmdirectiontostringdirection/">XmDirectionToStringDirection</a></b>(3), <b><a href="/docs/linux/man/3-xmstring/">XmString</a></b>(3), <b><a href="/docs/linux/man/3-xmstringdirection/">XmStringDirection</a></b>(3), and <b><a href="/docs/linux/man/3-xmstringdirectiontodirection/">XmStringDirectionToDirection</a></b>(3).</p>

---
title: "setCDKObjectBackgroundColor(3)"
name: "setcdkobjectbackgroundcolor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-setcdkobjectbackgroundcolor/"
description: "cdk_objs – Cdk object-support functions"
---

<p>cdk_objs – <i>Cdk</i> object-support functions</p> <h2>SYNOPSIS</h2>
<p>cc [ flag ... ] file ... -lcdk [ library ... ]</p><dl> 
<dt><b>void cleanCdkTitle (</b></dt> 
<dd> <pre><b>CDKOBJS *</b><i>obj</i><b>);</b></pre> </dd> 
<dt><b>void drawCdkTitle (</b></dt> 
<dd> <pre><b>WINDOW *</b><i>window</i><b>,</b>
<b>CDKOBJS *</b><i>object</i><b>);</b></pre> </dd> 
<dt><b>char * getCdkTitle (</b></dt> 
<dd> <pre><b>CDKOBJS *</b><i>obj</i><b>);</b></pre> </dd> 
<dt><b>void positionCDKObject (</b></dt> 
<dd> <pre><b>CDKOBJS *</b><i>object</i><b>,</b>
<b>WINDOW *</b><i>win</i><b>);</b></pre> </dd> 
<dt><b>void setCDKObjectBackgroundColor (</b></dt> 
<dd> <pre><b>CDKOBJS *</b><i>object</i><b>,</b>
<b>const 3char *</b><i>color</i><b>);</b></pre> </dd> 
<dt><b>void setCDKObjectPostProcess (</b></dt> 
<dd> <pre><b>CDKOBJS *</b><i>object</i><b>,</b>
<b>PROCESSFN </b><i>func</i><b>,</b>
<b>void *</b><i>data</i><b>);</b></pre> </dd> 
<dt><b>void setCDKObjectPreProcess (</b></dt> 
<dd> <pre><b>CDKOBJS *</b><i>object</i><b>,</b>
<b>PROCESSFN </b><i>func</i><b>,</b>
<b>void *</b><i>data</i><b>);</b></pre> </dd> 
<dt><b>void setCdkExitType(</b></dt> 
<dd> <pre><b>CDKOBJS *</b><i>obj</i><b>,</b>
<b>EExitType *</b><i>type</i><b>,</b>
<b>chtyp </b><i>ch</i><b>);</b></pre> </dd> 
<dt><b>int setCdkTitle (</b></dt> 
<dd> <pre><b>CDKOBJS *</b><i>obj</i><b>,</b>
<b>const char *</b><i>title</i><b>,</b>
<b>int </b><i>boxWidth</i><b>);</b></pre> </dd> 
<dt><b>bool validCDKObject (</b></dt> 
<dd> <pre><b>CDKOBJS *</b><i>obj</i><b>);</b></pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Cdk is written in ANSI C, which has &quot;no&quot; object support. Most of the object support in Cdk is done using macros and a small number of types which hold object information:</p> <dl> 
<dt>CDKFUNCS</dt> 
<dd>contains the function pointers for common methods of the widgets. It is separate from CDKOBJS because it is compiled into each widget's C code (see the DeclareCDKObjects() and DeclareSetXXchar() macros. The widget instances point to a single copy of CDKFUNCS for each widget.</dd> 
<dt>CDKOBJS</dt> 
<dd>Holds data common to all objects (widget instances). It appears first in each widget's struct to allow Cdk to use generic functions in binding.c, cdkscreen.c, position.c, etc.</dd>
</dl>  <h2>AVAILABLE FUNCTIONS</h2>
<p>The functions declared in &lt;cdk_objs.h&gt; are used in situations where the expressions are too complex for a macro.</p>
<dl> 
<dt><b>cleanCdkTitle</b></dt> 
<dd>Remove storage for the widget's title.</dd> 
<dt><b>drawCdkTitle</b></dt> 
<dd>Draw the widget's title.</dd> 
<dt><b>getCdkTitle</b></dt> 
<dd>Returns the widget's title as a string. Colors are encoded as described in <b><a href="/docs/linux/man/3-cdk_display/">cdk_display</a></b>(3). The lines of text in a multi-line title are separated by “&lt;#10&gt;” markers (an encoded <i>newline</i>).</dd> 
<dt><b>positionCDKObject</b></dt> 
<dd>This allows the user to use the cursor keys to adjust the position of the widget.</dd> 
<dt><b>setCDKObjectBackgroundColor</b></dt> 
<dd>Set the background color of the widget.</dd> 
<dt><b>setCDKObjectPostProcess</b></dt> 
<dd>Set data for postprocessing.</dd> 
<dt><b>setCDKObjectPreProcess</b></dt> 
<dd>Set data for preprocessing.</dd> 
<dt><b>setCdkExitType</b></dt> 
<dd>Set the object's exit-type based on the input. The <b>.exitType</b> field should have been part of the CDKOBJS struct, but it is used too pervasively in Cdk4 applications to move.</dd> 
<dt><b>setCdkTitle</b></dt> 
<dd>Set the widget's title.</dd> 
<dt><b>validCDKObject</b></dt> 
<dd>Returns true if a &quot;new&quot; was done on the object but no &quot;destroy&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cdk_binding/">cdk_binding</a></b>(3), <b><a href="/docs/linux/man/3-cdk_display/">cdk_display</a></b>(3), <b><a href="/docs/linux/man/3-cdk_process/">cdk_process</a></b>(3).</p>

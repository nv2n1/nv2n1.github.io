---
title: "smiRenderValue(3)"
name: "smirendervalue"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smirendervalue/"
description: "smiRenderOID, smiRenderValue, smiRenderNode, smiRenderType – SMI data and MIB data rendering routines"
---

<p>smiRenderOID, smiRenderValue, smiRenderNode, smiRenderType – SMI data and MIB data rendering routines</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;smi.h&gt;
char *smiRenderOID(unsigned int oidlen, SmiSubid *oid, int flags);
char *smiRenderValue(SmiValue *smiValuePtr, SmiType *smiTypePtr, int flags);
char *smiRenderNode(SmiNode *smiNodePtr, int flags);
char *smiRenderType(SmiType *smiTypePtr, int flags);</code></pre><h2>DESCRIPTION</h2>
<p>These functions provide can be used to render OIDs, values of MIB data, or names of MIB nodes or types.</p>
<p>The <b>smiRenderOID()</b> function renders an OID given by its length <i>oidlen</i> and its array of sub-identifiers <i>oid*</i>. The <i>flags</i> can be used to control the resulting format, see FORMATS below.</p>
<p>The <b>smiRenderValue()</b> function renders a MIB data value given by <i>smiValuePtr</i>. An underlying type <i>smiTypePtr</i> may be supplied to support a more human friendly rendering. The <i>flags</i> can be used to control the resulting format, see FORMATS below.</p>
<p>The <b>smiRenderNode()</b> function renders the name of a node given by <i>smiNodePtr</i>. The <i>flags</i> can be used to control the resulting format, see FORMATS below.</p>
<p>The <b>smiRenderType()</b> function renders the name of a type given by <i>smiTypePtr</i>. The <i>flags</i> can be used to control the resulting format, see FORMATS below.</p> <h2>FORMATS</h2>
<p>Each of these functions gets a last argument named <i>flags</i>. This is a logcially or-ed set of flags that can be used to control the format of the rendered items:</p>
<dl> 
<dt><b>SMI_RENDER_NUMERIC</b></dt> 
<dd>Allow numeric representation (default).</dd> 
<dt><b>SMI_RENDER_NAME</b></dt> 
<dd>Allow a representation by name(s) if possible.</dd> 
<dt><b>SMI_RENDER_QUALIFIED</b></dt> 
<dd>In case of a name representation, force a module prefix, e.g. IF-MIB::ifIndex instead of just ifIndex.</dd> 
<dt><b>SMI_RENDER_FORMAT</b></dt> 
<dd>In case of <i>smiRenderValue()</i>, force the application of a format specification (e.g. an SMIv2 DISPLAY-HINT) of an underlying type if the <i>smiTypePtr</i> argument is not NULL and this type contains such a format specification.</dd> 
<dt><b>SMI_RENDER_PRINTABLE</b></dt> 
<dd>In case of octet string value rendering, force a printable representation if all octets of the octet string are printable.</dd> 
<dt><b>SMI_RENDER_UNKNOWN</b></dt> 
<dd>Force the return of a string containing SMI_LABEL_UNKNOWN (&quot;&lt;unknown&gt;&quot;), if the rendering would fail. This way, the only condition where NULL can be returned is the lack of memory.</dd> 
<dt><b>SMI_RENDER_ALL</b></dt> 
<dd>Apply a combination of all these flags. This supports the (hopefully) most human friendly representations.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>All of these functions return a string, if successful, or NULL in case of a rendering failure. See also the <b>SMI_RENDER_UNKNOWN</b> flag above.</p> <h2>SEE ALSO</h2>
<p><b>libsmi</b>(3), <b>smi.h</b></p> <h2>AUTHOR</h2>
<p>(C) 2002 Frank Strauss, TU Braunschweig, Germany &lt;strauss@ibr.cs.tu-bs.de&gt;</p>

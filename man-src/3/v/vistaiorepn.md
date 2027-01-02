---
title: "VistaIORepn(3)"
name: "vistaiorepn"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaiorepn/"
description: "VistaIORepnName, VistaIORepnSize, etc. – obtain information about a type's representation"
---

<p>VistaIORepnName, VistaIORepnSize, etc. – obtain information about a type's representation</p> <h2>SYNOPSIS</h2>
<pre><code>typedef enum {
</code></pre><p>VistaIOUnknownRepn, VistaIOBitRepn, VistaIOUByteRepn, VistaIOSByteRepn, VistaIOShortRepn, VistaIOLongRepn, VistaIOFloatRepn, VistaIODoubleRepn, VistaIOAttrListRepn, VistaIOBooleanRepn, VistaIOBundleRepn, VistaIOListRepn, VistaIOPointerRepn, VistaIOStringRepn, VistaIOEdgesRepn, VistaIOImageRepn</p><pre><code>} VistaIORepnKind;
VistaIOBoolean VistaIOIsFloatPtRepn (VistaIORepnKind repn)
VistaIOBoolean VistaIOIsIntegerRepn (VistaIORepnKind repn)
VistaIOStringConst VistaIORepnName (VistaIORepnKind repn)
VistaIODouble VistaIORepnMaxValue (VistaIORepnKind repn)
VistaIODouble VistaIORepnMinValue (VistaIORepnKind repn)
int VistaIORepnPrecision (VistaIORepnKind repn)
size_t VistaIORepnSize (VistaIORepnKind repn)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>repn</i></dt> 
<dd>Specifies the data type about which information is sought.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>These macros return information about Vista data types, each of which is identified by one of the <b>VistaIORepnKind</b> series of integer codes.</p>
<p><b>VistaIOIsFloatPtRepn</b> returns <small><b>TRUE</b></small> if <i>repn</i> is <b>VistaIOFloatRepn</b> or <b>VistaIODoubleRepn</b>.</p>
<p><b>VistaIOIsIntegerRepn</b> returns <small><b>TRUE</b></small> if <i>repn</i> is <b>VistaIOBitRepn</b>, <b>VistaIOUByteRepn</b>, <b>VistaIOSByteRepn</b>, <b>VistaIOShortRepn</b>, or <b>VistaIOLongRepn</b>.</p>
<p><b>VistaIORepnName</b> returns a string naming the specified type. For example, when <i>repn</i> is <b>VistaIOBitRepn</b> it returns ``bit''.</p>
<p><b>VistaIORepnMaxValue</b> returns the maximum value that can be represented by the specified type.</p>
<p><b>VistaIORepnMinValue</b> returns the minimum (most negative) value that can be represented by the specified type.</p>
<p><b>VistaIORepnPrecision</b> returns the minimum number of bits needed to represent the specified type on any machine.</p>
<p><b>VistaIORepnSize</b> returns the size, in bytes, of the specified type on the present machine.</p> <h2>SEE ALSO</h2>
<p><b>VistaIOConst</b>(3),</p>
 <h2>NOTES</h2>
<p><b>VistaIORepnMaxValue</b>, <b>VistaIORepnMinValue</b>, and <b>VistaIORepnPrecision</b> are undefined (and return 0) if <i>repn</i> isn't <b>VistaIOBitRepn</b> through <b>VistaIODoubleRepn</b>, or <b>VistaIOBooleanRepn</b>.</p>
<p>A new value in the <b>VistaIORepnKind</b> series is assigned by <b>VistaIORegisterType</b> when it is called to register a new object type. That new value can be used in a call to any of these macros — all return 0 or <small><b>FALSE</b></small> except <b>VistaIORepnName</b>, which returns the name of the newly registered type.</p> <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>

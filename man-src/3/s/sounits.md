---
title: "SoUnits(3)"
name: "sounits"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sounits/"
description: "SoUnits – node that scales to convert units of length"
---

<p>SoUnits – node that scales to convert units of length</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoTransformation &gt; SoUnits</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoUnits.h&gt;</code></pre><p>enum Units { SoUnits::METERS SoUnits::CENTIMETERS SoUnits::MILLIMETERS SoUnits::MICROMETERS SoUnits::MICRONS SoUnits::NANOMETERS SoUnits::ANGSTROMS SoUnits::KILOMETERS SoUnits::FEET SoUnits::INCHES SoUnits::POINTS SoUnits::YARDS SoUnits::MILES SoUnits::NAUTICAL_MILES }</p><p>Fields from class SoUnits:</p><p>SoSFEnum units</p><p>Methods from class SoUnits:</p><pre><code>SoUnits()
static SoType getClassTypeId()</code></pre><p>Methods from class SoNode:</p><pre><code>void setOverride(SbBool state)
SbBool isOverride() const
SoNode * copy(SbBool copyConnections = FALSE) const
virtual SbBool affectsState() const
static SoNode * getByName(const SbName &amp;name)
static int getByName(const SbName &amp;name, SoNodeList &amp;list)</code></pre><p>Methods from class SoFieldContainer:</p><pre><code>void setToDefaults()
SbBool hasDefaultValues() const
SbBool fieldsAreEqual(const SoFieldContainer *fc) const
void copyFieldValues(const SoFieldContainer *fc, SbBool copyConnections = FALSE)
SbBool set(const char *fieldDataString)
void get(SbString &amp;fieldDataString)
virtual int getFields(SoFieldList &amp;resultList) const
virtual SoField * getField(const SbName &amp;fieldName) const
SbBool getFieldName(const SoField *field, SbName &amp;fieldName) const
SbBool isNotifyEnabled() const
SbBool enableNotify(SbBool flag)</code></pre><p>Methods from class SoBase:</p><p>void ref() void unref() const void unrefNoDelete() const void touch() virtual SoType getTypeId() const SbBool isOfType(SoType type) const virtual void setName(const SbName &amp;name) virtual SbName getName() const</p><h2>DESCRIPTION</h2>
<p>This node defines a uniform 3D scale about the origin relative to the previously defined units. The default units for all data are meters. Adding a units node with the value <b>INCHES</b> will have the same effect as adding an <b>SoScale</b> node with the <b>scaleFactor</b> of (.0254, .0254, .0254). Any subsequent <b>SoUnits</b> node will take the previous units into account. When building a composite object out of a bunch of pieces, it would be a good practice to add an <b>SoUnits</b> node at the beginning of each of the pieces, under an <b>SoSeparator</b> node, to make sure all the pieces fit together with the same scale.</p> <h2>FIELDS</h2><p><b>SoSFEnum	</b><b></b><b>units</b> <br/> <br/> Defines the current unit.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoUnits</b><b>()</b> <br/> <br/> Creates a unit conversion node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction, SoGetBoundingBoxAction, SoRayPickAction</b> <br/> <br/> Accumulates the scale that is the ratio of the size from the previous unit to the current unit into the current transformation.</p>
<p> <br/> <b>SoGetMatrixAction</b> <br/> <br/> Returns the matrix corresponding to the units scaling.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>Units {</b>
units	METERS
}</pre> <h2>SEE ALSO</h2>
<p><b>SoScale, SoTransform</b></p>

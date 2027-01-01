---
title: "SoNonIndexedShape(3)"
name: "sononindexedshape"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sononindexedshape/"
description: "SoNonIndexedShape – abstract base class for all non-indexed vertex-based shapes"
---

<p>SoNonIndexedShape – abstract base class for all non-indexed vertex-based shapes</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoShape &gt; SoVertexShape &gt; SoNonIndexedShape</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoNonIndexedShape.h&gt;</code></pre><p>Fields from class SoNonIndexedShape:</p><p>SoSFInt32 startIndex</p><p>Fields from class SoVertexShape:</p><p>SoSFNode vertexProperty</p><p>Methods from class SoNonIndexedShape:</p><pre><code>static SoType getClassTypeId()</code></pre><p>Methods from class SoNode:</p><pre><code>void setOverride(SbBool state)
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
<p>This node is the abstract base class for all vertex-based shapes that are not constructed from indices, such as <b>SoFaceSet</b>, <b>SoLineSet</b>, and <b>SoQuadMesh</b>.</p>
<p>All subclasses of <b>SoNonIndexedShape</b> construct objects by using the coordinates specified in the <b>vertexProperty</b> field (from <b>SoVertexShape</b>), or the current inherited coordinates. The <b>startIndex</b> field defined by this class is now obsolete, and is provided here only for compatibility with old files and programs.</p>
<p>The subclass decides what to do with this and any subsequent coordinates. The shape is drawn with the current lighting model and drawing style and is transformed by the current transformation matrix.</p>
<p>Material, normal, and texture coordinate bindings for shapes derived from this class ignore any index specifications. That is, a binding value of <b>PER_FACE_INDEXED</b> is treated the same way as <b>PER_FACE</b>, and so on.</p>
<p>If there aren't sufficient values in the current coordinates, material, or texture coordinates, errors will occur.</p> <h2>FIELDS</h2><p><b>SoSFInt32	</b><b></b><b>startIndex</b> <br/> <br/> Obsolete field, provided only for compatibility reasons. Index of first coordinate of shape.</p>
 <h2>METHODS</h2><p><b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<p>This is an abstract class. See the reference page of a derived class for the format and default values.</p> <h2>SEE ALSO</h2>
<p><b>SoFaceSet, SoIndexedShape, SoLineSet, SoPointSet, SoQuadMesh, SoTriangleStripSet, SoVertexProperty</b></p>

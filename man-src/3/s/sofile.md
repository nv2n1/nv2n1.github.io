---
title: "SoFile(3)"
name: "sofile"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sofile/"
description: "SoFile – node that reads children from a named file"
---

<p>SoFile – node that reads children from a named file</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoFile</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoFile.h&gt;</code></pre><p>Fields from class SoFile:</p><p>SoSFString name</p><p>Methods from class SoFile:</p><pre><code>SoFile()
SoGroup * copyChildren() const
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
<p>This node represents a subgraph that was read from a named input file. When an <b>SoFile</b> node is written out, just the field containing the name of the file is written; no children are written out. When an <b>SoFile</b> is encountered during reading, reading continues from the named file, and all nodes read from the file are added as hidden children of the file node.</p>
<p>Whenever the <b>name</b> field changes, any existing children are removed and the contents of the new file is read in. The file node remembers what directory the last file was read from and will read the new file from the same directory after checking the standard list of directories (see <b>SoInput</b>), assuming the field isn't set to an absolute path name.</p>
<p>The children of an <b>SoFile</b> node are hidden; there is no way of accessing or editing them. If you wish to edit the contents of an <b>SoFile</b> node, you can modify the contents of the named file and then &quot;touch&quot; the <b>name</b> field (see <b>SoField</b>). Alternatively, you can use the <b>copyChildren()</b> method to get a editable copy of the file node's children. Note that this does not affect the original file on disk, however.</p> <h2>FIELDS</h2><p><b>SoSFString	</b><b></b><b>name</b> <br/> <br/> Name of file from which to read children.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoFile</b><b>()</b> <br/> <br/> Creates a file node with default settings.</p>
<p> <br/> <br/> <b>SoGroup *	</b><b></b><b>copyChildren</b><b>() const</b> <br/> <br/> Returns a new <b>SoGroup</b> containing copies of all of the file node's children.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction, SoGetBoundingBoxAction, SoGetMatrixAction, SoHandleEventAction</b> <br/> <br/> Traverses its children just as <b>SoGroup</b> does.</p>
<p> <br/> <b>SoRayPickAction</b> <br/> <br/> Traverses its hidden children, but, if intersections are found, generates paths that end at the <b>SoFile</b> node.</p>
<p> <br/> <b>SoWriteAction</b> <br/> <br/> Writes just the <b>name</b> field and no children.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>File {</b>
name	&quot;&lt;Undefined file&gt;&quot;
}</pre> <h2>SEE ALSO</h2>
<p><b>SoInput, SoPath</b></p>

---
title: "SoSFNode(3)"
name: "sosfnode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sosfnode/"
description: "SoSFNode – field containing a pointer to a node"
---

<p>SoSFNode – field containing a pointer to a node</p> <h2>INHERITS FROM</h2>
<p>SoField &gt; SoSField &gt; SoSFNode</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/fields/SoSFNode.h&gt;</code></pre><p>Methods from class SoSFNode:</p><p>static SoType getClassTypeId() virtual void getTypeId() const SoNode * getValue() const SoNode * operator =(SoNode * newValue) void setValue(SoNode * newValue) int operator ==(const SoSFNode &amp;f) const int operator !=(const SoSFNode &amp;f) const</p><p>Methods from class SoField:</p><p>void setIgnored(SbBool ignore) SbBool isIgnored() const SbBool isDefault() const virtual SbBool isOfType(SoType type) const SbBool set(const char *valueString) void get(SbString &amp;valueString) void touch() SbBool connectFrom(SoField *fromField) SbBool connectFrom(SoEngineOutput *fromEngine) void disconnect() SbBool isConnected() const SbBool isConnectedFromField() const SbBool getConnectedField(SoField *&amp;writingField) const SbBool isConnectedFromEngine() const SbBool getConnectedEngine(SoEngineOutput *&amp;engineOutput) const void enableConnection(SbBool flag) SbBool isConnectionEnabled() const int getForwardConnections(SoFieldList &amp;list) const SoFieldContainer * getContainer() const</p><h2>DESCRIPTION</h2>
<p>This field maintains a pointer to an <b>SoNode</b> instance, correctly maintaining its reference count.</p>
<p><b>SoSFNodes</b> are written to file as the node they are pointing to. For example:</p>
<pre>mySoSFNodeField Cube {}
</pre><p><br/>
is an SoSFNode field named 'mySoSFNodeField', pointing to an SoCube node. If the node is used elsewhere, the regular DEF/USE instancing mechanism applies:</p><pre>anotherSoSFNodeField USE topSeparator
</pre><p>is an SoSFNode field that points to a node named 'topSeparator' that was DEF'ed earlier in the scene.</p> <h2>METHODS</h2><p><b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> <b>virtual void	</b><b></b><b>getTypeId</b><b>() const</b> <br/> <br/> Returns the type for this class or a particular object of this class.</p>
<p> <br/> <br/> <b>SoNode *	</b><b></b><b>getValue</b><b>() const</b> <br/> <br/> Returns this field's value.</p>
<p> <br/> <br/> <b>SoNode *	</b><b></b><b>operator =</b><b>(SoNode * newValue)</b> <br/> <br/> <b>void	</b><b></b><b>setValue</b><b>(SoNode * newValue)</b> <br/> <br/> Sets this field to <b>newValue</b>.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator ==</b><b>(const SoSFNode &amp;f) const</b> <br/> <br/> <b>int	</b><b></b><b>operator !=</b><b>(const SoSFNode &amp;f) const</b> <br/> <br/> Returns TRUE if <b>f</b> is of the same type and has the same value as this field.</p>
 <h2>SEE ALSO</h2>
<p><b>SoField, SoSField, SoMFNode, SoNode</b></p>

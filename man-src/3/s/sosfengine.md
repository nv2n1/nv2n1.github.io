---
title: "SoSFEngine(3)"
name: "sosfengine"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sosfengine/"
description: "SoSFEngine – field containing a pointer to a engine"
---

<p>SoSFEngine – field containing a pointer to a engine</p> <h2>INHERITS FROM</h2>
<p>SoField &gt; SoSField &gt; SoSFEngine</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/fields/SoSFEngine.h&gt;</code></pre><p>Methods from class SoSFEngine:</p><p>static SoType getClassTypeId() virtual void getTypeId() const SoEngine * getValue() const SoEngine * operator =(SoEngine * newValue) void setValue(SoEngine * newValue) int operator ==(const SoSFEngine &amp;f) const int operator !=(const SoSFEngine &amp;f) const</p><p>Methods from class SoField:</p><p>void setIgnored(SbBool ignore) SbBool isIgnored() const SbBool isDefault() const virtual SbBool isOfType(SoType type) const SbBool set(const char *valueString) void get(SbString &amp;valueString) void touch() SbBool connectFrom(SoField *fromField) SbBool connectFrom(SoEngineOutput *fromEngine) void disconnect() SbBool isConnected() const SbBool isConnectedFromField() const SbBool getConnectedField(SoField *&amp;writingField) const SbBool isConnectedFromEngine() const SbBool getConnectedEngine(SoEngineOutput *&amp;engineOutput) const void enableConnection(SbBool flag) SbBool isConnectionEnabled() const int getForwardConnections(SoFieldList &amp;list) const SoFieldContainer * getContainer() const</p><h2>DESCRIPTION</h2>
<p>This field maintains a pointer to an <b>SoEngine</b> instance, correctly maintaining its reference count.</p>
<p><b>SoSFEngines</b> are written to file as the engine they are pointing to. For example:</p>
<pre>mySoSFEngineField ElapsedTime {}
</pre><p><br/>
is an <b>SoSFEngine</b> field named 'mySoSFEngineField', pointing to an <b>SoElapsedTime</b> engine. If the engine is used elsewhere, the regular DEF/USE instancing mechanism applies:</p><pre>anotherSoSFEngineField USE calculator
</pre><p>is an <b>SoSFEngine</b> field that points to a engine named 'calculator' that was DEF'ed earlier in the scene.</p> <h2>METHODS</h2><p><b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> <b>virtual void	</b><b></b><b>getTypeId</b><b>() const</b> <br/> <br/> Returns the type for this class or a particular object of this class.</p>
<p> <br/> <br/> <b>SoEngine *	</b><b></b><b>getValue</b><b>() const</b> <br/> <br/> Returns this field's value.</p>
<p> <br/> <br/> <b>SoEngine *	</b><b></b><b>operator =</b><b>(SoEngine * newValue)</b> <br/> <br/> <b>void	</b><b></b><b>setValue</b><b>(SoEngine * newValue)</b> <br/> <br/> Sets this field to <b>newValue</b>.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator ==</b><b>(const SoSFEngine &amp;f) const</b> <br/> <br/> <b>int	</b><b></b><b>operator !=</b><b>(const SoSFEngine &amp;f) const</b> <br/> <br/> Returns TRUE if <b>f</b> is of the same type and has the same value as this field.</p>
 <h2>SEE ALSO</h2>
<p><b>SoField, SoSField, SoMFEngine, SoEngine</b></p>

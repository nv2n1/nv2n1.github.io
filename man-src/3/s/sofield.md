---
title: "SoField(3)"
name: "sofield"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sofield/"
description: "SoField – base class for all fields"
---

<p>SoField – base class for all fields</p> <h2>INHERITS FROM</h2>
<p>SoField</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/fields/SoField.h&gt;</code></pre><p>Methods from class SoField:</p><p>void setIgnored(SbBool ignore) SbBool isIgnored() const SbBool isDefault() const static SoType getClassTypeId() virtual SoType getTypeId() const virtual SbBool isOfType(SoType type) const SbBool set(const char *valueString) void get(SbString &amp;valueString) int operator ==(const SoField &amp;f) const int operator !=(const SoField &amp;f) const void touch() SbBool connectFrom(SoField *fromField) SbBool connectFrom(SoEngineOutput *fromEngine) void disconnect() SbBool isConnected() const SbBool isConnectedFromField() const SbBool getConnectedField(SoField *&amp;writingField) const SbBool isConnectedFromEngine() const SbBool getConnectedEngine(SoEngineOutput *&amp;engineOutput) const void enableConnection(SbBool flag) SbBool isConnectionEnabled() const int getForwardConnections(SoFieldList &amp;list) const SoFieldContainer * getContainer() const</p><h2>DESCRIPTION</h2>
<p><b>SoField</b> is the abstract base class for all fields. Fields are the data elements contained within nodes and are the input values for engines. Each node or engine class specifies a set of fields and associates a name with each. These names define the semantics of the field (e.g., the <b>SoCube</b> node contains three float fields named width, height, and depth). Field classes provide the access methods that indirectly allow editing and querying of data within nodes.</p>
<p>There are two abstract subclasses of <b>SoField</b>: <b>SoSField</b> is the base class for all single-valued field classes and <b>SoMField</b> is the base class for all multiple-valued fields, which contain dynamic arrays of values. Subclasses of <b>SoSField</b> have an <b>SoSF</b> prefix, and subclasses of <b>SoMField</b> have an <b>SoMF</b> prefix. See the reference pages for <b>SoSField</b> and <b>SoMField</b> for additional methods.</p>
<p>Fields are typically constructed only within node or engine instances; if you need a field that is not part of a node or engine, you can create a <b>GlobalField</b>; see the methods on <b>SoDB</b> for creating global fields.</p>
<p>Fields can be connected either directly to another field, or can be connected to the output of an engine. The value of a field with a connection will change when the thing it is connected to changes. For example, consider a field &quot;A&quot; that is connected from &quot;B&quot; (by <b>A-&gt;connectFrom(B)</b>). When B's value is changed, A's value will also change. Note that A and B may have different values, even if they are connected: if A's value is set after B's value, A's value will be different from B's until B's value is set.</p>
<p>A field can be connected to several other fields, but can be connected from only one source.</p>
<p>It is possible (and often useful) to create loops of field connections (for example, A connected from B and B connected from A). If there are loops, then the rule is that the last <b>setValue()</b> done overrides any connections in to that value. You can think of setting the value of a field as immediately propagating that value forward into all the fields it is connected to, with the propagation stopping at the place where the original <b>setValue()</b> occurred if there is a connection loop. (Actually, a more efficient mechanism than this is used, but the semantics are the same.)</p>
<p>If you try to connect two fields of differing types, Inventor will automatically try to insert a field converter engine between them to convert values from one type into the other. Inventor has most reasonable conversions built-in (multiple-valued field to single-valued and vice versa, anything to <b>SoSFString</b>, anything to <b>SoSFTrigger</b>, float/short/unsigned short/int32_t/uint32_t/etc numeric conversions, etc). You can add field converters using <b>SoDB</b>'s extender method <b>addConverter()</b>; see the SoDB.h header file for details. You can also find out if a converter is available with the <b>SoDB::getConverter()</b> method.</p>
<p>Fields each define their own file format for reading and being written to files, but all fields follow the same conventions:</p>
<p>Fields in a node or engine are written as the name of the field followed by the field's value; fields are not written if they have not been modified since they were created (if they have their default value).</p>
<p>The ignored flag is written as a &quot;~&quot; character after the field's value (if the field's value is its default value, just the &quot;~&quot; is written).</p>
<p>Field connections are written as an &quot;=&quot; followed by the container of the field or engine output that the field is connected to, followed by a &quot;.&quot; and the name of the field or engine output. For example:</p>
<pre>DEF node1 Transform { translation 1 1 1 }
DEF node2 Scale { scaleFactor 1 1 1 = USE node1.translation }
</pre>
<p>Global fields are written as part of an internal <b>SoFieldContainer</b> class called <b>GlobalField</b>, which writes out an <b>SoSFName</b> field named <b>type</b> whose value is the type of the global field, followed by a field of that type whose name is the name of the global field. For example, a global uint32_t field called &quot;FrameCounter&quot; whose value is 494 would be written as:</p>
<pre>GlobalField {
	type SoSFUInt32
	FrameCounter 494
}
</pre> <h2>METHODS</h2><p><b>void	</b><b></b><b>setIgnored</b><b>(SbBool ignore)</b> <br/> <br/> <b>SbBool	</b><b></b><b>isIgnored</b><b>() const</b> <br/> <br/> Sets/gets the ignore flag for this field. When a field's ignore flag is set to TRUE, the field is not used during traversal for rendering and other actions. The default value for this flag is FALSE.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>isDefault</b><b>() const</b> <br/> <br/> Gets the state of default flag of the field. This flag will be TRUE for any field whose value is not modified after construction and will be FALSE for those that have changed (each node or engine determines what the default values for its fields are). Note: the state of this flag should not be set explicitly from within applications.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Return the type identifier for this field class.</p>
<p> <br/> <br/> <b>virtual SoType	</b><b></b><b>getTypeId</b><b>() const</b> <br/> <br/> Return the type identifier for this field instance (SoField *).</p>
<p> <br/> <br/> <b>virtual SbBool	</b><b></b><b>isOfType</b><b>(SoType type) const</b> <br/> <br/> Returns TRUE if this field is the given type or derived from that type. This is typically used with the getClassTypeId() method to determine the type of an SoField * at run-time:</p>
<pre>SoField *field = ....;
if (field-&gt;isOfType(SoSFFloat::getClassTypeId())) {
    SoSFFloat *floatField = (SoSFFloat *)field);
    floatField-&gt;setValue(4.5);
}
</pre>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>set</b><b>(const char *valueString)</b> <br/> <br/> Sets the field to the given value, which is an ASCII string in the Inventor file format. Each field subclass defines its own file format; see their reference pages for information on their file format. The string should contain only the field's value, <i>not</i> the field's name (e.g., &quot;1.0&quot;, <i>not</i> &quot;width 1.0&quot;). This method returns TRUE if the string is valid, FALSE if it is not.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>get</b><b>(SbString &amp;valueString)</b> <br/> <br/> Returns the value of the field in the Inventor file format, even if the field has its default value.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator ==</b><b>(const SoField &amp;f) const</b> <br/> <br/> <b>int	</b><b></b><b>operator !=</b><b>(const SoField &amp;f) const</b> <br/> <br/> Return TRUE (FALSE) if this field is of the same type and has the same value as <b>f</b>.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>touch</b><b>()</b> <br/> <br/> Simulates a change to the field, causing attached sensors to fire, connected fields and engines to be marked as needing evaluation, and so forth. Calling <b>touch()</b> on an instance of a derived field class is equivalent to calling <b>setValue(getValue())</b> using the derived class's methods, except that the field's <b>isDefault()</b> status remains unchanged.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>connectFrom</b><b>(SoField *fromField)</b> <br/> <br/> <b>SbBool	</b><b></b><b>connectFrom</b><b>(SoEngineOutput *fromEngine)</b> <br/> <br/> Connects this field to another field or from an engine output. If the field was connected to something before, it will be automatically disconnected (a field may have only one connection writing into it at a time). Unless connections to the field are disabled (see <b>enableConnection()</b>), the field's value will be set to the value of the thing it is connected to.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>disconnect</b><b>()</b> <br/> <br/> Disconnect the field from whatever it was connected to. This does nothing if the field was not connected.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>isConnected</b><b>() const</b> <br/> <br/> Returns TRUE if the field is connected to anything.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>isConnectedFromField</b><b>() const</b> <br/> <br/> Returns TRUE if the field is connected to another field.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>getConnectedField</b><b>(SoField *&amp;writingField) const</b> <br/> <br/> Returns TRUE if this field is being written into by another field, and returns the field it is connected to in <b>writingField</b>. Returns FALSE and does not modify <b>writingField</b> if it is not connected to a field.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>isConnectedFromEngine</b><b>() const</b> <br/> <br/> Returns TRUE if the field is connected to an engine's output.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>getConnectedEngine</b><b>(SoEngineOutput *&amp;engineOutput) const</b> <br/> <br/> Returns TRUE if this field is being written into by an engine, and returns the engine output it is connected to in <b>engineOutput</b>. Returns FALSE and does not modify <b>engineOutput</b> if it is not connected to an engine.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>enableConnection</b><b>(SbBool flag)</b> <br/> <br/> Field connections may be enabled and disabled. Disabling a field's connection is almost exactly like disconnecting it; the only difference is that you can later re-enable the connection by calling enableConnection(TRUE). Note that disconnecting an engine output can cause the engine's reference count to be decremented and the engine to be deleted, but disabling the connection does not decrement its reference count.</p>
<p>Re-enabling a connection will cause the value of the field to be changed to the engine output or field to which it is connected.</p>
<p>A field's connection-enabled status is maintained even if the field is disconnected or reconnected. By default, connections are enabled.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>isConnectionEnabled</b><b>() const</b> <br/> <br/> Returns FALSE if connections to this field are disabled. Note that this may return FALSE even if the field is not connected to anything.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>getForwardConnections</b><b>(SoFieldList &amp;list) const</b> <br/> <br/> Adds pointers to all of the fields that this field is writing into (either fields in nodes, global fields or engine inputs) to the given field list, and returns the number of forward connections.</p>
<p> <br/> <br/> <b>SoFieldContainer *	</b><b></b><b>getContainer</b><b>() const</b> <br/> <br/> Returns the object that contains this field. The type of the object will be either <b>SoNode</b>, <b>SoEngine</b>, or will be a global field container (note that the global field container class is internal to Inventor; see the methods for creating and accessing global fields on <b>SoDB</b>). For example:</p>
<pre>SoFieldContainer *f = field-&gt;getContainer();
if (f-&gt;isOfType(SoNode::getClassTypeId())) {
     ... do something ...
} else if (f-&gt;isOfType(SoEngine::getClassTypeId())) {
     ... do someting else ...
} else {
     ... it must be a global field.  We can figure out its name, but
	that is about it:
     const SbName &amp;globalFieldName = f-&gt;getName();
}
</pre>
 <h2>SEE ALSO</h2>
<p><b>SoSField, SoMField, SoNode, SoDB</b></p>

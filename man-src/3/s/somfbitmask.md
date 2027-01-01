---
title: "SoMFBitMask(3)"
name: "somfbitmask"
section: "3"
letter: "s"
url: "/docs/linux/man/3-somfbitmask/"
description: "SoMFBitMask – multiple-value field containing any number of masks of bit flags"
---

<p>SoMFBitMask – multiple-value field containing any number of masks of bit flags</p> <h2>INHERITS FROM</h2>
<p>SoField &gt; SoMField &gt; SoMFEnum &gt; SoMFBitMask</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/fields/SoMFBitMask.h&gt;</code></pre><p>Methods from class SoMFBitMask:</p><pre><code>static SoType getClassTypeId()
virtual void getTypeId() const
int operator [](int i) const
const int * getValues(int start) const
int find(int targetValue, SbBool addIfNotFound = FALSE)
void setValues(int start, int num, const int *newValues)
void set1Value(int index, int newValue)
int operator =(int newValue)
void setValue(int newValue)
int operator ==(const SoMFBitMask &amp;f) const
int operator !=(const SoMFBitMask &amp;f) const
int * startEditing()
void finishEditing()</code></pre><p>Methods from class SoMField:</p><pre><code>int getNum() const
void setNum(int num)
virtual void deleteValues(int start, int num = -1)
virtual void insertSpace(int start, int num)
SbBool set1(int index, const char *valueString)
void get1(int index, SbString &amp;valueString)</code></pre><p>Methods from class SoField:</p><p>void setIgnored(SbBool ignore) SbBool isIgnored() const SbBool isDefault() const virtual SbBool isOfType(SoType type) const SbBool set(const char *valueString) void get(SbString &amp;valueString) void touch() SbBool connectFrom(SoField *fromField) SbBool connectFrom(SoEngineOutput *fromEngine) void disconnect() SbBool isConnected() const SbBool isConnectedFromField() const SbBool getConnectedField(SoField *&amp;writingField) const SbBool isConnectedFromEngine() const SbBool getConnectedEngine(SoEngineOutput *&amp;engineOutput) const void enableConnection(SbBool flag) SbBool isConnectionEnabled() const int getForwardConnections(SoFieldList &amp;list) const SoFieldContainer * getContainer() const</p><h2>DESCRIPTION</h2>
<p>A multiple-value field that contains any number of masks of bit flags, stored as ints. Nodes or engines that use this field class define mnemonic names for the bit flags. These names should be used when setting or testing the values of the field, even though the values are treated as integers in the methods.</p>
<p>The bit-wise &quot;&amp;&quot; and &quot;|&quot; operators should be used when testing and setting flags in a mask.</p>
<p><b>SoMFBitMasks</b> are written to file as one or more mnemonic enumerated type names, in this format:</p>
<pre>( flag1 | flag2 | ... )
</pre><p><br/>
If only one flag is used in a mask, the parentheses are optional. These names differ among uses of this field in various node or engine classes. See the reference pages for specific nodes or engines for the names.</p><p>The field values may also be represented as integers, but this is not guaranteed to be portable.</p>
<p>When more than one value is present, all of the values are enclosed in square brackets and separated by commas.</p> <h2>METHODS</h2><p><b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> <b>virtual void	</b><b></b><b>getTypeId</b><b>() const</b> <br/> <br/> Returns the type for this class or a particular object of this class.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator []</b><b>(int i) const</b> <br/> <br/> Returns the <b>i</b>'th value of the field. Indexing past the end of the field (passing in <b>i</b> greater than <b>getNum()</b>) will return garbage.</p>
<p> <br/> <br/> <b>const int *	</b><b></b><b>getValues</b><b>(int start) const</b> <br/> <br/> Returns a pointer into the array of values in the field, starting at index <b>start</b>. The values are read-only; see the <b>startEditing()</b>/<b>finishEditing()</b> methods for a way of modifying values in place.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>find</b><b>(int targetValue, SbBool addIfNotFound = FALSE)</b> <br/> <br/> Finds the given value in the array and returns the index of that value in the array. If the value is not found, -1 is returned. If <b>addIfNotFound</b> is set, then <b>targetValue</b> is added to the end of the array (but -1 is still returned).</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setValues</b><b>(int start, int num, const int *newValues)</b> <br/> <br/> Sets <b>num</b> values starting at index <b>start</b> to the values in <b>newValues</b>. The array will be automatically be made larger to accomodate the new values, if necessary.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>set1Value</b><b>(int index, int newValue)</b> <br/> <br/> Sets the <b>index</b>'th value in the array to <b>newValue</b>. The array will be automatically expanded, if necessary.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator =</b><b>(int newValue)</b> <br/> <br/> <b>void	</b><b></b><b>setValue</b><b>(int newValue)</b> <br/> <br/> Sets the first value in the array to <b>newValue</b>, and deletes the second and subsequent values.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator ==</b><b>(const SoMFBitMask &amp;f) const</b> <br/> <br/> <b>int	</b><b></b><b>operator !=</b><b>(const SoMFBitMask &amp;f) const</b> <br/> <br/> Returns TRUE if all of the values of this field equal (do not equal) those of the given field. If the fields are different types FALSE will always be returned (even if one field is an <b>SoMFFloat</b> with one value of 1.0 and the other is an <b>SoMFInt</b> with a value of 1, for example).</p>
<p> <br/> <br/> <b>int *	</b><b></b><b>startEditing</b><b>()</b> <br/> <br/> <b>void	</b><b></b><b>finishEditing</b><b>()</b> <br/> <br/> <b>startEditing()</b> returns a pointer to the internally-maintained array that can be modified. The values in the array may be changed, but values cannot be added or removed. It is illegal to call any other editing methods between <b>startEditing()</b> and <b>finishEditing()</b> (e.g. <b>set1Value()</b>, <b>setValue()</b>, etc).</p>
<p>Fields, engines or sensors connected to this field and sensors are not notified that this field has changed until <b>finishEditing()</b> is called. Calling <b>finishEditing()</b> always sets the <b>isDefault()</b> flag to FALSE and informs engines and sensors that the field changed, even if none of the values actually were changed.</p>

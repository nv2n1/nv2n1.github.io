---
title: "SoMFVec2f(3)"
name: "somfvec2f"
section: "3"
letter: "s"
url: "/docs/linux/man/3-somfvec2f/"
description: "SoMFVec2f – multiple-value field containing any number of two-dimensional vectors"
---

<p>SoMFVec2f – multiple-value field containing any number of two-dimensional vectors</p> <h2>INHERITS FROM</h2>
<p>SoField &gt; SoMField &gt; SoMFVec2f</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/fields/SoMFVec2f.h&gt;</code></pre><p>Methods from class SoMFVec2f:</p><pre><code>void setValues(int start, int num, const float xy[][2])
void set1Value(int index, float x, float y)
void set1Value(int index, const float xy[2])
void setValue(float x, float y)
void setValue(const float xy[2])
static SoType getClassTypeId()
virtual void getTypeId() const
const SbVec2f &amp; operator [](int i) const
const SbVec2f * getValues(int start) const
int find(const SbVec2f &amp; targetValue, SbBool addIfNotFound = FALSE)
void setValues(int start, int num, const SbVec2f *newValues)
void set1Value(int index, const SbVec2f &amp; newValue)
const SbVec2f &amp; operator =(const SbVec2f &amp; newValue)
void setValue(const SbVec2f &amp; newValue)
int operator ==(const SoMFVec2f &amp;f) const
int operator !=(const SoMFVec2f &amp;f) const
SbVec2f * startEditing()
void finishEditing()</code></pre><p>Methods from class SoMField:</p><pre><code>int getNum() const
void setNum(int num)
virtual void deleteValues(int start, int num = -1)
virtual void insertSpace(int start, int num)
SbBool set1(int index, const char *valueString)
void get1(int index, SbString &amp;valueString)</code></pre><p>Methods from class SoField:</p><p>void setIgnored(SbBool ignore) SbBool isIgnored() const SbBool isDefault() const virtual SbBool isOfType(SoType type) const SbBool set(const char *valueString) void get(SbString &amp;valueString) void touch() SbBool connectFrom(SoField *fromField) SbBool connectFrom(SoEngineOutput *fromEngine) void disconnect() SbBool isConnected() const SbBool isConnectedFromField() const SbBool getConnectedField(SoField *&amp;writingField) const SbBool isConnectedFromEngine() const SbBool getConnectedEngine(SoEngineOutput *&amp;engineOutput) const void enableConnection(SbBool flag) SbBool isConnectionEnabled() const int getForwardConnections(SoFieldList &amp;list) const SoFieldContainer * getContainer() const</p><h2>DESCRIPTION</h2>
<p>A multiple-value field that contains any number of two-dimensional vectors.</p>
<p><b>SoMFVec2fs</b> are written to file as one or more pairs of floating point values separated by whitespace. When more than one value is present, all of the values are enclosed in square brackets and separated by commas; for example:</p>
<pre>[ 0 0, 1.2 3.4, 98.6 -4e1 ]
</pre> <h2>METHODS</h2><p><b>void	</b><b></b><b>setValues</b><b>(int start, int num, const float xy[][2])</b> <br/> <br/> Sets <b>num</b> values starting at index <b>start</b> to the given floating point values. There must be <b>num</b>*2 values in the passed array.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>set1Value</b><b>(int index, float x, float y)</b> <br/> <br/> <b>void	</b><b></b><b>set1Value</b><b>(int index, const float xy[2])</b> <br/> <br/> Set the <b>index</b>'th value to the given floating point values.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setValue</b><b>(float x, float y)</b> <br/> <br/> <b>void	</b><b></b><b>setValue</b><b>(const float xy[2])</b> <br/> <br/> Sets the field to contain the given value and only the given value (if the array had multiple values before, they are deleted).</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> <b>virtual void	</b><b></b><b>getTypeId</b><b>() const</b> <br/> <br/> Returns the type for this class or a particular object of this class.</p>
<p> <br/> <br/> <b>const SbVec2f &amp;	</b><b></b><b>operator []</b><b>(int i) const</b> <br/> <br/> Returns the <b>i</b>'th value of the field. Indexing past the end of the field (passing in <b>i</b> greater than <b>getNum()</b>) will return garbage.</p>
<p> <br/> <br/> <b>const SbVec2f *	</b><b></b><b>getValues</b><b>(int start) const</b> <br/> <br/> Returns a pointer into the array of values in the field, starting at index <b>start</b>. The values are read-only; see the <b>startEditing()</b>/<b>finishEditing()</b> methods for a way of modifying values in place.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>find</b><b>(const SbVec2f &amp; targetValue, SbBool addIfNotFound = FALSE)</b> <br/> <br/> Finds the given value in the array and returns the index of that value in the array. If the value is not found, -1 is returned. If <b>addIfNotFound</b> is set, then <b>targetValue</b> is added to the end of the array (but -1 is still returned).</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setValues</b><b>(int start, int num, const SbVec2f *newValues)</b> <br/> <br/> Sets <b>num</b> values starting at index <b>start</b> to the values in <b>newValues</b>. The array will be automatically be made larger to accomodate the new values, if necessary.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>set1Value</b><b>(int index, const SbVec2f &amp; newValue)</b> <br/> <br/> Sets the <b>index</b>'th value in the array to <b>newValue</b>. The array will be automatically expanded, if necessary.</p>
<p> <br/> <br/> <b>const SbVec2f &amp;	</b><b></b><b>operator =</b><b>(const SbVec2f &amp; newValue)</b> <br/> <br/> <b>void	</b><b></b><b>setValue</b><b>(const SbVec2f &amp; newValue)</b> <br/> <br/> Sets the first value in the array to <b>newValue</b>, and deletes the second and subsequent values.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator ==</b><b>(const SoMFVec2f &amp;f) const</b> <br/> <br/> <b>int	</b><b></b><b>operator !=</b><b>(const SoMFVec2f &amp;f) const</b> <br/> <br/> Returns TRUE if all of the values of this field equal (do not equal) those of the given field. If the fields are different types FALSE will always be returned (even if one field is an <b>SoMFFloat</b> with one value of 1.0 and the other is an <b>SoMFInt</b> with a value of 1, for example).</p>
<p> <br/> <br/> <b>SbVec2f *	</b><b></b><b>startEditing</b><b>()</b> <br/> <br/> <b>void	</b><b></b><b>finishEditing</b><b>()</b> <br/> <br/> <b>startEditing()</b> returns a pointer to the internally-maintained array that can be modified. The values in the array may be changed, but values cannot be added or removed. It is illegal to call any other editing methods between <b>startEditing()</b> and <b>finishEditing()</b> (e.g. <b>set1Value()</b>, <b>setValue()</b>, etc).</p>
<p>Fields, engines or sensors connected to this field and sensors are not notified that this field has changed until <b>finishEditing()</b> is called. Calling <b>finishEditing()</b> always sets the <b>isDefault()</b> flag to FALSE and informs engines and sensors that the field changed, even if none of the values actually were changed.</p>

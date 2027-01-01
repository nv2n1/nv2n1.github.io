---
title: "SoMFColor(3)"
name: "somfcolor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-somfcolor/"
description: "SoMFColor – multiple-value field containing any number of RGB colors stored as three floats"
---

<p>SoMFColor – multiple-value field containing any number of RGB colors stored as three floats</p> <h2>INHERITS FROM</h2>
<p>SoField &gt; SoMField &gt; SoMFColor</p> <h2>SYNOPSIS</h2>
<p>Methods from class SoMFColor:</p><pre><code>void setValues(int start, int num, const float rgb[][3])
void setHSVValues(int start, int num, const float hsv[][3])
void setValue(const SbVec3f &amp;vec)
void setValue(float red, float green, float blue)
void setHSVValue(float hue, float saturation, float value)
void setValue(const float rgb[3])
void setHSVValue(const float hsv[3])
void set1Value(index, const SbVec3f &amp;vec)
void set1Value(index, float r, float g, float b)
void set1HSVValue(index, float h, float s, float v)
void set1Value(index, const float rgb[3])
void set1HSVValue(index, const float hsv[3])
static SoType getClassTypeId()
virtual void getTypeId() const
const SbColor &amp; operator [](int i) const
const SbColor * getValues(int start) const
int find(const SbColor &amp; targetValue, SbBool addIfNotFound = FALSE)
void setValues(int start, int num, const SbColor *newValues)
void set1Value(int index, const SbColor &amp; newValue)
const SbColor &amp; operator =(const SbColor &amp; newValue)
void setValue(const SbColor &amp; newValue)
int operator ==(const SoMFColor &amp;f) const
int operator !=(const SoMFColor &amp;f) const
SbColor * startEditing()
void finishEditing()</code></pre><p>Methods from class SoMField:</p><pre><code>int getNum() const
void setNum(int num)
virtual void deleteValues(int start, int num = -1)
virtual void insertSpace(int start, int num)
SbBool set1(int index, const char *valueString)
void get1(int index, SbString &amp;valueString)</code></pre><p>Methods from class SoField:</p><p>void setIgnored(SbBool ignore) SbBool isIgnored() const SbBool isDefault() const virtual SbBool isOfType(SoType type) const SbBool set(const char *valueString) void get(SbString &amp;valueString) void touch() SbBool connectFrom(SoField *fromField) SbBool connectFrom(SoEngineOutput *fromEngine) void disconnect() SbBool isConnected() const SbBool isConnectedFromField() const SbBool getConnectedField(SoField *&amp;writingField) const SbBool isConnectedFromEngine() const SbBool getConnectedEngine(SoEngineOutput *&amp;engineOutput) const void enableConnection(SbBool flag) SbBool isConnectionEnabled() const int getForwardConnections(SoFieldList &amp;list) const SoFieldContainer * getContainer() const</p><h2>DESCRIPTION</h2>
<p>A multiple-value field that contains any number of RGB colors, stored as instances of <b>SbColor</b>. Values may be set in either RGB (red, green, blue) or HSV (hue, saturation, value) color spaces.</p>
<p><b>SoMFColors</b> are written to file as one or more RGB triples of floating point numbers in standard scientific notation. When more than one value is present, all of the values are enclosed in square brackets and separated by commas. For example:</p>
<pre>[ 1.0 0.0 0.0, 0 1 0, 0 0 1 ]
</pre><p><br/>
represents the three colors red, green, and blue.</p><h2>METHODS</h2><p><b>void	</b><b></b><b>setValues</b><b>(int start, int num, const float rgb[][3])</b> <br/> <br/> <b>void	</b><b></b><b>setHSVValues</b><b>(int start, int num, const float hsv[][3])</b> <br/> <br/> Sets <b>num</b> values starting at index <b>start</b> to the RGB (or HSV) values specified by the given array of floats. Each float should be in the range 0.0 to 1.0, and there must be 3*<b>num</b> floats in the array.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setValue</b><b>(const SbVec3f &amp;vec)</b> <br/> <br/> <b>void	</b><b></b><b>setValue</b><b>(float red, float green, float blue)</b> <br/> <br/> <b>void	</b><b></b><b>setHSVValue</b><b>(float hue, float saturation, float value)</b> <br/> <br/> <b>void	</b><b></b><b>setValue</b><b>(const float rgb[3])</b> <br/> <br/> <b>void	</b><b></b><b>setHSVValue</b><b>(const float hsv[3])</b> <br/> <br/> Sets the field to contain one and only one value, the given color (expressed as either RGB or HSV floating point values in the range 0.0 to 1.0), and deletes the second and subsequent values.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>set1Value</b><b>(index, const SbVec3f &amp;vec)</b> <br/> <br/> <b>void	</b><b></b><b>set1Value</b><b>(index, float r, float g, float b)</b> <br/> <br/> <b>void	</b><b></b><b>set1HSVValue</b><b>(index, float h, float s, float v)</b> <br/> <br/> <b>void	</b><b></b><b>set1Value</b><b>(index, const float rgb[3])</b> <br/> <br/> <b>void	</b><b></b><b>set1HSVValue</b><b>(index, const float hsv[3])</b> <br/> <br/> Sets one value in the array to the given color. The array will be expanded and filled with zeroes as necessary.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> <b>virtual void	</b><b></b><b>getTypeId</b><b>() const</b> <br/> <br/> Returns the type for this class or a particular object of this class.</p>
<p> <br/> <br/> <b>const SbColor &amp;	</b><b></b><b>operator []</b><b>(int i) const</b> <br/> <br/> Returns the <b>i</b>'th value of the field. Indexing past the end of the field (passing in <b>i</b> greater than <b>getNum()</b>) will return garbage.</p>
<p> <br/> <br/> <b>const SbColor *	</b><b></b><b>getValues</b><b>(int start) const</b> <br/> <br/> Returns a pointer into the array of values in the field, starting at index <b>start</b>. The values are read-only; see the <b>startEditing()</b>/<b>finishEditing()</b> methods for a way of modifying values in place.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>find</b><b>(const SbColor &amp; targetValue, SbBool addIfNotFound = FALSE)</b> <br/> <br/> Finds the given value in the array and returns the index of that value in the array. If the value is not found, -1 is returned. If <b>addIfNotFound</b> is set, then <b>targetValue</b> is added to the end of the array (but -1 is still returned).</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setValues</b><b>(int start, int num, const SbColor *newValues)</b> <br/> <br/> Sets <b>num</b> values starting at index <b>start</b> to the values in <b>newValues</b>. The array will be automatically be made larger to accomodate the new values, if necessary.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>set1Value</b><b>(int index, const SbColor &amp; newValue)</b> <br/> <br/> Sets the <b>index</b>'th value in the array to <b>newValue</b>. The array will be automatically expanded, if necessary.</p>
<p> <br/> <br/> <b>const SbColor &amp;	</b><b></b><b>operator =</b><b>(const SbColor &amp; newValue)</b> <br/> <br/> <b>void	</b><b></b><b>setValue</b><b>(const SbColor &amp; newValue)</b> <br/> <br/> Sets the first value in the array to <b>newValue</b>, and deletes the second and subsequent values.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator ==</b><b>(const SoMFColor &amp;f) const</b> <br/> <br/> <b>int	</b><b></b><b>operator !=</b><b>(const SoMFColor &amp;f) const</b> <br/> <br/> Returns TRUE if all of the values of this field equal (do not equal) those of the given field. If the fields are different types FALSE will always be returned (even if one field is an <b>SoMFFloat</b> with one value of 1.0 and the other is an <b>SoMFInt</b> with a value of 1, for example).</p>
<p> <br/> <br/> <b>SbColor *	</b><b></b><b>startEditing</b><b>()</b> <br/> <br/> <b>void	</b><b></b><b>finishEditing</b><b>()</b> <br/> <br/> <b>startEditing()</b> returns a pointer to the internally-maintained array that can be modified. The values in the array may be changed, but values cannot be added or removed. It is illegal to call any other editing methods between <b>startEditing()</b> and <b>finishEditing()</b> (e.g. <b>set1Value()</b>, <b>setValue()</b>, etc).</p>
<p>Fields, engines or sensors connected to this field and sensors are not notified that this field has changed until <b>finishEditing()</b> is called. Calling <b>finishEditing()</b> always sets the <b>isDefault()</b> flag to FALSE and informs engines and sensors that the field changed, even if none of the values actually were changed.</p>
 <h2>SEE ALSO</h2>
<p><b>SbColor</b></p>

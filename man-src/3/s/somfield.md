---
title: "SoMField(3)"
name: "somfield"
section: "3"
letter: "s"
url: "/docs/linux/man/3-somfield/"
description: "SoMField – base class for all multiple-valued fields"
---

<p>SoMField – base class for all multiple-valued fields</p> <h2>INHERITS FROM</h2>
<p>SoField &gt; SoMField</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/fields/SoField.h&gt;</code></pre><p>Methods from class SoMField:</p><pre><code>int getNum() const
void setNum(int num)
virtual void deleteValues(int start, int num = -1)
virtual void insertSpace(int start, int num)
SbBool set1(int index, const char *valueString)
void get1(int index, SbString &amp;valueString)
static SoType getClassTypeId()</code></pre><p>Methods from class SoField:</p><p>void setIgnored(SbBool ignore) SbBool isIgnored() const SbBool isDefault() const virtual SoType getTypeId() const virtual SbBool isOfType(SoType type) const SbBool set(const char *valueString) void get(SbString &amp;valueString) int operator ==(const SoField &amp;f) const int operator !=(const SoField &amp;f) const void touch() SbBool connectFrom(SoField *fromField) SbBool connectFrom(SoEngineOutput *fromEngine) void disconnect() SbBool isConnected() const SbBool isConnectedFromField() const SbBool getConnectedField(SoField *&amp;writingField) const SbBool isConnectedFromEngine() const SbBool getConnectedEngine(SoEngineOutput *&amp;engineOutput) const void enableConnection(SbBool flag) SbBool isConnectionEnabled() const int getForwardConnections(SoFieldList &amp;list) const SoFieldContainer * getContainer() const</p><h2>DESCRIPTION</h2>
<p>Each class derived from <b>SoMField</b> begins with an <b>SoMF</b> prefix and contains a dynamic array of values of a particular type. Each has a <b>setValues()</b> method that is passed a pointer to a const array of values of the correct type; these values are copied into the array in the field, making extra room in the array if necessary. The start and num parameters to this method indicate the starting array index to copy into and the number of values to copy.</p>
<p>The <b>getValues()</b> method for a multiple-value field returns a const pointer to the array of values in the field. (Because this pointer is const, it cannot be used to change values in this array.)</p>
<p>In addition, the indexing operator &quot;[]&quot; is overloaded to return the <b>i</b>'th value in the array; because it returns a const reference, it can be used only to get values, not to set them.</p>
<p>Methods are provided for getting the number of values in the field, inserting space for new values in the middle, and deleting values.</p>
<p>There are other methods that allow you to set only one value of several in the field and to set the field to contain one and only one value.</p>
<p>Two other methods can be used to make several changes to a multiple-value field without the overhead of copying values into and out of the fields. The <b>startEditing()</b> method returns a non-const pointer to the array of values in the field; this pointer can then be used to change (but not add or remove) any values in the array. The <b>finishEditing()</b> method indicates that the editing is done and notifies any sensors or engines that may be connected to the field.</p>
<p><b>SoMFields</b> are written to file as a series of values separated by commas, all enclosed in square brackets. If the field has no values (<b>getNum()</b> returns zero), then only the square brackets (&quot;[]&quot;) are written. The last value may optionally be followed by a comma. Each field subtype defines how the values are written; for example, a field whose values are integers might be written as:</p>
<pre>[ 1, 2, 3, 4 ]
   or:
[ 1, 2, 3, 4, ]
</pre> <h2>METHODS</h2><p><b>int	</b><b></b><b>getNum</b><b>() const</b> <br/> <br/> Returns the number of values currently in the field.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setNum</b><b>(int num)</b> <br/> <br/> Forces this field to have exactly num values, inserting or deleting values as necessary.</p>
<p> <br/> <br/> <b>virtual void	</b><b></b><b>deleteValues</b><b>(int start, int num = -1)</b> <br/> <br/> Deletes <b>num</b> values beginning at index <b>start</b> (index <b>start</b> through <b>start</b>+<b>num</b>-1 will be deleted, and any leftover values will be moved down to fill in the gap created). A <b>num</b> of -1 means delete all values from <b>start</b> to the last value in the field; <b>getNum()</b> will return <b>start</b> as the number of values in the field after this operation (<b>deleteValues(0, -1) empties the field).</b></p>
<p> <br/> <br/> <b>virtual void	</b><b></b><b>insertSpace</b><b>(int start, int num)</b> <br/> <br/> Inserts space for <b>num</b> values at index <b>start</b>. Index <b>start</b> through <b>start</b>+<b>num</b>-1 will be moved up to make room. For example, to make room for 7 new values at the beginning of the field call <b>insertSpace(0, 10)</b>.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>set1</b><b>(int index, const char *valueString)</b> <br/> <br/> <b>void	</b><b></b><b>get1</b><b>(int index, SbString &amp;valueString)</b> <br/> <br/> These are equivalent to the <b>set()</b> and <b>get()</b> methods of <b>SoField</b>, but they operate on only one value. See the <b>SoField</b> methods for details.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Return the type identifier for this field class.</p>
 <h2>SEE ALSO</h2>
<p><b>SoNode, SoEngine</b></p>

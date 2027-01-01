---
title: "SoFieldContainer(3)"
name: "sofieldcontainer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sofieldcontainer/"
description: "SoFieldContainer – abstract base class for objects that contain fields"
---

<p>SoFieldContainer – abstract base class for objects that contain fields</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/fields/SoFieldContainer.h&gt;</code></pre><p>Methods from class SoFieldContainer:</p><pre><code>static SoType getClassTypeId()
void setToDefaults()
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
<p><b>SoFieldContainer</b> is the abstract base class for engines and nodes. It contains methods for finding out what fields an object has, controlling notification, and for dealing with all of the fields of an object at once.</p>
<p>The fields of an engine are its inputs. Note that even though an engine's output corresponds to a specific type of field, an engine output is not a field.</p> <h2>METHODS</h2><p><b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns the type of this class.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setToDefaults</b><b>()</b> <br/> <br/> Sets all fields in this object to their default values.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>hasDefaultValues</b><b>() const</b> <br/> <br/> Returns TRUE if all of the object's fields have their default values. This will return TRUE even if a field's <b>isDefault()</b> method returns FALSE — for example, if a field's default value is 0.0 and you <b>setValue(0.0)</b> that field, the default flag will be set to FALSE (because it would be too slow to compare the field against its default value every time <b>setValue</b> is called). However, <b>hasDefaultValues()</b> would return TRUE in this case.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>fieldsAreEqual</b><b>(const SoFieldContainer *fc) const</b> <br/> <br/> Returns TRUE if this object's fields are exactly equal to <b>fc</b>'s fields. If <b>fc</b> is not exactly same type as this object, FALSE is returned.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>copyFieldValues</b><b>(const SoFieldContainer *fc, SbBool copyConnections = FALSE)</b> <br/> <br/> Copies the contents of <b>fc</b>'s fields into this object's fields. <b>fc</b> must be the same type as this object. If <b>copyConnections</b> is TRUE, then if any of <b>fc</b>'s fields are connected then this object's fields will also be connected to the same source.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>set</b><b>(const char *fieldDataString)</b> <br/> <br/> Sets one or more fields in this object to the values specified in the given string, which should be a string in the Inventor file format. TRUE is returned if the string was valid Inventor file format. For example, you could set the fields of an <b>SoCube</b> by doing:</p>
<pre>SoCube *cube = ....
cube-&gt;set(&quot;width 1.0 height 2.0 depth 3.2&quot;);
</pre>
<p> <br/> <br/> <b>void	</b><b></b><b>get</b><b>(SbString &amp;fieldDataString)</b> <br/> <br/> Returns the values of the fields of this object in the Inventor ASCII file format in the given string. Fields whose <b>isDefault()</b> bit is set will not be part of the string. You can use the <b>field-&gt;get()</b> method to get a field's value as a string even if has its default value.</p>
<p> <br/> <br/> <b>virtual int	</b><b></b><b>getFields</b><b>(SoFieldList &amp;resultList) const</b> <br/> <br/> Appends pointers to all of this object's fields to resultList, and returns the number of fields appended. The types of the fields can be determined using <b>field-&gt;isOfType()</b> and <b>field-&gt;getTypeId()</b>, and their names can be determined by passing the field pointers to the <b>getFieldName()</b> method (see below).</p>
<p> <br/> <br/> <b>virtual SoField *	</b><b></b><b>getField</b><b>(const SbName &amp;fieldName) const</b> <br/> <br/> Returns a pointer to the field of this object whose name is <b>fieldName</b>. Returns NULL if there is no field with the given name.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>getFieldName</b><b>(const SoField *field, SbName &amp;fieldName) const</b> <br/> <br/> Returns the name of the given field in the <b>fieldName</b> argument. Returns FALSE if field is not a member of this object.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>isNotifyEnabled</b><b>() const</b> <br/> <br/> Notification is the process of telling interested objects that this object has changed. Notification is needed to make engines and sensors function, is used to keep <b>SoPaths</b> up to date when the scene graph's topology changes, and is also used to invalidate rendering or bounding box caches.</p>
<p>Notification is normally enabled, but can be disabled on a node by node (or engine by engine) basis. If you are making extensive changes to a large part of the scene graph then disabling notification can increase performance, at the expense of increased responsibility for making sure that any interested engines, sensors or paths are kept up to date.</p>
<p>For example, if you will be making a lot of changes to a small part of your scene graph and you know that there are no engines or sensors attached to nodes in that part of the scene graph, you might disable notification on the nodes you are changing, modify them, re-enable notification, and then touch() one of the nodes to cause a redraw.</p>
<p>However, you should profile your application and make sure that notification is taking a significant amount of time before going to the trouble of manually controlling notification.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>enableNotify</b><b>(SbBool flag)</b> <br/> <br/> Notification at this Field Container is enabled (if flag == TRUE) or disabled (if flag == FALSE). The returned boolean value indicates whether notification was enabled immediately prior to applying this method.</p>
 <h2>SEE ALSO</h2>
<p><b>SoSField, SoMField, SoNode, SoDB</b></p>

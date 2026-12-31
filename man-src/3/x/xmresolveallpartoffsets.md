---
title: "xmresolveallpartoffsets(3)"
name: "xmresolveallpartoffsets"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmresolveallpartoffsets/"
description: "XmResolveAllPartOffsets – A function that allows writing of upward-compatible applications and widgets \"XmResolveAllPartOffsets\""
---

<p><b>XmResolveAllPartOffsets</b> – A function that allows writing of upward-compatible applications and widgets &quot;XmResolveAllPartOffsets&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
void XmResolveAllPartOffsets(
WidgetClass widget_class,
XmOffsetPtr * offset,
XmOffsetPtr * constraint_offset);</code></pre><h2>DESCRIPTION</h2>
<p><b>Note:</b></p><p>This routine is obsolete and exists for compatibility with previous releases. You should call <b>XmeResolvePartOffsets</b> instead.</p> <p>The use of offset records requires two extra global variables per widget class. The variables consist of pointers to arrays of offsets into the widget record and constraint record for each part of the widget structure. The <b>XmResolveAllPartOffsets</b> function allocates the offset records needed by an application to guarantee upward-compatible access to widget instance and constraint records by applications and widgets. These offset records are used by the widget to access all of the widget's variables. A widget needs to take the steps described in the following paragraphs.</p>
<p>Instead of creating a resource list, the widget creates an offset resource list. To accomplish this, use the <b>XmPartResource</b> structure and the <b>XmPartOffset</b> macro. The <b>XmPartResource</b> data structure looks just like a resource list, but instead of having one integer for its offset, it has two shorts. This structure is put into the class record as if it were a normal resource list. Instead of using <b>XtOffset</b> for the offset, the widget uses <b>XmPartOffset</b>.</p>
<p>If the widget is a subclass of the Constraint class and it defines additional constraint resources, create an offset resource list for the constraint part as well. Instead of using <b>XtOffset</b> for the offset, the widget uses <b>XmConstraintPartOffset</b> in the constraint resource list.</p>

<pre>XmPartResource resources[] = {
        {       BarNxyz, BarCXyz, XmRBoolean, sizeof(Boolean),
                XmPartOffset(Bar,xyz), XmRImmediate, (XtPointer)False } };
XmPartResource constraints[] = {
        {       BarNmaxWidth, BarNMaxWidth,
          XmRDimension, sizeof(Dimension),
          XmConstraintPartOffset(Bar,max_width),
          XmRImmediate, (XtPointer)100 } };</pre>
<p>Instead of putting the widget size in the class record, the widget puts the widget part size in the same field. If the widget is a subclass of the Constraint class, instead of putting the widget constraint record size in the class record, the widget puts the widget constraint part size in the same field.</p>
<p>Instead of putting <b>XtVersion</b> in the class record, the widget puts <b>XtVersionDontCheck</b> in the class record.</p>
<p>Define a variable, of type <b>XmOffsetPtr</b>, to point to the offset record. If the widget is a subclass of the Constraint class, define a variable of type <b>XmOffsetPtr</b> to point to the constraint offset record. These can be part of the widget's class record or separate global variables.</p>
<p>In class initialization, the widget calls <b>XmResolveAllPartOffsets</b>, passing it pointers to the class record, the address of the offset record, and the address of the constraint offset record. If the widget not is a subclass of the Constraint class, it should pass NULL as the address of the constraint offset record. This does several things:</p>
<dl> 
<dt> •</dt> 
<dd>Adds the superclass (which, by definition, has already been initialized) size field to the part size field</dd> 
<dt> •</dt> 
<dd>If the widget is a subclass of the Constraint class, adds the superclass constraint size field to the constraint size field</dd> 
<dt> •</dt> 
<dd>Allocates an array based upon the number of superclasses</dd> 
<dt> •</dt> 
<dd>If the widget is a subclass of the constraint class, allocates an array for the constraint offset record</dd> 
<dt> •</dt> 
<dd>Fills in the offsets of all the widget parts and constraint parts with the appropriate values, determined by examining the size fields of all superclass records</dd> 
<dt> •</dt> 
<dd>Uses the part offset array to modify the offset entries in the resource list to be real offsets, in place</dd>
</dl>
<p>The widget defines a constant that will be the index to its part structure in the offsets array. The value should be 1 greater than the index of the widget's superclass. Constants defined for all <b>Xm</b> widgets can be found in <b>XmP.h</b>.</p>

<pre>#define BarIndex (XmBulletinBIndex + 1)</pre>
<p>Instead of accessing fields directly, the widget must always go through the offset table. The <b>XmField</b> and <b>XmConstraintField</b> macros help you access these fields. Because the <b>XmPartOffset</b>, <b>XmConstraintPartOffset</b>, <b>XmField</b>, and <b>XmConstraintField</b> macros concatenate things, you must ensure that there is no space after the part argument. For example, the following macros do not work because of the space after the part (Label) argument:</p>

<pre>XmField(w, offset, Label, text, char *)
XmPartOffset(Label, text).</pre>
<p>Therefore, you must not have any spaces after the part (Label) argument, as illustrated here:</p>

<pre>XmField(w, offset, Label, text, char *)</pre>
<p>You can define macros for each field to make this easier. Assume an integer field <i>xyz</i>:</p>

<pre>#define BarXyz(w) (*(int *)(((char *) w) + \
        offset[BarIndex] + XtOffset(BarPart,xyz)))</pre>
<p>For constraint field <i>max_width</i>:</p>

<pre>#define BarMaxWidth(w) \
        XmConstraintField(w,constraint_offsets,Bar,max_width,Dimension)</pre>
<p>The parameters for <b>XmResolveAllPartOffsets</b> are</p>
<dl> 
<dt><i>widget_class</i></dt> 
<dd>Specifies the widget class pointer for the created widget</dd> 
<dt><i>offset</i></dt> 
<dd>Returns the offset record</dd> 
<dt><i>constraint_offset</i></dt> 
<dd>Returns the constraint offset record</dd>
</dl> <h2>RELATED INFORMATION</h2>
<p><b><a href="/docs/linux/man/3-xmresolvepartoffsets/">XmResolvePartOffsets</a></b>(3).</p>

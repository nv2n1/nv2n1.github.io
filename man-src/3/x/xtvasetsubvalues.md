---
title: "xtvasetsubvalues(3)"
name: "xtvasetsubvalues"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtvasetsubvalues/"
description: "XtSetValues, XtVaSetValues, XtSetSubvalues, XtVaSetSubvalues, XtGetValues, XtVaGetValues, XtGetSubvalues, XtVaGetSubvalues – obtain and set widget resources"
---

<p>XtSetValues, XtVaSetValues, XtSetSubvalues, XtVaSetSubvalues, XtGetValues, XtVaGetValues, XtGetSubvalues, XtVaGetSubvalues – obtain and set widget resources</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtSetValues(Widget <i>w</i>, ArgList <i>args</i>, Cardinal <i>num_args</i>);</p>
<p>void XtVaSetValues(Widget <i>w</i>, ...);</p>
<p>void XtSetSubvalues(XtPointer <i>base</i>, XtResourceList <i>resources</i>, Cardinal <i>num_resources</i>, ArgList <i>args</i>, Cardinal <i>num_args</i>);</p>
<p>void XtVaSetSubvalues(XtPointer <i>base</i>, XtResourceList <i>resources</i>, Cardinal <i>num_resources</i>, ...);</p>
<p>void XtGetValues(Widget <i>w</i>, ArgList <i>args</i>, Cardinal <i>num_args</i>);</p>
<p>void XtVaGetValues(Widget <i>w</i>, ...);</p>
<p>void XtGetSubvalues(XtPointer <i>base</i>, XtResourceList <i>resources</i>, Cardinal <i>num_resources</i>, ArgList <i>args</i>, Cardinal <i>num_args</i>);</p>
<p>void XtVaGetSubvalues(XtPointer <i>base</i>, XtResourceList <i>resources</i>, Cardinal <i>num_resources</i>, ...);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>args</i></dt> 
<dd>Specifies the argument list of name/address pairs that contain the resource name and either the address into which the resource value is to be stored or their new values.</dd> 
<dt><i>base</i></dt> 
<dd>Specifies the base address of the subpart data structure where the resources should be retrieved or written.</dd> 
<dt><i>num_args</i></dt> 
<dd>Specifies the number of arguments in the argument list.</dd> 
<dt><i>resources</i></dt> 
<dd>Specifies the nonwidget resource list or values.</dd> 
<dt><i>num_resources</i></dt> 
<dd>Specifies the number of resources in the resource list.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the widget.</dd> 
<dt><i>...</i></dt> 
<dd>Specifies the variable argument list of name/address pairs that contain the resource name and either the address into which the resource value is to be stored or their new values.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtSetValues</b> function starts with the resources specified for the <b>Core</b> widget fields and proceeds down the subclass chain to the widget. At each stage, it writes the new value (if specified by one of the arguments) or the existing value (if no new value is specified) to a new widget data record. <b>XtSetValues</b> then calls the set_values procedures for the widget in superclass-to-subclass order. If the widget has any non-NULL set_values_hook fields, these are called immediately after the corresponding set_values procedure. This procedure permits subclasses to set nonwidget data for <b>XtSetValues</b>.</p>
<p>If the widget's parent is a subclass of <b>constraintWidgetClass</b>, <b>XtSetValues</b> also updates the widget's constraints. It starts with the constraint resources specified for <b>constraintWidgetClass</b> and proceeds down the subclass chain to the parent's class. At each stage, it writes the new value or the existing value to a new constraint record. It then calls the constraint set_values procedures from <b>constraintWidgetClass</b> down to the parent's class. The constraint set_values procedures are called with widget arguments, as for all set_values procedures, not just the constraint record arguments, so that they can make adjustments to the desired values based on full information about the widget.</p>
<p><b>XtSetValues</b> determines if a geometry request is needed by comparing the current widget to the new widget. If any geometry changes are required, it makes the request, and the geometry manager returns <b>XtGeometryYes</b>, <b>XtGeometryAlmost</b>, or <b>XtGeometryNo</b>. If <b>XtGeometryYes</b>, <b>XtSetValues</b> calls the widget's resize procedure. If <b>XtGeometryNo</b>, <b>XtSetValues</b> resets the geometry fields to their original values. If <b>XtGeometryAlmost</b>, <b>XtSetValues</b> calls the set_values_almost procedure, which determines what should be done and writes new values for the geometry fields into the new widget. <b>XtSetValues</b> then repeats this process, deciding once more whether the geometry manager should be called.</p>
<p>Finally, if any of the set_values procedures returned <b>True</b>, <b>XtSetValues</b> causes the widget's expose procedure to be invoked by calling the Xlib <b>XClearArea</b> function on the widget's window.</p>
<p>The <b>XtSetSubvalues</b> function stores resources into the structure identified by base.</p>
<p>The <b>XtGetValues</b> function starts with the resources specified for the core widget fields and proceeds down the subclass chain to the widget. The value field of a passed argument list should contain the address into which to store the corresponding resource value. It is the caller's responsibility to allocate and deallocate this storage according to the size of the resource representation type used within the widget.</p>
<p>If the widget's parent is a subclass of <b>constraintWidgetClass</b>, <b>XtGetValues</b> then fetches the values for any constraint resources requested. It starts with the constraint resources specified for <b>constraintWidgetClass</b> and proceeds down to the subclass chain to the parent's constraint resources. If the argument list contains a resource name that is not found in any of the resource lists searched, the value at the corresponding address is not modified. Finally, if the get_values_hook procedures are non-NULL, they are called in superclass-to-subclass order after all the resource values have been fetched by <b>XtGetValues</b>. This permits a subclass to provide nonwidget resource data to <b>XtGetValues</b>.</p>
<p>The <b>XtGetSubvalues</b> function obtains resource values from the structure identified by base.</p> <h2>SEE ALSO</h2>
<p><i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>

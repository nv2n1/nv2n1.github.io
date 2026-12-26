---
title: "xtvacreatemanagedwidget(3)"
name: "xtvacreatemanagedwidget"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtvacreatemanagedwidget/"
description: "XtCreateWidget, XtVaCreateWidget, XtCreateManagedWidget, XtVaCreateManagedWidget, XtDestroyWidget – create and destroy widgets"
---

<p>XtCreateWidget, XtVaCreateWidget, XtCreateManagedWidget, XtVaCreateManagedWidget, XtDestroyWidget – create and destroy widgets</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>Widget XtCreateWidget(const char *<i>name</i>, WidgetClass <i>widget_class</i>, Widget <i>parent</i>, ArgList <i>args</i>, Cardinal <i>num_args</i>);</p>
<p>Widget XtVaCreateWidget(const char *<i>name</i>, WidgetClass <i>widget_class</i>, Widget <i>parent</i>, ...);</p>
<p>Widget XtCreateManagedWidget(const char *<i>name</i>, WidgetClass <i>widget_class</i>, Widget <i>parent</i>, ArgList <i>args</i>, Cardinal <i>num_args</i>);</p>
<p>Widget XtVaCreateManagedWidget(const char *<i>name</i>, WidgetClass <i>widget_class</i>, Widget <i>parent</i>, ...);</p>
<p>void XtDestroyWidget(Widget <i>w</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>args</i></dt> 
<dd>Specifies the argument list to override the resource defaults.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the resource name for the created widget, which is used for retrieving resources and, for that reason, should not be the same as any other widget that is a child of same parent.</dd> 
<dt><i>num_args</i></dt> 
<dd>Specifies the number of arguments in the argument list.</dd> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the widget.</dd> 
<dt><i>widget_class</i></dt> 
<dd>Specifies the widget class pointer for the created widget.</dd> 
<dt><i>...</i></dt> 
<dd>Specifies the variable argument list to override the resource defaults.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtCreateWidget</b> function performs much of the boilerplate operations of widget creation:</p>
<ul> <li>Checks to see if the class_initialize procedure has been called for this class and for all superclasses and, if not, calls those necessary in a superclass-to-subclass order.</li> <li>Allocates memory for the widget instance.</li> <li>If the parent is a subclass of <b>constraintWidgetClass</b>, it allocates memory for the parent's constraints and stores the address of this memory into the constraints field.</li> <li>Initializes the core nonresource data fields (for example, parent and visible).</li> <li>Initializes the resource fields (for example, background_pixel) by using the resource lists specified for this class and all superclasses.</li> <li>If the parent is a subclass of <b>constraintWidgetClass</b>, it initializes the resource fields of the constraints record by using the constraint resource list specified for the parent's class and all superclasses up to <b>constraintWidgetClass</b>.</li> <li>Calls the initialize procedures for the widget by starting at the <b>Core</b> initialize procedure on down to the widget's initialize procedure.</li> <li>If the parent is a subclass of <b>compositeWidgetClass</b>, it puts the widget into its parent's children list by calling its parent's insert_child procedure. For further information, see Section 3.5.</li> <li>If the parent is a subclass of <b>constraintWidgetClass</b>, it calls the constraint initialize procedures, starting at <b>constraintWidgetClass</b> on down to the parent's constraint initialize procedure.</li>
</ul>
<p>Note that you can determine the number of arguments in an argument list by using the <b>XtNumber</b> macro. For further information, see Section 11.1.</p>
<p>The <b>XtCreateManagedWidget</b> function is a convenience routine that calls <b>XtCreateWidget</b> and <b>XtManageChild</b>.</p>
<p>The <b>XtDestroyWidget</b> function provides the only method of destroying a widget, including widgets that need to destroy themselves. It can be called at any time, including from an application callback routine of the widget being destroyed. This requires a two-phase destroy process in order to avoid dangling references to destroyed widgets.</p>
<p>In phase one, <b>XtDestroyWidget</b> performs the following:</p>
<ul> <li>If the being_destroyed field of the widget is <b>True</b>, it returns immediately.</li> <li>Recursively descends the widget tree and sets the being_destroyed field to <b>True</b> for the widget and all children.</li> <li>Adds the widget to a list of widgets (the destroy list) that should be destroyed when it is safe to do so.</li>
</ul>
<p>Entries on the destroy list satisfy the invariant that if w2 occurs after w1 on the destroy list then w2 is not a descendent of w1. (A descendant refers to both normal and pop-up children.)</p>
<p>Phase two occurs when all procedures that should execute as a result of the current event have been called (including all procedures registered with the event and translation managers), that is, when the current invocation of <b>XtDispatchEvent</b> is about to return or immediately if not in <b>XtDispatchEvent</b>.</p>
<p>In phase two, <b>XtDestroyWidget</b> performs the following on each entry in the destroy list:</p>
<ul> <li>Calls the destroy callback procedures registered on the widget (and all descendants) in post-order (it calls children callbacks before parent callbacks).</li> <li>If the widget's parent is a subclass of <b>compositeWidgetClass</b> and if the parent is not being destroyed, it calls <b>XtUnmanageChild</b> on the widget and then calls the widget's parent's delete_child procedure (see Section 3.4).</li> <li>If the widget's parent is a subclass of <b>constraintWidgetClass</b>, it calls the constraint destroy procedure for the parent, then the parent's superclass, until finally it calls the constraint destroy procedure for <b>constraintWidgetClass</b>.</li> <li>Calls the destroy methods for the widget (and all descendants) in post-order. For each such widget, it calls the destroy procedure declared in the widget class, then the destroy procedure declared in its superclass, until finally it calls the destroy procedure declared in the Core class record.</li> <li>Calls <b>XDestroyWindow</b> if the widget is realized (that is, has an X window). The server recursively destroys all descendant windows.</li> <li>Recursively descends the tree and deallocates all pop-up widgets, constraint records, callback lists and, if the widget is a subclass of <b>compositeWidgetClass</b>, children.</li>
</ul> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-xtappcreateshell/">XtAppCreateShell</a>(3), <a href="/docs/linux/man/3-xtcreatepopupshell/">XtCreatePopupShell</a>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>

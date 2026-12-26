---
title: "xtgetconstraintresourcelist(3)"
name: "xtgetconstraintresourcelist"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtgetconstraintresourcelist/"
description: "XtGetResourceList, XtGetConstraintResourceList – obtain resource list"
---

<p>XtGetResourceList, XtGetConstraintResourceList – obtain resource list</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtGetResourceList(WidgetClass <i>class</i>, XtResourceList *<i>resources_return</i>, Cardinal *<i>num_resources_return</i>);</p>
<p>void XtGetConstraintResourceList(WidgetClass <i>class</i>, XtResourceList *<i>resources_return</i>, Cardinal *<i>num_resources_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>num_resources_return</i></dt> 
<dd>Specifies a pointer to where to store the number of entries in the resource list.</dd> 
<dt><i>resources_return</i></dt> 
<dd>Specifies a pointer to where to store the returned resource list. The caller must free this storage using <b>XtFree</b> when done with it.</dd> 
<dt><i>widget_class</i></dt> 
<dd>Specifies the widget class for which you want the list.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>If <b>XtGetResourceList</b> is called before the widget class is initialized (that is, before the first widget of that class has been created), <b>XtGetResourceList</b> returns the resource list as specified in the widget class record. If it is called after the widget class has been initialized, <b>XtGetResourceList</b> returns a merged resource list that contains the resources for all superclasses. The list returned by <b>XtGetResourceList</b> should be freed using <b>XtFree</b> when it is no longer needed.</p>
<p>If <b>XtGetConstraintResourceList</b> is called before the widget class is initialized (that is, before the first widget of that class has been created), <b>XtGetConstraintResourceList</b> returns the resource list as specified in the widget class Constraint part record. If it is called after the widget class has been initialized, <b>XtGetConstraintResourceList</b> returns a merged resource list that contains the Constraint resources for all superclasses. If the specified class is not a subclass of <b>constraintWidgetClass</b>, <i>*resources_return</i> is set to NULL and <i>*num_resources_return</i> is set to zero. The list returned by <b>XtGetConstraintResourceList</b> should be freed using <b>XtFree</b> when it is no longer needed.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-xtgetsubresources/">XtGetSubresources</a>(3), <a href="/docs/linux/man/3-xtoffset/">XtOffset</a>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>

---
title: "mrmfetchwidgetoverride(3)"
name: "mrmfetchwidgetoverride"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mrmfetchwidgetoverride/"
description: "MrmFetchWidgetOverride – Fetches any indexed (UIL named) application widget. It overrides the arguments specified for this application widget in UIL \"MrmFetchWidgetOverride\" \"uil functions\" \"MrmFetchWidgetOverride\""
---

<p><b>MrmFetchWidgetOverride</b> – Fetches any indexed (UIL named) application widget. It overrides the arguments specified for this application widget in UIL &quot;MrmFetchWidgetOverride&quot; &quot;uil functions&quot; &quot;MrmFetchWidgetOverride&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Mrm/MrmPublic.h&gt;
Cardinal MrmFetchWidgetOverride(
MrmHierarchy hierarchy_id,
String index,
Widget parent_widget,
String override_name,
ArgList override_args,
Cardinal override_num_args,
Widget *widget,
MrmType *class);</code></pre><p>"MRM function" "MrmFetchWidgetOverride" "MrmFetchWidgetOverride" "definition"</p><h2>DESCRIPTION</h2>
<p>The <b>MrmFetchWidgetOverride</b> function &quot;MrmFetchWidgetOverride&quot; &quot;description&quot; is the extended version of <b>MrmFetchWidget</b>. It is identical to <b>MrmFetchWidget</b>, except that it allows the caller to override the widget's name and any arguments that <b>MrmFetchWidget</b> would otherwise retrieve from the UID file or one of the defaulting mechanisms. That is, the override argument list is not limited to those arguments in the UID file.</p>
<p>The override arguments apply only to the widget fetched and returned by this function. Its children (subtree) do not receive any override parameters.</p>
<dl> 
<dt><i>hierarchy_id</i></dt> 
<dd>Specifies the ID of the UID hierarchy that contains the interface definition. The value of <i>hierarchy_id</i> was returned in a previous call to <b>MrmOpenHierarchyPerDisplay</b>.</dd> 
<dt><i>index</i></dt> 
<dd>Specifies the UIL name of the widget to fetch.</dd> 
<dt><i>parent_widget</i></dt> 
<dd>Specifies the parent widget ID.</dd> 
<dt><i>override_name</i></dt> 
<dd>Specifies the name to override the widget name. Use a NULL value if you do not want to override the widget name.</dd> 
<dt><i>override_args</i></dt> 
<dd>Specifies the override argument list, exactly as given to <b>XtCreateWidget</b> (conversion complete and so forth). Use a NULL value if you do not want to override the argument list.</dd> 
<dt><i>override_num_args</i></dt> 
<dd>Specifies the number of arguments in <i>override_args</i>.</dd> 
<dt><i>widget</i></dt> 
<dd>Returns the widget ID of the created widget.</dd> 
<dt><i>class</i></dt> 
<dd>Returns the class code identifying MRM's widget class. Literals identifying MRM widget class codes are defined in the include file <b>Mrm/MrmPublic.h</b>.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>&quot;MrmSUCCESS&quot; &quot;MrmBAD_HIERARCHY&quot; &quot;MrmNOT_FOUND&quot; &quot;MrmFAILURE&quot;</p>
<p>This function returns one of the following status return constants:</p>
<dl> 
<dt><b>MrmSUCCESS</b></dt> 
<dd>The function executed successfully.</dd> 
<dt><b>MrmBAD_HIERARCHY</b></dt> 
<dd>The hierarchy ID was invalid.</dd> 
<dt><b>MrmNOT_FOUND</b></dt> 
<dd>The widget was not found in UID hierarchy.</dd> 
<dt><b>MrmFAILURE</b></dt> 
<dd>The function failed.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-mrmopenhierarchyperdisplay/">MrmOpenHierarchyPerDisplay</a></b>(3), <b><a href="/docs/linux/man/3-mrmfetchwidget/">MrmFetchWidget</a></b>(3).</p>

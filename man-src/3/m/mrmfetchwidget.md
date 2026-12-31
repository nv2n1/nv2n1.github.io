---
title: "mrmfetchwidget(3)"
name: "mrmfetchwidget"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mrmfetchwidget/"
description: "MrmFetchWidget – Fetches and creates an indexed (UIL named) application widget and its children \"MrmFetchWidget\" \"uil functions\" \"MrmFetchWidget\""
---

<p><b>MrmFetchWidget</b> – Fetches and creates an indexed (UIL named) application widget and its children &quot;MrmFetchWidget&quot; &quot;uil functions&quot; &quot;MrmFetchWidget&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Mrm/MrmPublic.h&gt;
Cardinal MrmFetchWidget(
MrmHierarchy hierarchy_id,
String index,
Widget parent_widget,
Widget *widget,
MrmType *class);</code></pre><p>"MRM function" "MrmFetchWidget" "MrmFetchWidget" "definition"</p><h2>DESCRIPTION</h2>
<p>The <b>MrmFetchWidget</b> function &quot;MrmFetchWidget&quot; &quot;description&quot; fetches and creates an indexed application widget and its children. The indexed application widget is any widget that is named in UIL. In fetch operations, the fetched widget's subtree is also fetched and created. This widget must not appear as the child of a widget within its own subtree. <b>MrmFetchWidget</b> does not execute <b>XtManageChild</b> for the newly created widget.</p>
<p>All widgets fetched by a call to <b>MrmFetchWidget</b> are not managed at the time of their creation callbacks.</p>
<dl> 
<dt><i>hierarchy_id</i></dt> 
<dd>Specifies the ID of the <b>UID</b> hierarchy that contains the interface definition. The value of <i>hierarchy_id</i> was returned in a previous call to <b>MrmOpenHierarchyPerDisplay</b>.</dd> 
<dt><i>index</i></dt> 
<dd>Specifies the UIL name of the widget to fetch.</dd> 
<dt><i>parent_widget</i></dt> 
<dd>Specifies the parent widget ID.</dd> 
<dt><i>widget</i></dt> 
<dd>Returns the widget ID of the created widget.</dd> 
<dt><i>class</i></dt> 
<dd>This argument must be set to an actual pointer; it cannot be a NULL pointer. <b>MrmFetchWidget</b> sets this argument to an implementation dependent value.</dd>
</dl>
<p>An application can fetch any named widget in the <b>UID</b> hierarchy using <b>MrmFetchWidget</b>. <b>MrmFetchWidget</b> can be called at any time to fetch a widget that was not fetched at application startup. <b>MrmFetchWidget</b> can be used to defer fetching pop-up widgets until they are first referenced (presumably in a callback), and then used to fetch them once.</p>
<p><b>MrmFetchWidget</b> can also create multiple instances of a widget (and its subtree). In this case, the <b>UID</b> definition functions as a template; a widget definition can be fetched any number of times. An application can use this template to make multiple instances of a widget, for example, in a dialog box box or menu.</p>
<p>The index (UIL name) that identifies the widget must be known to the application.</p> <h2>RETURN</h2>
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
<p><b><a href="/docs/linux/man/3-mrmopenhierarchyperdisplay/">MrmOpenHierarchyPerDisplay</a></b>(3), <b><a href="/docs/linux/man/3-mrmfetchwidgetoverride/">MrmFetchWidgetOverride</a></b>(3).</p>

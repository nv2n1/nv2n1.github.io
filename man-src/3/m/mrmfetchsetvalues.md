---
title: "mrmfetchsetvalues(3)"
name: "mrmfetchsetvalues"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mrmfetchsetvalues/"
description: "MrmFetchSetValues – Fetches the values to be set from literals stored in UID files \"MrmFetchSetValues\" \"uil functions\" \"MrmFetchSetValues\""
---

<p><b>MrmFetchSetValues</b> – Fetches the values to be set from literals stored in UID files &quot;MrmFetchSetValues&quot; &quot;uil functions&quot; &quot;MrmFetchSetValues&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Mrm/MrmPublic.h&gt;
Cardinal MrmFetchSetValues(
MrmHierarchy hierarchy_id,
Widget widget,
ArgList args,
Cardinal num_args);</code></pre><p>"MRM function" "MrmFetchSetValues" "MrmFetchSetValues" "definition"</p><h2>DESCRIPTION</h2>
<p>The <b>MrmFetchSetValues</b> function is similar to <b>XtSetValues</b>, except that the values to be set are defined by the UIL named values that are stored in the UID hierarchy. &quot;MrmFetchSetValues&quot; &quot;description&quot; <b>MrmFetchSetValues</b> fetches the values to be set from literals stored in UID files.</p>
<dl> 
<dt><i>hierarchy_id</i></dt> 
<dd>Specifies the ID of the UID hierarchy that contains the specified literal. The value of <i>hierarchy_id</i> was returned in a previous call to <b>MrmOpenHierarchyPerDisplay</b>.</dd> 
<dt><i>widget</i></dt> 
<dd>Specifies the widget that is modified.</dd> 
<dt><i>args</i></dt> 
<dd>Specifies an argument list that identifies the widget arguments to be modified as well as the index (UIL name) of the literal that defines the value for that argument. The name part of each argument (<i>args[n].name</i>) must begin with the string <b>XmN</b> followed by the name that uniquely identifies this attribute tag. For example, <b>XmNwidth</b> is the attribute name associated with the core argument <i>width</i>. The value part (<i>args[n].value</i>) must be a string that gives the index (UIL name) of the literal. You must define all literals in UIL as exported values.</dd> 
<dt><i>num_args</i></dt> 
<dd>Specifies the number of entries in <i>args</i>.</dd>
</dl>
<p>This function sets the values on a widget, evaluating the values as public literal resource references resolvable from a UID hierarchy. Each literal is fetched from the hierarchy, and its value is modified and converted as required. This value is then placed in the argument list and used as the actual value for an <b>XtSetValues</b> call. <b>MrmFetchSetValues</b> allows a widget to be modified after creation using UID file values the same way creation values are used in <b>MrmFetchWidget</b>.</p>
<p>As in <b>MrmFetchWidget</b>, each argument whose value can be evaluated from the UID hierarchy is set in the widget. Values that are not found or values in which conversion errors occur are not modified.</p>
<p>Each entry in the argument list identifies an argument to be modified in the widget. The name part identifies the tag, which begins with <b>XmN</b>. The value part must be a string whose value is the index of the literal. Thus, the following code would modify the label resource of the widget to have the value of the literal accessed by the index <b>OK_button_label</b> in the hierarchy:</p>

<pre>args[n].name = XmNlabel;
args[n].value = &quot;OK_button_label&quot;;</pre> <h2>RETURN VALUE</h2>
<p>&quot;MrmSUCCESS&quot; &quot;MrmPARTIAL_SUCCESS&quot; &quot;MrmBAD_HIERARCHY&quot; &quot;MrmFAILURE&quot;</p>
<p>This function returns one of the following status return constants:</p>
<dl> 
<dt><b>MrmSUCCESS</b></dt> 
<dd>The function executed successfully.</dd> 
<dt><b>MrmPARTIAL_SUCCESS</b></dt> 
<dd>At least one literal was successfully fetched.</dd> 
<dt><b>MrmBAD_HIERARCHY</b></dt> 
<dd>The hierarchy ID was invalid.</dd> 
<dt><b>MrmFAILURE</b></dt> 
<dd>The function failed.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-mrmopenhierarchyperdisplay/">MrmOpenHierarchyPerDisplay</a></b>(3), <b><a href="/docs/linux/man/3-xtsetvalues/">XtSetValues</a></b>(3).</p>

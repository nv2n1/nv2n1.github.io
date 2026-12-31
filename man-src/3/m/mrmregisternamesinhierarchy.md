---
title: "mrmregisternamesinhierarchy(3)"
name: "mrmregisternamesinhierarchy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mrmregisternamesinhierarchy/"
description: "MrmRegisterNamesInHierarchy – Registers the values associated with the names referenced in UIL within a single hierarchy (for example, UIL callback function names or UIL identifier names)..."
---

<p><b>MrmRegisterNamesInHierarchy</b> – Registers the values associated with the names referenced in UIL within a single hierarchy (for example, UIL callback function names or UIL identifier names) &quot;MrmRegisterNamesIn\%Hierarchy&quot; &quot;uil functions&quot; &quot;MrmRegisterNamesIn\%Hierarchy&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Mrm/MrmPublic.h&gt;
Cardinal MrmRegisterNamesInHierarchy(
MrmHierarchy hierarchy_id,
MrmRegisterArglist register_list,
MrmCount register_count);</code></pre><p>"MRM function" "MrmRegisterNamesIn\%Hierarchy" "MrmRegisterNamesIn\%Hierarchy" "definition"</p><h2>DESCRIPTION</h2>
<p>The <b>MrmRegisterNamesInHierarchy</b> function &quot;MrmRegisterNamesIn\%Hierarchy&quot; &quot;description&quot; registers a vector of names and associated values for access in MRM. The values can be callback functions, pointers to user-defined data, or any other values. The information provided is used to resolve symbolic references occurring in UID files to their run-time values. For callbacks, this information provides the procedure address required by the Motif Toolkit. For names used as identifiers in UIL, this information provides any run-time mapping the application needs.</p>
<p>This function is similar to <b>MrmRegisterNames</b>, except that the scope of the names registered by <b>MrmRegisterNamesInHierarchy</b> is limited to the hierarchy specified by <i>hierarchy_id</i>, whereas the names registered by <b>MrmRegisterNames</b> have global scope. When MRM looks up a name, it first tries to find the name among those registered for the given hierarchy. If that lookup fails, it tries to find the name among those registered globally.</p>
<dl> 
<dt><i>hierarchy_id</i></dt> 
<dd>Specifies the hierarchy with which the names are to be associated.</dd> 
<dt><i>register_list</i></dt> 
<dd>Specifies a list of name/value pairs for the names to be registered. Each name is a case-sensitive, NULL-terminated ASCII string. Each value is a 32-bit quantity, interpreted as a procedure address if the name is a callback function, and uninterpreted otherwise.</dd> 
<dt><i>register_count</i></dt> 
<dd>Specifies the number of entries in <i>register_list</i>.</dd>
</dl>
<p>The names in the list are case-sensitive. The list can be either ordered or unordered.</p>
<p>Callback functions registered through <b>MrmRegisterNamesInHierarchy</b> can be either regular or creation callbacks. Regular callbacks have declarations determined by Motif Toolkit and user requirements. Creation callbacks have the same format as any other callback:</p>

<pre><b>void </b><b>CallBackProc</b><b></b>(
<b>Widget *</b><b>widget_id</b>,
<b>Opaque </b><b>tag</b>,
<b>XmAnyCallbackStruct *</b><b>callback_data</b>);</pre>
<dl> 
<dt><i>widget_id</i></dt> 
<dd>Specifies the widget ID associated with the widget performing the callback (as in any callback function).</dd> 
<dt><i>tag</i></dt> 
<dd>Specifies the tag value (as in any callback function).</dd> 
<dt><i>callback_data</i></dt> 
<dd>Specifies a widget-specific data structure. This data structure has a minimum of two members: event and reason. The reason member is always set to <b>MrmCR_CREATE</b>.</dd>
</dl>
<p>Note that the widget name and parent are available from the widget record accessible through <i>widget_id</i>.</p> <h2>RETURN</h2>
<p>&quot;MrmSUCCESS&quot; &quot;MrmFAILURE&quot;</p>
<p>This function returns one of the following status return constants:</p>
<dl> 
<dt><b>MrmSUCCESS</b></dt> 
<dd>The function executed successfully.</dd> 
<dt><b>MrmFAILURE</b></dt> 
<dd>The function failed.</dd>
</dl>

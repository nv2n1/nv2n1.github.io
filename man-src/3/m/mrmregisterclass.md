---
title: "mrmregisterclass(3)"
name: "mrmregisterclass"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mrmregisterclass/"
description: "MrmRegisterClass – Saves the information needed for MRM to access the widget creation function for user-defined widgets \"MrmRegisterClass\" \"uil functions\" \"MrmRegisterClass\""
---

<p><b>MrmRegisterClass</b> – Saves the information needed for MRM to access the widget creation function for user-defined widgets &quot;MrmRegisterClass&quot; &quot;uil functions&quot; &quot;MrmRegisterClass&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Mrm/MrmPublic.h&gt;
Cardinal MrmRegisterClass(
MrmType class_code,
String class_name,
String create_name,
Widget (*create_proc) (),
WidgetClass class_record);</code></pre><p>"MRM function" "MrmRegisterClass" "MrmRegisterClass" "definition"</p><h2>DESCRIPTION</h2>
<p>The <b>MrmRegisterClass</b> function &quot;MrmRegisterClass&quot; &quot;description&quot; allows MRM to access user-defined widget classes. This function registers the necessary information for MRM to create widgets of this class. You must call <b>MrmRegisterClass</b> prior to fetching any user-defined class widget.</p>
<p><b>MrmRegisterClass</b> saves the information needed to access the widget creation function and to do type conversion of argument lists by using the information in MRM databases.</p>
<dl> 
<dt><i>class_code</i></dt> 
<dd>This argument is ignored; it is present for compatibility with previous releases.</dd> 
<dt><b>class_name</b></dt> 
<dd>This argument is ignored; it is present for compatibility with previous releases.</dd> 
<dt><i>create_name</i></dt> 
<dd>Specifies the case-sensitive name of the low-level widget creation function for the class. An example from the Motif Toolkit is <b>XmCreateLabel</b>. Arguments are <i>parent_widget</i>, <i>name</i>, <i>override_arglist</i>, and <i>override_argcount</i>.</dd> 
 
<dd>For user-defined widgets, <i>create_name</i> is the creation procedure in the UIL that defines this widget.</dd> 
<dt><b>create_proc</b></dt> 
<dd>Specifies the address of the creation function that you named in <i>create_name</i>.</dd> 
<dt><i>class_record</i></dt> 
<dd>Specifies a pointer to the class record.</dd>
</dl> <h2>RETURN</h2>
<p>&quot;MrmSUCCESS&quot; &quot;MrmFAILURE&quot;</p>
<p>This function returns one of the following status return constants:</p>
<dl> 
<dt><b>MrmSUCCESS</b></dt> 
<dd>The function executed successfully.</dd> 
<dt><b>MrmFAILURE</b></dt> 
<dd>The function failed.</dd>
</dl>

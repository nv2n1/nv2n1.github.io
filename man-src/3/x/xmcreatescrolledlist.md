---
title: "xmcreatescrolledlist(3)"
name: "xmcreatescrolledlist"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatescrolledlist/"
description: "XmCreateScrolledList – The List ScrolledList convenience creation function \"XmCreateScrolledList\" \"creation functions\" \"XmCreateScrolledList\""
---

<p><b>XmCreateScrolledList</b> – The List ScrolledList convenience creation function &quot;XmCreateScrolledList&quot; &quot;creation functions&quot; &quot;XmCreateScrolledList&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/List.h&gt;
Widget XmCreateScrolledList(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateScrolledList</b> creates an instance of a List widget that is contained within a ScrolledWindow. The ScrolledWindow parent is created managed. All ScrolledWindow subarea widgets are automatically created by this function. The ID returned by this function is that of the List widget (not the ScrolledWindow widget). Use this widget ID for all operations on the List widget. Use the widget ID of the List widget's parent for all operations on the ScrolledWindow. To obtain the ID of the ScrolledWindow widget associated with the List widget, use the Xt Intrinsics <b>XtParent</b> function. The name of the ScrolledWindow created by this function is formed by concatenating <b>SW</b> onto the end of the <i>name</i> specified in the parameter list.</p>
<p>All arguments to either the List or the ScrolledWindow widget can be specified at creation time using this function. Changes to initial position and size are sent only to the ScrolledWindow widget. Other resources are sent to the List or the ScrolledWindow widget as appropriate. Note that the result of providing the <b>XmNdestroyCallback</b> resource in the creation <i>arglist</i> is unspecified. The application should use the <b>XtAddCallback</b> function to add callbacks to the appropriate widget (List or ScrolledWindow) after creating it.</p>
<p>This function forces the following initial values for ScrolledWindow resources:</p>
<dl> 
<dt> •</dt> 
<dd><b>XmNscrollingPolicy</b> is set to <b>XmAPPLICATION_DEFINED</b>.</dd> 
<dt> •</dt> 
<dd><b>XmNvisualPolicy</b> is set to <b>XmVARIABLE</b>.</dd> 
<dt> •</dt> 
<dd><b>XmNscrollBarDisplayPolicy</b> is set to <b>XmSTATIC</b>. (No initial value is forced for the List's <b>XmNscrollBarDisplayPolicy</b>.)</dd> 
<dt> •</dt> 
<dd><b>XmNshadowThickness</b> is set to 0 (zero).</dd> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget</dd> 
<dt><i>arglist</i></dt> 
<dd>Specifies the argument list</dd> 
<dt><i>argcount</i></dt> 
<dd>Specifies the number of attribute/value pairs in the argument list (<i>arglist</i>)</dd>
</dl>
<p>For a complete definition of List and its associated resources, see <b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the List widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3) and <b><a href="/docs/linux/man/3-xmscrolledwindow/">XmScrolledWindow</a></b>(3).</p>

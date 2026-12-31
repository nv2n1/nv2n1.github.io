---
title: "xmcreatescrolledtext(3)"
name: "xmcreatescrolledtext"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatescrolledtext/"
description: "XmCreateScrolledText – The Text ScrolledText convenience creation function \"XmCreateScrolledText\" \"creation functions\" \"XmCreateScrolledText\""
---

<p><b>XmCreateScrolledText</b> – The Text ScrolledText convenience creation function &quot;XmCreateScrolledText&quot; &quot;creation functions&quot; &quot;XmCreateScrolledText&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Text.h&gt;
Widget XmCreateScrolledText(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateScrolledText</b> creates an instance of a Text widget that is contained within a ScrolledWindow. The ScrolledWindow parent is created managed. All ScrolledWindow subarea widgets are automatically created by this function. The ID returned by this function is that of the Text widget (not the ScrolledWindow widget). Use this widget ID for all operations on the Text widget. Use the widget ID of the Text widget's parent for all operations on the ScrolledWindow. To obtain the ID of the ScrolledWindow widget associated with the Text widget, use the Xt Intrinsics <b>XtParent</b> function. The name of the ScrolledWindow created by this function is formed by concatenating the letters <b>SW</b> onto the end of the <i>name</i> specified in the parameter list.</p>
<p>The Text widget defaults to single-line text edit; therefore, no ScrollBars are displayed. The Text resource <b>XmNeditMode</b> must be set to <b>XmMULTI_LINE_EDIT</b> to display the ScrollBars. The results of placing a Text widget inside a ScrolledWindow when the Text's <b>XmNeditMode</b> is <b>XmSINGLE_LINE_EDIT</b> are undefined.</p>
<p>All arguments to either the Text or the ScrolledWindow widget can be specified at creation time with this function. Changes to initial position and size are sent only to the ScrolledWindow widget. Other resources are sent to the Text or the ScrolledWindow widget as appropriate. Note that the result of providing the <b>XmNdestroyCallback</b> resource in the creation <i>arglist</i> is unspecified. The application should use the <b>XtAddCallback</b> function to add callbacks to the appropriate widget (Text or ScrolledWindow) after creating it.</p>
<p>This function forces the following initial values for ScrolledWindow resources:</p>
<dl> 
<dt> •</dt> 
<dd><b>XmNscrollingPolicy</b> is set to <b>XmAPPLICATION_DEFINED</b>.</dd> 
<dt> •</dt> 
<dd><b>XmNvisualPolicy</b> is set to <b>XmVARIABLE</b>.</dd> 
<dt> •</dt> 
<dd><b>XmNscrollBarDisplayPolicy</b> is set to <b>XmSTATIC</b>.</dd> 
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
<p>For a complete definition of Text and its associated resources, see <b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the Text widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmscrolledwindow/">XmScrolledWindow</a></b>(3) and <b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p>

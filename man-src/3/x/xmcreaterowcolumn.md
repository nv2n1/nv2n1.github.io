---
title: "xmcreaterowcolumn(3)"
name: "xmcreaterowcolumn"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreaterowcolumn/"
description: "XmCreateRowColumn – The RowColumn widget creation function \"XmCreateRowColumn\" \"creation functions\" \"XmCreateRowColumn\""
---

<p><b>XmCreateRowColumn</b> – The RowColumn widget creation function &quot;XmCreateRowColumn&quot; &quot;creation functions&quot; &quot;XmCreateRowColumn&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/RowColumn.h&gt;
Widget XmCreateRowColumn(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateRowColumn</b> creates an instance of a RowColumn widget and returns the associated widget ID. If <b>XmNrowColumnType</b> is not specified, then it is created with <b>XmWORK_AREA</b>, which is the default.</p>
<p>If this function is used to create a Popup Menu of type <b>XmMENU_POPUP</b> or a Pulldown Menu of type <b>XmMENU_PULLDOWN</b>, a MenuShell widget is not automatically created as the parent of the menu pane. The application must first create the MenuShell by using either <b>XmCreateMenuShell</b> or the standard toolkit create function.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget</dd> 
<dt><i>arglist</i></dt> 
<dd>Specifies the argument list</dd> 
<dt><i>argcount</i></dt> 
<dd>Specifies the number of attribute/value pairs in the argument list (<i>arglist</i>)</dd>
</dl>
<p>For a complete definition of RowColumn and its associated resources, see <b><a href="/docs/linux/man/3-xmrowcolumn/">XmRowColumn</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the RowColumn widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcreatemenubar/">XmCreateMenuBar</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatemenushell/">XmCreateMenuShell</a></b>(3), <b><a href="/docs/linux/man/3-xmcreateoptionmenu/">XmCreateOptionMenu</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatepopupmenu/">XmCreatePopupMenu</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatepulldownmenu/">XmCreatePulldownMenu</a></b>(3), <b><a href="/docs/linux/man/3-xmcreateradiobox/">XmCreateRadioBox</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatesimplecheckbox/">XmCreateSimpleCheckBox</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatesimplemenubar/">XmCreateSimpleMenuBar</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatesimpleoptionmenu/">XmCreateSimpleOptionMenu</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatesimplepopupmenu/">XmCreateSimplePopupMenu</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatesimplepulldownmenu/">XmCreateSimplePulldownMenu</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatesimpleradiobox/">XmCreateSimpleRadioBox</a></b>(3), <b><a href="/docs/linux/man/3-xmcreateworkarea/">XmCreateWorkArea</a></b>(3), <b><a href="/docs/linux/man/3-xmrowcolumn/">XmRowColumn</a></b>(3), <b><a href="/docs/linux/man/3-xmvacreatesimplecheckbox/">XmVaCreateSimpleCheckBox</a></b>(3), <b><a href="/docs/linux/man/3-xmvacreatesimplemenubar/">XmVaCreateSimpleMenuBar</a></b>(3), <b><a href="/docs/linux/man/3-xmvacreatesimpleoptionmenu/">XmVaCreateSimpleOptionMenu</a></b>(3), <b><a href="/docs/linux/man/3-xmvacreatesimplepopupmenu/">XmVaCreateSimplePopupMenu</a></b>(3), <b><a href="/docs/linux/man/3-xmvacreatesimplepulldownmenu/">XmVaCreateSimplePulldownMenu</a></b>(3), and <b><a href="/docs/linux/man/3-xmvacreatesimpleradiobox/">XmVaCreateSimpleRadioBox</a></b>(3).</p>

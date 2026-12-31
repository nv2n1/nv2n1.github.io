---
title: "xmcreatesimplepopupmenu(3)"
name: "xmcreatesimplepopupmenu"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatesimplepopupmenu/"
description: "XmCreateSimplePopupMenu – A RowColumn widget convenience creation function \"XmCreateSimplePopupMenu\" \"creation functions\" \"XmCreateSimplePopupMenu\""
---

<p><b>XmCreateSimplePopupMenu</b> – A RowColumn widget convenience creation function &quot;XmCreateSimplePopupMenu&quot; &quot;creation functions&quot; &quot;XmCreateSimplePopupMenu&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/RowColumn.h&gt;
Widget XmCreateSimplePopupMenu(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateSimplePopupMenu</b> creates an instance of a RowColumn widget of type <b>XmMENU_POPUP</b> and returns the associated widget ID.</p>
<p>This routine creates a Popup menu pane and its button children. The name of each button is <b>button_</b><i>n</i>, where <i>n</i> is an integer from 0 (zero) to the number of buttons in the menu minus 1. The name of each separator is <b>separator_</b><i>n</i>, where <i>n</i> is an integer from 0 (zero) to the number of separators in the menu minus 1. The name of each title is <b>label_</b><i>n</i>, where <i>n</i> is an integer from 0 (zero) to the number of titles in the menu minus 1. Buttons, separators, and titles are named and created in the order in which they are specified in the RowColumn simple menu creation resources supplied in the argument list.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the widget ID of the parent of the MenuShell</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget</dd> 
<dt><i>arglist</i></dt> 
<dd>Specifies the argument list</dd> 
<dt><i>argcount</i></dt> 
<dd>Specifies the number of attribute/value pairs in the argument list (<i>arglist</i>)</dd>
</dl>
<p>A number of resources exist specifically for use with this and other simple menu creation routines. The only button types allowed in the <b>XmNbuttonType</b> resource are <b>XmCASCADEBUTTON</b>, <b>XmPUSHBUTTON</b>, <b>XmRADIOBUTTON</b>, <b>XmCHECKBUTTON</b>, <b>XmTITLE</b>, <b>XmSEPARATOR</b>, and <b>XmDOUBLE_SEPARATOR</b>. For a complete definition of RowColumn and its associated resources, see <b><a href="/docs/linux/man/3-xmrowcolumn/">XmRowColumn</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the RowColumn widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcreatepopupmenu/">XmCreatePopupMenu</a></b>(3), <b><a href="/docs/linux/man/3-xmcreaterowcolumn/">XmCreateRowColumn</a></b>(3), <b><a href="/docs/linux/man/3-xmrowcolumn/">XmRowColumn</a></b>(3), and <b><a href="/docs/linux/man/3-xmvacreatesimplepopupmenu/">XmVaCreateSimplePopupMenu</a></b>(3).</p>

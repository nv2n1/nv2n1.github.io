---
title: "xmcreatespinbox(3)"
name: "xmcreatespinbox"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatespinbox/"
description: "XmCreateSpinBox – The SpinBox creation function \"XmCreateSpinBox\" \"creation functions\" \"XmCreateSpinBox\""
---

<p><b>XmCreateSpinBox</b> – The SpinBox creation function &quot;XmCreateSpinBox&quot; &quot;creation functions&quot; &quot;XmCreateSpinBox&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/SpinB.h&gt;
(void)</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateSpinBox</b> creates a SpinBox widget.</p>
<p>This function creates a SpinBox with two arrows, but without any traversable children (choices to spin). The application can create text children to go with this parent SpinBox using <b>XmCreateTextField</b> or <b>XmCreateText</b>.</p>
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
<p>For a complete definition of SpinBox and its associated resources, see <b><a href="/docs/linux/man/3-xmspinbox/">XmSpinBox</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the SpinBox widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmspinbox/">XmSpinBox</a></b>(3)</p>

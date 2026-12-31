---
title: "xmtab(3)"
name: "xmtab"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtab/"
description: "XmTab – Data type for a tab stop \"XmTab\""
---

<p><b>XmTab</b> – Data type for a tab stop &quot;XmTab&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmTab</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTab</b> is a data structure that specifies a tab stop to be used in rendering an <b>XmString</b> containing tab components. An <b>XmTab</b> value contains a value, a unit type, an offset model (either <b>XmABSOLUTE</b> or <b>XmRELATIVE</b>), an alignment model (<b>XmALIGNMENT_BEGINNING</b>), and a decimal point character. The resource file syntax for <b>XmTab</b> is specified in the <b>XmTabList</b> reference page.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtabcreate/">XmTabCreate</a></b>(3), <b><a href="/docs/linux/man/3-xmtabfree/">XmTabFree</a></b>(3), <b><a href="/docs/linux/man/3-xmtabgetvalues/">XmTabGetValues</a></b>(3), <b><a href="/docs/linux/man/3-xmtablist/">XmTabList</a></b>(3), and <b><a href="/docs/linux/man/3-xmtabsetvalue/">XmTabSetValue</a></b>(3).</p>

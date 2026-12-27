---
title: "FcNameGetConstantFor(3)"
name: "fcnamegetconstantfor"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcnamegetconstantfor/"
description: "FcNameGetConstantFor – Lookup symbolic constant For object"
---

<p>FcNameGetConstantFor – Lookup symbolic constant For object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
const FcConstant * FcNameGetConstantFor (FcChar8 *string, char *object);</code></pre><h2>DESCRIPTION</h2>
<p>Return the FcConstant structure related to symbolic constant <i>string</i> for <i>object</i>.</p>

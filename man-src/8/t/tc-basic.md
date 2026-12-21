---
title: "tc-basic(8)"
name: "tc-basic"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tc-basic/"
description: "basic – basic traffic control filter"
---

<p>basic – basic traffic control filter</p> <h2>SYNOPSIS</h2>
<pre><code>tc filter ... basic [ match
    EMATCH_TREE ] [ action ACTION_SPEC ] [ classid
    CLASSID ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>basic</b> filter allows one to classify packets using the extended match infrastructure.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>action</b><i> ACTION_SPEC</i></dt> 
<dd>Apply an action from the generic actions framework on matching packets.</dd> 
<dt><b>classid</b><i> CLASSID</i></dt> 
<dd>Push matching packets into the class identified by <i>CLASSID</i>.</dd> 
<dt><b>match</b><i> EMATCH_TREE</i></dt> 
<dd>Match packets using the extended match infrastructure. See <b><a href="/docs/linux/man/8-tc-ematch/">tc-ematch</a></b>(8) for a detailed description of the allowed syntax in <i>EMATCH_TREE</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tc/">tc</a></b>(8), <b><a href="/docs/linux/man/8-tc-ematch/">tc-ematch</a></b>(8)</p>

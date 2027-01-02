---
title: "blt::cutbuffer(3)"
name: "blt-cutbuffer"
section: "3"
letter: "b"
url: "/docs/linux/man/3-blt-cutbuffer/"
description: "cutbuffer – Manipulate X cut buffer properties"
---

<p>cutbuffer – Manipulate X cut buffer properties</p> <h2>SYNOPSIS</h2>
<p>cutbuffer get ?number? cutbuffer rotate ?count? cutbuffer set value ?number?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>cutbuffer</b> command allows you to read or modify the eight X cut buffer properties. You can also rotate the buffers properties.</p> <h2>OPERATIONS</h2>
<p>The following operations are available for the <b>cutbuffer</b> command:</p>
<dl> 
<dt><b>cutbuffer get </b><i>?number?</i></dt> 
<dd>Returns the value of a cutbuffer <i>number</i>. <i>Number</i> must be a number between 0 and 7. The default is 0. The cutbuffer is returned exactly, except that NUL bytes are converted to '@' characters. If a cut buffer <i>number</i> does not exist, then <b>&quot;&quot;</b> is returned.</dd> 
<dt><b>cutbuffer rotate </b><i>?count?</i></dt> 
<dd>Rotates the cut buffers by <i>count</i>. <i>Count</i> must be a number between -7 and 7. The default is 1.</dd> 
<dt><b>cutbuffer set </b><i>value</i> ?<i>number</i>?</dt> 
<dd>Sets the cutbuffer <i>number</i> to <i>value</i>. <i>Number</i> must be a number between 0 and 7. The default is 0.</dd>
</dl> <h2>KEYWORDS</h2>
<p>cut buffer, property</p>

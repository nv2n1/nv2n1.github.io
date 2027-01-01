---
title: "CamlinternalMenhirLib.IncrementalEngine.SYMBOLS(3)"
name: "camlinternalmenhirlib-incrementalengine-symbols"
section: "3"
letter: "c"
url: "/docs/linux/man/3-camlinternalmenhirlib-incrementalengine-symbols/"
description: "CamlinternalMenhirLib.IncrementalEngine.SYMBOLS – no description"
---

<p>CamlinternalMenhirLib.IncrementalEngine.SYMBOLS – no description</p> <h2>Module type</h2>
<p>Module type CamlinternalMenhirLib.IncrementalEngine.SYMBOLS</p> <h2>Documentation</h2>
<p>Module type <b>SYMBOLS</b> <br/> = <b>sig end</b></p>

<p><i>type</i> <b>'a</b> <i>terminal</i></p>

<p><i>type</i> <b>'a</b> <i>nonterminal</i></p>

<p><i>type</i> <b>'a</b> <i>symbol</i> = <br/> | T <b>:</b> <b>'a0 terminal</b> <b>-&gt;</b> <b>'a0 symbol</b> <br/> | N <b>:</b> <b>'a1 nonterminal</b> <b>-&gt;</b> <b>'a1 symbol</b></p>

<p><i>type xsymbol</i> = <br/> | X <b>:</b> <b>'a symbol</b> <b>-&gt;</b> <b>xsymbol</b></p>

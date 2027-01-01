---
title: "Effect(3)"
name: "effect"
section: "3"
letter: "e"
url: "/docs/linux/man/3-effect/"
description: "Effect – Effects."
---

<p>Effect – Effects.</p> <h2>Module</h2>
<p>Module Effect</p> <h2>Documentation</h2>
<p>Module <b>Effect</b> <br/> : <b>sig end</b></p>

<p>Effects.</p>
<p>See 'Language extensions/Effect handlers' section in the manual.</p>

<p><b>Since</b> 5.0</p>

<p><b>Alert unstable.</b> The Effect interface may change in incompatible ways in the future.</p>

<p><i>type</i> <b>'a</b> <i>t</i> = <b>'a eff</b> = ..</p>

<p>The type of effects.</p>

<p><i>exception Unhandled</i> <b>:</b> <b>'a t</b> <b>-&gt;</b> <b>exn</b></p>

<p><b>Unhandled e</b> is raised when effect <b>e</b> is performed and there is no handler for it.</p>

<p><i>exception Continuation_already_resumed</i></p>

<p>Exception raised when a continuation is continued or discontinued more than once.</p>

<p><i>val perform</i> : <b>'a t -&gt; 'a</b></p>

<p><b>perform e</b> performs an effect <b>e</b> .</p>

<p><b>Raises Unhandled</b> if there is no handler for <b>e</b> .</p>

<p><i>module Deep :</i> <b>sig end</b></p>

<p><i>module Shallow :</i> <b>sig end</b></p>

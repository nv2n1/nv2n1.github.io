---
title: "CamlinternalMenhirLib.General(3)"
name: "camlinternalmenhirlib-general"
section: "3"
letter: "c"
url: "/docs/linux/man/3-camlinternalmenhirlib-general/"
description: "CamlinternalMenhirLib.General – no description"
---

<p>CamlinternalMenhirLib.General – no description</p> <h2>Module</h2>
<p>Module CamlinternalMenhirLib.General</p> <h2>Documentation</h2>
<p>Module <b>General</b> <br/> : <b>sig end</b></p>

<p><i>val take</i> : <b>int -&gt; 'a list -&gt; 'a list</b></p>

<p><i>val drop</i> : <b>int -&gt; 'a list -&gt; 'a list</b></p>

<p><i>val uniq</i> : <b>('a -&gt; 'a -&gt; int) -&gt; 'a list -&gt; 'a list</b></p>

<p><i>val weed</i> : <b>('a -&gt; 'a -&gt; int) -&gt; 'a list -&gt; 'a list</b></p>

<p><i>type</i> <b>'a</b> <i>stream</i> = <b>'a head Lazy.t</b></p>

<p><i>type</i> <b>'a</b> <i>head</i> = <br/> | Nil <br/> | Cons <b>of</b> <b>'a * 'a stream</b></p>

<p><i>val length</i> : <b>'a stream -&gt; int</b></p>

<p><i>val foldr</i> : <b>('a -&gt; 'b -&gt; 'b) -&gt; 'a stream -&gt; 'b -&gt; 'b</b></p>

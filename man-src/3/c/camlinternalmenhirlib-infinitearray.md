---
title: "CamlinternalMenhirLib.InfiniteArray(3)"
name: "camlinternalmenhirlib-infinitearray"
section: "3"
letter: "c"
url: "/docs/linux/man/3-camlinternalmenhirlib-infinitearray/"
description: "CamlinternalMenhirLib.InfiniteArray – no description"
---

<p>CamlinternalMenhirLib.InfiniteArray – no description</p> <h2>Module</h2>
<p>Module CamlinternalMenhirLib.InfiniteArray</p> <h2>Documentation</h2>
<p>Module <b>InfiniteArray</b> <br/> : <b>sig end</b></p>

<p><i>type</i> <b>'a</b> <i>t</i></p>

<p>This module implements infinite arrays. *</p>

<p><i>val make</i> : <b>'a -&gt; 'a t</b></p>

<p><b>make x</b> creates an infinite array, where every slot contains <b>x</b> . *</p>

<p><i>val get</i> : <b>'a t -&gt; int -&gt; 'a</b></p>

<p><b>get a i</b> returns the element contained at offset <b>i</b> in the array <b>a</b> . Slots are numbered 0 and up. *</p>

<p><i>val set</i> : <b>'a t -&gt; int -&gt; 'a -&gt; unit</b></p>

<p><b>set a i x</b> sets the element contained at offset <b>i</b> in the array <b>a</b> to <b>x</b> . Slots are numbered 0 and up. *</p>

<p><i>val extent</i> : <b>'a t -&gt; int</b></p>

<p><b>extent a</b> is the length of an initial segment of the array <b>a</b> that is sufficiently large to contain all <b>set</b> operations ever performed. In other words, all elements beyond that segment have the default value.</p>

<p><i>val domain</i> : <b>'a t -&gt; 'a array</b></p>

<p><b>domain a</b> is a fresh copy of an initial segment of the array <b>a</b> whose length is <b>extent a</b> .</p>

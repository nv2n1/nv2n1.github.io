---
title: "Ephemeron.K2.Bucket(3)"
name: "ephemeron-k2-bucket"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ephemeron-k2-bucket/"
description: "Ephemeron.K2.Bucket – no description"
---

<p>Ephemeron.K2.Bucket – no description</p> <h2>Module</h2>
<p>Module Ephemeron.K2.Bucket</p> <h2>Documentation</h2>
<p>Module <b>Bucket</b> <br/> : <b>sig end</b></p>

<p><i>type</i> <b>('k1, 'k2, 'd)</b> <i>t</i></p>

<p>A bucket is a mutable &quot;list&quot; of ephemerons.</p>

<p><i>val make</i> : <b>unit -&gt; ('k1, 'k2, 'd) t</b></p>
<p>Create a new bucket.</p>

<p><i>val add</i> : <b>('k1, 'k2, 'd) t -&gt; 'k1 -&gt; 'k2 -&gt; 'd -&gt; unit</b></p>
<p>Add an ephemeron to the bucket.</p>

<p><i>val remove</i> : <b>('k1, 'k2, 'd) t -&gt; 'k1 -&gt; 'k2 -&gt; unit</b></p>

<p><b>remove b k1 k2</b> removes from <b>b</b> the most-recently added ephemeron with keys <b>k1</b> and <b>k2</b> , or does nothing if there is no such ephemeron.</p>

<p><i>val find</i> : <b>('k1, 'k2, 'd) t -&gt; 'k1 -&gt; 'k2 -&gt; 'd option</b></p>
<p>Returns the data of the most-recently added ephemeron with the given keys, or <b>None</b> if there is no such ephemeron.</p>

<p><i>val length</i> : <b>('k1, 'k2, 'd) t -&gt; int</b></p>
<p>Returns an upper bound on the length of the bucket.</p>

<p><i>val clear</i> : <b>('k1, 'k2, 'd) t -&gt; unit</b></p>
<p>Remove all ephemerons from the bucket.</p>

---
title: "Ephemeron.Kn.Bucket(3)"
name: "ephemeron-kn-bucket"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ephemeron-kn-bucket/"
description: "Ephemeron.Kn.Bucket – no description"
---

<p>Ephemeron.Kn.Bucket – no description</p> <h2>Module</h2>
<p>Module Ephemeron.Kn.Bucket</p> <h2>Documentation</h2>
<p>Module <b>Bucket</b> <br/> : <b>sig end</b></p>

<p><i>type</i> <b>('k, 'd)</b> <i>t</i></p>

<p>A bucket is a mutable &quot;list&quot; of ephemerons.</p>

<p><i>val make</i> : <b>unit -&gt; ('k, 'd) t</b></p>
<p>Create a new bucket.</p>

<p><i>val add</i> : <b>('k, 'd) t -&gt; 'k array -&gt; 'd -&gt; unit</b></p>
<p>Add an ephemeron to the bucket.</p>

<p><i>val remove</i> : <b>('k, 'd) t -&gt; 'k array -&gt; unit</b></p>

<p><b>remove b k</b> removes from <b>b</b> the most-recently added ephemeron with keys <b>k</b> , or does nothing if there is no such ephemeron.</p>

<p><i>val find</i> : <b>('k, 'd) t -&gt; 'k array -&gt; 'd option</b></p>
<p>Returns the data of the most-recently added ephemeron with the given keys, or <b>None</b> if there is no such ephemeron.</p>

<p><i>val length</i> : <b>('k, 'd) t -&gt; int</b></p>
<p>Returns an upper bound on the length of the bucket.</p>

<p><i>val clear</i> : <b>('k, 'd) t -&gt; unit</b></p>
<p>Remove all ephemerons from the bucket.</p>

---
title: "Misc.Stdlib.Array(3)"
name: "misc-stdlib-array"
section: "3"
letter: "m"
url: "/docs/linux/man/3-misc-stdlib-array/"
description: "Misc.Stdlib.Array – Extensions to the Array module"
---

<p>Misc.Stdlib.Array – Extensions to the Array module</p> <h2>Module</h2>
<p>Module Misc.Stdlib.Array</p> <h2>Documentation</h2>
<p>Module <b>Array</b> <br/> : <b>sig end</b></p>

 <h3>Extensions to the Array module</h3>

<p><i>val exists2</i> : <b>('a -&gt; 'b -&gt; bool) -&gt; 'a array -&gt; 'b array -&gt; bool</b></p>
<p>Same as <b>Array.exists2</b> from the standard library.</p>

<p><i>val for_alli</i> : <b>(int -&gt; 'a -&gt; bool) -&gt; 'a array -&gt; bool</b></p>
<p>Same as <b>Array.for_all</b> from the standard library, but the function is applied with the index of the element as first argument, and the element itself as second argument.</p>

<p><i>val all_somes</i> : <b>'a option array -&gt; 'a array option</b></p>

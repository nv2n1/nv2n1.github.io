---
title: "Lazy_backtrack(3)"
name: "lazy_backtrack"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lazy_backtrack/"
description: "Lazy_backtrack – no description"
---

<p>Lazy_backtrack – no description</p> <h2>Module</h2>
<p>Module Lazy_backtrack</p> <h2>Documentation</h2>
<p>Module <b>Lazy_backtrack</b> <br/> : <b>sig end</b></p>

<p><i>type</i> <b>('a, 'b)</b> <i>t</i></p>

<p><i>type log</i></p>

<p><i>val force</i> : <b>('a -&gt; 'b) -&gt; ('a, 'b) t -&gt; 'b</b></p>

<p><i>val create</i> : <b>'a -&gt; ('a, 'b) t</b></p>

<p><i>val get_arg</i> : <b>('a, 'b) t -&gt; 'a option</b></p>

<p><i>val get_contents</i> : <b>('a, 'b) t -&gt; ('a, 'b) Either.t</b></p>

<p><i>val create_forced</i> : <b>'b -&gt; ('a, 'b) t</b></p>

<p><i>val create_failed</i> : <b>exn -&gt; ('a, 'b) t</b></p>

<p><i>val log</i> : <b>unit -&gt; log</b></p>

<p><i>val force_logged</i> : <b>log -&gt;</b> <b>('a -&gt; ('b, 'c) result) -&gt;</b> <b>('a, ('b, 'c) result) t -&gt; ('b, 'c) result</b></p>

<p><i>val backtrack</i> : <b>log -&gt; unit</b></p>

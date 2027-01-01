---
title: "Effect.Shallow(3)"
name: "effect-shallow"
section: "3"
letter: "e"
url: "/docs/linux/man/3-effect-shallow/"
description: "Effect.Shallow – no description"
---

<p>Effect.Shallow – no description</p> <h2>Module</h2>
<p>Module Effect.Shallow</p> <h2>Documentation</h2>
<p>Module <b>Shallow</b> <br/> : <b>sig end</b></p>

<p><i>type</i> <b>('a, 'b)</b> <i>continuation</i></p>

<p><b>('a,'b) continuation</b> is a delimited continuation that expects a <b>'a</b> value and returns a <b>'b</b> value.</p>

<p><i>val fiber</i> : <b>('a -&gt; 'b) -&gt; ('a, 'b) continuation</b></p>

<p><b>fiber f</b> constructs a continuation that runs the computation <b>f</b> .</p>

<p><i>type</i> <b>('a, 'b)</b> <i>handler</i> = { <br/> retc : <b>'a -&gt; 'b</b> ; <br/> exnc : <b>exn -&gt; 'b</b> ; <br/> effc : <b>'c. 'c Effect.t -&gt; (('c, 'a) continuation -&gt; 'b) option</b> ; <br/> }</p>

<p><b>('a,'b) handler</b> is a handler record with three fields -- <b>retc</b> is the value handler, <b>exnc</b> handles exceptions, and <b>effc</b> handles the effects performed by the computation enclosed by the handler.</p>

<p><i>val continue_with</i> : <b>('c, 'a) continuation -&gt;</b> <b>'c -&gt; ('a, 'b) handler -&gt; 'b</b></p>

<p><b>continue_with k v h</b> resumes the continuation <b>k</b> with value <b>v</b> with the handler <b>h</b> .</p>

<p><b>Raises Continuation_already_resumed</b> if the continuation has already been resumed.</p>

<p><i>val discontinue_with</i> : <b>('c, 'a) continuation -&gt;</b> <b>exn -&gt; ('a, 'b) handler -&gt; 'b</b></p>

<p><b>discontinue_with k e h</b> resumes the continuation <b>k</b> by raising the exception <b>e</b> with the handler <b>h</b> .</p>

<p><b>Raises Continuation_already_resumed</b> if the continuation has already been resumed.</p>

<p><i>val discontinue_with_backtrace</i> : <b>('a, 'b) continuation -&gt;</b> <b>exn -&gt; Printexc.raw_backtrace -&gt; ('b, 'c) handler -&gt; 'c</b></p>

<p><b>discontinue_with k e bt h</b> resumes the continuation <b>k</b> by raising the exception <b>e</b> with the handler <b>h</b> using the raw backtrace <b>bt</b> as the origin of the exception.</p>

<p><b>Raises Continuation_already_resumed</b> if the continuation has already been resumed.</p>

<p><i>val get_callstack</i> : <b>('a, 'b) continuation -&gt; int -&gt; Printexc.raw_backtrace</b></p>

<p><b>get_callstack c n</b> returns a description of the top of the call stack on the continuation <b>c</b> , with at most <b>n</b> entries.</p>

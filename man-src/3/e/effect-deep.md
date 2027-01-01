---
title: "Effect.Deep(3)"
name: "effect-deep"
section: "3"
letter: "e"
url: "/docs/linux/man/3-effect-deep/"
description: "Effect.Deep – no description"
---

<p>Effect.Deep – no description</p> <h2>Module</h2>
<p>Module Effect.Deep</p> <h2>Documentation</h2>
<p>Module <b>Deep</b> <br/> : <b>sig end</b></p>

<p>Deep handlers</p>
<p><i>type</i> <b>('a, 'b)</b> <i>continuation</i> = <b>('a, 'b) continuation</b></p>

<p><b>('a,'b) continuation</b> is a delimited continuation that expects a <b>'a</b> value and returns a <b>'b</b> value.</p>

<p><i>val continue</i> : <b>('a, 'b) continuation -&gt; 'a -&gt; 'b</b></p>

<p><b>continue k x</b> resumes the continuation <b>k</b> by passing <b>x</b> to <b>k</b> .</p>

<p><b>Raises Continuation_already_resumed</b> if the continuation has already been resumed.</p>

<p><i>val discontinue</i> : <b>('a, 'b) continuation -&gt; exn -&gt; 'b</b></p>

<p><b>discontinue k e</b> resumes the continuation <b>k</b> by raising the exception <b>e</b> in <b>k</b> .</p>

<p><b>Raises Continuation_already_resumed</b> if the continuation has already been resumed.</p>

<p><i>val discontinue_with_backtrace</i> : <b>('a, 'b) continuation -&gt;</b> <b>exn -&gt; Printexc.raw_backtrace -&gt; 'b</b></p>

<p><b>discontinue_with_backtrace k e bt</b> resumes the continuation <b>k</b> by raising the exception <b>e</b> in <b>k</b> using <b>bt</b> as the origin for the exception.</p>

<p><b>Raises Continuation_already_resumed</b> if the continuation has already been resumed.</p>

<p><i>type</i> <b>('a, 'b)</b> <i>handler</i> = { <br/> retc : <b>'a -&gt; 'b</b> ; <br/> exnc : <b>exn -&gt; 'b</b> ; <br/> effc : <b>'c. 'c Effect.t -&gt; (('c, 'b) continuation -&gt; 'b) option</b> ; <br/> }</p>

<p><b>('a,'b) handler</b> is a handler record with three fields -- <b>retc</b> is the value handler, <b>exnc</b> handles exceptions, and <b>effc</b> handles the effects performed by the computation enclosed by the handler.</p>

<p><i>val match_with</i> : <b>('c -&gt; 'a) -&gt; 'c -&gt; ('a, 'b) handler -&gt; 'b</b></p>

<p><b>match_with f v h</b> runs the computation <b>f v</b> in the handler <b>h</b> .</p>

<p><i>type</i> <b>'a</b> <i>effect_handler</i> = { <br/> effc : <b>'b. 'b Effect.t -&gt; (('b, 'a) continuation -&gt; 'a) option</b> ; <br/> }</p>

<p><b>'a effect_handler</b> is a deep handler with an identity value handler <b>fun x -&gt; x</b> and an exception handler that raises any exception <b>fun e -&gt; raise e</b> .</p>

<p><i>val try_with</i> : <b>('b -&gt; 'a) -&gt; 'b -&gt; 'a effect_handler -&gt; 'a</b></p>

<p><b>try_with f v h</b> runs the computation <b>f v</b> under the handler <b>h</b> .</p>

<p><i>val get_callstack</i> : <b>('a, 'b) continuation -&gt; int -&gt; Printexc.raw_backtrace</b></p>

<p><b>get_callstack c n</b> returns a description of the top of the call stack on the continuation <b>c</b> , with at most <b>n</b> entries.</p>

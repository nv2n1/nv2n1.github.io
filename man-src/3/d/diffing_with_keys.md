---
title: "Diffing_with_keys(3)"
name: "diffing_with_keys"
section: "3"
letter: "d"
url: "/docs/linux/man/3-diffing_with_keys/"
description: "Diffing_with_keys – When diffing lists where each element has a distinct key, we can refine the diffing patch by introducing two composite edit moves: swaps and moves."
---

<p>Diffing_with_keys – When diffing lists where each element has a distinct key, we can refine the diffing patch by introducing two composite edit moves: swaps and moves.</p> <h2>Module</h2>
<p>Module Diffing_with_keys</p> <h2>Documentation</h2>
<p>Module <b>Diffing_with_keys</b> <br/> : <b>sig end</b></p>

<p>When diffing lists where each element has a distinct key, we can refine the diffing patch by introducing two composite edit moves: swaps and moves.</p>

<p><b>Swap</b> s exchange the position of two elements. <b>Swap</b> cost is set to <b>2 * change - epsilon</b> . <b>Move</b> s change the position of one element. <b>Move</b> cost is set to <b>delete + addition - epsilon</b> .</p>
<p>When the cost <b>delete + addition</b> is greater than <b>change</b> and with those specific weights, the optimal patch with <b>Swap</b> s and <b>Move</b> s can be computed directly and cheaply from the original optimal patch.</p>

<p><i>type</i> <b>'a</b> <i>with_pos</i> = { <br/> pos : <b>int</b> ; <br/> data : <b>'a</b> ; <br/> }</p>

<p><i>val with_pos</i> : <b>'a list -&gt; 'a with_pos list</b></p>

<p><i>type</i> <b>('l, 'r, 'diff)</b> <i>mismatch</i> = <br/> | Name <b>of {</b> <br/> pos : <b>int</b> ; <br/> got : <b>string</b> ; <br/> expected : <b>string</b> ; <br/> types_match : <b>bool</b> ; <br/> } <br/> | Type <b>of {</b> <br/> pos : <b>int</b> ; <br/> got : <b>'l</b> ; <br/> expected : <b>'r</b> ; <br/> reason : <b>'diff</b> ; <br/> }</p>

<p><i>type</i> <b>('l, 'r, 'diff)</b> <i>change</i> = <br/> | Change <b>of</b> <b>('l, 'r, 'diff) mismatch</b> <br/> | Swap <b>of {</b> <br/> pos : <b>int * int</b> ; <br/> first : <b>string</b> ; <br/> last : <b>string</b> ; <br/> } <br/> | Move <b>of {</b> <br/> name : <b>string</b> ; <br/> got : <b>int</b> ; <br/> expected : <b>int</b> ; <br/> } <br/> | Insert <b>of {</b> <br/> pos : <b>int</b> ; <br/> insert : <b>'r</b> ; <br/> } <br/> | Delete <b>of {</b> <br/> pos : <b>int</b> ; <br/> delete : <b>'l</b> ; <br/> }</p>

<p>This specialized version of changes introduces two composite changes: <b>Move</b> and <b>Swap</b></p>

<p><i>val prefix</i> : <b>('l, 'r, 'diff) change Format_doc.printer</b></p>

<p><i>module Define :</i> <b>(D : sig end) -&gt; sig end</b></p>

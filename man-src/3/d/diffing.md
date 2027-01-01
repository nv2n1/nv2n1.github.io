---
title: "Diffing(3)"
name: "diffing"
section: "3"
letter: "d"
url: "/docs/linux/man/3-diffing/"
description: "Diffing – Parametric diffing"
---

<p>Diffing – Parametric diffing</p> <h2>Module</h2>
<p>Module Diffing</p> <h2>Documentation</h2>
<p>Module <b>Diffing</b> <br/> : <b>sig end</b></p>

<p>Parametric diffing</p>
<p>This module implements diffing over lists of arbitrary content. It is parameterized by</p>
<p>-The content of the two lists</p>
<p>-The equality witness when an element is kept</p>
<p>-The diffing witness when an element is changed</p>
<p>Diffing is extended to maintain state depending on the computed changes while walking through the two lists.</p>
<p>The underlying algorithm is a modified Wagner-Fischer algorithm (see &lt;https://en.wikipedia.org/wiki/Wagner%E2%80%93Fischer_algorithm&gt;).</p>
<p>We provide the following guarantee: Given two lists <b>l</b> and <b>r</b> , if different patches result in different states, we say that the state diverges.</p>
<p>-We always return the optimal patch on prefixes of <b>l</b> and <b>r</b> on which state does not diverge.</p>
<p>-Otherwise, we return a correct but non-optimal patch where subpatches with no divergent states are optimal for the given initial state.</p>
<p>More precisely, the optimality of Wagner-Fischer depends on the property that the edit-distance between a k-prefix of the left input and a l-prefix of the right input d(k,l) satisfies</p>
<p>d(k,l) = min ( del_cost + d(k-1,l), insert_cost + d(k,l-1), change_cost + d(k-1,l-1) )</p>
<p>Under this hypothesis, it is optimal to choose greedily the state of the minimal patch transforming the left k-prefix into the right l-prefix as a representative of the states of all possible patches transforming the left k-prefix into the right l-prefix.</p>
<p>If this property is not satisfied, we can still choose greedily a representative state. However, the computed patch is no more guaranteed to be globally optimal. Nevertheless, it is still a correct patch, which is even optimal among all explored patches.</p>

<p><i>module type Defs =</i> <b>sig end</b></p>

<p>The core types of a diffing implementation</p>

<p><i>type change_kind</i> = <br/> | Deletion <br/> | Insertion <br/> | Modification <br/> | Preservation</p>

<p>The kind of changes which is used to share printing and styling across implementation</p>

<p><i>val prefix</i> : <b>(int * change_kind) Format_doc.printer</b></p>

<p><i>val style</i> : <b>change_kind -&gt; Misc.Style.style list</b></p>

<p><i>type</i> <b>('left, 'right, 'eq, 'diff)</b> <i>change</i> = <br/> | Delete <b>of</b> <b>'left</b> <br/> | Insert <b>of</b> <b>'right</b> <br/> | Keep <b>of</b> <b>'left * 'right * 'eq</b> <br/> | Change <b>of</b> <b>'left * 'right * 'diff</b></p>

<p><i>val classify</i> : <b>('a, 'b, 'c, 'd) change -&gt; change_kind</b></p>

<p><i>module Define :</i> <b>(D : Defs) -&gt; sig end</b></p>

<p><b>Define(Defs)</b> creates the diffing types from the types defined in <b>Defs</b> and the functors that need to be instantatied with the diffing algorithm parameters</p>

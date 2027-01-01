---
title: "Ast_invariants(3)"
name: "ast_invariants"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ast_invariants/"
description: "Ast_invariants – Check AST invariants"
---

<p>Ast_invariants – Check AST invariants</p> <h2>Module</h2>
<p>Module Ast_invariants</p> <h2>Documentation</h2>
<p>Module <b>Ast_invariants</b> <br/> : <b>sig end</b></p>

<p>Check AST invariants</p>
<p>Warning: this module is unstable and part of <b>Compiler_libs</b> .</p>

<p><i>val structure</i> : <b>Parsetree.structure -&gt; unit</b></p>

<p><i>val signature</i> : <b>Parsetree.signature -&gt; unit</b></p>

<p><i>val check_loc_ghost</i> : <b>(Ast_iterator.iterator -&gt; Ast_iterator.iterator -&gt; 'a -&gt; unit) -&gt;</b> <b>'a -&gt; source_contents:string -&gt; unit</b></p>
<p>Checks the invariant of Location.t's loc_ghost field, that are stated in location.mli. This can be run with -dparsetree-loc-ghost-invariants, which is used slightly in the testsuite, but should be used more to find more of the places where the invariant is broken.</p>

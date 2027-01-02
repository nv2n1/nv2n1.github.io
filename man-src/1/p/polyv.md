---
title: "polyv(1)"
name: "polyv"
section: "1"
letter: "p"
url: "/docs/linux/man/1-polyv/"
description: "polyv"
---

<h3>Name</h3>
<p>polyv - utility to create and verify logical formulas checking properties of given H/V representations using logic solvers.</p> <h3>Synopsis</h3>
<p><b>polyv</b> <i>[input-files]</i></p> <h3>Description</h3>
<p>The input file or files are H- or V-representations of polyhedra in <i>lrs</i> format, and the output is a logical formula in <i>SMT-LIB</i> 2.6 format. Behavior depends on the options and number of input files provided. In many cases, it is easier and faster to use <i>lrs</i>, <i>mplrs</i> or other tools to check the following questions directly. <i>polyv</i> is an alternative approach intended for some examples where the direct approach is difficult.</p>
<p>First, <i>polyv</i> can be given a single H-representation defining a polyhedron P, along with a list of variables for a projection of P and an inequality I to test. The question is whether we have the same projection when I is deleted from P. If so we say I is redundant for the projection, otherwise it is non-redundant. <i>polyv</i> allows the use of SMT solvers to decide this question without performing the projection explicitly, producing a formula that is satisfiable iff the I is non-redundant for the projection. In addition, <i>polyv</i> it produce <i>lrs</i> inputs that verify witnesses of non-redundancy produced by an SMT solver.</p>
<p>Next, <i>polyv</i> can be given two representations defining polyhedra P and Q, where H-representations may contain projections. The question is whether P and Q are different polyhedra: <i>polyv</i> produces a formula that is satisfiable iff there is a point contained in exactly one of P and Q.</p>
<p>Finally, <i>polyv</i> can be given three representations defining polyhedra P, Q and R. The question is whether the intersection of P and Q is different from R: <i>polyv</i> produces a formula that is satisfiable iff there is a point contained in exactly one of R and the intersection.</p>
 <h3>File formats</h3>
<p>The input file is in <i>lrs</i> format (see <b><a href="/docs/linux/man/1-lrs/">lrs</a></b>(1)<b>)</b> consisting of (a) an H-representation of a polyhedron, (b) a projection to a subset of variables given by the <i>project</i> or <i>eliminate</i> options, and (c) an inequality to test given by the <i>redund</i> or <i>redund_list</i> options. Note that only &quot;linearity&quot;, &quot;redund&quot;, &quot;redund_list&quot;, &quot;project&quot; and &quot;eliminate&quot; options are supported, and the combination of redund/redund_list and project/eliminate options is both unique to polyv and required.</p>

<p>The output is in <i>SMT-LIB</i> 2.6 format using logic <i>LRA</i>. Solvers such as <i>z3</i> or <i>cvc5</i> support this logic. See The SMT-LIB Standard: Version 2.6 for details.</p>
 <h3>Usage</h3>
<p><b>polyv</b> [input-file] produces a logical formula satisfiable iff the first inequality given in a redund/redund_list option is redundant after projection according to a project/eliminate option. The solver can produce witnesses for non-redundant inequalities, i.e. an assignment to the variables whose image is in the projection only if the inequality is removed. No witness is produced if the inequality is redundant.</p>
<p>A witness of non-redundancy can be verified using two certificates. The first certificate specifies that the assignment to the variables is feasible when the inequality in question is removed. The second certificate asserts that when this inequality is added, no feasible assignment has the same projection. Certificates are produced using the following options.</p>
<p><b>polyv</b> -c 1 [input-file] reads a witness of non-redundancy on standard input and produces an lrs input file that should be feasible. The options in the input file should be the same as when the formula was produced.</p>
<p><b>polyv</b> -c 2 [input-file] reads a witness of non-redundancy on standard input and produces an lrs input file that should be infeasible. The options in the input file should be the same as when the formula was produced.</p>
<p><b>polyv</b> [input-file-1] [input-file-2] given two H/V representations, produces a logical formula satisfiable iff they define different polyhedra. Projections are supported in H-representations using the project or eliminate option. This can be used to e.g. verify H/V equivalency or fel projections.</p>
<p><b>polyv</b> [input-file-1] [input-file-2] [input-file-3] given three H/V representations, produces a logical formula satisfiable iff the intersection of polyhedra defined by input-file-1 and input-file-2 is not defined by input-file-3. Projections are supported in H-representations using the project or eliminate option.</p>
 <h3>Examples</h3>
<p>(1) Check if the first inequality in cp4.ine is redundant for projections. <br/> (a) To check for redundancy after the first variable is eliminated, add options &quot;redund_list 1 1&quot; and &quot;eliminate 1 1&quot; to cp4.ine. Then:</p>
<p> <br/> % polyv cp4.ine &gt; cp4-11.smt <br/> % z3 cp4-11.smt &gt; cp4-11.out <br/> or <br/> % cvc5 -L smt --produce-models cp4-11.smt &gt; cp4-11.out</p>
<p>The first line of cp4-11.out reads &quot;sat&quot; indicating that inequality 1 is non-redundant for eliminating variable 1. We can check the witness:</p>
<p> <br/> % polyv -c 1 cp4.ine &lt; cp4-11.out | lrs <br/> % polyv -c 2 cp4.ine &lt; cp4-11.out | lrs</p>
<p>The first certificate is feasible and second infeasible, so the witness proves non-redundancy for the projection. <br/> (b) To check for redunancy after variables 1 and 2 are eliminated, add options &quot;redund_list 1 1&quot; and &quot;eliminate 2 1 2&quot; to cp4.ine. Then</p>
<p> <br/> % polyv cp4.ine &gt; cp4-112.smt <br/> % z3 cp4-112.smt &gt; cp4-112.out <br/> or <br/> % cvc5 -L smt --produce-models cp4-112.smt &gt; cp4-112.out</p>
<p>The first line of cp4-112.out reads &quot;unsat&quot; indicating that inequality 1 is redundant for eliminating variables 1 and 2. In this case there is no witness.</p>

<p>(2) Check if given H- and V- representations define different polyhedra. <br/> (a) To check whether mp5.ine and mp5.ext (produced using lrs) define different polyhedra:</p>
<p> <br/> % polyv mp5.ine mp5.ext &gt; mp5hv.smt <br/> % z3 mp5hv.smt &gt; mp5hv.out</p>
<p>The first line of mp5hv.out reads &quot;unsat&quot; indicating that these two representations do not define different polyhedra (i.e. they are equivalent). <br/> (b) After removing the last vertex (the origin) from mp5.ext to create <br/> mp5missing.ext:</p>
<p> <br/> % polyv mp5.ine mp5missing.ext &gt; mp5hvm.smt <br/> % z3 mp5hvm.smt &gt; mp5hvm.out</p>
<p>The first line of mp5hvm.out reads &quot;sat&quot; indicating that these two representations define different polyhedra. <br/> Note that the H-representations are allowed to include projections.</p>
 <h3>Notes</h3>
<dl> 
<dt> 1.</dt> 
<dd>SMT-Lib Standards</dd>
</dl>
<p>http://smtlib.cs.uiowa.edu/language.shtml</p>
<dl> 
<dt> 2.</dt> 
<dd>z3</dd>
</dl>
<p>https://github.com/Z3Prover/z3/wiki</p>
<dl> 
<dt> 3.</dt> 
<dd>cvc5</dd>
</dl>
<p>https://cvc5.github.io/</p> <h3>Author</h3>
<p>Charles Jordan &lt;skip at res dot otaru-uc dot ac dot jp &gt;</p> <h3>See also</h3>
<p><b>lrslib</b>(5), <b><a href="/docs/linux/man/1-lrs/">lrs</a></b>(1)</p>

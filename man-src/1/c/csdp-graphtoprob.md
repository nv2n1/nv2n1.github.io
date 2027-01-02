---
title: "csdp-graphtoprob(1)"
name: "csdp-graphtoprob"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csdp-graphtoprob/"
description: "csdp – semidefinite program solver"
---

<p>csdp – semidefinite program solver</p> <h2>SYNOPSIS</h2>
<pre><code>csdp &lt;problemfile&gt; &lt;finalsolution&gt; &lt;initialsolution&gt;
csdp-complement &lt;inputgraph&gt; &lt;outputgraph&gt;
csdp-graphtoprob &lt;graph&gt; &lt;problemfile&gt;
csdp-randgraph &lt;rand_graph&gt; &lt;file&gt; &lt;n&gt; &lt;p&gt; [&lt;seed&gt;]
csdp-theta &lt;graph&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>csdp,</b> <b>csdp-complement,</b> <b>csdp-graphtoprob,</b> <b>csdp-randgraph</b> and <b>csdp-theta</b> commands.</p>
<p><b>csdp</b> -- interface to solve general semi-definite programs <br/> <b>csdp-complement</b> -- compute the complement of a graph and output it in csdp problem format <br/> <b>csdp-graphtoprob</b> -- convert graph into csdp problem format file <br/> <b>csdp-randgraph</b> -- generate a random graph <br/> <b>csdp-theta</b> -- solves the Lovasz thetha problem</p> <h2>OPTIONS</h2>
<p>A summary of options is included below. For a complete description, see <b>/usr/share/doc/coinor-csdp-doc/csdpuser.pdf.</b></p>
<dl> 
<dt><b>csdp</b></dt> 
<dd><b>inputproblem</b> in the SDPA sparse format</dd> 
<dt><b>problemfile</b></dt> 
<dd>is the name of a file containing the SDP problem in SDPA sparse format</dd> 
<dt><b>finalsolution</b></dt> 
<dd>is the optional name of a file in which to save the final solution</dd> 
<dt><b>initialsolution</b></dt> 
<dd>is the optional name of a file from which to take the initial solution.</dd>
</dl>
<p>CSDP searches for a file named <b>param.csdp</b> in the current directory. If no such file exists, then default values for all of CSDP’s parameters are used. If there is a parameter file, then CSDP reads the parameter values from this file. The default parameter values is given below (can be pasted into a file):</p>
<p>axtol=1.0e-8 <br/> atytol=1.0e-8 <br/> objtol=1.0e-8 <br/> pinftol=1.0e8 <br/> dinftol=1.0e8 <br/> maxiter=100 <br/> minstepfrac=0.90 <br/> maxstepfrac=0.97 <br/> minstepp=1.0e-8 <br/> minstepd=1.0e-8 <br/> usexzgap=1 <br/> tweakgap=0 <br/> affine=0 <br/> printlevel=1 <br/> perturbobj=1 <br/> fastmode=0</p>
<p><b>param.csdp file parameter description</b></p>
<dl> 
<dt><b>axtol</b></dt> 
<dd><b>atytol</b> <b>objtol</b> tolerances for primal feasibility, dual feasibility, and relative duality gap</dd> 
<dt><b>pinftol</b></dt> 
<dd><b>dinftol</b> tolerances used in determining primal and dual infeasibility</dd> 
<dt><b>maxiter</b></dt> 
<dd>plimit the total number of iterations that CSDP may use</dd> 
<dt><b>minstepfrac</b></dt> 
<dd><b>maxstepfrac</b> determine how close to the edge of the feasible region CSDP will step. If the primal or dual step is shorter than minstepp or minstepd, then CSDP declares a line search failure. <b>usexzgap</b> If parameter 0, then CSDP will use the objective function duality gap instead of the tr(XZ) gap</dd> 
<dt><b>tweakgap</b></dt> 
<dd>if set to 1, and usexzgap is set to 0, then CSDP will attempt to &quot;fix&quot; negative duality gaps.</dd> 
<dt><b>affine</b></dt> 
<dd>If parameter affine is set to 1, then CSDP will take only primal–dual affine steps and not make use of the barrier term. This can be useful for some problems that do not have feasible solutions that are strictly in the interior of the cone of semidefinite ma- trices. <b>printlevel</b> determines how much debugging information is output. Use printlevel=0 for no output and printlevel=1 for normal output. Higher values of printlevel will generate more debugging output.</dd> 
<dt><b>perturbobj</b></dt> 
<dd>determines whether the objective function will be perturbed to help deal with problems that have unbounded optimal solution sets. If per- turbobj is 0, then the objective will not be perturbed. If perturbobj=1, then the objective function will be perturbed by a default amount. Larger values of perturbobj (e.g. 100.0) increase the size of the perturbation. This can be helpful in solving some difficult problems.</dd> 
<dt><b>fastmode</b></dt> 
<dd>determines whether or not CSDP will skip certain time consuming operations that slightly improve the accuracy of the solutions. If fastmode is set to 1, then CSDP may be somewhat faster, but also somewhat less accurate.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dsdp5</b>(1),<b>theta</b>(1)</p>
<dl> 
<dt>The programs are documented fully in the accompanying .pdf documentation</dt> 
<dd>which can be found in <b>/usr/share/doc/coinor-csdp-doc</b> if the coinor-csdp-doc package is installed.</dd>
</dl> <h2>AUTHOR</h2>
<p>csdp was written by Brian Borchers et al.</p>
<p>This manual page was written by Soeren Sonnenburg &lt;sonne@debian.org&gt;, for the Debian project (but may be used by others).</p>

---
title: "AtteanX::Plan::SPARQLBGP(3)"
name: "atteanx-plan-sparqlbgp"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atteanx-plan-sparqlbgp/"
description: "AtteanX::Plan::SPARQLBGP – Plan for efficient evaluation of SPARQL BGPs on remote endpoints"
---

<p>AtteanX::Plan::SPARQLBGP – Plan for efficient evaluation of SPARQL BGPs on remote endpoints</p> <h2>SYNOPSIS</h2>
<p>This is typically only constructed by planning hacks deep in the code, but might look like:</p><pre><code>  use v5.14;
  use AtteanX::Plan::SPARQLBGP;
  my $new_bgp_plan = AtteanX::Plan::SPARQLBGP-&gt;new(children =&gt; [$some_quads],
                                                            distinct =&gt; 0,
                                                            ordered =&gt; []);</code></pre><h2>DESCRIPTION</h2>
<p>This plan class implements compiling basic graph patterns that can be joined remotely on a SPARQL endpoint.</p> <h3>Attributes and methods</h3>
<p>Consumes Attean::API::QueryTree, Attean::API::Plan and Attean::API::UnionScopeVariablesPlan, and introduces nothing new. The most notable attribute is:</p>
<dl> 
<dt>&quot;children&quot;</dt> 
<dd>which takes an arrayref of Attean::Plan::Quad objects to be included in the Basic Graph pattern that will be evaluated against the model.</dd>
</dl> <h2>OTHER DETAILS</h2>
<p>For author, copyright and other details, see AtteanX::Store::SPARQL.</p>

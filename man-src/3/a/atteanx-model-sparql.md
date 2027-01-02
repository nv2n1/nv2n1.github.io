---
title: "AtteanX::Model::SPARQL(3)"
name: "atteanx-model-sparql"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atteanx-model-sparql/"
description: "AtteanX::Model::SPARQL – Attean SPARQL Model"
---

<p>AtteanX::Model::SPARQL – Attean SPARQL Model</p> <h2>SYNOPSIS</h2>
<pre><code>  my $store = Attean-&gt;get_store('SPARQL')-&gt;new(endpoint_url =&gt; $url);
  my $model = AtteanX::Model::SPARQL-&gt;new( store =&gt; $store );</code></pre><h2>DESCRIPTION</h2>
<p>This model is in practice a thin wrapper around the underlying SPARQL store, that adds facilities only to allow quering and planning with quad semantics.</p>
<p>It consumes Attean::API::Model and Attean::API::CostPlanner and adds no new methods or attributes.</p> <h2>OTHER DETAILS</h2>
<p>For author, copyright and other details, see AtteanX::Store::SPARQL.</p>

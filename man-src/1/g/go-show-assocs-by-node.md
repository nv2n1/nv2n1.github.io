---
title: "go-show-assocs-by-node(1)"
name: "go-show-assocs-by-node"
section: "1"
letter: "g"
url: "/docs/linux/man/1-go-show-assocs-by-node/"
description: "go-show-assocs-by-node.pl – find association for a GO term"
---

<p>go-show-assocs-by-node.pl – find association for a GO term</p> <h2>SYNOPSIS</h2>
<pre><code>  go-show-assocs-by-node.pl -id GO:0008021 gene_ontology.obo gene_associations.fb</code></pre> <h2>ARGUMENTS</h2>
<p><i>-c</i></p>
<p>performs a count of gene products, rather than listing them</p>
<p><i>-e ERRFILE</i></p>
<p>writes parse errors in XML - defaults to STDERR (there should be no parse errors in well formed files)</p>
<p><i>-p FORMAT</i></p>
<p>determines which parser to use; if left unspecified, will make a guess based on file suffix. See below for formats</p> <h3>DOCUMENTATION</h3>
<p>&lt;http://www.godatabase.org/dev&gt;</p>

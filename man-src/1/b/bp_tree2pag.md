---
title: "bp_tree2pag(1)"
name: "bp_tree2pag"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp_tree2pag/"
description: "bp_tree2pag – convert Bio::TreeIO parseable format trees to pagel format"
---

<p>bp_tree2pag – convert Bio::TreeIO parseable format trees to pagel format</p> <h2>SYNOPSIS</h2>
<pre><code> bp_tree2pag -if nexus -i file.nexus &gt; file.pag
 # OR pipe in through STDIN, and use newick format instead
 cat file.newick | bp_tree2pag -if newick &gt; file.nh
 # OR specify an output and input
 bp_tree2pag -o file.pag -i file.newick</code></pre><h2>DESCRIPTION</h2>
<p>Convert TreeIO parseable files into Pagel format tree files. Be warned that pagel format only really supports a single tree per file so. Also Pagel parsing is not yet available in bioperl.</p>

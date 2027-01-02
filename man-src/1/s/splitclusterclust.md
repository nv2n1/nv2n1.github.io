---
title: "SplitClusterClust(1)"
name: "splitclusterclust"
section: "1"
letter: "s"
url: "/docs/linux/man/1-splitclusterclust/"
description: "AmpliconNoise – remove noise from high throughput nucleotide sequence data"
---

<p>AmpliconNoise – remove noise from high throughput nucleotide sequence data</p> <h2>VERSION</h2>
<p>This documentation refers to version 1.22</p> <h2>SYNOPSIS</h2>
<pre><code>See /usr/share/doc/ampliconnoise/Doc.pdf.gz for details of how to run.</code></pre><h2>DESCRIPTION</h2>
<p>The following tools are included. Most of them have an MPI equivalent, for example SeqNoise has an equivalent SeqNoiseM which can be used with mpirun.</p>
<p><b>FastaUnique</b> - dereplicates fasta file <br/> -in string input file name <br/> Options:</p>
<p><b>FCluster</b> <br/> -in string distance input file name <br/> -out string output file stub <br/> Options: <br/> -r resolution <br/> -a average linkage <br/> -w use weights <br/> -i read identifiers <br/> -s scale dist.</p>
<p><b>NDist</b> - pairwise Needleman-Wunsch sequence distance matrix from a fasta file <br/> -in string fata file name <br/> Options: <br/> -i output identifiers</p>
<p><b>Perseus</b> - slays monsters <br/> -sin string seq file name <br/> Options: <br/> -tin string reference sequence file <br/> -a output alignments <br/> -d use imbalance <br/> -rin string lookup file name</p>
<p><b>PyroDist</b> - pairwise distance matrix from flowgrams <br/> -in string flow file name <br/> -out stub out file stub <br/> Options: <br/> -ni no index in dat file <br/> -rin string lookup file name</p>
<p><b>PyroNoise</b> - clusters flowgrams without alignments <br/> -din string flow file name <br/> -out string cluster input file name <br/> -lin string list file <br/> Options: <br/> -v verbose <br/> -c double initial cut-off <br/> -ni no index in dat file <br/> -s double precision <br/> -rin file lookup file name</p>
<p><b>SeqDist</b> - pairwise distance matrix from a fasta file <br/> -in string fasta file name <br/> Options: <br/> -i output identifiers <br/> -rin string lookup file name</p>
<p><b>SeqNoise</b> - clusters sequences <br/> -in string sequence file name <br/> -din string distance matrix file name <br/> -out string cluster input file name <br/> -lin string list file <br/> Options: <br/> -min mapping file <br/> -v verbose <br/> -c double initial cut-off <br/> -s double precision <br/> -rin string lookup file name</p>
<p><b>SplitClusterEven</b> <br/> -din string dat filename <br/> -min string map filename <br/> -tin string tree filename <br/> -s split size <br/> -m min size</p> <h2>AUTHOR</h2>
<p>All software by Chris Quince (quince@civil.gla.ac.uk) This manpage by Tim Booth (tbooth@ceh.ac.uk)</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2009 (quince@civil.gla.ac.uk). All rights reserved.</p>
<p>Released under the Lesser GPL.</p>
<p>Permission is granted for anyone to copy, use, or modify these programs and documents for purposes of research or education, provided this copyright notice is retained, and note is made of any changes that have been made.</p>

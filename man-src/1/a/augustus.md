---
title: "augustus(1)"
name: "augustus"
section: "1"
letter: "a"
url: "/docs/linux/man/1-augustus/"
description: "augustus – a gene prediction tool"
---

<p>augustus – a gene prediction tool</p> <h2>SYNOPSIS</h2>
<pre><code>augustus [parameters] --species=SPECIES queryfilename</code></pre><h2>OPTIONS</h2>
<p>The mandatory option 'queryfilename' specifies the filename (including relative path) to the file containing the query sequence(s) in FASTA format.</p>
<p>SPECIES is an identifier for the species. Use <b>--species=help</b> to see a list.</p> <h3>Further parameters:</h3>
<p><b>--strand=both</b>, <b>--strand=forward</b> or <b>--strand=backward</b></p>
<p>define the strand to search on</p>
<p><b>--genemodel=genemodel</b></p>
<p>where genemodel is one of:</p>
<p>•partial - allow prediction of incomplete genes at the sequence boundaries (default)</p>

<p>•intronless - only predict single-exon genes like in prokaryotes and some eukaryotes</p>

<p>•complete - only predict complete genes</p>

<p>•atleastone - predict at least one complete gene</p>

<p>•exactlyone - predict exactly one complete gene</p> <p><b>--singlestrand=true</b></p>
<p>predict genes independently on each strand, allow overlapping genes on opposite strands. This option is turned off by default.</p>
<p><b>--hintsfile=hintsfilename</b></p>
<p>When this option is used the prediction considering hints (extrinsic information) is turned on. hintsfilename contains the hints in gff format.</p>
<p><b>--AUGUSTUS_CONFIG_PATH=path</b></p>
<p>path to config directory (if not specified as environment variable)</p>
<p><b>--alternatives-from-evidence=true/false</b></p>
<p>report alternative transcripts when they are suggested by hints</p>
<p><b>--alternatives-from-sampling=true/false</b></p>
<p>report alternative transcripts generated through probabilistic sampling</p>
<p><b>--maxtracks=n</b></p>
<p>For a description of these parameters see section &quot;SAMPLING: ALTERNATIVE TRANSCRIPTS AND POSTERIOR PROBABILITIES&quot; of docs/RUNNING-AUGUSTUS.md.</p>
<p><b>--proteinprofile=filename</b></p>
<p>When this option is used the prediction will consider the protein profile provided as parameter. The protein profile extension is described in section &quot;AUGUSTUS-PPX&quot; of docs/RUNNING-AUGUSTUS.md.</p>
<p><b>--progress=true</b></p>
<p>show a progressmeter</p>
<p><b>--gff3=on/off</b></p>
<p>output in gff3 format</p>
<p><b>--predictionStart=A</b>, <b>--predictionEnd=B</b></p>
<p>A and B define the range of the sequence for which predictions should be found.</p>
<p><b>--UTR=on/off</b></p>
<p>predict the untranslated regions in addition to the coding sequence. This currently works only for a subset of species.</p>
<p><b>--noInFrameStop=true/false</b></p>
<p>Do not report transcripts with in-frame stop codons. Otherwise, intron-spanning stop codons could occur. Default: false</p>
<p><b>--noprediction=true/false</b></p>
<p>If true and input is in genbank format, no prediction is made. Useful for getting the annotated protein sequences.</p>
<p><b>--uniqueGeneId=true/false</b></p>
<p>If true, output gene identifyers like this: seqname.gN</p>
<p><b>--paramlist</b></p>
<p>Show full list of supported parameters.</p> <h2>AUTHORS</h2>
<p>AUGUSTUS was written by M. Stanke, O. Keller, S. König, L. Gerischer and L. Romoth.</p> <h2>ADDITIONAL DOCUMENTATION</h2>
<p>An exhaustive documentation can be found in the file /usr/share/doc/augustus/README.md.gz.</p>

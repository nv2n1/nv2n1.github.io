---
title: "lambda2(1)"
name: "lambda2"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lambda2/"
description: "lambda2 – Lambda, the Local Aligner for Massive Biological DataA"
---

<p>lambda2 – Lambda, the Local Aligner for Massive Biological DataA</p> <h2>SYNOPSIS</h2>
<pre><code>lambda2 [OPTIONS] COMMAND [COMMAND-OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Lambda is a local aligner optimized for many query sequences and searches in protein space. It is compatible to BLAST, but much faster than BLAST and many other comparable tools.</p>
<p>Detailed information is available in the wiki: &lt;https://github.com/seqan/lambda/wiki&gt;</p> <h2>REQUIRED ARGUMENTS</h2>
<dl> 
<dt><b>COMMAND</b> <i>STRING</i></dt> 
<dd>The sub-program to execute. See below. One of <i>searchp</i>, <i>searchn</i>, <i>mkindexp</i>, and <i>mkindexn</i>.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the help message.</dd> 
<dt><b>--version-check</b> <i>BOOL</i></dt> 
<dd>Turn this option off to disable version update notifications of the application. One of <i>1</i>, <i>ON</i>, <i>TRUE</i>, <i>T</i>, <i>YES</i>, <i>0</i>, <i>OFF</i>, <i>FALSE</i>, <i>F</i>, and <i>NO</i>. Default: <i>1</i>.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version information.</dd> 
<dt><b>--copyright</b></dt> 
<dd>Display long copyright information.</dd>
</dl> <h2>AVAILABLE COMMANDS</h2>
<p><b>searchp </b>– Perform a protein search (BLASTP, BLASTX, TBLASTN, TBLASTX).</p>
<p><b>searchn </b>– Perform a nucleotide search (BLASTN, MEGABLAST).</p>
<p><b>mkindexp </b>– Create an index for protein searches.</p>
<p><b>mkindexn </b>– Create an index for nucleotide searches.</p>
<p>To view the help page for a specific command, simply run 'lambda command --help'.</p> <h2>LEGAL</h2>
<p><b>lambda2 Copyright:</b> 2013-2019 Hannes Hauswedell, released under the GNU AGPL v3 (or later); 2016-2019 Knut Reinert and Freie Universität Berlin, released under the 3-clause-BSDL <br/> <b>SeqAn Copyright:</b> 2006-2026 Knut Reinert, FU-Berlin; released under the 3-clause BSDL. <br/> <b>In your academic works please cite:</b> Hauswedell et al (2014); doi: 10.1093/bioinformatics/btu439 <br/> For full copyright and/or warranty information see <b>--copyright</b>.</p>

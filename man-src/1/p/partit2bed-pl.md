---
title: "partit2bed.pl(1)"
name: "partit2bed-pl"
section: "1"
letter: "p"
url: "/docs/linux/man/1-partit2bed-pl/"
description: "partit2bed.pl – converts the output of the ChIP-Seq partitioning program to BED format"
---

<p>partit2bed.pl – converts the output of the ChIP-Seq partitioning program to BED format</p> <h2>DESCRIPTION</h2>
<dl> 
 
<dd>partit2bed.pl [options] &lt;ChIP-Part out file&gt;</dd> 
 
<dd>where options are:</dd>
</dl>
<dl> 
<dt><b>-h</b>|--help</dt> 
<dd>Show this stuff</dd> 
<dt><b>--db</b> &lt;path&gt;</dt> 
<dd>Use &lt;path&gt; to locate Chrom Id Storable File 'chro_idx.nstorage'</dd> 
<dt><b>-t</b>|--track &lt;track&gt;</dt> 
<dd>BED track name [def: Test-BED]</dd> 
<dt><b>-d</b>|--desc &lt;desc&gt;</dt> 
<dd>Description field of the BED header line [def: ChIP-Seq]</dd> 
<dt><b>-n</b> &lt;int&gt;</dt> 
<dd>Chromosome number (BED declaration lines) [def: 0 - all chromosomes]</dd> 
<dt><b>-b</b> &lt;int&gt;</dt> 
<dd>Chromosome start [def: <b>-1</b> - entire chrom region]</dd> 
<dt><b>-e</b> &lt;int&gt;</dt> 
<dd>Chromosome end [def: <b>-1</b> - entire chrom region]</dd>
<dd>The program converts the output of the ChIP-Seq partitioning program to BED format.</dd></dl> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>

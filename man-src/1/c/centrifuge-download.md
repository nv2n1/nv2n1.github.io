---
title: "centrifuge-download(1)"
name: "centrifuge-download"
section: "1"
letter: "c"
url: "/docs/linux/man/1-centrifuge-download/"
description: "centrifuge-download – centrifuge helper to download databases"
---

<p>centrifuge-download – centrifuge helper to download databases</p> <h2>DESCRIPTION</h2>
<p>centrifuge-download [&lt;options&gt;] &lt;database&gt;</p>
<p>ARGUMENT</p>
<dl> 
<dt>&lt;database&gt;</dt> 
<dd>One of refseq, genbank, contaminants or taxonomy:</dd> 
<dt>- use refseq or genbank for genomic sequences,</dt> 
<dd>- contaminants gets contaminant sequences from UniVec and EmVec, - taxonomy for taxonomy mappings.</dd>
</dl>
<p>COMMON OPTIONS</p>
<dl> 
<dt><b>-o</b> &lt;directory&gt;</dt> 
<dd>Folder to which the files are downloaded. Default: '.'.</dd> 
<dt><b>-P</b> &lt;# of threads&gt;</dt> 
<dd>Number of processes when downloading (uses xargs). Default: '1'</dd>
</dl> <h3>WHEN USING database refseq OR genbank:</h3>
<dl> 
<dt><b>-d</b> &lt;domain&gt;</dt> 
<dd>What domain to download. One or more of bacteria, viral, archaea, fungi, protozoa, invertebrate, plant, vertebrate_mammalian, vertebrate_other (comma separated).</dd> 
<dt><b>-a</b> &lt;assembly level&gt;</dt> 
<dd>Only download genomes with the specified assembly level. Default: 'Complete Genome'. Use 'Any' for any assembly level.</dd> 
<dt><b>-c</b> &lt;refseq category&gt;</dt> 
<dd>Only download genomes in the specified refseq category. Default: any.</dd> 
<dt><b>-t</b> &lt;taxids&gt;</dt> 
<dd>Only download the specified taxonomy IDs, comma separated. Default: any.</dd> 
<dt><b>-r</b></dt> 
<dd>Download RNA sequences, too.</dd> 
<dt><b>-u</b></dt> 
<dd>Filter unplaced sequences.</dd> 
<dt><b>-m</b></dt> 
<dd>Mask low-complexity regions using dustmasker. Default: off.</dd> 
<dt><b>-l</b></dt> 
<dd>Modify header to include taxonomy ID. Default: off.</dd> 
<dt><b>-g</b></dt> 
<dd>Download GI map.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>

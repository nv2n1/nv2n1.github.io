---
title: "mbfa-mpi(1)"
name: "mbfa-mpi"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mbfa-mpi/"
description: "mbfa – Murasaki Binary FASTA format converter"
---

<p>mbfa – Murasaki Binary FASTA format converter</p> <h2>SYNOPSIS</h2>
<pre><code> mbfa [options...] [input] [input2 ...] #convert [input] and [input2 ...] to Muraaski Binary FASTA files</code></pre><h2>DESCPRIPTION</h2>
<p>Murasaki processes sequence data using a 2-bit format where each base is reprsented using 2 bits. There's a number of pre-existing formats that do similar things, however in particular Murasaki needs to know about the metadata that can't be expressed in just 2 bits (eg. where sequences of NNNNs are, sequence breaks when multiple sequences are included in a FASTA file, etc.), therefore the MBFA format includes this data as well. Ordinarily these files are generated automatically by Murasaki when first run on a new sequence.</p>
<p>Because the file format is designed mesh closely with Murasaki, the actual file extension will vary to reflect your architecture. It will generally be some form of .mbfa[48][48] (e.g. &quot;.mbfa88&quot; (the default gcc build on an amd64)).</p> <h2>OPTIONS</h2>
<dl> 
<dt>--info|-i</dt> 
<dd>Show metadata about each MBFA specified.</dd> 
<dt>--force|-f</dt> 
<dd>By default <b>mbfa</b> will skip files that already have recent .mbfa files. This option forces the regeneration of these files.</dd> 
<dt>--fatal|-F</dt> 
<dd>Makes errors fatal. Ordinarily if you specify multiple files, mbfa will try to convert all of them even if one fails emitting a warning. With --fatal it will stop and exit with an error if there's a problem.</dd> 
<dt>--fasta|-A</dt> 
<dd>Geneates FASTA output corresponding based on the MBFA data to stdout.</dd> 
<dt>--help|-h, --version|-V, --verbose|-V</dt> 
<dd>What you'd expect.</dd>
</dl> <h2>LICENSE</h2>
<p>GNU General Public License, version 3 (GPLv3)</p> <h2>AVAILABILITY</h2>
<p>&lt;http://murasaki.sourceforge.net&gt;</p> <h2>AUTHOR</h2>
<p>Kris Popendorf &lt;krisp@dna.bio.keio.ac.jp&gt;</p> <h2>SEE ALSO</h2>
<p><i>murasaki</i>(1), <i>geneparse</i>(1)</p>

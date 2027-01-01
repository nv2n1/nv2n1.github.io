---
title: "gt-snpper(1)"
name: "gt-snpper"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-snpper/"
description: "gt-snpper – Annotates SNPs according to their effect on the genome as given by a genomic annotation."
---

<p>gt-snpper – Annotates SNPs according to their effect on the genome as given by a genomic annotation.</p> <h2>SYNOPSIS</h2>
<pre><code>gt snpper [option ...] GFF3_file [GVF_file]</code></pre><h2>DESCRIPTION</h2>
<p><b>-trans_table</b> [<i>value</i>]</p>
<p>NCBI translation table number, choose from:</p>
<p>•1: Standard</p>

<p>•2: Vertebrate Mitochondrial</p>

<p>•3: Yeast Mitochondrial</p>

<p>•4: Mold Mitochondrial; Protozoan Mitochondrial; Coelenterate Mitochondrial; Mycoplasma; Spiroplasma</p>

<p>•5: Invertebrate Mitochondrial</p>

<p>•6: Ciliate Nuclear; Dasycladacean Nuclear; Hexamita Nuclear</p>

<p>•9: Echinoderm Mitochondrial; Flatworm Mitochondrial</p>

<p>•10: Euplotid Nuclear</p>

<p>•11: Bacterial, Archaeal and Plant Plastid</p>

<p>•12: Alternative Yeast Nuclear</p>

<p>•13: Ascidian Mitochondrial</p>

<p>•14: Alternative Flatworm Mitochondrial</p>

<p>•15: Blepharisma Macronuclear</p>

<p>•16: Chlorophycean Mitochondrial</p>

<p>•21: Trematode Mitochondrial</p>

<p>•22: Scenedesmus obliquus Mitochondrial</p>

<p>•23: Thraustochytrium Mitochondrial</p>

<p>•24: Pterobranchia Mitochondrial</p>

<p>•25: Candidate Division SR1 and Gracilibacteria (default: 1)</p> <p><b>-seqfile</b> [<i>filename</i>]</p>
<p>set the sequence file from which to take the sequences (default: undefined)</p>
<p><b>-encseq</b> [<i>filename</i>]</p>
<p>set the encoded sequence indexname from which to take the sequences (default: undefined)</p>
<p><b>-seqfiles</b></p>
<p>set the sequence files from which to extract the features use <i>--</i> to terminate the list of sequence files</p>
<p><b>-matchdesc</b> [<i>yes|no</i>]</p>
<p>search the sequence descriptions from the input files for the desired sequence IDs (in GFF3), reporting the first match (default: no)</p>
<p><b>-matchdescstart</b> [<i>yes|no</i>]</p>
<p>exactly match the sequence descriptions from the input files for the desired sequence IDs (in GFF3) from the beginning to the first whitespace (default: no)</p>
<p><b>-usedesc</b> [<i>yes|no</i>]</p>
<p>use sequence descriptions to map the sequence IDs (in GFF3) to actual sequence entries. If a description contains a sequence range (e.g., III:1000001..2000000), the first part is used as sequence ID (<i>III</i>) and the first range position as offset (<i>1000001</i>) (default: no)</p>
<p><b>-regionmapping</b> [<i>string</i>]</p>
<p>set file containing sequence-region to sequence file mapping (default: undefined)</p>
<p><b>-o</b> [<i>filename</i>]</p>
<p>redirect output to specified file (default: undefined)</p>
<p><b>-gzip</b> [<i>yes|no</i>]</p>
<p>write gzip compressed output file (default: no)</p>
<p><b>-bzip2</b> [<i>yes|no</i>]</p>
<p>write bzip2 compressed output file (default: no)</p>
<p><b>-force</b> [<i>yes|no</i>]</p>
<p>force writing to output file (default: no)</p>
<p><b>-help</b></p>
<p>display help and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p>
<p>File format for option <i>-regionmapping</i>:</p>
<p>The file supplied to option -regionmapping defines a “mapping”. A mapping maps the sequence-region entries given in the <i>GFF3_file</i> to a sequence file containing the corresponding sequence. Mappings can be defined in one of the following two forms:</p>
 <pre>mapping = {
  chr1  = &quot;hs_ref_chr1.fa.gz&quot;,
  chr2  = &quot;hs_ref_chr2.fa.gz&quot;
}</pre> <p>or</p>
 <pre>function mapping(sequence_region)
  return &quot;hs_ref_&quot;..sequence_region..&quot;.fa.gz&quot;
end</pre> <p>The first form defines a Lua (http://www.lua.org) table named “mapping” which maps each sequence region to the corresponding sequence file. The second one defines a Lua function “mapping”, which has to return the sequence file name when it is called with the sequence_region as argument.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/genometools/genometools/issues.</p>

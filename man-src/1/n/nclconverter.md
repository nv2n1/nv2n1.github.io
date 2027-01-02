---
title: "NCLconverter(1)"
name: "nclconverter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nclconverter/"
description: "NCLconverter – report of content of NEXUS file"
---

<p>NCLconverter – report of content of NEXUS file</p> <h2>DESCRIPTION</h2>
<p>NCLconverter takes reads a file and writes a report of the content to a file prefix (specified with the <b>-o</b> flag) in the chosen output format (specified with the <b>-e</b> flag).</p> <h3>The most common usage is simply:</h3>
<dl> 
 
<dd>NCLconverter &lt;path to NEXUS file&gt;</dd>
</dl> <h2>OPTIONS</h2>
<p><b>-h</b> on the command line shows this help message</p>
<p><b>-q</b> suppress NCL status messages while reading files</p>
<p><b>-l</b>&lt;path&gt; reads a file and treats each line of the file as a path to NEXUS file</p>
<p><b>-a</b> output AltNexus (no translation table in trees)</p>
<p><b>-x</b> do NOT validate internal labels in trees as taxa labels</p>
<p><b>-X</b> do NOT treat numbers in trees as taxon numbers, treat them as arbitrary</p>
<dl> 
 
<dd>labels (should not be used with NEXUS files).</dd>
</dl>
<p><b>-s</b>&lt;non-negative integer&gt; controls the NEXUS strictness level.</p>
<dl> 
 
<dd>the default level is equivalent to <b>-s2</b> invoking the program with <b>-s3</b> or a higher number will convert some warnings into fatal errors. Running with <b>-s1</b> will cause the parser to accept dangerous constructs, and running with <b>-s0</b> will cause the parser make every attempt to finish parsing the file (warning about very serious errors).</dd> 
 
<dd>Note that when <b>-s0</b> strictness level is used, and the parser fails to finish, it will often be the result of an earlier error than the error that is reported in the last message.</dd>
</dl>
<p><b>-i</b>&lt;number&gt; specifies the length of the interleaved pages to create</p>
<p><b>-f</b>&lt;format&gt; specifies the input file format expected:</p>
<dl> 
<dt><b>-fnexus</b></dt> 
<dd>NEXUS (this is also the default)</dd> 
<dt><b>-faafasta</b></dt> 
<dd>Amino acid data in fasta</dd> 
<dt><b>-fdnafasta</b></dt> 
<dd>DNA data in fasta</dd> 
<dt><b>-frnafasta</b></dt> 
<dd>RNA data in fasta</dd>
<dd>The complete list of format names that can follow the <b>-f</b> flag is:</dd> 
 
<dd>nexus dnafasta aafasta rnafasta dnaphylip rnaphylip aaphylip discretephylip dnaphylipinterleaved rnaphylipinterleaved aaphylipinterleaved discretephylipinterleaved dnarelaxedphylip rnarelaxedphylip aarelaxedphylip discreterelaxedphylip dnarelaxedphylipinterleaved rnarelaxedphylipinterleaved aarelaxedphylipinterleaved discreterelaxedphylipinterleaved dnaaln rnaaln aaaln phyliptree relaxedphyliptree nexml dnafin aafin rnafin</dd></dl>
<p><b>-e</b>&lt;format&gt; specifies the output file format expected:</p>
<dl> 
<dt><b>-enexus</b></dt> 
<dd>&quot;normalized&quot; NEXUS output</dd> 
<dt><b>-efasta</b></dt> 
<dd>Character data in fasta (could result in multiple output files)</dd> 
<dt><b>-ephylip</b></dt> 
<dd>Trees and character data in phylip (could result in multiple output files)</dd> 
<dt><b>-erelaxedphylip</b></dt> 
<dd>Trees and character data in relaxed phylip (could result in multiple output files)</dd> 
<dt><b>-enexml</b></dt> 
<dd>nexml output (this is also the default)</dd> 
<dt><b>-o</b>&lt;fn&gt; specifies the output prefix.</dt> 
<dd>An appropriate suffix and extension are added</dd>
</dl>
<p><b>-d</b>&lt;fn&gt; specifies the single output destination. Or you can use <b>-d-</b> to indicate that</p>
<dl> 
 
<dd>output should be directed to standard output.Warning use of this option may result in an invalid output due to concatenation of separate &quot;blocks&quot; of information into a single file!</dd>
</dl>
<dl> 
<dt><b>-u</b></dt> 
<dd>converts underscores to spaces in formats other than NEXUS.</dd>
</dl>
<p><b>-y</b>&lt;filename&gt; translate to &quot;safe&quot; taxon names and store the new names as a NEXUS.</p>
<dl> 
 
<dd>file called &lt;filename&gt; with a TaxaAssociation block. The first taxa block in the association block will hold the original names, and the second will hold the &quot;safe&quot; names</dd>
</dl>
<dl> 
<dt><b>-Y</b>&lt;filename&gt; behaves like <b>-y</b>, except with <b>-Y</b> a translation file will be produced even</dt> 
<dd>if the original names were already &quot;safe&quot;</dd>
</dl>
<p><b>-z</b>&lt;filename&gt; use the NEXUS-formatted file called &lt;filename&gt; with a TaxaAssociation block</p>
<dl> 
<dt>to restore original names.</dt> 
<dd>Assumes that the first taxa block in the TaxaAssociation</dd>
<dd>block holds the original name and the second is the current name. This function is useful for &quot;undoing&quot; the effects of the <b>-y</b> option.</dd></dl>
<dl> 
<dt><b>-j</b></dt> 
<dd>Suppress the creation of a NameTranslationFile</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>

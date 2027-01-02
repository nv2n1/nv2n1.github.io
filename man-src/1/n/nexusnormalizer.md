---
title: "NEXUSnormalizer(1)"
name: "nexusnormalizer"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nexusnormalizer/"
description: "NEXUSnormalizer – rewrites NEXUS file to standard out with consistent indentation and syntax"
---

<p>NEXUSnormalizer – rewrites NEXUS file to standard out with consistent indentation and syntax</p> <h2>DESCRIPTION</h2>
<p>NEXUSnormalizer takes reads a file and rewrites the file to standard out with consistent indentation and syntax.</p> <h3>The most common usage is simply:</h3>
<dl> 
 
<dd>NEXUSnormalizer &lt;path to NEXUS file&gt;</dd>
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
 
<dd>nexus <br/> dnafasta <br/> aafasta <br/> rnafasta <br/> dnaphylip <br/> rnaphylip <br/> aaphylip <br/> discretephylip <br/> dnaphylipinterleaved <br/> rnaphylipinterleaved <br/> aaphylipinterleaved <br/> discretephylipinterleaved <br/> dnarelaxedphylip <br/> rnarelaxedphylip <br/> aarelaxedphylip <br/> discreterelaxedphylip <br/> dnarelaxedphylipinterleaved <br/> rnarelaxedphylipinterleaved <br/> aarelaxedphylipinterleaved <br/> discreterelaxedphylipinterleaved <br/> dnaaln <br/> rnaaln <br/> aaaln <br/> phyliptree <br/> relaxedphyliptree <br/> nexml <br/> dnafin <br/> aafin <br/> rnafin</dd></dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>

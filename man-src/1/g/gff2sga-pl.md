---
title: "gff2sga.pl(1)"
name: "gff2sga-pl"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gff2sga-pl/"
description: "gff2sga.pl – convert gff to sga"
---

<p>gff2sga.pl – convert gff to sga</p> <h2>DESCRIPTION</h2>
<dl> 
 
<dd>gff2sga.pl [options] &lt;GFF file&gt;</dd> 
 
<dd>where options are:</dd>
</dl>
<dl> 
<dt><b>-h</b>|--help</dt> 
<dd>Show this stuff</dd> 
<dt><b>--db</b> &lt;path&gt;</dt> 
<dd>Use &lt;path&gt; to locate Chrom Id Storable File 'chro_idx.nstorage'</dd> 
<dt><b>-f</b>|--feature &lt;feature&gt;</dt> 
<dd>Set Feature name &lt;feature&gt;</dd> 
<dt><b>-s</b>|--species &lt;species&gt;</dt> 
<dd>Assembly &lt;species&gt; (i.e hg18)</dd> 
<dt><b>-c</b></dt> 
<dd>Generate a Centered SGA file</dd> 
<dt><b>-u</b></dt> 
<dd>Generate an Unoriented SGA file</dd> 
<dt><b>-x</b></dt> 
<dd>Generate an extended SGA file with the 6th field equal to the GFF 'feature' field, and the feature field equal to the GFF 'source'</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>

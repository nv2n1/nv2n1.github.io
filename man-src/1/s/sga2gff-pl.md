---
title: "sga2gff.pl(1)"
name: "sga2gff-pl"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sga2gff-pl/"
description: "sga2gff.pl – Convert SGA format into GFF format"
---

<p>sga2gff.pl – Convert SGA format into GFF format</p> <h2>DESCRIPTION</h2>
<dl> 
 
<dd>sga2gff.pl [options] &lt;SGA file&gt;</dd> 
 
<dd>where options are:</dd>
</dl>
<dl> 
<dt><b>-h</b>|--help</dt> 
<dd>Show this stuff</dd> 
<dt><b>--db</b> &lt;path&gt;</dt> 
<dd>Use &lt;path&gt; to locate Chrom Id Storable File 'chro_idx.nstorage'</dd> 
<dt><b>-l</b>|--taglen &lt;taglen&gt;</dt> 
<dd>Set Read length &lt;taglen&gt;</dd> 
<dt><b>-x</b></dt> 
<dd>Expand SGA lines into multiple GFF lines</dd> 
<dt><b>-e</b>|--ext &lt;ext_flag&gt;</dt> 
<dd>Use SGA 6th field to set GFF feature field and store SGA feature into GFF source field</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>

---
title: "sga2fps.pl(1)"
name: "sga2fps-pl"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sga2fps-pl/"
description: "sga2fps.pl – Convert SGA format into FPS format"
---

<p>sga2fps.pl – Convert SGA format into FPS format</p> <h2>DESCRIPTION</h2>
<dl> 
 
<dd>sga2fps.pl [options] &lt;SGA file|stdin&gt;</dd> 
 
<dd>where options are:</dd>
</dl>
<dl> 
<dt><b>-h</b>|--help</dt> 
<dd>Show this stuff</dd> 
<dt><b>--db</b> &lt;path&gt;</dt> 
<dd>Use &lt;path&gt; to locate Chrom Id Storable File 'chro_idx.nstorage'</dd> 
<dt><b>-f</b> &lt;feature&gt;</dt> 
<dd>Set &lt;feature&gt; field</dd> 
<dt><b>-s</b>|--species &lt;species&gt;</dt> 
<dd>Assembly &lt;species&gt; (i.e hg18)</dd> 
<dt><b>--set0flag</b></dt> 
<dd>Set 0 flag at postion 29 of the FP line, forcing unoriented output (default : blank)</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>

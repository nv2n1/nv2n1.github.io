---
title: "fps2sga.pl(1)"
name: "fps2sga-pl"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fps2sga-pl/"
description: "fps2sga.pl – convert fps to sga"
---

<p>fps2sga.pl – convert fps to sga</p> <h2>DESCRIPTION</h2>
<dl> 
 
<dd>fps2sga.pl [options] &lt;FPS file&gt;</dd> 
 
<dd>where options are:</dd>
</dl>
<dl> 
<dt><b>-h</b>|--help</dt> 
<dd>Show this stuff</dd> 
<dt><b>-f</b>|--feature &lt;feature&gt;</dt> 
<dd>Set Feature name &lt;feature&gt;</dd> 
<dt><b>-s</b>|--species &lt;species&gt;</dt> 
<dd>Assembly &lt;species&gt; (i.e hg18)</dd> 
<dt><b>-x</b></dt> 
<dd>Generate an extended SGA file with the 6th field equal to the FPS 'description' field</dd> 
<dt><b>--ignore0flag</b></dt> 
<dd>Ignore 0 flag at position 29 of the FP line, so keep orientation the same as original</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>

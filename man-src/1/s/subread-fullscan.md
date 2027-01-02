---
title: "subread-fullscan(1)"
name: "subread-fullscan"
section: "1"
letter: "s"
url: "/docs/linux/man/1-subread-fullscan/"
description: "subread-fullscan – toolkit for processing next-gen sequencing data"
---

<p>subread-fullscan – toolkit for processing next-gen sequencing data</p> <h2>DESCRIPTION</h2>
<p>subread-fullscan Version 2.0.4</p>
<dl> 
 
<dd>This program scans the entire genome to find all high-similarity locations to</dd>
</dl>
<p>a specified read.</p>
<p>Usage:</p>
<dl> 
 
<dd>./subread-fullscan [options] <b>-i</b> &lt;index_name&gt; &lt;read_string&gt;</dd>
</dl>
<p>Required arguments:</p>
<dl> 
<dt><b>-i</b> &lt;string&gt;</dt> 
<dd>Base name of the index.</dd> 
<dt>read_string</dt> 
<dd>The read bases.</dd>
</dl>
<p>Optional arguments:</p>
<dl> 
<dt><b>-m</b> &lt;float&gt;</dt> 
<dd>The minimum fraction of matched bases in the read, 0.8 by default</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Alexandre Mestiashvili for the Debian distribution and <br/> can be used for any other usage of the program.</p>

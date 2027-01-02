---
title: "chromostitch.pl(1)"
name: "chromostitch-pl"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chromostitch-pl/"
description: "chromostitch.pl – Makes stitch files for feeding to geneparse.pl to allow feeding of multiple chromosomes to programs like murasaki"
---

<p>chromostitch.pl – Makes stitch files for feeding to geneparse.pl to allow feeding of multiple chromosomes to programs like murasaki</p> <h2>SYNOPSIS</h2>
<p>chromostitch.pl [options] &lt;stitch file&gt; &lt;chromosome1 chromosome2 ... &gt;</p><dl> 
<dt>Options:</dt> 
 
<dt>--sort sorts everything</dt> 
 
<dt>--output=&lt;file&gt; altnerate way of specifying an output file</dt> 

</dl><h2>PARAMETERS</h2>
<dl> 
<dt><b>stitch file</b> output file (overwrites)</dt> 
 
<dt><b>chromosome1 chromosome2 ...</b> List of chromosome input files</dt> 
 
<dt>B--output=&lt;file&gt; Alternate way of specifying an output file</dt> 
 
<dt>B--sort Always sort EVERYTHING. (Allows for nicely sorted lists from sloppy input of filenames from like multiple directories of *.gbk or something)</dt> 

</dl> <h2>DESCRIPTION</h2>
<p>Makes stitch files for feeding to geneparse.pl to allow feeding of multiple chromosomes to programs like murasaki</p>

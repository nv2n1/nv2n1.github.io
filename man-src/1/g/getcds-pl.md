---
title: "getcds.pl(1)"
name: "getcds-pl"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getcds-pl/"
description: "getcds.pl – CDS extraction from various annotation formats"
---

<p>getcds.pl – CDS extraction from various annotation formats</p> <h2>SYNOPSIS</h2>
<pre><code>getcds.pl [options] input file [output file] [input file [outputfile] ...]</code></pre><h2>OPTIONS</h2>
<pre> Options include:
   redirect =&gt; Enable a redirect at runtime. explained below.
   force =&gt; allows writing empty .cds files
</pre>
<p>If [output file] is unspecificied, &quot;[input file].cds&quot; is used.</p>
<p>There's lots of dark magic that can be performed with .redirect files. Redirects are used to modify the ordinary behaviour and can be applied on a global basis (a .redirect file in the same directory as [input file]), and/or on a per-input basis ([input file].redirect). Redirects are read in that order such that per-input effects are applied ontop of global effects.</p>
<p>If you've left the filename as-is from an Ensembl downoad, the appropriate Ensembl DB source will be guessed automatically.</p>
<p>Possible redirects:</p>
<dl> 
<dt>CDS - changes what tag type is searched for when running on bioperl files (default is CDS)</dt> 
 
<dt>offset - add some value to all coordinates</dt> 
 
<dt>+bioperl - on top of any other redirect-based data, also extract annotation via bioperl (using a direct disables bioperl's parser by default)</dt> 
 
<dt>ensembl_build - grab data from the ensembl (in the specified schema)</dt> 
 
<dt>ucsc_build - grab data from (in the specified schema)</dt> 
 
<dt>murasaki_synth - synthesize annotation data for each anchor from an alignment (if this is a directory, then each input file (eg input.lav) is checked for a corresponding .anchors file (eg. input.anchors).</dt> 
 
<dt>primary - what to type of tags to create from data gathered from outside data (eg: ensembl, ucsc, or murasaki). default is the same as the cds redirect.</dt> 
 
<dt>chromosome - forces a specific chromosome rather than deriving from filename</dt> 
 
<dt>gtf - extract annotation from a .gtf file</dt> 

</dl>

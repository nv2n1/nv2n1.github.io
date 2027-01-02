---
title: "EukHighConfidenceFilter(1)"
name: "eukhighconfidencefilter"
section: "1"
letter: "e"
url: "/docs/linux/man/1-eukhighconfidencefilter/"
description: "EukHighConfidenceFilter – detection of transfer RNA genes in genomic sequence"
---

<p>EukHighConfidenceFilter – detection of transfer RNA genes in genomic sequence</p> <h2>SYNOPSIS</h2>
<pre><code>EukQualityFilter [options]</code></pre><h2>DESCRIPTION</h2>
<p>Options <b>--result</b> <b>-i</b> &lt;file&gt; tRNAscan-SE output file used as input <b>--ss</b> <b>-s</b> &lt;file&gt; tRNAscan-SE secondary structure file used as input <b>--output</b> <b>-o</b> &lt;file path&gt; Directory where output files will be written <b>--prefix</b> <b>-p</b> &lt;name&gt; Prefix for output file name <b>--remove</b> <b>-r</b> Remove filtered tRNA hits (default: filtered tRNA hits are only tagged) <b>--cmscore1</b> <b>-c1</b> &lt;num&gt; Domain-specific model score cutoff for secondary filtering (default = 50; <b>-1</b> if not used for filtering) <b>--ssscore1</b> <b>-m1</b> &lt;num&gt; Secondary structure score cutoff for secondary filtering (default = 10; <b>-1</b> if not used for filtering) <b>--isoscore1</b> <b>-e1</b> &lt;num&gt; Isotype-specific model score cutoff for secondary filtering (default = 70; <b>-1</b> if not used for filtering) <b>--isoscore2</b> <b>-e2</b> &lt;num&gt; Isotype-specific model starting score cutoff for tertiary filtering (default = 70; <b>-1</b> if not used for filtering) <b>--isomaxscore2</b> <b>-x</b> &lt;num&gt; Maximum isotype-specific model score cutoff for tertiary filtering (default = 95) <b>--help</b> <b>-h</b> Print this help</p> <h2>AUTHOR</h2><p> This manpage was written by Nilesh Patra for the Debian distribution and <br/> can be used for any other usage of the program.</p>

---
title: "bp_extract_feature_seq(1)"
name: "bp_extract_feature_seq"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp_extract_feature_seq/"
description: "bp_extract_feature_seq – extract the corresponding sequence for a specified feature type"
---

<p>bp_extract_feature_seq – extract the corresponding sequence for a specified feature type</p> <h2>SYNOPSIS</h2>
<pre><code>bp_extract_feature_seq [--format FORMAT] [--feature CDS] [--output FILE] [--input] FILE</code></pre><h2>DESCRIPTION</h2>
<p>This script will extract the sequence for all the features you specify.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b>, <b>--input</b></dt> 
<dd>Specifies the sequence file to be read.</dd> 
<dt><b>--format</b></dt> 
<dd>Format of the file specified by <b>--input</b>. If not given, it will try to guess the correct format from the file extension.</dd> 
<dt><b>--feature</b></dt> 
<dd>Feature to be extracted. By default, it extracts the CDS feature.</dd> 
<dt><b>-o</b>, <b>--output</b></dt> 
<dd>File where the extracted features will be saved. If not specified, STDOUT is used.</dd>
</dl> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  L&lt;bioperl-l@bioperl.org&gt;                  - General discussion
  L&lt;http://bioperl.org/wiki/Mailing_lists&gt;  - About the mailing lists
</pre> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via email or the web:</p>

<pre>  L&lt;https://github.com/bioperl/bioperl-live/issues&gt;
</pre> <h2>AUTHOR</h2>
<pre> Jason Stajich &lt;jason-at-bioperl-dot-org&gt;
</pre>

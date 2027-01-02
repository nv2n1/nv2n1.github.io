---
title: "vsubseqselect(1)"
name: "vsubseqselect"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vsubseqselect/"
description: "vsubseqselect – print selected subsequences from index"
---

<p>vsubseqselect – print selected subsequences from index</p> <h2>SYNOPSIS</h2>
<pre><code>vsubseqselect [options] indexname</code></pre><h2>DESCRIPTION</h2>
<p>The program <b>vseqselect</b> selects subsequences from a given index and prints them on standard output, either line by line or in FASTA format. The selection can either be random or according to position ranges specified by the user.</p>
<p>Please refer to the manual for more detailed explanations.</p> <h2>OPTIONS</h2>
<p><b>-minlength</b></p>
<p>Specify the minimal length of the substrings to be selected.</p>
<p><b>-maxlength</b> &lt;length&gt;</p>
<p>Specify the maximal length of the substrings to be selected.</p>
<p><b>-snum</b> &lt;n&gt;</p>
<p>Specify the number of random substrings to be selected.</p>
<p><b>-range</b> &lt;pos&gt; &lt;pos&gt;</p>
<p>Specify the first and last position of the substring to be selected.</p>
<p><b>-seq</b> &lt;length&gt; &lt;number&gt; &lt;pos&gt;</p>
<p>Specify length, number, and relative position of the substring to be selected.</p>
<p><b>-version</b></p>
<p>Show the version of the Vmatch package</p>
<p><b>-help</b></p>
<p>Show help.</p>

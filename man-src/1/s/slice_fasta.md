---
title: "slice_fasta(1)"
name: "slice_fasta"
section: "1"
letter: "s"
url: "/docs/linux/man/1-slice_fasta/"
description: "slice_fasta – Slice a subsequence from an input FASTA file"
---

<p>slice_fasta – Slice a subsequence from an input FASTA file</p> <h2>SYNOPSIS</h2>
<pre><code>slice_fasta &lt;FASTA file&gt; &lt;sequence name&gt; &lt;start&gt; &lt;end&gt; &lt;strand&gt;</code></pre><h2>DESCRIPTION</h2>
<p>slice_fasta from FSA 1.15.9</p>
<p>Slice a subsequence from an input FASTA file. Assumes 1-based, fully-closed coordinates. If &lt;strand&gt; is omitted, then the + strand is assumed. If the - strand is requested, then the subsequence is pulled out and then reverse-complemented.</p> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>

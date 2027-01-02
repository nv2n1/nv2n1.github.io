---
title: "asa_cat(1)"
name: "asa_cat"
section: "1"
letter: "a"
url: "/docs/linux/man/1-asa_cat/"
description: "asa_cat – asa_cat"
---

<p>asa_cat – asa_cat</p> <h2>SYNOPSIS</h2>
<pre><code>asa_cat &lt;NumFiles2Cat&gt; &lt;asa_file1&gt; &lt;asa_file2&gt; &lt;...&gt; &lt;out_file&gt; [catAbort]</code></pre><h2>DESCRIPTION</h2>
<p>This program is part of GMTSAR.</p>
<p>*** asa_cat v1.3 by Dochul Yang and Vikas Gudipati***</p>
<p>Concatenates Envisat ASAR Image Mode / Wide Swath Mode Level 0 data.</p>
<dl> 
 
<dd>NumFiles2Cat Number of files to be concatenated (positive integer, Max: 100) asa_file1 First file to be merged (along track) asa_file2 Second file to be merged (along track) ... Rest of files to be merged (along track) out_file output data file [catAbort] Flag to discontinue concatenation if non-overlaping frames are found. (0: Discontinue, 1: Continue, Default: 0)</dd>
</dl>
<p>Notes:</p>
<p>*** asa_cat v1.3 by Dochul Yang and Vikas Gudipati***</p>
<p>Concatenates Envisat ASAR Image Mode / Wide Swath Mode Level 0 data.</p>
<p>Usage: asa_cat &lt;NumFiles2Cat&gt; &lt;asa_file1&gt; &lt;asa_file2&gt; &lt;...&gt; &lt;out_file&gt; [catAbort]</p>
<dl> 
 
<dd>NumFiles2Cat Number of files to be concatenated (positive integer, Max: 100) asa_file1 First file to be merged (along track) asa_file2 Second file to be merged (along track) ... Rest of files to be merged (along track) out_file output data file [catAbort] Flag to discontinue concatenation if non-overlaping frames are found. (0: Discontinue, 1: Continue, Default: 0)</dd>
</dl>
<p>Notes:</p>

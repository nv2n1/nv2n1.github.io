---
title: "dexta(1)"
name: "dexta"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dexta/"
description: "dexta – compress a set of .fasta files"
---

<p>dexta – compress a set of .fasta files</p> <h2>SYNOPSIS</h2>
<pre><code>dexta [-vk] &lt;path:fasta&gt; ...</code></pre><h2>DESCRIPTION</h2>
<p>Dexta compresses a set of .fasta files (produced by either Pacbio's software or dextract) and replaces them with new files with a .dexta extension. That is, submitting G.fasta will result in a compressed image G.dexta, and G.fasta will no longer exist.</p>
<p>With the -k option the .fasta source is not removed. If -v is set, then the program reports its progress on each file. Otherwise it runs completely silently (good for batch jobs to an HPC cluster). The compression factor is always slightly better than 4.0. Undexta reverses the compression of dexta, replacing the uncompressed image of G.dexta with G.fasta. By default the sequences output by undexta are in lower case and 80 chars per line. The -U option specifies upper case should be used, and the characters per line, or line width, can be set to any positive value with the -w option</p>
<p>With the -i option set, the program runs as a UNIX pipe that takes .fasta (.dexta) input from the standard input and writes .dexta (.fasta) to the standard output. In this case the -k option has no effect.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>dexta</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>dexta</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info dexta</b></dd>
</dl>
<p>should give you access to the complete manual.</p>

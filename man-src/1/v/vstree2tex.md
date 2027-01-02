---
title: "vstree2tex(1)"
name: "vstree2tex"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vstree2tex/"
description: "vstree2tex – pretty-print a virtual tree"
---

<p>vstree2tex – pretty-print a virtual tree</p> <h2>SYNOPSIS</h2>
<pre><code>vstree2tex [options] indexname</code></pre><h2>DESCRIPTION</h2>
<p>The program <b>vstree2tex</b> produces a representation of a virtual suffix tree in LATEX format and print it to standard output. Note that <b>vstree2tex</b> should only be used for very small indexes since it produces large output files.</p>
<p>Suppose the total length of all sequences in the index is n. If the option <b>-s</b> is not used, then the output size of <b>vstree2tex</b> is about 10n bytes per option (plus some constant number of bytes for the header and the footer of the LATEX file). If the option <b>-s</b> is used, then the size of the output is proportional to n^2.</p>
<p>The program is mainly designed for debugging a program based on the index and for educational purposes.</p> <h2>OPTIONS</h2>
<p><b>-s</b></p>
<p>Output suffixes.</p>
<p><b>-tis</b></p>
<p>Output tistab.</p>
<p><b>-ois</b></p>
<p>Output oistab.</p>
<p><b>-suf</b></p>
<p>Output suftab.</p>
<p><b>-sti1</b></p>
<p>Output small inverse suftab.</p>
<p><b>-bwt</b></p>
<p>Output bwttab.</p>
<p><b>-bck</b></p>
<p>Output bcktab in vertical mode.</p>
<p><b>-bckhz</b></p>
<p>Output bcktab in horizontal mode.</p>
<p><b>-lcp</b></p>
<p>Output lcptab.</p>
<p><b>-skp</b></p>
<p>Output skptab.</p>
<p><b>-cfr</b></p>
<p>Output cfrtab.</p>
<p><b>-crf</b></p>
<p>Output crftab.</p>
<p><b>-lsf</b></p>
<p>Output lsftab.</p>
<p><b>-sti</b></p>
<p>Output inverse suftab.</p>
<p><b>-cld</b></p>
<p>Output cldtab.</p>
<p><b>-iso</b></p>
<p>Output isotab.</p>
<p><b>-version</b></p>
<p>Show the version of the Vmatch package.</p>
<p><b>-help</b></p>
<p>Show help.</p>

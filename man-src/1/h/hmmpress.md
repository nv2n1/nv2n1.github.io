---
title: "hmmpress(1)"
name: "hmmpress"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hmmpress/"
description: "hmmpress – prepare a profile database for hmmscan"
---

<p>hmmpress – prepare a profile database for hmmscan</p>
 <h2>SYNOPSIS</h2>
<pre><code>hmmpress [options] hmmfile</code></pre><h2>DESCRIPTION</h2>
<p>Constructs binary compressed datafiles for <b>hmmscan</b>, starting from a profile database <i>hmmfile</i> in standard HMMER3 format. The <b>hmmpress</b> step is required for <b>hmmscan</b> to work.</p>

<p>Four files are created: <i>hmmfile</i><b>.h3m,</b> <i>hmmfile</i><b>.h3i,</b> <i>hmmfile</i><b>.h3f,</b> and <i>hmmfile</i><b>.h3p.</b> The <i>hmmfile</i><b>.h3m</b> file contains the profile HMMs and their annotation in a binary format. The <i>hmmfile</i><b>.h3i</b> file is an SSI index for the <i>hmmfile</i><b>.h3m</b> file. The <i>hmmfile</i><b>.h3f</b> file contains precomputed data structures for the fast heuristic filter (the MSV filter). The <i>hmmfile</i><b>.h3p</b> file contains precomputed data structures for the rest of each profile.</p>

<p><i>hmmfile</i> may not be '-' (dash); running <b>hmmpress</b> on a standard input stream rather than a file is not allowed.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Help; print a brief reminder of command line usage and all available options.  </dd> 
<dt><b>-f</b></dt> 
<dd>Force; overwrites any previous hmmpress'ed datafiles. The default is to bitch about any existing files and ask you to delete them first.     </dd>
</dl> <h2>SEE ALSO</h2>
<p>See <b>hmmer</b>(1) for a master man page with a list of all the individual man pages for programs in the HMMER package.</p>

<p>For complete documentation, see the user guide that came with your HMMER distribution (Userguide.pdf); or see the HMMER web page (http://hmmer.org/).</p>

 <h2>COPYRIGHT</h2>
<pre>Copyright (C) 2023 Howard Hughes Medical Institute.
Freely distributed under the BSD open source license.</pre>
<p>For additional information on copyright and licensing, see the file called COPYRIGHT in your HMMER source distribution, or see the HMMER web page (http://hmmer.org/).</p>

 <h2>AUTHOR</h2>
<pre>http://eddylab.org</pre>

---
title: "mdoctorfat(1)"
name: "mdoctorfat"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdoctorfat/"
description: "mdoctorfat – doctors the allocation table of a file"
---

<p>mdoctorfat - doctors the allocation table of a file</p>

 <h2>Note of warning</h2>
<p>This manpage has been automatically generated from mtools's texinfo documentation, and may not be entirely accurate or complete. See the end of this man page for details.</p> <h2>Description</h2>
<p>The mdoctorfat command was initially intended as a test/debugging tool. It allows to flag FAT clusters as bad blocks, and also to change the clusters allocated to a file. No consistency check is done, clusters previously allocated to the file are not freed. Use at your own risk.</p>
<p>Syntax:</p>

<pre>mdoctorfat [-o <i>offset</i>] -b <i>drive</i> <i>clusters</i>
mdoctorfat [-o <i>offset</i>] [-s <i>size</i>] <i>file</i> <i>clusters</i></pre>

<p>If flag -b is present, the command marks the clusters as bad blocks rather than change the allocation of a file.</p>
<p>If flag -b is not present, the commands sets the clusters to allocated to the file.</p>
<p>If option -s is given in addition to the -b, this also changes the size in bytes of the file.</p>
<p>The cluster list is represented as a sequence of clusters or cluster ranges. Example: 7-10 20 21-24. Each range needs to be a different parameter.</p>
<p>If -o is given, this specifies an offset to be added to each cluster (offset is expressed in number of clusters).</p> <h2>See Also</h2>
<p>Mtools' texinfo doc</p> <h2>Viewing the texi doc</h2>
<p>This manpage has been automatically generated from mtools's texinfo documentation. However, this process is only approximative, and some items, such as crossreferences, footnotes and indices are lost in this translation process. Indeed, these items have no appropriate representation in the manpage format. Moreover, not all information has been translated into the manpage version. Thus I strongly advise you to use the original texinfo doc. See the end of this manpage for instructions how to view the texinfo doc.</p>
<dl> 
<dt>*   </dt> 
<dd>To generate a printable copy from the texinfo doc, run the following commands:  <pre>
    ./configure; make dvi; dvips mtools.dvi</pre> </dd>
</dl>

<dl> 
<dt>*   </dt> 
<dd>To generate a html copy, run:  <pre>
    ./configure; make html</pre> </dd>
</dl>
<p>A premade html can be found at `http://www.gnu.org/software/mtools/manual/mtools.html'</p>
<dl> 
<dt>*   </dt> 
<dd>To generate an info copy (browsable using emacs' info mode), run:  <pre>
    ./configure; make info</pre> </dd>
</dl>

<p>The texinfo doc looks most pretty when printed or as html. Indeed, in the info version certain examples are difficult to read due to the quoting conventions used in info.</p>

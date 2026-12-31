---

title: "mdu(1)"
name: "mdu"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdu/"
description: "mdu – display the amount of space occupied by an MSDOS directory"
---

<p>mdu - display the amount of space occupied by an MSDOS directory</p>

 <h2>Note of warning</h2>
<p>This manpage has been automatically generated from mtools's texinfo documentation, and may not be entirely accurate or complete. See the end of this man page for details.</p> <h2>Description</h2>
<p>Mdu is used to list the space occupied by a directory, its subdirectories and its files. It is similar to the du command on Unix. The unit used are clusters. Use the minfo command to find out the cluster size.</p>
<p>mdu [-a] [ <i>msdosfiles</i> ... ]</p>
<dl> 
<dt>a </dt> 
<dd>All files. List also the space occupied for individual files.</dd> 
<dt>s </dt> 
<dd>Only list the total space, don't give details for each subdirectory.</dd>
</dl> <h2>See Also</h2>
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

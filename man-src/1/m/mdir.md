---

title: "mdir(1)"
name: "mdir"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdir/"
description: "mdir – display an MSDOS directory"
---

<p>mdir - display an MSDOS directory</p>

 <h2>Note of warning</h2>
<p>This manpage has been automatically generated from mtools's texinfo documentation, and may not be entirely accurate or complete. See the end of this man page for details.</p> <h2>Description</h2>
<p>The mdir command is used to display an MS-DOS directory. Its syntax is:</p>
<p>mdir [-/] [-f] [-w] [-a] [-b] <i>msdosfile</i> [ <i>msdosfiles</i>...]</p>
<p>Mdir displays the contents of MS-DOS directories, or the entries for some MS-DOS files.</p>
<p>Mdir supports the following command line options:</p>
<dl> 
<dt>/ </dt> 
<dd>Recursive output, just like MS-DOS' -s option</dd> 
<dt>w </dt> 
<dd>Wide output. With this option, mdir prints the filenames across the page without displaying the file size or creation date.</dd> 
<dt>a </dt> 
<dd>Also list hidden files.</dd> 
<dt>f </dt> 
<dd>Fast. Do not try to find out free space. On larger disks, finding out the amount of free space takes up some non trivial amount of time, as the whole FAT must be read in and scanned. The -f flag bypasses this step. This flag is not needed on FAT32 file systems, which store the size explicitly.</dd> 
<dt>b </dt> 
<dd>Concise listing. Lists each directory name or filename, one per line (including the filename extension). This switch displays no heading information and no summary. Only a newline separated list of pathnames is displayed.</dd>
</dl>
<p>An error occurs if a component of the path is not a directory.</p> <h2>See Also</h2>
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

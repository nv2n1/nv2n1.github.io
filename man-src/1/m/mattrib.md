---

title: "mattrib(1)"
name: "mattrib"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mattrib/"
description: "mattrib – change MSDOS file attribute tags"
---

<p>mattrib - change MSDOS file attribute tags</p>

 <h2>Note of warning</h2>
<p>This manpage has been automatically generated from mtools's texinfo documentation, and may not be entirely accurate or complete. See the end of this man page for details.</p> <h2>Description</h2>
<p>Mattrib is used to change MS-DOS file attribute bits. It has the following syntax:</p>
<p>mattrib [-a|+a] [-h|+h] [-r|+r] [-s|+s] [-/] [-p] [-X] <i>msdosfile</i> [ <i>msdosfiles</i> ... ]</p>
<p>Mattrib adds attribute bits to an MS-DOS file (with the `+' operator) or remove attribute bits (with the `-' operator).</p>
<p>Mattrib supports the following attribute bits:</p>
<dl> 
<dt>a </dt> 
<dd>Archive bit. Used by some backup programs to indicate a new file.</dd> 
<dt>r </dt> 
<dd>Read-only bit. Used to indicate a read-only file. Files with this bit set cannot be erased by DEL nor modified.</dd> 
<dt>s </dt> 
<dd>System bit. Used by MS-DOS to indicate a operating system file.</dd> 
<dt>h </dt> 
<dd>Hidden bit. Used to make files hidden from DIR.</dd>
</dl>
<p>Mattrib supports the following command line flags:</p>
<dl> 
<dt>/ </dt> 
<dd>Recursive. Recursively list the attributes of the files in the subdirectories.</dd> 
<dt>X </dt> 
<dd>Concise. Prints the attributes without any whitespace padding. If neither the &quot;/&quot; option is given, nor the <i>msdosfile</i> contains a wildcard, and there is only one MS-DOS file parameter on the command line, only the attribute is printed, and not the filename. This option is convenient for scripts</dd> 
<dt>p </dt> 
<dd>Replay mode. Outputs a series of mformat commands that will reproduce the current situation, starting from a situation as left by untarring the MS-DOS file system. Commands are only output for attribute settings that differ from the default (archive bit set for files, unset for directories). This option is intended to be used in addition to tar. The readonly attribute is not taken into account, as tar can set that one itself.</dd>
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

---

title: "mcopy(1)"
name: "mcopy"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mcopy/"
description: "mcopy – copy MSDOS files to/from Unix"
---

<p>mcopy - copy MSDOS files to/from Unix</p>

 <h2>Note of warning</h2>
<p>This manpage has been automatically generated from mtools's texinfo documentation, and may not be entirely accurate or complete. See the end of this man page for details.</p> <h2>Description</h2>
<p>The mcopy command is used to copy MS-DOS files to and from Unix. It uses the following syntax:</p>

<pre>mcopy [-bspanvmQT] [-D <i>clash_option</i>] <i>sourcefile</i> <i>targetfile</i>
mcopy [-bspanvmQT] [-D <i>clash_option</i>] <i>sourcefile</i> [ <i>sourcefiles</i>... ] <i>targetdirectory</i>
mcopy [-tnvm] <i>MSDOSsourcefile</i></pre>
<p>Mcopy copies the specified file to the named file, or copies multiple files to the named directory. The source and target can be either MS-DOS or Unix files.</p>
<p>The use of a drive letter designation on the MS-DOS files, 'a:' for example, determines the direction of the transfer. A missing drive designation implies a Unix file whose path starts in the current directory. If a source drive letter is specified with no attached file name (e.g. mcopy a: .), all files are copied from that drive.</p>
<p>If only a single, MS-DOS source parameter is provided (e.g. &quot;mcopy a:foo.exe&quot;), an implied destination of the current directory (`.') is assumed.</p>
<p>A filename of `-' means standard input or standard output, depending on its position on the command line.</p>
<p>Mcopy accepts the following command line options:</p>
<dl> 
<dt>t </dt> 
<dd>Text file transfer. Mcopy translates incoming carriage return/line feeds to line feeds when copying from MS-DOS to Unix, and vice-versa when copying from Unix to MS-DOS. Moreover copying stops at Control-Z characters when copying from MS-DOS to Unix, and Control-Z is added at end when copying from Unix to MS-DOS.</dd> 
<dt>b </dt> 
<dd>Batch mode. Optimized for huge recursive copies, but less secure if a crash happens during the copy.</dd> 
<dt>s </dt> 
<dd>Recursive copy. Also copies directories and their contents</dd> 
<dt>p </dt> 
<dd>Preserves the attributes of the copied files</dd> 
<dt>Q </dt> 
<dd>When mcopying multiple files, quits as soon as one copy fails (for example due to lacking storage space on the target disk)</dd> 
<dt>a </dt> 
<dd>Text (ASCII) file transfer. Same as t above.</dd> 
<dt>T </dt> 
<dd>Text (ASCII) file transfer with character set conversion. Differs from -a in the ASCII also translates incoming PC-8 characters to ISO-8859-1 equivalents as far as possible. When reading DOS files, untranslatable characters are replaced by '#'; when writing DOS files, untranslatable characters are replaced by '.'.</dd> 
<dt>n </dt> 
<dd>No confirmation when overwriting Unix files. ASCII doesn't warn the user when overwriting an existing Unix file. If the target file already exists, and the -n option is not in effect, mcopy asks whether to overwrite the file or to rename the new file (see `name clashes' for details). In order to switch off confirmation for DOS files, use -o.</dd> 
<dt>m </dt> 
<dd>Preserve the file modification time.</dd> 
<dt>v </dt> 
<dd>Verbose. Displays the name of each file as it is copied.</dd>
</dl> <h2>Bugs</h2>
<p>Unlike MS-DOS, the '+' operator (append) from MS-DOS is not supported. However, you may use mtype to produce the same effect:</p>

<pre>mtype a:file1 a:file2 a:file3 &gt;unixfile
mtype a:file1 a:file2 a:file3 | mcopy - a:msdosfile</pre> <h2>See Also</h2>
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

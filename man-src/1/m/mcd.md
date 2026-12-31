---

title: "mcd(1)"
name: "mcd"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mcd/"
description: "mcd – change MSDOS directory"
---

<p>mcd - change MSDOS directory</p>

 <h2>Note of warning</h2>
<p>This manpage has been automatically generated from mtools's texinfo documentation, and may not be entirely accurate or complete. See the end of this man page for details.</p> <h2>Description</h2>
<p>The mcd command is used to change the mtools working directory on the MS-DOS disk. It uses the following syntax:</p>

<pre>mcd [<i>msdosdirectory</i>]</pre>
<p>Without arguments, mcd reports the current device and working directory. Otherwise, mcd changes the current device and current working directory relative to an MS-DOS file system.</p>
<p>The environmental variable MCWD may be used to locate the file where the device and current working directory information is stored. The default is `$HOME/.mcwd'. Information in this file is ignored if the file is more than 6 hours old.</p>
<p>Mcd returns 0 on success or 1 on failure.</p>
<p>Unlike MS-DOS versions of CD, mcd can be used to change to another device. It may be wise to remove old `.mcwd' files at logout.</p> <h2>See Also</h2>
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

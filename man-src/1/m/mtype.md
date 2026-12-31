---

title: "mtype(1)"
name: "mtype"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mtype/"
description: "mtype – display contents of an MSDOS file"
---

<p>mtype - display contents of an MSDOS file</p>

 <h2>Note of warning</h2>
<p>This manpage has been automatically generated from mtools's texinfo documentation, and may not be entirely accurate or complete. See the end of this man page for details.</p> <h2>Description</h2>
<p>The mtype command is used to display contents of an MS-DOS file. Its syntax is:</p>

<pre>mtype [-ts] <i>msdosfile</i> [ <i>msdosfiles</i>... ]</pre>

<p>Mtype displays the specified MS-DOS file on the screen.</p>
<p>In addition to the standard options, Mtype allows the following command line options:</p>
<dl> 
<dt>t </dt> 
<dd>Text file viewing. Mtype translates incoming carriage return/line feeds to line feeds. Typing stops at Control-Z character.</dd> 
<dt>s </dt> 
<dd>Mtype strips the high bit from the data.</dd>
</dl>
<p>The mcd command may be used to establish the device and the current working directory (relative to MS-DOS), otherwise the default is A:/.</p>
<p>Mtype returns 0 on success, 1 on utter failure, or 2 on partial failure.</p>
<p>Unlike the MS-DOS version of TYPE, mtype allows multiple arguments.</p> <h2>See Also</h2>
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

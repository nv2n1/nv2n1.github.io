---

title: "mlabel(1)"
name: "mlabel"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mlabel/"
description: "mlabel – make an MSDOS volume label"
---

<p>mlabel - make an MSDOS volume label</p>

 <h2>Note of warning</h2>
<p>This manpage has been automatically generated from mtools's texinfo documentation, and may not be entirely accurate or complete. See the end of this man page for details.</p> <h2>Description</h2>
<p>The mlabel command adds a volume label to a disk. Its syntax is:</p>
<pre>mlabel [-vcsn] [-N <i>serial</i>] <i>drive</i>:[<i>new_label</i>]</pre>

<p>Mlabel displays the current volume label, if present. If <i>new_label</i> is not given, and if neither the c nor the s options are set, it prompts the user for a new volume label. To delete an existing volume label, press return at the prompt.</p>
<p>The label is limited to 11 single-byte characters, e.g. Name1234567.</p>
<p>Reasonable care is taken to create a valid MS-DOS volume label. If an invalid label is specified, mlabel changes the label (and displays the new label if the verbose mode is set). Mlabel returns 0 on success or 1 on failure.</p>
<p>Mlabel supports the following options:</p>
<dl> 
<dt>c </dt> 
<dd>Clears an existing label, without prompting the user</dd> 
<dt>s </dt> 
<dd>Shows the existing label, without prompting the user.</dd> 
<dt>n  </dt> 
<dd>Assigns a new (random) serial number to the disk</dd> 
<dt>N <i>serial</i> </dt> 
<dd>Sets the supplied serial number. The serial number should be supplied as an 8 digit hexadecimal number, without spaces</dd>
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

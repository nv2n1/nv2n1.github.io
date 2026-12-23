---

title: "pdftosrc(1)"
name: "pdftosrc"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdftosrc/"
description: "pdftosrc – extract source file or stream from PDF file"
---

<p>pdftosrc – extract source file or stream from PDF file</p> <h2>SYNOPSIS</h2>
<pre><code>pdftosrc PDF-file [stream-object-number]</code></pre><h2>DESCRIPTION</h2>
<p>If only <i>PDF-file</i> is given as argument, <b>pdftosrc</b> extracts the embedded source file from the first found stream object with /Type /SourceFile within the <i>PDF-file</i> and writes it to a file with the name /SourceName as defined in that PDF stream object (see application example below).</p>
<p>If both <i>PDF-file</i> and <i>stream-object-number</i> are given as arguments, and <i>stream-object-number</i> is positive, <b>pdftosrc</b> extracts and uncompresses the PDF stream of the object given by its <i>stream-object-number</i> from the <i>PDF-file</i> and writes it to a file named <i>PDF-file</i>.<i>stream-object-number</i> with the ending <b>.pdf</b> or <b>.PDF</b> stripped from the original <i>PDF-file</i> name.</p>
<p>A special case is related to XRef object streams that are part of the PDF standard from PDF-1.5 onward: If <i>stream-object-number</i> equals -1, then <b>pdftosrc</b> decompresses the XRef stream from the PDF file and writes it in human-readable PDF cross-reference table format to a file named <i>PDF-file</i><b>.xref</b> (these XRef streams cannot be extracted just by giving their object number).</p>
<p>In any case, an existing file with the output file name will be overwritten.</p>
<p><b>Notes</b></p>
<p>An embedded source file is written unchanged, i.e., it will not be uncompressed.</p>
<p>Only the stream of the object will be written, i.e., not the dictionary of that object.</p>
<p>Knowing which <i>stream-object-number</i> to query requires information about the PDF file that has to be gained elsewhere, e.g., by looking into the PDF file with an editor or dumping it with a utility.</p>
<p>The stream extraction capabilities of <b>pdftosrc</b> (regarding known PDF versions and filter types, for instance) follow the capabilities of the underlying <b>xpdf</b> program version.</p>
<p>Currently the generation number of the stream object is not supported. The default value 0 (zero) is taken.</p>
<p>The wording <i>stream-object-number</i> has nothing to do with the `object streams' introduced by the <i>Adobe PDF Reference</i>, 5th edition, version 1.6.</p> <h2>EXAMPLES</h2>
<p>An external file, say <i>myfile.zip</i>, can be embedded into a file <i>foo.pdf</i> by using pdfTeX primitives, as illustrated by the following example:</p>

<p>\immediate\pdfobj
<br/> stream attr {/Type /SourceFile /SourceName (myfile.zip)}
<br/> file{myfile.zip} \pdfcatalog{/SourceObject \the\pdflastobj\space 0 R}</p><p>Then <i>myfile.zip</i> can be extracted from <i>foo.pdf</i> by calling &quot;pdftosrc foo.pdf&quot;.</p><h2>OPTIONS</h2>
<p>None.</p> <h2>ENVIRONMENT</h2>
<p>None.</p> <h2>DIAGNOSTICS</h2>
<p>If success, the exit code of <b>pdftosrc</b> is 0, else 1.</p>
<p>All messages go to stderr. At program invocation, <b>pdftosrc</b> issues the current version number of the program <b>xpdf</b>, on which <b>pdftosrc</b> is based, though it is maintained as part of pdfTeX.</p>
<p>When <b>pdftosrc</b> was successful with the output file writing, one of the following messages will be issued:</p>

<p>Source file extracted to <i>source-file-name</i></p><p>or</p><p>Stream object extracted to <i>PDF-file</i>.<i>stream-object-number</i></p><p>or</p><p>Cross-reference table extracted to <i>PDF-file</i>.xref</p>
<p>When the object given by the <i>stream-object-number</i> does not contain a stream, <b>pdftosrc</b> issues the following error message:</p>
<p>Not a Stream object</p>
<p>When the <i>PDF-file</i> can't be opened, the error message is:</p>
<p>Error: Couldn't open file '<i>PDF-file</i>'.</p>
<p>When <b>pdftosrc</b> encounters an invalid PDF file, the error message (several lines) is:</p>
<p>Error: May not be a PDF file (continuing anyway)</p>
<p>(more lines)</p>
<p>Invalid PDF file</p>
<p>There are other error messages from <b>pdftosrc</b> for various kinds of broken PDF files.</p> <h2>BUGS</h2>
<p>Not all embedded source files will be extracted, only the first one found.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pdfimages/">pdfimages</a></b>(1), <b><a href="/docs/linux/man/1-pdftex/">pdftex</a></b>(1), <b><a href="/docs/linux/man/1-pdftotext/">pdftotext</a></b>(1), <b><a href="/docs/linux/man/1-xpdf/">xpdf</a></b>(1).</p> <h2>AUTHORS</h2>
<p><b>pdftosrc</b> is part of pdfTeX was written by Hàn The Thành, using <b>xpdf</b> functionality from Derek Noonburg. Man page written by Hartmut Henkel.</p>
<p>Public discussion list for pdftosrc: https://lists.tug.org/pdftex</p>

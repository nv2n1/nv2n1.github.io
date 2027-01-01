---

title: "evince(1)"
name: "evince"
section: "1"
letter: "e"
url: "/docs/linux/man/1-evince/"
description: "evince – document viewer"
---

<p><b>evince</b> - document viewer</p>
<p>The Evince document viewer application for the GNOME desktop environment</p>
 <h2>SYNTAX</h2>
<p><b>evince</b> [--help] [--page-label=PAGE | --page-index=NUMBER | --named-dest=DEST] [--fullscreen] [--presentation] [--preview] [--find=STRING] [filename(s)... OR uri(s)...]</p> <h2>DESCRIPTION</h2>
<p><b>evince</b></p>
<p>Evince is a document viewer capable of displaying multiple and single page document formats like PDF and Postscript. For more general information about Evince please visit our website at https://apps.gnome.org/Evince/</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-?, -h, --help</b></dt> 
<dd>Prints the command line options.</dd> 
<dt><b>-p, --page-label=PAGE</b></dt> 
<dd>Open the document on the page with the specified page label (or page number).</dd> 
<dt><b>-i, --page-index=NUMBER</b></dt> 
<dd>Open the document on the page with the specified page index (this is the exact page number, not a page label).</dd> 
<dt><b>-n, --named-dest=DEST</b></dt> 
<dd>Open the document on the specified named destination.</dd> 
<dt><b>-f, --fullscreen</b></dt> 
<dd>Run evince in fullscreen mode.</dd> 
<dt><b>-s, --presentation</b></dt> 
<dd>Run evince in presentation mode.</dd> 
<dt><b>-l, --find=string</b></dt> 
<dd>You can pass a word or phrase here. If it exists, evince will display the document and the first match.</dd> 
<dt><b>filename(s)... OR uri(s)...</b></dt> 
<dd>Specifies the file to open when Evince starts. If this is not specified, Evince will open with the Recent Files view. Multiple files can be loaded if they are separated by spaces. Evince also supports handling of remote files. For example, you can pass the location on the web or load a file from a FTP server, like &quot;ftp://adobe.com/sample.pdf&quot;. File uri's are also allowed eg. &quot;file:///home/user/Documents/sample.pdf&quot; <p>We partially support the Adobe PDF open parameters, specifically the &quot;page&quot; and &quot;nameddest&quot; parameters, which are similar to our --named-dest and --page-label options respectively. Some examples below: <br/> - file:///home/user/Documents/sample.pdf#page=12 <br/> - https://arxiv.org/pdf/2310.01425#nameddest=section.3 <br/> - sample.pdf#Page=5 <br/> - sample.pdf#NamedDest=Chapter4</p> <p> <br/> Tip: you can obtain the list of all named destinations in a pdf file <br/> with the &quot;pdfinfo -dests&quot; command of poppler-utils package.</p> <p>Evince also treats a numeric solely parameter as the &quot;page&quot; number, eg: <br/> - sample.pdf#5 <br/> - https://arxiv.org/pdf/2310.01425#7</p>  </dd>
</dl> <h2>Print preview options</h2>
<p>These options are primarily intended for use with the GTK+ print preview function. For more information about these options see https://docs.gtk.org/gtk3/property.Settings.gtk-print-preview-command.html</p>
<dl> 
<dt><b>-w, --preview</b></dt> 
<dd>Run evince as a previewer.</dd> 
<dt><b>--unlink-temp-file</b></dt> 
<dd>If evince is run in preview mode, this will unlink the temporary file created by GTK+.</dd> 
<dt><b>--print-settings %s %f</b></dt> 
<dd>This sends the full path of the PDF file, f, and the settings of the print dialog, s, to evince.  </dd>
</dl> <h2>BUGS</h2>
<p>If you find a bug, please report it at https://gitlab.gnome.org/GNOME/evince/issues.</p>

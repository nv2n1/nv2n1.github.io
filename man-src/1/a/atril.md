---

title: "atril(1)"
name: "atril"
section: "1"
letter: "a"
url: "/docs/linux/man/1-atril/"
description: "Atril – The MATE Document Viewer"
---

<p>Atril – The MATE Document Viewer</p> <h2>SYNTAX</h2>
<p><b>atril [OPTIONS...] [FILES...]</b></p> <h2>DESCRIPTION</h2>
<p>Atril is the official Document Viewer of the MATE Desktop Environment, it is a simple multi-page document viewer. It can display and print PostScript (PS), Encapsulated PostScript (EPS), DJVU, DVI, epub, XPS and Portable Document Format (PDF) files.</p>
<dl> 
<dt>When supported by the document, it also allows searching for text, copying text to the clipboard, hypertext navigation, and table-of-contents bookmarks.</dt> 
 
<dt>This manual page briefly documents the <b>atril</b> command.</dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>filename(s)...</b></dt> 
<dd>Specifies the file to open when <b>atril</b> starts. If this is not specified, <b>atril</b> will start with a blank window and you may open a file from the menu or by using the shortcut CTRL+O. Multiple files can be loaded if they are separated by spaces. <b>atril</b> also supports handling of remote files.</dd> 
<dt><b>-p, --page-label=PAGE</b></dt> 
<dd>Here you can specify a page label, this page will be selected in the document if it exists.</dd> 
<dt><b>-i, --page-index=NUMBER</b></dt> 
<dd>Here you can specify a page number, this page will be selected in the document if it exists.</dd> 
<dt><b>-f, --fullscreen</b></dt> 
<dd>Start <b>atril</b> in fullscreen mode. You must specify a document to start in fullscreen mode.</dd> 
<dt><b>-s, --presentation</b></dt> 
<dd>Start <b>atril</b> in presentation mode. You must specify a document to start in presentation mode.</dd> 
<dt><b>-w, --preview</b></dt> 
<dd>Start <b>atril</b> in preview mode. You must specify a document to start in preview mode.</dd> 
<dt><b>--display=DISPLAY</b></dt> 
<dd>X display to use.</dd> 
<dt><b>--version</b></dt> 
<dd>Output version information and exit.</dd> 
<dt><b>-?, -h, --help</b></dt> 
<dd>Print standard command line options.</dd> 
<dt><b>--help-all</b></dt> 
<dd>Print all command line options.</dd>
</dl>
<p>This program also accepts the standard GTK options.</p>
 <h2>EXAMPLES</h2>
<p><b>atril --preview ~/Desktop/stuff.ps</b></p>
<p>Open stuff.ps from the current users desktop, in preview mode.</p>
<p><b>atril -i 2 -s ./document.pdf</b></p>
<p>Open document.pdf from the current working directory, on page 2 in presentation mode.</p> <h2>BUGS</h2> <h3>Should you encounter any bugs, they may be reported at:</h3>
<p>http://github.com/mate-desktop/atril/issues</p> <h2>AUTHORS</h2> <h3>This Man Page has been written for the MATE Desktop Environment by:</h3>
<p>Adam Erdman &lt;hekel@archlinux.info&gt; (2014)</p> <h2>SEE ALSO</h2> <h3>Atril documentation can be found from the &quot;Help&quot; menu, or by pressing the F1 key.</h3>
<p>Further information may also be available at: http://wiki.mate-desktop.org/docs</p>

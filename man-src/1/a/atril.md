---

title: "atril(1)"
name: "atril"
section: "1"
letter: "a"
url: "/docs/linux/man/1-atril/"
description: "Atril – The MATE Document Viewer"
---

<p> Atril &#8211; The MATE Document Viewer </p>
<h2>SYNTAX</h2>
<p> <code>atril [OPTIONS&#8230;] [FILES&#8230;]</code></p>
<h2>DESCRIPTION</h2>
<p> Atril is the official Document Viewer of the MATE Desktop Environment, it is a simple multi-page document viewer. It can display and print PostScript (PS), Encapsulated PostScript (EPS), DJVU, DVI, XPS and Portable Document Format (PDF) files.</p>
<dl>
<dt>When supported by the document, it also allows searching for text, copying text to the clipboard, hypertext navigation, and table-of-contents bookmarks.</dt>
<dt>This manual page briefly documents the <code>atril</code> command.</dt>
</dl>
<h2>OPTIONS</h2>
<dl>
<dt><code>filename(s)&#8230;</code></dt>
<dd> Specifies the file to open when <code>atril</code> starts. If this is not specified, <code>atril</code> will start with a blank window and you may open a file from the menu or by using the shortcut CTRL+O. Multiple files can be loaded if they are separated by spaces. <code>atril</code> also supports handling of remote files.</dd>
<dt><code>-p, --page-label=PAGE</code></dt>
<dd> Here you can specify a page label, this page will be selected in the document if it exists.</dd>
<dt><code>-i, --page-index=NUMBER</code></dt>
<dd> Here you can specify a page number, this page will be selected in the document if it exists.</dd>
<dt><code>-f, --fullscreen</code></dt>
<dd> Start <code>atril</code> in fullscreen mode. You must specify a document to start in fullscreen mode.</dd>
<dt><code>-s, --presentation</code></dt>
<dd> Start <code>atril</code> in presentation mode. You must specify a document to start in presentation mode.</dd>
<dt><code>-w, --preview</code></dt>
<dd> Start <code>atril</code> in preview mode. You must specify a document to start in preview mode.</dd>
<dt><code>--display=DISPLAY</code></dt>
<dd> X display to use.</dd>
<dt><code>--version</code></dt>
<dd> Output version information and exit.</dd>
<dt><code>-?, -h, --help</code></dt>
<dd> Print standard command line options.</dd>
<dt><code>--help-all</code></dt>
<dd> Print all command line options.</dd></dl>
<p> This program also accepts the standard GTK options. </p>
<h2>EXAMPLES</h2>
<p> <code>atril --preview ~/Desktop/stuff.ps</code></p>
<dl>
<dd> Open stuff.ps from the current users desktop, in preview mode.</dd></dl>
<p> <code>atril -i 2 -s ./document.pdf</code></p>
<dl>
<dd> Open document.pdf from the current working directory, on page 2 in presentation mode. </dd>
</dl>
<h2>BUGS</h2>
<h3>Should you encounter any bugs, they may be reported at:</h3>
<p> <a rel="nofollow" href="http://github.com/mate-desktop/atril/issues">http://github.com/mate-desktop/atril/issues</a></p>
<h2>AUTHORS</h2>
<h3>This Man Page has been written for the MATE Desktop Environment by:</h3>
<p> Adam Erdman &lt;hekel [at] archlinux.info&gt; (2014)</p>
<h2>SEE ALSO</h2>
<h3>Atril documentation can be found from the Help menu, or by pressing the F1 key.</h3>
<p> Further information may also be available at: <a rel="nofollow" href="http://wiki.mate-desktop.org/docs">http://wiki.mate-desktop.org/docs</a> </p>

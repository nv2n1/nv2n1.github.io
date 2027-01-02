---
title: "meinproc6(1)"
name: "meinproc6"
section: "1"
letter: "m"
url: "/docs/linux/man/1-meinproc6/"
description: "meinproc6 – KDE translator for XML"
---

<p>meinproc6 – KDE translator for XML</p> <h2>SYNOPSIS</h2>
<pre><code>meinproc6 [-h, --help] [-v, --version] [--cache file] [--check] [--srcdir dir] [--param key=value] [[[-o] | [--output]] file] [--stdout] [--stylesheet xsl] docbook_file</code></pre><h2>DESCRIPTION</h2>
<p><b>meinproc6</b> converts DocBook files to HTML.</p> <h2>GENERIC OPTIONS</h2>
<p><b>-h</b><b>--help</b></p>
<p>Show help about options.</p>
<p><b>-v</b><b>--version</b></p>
<p>Show version information.</p> <h2>APPLICATION OPTIONS</h2>
<p><b>--cache</b> <i>file</i></p>
<p>Create a cache file for the document.</p>
<p><b>--check</b></p>
<p>Check the document for validity.</p> <pre>The output can be a bit daunting, since one small mistake can cause a cascade of errors. 
The trick is to look at the first error, fix that error, save the file, and run <b>meinproc6</b> again.</pre> <p><b>-o</b>, <b>--output</b><i> file</i></p>
<p>Output whole document to <i>file</i>.</p>
<p><b>--stdout</b></p>
<p>Output whole document to stdout.</p>
<p><b>--stylesheet</b> <i>xsl</i></p>
<p>Stylesheet to use.</p>
<p><b>--srcdir</b> <i>dir</i></p>
<p>Set the root directory to look for kdoctools.</p>
<p><b>--param</b> key=value</p>
<p>Set parameters to pass to the stylesheet.</p> <h2>USAGE</h2>
<p>The most common way to run <b>meinproc6</b> is simply as</p>
 <pre><b></b><b>meinproc6</b><b> </b><b></b><i>docbook-file</i><b></b>
<b></b></pre> <p>where <i>docbook-file</i> is usually index.docbook. This command creates HTML pages from the DocBook file. Note that these pages are only viewable in KDE-based browsers (like Konqueror).</p>
<p>If you need to view the HTML output in another browser (for example, if you're placing it on line), use</p>
 <pre><b></b><b>meinproc6</b><b> --stylesheet </b><b></b><i>stylesheet-name</i><b> </b><b></b><i>docbook-file</i><b></b>
<b></b></pre> <p>where <i>stylesheet-name</i> is the full path to one of the XSL stylesheets in &lt;kdoctools_installation_prefix&gt;/share/kf5/kdoctools/customization/. To produce output suitable for the web, you can use <b>kde-web.xsl</b> or <b>kde-chunk-online.xsl</b>. See the README file in that directory for more details.</p> <h2>SEE ALSO</h2>
<p><i>kf6options</i>(7), <i>qt6options</i>(7)</p> <h2>BUGS</h2>
<p>Please use <b>KDE's bugtracker</b>[1] to report bugs.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>KDE's bugtracker</dd>
</dl>
<p>https://bugs.kde.org</p>

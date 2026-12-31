---

title: "rubber-info(1)"
name: "rubber-info"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rubber-info/"
description: "rubber-info – extract information from LaTeX documents"
---

<p>rubber-info – extract information from LaTeX documents</p>
 <h2>SYNOPSIS</h2>
<pre><code>rubber-info [options] [action] source</code></pre><h2>DESCRIPTION</h2>
<p>Rubber-info is a utility for extracting various kinds of information from a LaTeX document. Information can be extracted from the source (for instance when calculating dependencies) or from the compilation log files (to extract errors and warnings). This program is a complement for the compilation system <b><a href="/docs/linux/man/1-rubber/">rubber</a></b>(1).</p>
<p>The command-line options are those used by <b><a href="/docs/linux/man/1-rubber/">rubber</a></b>(1) plus one of the actions described below.</p>
 <h2>ACTIONS</h2>
<p>One of the following command-line options must be specified, to decide which information to extract. Of course, for actions that read a log file, a compilation must have been done before. If none of these actions is specified, <i>--check</i> is assumed.</p>
<dl> 
<dt><b>--boxes</b></dt> 
<dd>Extracts from the log file the places in the source where bad boxes appeared (these are the famous overfull and underfull \hbox and \vbox)</dd> 
<dt><b>--check</b></dt> 
<dd>Report errors if there are any, otherwise report undefined references if there are any, otherwise list warnings and bad boxes. This is the default action.</dd> 
<dt><b>--deps</b></dt> 
<dd>Analyse the source files and produce a space-separated list of all the files that the document depends on and that Rubber cannot rebuild.</dd> 
<dt><b>--errors</b></dt> 
<dd>Extract from the log file the list of errors that occurred during the last compilation.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display the list of all available options and exit nicely.</dd> 
<dt><b>--refs</b></dt> 
<dd>Report the list of undefined or multiply defined references (i.e. the \ref's that are not defined by one \label).</dd> 
<dt><b>--rules</b></dt> 
<dd>Analyse the source files and produce a list of dependency rules. One rule is produced for each intermediate target that would be made when running <b>rubber</b>. Rules are formatted in the style of Makefiles.</dd> 
<dt><b>--version</b></dt> 
<dd>Print the version number and exit nicely.</dd> 
<dt><b>--warnings</b></dt> 
<dd>Stupidly enumerate all LaTeX warnings, i.e. all the lines in the log file that contain the string &quot;Warning&quot;.</dd>
</dl> <h2>BUGS</h2>
<p>There are surely a some...</p>
<p>This page documents Rubber version 1.6.7. The program and this man-page are maintained by Florian Schmaus &lt;flo@geekplace.eu&gt;. The homepage for Rubber can be found at https://gitlab.com/latex-rubber/rubber.</p>
 <h2>SEE ALSO</h2>
<p>The full documentation for <b>rubber</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>rubber</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info rubber</b></dd>
</dl>
<p>should give you access to the complete manual.</p>

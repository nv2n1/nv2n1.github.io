---
title: "install-docs(8)"
name: "install-docs"
section: "8"
letter: "i"
url: "/docs/linux/man/8-install-docs/"
description: "install-docs – manage online Debian documentation"
---

<p>install-docs – manage online Debian documentation</p> <h2>SYNOPSIS</h2>
<pre><code> install-docs [options] -i,--install | -r,--remove | -c,--check file [ file ... ]
 install-docs [options] -I,--install-all | -C,--install-changed | -R,--remove-all
 install-docs [options] -s,--status docid [ docid ... ]
 install-docs [options] --dump-db dbname
 install-docs -h,--help | -V,--version</code></pre><h2>DESCRIPTION</h2>
<p><b>install-docs</b> is a tool allow Debian package maintainers to register documentation to various documentation systems. It currently supports <b>dhelp</b>, <b>dwww</b>, <b>dochelp</b>, and <b>doc-central</b> browsers.</p>
<p>This manual page provides a quick synopsis of <b>install-docs</b> usage. Full documentation can be found in the documentation, including a description of the control file syntax and grammar.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Operate verbosely.</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Print some debugging information.</dd> 
<dt><b>--no-update-menus</b></dt> 
<dd>Inhibit running <b>dwww-build-menu</b>(8), and <b>dhelp_parse</b>(8).</dd> 
<dt><b>--rootdir</b> <i>dir</i></dt> 
<dd>Set the root directory to <i>dir</i> instead of `<i>/</i>'. Useful and valid only with the <b>--check</b> action.</dd>
</dl> <h2>ACTIONS</h2>
<p>Below is list of possible actions <b>install-docs</b> could handle. There can be only one action option passed to install-docs, moreover the action with its arguments must be the last option passed.</p>
<p>Each <i>file</i> argument should be the full path for the doc-base control file (i.e. `/usr/share/doc-base/some_file' or `/etc/doc-base/documents/some_file'), and each <i>docid</i> should be the document identifier (Document identifiers are set in the `Document' field of the control file, and usually correspond to the package name.)</p>
<p>If <i>file</i> or <i>docid</i> equals `<b>-</b>' (the minus sign), the list of arguments is read from the standard input (each file name or document id in separate line).</p>
<dl> 
<dt><b>-i</b> <i>file</i> [<i>file</i> ...], <b>--install</b> <i>file</i> [<i>file</i> ...]</dt> 
<dd>Install the documentation described by the control file <i>file</i>.</dd> 
<dt><b>-r</b> <i>file</i> [<i>file</i> ...], <b>--remove</b> <i>file</i> [<i>file</i> ...]</dt> 
<dd>Remove the documentation identified by the control file <i>file</i>.</dd> 
<dt><b>-c</b> <i>file</i> [<i>file</i> ...], <b>--check</b> <i>file</i> [<i>file</i> ...]</dt> 
<dd>Check the control file <i>file</i> and display number of possible problems found. Use with <i>--verbose</i> to get the actual locations of errors and warnings. If <i>--rootdir</i> was also given, its argument will be prepended to names of the files given if the `Files' and `Index' fields of the <i>file</i>.</dd> 
<dt><b>-R</b>, <b>--remove-all</b></dt> 
<dd>De-register all registered documents.</dd> 
<dt><b>-I</b>, <b>--install-all</b></dt> 
<dd>(Re)register all documents from <i>/usr/share/doc-base</i> and <i>/etc/doc-base/documents</i>.</dd> 
<dt><b>-C</b>, <b>--install-changed</b></dt> 
<dd>Compare contents of <i>/usr/share/doc-base</i> and <i>/etc/doc-base/documents</i> directories with registered documents database and de-register any files that are missing and (re)register only changed or new files.</dd> 
<dt><b>-s</b> <i>docid</i> [<i>docid</i> ...], <b>--status</b> <i>docid</i> [<i>docid</i> ...]</dt> 
<dd>Display the status of the document identifier <i>docid</i>.</dd> 
<dt><b>-L</b> <i>docid</i> [<i>docid</i> ...], <b>--listfiles</b> <i>docid</i> [<i>docid</i> ...]</dt> 
<dd>Deprecated option. Does nothing.</dd> 
<dt><b>--dump-db</b> <i>dbname</i></dt> 
<dd>Dumps contents of internal databases, for debugging purposes. <i>dbname</i> can be either <b>files.db</b> or <b>status.db</b>.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show a short help message.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version information.</dd>
</dl> <h2>COMPATIBILITY ISSUES</h2>
<p>The following features were added in version 0.8.4, please make sure to add proper `<i>Conflicts</i>' or `<i>Depends</i>' lines if you would like to use them in your package's scripts:</p>
<ul> <li>support for passing more than one argument to the <b>-i</b> and <b>-r</b> actions,</li> <li>reading arguments from the standard input,</li> <li><b>-I</b>,<b>--install-all</b>, <b>-R</b>, <b>---remove-all</b>, <b>-c</b>, <b>--check</b> actions,</li> <li><b>-d</b>, <b>--debug</b>, <b>-h</b>, <b>--help</b> options.</li>
</ul>
<p>The <b>-C</b>, <b>--install-changed</b>, <b>--dump-db</b>, <b>-V</b>, <b>--version</b> options were added in 0.8.12.</p> <h2>FILES</h2>
<dl> 
<dt><i>/usr/share/doc-base/</i></dt> 
<dd>The location of doc-base control files provided by various packages.</dd> 
<dt><i>/etc/doc-base/documents/</i></dt> 
<dd>The location of doc-base control files provided by local administrator.</dd> 
<dt><i>/var/lib/doc-base/info/documents/</i></dt> 
<dd>The location of registered control files.</dd> 
<dt><i>/var/lib/doc-base/info/status.db</i></dt> 
<dd>Statuses of registered documents.</dd> 
<dt><i>/var/lib/doc-base/info/files.db</i></dt> 
<dd>Timestamps and documents ids of registered doc-base files.</dd>
</dl> <h2>BUGS</h2>
<p>See &lt;http://bugs.debian.org/doc-base&gt;.</p> <h2>SEE ALSO</h2>
<p><b>dhelp</b>(1), <b>doccentral</b>(1), <b>dochelp</b>(1), <b>dwww</b>(7), Debian doc-base Manual <i>/usr/share/doc/doc-base/doc-base.html/index.html</i></p> <h2>AUTHOR</h2>
<p>This program was originally written by Christian Schwarz &lt;schwarz@debian.org&gt;, for the Debian GNU/Linux system, and the next maintainer was Adam Di Carlo &lt;aph@debian.org&gt;. Robert Luberda &lt;robert@debian.org&gt; is currently maintaining and extending it.</p>
<p>This software was meant to be for the benefit of the entire Debian user and developer community. If you are interested in being involved with this software, please join the mailing list &lt;debian-doc@lists.debian.org&gt;.</p>

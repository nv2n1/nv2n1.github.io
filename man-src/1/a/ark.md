---

title: "ark(1)"
name: "ark"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ark/"
description: "ark – KDE archiving tool"
---

<p> ark &#8211; KDE archiving tool </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>ark</code> [<code>-b</code>] [<code>-a</code>] [<code>-e</code>] [<code>-c</code>] [<code>-f</code><i></dt>
<dd>suffix</i>] [<code>-p</code>] [<code>-t</code><i> file</i>] [<code>-d</code>] [<code>-o</code><i> directory</i>] [KDE Generic Options] [Qt(TM)&nbsp;Generic Options]</dd></dl>
<h2>DESCRIPTION</h2>
<p> Ark is a program for managing various compressed file formats within KDE. Archives can be viewed, extracted, created and modified with Ark. The program can handle various formats such as tar, gzip, bzip2, zip, rar (when the appropriate libraries or command-line programs are installed).</p>
<h2>OPERATION MODES</h2>
<p> Ark can be used either as a stand-alone GUI program as well as a command-line program in order to perform some specific tasks. </p>
<p> If invoked without the -b (&#8211;batch) or -c (&#8211;add) options, Ark is started as a normal GUI program. </p>
<p> When the -b (&#8211;batch) option is used, Ark can be used to extract the contents of one or more files directly from the command-line, without launching its GUI. </p>
<p> When the -c (&#8211;add) option is used, Ark prompts for files that should be added to a new archive or to an existing archive. </p>
<h2>OPTIONS</h2>
<p> <code>-d, --dialog</code></p>
<dl>
<dd> Show a dialog for specifying the options for a batch or add operation.</dd></dl>
<p> <code>-o, --destination </code><i>directory</i></p>
<dl>
<dd> Default the extraction directory to <i>directory</i>. If not passed, the current path is used.</dd></dl>
<h3>Options for adding files</h3>
<p> <code>-c, --add</code></p>
<dl>
<dd> Query the user for an archive filename and add specified files to it. Quit when finished.</dd></dl>
<p> <code>-t, --add-to </code><i>filename</i></p>
<dl>
<dd> Add the specified files to <i>filename</i>. Create archive if it does not exist. Quit when finished.</dd></dl>
<p> <code>-p, --changetofirstpath</code></p>
<dl>
<dd> Change the current directory to the first entry and add all other entries relative to this one.</dd></dl>
<p> <code>-f, --autofilename </code><i>suffix</i></p>
<dl>
<dd> Automatically choose a filename, with the selected <i>suffix</i> (for example rar, tar.gz, zip or any other supported types).</dd></dl>
<h3>Options for batch extraction</h3>
<p> <code>b, --batch</code></p>
<dl>
<dd> Use the batch interface instead of the usual dialog. This option is implied if more than one url is specified.</dd></dl>
<p> <code>-e, --autodestination</code></p>
<dl>
<dd> The destination argument will be set to the path of the first file supplied.</dd></dl>
<p> <code>-a, --autosubfolder</code></p>
<dl>
<dd> Archive contents will be read, and if detected to not be a single folder archive, a subfolder by the name of the archive will be created.</dd></dl>
<h2>EXAMPLES</h2>
<p> <code>ark</code><code>--batch</code><i>archive.tar.bz2</i></p>
<dl>
<dd> Will extract <i>archive.tar.bz2</i> into the current directory without showing any GUI.</dd></dl>
<p> <code>ark</code><code>-b</code><code>-d</code><i>archive.tar.bz2</i><i>archive2.zip</i></p>
<dl>
<dd> Will first show an extraction options dialog and then extract both <i>archive.tar.bz2</i> and <i>archive2.zip</i> into the directory chosen in the dialog.</dd></dl>
<p> <code>ark</code><code>--add-to</code><i>my-archive.zip</i><i>photo1.jpg</i><i>text.txt</i></p>
<dl>
<dd> Will create <i>my-archive.zip</i> if does not exist and then add <i>photo1.jpg</i> and <i>text.txt</i> to it.</dd></dl>
<h2>AUTHORS</h2>
<p> Ark is currently maintained by Harald Hvaal&lt;haraldhv [at] stud.ntnu.no&gt; and Raphael Kubo da Costa&lt;kubito [at] gmail.com&gt;. </p>
<p> This man page was first written by Lauri Watts&lt;lauri [at] kde.org&gt; in 2005 for KDE 3.4, and was later updated in 2009 by Raphael Kubo da Costa&lt;kubito [at] gmail.com&gt;.</p>
<h2>AUTHORS</h2>
<p> <code>Lauri Watts</code> &lt;lauri [at] kde.org&gt;</p>
<dl>
<dd> Author.</dd></dl>
<p> <code>Raphael Kubo da Costa</code> &lt;kubito [at] gmail.com&gt;</p>
<dl>
<dd> Author.</dd></dl>

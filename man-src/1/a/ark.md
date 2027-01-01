---

title: "ark(1)"
name: "ark"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ark/"
description: "ark – KDE archiving tool"
---

<p>ark – KDE archiving tool</p> <h2>SYNOPSIS</h2>
<pre><code>ark [-b] [-a] [-e] [-O] [-c] [-f suffix] [-p] [-t file] [-d] [-m] [-o directory] [KDE Frameworks Generic Options] [Qt(TM) Generic Options]</code></pre><h2>DESCRIPTION</h2>
<p>Ark is a program for managing various compressed file formats within KDE. Archives can be viewed, extracted, created and modified with Ark. The program can handle various formats such as tar, gzip, bzip2, zip, rar (when the appropriate libraries or command-line programs are installed).</p> <h2>OPERATION MODES</h2>
<p>Ark can be used either as a stand-alone GUI program as well as a command-line program in order to perform some specific tasks.</p>
<p>If invoked without the -b (--batch) or -c (--add) options, Ark is started as a normal GUI program.</p>
<p>When the -b (--batch) option is used, Ark can be used to extract the contents of one or more files directly from the command-line, without launching its GUI.</p>
<p>When the -c (--add) option is used, Ark prompts for files that should be added to a new archive or to an existing archive.</p> <h2>OPTIONS</h2>
<p><b>-d, --dialog</b></p>
<p>Show a dialog for specifying the options for a batch or add operation.</p>
<p><b>-m, --mimetypes</b></p>
<p>List supported MIME types.</p>
<p><b>-o, --destination </b><b></b><i>directory</i></p>
<p>Default the extraction directory to <i>directory</i>. If not passed, the current path is used.</p> <h3>Options for adding files</h3>
<p><b>-c, --add</b></p>
<p>Query the user for an archive filename and add specified files to it. Quit when finished.</p>
<p><b>-t, --add-to </b><b></b><i>filename</i></p>
<p>Add the specified files to <i>filename</i>. Create archive if it does not exist. Quit when finished.</p>
<p><b>-p, --changetofirstpath</b></p>
<p>Change the current directory to the first entry and add all other entries relative to this one.</p>
<p><b>-f, --autofilename </b><b></b><i>suffix</i></p>
<p>Automatically choose a filename, with the selected <i>suffix</i> (for example rar, tar.gz, zip or any other supported types).</p> <h3>Options for batch extraction</h3>
<p><b>-b, --batch</b></p>
<p>Use the batch interface instead of the usual dialog. This option is implied if more than one url is specified.</p>
<p><b>-e, --autodestination</b></p>
<p>The destination argument will be set to the path of the first file supplied.</p>
<p><b>-a, --autosubfolder</b></p>
<p>Archive contents will be read, and if detected to not be a single folder archive, a subfolder by the name of the archive will be created.</p>
<p><b>-O, --opendestination</b></p>
<p>Open the destination folder when the extraction is complete.</p> <h2>SEE ALSO</h2>
<p>More detailed user documentation is available from <b>help:/ark</b> (either enter this URL into Konqueror, or run <b></b><b>khelpcenter</b><b></b> <b></b><b></b><i>help:/ark</i>).</p>
<p>kf6options(7)</p>
<p>qt6options(7)</p> <h2>EXAMPLES</h2>
<p><b></b><b>ark</b><b> </b><b></b><b>--batch</b><b> </b><b></b><i>archive.tar.bz2</i></p>
<p>Will extract <i>archive.tar.bz2</i> into the current directory without showing any GUI.</p>
<p><b></b><b>ark</b><b> </b><b></b><b>-b</b><b> </b><b></b><b>-d</b><b> </b><b></b><i>archive.tar.bz2</i><b> </b><b></b><i>archive2.zip</i></p>
<p>Will first show an extraction options dialog and then extract both <i>archive.tar.bz2</i> and <i>archive2.zip</i> into the directory chosen in the dialog.</p>
<p><b></b><b>ark</b><b> </b><b></b><b>--add-to</b><b> </b><b></b><i>my-archive.zip</i><b> </b><b></b><i>photo1.jpg</i><b> </b><b></b><i>text.txt</i></p>
<p>Will create <i>my-archive.zip</i> if does not exist and then add <i>photo1.jpg</i> and <i>text.txt</i> to it.</p> <h2>MAINTAINERSHIP</h2>
<p>Ark is currently maintained by <b>Elvis Angelaccio</b> and <b>Ragnar Thomsen</b>.</p> <h2>AUTHORS</h2>
<p><b>Lauri Watts</b> &lt;lauri@kde.org&gt;</p>
<p>Initial version of Ark man page in 2005.</p>
<p><b>Raphael Kubo da Costa</b> &lt;rakuco@FreeBSD.org&gt;</p>
<p>Update of Ark man page in 2009.</p>
<p><b>Ragnar Thomsen</b> &lt;rthomsen6@gmail.com&gt;</p>
<p>Update of Ark man page in 2015 and 2016.</p>

---
title: "bbackupquery(8)"
name: "bbackupquery"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bbackupquery/"
description: "bbackupquery – Box Backup store query and file retrieval"
---

<p>bbackupquery – Box Backup store query and file retrieval</p> <h2>SYNOPSIS</h2>
<pre><code>bbackupquery [-q] [-c configfile] [command ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>bbackupquery</b> is the main way of interacting with the backup store from a Box Backup client machine. It supports both interactive and batch modes of operation.</p>
<p>It can be used to reviewing the status of a client machine's backup store, getting status from the store server. The main use is to retrieve files and directories when needed.</p>
<p><b>bbackupquery</b> supports interactive and batch modes of operation. Interactive mode allows for interaction with the server much like an interactive FTP client.</p>
<p>Batch mode is invoked by putting commands into the invocation of <b>bbackupquery</b>. Example:</p>
 <pre>bbackupquery &quot;list home-dirs&quot; quit</pre> <p>Note that commands that contain spaces are enclosed in double quotes. If the <b>quit</b> command is omitted, after the preceding commands are completed, <b>bbackupquery</b> will enter interactive mode.</p> <h2>OPTIONS</h2>
<p><b>-q</b></p>
<p>Quiet. Suppresses status output while running.</p>
<p><b>-c</b> <b>configfile</b></p>
<p>Use configfile instead of the default bbackupd.conf file. Can be a relative or full path.</p> <h2>COMMANDS</h2>
<p>The commands that can be used in bbackupquery are listed below.</p>
<p><b>help</b></p>
<p>Displays the basic help message, which gives information about the commands available in <b>bbackupquery</b>. Use the form <b>help command</b> to get help on a specific command.</p>
<p><b>quit</b></p>
<p>End the session with the store server, and quit bbackupquery.</p>
<p><b>cd</b> [options] <i>directory-name</i></p>
<p>Change directory. Options:</p><p><b>-d</b></p>
<p>consider deleted directories for traversal</p>
<p><b>-o</b></p>
<p>consider old versions of directories for traversal. This option should never be useful in a correctly formed store.</p> <p><b>lcd</b> <i>local-directory-name</i></p>
<p>Change directory on the client machine. To list the contents of the local directory, type <b>sh ls</b> (on Unix-like machines).</p>
<p><b>list</b> [options] [directory-name]</p>
<p>The list (or its synonym <b>ls</b>) command lists the content of the current, or specified, directory. The options are as follows:</p><p><b>-r</b></p>
<p>recursively list all files</p>
<p><b>-d</b></p>
<p>list deleted files and directories</p>
<p><b>-o</b></p>
<p>list old versions of files and directories</p>
<p><b>-I</b></p>
<p>don't display object IDs</p>
<p><b>-F</b></p>
<p>don't display flags</p>
<p><b>-t</b></p>
<p>show file modification time (and attr mod time, if the object has attributes).</p>
<p><b>-s</b></p>
<p>show file size in blocks used on server. Note that this is only a very approximate indication of local file size.</p> <p><b>ls</b> [options] [directory-name]</p>
<p>Synonym for <b>list</b>.</p>
<p><b>pwd</b></p>
<p>Print current directory, always relative to the backup store root.</p>
<p><b>sh</b> <i>shell-command</i></p>
<p>Everything after the sh is passed to a shell and run. All output from the command is displayed in the client.</p><p>Example: to list the contents of the current directory on the client machine type <b>sh ls</b>.</p> <p><b>compare -a</b></p>

<p><b>compare -l</b> <i>location-name</i></p>

<p><b>compare</b> <i>store-dir-name</i> <i>local-dir-name</i></p>
<p>Compare the current data in the store with the data on the disc. Please note that all the data will be downloaded from the store, so this can be a very lengthy process depending on the size of the store, and the size of the part you are comparing.</p><p>Options:</p>
<p><b>-a</b></p>
<p>compare all locations.</p>
<p><b>-l</b></p>
<p>compare one backup location as specified in the configuration file. This compares one of the top level store directories.</p>
<p><b>-c</b></p>
<p>set return code. The return code is set to the following values, if quit is the next command. So, if another command is run after the compare, the return code will not refer to the compare. This option is very useful for automating compares. Return code values:</p>
<p>•<b>1</b> -- no differences were found</p>

<p>•<b>2</b> -- differences were found</p>

<p>•<b>3</b> -- an error occured</p> <p><b>get</b> <i>object-filename</i> [local-filename]</p>

<p><b>get -i</b> <i>object-id</i> <i>local-filename</i></p>
<p>Gets a file from the store. Object is specified as the filename within the current directory. Local filename is optional. Ignores old and deleted files when searching the directory for the file to retrieve.</p><p>To get an old or deleted file, use the <b>-i</b> option and select the object as a hex object ID (first column in listing). The local filename must be specified.</p> <p><b>getobject</b> <i>object-id</i> <i>local-filename</i></p>
<p>Gets the object specified by the object id (in hex) and stores the raw contents in the local file specified. Note: This is only useful for debugging as it does not decode files from the stored format, which is encrypted and compressed.</p>
<p><b>restore</b> [-d] <i>directory-name</i> <i>local-directory-name</i></p>

<p><b>restore -r</b></p>
<p>Restores a directory to the local disc. The local directory specified must not exist (unless a previous restore is being restarted). The root cannot be restored -- restore locations individually.</p><p>Options:</p>
<p><b>-d</b></p>
<p>restore a deleted directory</p>
<p><b>-r</b></p>
<p>resume an interrupted restore</p>
<p>If a restore operation is interrupted for any reason, it can be restarted using the <b>-r</b> switch. Restore progress information is saved in a file at regular intervals during the restore operation to allow restarts.</p> <p><b>usage</b> [-m]</p>
<p>Show space used on the server for this account. Display fields:</p>
<p>•Used: Total amount of space used on the server</p>

<p>•Old files: Space used by old files</p>

<p>•Deleted files: Space used by deleted files</p>

<p>•Directories: Space used by the directory structure</p>
<dl> 
 
<dd> <p>When Used exceeds the soft limit, the server will start to remove old and deleted files until the usage drops below the soft limit. After a while, you should expect to see the usage stay at just below the soft limit. You only need more space if the space used by old and deleted files is near zero.</p> <p>The <b>-m</b> option displays output in machine-readable form.</p> </dd>
</dl> <h2>BUGS</h2>
<p>If you find a bug in Box Backup and you want to let us know about it, join the <i>mailing list</i>[1] and send us a description of the problem there.</p>
<p>To report a bug, give us at least the following information:</p>

<p>•The version of Box Backup you are running</p>

<p>•The platform you are running on (hardware and OS), for both client and server.</p>

<p>•If possible attach your config files (bbstored.conf, bbackupd.conf) to the bug report.</p>

<p>•Also attach any log file output that helps shed light on the problem you are seeing.</p>

<p>•And last but certainly not least, a description of what you are seeing, in as much detail as possible.</p> <h2>AUTHORS</h2>
<p>Ben Summers</p>
<p>Per Thomsen</p>
<p>James O'Gorman</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>mailing list</dd>
</dl>
<p>http://lists.warhead.org.uk/mailman/listinfo/boxbackup</p>

---

title: "refile(1)"
name: "refile"
section: "1"
letter: "r"
url: "/docs/linux/man/1-refile/"
description: "refile – file message in nmh folders"
---

<p>refile – file message in nmh folders</p> <h2>SYNOPSIS</h2>
<pre><code>refile [-help] [-version] [msgs] [-draft] [-link | -nolink] [-preserve | -nopreserve] [-retainsequences | -noretainsequences] [-unlink | -nounlink] [-src +folder] [-file file] [-rmmproc program] [-normmproc] +folder1 ...</code></pre><h2>DESCRIPTION</h2>
<p><b>refile</b> moves (see <i><a href="/docs/linux/man/1-mv/">mv</a></i>(1)) or links (see <i><a href="/docs/linux/man/1-ln/">ln</a></i>(1)) messages from a source folder into one or more destination folders.</p>
<p>If you think of a message as a sheet of paper, this operation is not unlike filing the sheet of paper (or copies) in file cabinet folders. When a message is filed, it is linked into the destination folder(s) if possible, and is copied otherwise. As long as the destination folders are all on the same file system, multiple filing causes little storage overhead. This facility provides a good way to cross-file or multiple-index messages. For example, if a message is received from Jones about the ARPA Map Project, the command</p>

<p>refile cur +jones +Map</p>
<p>would allow the message to be found in either of the two folders `jones' or `Map'.</p>
<p>You may specify the source folder using <b>-src</b> <i>+folder</i>. If this is not given, the current folder is used by default. If no message is specified, then `cur' is used by default.</p>
<p>The option <b>-file</b> <i>file</i> directs <b>refile</b> to use the specified file as the source message to be filed, rather than a message from a folder. Note that the file should be a validly formatted message, just like any other <b>nmh</b> message. It should <i>not</i> be in mail drop format (to convert a file in mail drop format to a folder of <b>nmh</b> messages, see <i><a href="/docs/linux/man/1-inc/">inc</a></i>(1)).</p>
<p>If a destination folder doesn't exist, <b>refile</b> will ask if you want to create it. A negative response will abort the file operation. If the standard input for <b>refile</b> is <i>not</i> a tty, then <b>refile</b> will not ask any questions and will proceed as if the user answered “yes” to all questions.</p>
<p>The option <b>-link</b> preserves the source folder copy of the message (i.e., it does an <i><a href="/docs/linux/man/1-ln/">ln</a></i>(1) rather than a <i><a href="/docs/linux/man/1-mv/">mv</a></i>(1)), whereas, <b>-nolink</b> (the default) deletes the filed messages from the source folder.</p>
<p>Normally when a message is refiled, for each destination folder it is assigned the number which is one above the current highest message number in that folder. Use of the <b>-preserve</b> switch will override this message renaming, and try to preserve the number of the message. If a conflict for a particular folder occurs when using the <b>-preserve</b> switch, then <b>refile</b> will use the next available message number which is above the message number you wish to preserve.</p>
<p>As message sequences are folder-specific, moving the message from the source folder removes it from all its sequences in that folder. <b>-retainsequences</b> adds it to those same sequences in the destination folder, creating any that don't exist. This adding does not apply for the “cur” sequence.</p>
<p>If <b>-link</b> is not specified (or <b>-nolink</b> is specified), the filed messages will be removed from the source folder. The default is to remove these messages by renaming them with a site-dependent prefix (usually a comma). Such files will then need to be removed in some manner after a certain amount of time. Many sites arrange for <b>cron</b> to remove these files once a day, so check with your system administrator.</p>
<p>Alternately, if you wish for <b>refile</b> to really remove the files representing these messages from the source folder, you can use the <b>-unlink</b> switch (not to be confused with the <b>-link</b> switch). But messages removed by this method cannot be later recovered.</p>
<p>If you prefer a more sophisticated method of `removing' the messages from the source folder, you can define the <b>rmmproc</b> profile component. For example, you can add a profile component such as</p>

<p>rmmproc: /home/coleman/bin/rmm_msgs</p>
<p>then <b>refile</b> will instead call the named program or script to handle the message files.</p>
<p>The user may specify <b>-rmmproc</b> <i>program</i> on the command line to override this profile specification. The <b>-normmproc</b> option forces the message files to be deleted by renaming or unlinking them as described above.</p>
<p>The <b>-draft</b> switch tells <b>refile</b> to file the &lt;mh-dir&gt;/draft.</p> <h2>FILES</h2>
<pre>^$HOME/.mh_profile~^The user profile</pre> <h2>PROFILE COMPONENTS</h2>
<pre>^Path:~^To determine the user's nmh directory
^Current-Folder:~^To find the default current folder
^Folder-Protect:~^To set mode when creating a new folder
^rmmproc:~^Program to delete the message</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-folder/">folder</a></i>(1), <i><a href="/docs/linux/man/5-mh-sequence/">mh-sequence</a></i>(5), <i><a href="/docs/linux/man/1-rmf/">rmf</a></i>(1), <i><a href="/docs/linux/man/1-rmm/">rmm</a></i>(1)</p> <h2>DEFAULTS</h2>
<pre>`<b>-src +folder</b>' defaults to the current folder
`<b>msgs</b>' defaults to cur
`<b>-nolink</b>'
`<b>-nounlink</b>'
`<b>-nopreserve</b>'
`<b>-noretainsequences</b>'</pre> <h2>CONTEXT</h2>
<p>If <b>-src</b> <i>+folder</i> is given, it will become the current folder. If neither <b>-link</b> nor `all' is specified, the current message in the source folder will be set to the last message specified; otherwise, the current message won't be changed.</p>
<p>If the “Previous-Sequence” profile entry is set, in addition to defining the named sequences from the source folder, <b>refile</b> will also define those sequences for the destination folders. See <i><a href="/docs/linux/man/5-mh-sequence/">mh-sequence</a></i>(5) for information concerning the previous sequence.</p> <h2>BUGS</h2>
<p>Since <b>refile</b> and <b>rmm</b> use your <i>rmmproc</i> to delete the message, the <i>rmmproc</i> must <i>not</i> call <b>refile</b> or <b>rmm</b> without specifying <b>-normmproc</b>, or you will create an infinite loop.</p>

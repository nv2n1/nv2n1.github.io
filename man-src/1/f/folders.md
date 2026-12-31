---

title: "folders(1)"
name: "folders"
section: "1"
letter: "f"
url: "/docs/linux/man/1-folders/"
description: "folder, folders – set/list current nmh folder/message"
---

<p>folder, folders – set/list current nmh folder/message</p> <h2>SYNOPSIS</h2>
<p>folder [-help] [-version] [+folder] [msg] [-all | -noall] [-create | -nocreate] [-fast | -nofast] [-header | -noheader] [-recurse | -norecurse] [-total | -nototal] [-list | -nolist] [-push | -pop] [-pack | -nopack] [-print | -noprint] [-verbose | -noverbose]</p><p>folders is equivalent to folder -all</p><h2>DESCRIPTION</h2>
<p>When <b>folder</b> is given the <b>-print</b> switch (the default), it lists: the current folder, the number of messages in it and their range (low-high), the folder's current message, and an indication of extra files, if any. For example:</p>
 <pre>inbox+	has  16 messages	(  3- 22);	cur=  5.</pre> <p>If a <i>+folder</i> and/or <i>msg</i> are specified, they will become the current folder and/or message. (When a <i>+folder</i> argument is given, this corresponds to a “cd” operation in the shell; when no <i>+folder</i> argument is given, this corresponds roughly to a “pwd” operation in the shell.) If <b>-noprint</b> is specified, a <i>+folder</i> and/or <i>msg</i> may still be specified to set the current folder and/or message, but the folder summary will not be printed.</p>
<p>If the specified (or default) folder doesn't exist, <b>folder</b> will ask the user if the folder should be created; when standard input is not a tty, the answer is assumed to be “yes”. The <b>-create</b> switch tells <b>folder</b> to create new folders without query. (This is an easy way to create an empty folder for later use.) Specifying <b>-nocreate</b> will cause <b>folder</b> to print an error message and exit without creating a folder.</p> <h3>Multiple Folders</h3>
<p>Specifying <b>-all</b> will produce a summary line for each top-level folder in the user's <b>nmh</b> directory, sorted alphabetically. (If <b>folder</b> is invoked by a name ending with “s” (e.g. <b>folders</b>), <b>-all</b> is assumed.) Specifying <b>-recurse</b> with <b>-all</b> will include a line for all sub-folders. These folders are all preceded by any read-only folders, which occur as “<i>atr-cur-</i>” entries in the user's <b>nmh</b> context. For example:</p>
 <pre>FOLDER	      # MESSAGES	RANGE	CUR     (OTHERS)
/var/work/folder	has  35 messages	( 1- 35);	cur=23.
/usr/bugs/Mail	has  82 messages	( 1-108);	cur=82.
ff	has  no messages.
inbox+	has  16 messages	( 3- 22);	cur= 5.
mh	has  76 messages	(15- 76);	cur=70.
notes	has   2 messages	( 1-  2);	cur= 1.
ucom	has 124 messages	( 1-124);	cur= 6; (others).
TOTAL = 339 messages in 7 folders</pre> <p>The “+” after <i>inbox</i> indicates that it is the current folder. The “(others)” indicates that the folder <i>ucom</i> contains files which aren't messages; these may either be sub-folders, or files that don't belong under the <b>nmh</b> file naming scheme.</p>
<p>The header is output if either the <b>-all</b> or <b>-header</b> switches are specified. It is suppressed by <b>-noheader</b>.</p>
<p>The folder and message totals are output if either the <b>-all</b> or <b>-total</b> switches are specified. They are suppressed by <b>-nototal</b>.</p>
<p>If <b>-fast</b> is given, only the folder name (or names, in the case of <b>-all</b>) will be listed. (This is faster because the folders need not be read.)</p>
<p>If a <i>+folder</i> is given with the <b>-all</b> switch, <b>folder</b> will, in addition to setting the current folder, list the top-level sub-folders for the current folder (with <b>-norecurse</b>) or list all sub-folders under the current folder recursively (with <b>-recurse</b>).</p>
<p>If <i>msg</i> is supplied, together with <i>+folder</i> or without <b>-all</b>, it will become the current message of <i>+folder</i> (if it had been supplied) or the current folder.</p>
<p>The <b>-recurse</b> switch lists each folder recursively, so its use effectively defeats the speed enhancement of <b>-fast</b>, since each folder must be searched for sub-folders. Nevertheless, the combination of these options is useful.</p> <h3>Compacting a Folder</h3>
<p>The <b>-pack</b> switch will compress the message names in the designated folders, removing holes in message numbering. The <b>-verbose</b> switch directs <b>folder</b> to tell the user the general actions it is taking to compress the folder.</p> <h3>The Folder Stack</h3>
<p>The <b>-push</b> switch directs <b>folder</b> to push the current folder onto the <i>folder-stack</i>, and make the <i>+folder</i> argument the current folder. If <i>+folder</i> is not given, the current folder and the top of the <i>folder-stack</i> are exchanged. This corresponds to the “pushd” operation in the shell.</p>
<p>The <b>-pop</b> switch directs <b>folder</b> to discard the top of the <i>folder-stack</i>, after setting the current folder to that value. No <i>+folder</i> argument is allowed. This corresponds to the “popd” operation in the shell. The <b>-push</b> and <b>-pop</b> switches are mutually exclusive: the last occurrence of either one overrides any previous occurrence of the other. The use of either of these switches also sets <b>-list</b>, by default.</p>
<p>The <b>-list</b> switch directs <b>folder</b> to list the <i>folder-stack</i>. No <i>+folder</i> argument is allowed. After a successful <b>-push</b> or <b>-pop</b>, the <b>-list</b> action is taken, unless a <b>-nolist</b> switch follows them on the command line. This corresponds to the “dirs” operation in the shell. The <b>-push</b>, <b>-pop</b>, and <b>-list</b> switches disable the default <b>-print</b> behavior.</p> <h2>FILES</h2>
<dl> 
<dt>$HOME/.mh_profile</dt> 
<dd>The user's profile.</dd>
</dl> <h2>PROFILE COMPONENTS</h2>
<dl> 
<dt>Path:</dt> 
<dd>To determine the user's nmh directory.</dd> 
<dt>Current-Folder:</dt> 
<dd>To find the default current folder.</dd> 
<dt>Folder-Protect:</dt> 
<dd>To set mode when creating a new folder.</dd> 
<dt>Folder-Stack:</dt> 
<dd>To determine the folder stack.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-mhpath/">mhpath</a></i>(1), <i><a href="/docs/linux/man/1-refile/">refile</a></i>(1), <i><a href="/docs/linux/man/1-rmf/">rmf</a></i>(1)</p> <h2>DEFAULTS</h2>
<dl> 
<dt>+folder</dt> 
<dd>The current folder.</dd> 
<dt>msg</dt> 
<dd>“none”</dd> 
<dt>-nofast</dt> 
 
<dt>-noheader</dt> 
 
<dt>-nototal</dt> 
 
<dt>-nopack</dt> 
 
<dt>-norecurse</dt> 
 
<dt>-noverbose</dt> 
 
<dt>-print</dt> 
<dd>is the default if none of <b>-list</b>, <b>-push</b>, or <b>-pop</b> are specified.</dd> 
<dt>-list</dt> 
<dd>is the default if <b>-push</b>, or <b>-pop</b> is specified.</dd>
</dl> <h2>CONTEXT</h2>
<p>If <i>+folder</i> and/or <i>msg</i> are given, they will become the current folder and/or message.</p> <h2>BUGS</h2>
<p>There is no way to restore the default behavior (to ask the user whether to create a non-existent folder) after <b>-create</b> or <b>-nocreate</b> is given.</p>

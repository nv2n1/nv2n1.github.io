---

title: "flists(1)"
name: "flists"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flists/"
description: "flist, flists – list the number of nmh messages in given sequences"
---

<p>flist, flists – list the number of nmh messages in given sequences</p> <h2>SYNOPSIS</h2>
<p>flist [-help] [-version] [+folder1 [+folder2 ...]] [-sequence name1 [-sequence name2 ...]] [-all | -noall] [-showzero | -noshowzero] [-recurse | -norecurse] [-fast | -nofast] [-alpha | -noalpha]</p><p>flists is equivalent to flist -all</p><h2>DESCRIPTION</h2>
<p><b>flist</b> is used to search a list of folders and display the number of messages in these folders that are in a given sequence or set of sequences (for example the “<i>unseen</i>” sequence). This is especially useful if you use some mechanism such as <b>slocal</b> or <b>procmail</b> (typically in conjunction with <b>rcvstore</b>) to pre-sort your mail into different folders before you view it.</p>
<p>By default, the command <b>flist</b> will search the current folder for the given sequence or sequences (usually “<i>unseen</i>”). If (possibly multiple) folders are specified on the command line with <i>+folder</i>, then all these folders are searched for the given sequence(s). <b>flist</b> will display for each folder searched, the number of messages in each of the specified sequences, and the total number of messages.</p>
<p>The <b>-sequence</b> switch specifies the sequence to which messages should belong. This switch may be given multiple times to specify multiple sequences. If it is not given, then the default is to search for all the sequences specified by the “<i>Unseen-Sequence</i>” profile component. For more details about sequences, read <i><a href="/docs/linux/man/5-mh-sequence/">mh-sequence</a></i>(5).</p>
<p>Typically, <b>flist</b> will produce a line for each sequence, for every folder that is searched, even those which do not contain any messages in the given sequence. Specifying <b>-noshowzero</b> will cause <b>flist</b> to print only those folder/sequence combinations where the folder has a non-zero number of messages in the given sequence.</p>
<p>If <b>-recurse</b> is given, then for each folder that is searched, <b>flist</b> will also recursively descend into those folders to search subfolders for the given sequence.</p>
<p>If <b>-fast</b> is given, only the names of the folders searched will be displayed, and <b>flist</b> will suppress all other output. If this option is used in conjunction with <b>-noshowzero</b>, then <b>flist</b> will only print the names of those folders searched that contain messages in in at least one of the specified sequences.</p> <h3>Multiple Folders</h3>
<p>If the <b>-all</b> switch is given (and no folders are specified with <i>+folder</i>), then <b>flist</b> will search all the folders in the top level of the users nmh directory. These folders are all preceded by the read-only folders, which occur as “<i>atr-cur-</i>” entries in the user's <b>nmh</b> context.</p>
<p>An example of the output of <b>flist</b> <b>-all</b> is:</p>
 <pre>/work/Mail  has  5 in sequence unseen (private); out of  46
inbox+      has 10 in sequence unseen          ; out of 153
junklist    has  0 in sequence unseen          ; out of  63
postmaster  has  1 in sequence unseen          ; out of   3</pre> <p>The “+” after <i>inbox</i> indicates that it is the current folder.</p>
<p>The “private” flag indicates that the given sequence for that folder is private. See <i><a href="/docs/linux/man/5-mh-sequence/">mh-sequence</a></i>(5) for details about private sequences.</p>
<p>If the option <b>-all</b> and <i>+folder</i> are both specified, then <b>flist</b> will search this folder, and all its first level subfolders for the given sequence. You may specify multiple folders in this way.</p>
<p>If <b>flist</b> is invoked by a name ending with “s” (e.g. <b>flists</b>), then the switch <b>-all</b> is assumed by default.</p>
<p>The sorting order for the listing is alphabetical (with <b>-alpha</b>), or in a priority order defined by the “<i>Flist-Order</i>” profile entry (with <b>-noalpha</b>). Each item in the “<i>Flist-Order</i>” is a folder name or a folder name pattern that uses * to match zero or more characters. Longer matching patterns have precedence over shorter matching patterns. For example:</p>
 <pre>Flist-Order: personal petproject mh* * admin *junk</pre> <p>This order puts a few interesting folders first, such as those with mail addressed to you personally, those about a pet project, and those about mh-related things. It places uninteresting folders at the end, and it puts everything else in the middle in alphabetical order.</p> <h2>FILES</h2>
<dl> 
<dt>$HOME/.mh_profile</dt> 
<dd>The user's profile.</dd>
</dl> <h2>PROFILE COMPONENTS</h2>
<dl> 
<dt>Path:</dt> 
<dd>To determine the user's nmh directory.</dd> 
<dt>mh-sequences:</dt> 
<dd>File that contains public sequences.</dd> 
<dt>Unseen-Sequence:</dt> 
<dd>The name of the unseen message sequence.</dd> 
<dt>Flist-Order:</dt> 
<dd>To sort folders by priority.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-folder/">folder</a></i>(1), <i><a href="/docs/linux/man/1-rcvstore/">rcvstore</a></i>(1), <i><a href="/docs/linux/man/1-slocal/">slocal</a></i>(1), <i><a href="/docs/linux/man/5-mh-sequence/">mh-sequence</a></i>(5)</p> <h2>DEFAULTS</h2>
<dl> 
<dt>-sequence</dt> 
<dd>The Unseen-Sequence profile entry.</dd> 
<dt>-showzero</dt> 
 
<dt>-noall</dt> 
 
<dt>-norecurse</dt> 
 
<dt>-noalpha</dt> 
 
<dt>-nofast</dt> 

</dl> <h2>CONTEXT</h2>
<p>If <i>+folder</i> is given, it will become the current folder. If multiple folders are given, the last one specified will become the current folder.</p>

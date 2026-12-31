---

title: "unseen(1)"
name: "unseen"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unseen/"
description: "new – report on nmh folders with new messages fnext – set current nmh folder to next folder with new messages fprev - set current nmh folder to previous folder with new messages unseen - scan any new messages in all..."
---

<p>new – report on nmh folders with new messages <br/> fnext - set current nmh folder to next folder with new messages <br/> fprev - set current nmh folder to previous folder with new messages <br/> unseen - scan any new messages in all nmh folders</p> <h2>SYNOPSIS</h2>
<p>new [-help] [-version] [sequences] [-mode mode] [-folders foldersfile]</p><p>fnext is equivalent to new -mode fnext</p><p>fprev is equivalent to new -mode fprev</p><p>unseen is equivalent to new -mode unseen</p><h2>DESCRIPTION</h2>
<p><b>new</b>, in its default mode, produces a one-line-per-folder listing of all folders which contain messages in the specified <i>sequences</i>, or in the sequence(s) listed in the profile entry “<i>Unseen-Sequence</i>”. Each line consists of the folder name, the total number of messages in the specified sequences, and a list of messages derived from the .mh_sequence file. For example:</p>
 <pre>foo     11.* 40-50
bar    380.  760-772 824-828
 total    391.</pre> <p>The `*' on foo indicates that it is the current folder. The last line shows the total number of messages in the desired sequences.</p>
<p><b>new</b> crawls the folder hierarchy recursively to find all folders, and prints them in lexicographic order. Override this behavior by providing a <i>foldersfile</i> containing the pre-sorted list of folders which <b>new</b> should check, one per line.</p>
<p>In <b>fnext</b> and <b>fprev</b> modes, <b>new</b> changes to the next or previous matching folder, respectively.</p>
<p>In <b>unseen</b> mode, <b>new</b> executes <b>scan</b> <i>sequences</i> for each matching folder.</p> <h2>FILES</h2>
<dl> 
<dt>$HOME/.mh_profile</dt> 
<dd>The user profile</dd>
</dl> <h2>PROFILE COMPONENTS</h2>
<dl> 
<dt>Path:</dt> 
<dd>To determine the user's nmh directory.</dd> 
<dt>Current-Folder:</dt> 
<dd>To find the default current folder.</dd> 
<dt>Unseen-Sequence:</dt> 
<dd>The name of the unseen message sequence.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-scan/">scan</a></i>(1), <i><a href="/docs/linux/man/5-mh-format/">mh-format</a></i>(5)</p>

---

title: "funionfs(1)"
name: "funionfs"
section: "1"
letter: "f"
url: "/docs/linux/man/1-funionfs/"
description: "funionfs – user-space directory concatenation."
---

<p> funionfs &#8211; user-space directory concatenation.</p>
<h2>SYNOPSIS</h2>
<p> <code>funionfs </code> <i>upper_dir mountpoint [ option ] &#8230;</i></p>
<h2>OPTIONS</h2>
<p>&nbsp;-o opt,[opt&#8230;]&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;mount options<br/>
&nbsp;-h&nbsp;&nbsp;&nbsp;&#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print help<br/>
&nbsp;-V&nbsp;&nbsp;&nbsp;&#8211;version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print version </p>
<p> Mount options include:<br/>
funionfs_debug&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print some debugging information<br/>
dirs=LIST&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;A colon separated list of directories<br/>
/branch1=rw&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;a directory in a read-write mode<br/>
/branch1&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;if no permission is specified, the branch<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;is in a read-write mode<br/>
/branch2=ro&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;a directory in a read-only mode<br/>
copyupuid=N&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;uid of the copied-up files&nbsp;(no default)<br/>
copyupgid=N&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;gid of the copied-up files&nbsp;(no default)<br/>
copyupmode=N&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;mode of the copied-up files&nbsp;(no default)<br/>
del_string=N&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;string to mark a deleted file(default:&nbsp;_DELETED~&nbsp;)<br/>
delete=TYPE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;specifies how funionfs deletes and renames<br/>
all&nbsp;(default)&nbsp;&nbsp;&nbsp;&nbsp;delete all objects in read-write branch&nbsp;(default)<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and add a whiteout file if objects exists in<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;read-only branches.<br/>
whiteout&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;only add a whiteout file in upper&nbsp;(rw)&nbsp;branch<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;or delete file in upper branch.<br/>
copyup=TYPE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;specifies how to manage attributes<br/>
preserve&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;preserve uid, gid and mode of object&nbsp;(default)<br/>
currentuser&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;the object owns to the user doing the operation<br/>
mounter&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;the object owns to the mounter </p>
<p> There is no implementation of -o delete and -o copyup for now. </p>
<p> You could use the mount command instead :<br/>
mount -t fuse funionfs#/upper_dir mountpoint&nbsp;[&nbsp;options&nbsp;] </p>
<p> If you want to name all directories in &#8216;-o dirs=&#8217;, then pass &quot;none&quot; as upper_dir </p>
<h2>DESCRIPTION</h2>
<p> <i>funionfs</i> concatenates directories mentioned in options (and <i>upper_dir</i> ) to <i>mountpoint. </i> Also, although some (but not all) of the directories are read-only, you still can write in resulting mounted directory. For example, if you have files <i>a/a </i> and <i>b/b </i> and mount mountpoint <i>r</i> with &quot;-o dirs=a=ro:b=ro:w=rw&quot;, then you will see files <i>r/a</i> and <i>r/b.</i> You will be able to write to them, and original files will remain intact (changes will go to <i>w</i> ). Note that it is impossible to have file with name ending by <i>del_string</i> value, if you create <i>r/a_DELETED~</i> in mentioned example, it will dissapear together with a.</p>
<h2>SEE ALSO</h2>
<p> The source..</p>
<h2>BUGS</h2>
<p> You cannot mount an overlay on / (the program that list the content of / will hang). This is probably due to a loop call of the fuse driver. There is no known solution for now. </p>
<p> Probably minor (or major) mistakes in not-so-frequent cases. </p>
<p> Not enough tested. </p>

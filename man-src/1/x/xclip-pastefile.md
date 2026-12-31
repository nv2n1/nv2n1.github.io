---

title: "xclip-pastefile(1)"
name: "xclip-pastefile"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xclip-pastefile/"
description: "xclip-copyfile, xclip-cutfile, xclip-pastefile – copy and move files via the X clipboard"
---

<p>xclip-copyfile, xclip-cutfile, xclip-pastefile – copy and move files via the X clipboard</p> <h2>SYNOPSIS</h2>
<p>xclip-copyfile [-p] FILES...</p><p>xclip-cutfile [-p] FILES...</p><p>xclip-pastefile</p><h2>DESCRIPTION</h2>
<p><b>xclip-copyfile</b> copies files into the X clipboard, recursing into directories.</p>
<p><b>xclip-cutfile</b> copies the files, but also deletes them afterwards.</p>
<dl> 
<dt><b>-p</b></dt> 
<dd>preserve path formation  </dd>
</dl>
<p><b>xclip-pastefile</b> pastes the files out of the clipboard</p> <h2>EXAMPLES</h2>
<p><b>Copying a file to a remote host</b></p>

<pre>[maggie.lkpg.cendio.se ~]$ echo &quot;A file created on ${HOSTNAME}&quot; &gt; file1
[maggie.lkpg.cendio.se ~]$ xclip-copyfile file1
[sofie.homeip.net ~/doc]$ xclip-pastefile
file1
[sofie.homeip.net ~/doc]$ cat file1
A file created on maggie.lkpg.cendio.se
<b>Copying an entire tree structure</b>
[sofie.homeip.net ~]$ xclip-copyfile doc
[maggie.lkpg.cendio.se ~/tmp]$ xclip-pastefile
doc/
doc/letter-mom-april.txt
doc/file1
doc/letter-dad-march.txt
<b>Copying files with preserved path information</b>
[maggie.lkpg.cendio.se ~]$ xclip-copyfile -p /etc/sysconfig/grub
tar: Removing leading `/' from member names
[sofie.homeip.net ~/tmp]$ xclip-pastefile
etc/sysconfig/grub
[sofie.homeip.net ~/tmp]$ ls etc/sysconfig/grub
etc/sysconfig/grub
<b>Moving files</b>
[sofie.homeip.net ~]$ ls letter-brother-may.txt
letter-brother-may.txt
[sofie.homeip.net ~]$ xclip-cutfile letter-brother-may.txt
[sofie.homeip.net ~]$ ls letter-brother-may.txt
ls: cannot access letter-brother-may.txt: No such file or directory
[sofie.homeip.net ~]$ cd doc
[sofie.homeip.net ~/doc]$ xclip-pastefile
letter-brother-may.txt
</pre> <h2>AUTHORS</h2>
<p>This manual page was written by Maximilian Gass &lt;mxey@cloudconnected.org&gt; for the Debian project. It may be used for everything else, of course.</p>

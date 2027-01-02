---
title: "bup-ftp(1)"
name: "bup-ftp"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bup-ftp/"
description: "bup-ftp – ftp-like client for navigating bup repositories"
---

<p>bup-ftp – ftp-like client for navigating bup repositories</p> <h2>SYNOPSIS</h2>
<pre><code>bup ftp</code></pre><h2>DESCRIPTION</h2>
<p>bup ftp is a command-line tool for navigating bup repositories. It has commands similar to the Unix <a href="/docs/linux/man/1-ftp/">ftp</a>(1) command. The file hierarchy is the same as that shown by bup-fuse(1) and bup-ls(1).</p>
<p>Note: if your system has the python-readline library installed, you can use the &lt;tab&gt; key to complete filenames while navigating your backup data. This will save you a lot of typing.</p> <h2>COMMANDS</h2>
<p>The following commands are available inside bup ftp:</p>
<dl> 
<dt>ls [-s] [-a] [<i>path</i>]</dt> 
<dd>print the contents of a directory. If no path argument is given, the current directory’s contents are listed. If -a is given, also include hidden files (files which start with a . character). If -s is given, each file is displayed with its hash from the bup archive to its left.</dd> 
<dt>cd <i>dirname</i></dt> 
<dd>change to a different working directory</dd> 
<dt>pwd</dt> 
<dd>print the path of the current working directory</dd> 
<dt>cat <i>filenames...</i></dt> 
<dd>print the contents of one or more files to stdout</dd> 
<dt>get <i>filename</i> <i>localname</i></dt> 
<dd>download the contents of <i>filename</i> and save it to disk as <i>localname</i>. If <i>localname</i> is omitted, uses <i>filename</i> as the local name.</dd> 
<dt>mget <i>filenames...</i></dt> 
<dd>download the contents of the given <i>filenames</i> and stores them to disk under the same names. The filenames may contain Unix filename globs (*, ?, etc.)</dd> 
<dt>help</dt> 
<dd>print a list of available commands</dd> 
<dt>quit</dt> 
<dd>exit the bup ftp client</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre>$ bup ftp
bup&gt; ls
mybackup/    yourbackup/
bup&gt; cd mybackup/
bup&gt; ls
2010-02-05-185507@   2010-02-05-185508@    latest@
bup&gt; cd latest/
bup&gt; ls
  (...etc...)
bup&gt; get myfile
Saving 'myfile'
bup&gt; quit
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>bup-fuse(1), bup-ls(1), bup-save(1), bup-restore(1)</p> <h2>BUP</h2>
<p>Part of the bup(1) suite.</p> <h2>AUTHORS</h2>
<p>Avery Pennarun <a href="mailto:apenwarr@gmail.com">apenwarr@gmail.com</a>.</p>

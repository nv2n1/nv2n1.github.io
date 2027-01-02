---
title: "mkc_install(1)"
name: "mkc_install"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkc_install/"
description: "install – install binaries"
---

<p>install – install binaries</p> <h2>SYNOPSIS</h2>
<pre><code>install -d [-o own] [-g grp] [-m mod] dir1 dir2 ... dirN
install [-cs] [-l flags] [-o own] [-g grp] [-m mod] file1 file2
install [-cs] [-l flags] [-o own] [-g grp] [-m mod] [files...] dir</code></pre><h2>DESCRIPTION</h2>
<p>The file(s) are copied to the target file or directory. If the destination is a directory, then the file is copied into directory with its original filename.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Copy the file. This is the default behavior; the flag is maintained for backwards compatibility only.</dd> 
<dt><b>-d</b></dt> 
<dd>Create directories. Missing parent directories are created as required.</dd> 
<dt><b>-g </b><i>group</i></dt> 
<dd>Specify a group.</dd> 
<dt><b>-l </b><i>linkflags</i></dt> 
<dd>Instead of copying the file make a link to the source. The type of the link is determined by the linkflags argument. Valid linkflags are: h (hard), s (symbolic).</dd> 
<dt><b>-m </b><i>mode</i></dt> 
<dd>Specify an alternative mode. The default mode is set to rwxr-xr-x (0755). The specified mode may be either an octal or symbolic value; see <a href="/docs/linux/man/1-chmod/">chmod</a>(1) for a description of possible mode values.</dd> 
<dt><b>-o </b><i>owner</i></dt> 
<dd>Specify an owner.</dd> 
<dt><b>-s</b></dt> 
<dd>install exec's the command <a href="/docs/linux/man/1-strip/">strip</a>(1) to strip binaries so that install can be portable over a large number of systems and binary types. If the environment variable STRIP is set, it is used as the <a href="/docs/linux/man/1-strip/">strip</a>(1) program.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>STRIP<b></b></dt> 
<dd>The program used to strip installed binaries when the -s option is used. If unspecified, strip is used.</dd>
</dl> <h2>EXIT STATUS</h2><p> The install utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>AUTHOR</h2>
<p>Aleksey Cheusov &lt;vle@gmx.net&gt;</p>

---
title: "symlinks(8)"
name: "symlinks"
section: "8"
letter: "s"
url: "/docs/linux/man/8-symlinks/"
description: "symlinks – symbolic link maintenance utility"
---

<p>symlinks – symbolic link maintenance utility</p> <h2>SYNOPSIS</h2>
<pre><code>symlinks [ -cdorstv ] dirlist</code></pre><h2>DESCRIPTION</h2>
<p><b>symlinks</b> is a useful utility for maintainers of FTP sites, CDROMs, and Linux software distributions. It scans directories for symbolic links and lists them on stdout, often revealing flaws in the filesystem tree.</p>
<p>Each link is output with a classification of <b>relative</b>, <b>absolute</b>, <b>dangling</b>, <b>messy</b>, <b>lengthy</b>, or <b>other_fs</b>.</p>
<p><b>relative</b> links are those expressed as paths relative to the directory in which the links reside, usually independent of the mount point of the filesystem.</p>
<p><b>absolute</b> links are those given as an absolute path from the root directory as indicated by a leading slash (/).</p>
<p><b>dangling</b> links are those for which the target of the link does not currently exist. This commonly occurs for <b>absolute</b> links when a filesystem is mounted at other than its customary mount point (such as when the normal root filesystem is mounted at /mnt after booting from alternative media).</p>
<p><b>messy</b> links are links which contain unnecessary slashes or dots in the path. These are cleaned up as well when <b>-c</b> is specified.</p>
<p><b>lengthy</b> links are links which use &quot;../&quot; more than necessary in the path (eg. /bin/vi → ../bin/vim) These are only detected when <b>-s</b> is specified, and are only cleaned up when <b>-c</b> is also specified.</p>
<p><b>other_fs</b> are those links whose target currently resides on a different filesystem from where symlinks was run (most useful with <b>-r</b> ).</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-c</i></dt> 
<dd>convert absolute links (within the same filesystem) to relative links. This permits links to maintain their validity regardless of the mount point used for the filesystem — a desirable setup in most cases. This option also causes any <b>messy</b> links to be cleaned up, and, if <b>-s</b> was also specified, then <b>lengthy</b> links are also shortened. Links affected by <b>-c</b> are prefixed with <b>changed</b> in the output.</dd> 
<dt><i>-d</i></dt> 
<dd>causes <b>dangling</b> links to be removed.</dd> 
<dt><i>-o</i></dt> 
<dd>fix links on other filesystems encountered while recursing. Normally, other filesystems encountered are not modified by symlinks.</dd> 
<dt><i>-r</i></dt> 
<dd>recursively operate on subdirectories within the same filesystem.</dd> 
<dt><i>-s</i></dt> 
<dd>causes <b>lengthy</b> links to be detected.</dd> 
<dt><i>-t</i></dt> 
<dd>is used to test for what <b>symlinks</b> would do if <b>-c</b> were specified, but without really changing anything.</dd> 
<dt><i>-v</i></dt> 
<dd>show all symbolic links. By default, <b>relative</b> links are not shown unless <b>-v</b> is specified.</dd>
</dl> <h2>BUGS</h2>
<p><b>symlinks</b> does not recurse or change links across filesystems.</p> <h2>AUTHOR</h2>
<p><b>symlinks</b> has been written by Mark Lord &lt;mlord@pobox.com&gt;, the original developer and maintainer of the IDE Performance Package for linux, the Linux IDE Driver subsystem, hdparm.</p>

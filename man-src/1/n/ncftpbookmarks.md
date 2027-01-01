---
title: "ncftpbookmarks(1)"
name: "ncftpbookmarks"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ncftpbookmarks/"
description: "ncftpbookmarks – full screen bookmarks editor for ncftp"
---

<p>ncftpbookmarks – full screen bookmarks editor for ncftp</p>
 <h2>SYNOPSIS</h2>
<pre><code>ncftpbookmarks</code></pre><h2>DESCRIPTION</h2>
<p><i>ncftpbookmarks</i> is a full-screen bookmark editor for the <i>File Transfer Protocol</i> client <i>ncftp</i>.</p>
<p><i>ncftp</i> can bookmark server name, login name and password of your favorite ftp servers. <i>ncftpbookmarks</i> is used to handle these bookmarks.</p>
<p>This full-screen editor can also be launched from the ncftp prompt with the <i>bookmarks</i> command.</p>
<p>While using <i>ncftpbookmarks</i>, the screen is divided into two parts. The left one gives a brief description of keyboard controls. The right one lists all existing bookmarks. Up and down arrows (or &quot;u&quot; and &quot;d&quot; keys) are used to move the cursor in this list. The &quot;x&quot; key is used to quit the editor. Other commands have to be typed in full (e.g. <i>/ed</i>, <i>/del</i>).</p>
 <h2>FILES</h2>
<dl> 
<dt>$HOME/.ncftp/bookmarks</dt> 
<dd>Saves bookmark and host information.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Mike Gleason, NcFTP Software (mgleason@ncftp.com).</p>
<p>This man page was written by Nicolas Duboc (nicolas@duboc.net) for the Debian distribution of the ncftp package.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-ncftp/">ncftp</a></i>(1)</p>

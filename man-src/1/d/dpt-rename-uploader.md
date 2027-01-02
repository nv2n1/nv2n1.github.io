---
title: "dpt-rename-uploader(1)"
name: "dpt-rename-uploader"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpt-rename-uploader/"
description: "dpt-rename-uploader – handle maintainer email changes"
---

<p>dpt-rename-uploader – handle maintainer email changes</p> <h2>SYNOPSIS</h2>
<p>dpt rename-uploader full name old email new email</p><p>To be run from git/packages directory.</p><h2>DESCRIPTION</h2>
<p><b>dpt rename-uploader</b> walks over all package directories and changes any occurrences of author's old email address in <i>debian/control</i> and <i>debian/copyright</i> with their new email address. It is handy when an uploader became a Debian Developer and wants to use their me@debian.org address.</p>
<p>A suitable entry is added to <i>debian/changelog</i>, but nothing is committed.</p>
<p>Repositories with uncommitted changes are not touched and a warning is issued.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright: 2009, Ryan Niebur &lt;ryan@debian.org&gt;</p>
<dl> 
<dt>2010, 2012, 2014 Salvatore Bonaccorso carnil@debian.org</dt> 
 
<dt>2011, gregor herrmann gregoa@debian.org</dt> 
 
<dt>2012, Nathan Handler nhandler@ubuntu.com</dt> 

</dl>
<p>License: Artistic or GPL-1+</p>

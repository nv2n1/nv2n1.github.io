---

title: "update-mime-database(1)"
name: "update-mime-database"
section: "1"
letter: "u"
url: "/docs/linux/man/1-update-mime-database/"
description: "update-mime-database – a program to build the Shared MIME-Info database cache"
---

<p>update-mime-database – a program to build the Shared MIME-Info database cache</p>
 <h2>SYNOPSIS</h2>
<pre><code>update-mime-database -h | -v | [ -V |
    -n ] MIME-DIR</code></pre><h2>DESCRIPTION</h2>
<p><b>update-mime-database</b> is a program which is responsible for updating the shared mime-info cache according to the system described in the <a href="http://www.freedesktop.org/wiki/Specifications/shared-mime-info-spec">Shared MIME-Info Database specification</a> from the X Desktop Group.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Print out a command summary.</dd> 
<dt><b>-v</b></dt> 
<dd>Print out the version information.</dd> 
<dt><b>-V</b></dt> 
<dd>Be verbose.</dd> 
<dt><b>-n</b></dt> 
<dd>Only update if <b>MIME-DIR</b>/packages/ or a file in that directory is newer than <b>MIME-DIR</b>/version. This is useful for package pre- and post-installation scripts.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><b>MIME-DIR</b></dt> 
<dd>This is the directory for which <b>update-mime-database</b> should rebuild the cache. Mandatory if none of the options is provided.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Filip Van Raemdonck (mechanix@debian.org) wrote this manpage for the Debian GNU/Linux project, but it may be used by others.</p>
 <h2>LICENCE</h2>
<p>Copyright (C) 2002 Thomas Leonard. <br/> You may redistribute copies of <b>update-mime-database</b> under the terms of the GNU General Public License.</p>

---
title: "updatedb.findutils(1)"
name: "updatedb-findutils"
section: "1"
letter: "u"
url: "/docs/linux/man/1-updatedb-findutils/"
description: "updatedb – update a file name database"
---

<p>updatedb – update a file name database</p> <h2>SYNOPSIS</h2>
<pre><code>updatedb [options]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents the GNU version of <b>updatedb</b>, which updates file name databases used by GNU <b>locate</b>. The file name databases contain lists of files that were in particular directory trees when the databases were last updated. The file name of the default database is determined when <b>locate</b> and <b>updatedb</b> are configured and installed. The frequency with which the databases are updated and the directories for which they contain entries depend on how often <b>updatedb</b> is run, and with which arguments.</p>
<p>In networked environments, it often makes sense to build a database at the root of each filesystem, containing the entries for that filesystem. <b>updatedb</b> is then run for each filesystem on the fileserver where that filesystem is on a local disk, to prevent thrashing the network. Users can select which databases <b>locate</b> searches using an environment variable or command line option; see <b><a href="/docs/linux/man/1-locate/">locate</a></b>(1). Databases cannot be concatenated together.</p>
<p>The <b>LOCATE02</b> database format was introduced in GNU findutils version 4.0 in order to allow machines with different byte orderings to share the databases. GNU <b>locate</b> can read both the old and <b>LOCATE02</b> database formats, though support for the old pre-4.0 database format will be removed shortly.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--findoptions='<i>-option1 -option2...</i>'</b></dt> 
<dd>Global options to pass on to <b>find</b>. The environment variable <b>FINDOPTIONS</b> also sets this value. Default is none.</dd> 
<dt><b>--localpaths='<i>path1 path2...</i>'</b></dt> 
<dd>Non-network directories to put in the database. Default is /.</dd> 
<dt><b>--netpaths='<i>path1 path2...</i>'</b></dt> 
<dd>Network (NFS, AFS, RFS, etc.) directories to put in the database. The environment variable <b>NETPATHS</b> also sets this value. Default is none.</dd> 
<dt><b>--prunepaths='<i>path1 path2...</i>'</b></dt> 
<dd>Directories to not put in the database, which would otherwise be. Remove any trailing slashes from the path names, otherwise <b>updatedb</b> won't recognise the paths you want to omit (because it uses them as regular expression patterns). The environment variable <b>PRUNEPATHS</b> also sets this value. Default is /tmp /usr/tmp /var/tmp /afs.</dd> 
<dt><b>--prunefs='<i>path...</i>'</b></dt> 
<dd>File systems to not put in the database, which would otherwise be. Note that files are pruned when a file system is reached; any file system mounted under an undesired file system will be ignored. The environment variable <b>PRUNEFS</b> also sets this value. Default is <i>nfs NFS proc</i>.</dd> 
<dt><b>--output=<i>dbfile</i></b></dt> 
<dd>The database file to build. Default is system-dependent. In Debian GNU/Linux, the default is /var/cache/locate/locatedb.</dd> 
<dt><b>--localuser=<i>user</i></b></dt> 
<dd>The user to search non-network directories as, using <b><a href="/docs/linux/man/1-su/">su</a></b>(1). Default is to search the non-network directories as the current user. You can also use the environment variable <b>LOCALUSER</b> to set this user.</dd> 
<dt><b>--netuser=<i>user</i></b></dt> 
<dd>The user to search network directories as, using <b><a href="/docs/linux/man/1-su/">su</a></b>(1). Default is <b>daemon</b>. You can also use the environment variable <b>NETUSER</b> to set this user.</dd> 
<dt><b>--dbformat=F</b></dt> 
<dd>Create the database in format F. The default format is called LOCATE02. Alternatively the <b>slocate</b> format is also supported. When the <b>slocate</b> format is in use, the database produced is marked as having security level 1. If you want to build a system-wide <b>slocate</b> database, you may want to run <b>updatedb</b> as root.</dd> 
<dt><b>--version</b></dt> 
<dd>Print the version number of <b>updatedb</b> and exit.</dd> 
<dt><b>--help</b></dt> 
<dd>Print a summary of the options to <b>updatedb</b> and exit.</dd>
</dl> <h2>BUGS</h2>
<p>The <b>updatedb</b> program correctly handles filenames containing newlines, but only if the system's sort command has a working <i>-z</i> option. If you suspect that <b>locate</b> may need to return filenames containing newlines, consider using its <i>--null</i> option.</p> <h2>REPORTING BUGS</h2>
<p>GNU findutils online help: &lt;https://www.gnu.org/software/findutils/#get-help&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p>
<p>Report any other issue via the form at the GNU Savannah bug tracker:</p>
<p>&lt;https://savannah.gnu.org/bugs/?group=findutils&gt;</p><p>General topics about the GNU findutils package are discussed at the <i>bug-findutils</i> mailing list:</p><p>&lt;https://lists.gnu.org/mailman/listinfo/bug-findutils&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1994–2026 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-find/">find</a></b>(1), <b><a href="/docs/linux/man/1-locate/">locate</a></b>(1), <b><a href="/docs/linux/man/1-xargs/">xargs</a></b>(1), <b>locatedb</b>(5)</p>
<p>Full documentation &lt;https://www.gnu.org/software/findutils/updatedb&gt; <br/> or available locally via: <b>info updatedb</b></p>

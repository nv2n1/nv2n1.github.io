---
title: "svn-backup-dumps(1)"
name: "svn-backup-dumps"
section: "1"
letter: "s"
url: "/docs/linux/man/1-svn-backup-dumps/"
description: "svn-backup-dumps – Create dumpfiles to backup a subversion repository."
---

<p>svn-backup-dumps – Create dumpfiles to backup a subversion repository.</p> <h2>SYNOPSIS</h2>
<pre><code>svn-backup-dumps &lt;repos&gt; &lt;dumpdir&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>svn-backup-dumps</b> creates dumpfiles from a subversion repository. It is intended for use in cron jobs and post-commit hooks.</p>
<p>The basic modes of operation are:</p>
<ul> <li>Create a full dump (revisions 0 to HEAD)</li> <li>Create incremental dump containing at most N revisions.</li> <li>Create incremental single-revision dumps (for use in post-commit).</li>
</ul>
<p>Dumpfiles are named in the format <i>basename</i>.<i>rev</i>.svndmp or <i>basename</i>.<i>rev</i>.<i>rev</i>.svndmp, where <i>basename</i> is the repository directory name, and the <i>rev</i> arguments are the first and last revision numbers represented in the dumpfile, zero-padded to 6 digits.</p>
<p>Optionally, <b>svn-backup-dumps</b> can compress dumpfiles with <b>gzip</b> or <b>bzip2</b>, and can transfer them to another host using FTP or SMB (using <b>smbclient</b>).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>Show program's version number and exit.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this help message and exit.</dd> 
<dt><b>-b</b></dt> 
<dd>Compress the dump using <b>bzip2</b>.</dd> 
<dt><b>--deltas</b></dt> 
<dd>This is passed through to <b>svnadmin dump</b>.</dd> 
<dt><b>-c</b><i> count</i></dt> 
<dd>Maximum number of revisions per dumpfile.</dd> 
<dt><b>-o</b></dt> 
<dd>Overwrite files.</dd> 
<dt><b>-O</b></dt> 
<dd>Overwrite all files.</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet.</dd> 
<dt><b>-r</b><i> rev</i></dt> 
<dd>Specify a single-revision dumpfile.</dd>
</dl>
<p><b>-t</b> ftp:<i>host</i>:<i>user</i>:<i>password</i>:<i>path</i></p>
<dl> 
<dt><b>-t</b> smb:<i>share</i>:<i>user</i>:<i>password</i>:<i>path</i></dt> 
<dd>Transfer dumps to another machine using the FTP or SMB protocols. <i>path</i> is where to store the dumpfiles on the remote server; any occurrence of <i>%r</i> in the path is replaced by the repository name. Support for &quot;smb:&quot; requires the <b>smbclient</b> program.</dd> 
<dt><b>-z</b></dt> 
<dd>Compress the dump using <b>gzip</b>.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To create a full dump of all revisions of a repository <i>/srv/svn/foo</i> in the directory <i>/var/backup/svn</i>:</p>
<p>svn-backup-dumps /srv/svn/foo /var/backup/svn</p>
<p>The dumpfile will be named <i>src.000000-NNNNNN.svndmp.gz</i> where <i>NNNNNN</i> is the head revision number.</p>
<p>To create incremental dumps containing at most 1000 revisions:</p>
<p>svn-backup-dumps --deltas -z -c 1000 /srv/svn/foo /var/backup/svn</p>
<p>If the youngest revision is 2923, it creates the following files:</p>
<dl> 
 
<dd>foo.000000-000999.svndmp.gz</dd> 
 
<dd>foo.001000-001999.svndmp.gz</dd> 
 
<dd>foo.002000-002923.svndmp.gz</dd>
</dl>
<p>If run again, later, when the youngest revision is 3045, it creates these two files:</p>
<dl> 
 
<dd>foo.002000-002999.svndmp.gz</dd> 
 
<dd>foo.003000-003045.svndmp.gz</dd>
</dl>
<p>Note that it does not remove the redundant file foo.002000-002923.svndmp.gz.</p>
<p>To create incremental single-revision dumps from a post-commit hook:</p>
<p>svn-backup-dumps -r $rev $repos /var/backups/svn</p>
<p>where <i>$rev</i> and <i>$repos</i> are variables previously set in the post-commit script from its command line. The dumpfile name will be in the form <i>foo.000352.svndmp</i>.</p>
<p>To send the dumpfiles to the SMB share <i>\\ERNEST </i> in a directory <i>\svn\foo</i> with user <i>svnuser</i> and password <i>w0rth1ng</i>:</p>
<dl> 
 
<dd>svn-backup-dumps -t &quot;smb://ERNEST/BACKUPS:svnuser:w0rth1ng:svn/%r /srv/svn/foo /tmp/tmpbackup</dd>
</dl>
<p>Note that the <i>%r</i> in the path is replaced by the repository name <b>foo</b>. Note also that a local backup directory is required, at present, even when using the <b>-t</b> option.</p> <h2>AUTHOR</h2>
<p>Voluntary contributions made by many individuals. Copyright © 2006 CollabNet.</p>

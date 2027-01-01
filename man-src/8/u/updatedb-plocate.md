---
title: "updatedb.plocate(8)"
name: "updatedb-plocate"
section: "8"
letter: "u"
url: "/docs/linux/man/8-updatedb-plocate/"
description: "updatedb – update a database for plocate"
---

<p>updatedb – update a database for plocate</p>
 <h2>SYNOPSIS</h2>
<pre><code>updatedb [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p><b>updatedb</b> creates or updates a database used by <b><a href="/docs/linux/man/1-locate/">locate</a></b>(1). If the database already exists, its data is reused to avoid rereading directories that have not changed.</p>
<p><b>updatedb</b> is usually run daily from a <b>systemd.timer</b>(8) to update the default database.</p>
 <h2>EXIT STATUS</h2>
<p><b>updatedb</b> returns with exit status 0 on success, 1 on error.</p>
 <h2>OPTIONS</h2>
<p>The <b>PRUNE_BIND_MOUNTS</b>, <b>PRUNEFS</b>, <b>PRUNENAMES</b> and <b>PRUNEPATHS</b> variables, which are modified by some of the options, are documented in detail in <b><a href="/docs/linux/man/5-updatedb-conf/">updatedb.conf</a></b>(5).</p>

<dl> 
<dt><b>-f</b>, <b>--add-prunefs</b><b> </b><i>FS</i></dt> 
<dd>Add entries in white-space-separated list <i>FS</i> to <b>PRUNEFS</b>.  </dd> 
<dt><b>-n</b>, <b>--add-prunenames</b><b> </b><i>NAMES</i></dt> 
<dd>Add entries in white-space-separated list <i>NAMES</i> to <b>PRUNENAMES</b>.  </dd> 
<dt><b>-e</b>, <b>--add-prunepaths</b><b> </b><i>PATHS</i></dt> 
<dd>Add entries in white-space-separated list <i>PATHS</i> to <b>PRUNEPATHS</b>.  </dd> 
<dt><b>--add-single-prunepath</b><b> </b><i>PATH</i></dt> 
<dd>Add <i>PATH</i> to <b>PRUNEPATHS</b>. Note that this is currently the only way to add a path with a space in it.  </dd> 
<dt><b>-U</b>, <b>--database-root</b> <i>PATH</i></dt> 
<dd>Store only results of scanning the file system subtree rooted at <i>PATH</i> to the generated database. The whole file system is scanned by default. <p><b><a href="/docs/linux/man/1-locate/">locate</a></b>(1) outputs entries as absolute path names which don't contain symbolic links, regardless of the form of <i>PATH</i>.</p>  </dd> 
<dt><b>--debug-pruning</b></dt> 
<dd>Write debugging information about pruning decisions to standard error output.  </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Write a summary of the available options to standard output and exit successfully.  </dd> 
<dt><b>-o</b>, <b>--output</b> <i>FILE</i></dt> 
<dd>Write the database to <i>FILE</i> instead of using the default database.  </dd> 
<dt><b>--config-file</b> <i>FILE</i></dt> 
<dd>Read configuration from <i>FILE</i> instead of the default configuration file. Command-line options still override settings from the file. <p>See <b><a href="/docs/linux/man/5-updatedb-conf/">updatedb.conf</a></b>(5) for the configuration file format.</p>  </dd> 
<dt><b>--prune-bind-mounts</b> <i>FLAG</i></dt> 
<dd>Set <b>PRUNE_BIND_MOUNTS</b> to <i>FLAG</i>, overriding the configuration file.  </dd> 
<dt><b>--prunefs</b> <i>FS</i></dt> 
<dd>Set <b>PRUNEFS</b> to <i>FS</i>, overriding the configuration file.  </dd> 
<dt><b>--prunenames</b> <i>NAMES</i></dt> 
<dd>Set <b>PRUNENAMES</b> to <i>NAMES</i>, overriding the configuration file.  </dd> 
<dt><b>--prunepaths</b> <i>PATHS</i></dt> 
<dd>Set <b>PRUNEPATHS</b> to <i>PATHS</i>, overriding the configuration file.  </dd> 
<dt><b>-l</b>, <b>--require-visibility</b> <i>FLAG</i></dt> 
<dd>Set the “require file visibility before reporting it” flag in the generated database to <i>FLAG</i>. <p>If <i>FLAG</i> is <b>0</b> or <b>no</b>, or if the database file is readable by &quot;others&quot; or it is not owned by <b>plocate</b>, <b><a href="/docs/linux/man/1-locate/">locate</a></b>(1) outputs the database entries even if the user running <b><a href="/docs/linux/man/1-locate/">locate</a></b>(1) could not have read the directory necessary to find out the file described by the database entry.</p> <p>If <i>FLAG</i> is <b>1</b> or <b>yes</b> (the default), <b><a href="/docs/linux/man/1-locate/">locate</a></b>(1) checks the permissions of parent directories of each entry before reporting it to the invoking user. To make the file existence truly hidden from other users, the database group is set to <b>plocate</b> and the database permissions prohibit reading the database by users using other means than <b><a href="/docs/linux/man/1-locate/">locate</a></b>(1), which is set-gid <b>plocate</b>.</p> <p>Note that the visibility flag is checked only if the database is owned by <b>plocate</b> and it is not readable by &quot;others&quot;.</p>  </dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Output path names of files to standard output, as soon as they are found.  </dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Write information about the version and license of <b>locate</b> on standard output and exit successfully.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To create a private plocate database as a user other than <b>root</b>, run</p>
<p><b>updatedb -l 0 -o</b> <i>db_file</i> <b>-U</b> <i>source_directory</i></p><p>Note that all users that can read <i>db_file</i> can get the complete list of files in the subtree of <i>source_directory</i>.</p> <h2>FILES</h2>
<dl> 
<dt><b>/etc/updatedb.conf</b></dt> 
<dd>The default configuration file. See <b><a href="/docs/linux/man/5-updatedb-conf/">updatedb.conf</a></b>(5). Uses exactly the same format as the one used by <b><a href="/docs/linux/man/1-mlocate/">mlocate</a></b>(1)'s updatedb, so they can be shared.  </dd> 
<dt><b>/var/lib/plocate/plocate.db</b></dt> 
<dd>The database updated by default.  </dd>
</dl> <h2>SECURITY</h2>
<p>Databases built with <b>--require-visibility no</b> allow users to find names of files and directories of other users, which they would not otherwise be able to do.</p>
 <h2>AUTHOR</h2>
<p>Miloslav Trmac &lt;mitr@redhat.com&gt;</p>
<p>Steinar H. Gunderson &lt;steinar+plocate@gunderson.no&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-locate/">locate</a></b>(1), <b><a href="/docs/linux/man/5-updatedb-conf/">updatedb.conf</a></b>(5)</p>

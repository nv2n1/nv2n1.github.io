---

title: "rancid-cvs(1)"
name: "rancid-cvs"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rancid-cvs/"
description: "rancid-cvs – initialize CVS, Subversion or git and rancid group files and directories"
---

<p>rancid-cvs – initialize CVS, Subversion or git and rancid group files and directories</p> <h2>SYNOPSIS</h2>
<pre><code>rancid-cvs [-V] [-f config_file] [group [group ...]]</code></pre><h2>DESCRIPTION</h2>
<p><b>rancid-cvs</b> creates the directories and <b><a href="/docs/linux/man/5-router-db/">router.db</a></b>(5) for each rancid group and handles the revision control system (CVS, Subversion or git) set-up in the location defined by the <i>CVSROOT</i> in <b><a href="/docs/linux/man/5-rancid-conf/">rancid.conf</a></b>(5). It must be run after the initial installation and whenever a rancid group is added. If <i>CVSROOT</i> is a URL, <b>rancid-cvs</b> will not initialize the repository, the user must do this themselves.</p>
<p><b>rancid-cvs</b> reads <b><a href="/docs/linux/man/5-rancid-conf/">rancid.conf</a></b>(5) to configure itself, then proceeds with the initialization. First of the CVS, Subversion or git repository, if necessary, and then for each of the rancid groups listed on the command-line or those in the variable <i>LIST_OF_GROUPS</i> from <b><a href="/docs/linux/man/5-rancid-conf/">rancid.conf</a></b>(5), if the argument is omitted.</p>
<p>Running <b>rancid-cvs</b> for groups which already exist will not cause problems. If the group's directory already exists, the import into the revision control system will be skipped, and if it's <b><a href="/docs/linux/man/5-router-db/">router.db</a></b>(5) already exists, it will not be altered.</p>
<p>The command-line options are as follows:</p>
<dl> 
<dt><b>-V</b></dt> 
<dd>Prints package name and version strings.</dd> 
<dt><b>-f group_config_file</b></dt> 
<dd>Specify an alternative rancid.conf. The global rancid.conf file is read by <b>rancid-run.</b></dd>
</dl>
<p>The best method for adding groups is by adding the group name to <i>LIST_OF_GROUPS</i> in <b><a href="/docs/linux/man/5-rancid-conf/">rancid.conf</a></b>(5), then run <b>rancid-cvs.</b> <b>Do not create the directories manually, allow rancid-cvs to do it.</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cvs/">cvs</a></b>(1), <b><a href="/docs/linux/man/1-git/">git</a></b>(1), <b><a href="/docs/linux/man/5-rancid-conf/">rancid.conf</a></b>(5), <b><a href="/docs/linux/man/5-router-db/">router.db</a></b>(5), <b><a href="/docs/linux/man/1-svn/">svn</a></b>(1)</p> <h2>CAVEATS</h2>
<p>In the case of git, the groups are not exactly imported into the repository, rather a new repository is created for it, due to the way that git handles, what it calls, sparse checkouts. Instead, each group is a separate repository under the <b>CVSROOT</b> directory.</p>

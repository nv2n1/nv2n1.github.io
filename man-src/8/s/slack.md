---
title: "slack(8)"
name: "slack"
section: "8"
letter: "s"
url: "/docs/linux/man/8-slack/"
description: "slack – Sysadmin's lazy autoconfiguration kit"
---

<p>slack – Sysadmin's lazy autoconfiguration kit</p>
 <h2>SYNOPSIS</h2>
<pre><code>slack [option ...] [role ...]</code></pre><h2>DESCRIPTION</h2>
<p>slack is a master command which coordinates the activities of its backends, which variously:</p>

<ul> <li>determine the list of roles to be installed on this server</li> <li>create a local cached copy of the role files from the central repository</li> <li>merge file trees from subroles into a single, unified tree</li> <li>install files onto the local filesystem</li> <li>run scripts before and after installation  </li>
</ul>
<p>Options you give to slack will be generally passed along to the backends where relevant.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a usage statement.</dd> 
<dt><b>--version</b></dt> 
<dd>Print the version and exit.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Increase verbosity. Can be specified multiple times.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Don't be verbose (Overrides previous uses of --verbose).</dd> 
<dt><b>-C</b>, <b>--config FILE</b></dt> 
<dd>Use the specfied FILE for configuration instead of the default, <i>/etc/slack.conf</i>.</dd> 
<dt><b>-s</b>, <b>--source DIR</b></dt> 
<dd>Source directory for slack files</dd> 
<dt><b>-e</b>, <b>--rsh COMMAND</b></dt> 
<dd>Remote shell for rsync</dd> 
<dt><b>-c</b>, <b>--cache DIR</b></dt> 
<dd>Local cache directory for slack files</dd> 
<dt><b>-t</b>, <b>--stage DIR</b></dt> 
<dd>Local staging directory for slack files</dd> 
<dt><b>-r</b>, <b>--root DIR</b></dt> 
<dd>Root destination for slack files</dd> 
<dt><b>--no-sync</b></dt> 
<dd>Skip the slack-sync step (useful if you're pushing stuff into the CACHE outside slack).</dd> 
<dt><b>--no-files</b></dt> 
<dd>Don't install any files in ROOT, but tell rsync to print what it would do.</dd> 
<dt><b>--no-scripts</b></dt> 
<dd>Don't run scripts</dd> 
<dt><b>-n</b>, <b>--dry-run</b></dt> 
<dd>Same as --no-files --no-scripts (CACHE, STAGE will still be updated)</dd> 
<dt><b>--role-list</b></dt> 
<dd>Role list for <b>slack-getroles</b>(8).</dd> 
<dt><b>-b</b>, <b>--backup</b></dt> 
<dd>Make backups of existing files in ROOT that are overwritten. This option defaults to on if it is not set to 0 in a config file or disabled with --nobackup on the command line.</dd> 
<dt><b>--backup-dir</b></dt> 
<dd>Put backups from the <b>--backup</b> option into this directory.</dd> 
<dt><b>-H</b>, <b>--hostname HOST</b></dt> 
<dd>Pretend to be running on HOST, instead of the name given by <a href="/docs/linux/man/2-gethostname/">gethostname</a>(2).</dd> 
<dt><b>--preview MODE</b></dt> 
<dd>Do a diff of scripts and files before running them. MODE can be one of 'simple' or 'prompt' (See PREVIEW MODES, below).</dd> 
<dt><b>--diff PROG</b></dt> 
<dd>Use this diff program for previews.</dd> 
<dt><b>--sleep TIME</b></dt> 
<dd>Randomly sleep between 1 and TIME seconds before starting operations. Useful in crontabs.  </dd>
</dl> <h2>PREVIEW MODES</h2>
<p>Preview functionality is new in slack 0.14.0. I haven't quite worked out how things will work, so this usage is somewhat subject to change in future versions. I thought I would try it this way and see how people like it.</p>
<p>In 'simple' mode, after syncing and staging the files directory, slack will present a diff of the files and scripts. In this mode, slack will not run the preinstall or fixfiles scripts, and because of this, it may provide some false output about permissions changes to files.</p>
<p>In 'prompt' mode, after syncing and staging the files directory, slack will diff the script directory. If there are differences, slack will present them to you and ask you if you want to continue. If you say no, it will exit. If you say yes, it will stage the scripts directory, run the preinstall and fixfiles scripts, and then diff the files in the stage with those in the root. If there are differences, slack will present them to you and ask you if you want to continue. If you say no, it will exit. If you say yes, it will install the files and run the postinstall script.</p>
<p>So, the 'simple' mode is easy to use, and will be accurate if you don't use fixfiles. The 'prompt' mode will be accurate if you use fixfiles, but requires some interaction.</p>
<p>Why can't we just have one mode that works with fixfiles and requires no interaction? Well, that would require slack to understand what your free-form fixfiles executable was going to do, which would either require some kind of universe simulator or would require you to write your fixfiles in a less free-form way, which would make slack less like slack.</p>
 <h2>EXAMPLES</h2>
<p>To install all the roles configured in the role list for a server:</p>
<p>slack</p>
<p>To install a specific role:</p>
<p>slack <i>rolename</i></p>
<p>To test a new role before checking in the changes:</p>
<p>slack --source <i>user</i>@<i>workstation</i>:/home/<i>user</i>/.../slack <i>rolename</i></p>
<p>To avoid killing your master server when calling from cron:</p>
<p>slack --sleep 3600</p>

 <h2>FILES</h2>
<p><i>/etc/slack.conf</i></p> <h2>SEE ALSO</h2>
<p><b>slack.conf</b>(5), <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1)</p>

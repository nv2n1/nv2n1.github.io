---

title: "tla(1)"
name: "tla"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tla/"
description: "tla – arch command line client tool"
---

<p> tla &#8211; arch command line client tool</p>
<h2>SYNOPSIS</h2>
<p> <code>tla</code> <i>command</i> [ <i>command_options</i> ]<br/>
 <code>tla</code> <i>command</i> [-h|&#8211;help|-H]<br/>
 <code>tla</code> [-h|&#8211;help|-H|-V|&#8211;version]</p>
<h2>DESCRIPTION</h2>
<p> <code>tla</code> is an implementation of <code>arch.</code> </p>
<p> <code>arch</code> is a version control system, which allows you to keep old versions of files and directories (usually source code), keep a log of who, when, and why changes occurred, etc., like SVN, CVS, or RCS. </p>
<p> <code>arch</code> has a number of advantages compared to competing systems. Among these are:<br/>
&nbsp;</p>
<h3>Works on Whole Trees</h3>
<p> <code>arch</code> keeps track of whole trees &#8212; not just individual files. For example, if you change many files in a tree, <code>arch</code> can record all of those changes as a group rather than file-by-file; if you rename files or reorganize a tree, <code>arch</code> can record those tree arrangements along with your changes to file contents. </p>
<h3>Changeset Oriented</h3>
<p> <code>arch</code> doesn&#8217;t simply &quot;snapshot&quot; your project trees. Instead, <code>arch</code> associates each revision with a particular changeset: a description of exactly what has changed. <code>arch</code> provides changeset oriented commands to help you review changesets, merge trees by applying changesets, examine the history of a tree by asking what changesets have been applied to it, and so forth. </p>
<h3>Fully Distributed</h3>
<p> <code>arch</code> doesn&#8217;t rely on a central repository. For example, there is no need to give write access to a project&#8217;s archive to all significant contributors. Instead, each contributor can have their own archive for their work. <code>arch</code> seamlessly operates across archive boundaries.</p>
<h2>COMMAND OVERVIEW</h2>
<h3>Help</h3>
<dl>
<dt><code>tla help [options]</code></dt>
<dd> provide help with arch </dd>
</dl>
<h3>User Commands</h3>
<dl>
<dt><code>tla my-id [options] [id]</code></dt>
<dd> print or change your id </dd>
<dt><code>tla my-default-archive [options] [archive]</code></dt>
<dd> print or change your default archive </dd>
<dt><code>tla register-archive [options] [archive] location</code></dt>
<dd> change an archive location registration </dd>
<dt><code>tla archive-register [options] [archive] location</code></dt>
<dd> change an archive location registration </dd>
<dt><code>tla whereis-archive [options] archive</code></dt>
<dd> print an archive location registration </dd>
<dt><code>tla archives [options] [search regular expression]</code></dt>
<dd> report registered archives and their locations </dd>
</dl>
<h3>Project Tree Commands</h3>
<dl>
<dt><code>tla init-tree [options] [[archive]/version]</code></dt>
<dd> initialize a new project tree </dd>
<dt><code>tla tree-root [options] [dir]</code></dt>
<dd> find and print the root of a project tree </dd>
<dt><code>tla tree-version [options] [dir]</code></dt>
<dd> print the default version for a project tree </dd>
<dt><code>tla tree-id [options] [dir]</code></dt>
<dd> Print the tree identifier for a project tree </dd>
<dt><code>tla tree-revision [options] [dir]</code></dt>
<dd> Print the tree identifier for a project tree </dd>
<dt><code>tla set-tree-version [options] [archive]/version</code></dt>
<dd> set the default version for a project tree </dd>
<dt><code>tla undo [options] [revision] [-- file &#8230;]</code></dt>
<dd> undo and save changes in a project tree </dd>
<dt><code>tla redo [options] [changeset]</code></dt>
<dd> redo changes in project tree </dd>
<dt><code>tla changes [options] [revision] [-- limit&#8230;]</code></dt>
<dd> report about local changes in a project tree </dd>
<dt><code>tla file-diff [options] file [revision]</code></dt>
<dd> show local changes to a file </dd>
<dt><code>tla diff [options] [revision] [-- files&#8230;]</code></dt>
<dd> report about local changes in a project tree </dd>
<dt><code>tla export [options] [revision] dir </code></dt>
<dd> export all or some of a tree revision </dd>
</dl>
<h3>Project Tree Inventory Commands</h3>
<dl>
<dt><code>tla inventory [options] [--] [dir]*</code></dt>
<dd> inventory a source tree </dd>
<dt><code>tla tree-lint [options] [dir]</code></dt>
<dd> audit a source tree </dd>
<dt><code>tla lint [options] [dir]</code></dt>
<dd> audit a source tree </dd>
<dt><code>tla id [options] file &#8230;</code></dt>
<dd> report the inventory id for a file </dd>
<dt><code>tla id-tagging-method [options] [method]</code></dt>
<dd> print or change a project tree id tagging method </dd>
<dt><code>tla add [options] file &#8230;</code></dt>
<dd> add an explicit inventory id </dd>
<dt><code>tla add-id [options] file &#8230;</code></dt>
<dd> add an explicit inventory id </dd>
<dt><code>tla delete-id [options] file &#8230;</code></dt>
<dd> remove an explicit inventory id </dd>
<dt><code>tla move-id [options] from to</code></dt>
<dd> move an explicit inventory id </dd>
<dt><code>tla touch [options] file &#8230;</code></dt>
<dd> add an explicit inventory id, touching the file. </dd>
<dt><code>tla rm [options] file&#8230;</code></dt>
<dd> remove a file (or dir, or symlink) and its explicit inventory tag </dd>
<dt><code>tla mv [options] from to OR from1 from2 &#8230; dir</code></dt>
<dd> move a file (or dir, or symlink) and its explicit inventory tag </dd>
<dt><code>tla explicit-default [options] [TAG-PREFIX]</code></dt>
<dd> print or modify default ids </dd>
<dt><code>tla default-id [options] [TAG-PREFIX]</code></dt>
<dd> print or modify default ids </dd>
<dt><code>tla id-tagging-defaults [options]</code></dt>
<dd> print the default =tagging-method contents </dd>
</dl>
<h3>Patch Set Commands</h3>
<dl>
<dt><code>tla changeset [options] ORIG MOD DEST [files]</code></dt>
<dd> compute a whole-tree changeset </dd>
<dt><code>tla mkpatch [options] ORIG MOD DEST [files]</code></dt>
<dd> compute a whole-tree changeset </dd>
<dt><code>tla apply-changeset [options] CHANGESET [TARGET]</code></dt>
<dd> apply a whole-tree changeset </dd>
<dt><code>tla dopatch [options] CHANGESET [TARGET]</code></dt>
<dd> apply a whole-tree changeset </dd>
<dt><code>tla show-changeset [options] [dir]</code></dt>
<dd> generate a report from a changeset </dd>
</dl>
<h3>Archive Transaction Commands</h3>
<dl>
<dt><code>tla make-archive [options] name location</code></dt>
<dd> create a new archive directory </dd>
<dt><code>tla archive-create [options] name location</code></dt>
<dd> create a new archive directory </dd>
<dt><code>tla archive-setup [options] [version &#8230;]</code></dt>
<dd> create new categories, branches and versions </dd>
<dt><code>tla make-category [options] category</code></dt>
<dd> create a new archive category </dd>
<dt><code>tla make-branch [options] branch</code></dt>
<dd> create a new archive branch </dd>
<dt><code>tla make-version [options] version</code></dt>
<dd> create a new archive version </dd>
<dt><code>tla import [options] [[archive]/version]</code></dt>
<dd> archive a full-source base-0 revision </dd>
<dt><code>tla commit [options] [[archive]/version] [-- file &#8230;]</code></dt>
<dd> archive a changeset-based revision </dd>
<dt><code>tla get [options] revision [dir]</code></dt>
<dd> construct a project tree for a revision </dd>
<dt><code>tla get-changeset [options] revision [dir]</code></dt>
<dd> retrieve a changeset from an archive </dd>
<dt><code>tla lock-revision [options] revision</code></dt>
<dd> lock (or unlock) an archive revision </dd>
<dt><code>tla archive-mirror [options] [from [to] [limit]]</code></dt>
<dd> update an archive mirror </dd>
</dl>
<h3>Archive Commands</h3>
<dl>
<dt><code>tla abrowse [options] [limit]</code></dt>
<dd> print an outline describing archive contents </dd>
<dt><code>tla rbrowse [options] [[ARCHIVE_NAME/]LIMIT_REGEX]</code></dt>
<dd> print an outline describing an archive&#8217;s contents </dd>
<dt><code>tla categories [options] [archive]</code></dt>
<dd> list the categories in an archive </dd>
<dt><code>tla branches [options] [category]</code></dt>
<dd> list the branches in an archive category </dd>
<dt><code>tla versions [options] [branch]</code></dt>
<dd> list the versions in an archive branch </dd>
<dt><code>tla revisions [options] [version]</code></dt>
<dd> list the revisions in an archive version </dd>
<dt><code>tla ancestry [options] [revision]</code></dt>
<dd> display the ancestory of a revision </dd>
<dt><code>tla ancestry-graph [options] [revision]</code></dt>
<dd> display the ancestory of a revision </dd>
<dt><code>tla cat-archive-log [options] revision</code></dt>
<dd> print the contents of an archived log entry </dd>
<dt><code>tla cacherev [options] [revision]</code></dt>
<dd> cache a full source tree in an archive </dd>
<dt><code>tla cachedrevs [options] [version]</code></dt>
<dd> list cached revisions in an archive </dd>
<dt><code>tla uncacherev [options] revision [dir]</code></dt>
<dd> remove a cached full source tree from an archive </dd>
<dt><code>tla archive-meta-info [options] item-name</code></dt>
<dd> report meta-info from an archive </dd>
<dt><code>tla archive-snapshot [options] dir [limit]</code></dt>
<dd> update an archive snapshot </dd>
<dt><code>tla archive-version [options]</code></dt>
<dd> list the archive-version in an archive </dd>
<dt><code>tla archive-fixup [options]</code></dt>
<dd> fix ancillary files in an archive </dd>
</dl>
<h3>Patch Log Commands</h3>
<dl>
<dt><code>tla make-log [options] [version]</code></dt>
<dd> initialize a new log file entry </dd>
<dt><code>tla log-versions [options]</code></dt>
<dd> list patch log versions in a project tree </dd>
<dt><code>tla add-log-version [options] [archive]/version</code></dt>
<dd> add a patch log version to a project tree </dd>
<dt><code>tla remove-log-version [options] [archive]/version</code></dt>
<dd> remove a version&#8217;s patch log from a project tree </dd>
<dt><code>tla logs [options] [[archive]/version &#8230;]</code></dt>
<dd> list patch logs for a version in a project tree </dd>
<dt><code>tla cat-log [options] revision-spec</code></dt>
<dd> print the contents of a project tree log entry </dd>
<dt><code>tla changelog [options] [[archive]/version]</code></dt>
<dd> generate a ChangeLog from a patch log </dd>
<dt><code>tla log-for-merge [options] [[archive]/version]</code></dt>
<dd> generate a log entry body for a merge </dd>
<dt><code>tla merges [options] INTO [FROM]</code></dt>
<dd> report where two branches have been merged </dd>
<dt><code>tla new-merges [options] [[archive]/version]</code></dt>
<dd> list tree patches new to a version </dd>
</dl>
<h3>Multi-project Configuration Commands</h3>
<dl>
<dt><code>tla build-config [options] config</code></dt>
<dd> instantiate a multi-project config </dd>
<dt><code>tla cat-config [options] config</code></dt>
<dd> output information about a multi-project config </dd>
</dl>
<h3>Commands for Branching and Merging</h3>
<dl>
<dt><code>tla tag [options] SOURCE-REVISION TAG-VERSION</code></dt>
<dd> create a continuation revision </dd>
<dt><code>tla branch [options] [SOURCE] BRANCH</code></dt>
<dd> create a continuation revision </dd>
<dt><code>tla switch [options] [package]</code></dt>
<dd> change the working trees version </dd>
<dt><code>tla update [options] [version/revision]</code></dt>
<dd> update a project tree </dd>
<dt><code>tla replay [options] [version/revision&#8230;]</code></dt>
<dd> apply revision changesets to a project tree </dd>
<dt><code>tla star-merge [options] [FROM]</code></dt>
<dd> merge mutually merged branches </dd>
<dt><code>tla apply-delta [options] FROM(REVISION|DIR) TO(REVISION|DIR)</code></dt>
<dd> compute a changeset between any two trees or revisions and apply it to a project tree </dd>
<dt><code>tla missing [options] [version]</code></dt>
<dd> print patches missing from a project tree </dd>
<dt><code>tla join-branch [options] version</code></dt>
<dd> add a version as an ancestor of a project tree </dd>
<dt><code>tla sync-tree [options] revision</code></dt>
<dd> unify a project tree&#8217;s patch-log with a given revision </dd>
<dt><code>tla delta [options] (REVISION|TREE)-A (REVISION|TREE)-B [DESTDIR]</code></dt>
<dd> compute a changeset (or diff) between any two trees or revisions </dd>
</dl>
<h3>Local Cache Commands</h3>
<dl>
<dt><code>tla changes [options] [revision] [-- limit&#8230;]</code></dt>
<dd> report about local changes in a project tree </dd>
<dt><code>tla file-diff [options] file [revision]</code></dt>
<dd> show local changes to a file </dd>
<dt><code>tla file-find [options] file [revision]</code></dt>
<dd> find given version of file </dd>
<dt><code>tla pristines [options] [limit]</code></dt>
<dd> list pristine trees in a project tree </dd>
<dt><code>tla lock-pristine [options] revision</code></dt>
<dd> lock (or unlock) a pristine tree </dd>
<dt><code>tla add-pristine [options] revision</code></dt>
<dd> ensure that a project tree has a particular pristine revision </dd>
<dt><code>tla find-pristine [options] revision</code></dt>
<dd> find and print the path to a pristine revision </dd>
</dl>
<h3>Revision Library Commands</h3>
<dl>
<dt><code>tla my-revision-library [options] [dir]</code></dt>
<dd> print or change your revision library path </dd>
<dt><code>tla library-dir [options] [dir]</code></dt>
<dd> print or change your revision library path </dd>
<dt><code>tla library-config [options] library-dir</code></dt>
<dd> configure parameters of a revision library </dd>
<dt><code>tla library-find [options] revision</code></dt>
<dd> find and print the location of a revision in the revision library </dd>
<dt><code>tla library-add [options] revision</code></dt>
<dd> add a revision to the revision library </dd>
<dt><code>tla library-remove [options] revision</code></dt>
<dd> remove a revision from the revision library </dd>
<dt><code>tla library-archives [options]</code></dt>
<dd> list the archives in your revision library </dd>
<dt><code>tla library-categories [options] [archive]</code></dt>
<dd> list the categories in your revision library </dd>
<dt><code>tla library-branches [options] [category]</code></dt>
<dd> list the branches in a library category </dd>
<dt><code>tla library-versions [options] [branch]</code></dt>
<dd> list the versions in a library branch </dd>
<dt><code>tla library-revisions [options] [version]</code></dt>
<dd> list the revisions in a library version </dd>
<dt><code>tla library-log [options] revision</code></dt>
<dd> output a log message from the revision library </dd>
<dt><code>tla library-file [options] file revision</code></dt>
<dd> find a file in a revision library </dd>
</dl>
<h3>Published Revisions Commands</h3>
<dl>
<dt><code>tla grab [options] location</code></dt>
<dd> grab a published revision </dd>
</dl>
<h3>Miscellaneous Scripting Support</h3>
<dl>
<dt><code>tla parse-package-name [options] name</code></dt>
<dd> parse a package name </dd>
<dt><code>tla valid-package-name [options] name</code></dt>
<dd> test a package name for validity </dd>
<dt><code>tla escape [--unescaped] string</code></dt>
<dd> print strings in escaped or unescaped form </dd>
</dl>
<h2>HELP</h2>
<h3>tla help</h3>
<p> <code>provide help with arch</code> </p>
<p> <code>Usage:</code> tla help [options] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-b, &#8211;basic&nbsp;&nbsp;&nbsp;&nbsp;Display basic commands only<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit. </p>
<p> This command prints a list of the available commands. </p>
<p> To see just a list of the options to a particular command, use: </p>
<p>&nbsp;tla&nbsp;$cmd -h </p>
<p> (where $cmd is the name of the command). For additional explanation about a given command, use: </p>
<p>&nbsp;tla&nbsp;$cmd -H </p>
<h2>USER COMMANDS</h2>
<h3>tla my-id</h3>
<p> <code>print or change your id</code> </p>
<p> <code>Usage:</code> tla my-id [options] [id] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-e, &#8211;errname&nbsp;&nbsp;specify program name for errors<br/>
&nbsp;&nbsp;-u, &#8211;uid&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print only the UID portion of the ID </p>
<p> With no argument print your arch id. </p>
<p> With an argument, record ID-STRING as your id in ~/.arch-params/=id </p>
<p> Your id is recorded in various archives and log messages as you use arch. It must consist entirely of printable characters and fit on one line. By convention, it should have the form of an email address, as in this example: </p>
<p>&nbsp;&nbsp;Jane Hacker&nbsp;&lt;jane.hacker [at] gnu.org&gt; </p>
<p> The portion of an id string between &lt; and &gt; is called your uid. arch sometimes uses your uid as a fragment when generating unique file names. </p>
<p> The option -u (&#8211;uid) causes only the uid part of your id string to be printed. </p>
<h3>tla my-default-archive</h3>
<p> <code>print or change your default archive</code> </p>
<p> <code>Usage:</code> tla my-default-archive [options] [archive] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;-e, &#8211;errname&nbsp;&nbsp;specify program name for errors<br/>
&nbsp;&nbsp;-d, &#8211;delete&nbsp;&nbsp;&nbsp;unspecify your default archive<br/>
&nbsp;&nbsp;-s, &#8211;silent&nbsp;&nbsp;&nbsp;suppress reassuring messages </p>
<p> With no argument, and without -d, print the name of your default archive. </p>
<p> With an argument, record ARCHIVE as your default archive in ~/.arch-params/=default-archive </p>
<p> With the option -d (&#8211;delete) and no argument, ensure that you do not have a default archive set in ~/.arch-params. </p>
<p> Your default archive is determined this way: </p>
<p> If the option -A (&#8211;archive) is given and not empty, that archive is the default (which makes this script useful for processing a -A argument that was passed to another script). </p>
<p> If -A is not given, but ~/.arch-params/=default-archive exists and is not empty, that is your default archive. </p>
<p> Otherwise, your default archive is the name of the local archive rooted at the argument to -R (&#8211;root) or specified in the environment variable ARCHROOT. </p>
<p> If no default archive can be found by any of these means, the program exits with status 1, printing an error message unless the -s (&#8211;silent) option is given. </p>
<h3>tla register-archive</h3>
<p> <code>change an archive location registration</code> </p>
<p> <code>Usage:</code> tla register-archive [options] [archive] location </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-f, &#8211;force&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;overwrite existing location<br/>
&nbsp;&nbsp;&#8211;present-ok&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;return 0 even if archive exists<br/>
&nbsp;&nbsp;-d, &#8211;delete&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;delete archive registration </p>
<p> Record the location of ARCHIVE. </p>
<p> With -d, remove the registration of a previously registered archive. When accompanied by -f, override permissions on the registration file and don&#8217;t complain if the archive is not registered. </p>
<p> A LOCATION should be either a directory name or a distant URL. </p>
<p> When registering a new archive, if no ARCHIVE&#8217;s name is passed on the command line, then the archive&#8217;s name will be read automatically from the archive&#8217;s meta data. </p>
<p> Archive locations are stored in ~/.arch-params/=locations. </p>
<p> You must register the location of a remote archive before you access it. It is not strictly necessary to register the locations of local archives (you can always specify their location using command line arguments and/or environment variables), but registering local archive locations is recommend (for simplicity). </p>
<h3>tla archive-register</h3>
<p> <code>(alias for register-archive)</code> </p>
<p> <code>Usage:</code> tla archive-register [options] [archive] location </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-f, &#8211;force&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;overwrite existing location<br/>
&nbsp;&nbsp;&#8211;present-ok&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;return 0 even if archive exists<br/>
&nbsp;&nbsp;-d, &#8211;delete&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;delete archive registration </p>
<p> Record the location of ARCHIVE. </p>
<p> With -d, remove the registration of a previously registered archive. When accompanied by -f, override permissions on the registration file and don&#8217;t complain if the archive is not registered. </p>
<p> A LOCATION should be either a directory name or a distant URL. </p>
<p> When registering a new archive, if no ARCHIVE&#8217;s name is passed on the command line, then the archive&#8217;s name will be read automatically from the archive&#8217;s meta data. </p>
<p> Archive locations are stored in ~/.arch-params/=locations. </p>
<p> You must register the location of a remote archive before you access it. It is not strictly necessary to register the locations of local archives (you can always specify their location using command line arguments and/or environment variables), but registering local archive locations is recommend (for simplicity). </p>
<h3>tla whereis-archive</h3>
<p> <code>print an archive location registration</code> </p>
<p> <code>Usage:</code> tla whereis-archive [options] archive </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit. </p>
<p> Print the registered location of an archive. </p>
<p> Usually the archive must have been previously registered with &quot;tla register-archive&quot;. </p>
<p> As a special exception, the the archive is not registered, but is the name of the archive rooted at the location given with the option -R (&#8211;root) or in the environment variable ARCHROOT then print that root directory. </p>
<h3>tla archives</h3>
<p> <code>report registered archives and their locations</code> </p>
<p> <code>Usage:</code> tla archives [options] [search regular expression] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-n, &#8211;names&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print archive names only<br/>
&nbsp;&nbsp;-R, &#8211;exclude-remote&nbsp;&nbsp;Exclude MIRROR and SOURCE archives. </p>
<p> Print a list of registered archives and their locations </p>
<p> If [search regex] is given then only archives with names that match [search regex] will be shown </p>
<h2>PROJECT TREE COMMANDS</h2>
<h3>tla init-tree</h3>
<p> <code>initialize a new project tree</code> </p>
<p> <code>Usage:</code> tla init-tree [options] [[archive]/version] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;-d, &#8211;dir DIR&nbsp;&nbsp;cd to DIR first<br/>
&nbsp;&nbsp;&#8211;nested&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;initialize a nested project tree. </p>
<p> Initialize DIR as a new project tree. </p>
<p> An empty patch-log for VERSION will be created, and VERSION will be made the default location for check-ins. </p>
<h3>tla tree-root</h3>
<p> <code>find and print the root of a project tree</code> </p>
<p> <code>Usage:</code> tla tree-root [options] [dir] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;&#8211;accurate&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;error for mid-txn trees<br/>
&nbsp;&nbsp;-s, &#8211;silent&nbsp;&nbsp;&nbsp;&nbsp;exit status only </p>
<p> Find and print the root of the project tree that contains DIR (or the current directory). The option &#8211;accurate checks for three possibilities: </p>
<p>&nbsp;1)&nbsp;The project tree was the subject of a commit that<br/>
&nbsp;was killed before the log entry was added to the<br/>
&nbsp;tree&#8217;s patch log.&nbsp;&nbsp;It is unknown whether or not<br/>
&nbsp;the commit took place in the archive.&nbsp;&nbsp;The&nbsp;{arch}<br/>
&nbsp;directory contains the log file as&nbsp;&quot;++mid-commit&quot;. </p>
<p>&nbsp;2)&nbsp;The project tree was the subject of a killed commit, but<br/>
&nbsp;it is certain the commit took place.&nbsp;&nbsp;The log file<br/>
&nbsp;is stored as&nbsp;&quot;++commit-definite&quot;. </p>
<p>&nbsp;3)&nbsp;The project tree patch log is fully up-to-date&nbsp;(as far as<br/>
&nbsp;arch knows). </p>
<p> In case 1, exit with an error and error message. </p>
<p> In case 2, install the log file before printing the tree root and exiting normally. </p>
<p> In case 3, print the tree root and exit normally. </p>
<h3>tla tree-version</h3>
<p> <code>print the default version for a project tree</code> </p>
<p> <code>Usage:</code> tla tree-version [options] [dir] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit. </p>
<p> Print the default version of project tree DIR (or the current directory). </p>
<h3>tla tree-id</h3>
<p> <code>Print the tree identifier for a project tree</code> </p>
<p> <code>Usage:</code> tla tree-id [options] [dir] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit. </p>
<p> Print the patchset identifier that represents the current tree-&gt; I.e. foo [at] example.com/demo&#8211;1.0&#8211;patch-4. Defaults to the tree the current directory is in. </p>
<h3>tla tree-revision</h3>
<p> <code>Print the tree identifier for a project tree</code> </p>
<p> <code>Usage:</code> tla tree-revision [options] [dir] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit. </p>
<p> Print the patchset identifier that represents the current tree-&gt; I.e. foo [at] example.com/demo&#8211;1.0&#8211;patch-4. Defaults to the tree the current directory is in. </p>
<h3>tla set-tree-version</h3>
<p> <code>set the default version for a project tree</code> </p>
<p> <code>Usage:</code> tla set-tree-version [options] [archive]/version </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;-d, &#8211;dir DIR&nbsp;&nbsp;cd to DIR first </p>
<p> This operation sets the default version on which to check-in the source tree DIR (default: the current directory) during a commit. </p>
<p> You can specify the archive for this version as an ordinary command line argument (ARCHIVE/VERSION) or via -R, -A and the environment as usual (try &quot;tla my-default-archive &#8211;help&quot;). </p>
<h3>tla undo</h3>
<p> <code>undo and save changes in a project tree</code> </p>
<p> <code>Usage:</code> tla undo [options] [revision] [&#8211; file &#8230;] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;-d, &#8211;dir DIR&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;cd to DIR first<br/>
&nbsp;&nbsp;-o, &#8211;output PATCH-DIR&nbsp;&nbsp;save changeset in PATCH-DIR<br/>
&nbsp;&nbsp;-n, &#8211;no-output&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;do not save the changeset<br/>
&nbsp;&nbsp;-N, &#8211;forward&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;pass the &#8211;forward option to&nbsp;`patch&#8217;<br/>
&nbsp;&nbsp;-q, &#8211;quiet&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;no progress reports while computing changeset<br/>
&nbsp;&nbsp;-x, &#8211;exclude FILE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;exclude FILE from the files to commit<br/>
&nbsp;&nbsp;&#8211;unescaped&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show filenames in unescaped form </p>
<p> Compute a patch set describing the changes from REVISION to the project tree containing DIR. Save the patch in PATCH-DIR (which must not already exist) and apply the patch in reverse to the project tree containing DIR. </p>
<p> The effect is to remove local changes in the DIR project tree but save them in a convenient form. </p>
<p> If FILE (a list of file names) is specified, then only changes to those files will be undone. </p>
<p> If REVISION is not specified, the latest ancestor of the default version of project tree is used. </p>
<p> If REVISION is specified as a VERSION, the latest ancestor of the project tree in that VERSION is used. </p>
<p> If DIR is not specified, &quot;.&quot; is assumed. </p>
<p> If PATCH-DIR is not specified, a temporary file-name of the matching ,,undo-* is used. </p>
<p> If &#8211;no-output is specified, the patch set is not saved. </p>
<p> See also &quot;tla redo -H&quot; and &quot;tla changes -H&quot;. </p>
<h3>tla redo</h3>
<p> <code>redo changes in project tree</code> </p>
<p> <code>Usage:</code> tla redo [options] [changeset] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-N, &#8211;forward&nbsp;&nbsp;&nbsp;&nbsp;pass the &#8211;forward option to&nbsp;`patch&#8217;<br/>
&nbsp;&nbsp;-k, &#8211;keep&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;do not delete the patch<br/>
&nbsp;&nbsp;-q, &#8211;quiet&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;no progress reports while computing changeset<br/>
&nbsp;&nbsp;-d, &#8211;dir DIR&nbsp;&nbsp;&nbsp;&nbsp;Operate on project tree in DIR&nbsp;(default&nbsp;`.&#8217;)<br/>
&nbsp;&nbsp;&#8211;unescaped&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show filenames in unescaped form </p>
<p> Apply CHANGESET to the project tree and then delete CHANGESET. </p>
<p> If CHANGESET is not specified, the highest numbered ,,undo-N directory in the project tree root is used. </p>
<p> If &#8211;keep is given, the changeset directory is not deleted. </p>
<p> See also &quot;tla undo &#8211;help&quot; and &quot;tla apply-changeset &#8211;help&quot;. </p>
<h3>tla changes</h3>
<p> <code>report about local changes in a project tree</code> </p>
<p> <code>Usage:</code> tla changes [options] [revision] [&#8211; limit&#8230;] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;.<br/>
&nbsp;&nbsp;-d, &#8211;dir DIR&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Change to DIR first.<br/>
&nbsp;&nbsp;-o, &#8211;output DIR&nbsp;&nbsp;Save changeset in DIR&nbsp;(implies &#8211;keep).<br/>
&nbsp;&nbsp;-v, &#8211;verbose&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Verbose changeset report.<br/>
&nbsp;&nbsp;-q, &#8211;quiet&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Suppress progress information<br/>
&nbsp;&nbsp;&#8211;diffs&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Include diffs in the output.<br/>
&nbsp;&nbsp;-k, &#8211;keep&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Don&#8217;t remove the output directory on termination.<br/>
&nbsp;&nbsp;&#8211;link&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;hardlink unchanged files to revision library<br/>
&nbsp;&nbsp;&#8211;unescaped&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show filenames in unescaped form </p>
<p> Generate a patch report describing the differences between the project tree containing DIR (or the current directory) and REVISION. </p>
<p> The default patch level for a given version is the latest level for which the project tree has a patch. The default archive and version is as printed by &quot;tla tree-version&quot;. </p>
<h3>tla file-diff</h3>
<p> <code>show local changes to a file</code> </p>
<p> <code>Usage:</code> tla file-diff [options] file [revision] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;-N, &#8211;new-file&nbsp;&nbsp;Treat missing file as empty </p>
<p> Print diffs between FILE and the corresponding file in a cached copy of REVISION. </p>
<p> The default patch level for a given version is the latest level for which the project tree has a patch. The default archive and version is as printed by &quot;tla tree-version&quot;. </p>
<h3>tla diff</h3>
<p> <code>report about local changes in a project tree</code> </p>
<p> <code>Usage:</code> tla diff [options] [revision] [&#8211; files&#8230;] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;.<br/>
&nbsp;&nbsp;-d, &#8211;dir DIR&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Change to DIR first.<br/>
&nbsp;&nbsp;-o, &#8211;output DIR&nbsp;&nbsp;&nbsp;&nbsp;Save changeset in DIR.<br/>
&nbsp;&nbsp;-v, &#8211;verbose&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Verbose changeset report.<br/>
&nbsp;&nbsp;-q, &#8211;quiet&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Suppress progress information<br/>
&nbsp;&nbsp;-s, &#8211;summary&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Do not include diffs in the output.<br/>
&nbsp;&nbsp;-k, &#8211;keep&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Don&#8217;t remove the output directory on termination.<br/>
&nbsp;&nbsp;-L, &#8211;latest&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;compare against the latest revision&nbsp;(HEAD)&nbsp;in branch<br/>
&nbsp;&nbsp;-x, &#8211;exclude FILE&nbsp;&nbsp;exclude FILE from the files to commit<br/>
&nbsp;&nbsp;&#8211;link&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;hardlink unchanged files to revision library<br/>
&nbsp;&nbsp;&#8211;unescaped&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show filenames in unescaped form<br/>
&nbsp;&nbsp;&#8211;limit LIMITS&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;limit the diff to LIMITS<br/>
&nbsp;&nbsp;-D, &#8211;diff-options&nbsp;&nbsp;specify options for&nbsp;`diff&#8217;&nbsp;(for display only) </p>
<p> Generate a patch report describing the differences between the project tree containing DIR (or the current directory) and REVISION. </p>
<p> The default patch level for a given version is the latest level for which the project tree has a patch. The default archive and version is as printed by &quot;tla tree-version&quot;. </p>
<h3>tla export</h3>
<p> <code>export all or some of a tree revision</code> </p>
<p> <code>Usage:</code> tla export [options] [revision] dir </p>
<p>&nbsp;&nbsp;-d, &#8211;dir DIR&nbsp;&nbsp;Change to DIR first.<br/>
&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-s, &#8211;silent&nbsp;&nbsp;&nbsp;no output </p>
<p> Extract REVISION from an archive, creating a new source tree with no control information. Note if export the local tree revision, local modifications will not be included; the exported file will only be copies in the repository </p>
<h2>PROJECT TREE INVENTORY COMMANDS</h2>
<h3>tla inventory</h3>
<p> <code>inventory a source tree</code> </p>
<p> <code>Usage:</code> tla inventory [options] [&#8211;] [dir]* </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;display help<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;display version info<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br/>
&nbsp;&nbsp;-s, &#8211;source&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;list source files<br/>
&nbsp;&nbsp;-p, &#8211;precious&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;list precious files<br/>
&nbsp;&nbsp;-b, &#8211;backups&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;list backup files<br/>
&nbsp;&nbsp;-j, &#8211;junk&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;list junk files<br/>
&nbsp;&nbsp;-u, &#8211;unrecognized&nbsp;&nbsp;list unrecognized files<br/>
&nbsp;&nbsp;-t, &#8211;trees&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;list roots of nested trees<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br/>
&nbsp;&nbsp;-d, &#8211;directories&nbsp;&nbsp;&nbsp;list only directories<br/>
&nbsp;&nbsp;-f, &#8211;files&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;list only non-directories<br/>
&nbsp;&nbsp;-B, &#8211;both&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;list both dirs and files<br/>
&nbsp;&nbsp;&#8211;kind&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;indicate file kinds<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br/>
&nbsp;&nbsp;&#8211;all&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;include arch control files<br/>
&nbsp;&nbsp;&#8211;nested&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;include nested trees<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br/>
&nbsp;&nbsp;&#8211;ids&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;list with ids&nbsp;(source files only)<br/>
&nbsp;&nbsp;&#8211;untagged&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;include files that are missing ids<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br/>
&nbsp;&nbsp;&#8211;explicit&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;use explicit file ids<br/>
&nbsp;&nbsp;&#8211;implicit&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;permit implicit file ids<br/>
&nbsp;&nbsp;&#8211;tagline&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;permit tagline file ids<br/>
&nbsp;&nbsp;&#8211;names&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;use name-based file ids<br/>
&nbsp;&nbsp;&#8211;unescaped&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show filenames in unescaped form </p>
<p> With no arguments, print a human-readable inventory report. </p>
<p> With category options (&#8211;source etc) limit the report to just those files. With no other options, the report includes all sections and files. </p>
<p> The options -d, -f, and -B cancel each other. </p>
<p> If a directory is precious, junk, or unrecognized, only the directory name itself is printed &#8212; its contents are not searched. </p>
<p> Each command option implies the corresponding category option (e.g. &quot;&#8211;source-command&quot; implies &quot;&#8211;source&quot;). The exit status of the command is ignored. </p>
<h3>tla tree-lint</h3>
<p> <code>(alias for lint)</code> </p>
<p> <code>Usage:</code> tla tree-lint [options] [dir] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-s, &#8211;broken-symlinks&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Just list broken symlinks<br/>
&nbsp;&nbsp;-u, &#8211;unrecognized-files&nbsp;&nbsp;Just list files violating naming conventions<br/>
&nbsp;&nbsp;-t, &#8211;untagged-files&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Just list files lacking inventory ids<br/>
&nbsp;&nbsp;-m, &#8211;missing-files&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Just list inventory ids lacking corresponding files<br/>
&nbsp;&nbsp;-d, &#8211;duplicate-ids&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Just list duplicated ids<br/>
&nbsp;&nbsp;&#8211;strict&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;exit with non-0 status on&nbsp;_any_&nbsp;oddity<br/>
&nbsp;&nbsp;&#8211;unescaped&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show filenames in unescaped form </p>
<p> Audit a source tree for missing files, untagged files, duplicate ids, and files not matching recognized naming conventions. </p>
<p> The default is to list files failing any of those tests. Enabling any of the `specific&#8217; tests disables the rest, unless they&#8217;re explicitly enabled on the command line. Therefore, &quot;tla tree-lint&quot; is equivalent to &quot;tla tree-lint -sutmd&quot;</p>
<h3>tla lint</h3>
<p> <code>audit a source tree</code> </p>
<p> <code>Usage:</code> tla lint [options] [dir] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-s, &#8211;broken-symlinks&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Just list broken symlinks<br/>
&nbsp;&nbsp;-u, &#8211;unrecognized-files&nbsp;&nbsp;Just list files violating naming conventions<br/>
&nbsp;&nbsp;-t, &#8211;untagged-files&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Just list files lacking inventory ids<br/>
&nbsp;&nbsp;-m, &#8211;missing-files&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Just list inventory ids lacking corresponding files<br/>
&nbsp;&nbsp;-d, &#8211;duplicate-ids&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Just list duplicated ids<br/>
&nbsp;&nbsp;&#8211;strict&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;exit with non-0 status on&nbsp;_any_&nbsp;oddity<br/>
&nbsp;&nbsp;&#8211;unescaped&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show filenames in unescaped form </p>
<p> Audit a source tree for missing files, untagged files, duplicate ids, and files not matching recognized naming conventions. </p>
<p> The default is to list files failing any of those tests. Enabling any of the `specific&#8217; tests disables the rest, unless they&#8217;re explicitly enabled on the command line. Therefore, &quot;tla tree-lint&quot; is equivalent to &quot;tla tree-lint -sutmd&quot;</p>
<h3>tla id</h3>
<p> <code>report the inventory id for a file</code> </p>
<p> <code>Usage:</code> tla id [options] file &#8230; </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;&#8211;implicit&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Use the implicit id tagging method.<br/>
&nbsp;&nbsp;&#8211;tagline&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Use the tagline id tagging method&nbsp;(default).<br/>
&nbsp;&nbsp;&#8211;explicit&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Use the explicit id tagging method.<br/>
&nbsp;&nbsp;&#8211;names&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Use the names id tagging method.<br/>
&nbsp;&nbsp;&#8211;silent&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;No output &#8212; exit status only.<br/>
&nbsp;&nbsp;&#8211;unescaped&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show filenames in unescaped form </p>
<p> Print a file&#8217;s inventory id. </p>
<h3>tla id-tagging-method</h3>
<p> <code>print or change a project tree id tagging method</code> </p>
<p> <code>Usage:</code> tla id-tagging-method [options] [method] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-d, &#8211;dir DIR&nbsp;&nbsp;cd to DIR first<br/>
&nbsp;&nbsp;&#8211;strict&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;exit with error if method not set </p>
<p> Print or change the method by which source files are identified in DIR (or the current directory). </p>
<p> When setting, METHOD must be one of: </p>
<p>&nbsp;&nbsp;names&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#8212; use naming conventions only<br/>
&nbsp;&nbsp;implicit&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#8212; use naming conventions but permit<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;for inventory tags<br/>
&nbsp;&nbsp;explicit&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#8212; require explicit designation of source<br/>
&nbsp;&nbsp;tagline&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#8212; mix names, explicit and arch-tag: methods </p>
<p> When printing, if &#8211;strict is provided but no id tagging method is explicitly set, print an error. </p>
<h3>tla add</h3>
<p> <code>(alias for add-id)</code> </p>
<p> <code>Usage:</code> tla add [options] file &#8230; </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-s, &#8211;stop-on-error&nbsp;&nbsp;stop adding further on error&nbsp;(default to continue)<br/>
&nbsp;&nbsp;-i, &#8211;id ID&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Specify ID, instead of using auto-generated id. </p>
<p> Create an explicit inventory id for FILE (which may be a regular file, symbolic link, or directory). </p>
<h3>tla add-id</h3>
<p> <code>add an explicit inventory id</code> </p>
<p> <code>Usage:</code> tla add-id [options] file &#8230; </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-s, &#8211;stop-on-error&nbsp;&nbsp;stop adding further on error&nbsp;(default to continue)<br/>
&nbsp;&nbsp;-i, &#8211;id ID&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Specify ID, instead of using auto-generated id. </p>
<p> Create an explicit inventory id for FILE (which may be a regular file, symbolic link, or directory). </p>
<h3>tla delete-id</h3>
<p> <code>remove an explicit inventory id</code> </p>
<p> <code>Usage:</code> tla delete-id [options] file &#8230; </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit. </p>
<p> Remove an explicit inventory id for FILE (which may be a regular file, symbolic link, or directory). </p>
<h3>tla move-id</h3>
<p> <code>move an explicit inventory id</code> </p>
<p> <code>Usage:</code> tla move-id [options] from to </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit. </p>
<p> Move an explicit inventory id for FILE (which may be a regular file or symbolic link but which must not be a directory). </p>
<h3>tla touch</h3>
<p> <code>add an explicit inventory id, touching the file.</code> </p>
<p> <code>Usage:</code> tla touch [options] file &#8230; </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-i, &#8211;id ID&nbsp;&nbsp;&nbsp;&nbsp;Specify ID, instead of using auto-generated id. </p>
<p> Create an explicit inventory id for FILE (which may be a regular file, symbolic link, or directory). This command also sets the modification and access times of the file, creating it if necessary. </p>
<h3>tla rm</h3>
<p> <code>remove a file (or dir, or symlink) and its explicit inventory tag</code> </p>
<p> <code>Usage:</code> tla rm [options] file&#8230; </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit. </p>
<p> This command is suitable as a replacement for <a href="/docs/linux/man/1-rm/">rm</a>(1) within any tla tree for any remove operation, regardless of id tagging method. </p>
<h3>tla mv</h3>
<p> <code>move a file (or dir, or symlink) and its explicit inventory tag</code> </p>
<p> <code>Usage:</code> tla mv [options] from to OR from1 from2 &#8230; dir </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit. </p>
<p> This command is suitable as a replacement for <a href="/docs/linux/man/1-mv/">mv</a>(1) within any tla tree for any move operation, regardless of id tagging method. </p>
<h3>tla explicit-default</h3>
<p> <code>print or modify default ids</code> </p>
<p> <code>Usage:</code> tla explicit-default [options] [TAG-PREFIX] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-D, &#8211;dir DIR&nbsp;&nbsp;&nbsp;&nbsp;cd to DIR first<br/>
&nbsp;&nbsp;-d, &#8211;delete&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;remove the default<br/>
&nbsp;&nbsp;-s, &#8211;strong&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;use the strong default&nbsp;(default)<br/>
&nbsp;&nbsp;-w, &#8211;weak&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;use the weak default<br/>
&nbsp;&nbsp;&#8211;dont-care&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;use the dont-care default </p>
<p> For files in this directory, use: </p>
<p>&nbsp;&nbsp;ID-PREFIX__BASENAME </p>
<p> as the default explicit id for all files in this directory that do not have an explicit explicit id. </p>
<p> With no arguments, print the previously set ID-PREFIX. </p>
<p> By default, this command sets, prints or deletes a &quot;strong default&quot; &#8212; a default explicit id which overrides implicit ids. </p>
<p> With &#8211;weak, set (or print) a weak default id which is overridden by explicit ids. </p>
<p> The &#8211;dont-care option sets (or with -d, clears) a flag for that directory that causes unidged files not to be reported as such in &quot;tla tree-lint&quot; reports. </p>
<h3>tla default-id</h3>
<p> <code>(alias for explicit-default)</code> </p>
<p> <code>Usage:</code> tla default-id [options] [TAG-PREFIX] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-D, &#8211;dir DIR&nbsp;&nbsp;&nbsp;&nbsp;cd to DIR first<br/>
&nbsp;&nbsp;-d, &#8211;delete&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;remove the default<br/>
&nbsp;&nbsp;-s, &#8211;strong&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;use the strong default&nbsp;(default)<br/>
&nbsp;&nbsp;-w, &#8211;weak&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;use the weak default<br/>
&nbsp;&nbsp;&#8211;dont-care&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;use the dont-care default </p>
<p> For files in this directory, use: </p>
<p>&nbsp;&nbsp;ID-PREFIX__BASENAME </p>
<p> as the default explicit id for all files in this directory that do not have an explicit explicit id. </p>
<p> With no arguments, print the previously set ID-PREFIX. </p>
<p> By default, this command sets, prints or deletes a &quot;strong default&quot; &#8212; a default explicit id which overrides implicit ids. </p>
<p> With &#8211;weak, set (or print) a weak default id which is overridden by explicit ids. </p>
<p> The &#8211;dont-care option sets (or with -d, clears) a flag for that directory that causes unidged files not to be reported as such in &quot;tla tree-lint&quot; reports. </p>
<h3>tla id-tagging-defaults</h3>
<p> <code>print the default =tagging-method contents</code> </p>
<p> <code>Usage:</code> tla id-tagging-defaults [options] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit. </p>
<p> Print the boilerplate contents that are used to initialize new =tagging-method files. </p>
<h2>PATCH SET COMMANDS</h2>
<h3>tla changeset</h3>
<p> <code>compute a whole-tree changeset</code> </p>
<p> <code>Usage:</code> tla changeset [options] ORIG MOD DEST [files] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;&#8211;file-list FILES&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;record only diffs of selected files<br/>
&nbsp;&nbsp;&#8211;unescaped&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show filenames in unescaped form </p>
<p> Create the output directory DESTINATION (it must not already exist). </p>
<p> Compare source trees ORIGINAL and MODIFIED. Create a changeset tree in DESTINATION </p>
<p> See also &quot;tla apply-changeset -H&quot;. </p>
<h3>tla mkpatch</h3>
<p> <code>(alias for changeset)</code> </p>
<p> <code>Usage:</code> tla mkpatch [options] ORIG MOD DEST [files] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;&#8211;file-list FILES&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;record only diffs of selected files<br/>
&nbsp;&nbsp;&#8211;unescaped&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show filenames in unescaped form </p>
<p> Create the output directory DESTINATION (it must not already exist). </p>
<p> Compare source trees ORIGINAL and MODIFIED. Create a changeset tree in DESTINATION </p>
<p> See also &quot;tla apply-changeset -H&quot;. </p>
<h3>tla apply-changeset</h3>
<p> <code>apply a whole-tree changeset</code> </p>
<p> <code>Usage:</code> tla apply-changeset [options] CHANGESET [TARGET] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-N, &#8211;forward&nbsp;&nbsp;&nbsp;&nbsp;pass the &#8211;forward option to&nbsp;`patch&#8217;<br/>
&nbsp;&nbsp;-r, &#8211;reverse&nbsp;&nbsp;&nbsp;&nbsp;Apply the changeset in reverse<br/>
&nbsp;&nbsp;&#8211;unescaped&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show filenames in unescaped form </p>
<p> Apply the changeset CHANGESET to the source tree TARGET (default `.&#8217;). </p>
<p> See also &quot;tla changeset -H&quot;. </p>
<h3>tla dopatch</h3>
<p> <code>(alias for apply-changeset)</code> </p>
<p> <code>Usage:</code> tla dopatch [options] CHANGESET [TARGET] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-N, &#8211;forward&nbsp;&nbsp;&nbsp;&nbsp;pass the &#8211;forward option to&nbsp;`patch&#8217;<br/>
&nbsp;&nbsp;-r, &#8211;reverse&nbsp;&nbsp;&nbsp;&nbsp;Apply the changeset in reverse<br/>
&nbsp;&nbsp;&#8211;unescaped&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show filenames in unescaped form </p>
<p> Apply the changeset CHANGESET to the source tree TARGET (default `.&#8217;). </p>
<p> See also &quot;tla changeset -H&quot;. </p>
<h3>tla show-changeset</h3>
<p> <code>generate a report from a changeset</code> </p>
<p> <code>Usage:</code> tla show-changeset [options] [dir] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;&#8211;diffs&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;include diff output<br/>
&nbsp;&nbsp;&#8211;unescaped&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show filenames in unescaped form </p>
<p> Produce a human-readable summary of a changeset. </p>
<h2>ARCHIVE TRANSACTION COMMANDS</h2>
<h3>tla make-archive</h3>
<p> <code>create a new archive directory</code> </p>
<p> <code>Usage:</code> tla make-archive [options] name location </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-m, &#8211;mirror MASTER&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;create mirror of specified archive<br/>
&nbsp;&nbsp;-M, &#8211;mirror-from MASTER-SOURCE&nbsp;&nbsp;create pull-based mirror of specified archive<br/>
&nbsp;&nbsp;-l, &#8211;listing&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Keep .listing files up-to-date in this archive.<br/>
&nbsp;&nbsp;-t, &#8211;tla&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Create a tla format archive.<br/>
&nbsp;&nbsp;-b, &#8211;baz&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Create a baz format archive&nbsp;(the default).<br/>
&nbsp;&nbsp;-s, &#8211;signed&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;GPG sign the contents of this archive. </p>
<p> NAME is the global name for the archive. It must be an email address with a fully qualified domain name, optionally followed by &quot;&#8211;&quot; and a string of letters, digits, periods and dashes. </p>
<p> With &#8211;mirror, label the new archive as a mirror of MASTER. Ordinary commits can not be made to a mirror archive, however the command &quot;tla archive-mirror&quot; can write to a mirror. </p>
<p> Two special forms of this command are available: </p>
<p>tla make-archive &#8211;mirror MASTER LOCATION </p>
<p> is equivalent to: </p>
<p>tla make-archive &#8211;mirror MASTER MASTER-MIRROR LOCATION </p>
<p> and thus &quot;tla archive-mirror MASTER&quot; will push changes from MASTER to the newly created mirror. </p>
<p>tla make-archive &#8211;mirror-from MASTER-SOURCE LOCATION </p>
<p> is equivalent to: </p>
<p>tla make-archive &#8211;mirror MASTER-SOURCE MASTER LOCATION </p>
<p> and thus &quot;tla archive-mirror MASTER&quot; will pull changes from MASTER-SOURCE to the newly created mirror. </p>
<p> The first of these two special forms is especially handy when creating a remote mirror in which to publish a local repository. </p>
<p> The second special form is handy when creating a local mirror of a remote archive, locally bound to the remote archive&#8217;s name. </p>
<p> The &#8211;tla option creates a tla format archive, the default is to create a Bazaar archive. </p>
<h3>tla archive-create</h3>
<p> <code>(alias for make-archive)</code> </p>
<p> <code>Usage:</code> tla archive-create [options] name location </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-m, &#8211;mirror MASTER&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;create mirror of specified archive<br/>
&nbsp;&nbsp;-M, &#8211;mirror-from MASTER-SOURCE&nbsp;&nbsp;create pull-based mirror of specified archive<br/>
&nbsp;&nbsp;-l, &#8211;listing&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Keep .listing files up-to-date in this archive.<br/>
&nbsp;&nbsp;-t, &#8211;tla&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Create a tla format archive.<br/>
&nbsp;&nbsp;-b, &#8211;baz&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Create a baz format archive&nbsp;(the default).<br/>
&nbsp;&nbsp;-s, &#8211;signed&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;GPG sign the contents of this archive. </p>
<p> NAME is the global name for the archive. It must be an email address with a fully qualified domain name, optionally followed by &quot;&#8211;&quot; and a string of letters, digits, periods and dashes. </p>
<p> With &#8211;mirror, label the new archive as a mirror of MASTER. Ordinary commits can not be made to a mirror archive, however the command &quot;tla archive-mirror&quot; can write to a mirror. </p>
<p> Two special forms of this command are available: </p>
<p>tla make-archive &#8211;mirror MASTER LOCATION </p>
<p> is equivalent to: </p>
<p>tla make-archive &#8211;mirror MASTER MASTER-MIRROR LOCATION </p>
<p> and thus &quot;tla archive-mirror MASTER&quot; will push changes from MASTER to the newly created mirror. </p>
<p>tla make-archive &#8211;mirror-from MASTER-SOURCE LOCATION </p>
<p> is equivalent to: </p>
<p>tla make-archive &#8211;mirror MASTER-SOURCE MASTER LOCATION </p>
<p> and thus &quot;tla archive-mirror MASTER&quot; will pull changes from MASTER-SOURCE to the newly created mirror. </p>
<p> The first of these two special forms is especially handy when creating a remote mirror in which to publish a local repository. </p>
<p> The second special form is handy when creating a local mirror of a remote archive, locally bound to the remote archive&#8217;s name. </p>
<p> The &#8211;tla option creates a tla format archive, the default is to create a Bazaar archive. </p>
<h3>tla archive-setup</h3>
<p> <code>create new categories, branches and versions</code> </p>
<p> <code>Usage:</code> tla archive-setup [options] [version &#8230;] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;-f, &#8211;file FILE&nbsp;&nbsp;read the list of desired versions from FILE<br/>
&nbsp;&nbsp;-b, &#8211;branches&nbsp;&nbsp;&nbsp;make base-0 tags<br/>
&nbsp;&nbsp;-c, &#8211;cache&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;archive cache when creating base-0 tags </p>
<p> Given a list of categories, branches, and versions, ensure that these exist in the appropriate archive. </p>
<p> For example, starting with an empty archive,: </p>
<p>&nbsp;%&nbsp;tla archive-setup&nbsp;&nbsp;proja&#8211;devo&#8211;1.0 projb </p>
<p> creates a category, branch, and version for project A, and a category for project B </p>
<p> When the &#8211;file option is used, the list of items to create is read from a file (use &quot;-&quot; to indicate standard input). </p>
<p> With the &#8211;file option, the option &#8211;branches may be provided. In this case, the input should have two items per line: a target version (to create), and a source version to build a tag from. For example, given an input file containg: </p>
<p>&nbsp;proja&#8211;devo&#8211;1.0&nbsp;&nbsp;his [at] foo.com/proja&#8211;devo&#8211;1.0 </p>
<p> with &#8211;branches, archive-setup creates a proja version in your default archive, and adds a base-0 revision to that project which is a tag of the latest revision in his [at] foo.com&#8217;s archive. (This can make it quite easy to set-up a new archive which contains branches from existing archives, for example.) </p>
<p> If &#8211;branches is used, the &#8211;cache option may also be used. It causes each new base-0 revision to be archive-cached (see &quot;tla cacherev -H&quot;) </p>
<h3>tla make-category</h3>
<p> <code>create a new archive category</code> </p>
<p> <code>Usage:</code> tla make-category [options] category </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217; </p>
<p> Create CATEGORY as a category in the indicated archive. The category must not already exist. </p>
<h3>tla make-branch</h3>
<p> <code>create a new archive branch</code> </p>
<p> <code>Usage:</code> tla make-branch [options] branch </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217; </p>
<p> Create BRANCH as a branch in the indicated archive. </p>
<p> The category containing the branch must already exist. </p>
<h3>tla make-version</h3>
<p> <code>create a new archive version</code> </p>
<p> <code>Usage:</code> tla make-version [options] version </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217; </p>
<p> Create VERSION as a version in the indicated archive. The branch for this version must not already exist. </p>
<h3>tla import</h3>
<p> <code>archive a full-source base-0 revision</code> </p>
<p> <code>Usage:</code> tla import [options] [[archive]/version] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;.<br/>
&nbsp;&nbsp;-d, &#8211;dir DIR&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Change to DIR first.<br/>
&nbsp;&nbsp;-l, &#8211;log FILE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Commit with log file FILE.<br/>
&nbsp;&nbsp;-s, &#8211;summary TEXT&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;log with summary TEXT plus log-for-merge output<br/>
&nbsp;&nbsp;-L, &#8211;log-message TEXT&nbsp;&nbsp;log with TEXT<br/>
&nbsp;&nbsp;-S, &#8211;setup&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Use&nbsp;`archive-setup&#8217;&nbsp;if necessary;&nbsp;implied by default.<br/>
&nbsp;&nbsp;&#8211;no-setup&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Do not use&nbsp;`archive-setup&#8217;&nbsp;even if necessary.<br/>
&nbsp;&nbsp;&#8211;unescaped&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show filenames in unescaped form </p>
<p> Archive a from-scratch base revision of the project tree containing DIR (or the current directory). Use this command to create the first revision of a new project. </p>
<p> If &#8211;log-message is specified without &#8211;summary, then TEXT is used both as the summary and the first line of the log body. </p>
<h3>tla commit</h3>
<p> <code>archive a changeset-based revision</code> </p>
<p> <code>Usage:</code> tla commit [options] [[archive]/version] [&#8211; file &#8230;] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;-d, &#8211;dir DIR&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;cd to DIR first<br/>
&nbsp;&nbsp;-l, &#8211;log FILE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;commit with log file FILE<br/>
&nbsp;&nbsp;-s, &#8211;summary TEXT&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;log with summary TEXT plus log-for-merge output<br/>
&nbsp;&nbsp;-L, &#8211;log-message TEXT&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;log with TEXT plus log-for-merge output<br/>
&nbsp;&nbsp;-x, &#8211;exclude FILE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;exclude FILE from the files to commit<br/>
&nbsp;&nbsp;&#8211;strict&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;strict tree-lint<br/>
&nbsp;&nbsp;&#8211;seal&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;create a version-0 revision<br/>
&nbsp;&nbsp;&#8211;fix&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;create a versionfix revision<br/>
&nbsp;&nbsp;&#8211;out-of-date-ok&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;commit even if out of date<br/>
&nbsp;&nbsp;&#8211;file-list FILE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;commit only changes to files listed in FILE<br/>
&nbsp;&nbsp;&#8211;write-revision REVISION_FILE_SPEC&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;write the new tree id to REVISION_FILE_SPEC before committing<br/>
&nbsp;&nbsp;&#8211;unescaped&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show filenames in unescaped form </p>
<p> Archive a revision of the project tree containing DIR (or the current directory) </p>
<p> If there are any automated ChangeLog files, update them before computing the patch set. </p>
<p> If &#8211;log-message is specified without &#8211;summary, then TEXT is used both as the summary and the first line of the log body. </p>
<h3>tla get</h3>
<p> <code>construct a project tree for a revision</code> </p>
<p> <code>Usage:</code> tla get [options] revision [dir] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;&#8211;cache DIR&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;cache root for trees with pristines<br/>
&nbsp;&nbsp;&#8211;no-pristine&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;don&#8217;t save a pristine copy<br/>
&nbsp;&nbsp;&#8211;link&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;hardlink files to revision library instead of copying<br/>
&nbsp;&nbsp;&#8211;library&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;ensure the revision is in a revision library<br/>
&nbsp;&nbsp;&#8211;sparse&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;add library entries sparsely&nbsp;(&#8211;link, &#8211;library)<br/>
&nbsp;&nbsp;&#8211;non-sparse&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;add library entries densely&nbsp;(&#8211;link, &#8211;library)<br/>
&nbsp;&nbsp;-s, &#8211;silent&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;no output<br/>
&nbsp;&nbsp;&#8211;no-greedy-add&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;do not allow greedy libraries to add revisions<br/>
&nbsp;&nbsp;&#8211;unescaped&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show filenames in unescaped form </p>
<p> Extract REVISION from an archive, creating the new project tree DIR. If DIR is not specified, store the working copy in a subdirectory of the current directory, giving it the name of the revision. CAUTION: when using the links option be sure to use copy-on-write on your editor or the revision library will be corrupted. Either way, the project tree must not already exist. </p>
<h3>tla get-changeset</h3>
<p> <code>retrieve a changeset from an archive</code> </p>
<p> <code>Usage:</code> tla get-changeset [options] revision [dir] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217; </p>
<p> Retrieve the changeset for REVISION and store it in the directory DIR (or a directory named REVISION.patches). DIR must not already exist. </p>
<h3>tla lock-revision</h3>
<p> <code>lock (or unlock) an archive revision</code> </p>
<p> <code>Usage:</code> tla lock-revision [options] revision </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;-u, &#8211;unlock&nbsp;&nbsp;&nbsp;release a lock owned by you<br/>
&nbsp;&nbsp;-b, &#8211;break&nbsp;&nbsp;&nbsp;&nbsp;break any existing lock </p>
<p> Acquire the lock needed to create REVISION. </p>
<p> Revision must be the next patch-level in sequence, however, if no patch level is specified, the lock is taken unconditionally. If no version is specified, the latest version is locked. </p>
<h3>tla archive-mirror</h3>
<p> <code>update an archive mirror</code> </p>
<p> <code>Usage:</code> tla archive-mirror [options] [from [to] [limit]] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;&#8211;no-cached&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;don&#8217;t copy cached revisions<br/>
&nbsp;&nbsp;-s, &#8211;summary&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print the summary of each patch<br/>
&nbsp;&nbsp;&#8211;cached-tags&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;copy only cachedrevs for tags to other archives </p>
<p> If no arguments are given, update your `my-default-archive&#8217;-MIRROR archive with the contents of `my-default-archive&#8217;. </p>
<p> If a [FROM] archive is given, update the [FROM]-MIRROR archive with the contents of the [FROM] archive </p>
<p> If both [FROM] and [TO] archives are specified, update [TO] with the contents of [FROM] </p>
<p> If LIMIT is provided, it should be a category, branch, version, or revision name. Only the indicated part of FROM will be copied to TO. If LIMIT is a revision, then cached revisions will be copied and deleted to TO. </p>
<p> (see &quot;tla make-archive -H&quot;.). </p>
<h2>ARCHIVE COMMANDS</h2>
<h3>tla abrowse</h3>
<p> <code>print an outline describing archive contents</code> </p>
<p> <code>Usage:</code> tla abrowse [options] [limit] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;-r, &#8211;reverse&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;sort revisions from newest to oldest<br/>
&nbsp;&nbsp;-s, &#8211;summary&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print a summary of each patch<br/>
&nbsp;&nbsp;-c, &#8211;creator&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print the creator of each patch<br/>
&nbsp;&nbsp;-D, &#8211;date&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print the date of each patch<br/>
&nbsp;&nbsp;-k, &#8211;kind&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show each revision kind&nbsp;(import, changeset or id)<br/>
&nbsp;&nbsp;-C, &#8211;cacherevs&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show cached revisions<br/>
&nbsp;&nbsp;-f, &#8211;full&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print full patch level names<br/>
&nbsp;&nbsp;&#8211;desc&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;implies -s -c -D -k -C<br/>
&nbsp;&nbsp;&#8211;local-merges&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;list merges from the same archive<br/>
&nbsp;&nbsp;&#8211;foreign-merges&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;list merges from other archives<br/>
&nbsp;&nbsp;&#8211;merges&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;list all merges<br/>
&nbsp;&nbsp;&#8211;categories&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show category names only<br/>
&nbsp;&nbsp;&#8211;branches&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show branch names only<br/>
&nbsp;&nbsp;&#8211;versions&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show version names only<br/>
&nbsp;&nbsp;&#8211;omit-empty&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;omit empty or unchanged-since items<br/>
&nbsp;&nbsp;&#8211;since SNAP-FILE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show revisions after those listed in SNAP-FILE<br/>
&nbsp;&nbsp;&#8211;since-limits&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;limit output to items in the since file<br/>
&nbsp;&nbsp;&#8211;snap SNAP-FILE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;record the highest revisions shown<br/>
&nbsp;&nbsp;&#8211;force&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;overwrite an existing snap-file </p>
<p> Describe the contents of an archive in outline format. </p>
<p> With LIMIT, look only that part of the archive. </p>
<p> LIMIT may be a fully qualified name and may be an archive name. </p>
<h3>tla rbrowse</h3>
<p> <code>print an outline describing an archive&#8217;s contents</code> </p>
<p> <code>Usage:</code> tla rbrowse [options] [[ARCHIVE_NAME/]LIMIT_REGEX] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&#8211;all&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Search all archives<br/>
&nbsp;&nbsp;&#8211;since SNAP-FILE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only show differences since SNAP-FILE<br/>
&nbsp;&nbsp;&#8211;snap SNAP-FILE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Snap an archive<br/>
&nbsp;&nbsp;-f, &#8211;snap-force&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Force snap writing<br/>
&nbsp;&nbsp;-r&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Reverse patch logs<br/>
&nbsp;&nbsp;-s&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Print the summary of matching patches<br/>
&nbsp;&nbsp;-c&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Print the creator of matching patches<br/>
&nbsp;&nbsp;-D&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Print the date of matching patches<br/>
&nbsp;&nbsp;&#8211;patch-regex REGEX&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only show revisions that contain&nbsp;[REGEX]<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(implies -s)<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Use&nbsp;[archive]&nbsp;instead of default<br/>
&nbsp;&nbsp;&#8211;show-sealed&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Do not hide sealed branches </p>
<p> an outline of an archive will be printed, showing the categories, branches and revisions of the specified archive if no archive is given then `my-default-archive` is used. </p>
<p> If [LIMIT REGEX] is specified, revisions will only be shown if the category, branch or version matches [LIMIT REGEX]. If &#8211;patch-regex [REGEX] is given, then only patchlogs matching [REGEX] will be given</p>
<h3>tla categories</h3>
<p> <code>list the categories in an archive</code> </p>
<p> <code>Usage:</code> tla categories [options] [archive] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217; </p>
<p> Print a list of the categories present in an archive. </p>
<h3>tla branches</h3>
<p> <code>list the branches in an archive category</code> </p>
<p> <code>Usage:</code> tla branches [options] [category] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217; </p>
<p> Print a list of the branches within CATEGORY </p>
<h3>tla versions</h3>
<p> <code>list the versions in an archive branch</code> </p>
<p> <code>Usage:</code> tla versions [options] [branch] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;-r, &#8211;reverse&nbsp;&nbsp;sort from newest to oldest </p>
<p> Print a list of versions within an archive branch. </p>
<p> The list is ordinarily sorted from oldest to newest, but the order can be changed with -r (&#8211;reverse). </p>
<h3>tla revisions</h3>
<p> <code>list the revisions in an archive version</code> </p>
<p> <code>Usage:</code> tla revisions [options] [version] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;-r, &#8211;reverse&nbsp;&nbsp;sort from newest to oldest<br/>
&nbsp;&nbsp;-f, &#8211;full&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;list fully qualified names<br/>
&nbsp;&nbsp;-s, &#8211;summary&nbsp;&nbsp;print a summary of each patch<br/>
&nbsp;&nbsp;-c, &#8211;creator&nbsp;&nbsp;print the creator of each patch<br/>
&nbsp;&nbsp;-D, &#8211;date&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print the date of each patch </p>
<p> Print a list of revisions within an archive version. </p>
<p> The list is ordinarily sorted from oldest to newest, but the order can be changed with -r (&#8211;reverse). </p>
<p> With optional arguments specifying patches, list only those patches, if they exist. If a listed patch does not exist, exit with status 1. The -r (&#8211;reverse) flag has no effect with optional arguments. </p>
<h3>tla ancestry</h3>
<p> <code>display the ancestory of a revision</code> </p>
<p> <code>Usage:</code> tla ancestry [options] [revision] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;-d, &#8211;dir DIR&nbsp;&nbsp;cd to DIR first<br/>
&nbsp;&nbsp;-m, &#8211;merges&nbsp;&nbsp;&nbsp;show merges into this development line<br/>
&nbsp;&nbsp;-r, &#8211;reverse&nbsp;&nbsp;list oldest to newest<br/>
&nbsp;&nbsp;-s, &#8211;summary&nbsp;&nbsp;print a summary of each patch<br/>
&nbsp;&nbsp;-c, &#8211;creator&nbsp;&nbsp;print the creator of each patch<br/>
&nbsp;&nbsp;-D, &#8211;date&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print the date of each patch </p>
<p> Print the ancestry of a revision. </p>
<h3>tla ancestry-graph</h3>
<p> <code>display the ancestory of a revision</code> </p>
<p> <code>Usage:</code> tla ancestry-graph [options] [revision] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;-d, &#8211;dir DIR&nbsp;&nbsp;&nbsp;&nbsp;cd to DIR first<br/>
&nbsp;&nbsp;-m, &#8211;merges&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show merges into this development line<br/>
&nbsp;&nbsp;-r, &#8211;reverse&nbsp;&nbsp;&nbsp;&nbsp;list oldest to newest<br/>
&nbsp;&nbsp;-i, &#8211;immediate&nbsp;&nbsp;show only the immediate ancestor<br/>
&nbsp;&nbsp;-p, &#8211;previous&nbsp;&nbsp;&nbsp;show the&nbsp;(namespace)&nbsp;previous revision </p>
<p> Print a list describing the ancestry of a revision. </p>
<h3>tla cat-archive-log</h3>
<p> <code>print the contents of an archived log entry</code> </p>
<p> <code>Usage:</code> tla cat-archive-log [options] revision </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;&#8211;headers&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show only log headers </p>
<p> Retrieve and print the log message for the indicated revision from its archive. </p>
<h3>tla cacherev</h3>
<p> <code>cache a full source tree in an archive</code> </p>
<p> <code>Usage:</code> tla cacherev [options] [revision] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;&#8211;cache DIR&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;cache root for trees with pristines </p>
<p> Cache a full-text copy of the indicated revision in the archive. This can speed up subsequent calls to &quot;tla get&quot; for that and subsequent revisions. </p>
<p> If no revision is specified, but the command is run from within a project tree, cache the latest revision in the default version of that tree. </p>
<h3>tla cachedrevs</h3>
<p> <code>list cached revisions in an archive</code> </p>
<p> <code>Usage:</code> tla cachedrevs [options] [version] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217; </p>
<p> Report which revisions of VERSION have been cached as whole trees in the archive. </p>
<p> See also &quot;tla cacherev -H&quot;. </p>
<h3>tla uncacherev</h3>
<p> <code>remove a cached full source tree from an archive</code> </p>
<p> <code>Usage:</code> tla uncacherev [options] revision [dir] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217; </p>
<p> Remove the cached form of REVISION from its archive. </p>
<p> If REVISION is not specified, but the command is run from within a project tree, uncache the latest revision in the default version of that tree. </p>
<p> Also see &quot;tla cacherev -H&quot;. </p>
<h3>tla archive-meta-info</h3>
<p> <code>report meta-info from an archive</code> </p>
<p> <code>Usage:</code> tla archive-meta-info [options] item-name </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217; </p>
<p> Print the contents of a meta-info file from an archive. For example, </p>
<p>&nbsp;%&nbsp;tla archive-meta-info name </p>
<p> prints the official name of your default archive. </p>
<h3>tla archive-snapshot</h3>
<p> <code>update an archive snapshot</code> </p>
<p> <code>Usage:</code> tla archive-snapshot [options] dir [limit] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217; </p>
<p> Update the directory DIR with a &quot;snapshot&quot; of of an archive (or the part of the archive indicated by LIMIT </p>
<p> For each archive snapshotted, DIR will contain a file and subdirectory (where $ARCH is the name of the archive): </p>
<p>&nbsp;./$ARCH.added<br/>
&nbsp;./$ARCH/ </p>
<p> Similarly, for each category snapshotted, DIR will contain: </p>
<p>&nbsp;./$ARCH/$CAT.added<br/>
&nbsp;./$ARCH/$CAT/ </p>
<p> and so on, recursively, for branches and versions. </p>
<p> For each revision, the snapshot contains: </p>
<p>&nbsp;./$ARCH/$CAT/$BRANCH/$VERSION/$REVISION.added </p>
<p> and that file contains a copy of the patch log entry for that revision. </p>
<p> Snapshots can be used in combination with other tools (&#8216;make&#8217; is suggested) to trigger one-time events in response to new additions to an archive. </p>
<h3>tla archive-version</h3>
<p> <code>list the archive-version in an archive</code> </p>
<p> <code>Usage:</code> tla archive-version [options] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217; </p>
<p> Print the archive format identifier string of an arch archive. </p>
<h3>tla archive-fixup</h3>
<p> <code>fix ancillary files in an archive</code> </p>
<p> <code>Usage:</code> tla archive-fixup [options] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217; </p>
<p> This is a kind of &quot;catch-all&quot; command to fix the non-standard, non-transactional state of an archive. Currently its sole function is to repair .listing files in archives that use them. </p>
<h2>PATCH LOG COMMANDS</h2>
<h3>tla make-log</h3>
<p> <code>initialize a new log file entry</code> </p>
<p> <code>Usage:</code> tla make-log [options] [version] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;-d, &#8211;dir DIR&nbsp;&nbsp;cd to DIR first </p>
<p> Create (if needed) a log entry file in the root of the project tree containing DIR, for the indicated VERSION. </p>
<p> The name of the new log file is printed to standard output. </p>
<h3>tla log-versions</h3>
<p> <code>list patch log versions in a project tree</code> </p>
<p> <code>Usage:</code> tla log-versions [options] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-d, &#8211;dir DIR&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;cd to DIR first<br/>
&nbsp;&nbsp;-a, &#8211;archive ARCHIVE&nbsp;&nbsp;&nbsp;&nbsp;list only logs for ARCHIVE<br/>
&nbsp;&nbsp;-c, &#8211;category CATEGORY&nbsp;&nbsp;list only logs for CATEGORY<br/>
&nbsp;&nbsp;-b, &#8211;branch BRANCH&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;list only logs for BRANCH<br/>
&nbsp;&nbsp;-v, &#8211;vsn VERSION&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;list only logs for VERSION<br/>
&nbsp;&nbsp;-r, &#8211;reverse&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;reverse the sort order </p>
<p> Print the list of versions for which there are patch logs in the project tree containing DIR (or the current directory). </p>
<h3>tla add-log-version</h3>
<p> <code>add a patch log version to a project tree</code> </p>
<p> <code>Usage:</code> tla add-log-version [options] [archive]/version </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;-d, &#8211;dir DIR&nbsp;&nbsp;cd to DIR first </p>
<p> Add an initially empty list of patch log for VERSION to the project tree containing DIR (or the current directory). </p>
<p> A project tree patch log is a pre-requisite for checking the directory in on that version, or updating with patches from that version. </p>
<p> Note that versions recorded for a project tree are recorded by fully qualified version names: an archive name plus the name of a version within that archive. </p>
<h3>tla remove-log-version</h3>
<p> <code>remove a version&#8217;s patch log from a project tree</code> </p>
<p> <code>Usage:</code> tla remove-log-version [options] [archive]/version </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;-d, &#8211;dir DIR&nbsp;&nbsp;cd to DIR first </p>
<p> Remove the patch log for VERSION from the project tree containing DIR (or the current directory). </p>
<p> Use this command with caution &#8212; it erases revision history from the project tree! </p>
<h3>tla logs</h3>
<p> <code>list patch logs for a version in a project tree</code> </p>
<p> <code>Usage:</code> tla logs [options] [[archive]/version &#8230;] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;-d, &#8211;dir DIR&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;cd to DIR first<br/>
&nbsp;&nbsp;-r, &#8211;reverse&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;sort from newest to oldest<br/>
&nbsp;&nbsp;-s, &#8211;summary&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print the summary of each patch<br/>
&nbsp;&nbsp;-c, &#8211;creator&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print the creator of each patch<br/>
&nbsp;&nbsp;-D, &#8211;date&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print the date of each patch<br/>
&nbsp;&nbsp;&#8211;local-merges&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;list merges from the same archive<br/>
&nbsp;&nbsp;&#8211;foreign-merges&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;list merges from other archives<br/>
&nbsp;&nbsp;&#8211;merges&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;list all merges<br/>
&nbsp;&nbsp;-f, &#8211;full&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print full patch level names </p>
<p> Print the list of patches applied to a project tree DIR (or the current directory) from VERSION. </p>
<h3>tla cat-log</h3>
<p> <code>print the contents of a project tree log entry</code> </p>
<p> <code>Usage:</code> tla cat-log [options] revision-spec </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;-d, &#8211;dir DIR&nbsp;&nbsp;cd to DIR first </p>
<p> Retrieve and print the patch log for the indicated revision from a project tree. </p>
<h3>tla changelog</h3>
<p> <code>generate a ChangeLog from a patch log</code> </p>
<p> <code>Usage:</code> tla changelog [options] [[archive]/version] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;-d, &#8211;dir DIR&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;cd to DIR first<br/>
&nbsp;&nbsp;&#8211;no-files&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;exclude file lists from ChangeLog<br/>
&nbsp;&nbsp;&#8211;untagged&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;don&#8217;t implicitly tag the output file<br/>
&nbsp;&nbsp;&#8211;new-entry PATCH,FILE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;make FILE the first&nbsp;(top)&nbsp;entry<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;for patch level PATCH </p>
<p> Generate a ChangeLog for VERSION from the patch log for DIR. </p>
<h3>tla log-for-merge</h3>
<p> <code>generate a log entry body for a merge</code> </p>
<p> <code>Usage:</code> tla log-for-merge [options] [[archive]/version] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;-d, &#8211;dir DIR&nbsp;&nbsp;cd to DIR first<br/>
&nbsp;&nbsp;-r, &#8211;reverse&nbsp;&nbsp;sort from newest to oldest </p>
<p> Generate a log entry body describing a merge into VERSION. </p>
<h3>tla merges</h3>
<p> <code>report where two branches have been merged</code> </p>
<p> <code>Usage:</code> tla merges [options] INTO [FROM] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;-d, &#8211;dir DIR&nbsp;&nbsp;cd to DIR first<br/>
&nbsp;&nbsp;-r, &#8211;reverse&nbsp;&nbsp;sort from newest to oldest<br/>
&nbsp;&nbsp;-f, &#8211;full&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print full patch level names </p>
<p> Print a list of pairs of patch level names: </p>
<p>&nbsp;&nbsp;%s<tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>%s&nbsp;&nbsp;&nbsp;INTO-RVN&nbsp;&nbsp;FROM-RVN</p>
<p> where each pair indicates that at patch level INTO-RVN of INTO, the patch log entry FROM-RVN was added. </p>
<p> FROM may be a branch name, version name, or revision name. If a branch or version name, all merges from that branch or version are reported. If a revision name, only the merge points for that specific revision are reported. </p>
<p> INTO may be a version name or revision name. If a version name, all merge points within that version are printed. If a revision name, all merge points at that revision or earlier are printed. </p>
<p> Output is sorted using patch-level ordering of the first column. </p>
<p> Included patches are listed by full name unless FROM is a revision name. If FROM is a revision, &#8211;full causes its full name to be printed. </p>
<h3>tla new-merges</h3>
<p> <code>list tree patches new to a version</code> </p>
<p> <code>Usage:</code> tla new-merges [options] [[archive]/version] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;-d, &#8211;dir DIR&nbsp;&nbsp;cd to DIR first<br/>
&nbsp;&nbsp;-r, &#8211;reverse&nbsp;&nbsp;sort from newest to oldest </p>
<p> List all patch log entries in the tree containing DIR that have not already been merged with VERSION. </p>
<h2>MULTI-PROJECT CONFIGURATION COMMANDS</h2>
<h3>tla build-config</h3>
<p> <code>instantiate a multi-project config</code> </p>
<p> <code>Usage:</code> tla build-config [options] config </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-d, &#8211;dir DIR&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;cd to DIR first<br/>
&nbsp;&nbsp;&#8211;no-pristines&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;don&#8217;t create pristine copies<br/>
&nbsp;&nbsp;&#8211;link&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;hardlink files to revision library instead of copying<br/>
&nbsp;&nbsp;&#8211;library&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;ensure revisions are in the revision library<br/>
&nbsp;&nbsp;&#8211;sparse&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;add library entries sparsely&nbsp;(&#8211;link, &#8211;library)<br/>
&nbsp;&nbsp;-r, &#8211;release-id&nbsp;&nbsp;&nbsp;&nbsp;overwrite ./=RELEASE-ID for this config </p>
<p> Build the named configuration. See also &quot;tla cat-config -H&quot;. </p>
<h3>tla cat-config</h3>
<p> <code>output information about a multi-project config</code> </p>
<p> <code>Usage:</code> tla cat-config [options] config </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-d, &#8211;dir DIR&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;cd to DIR first<br/>
&nbsp;&nbsp;-o, &#8211;output CFG&nbsp;&nbsp;write the output as config CFG<br/>
&nbsp;&nbsp;-f, &#8211;force&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;overwrite an exiting config&nbsp;(with &#8211;output)<br/>
&nbsp;&nbsp;-s, &#8211;snap&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show current patch levels of subtree packages.<br/>
&nbsp;&nbsp;&#8211;unescaped&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show filenames in unescaped form </p>
<p> Parse and print the indicate config file from a project tree </p>
<p> A config file contains blank lines, comment lines starting with &quot;#&quot;, and config specification lines. The config file called $NAME is stored in a project tree as ./configs/$NAME or as ./$NAME. </p>
<p> A config specification line contains a relative path within a project tree, and a specification of the project or revision to store in that location. </p>
<p> For example, the line: </p>
<p>./src/arch&nbsp;&nbsp;&nbsp;lord [at] emf.net&#8211;2003b/arch&#8211;devo&#8211;1.0 </p>
<p> means that, when building the configuration, the latest revision of arch&#8211;devo&#8211;1.0 should be created within the tree as ./src/arch. </p>
<p> The project specification can be a branch name, version name or the name of a specific revision. </p>
<p> The option &#8211;snap says to examine the project tree to find out which revisions of configured project are printed, and generate a new config specification that references those specific revisions. For example, the output for the line shown above might be: </p>
<p>&nbsp;./src/arch&nbsp;&nbsp;lord [at] emf.net&#8211;2003b/arch&#8211;devo&#8211;1.0&#8211;patch-21 </p>
<p> The option &#8211;output causes the output from this command to be recorded as a new configuration file (or to replace an existing file if &#8211;force is provided). </p>
<h2>COMMANDS FOR BRANCHING AND MERGING</h2>
<h3>tla tag</h3>
<p> <code>create a continuation revision </code> </p>
<p> <code>Usage:</code> tla tag [options] SOURCE-REVISION TAG-VERSION </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;-l, &#8211;log FILE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;commit with log file FILE<br/>
&nbsp;&nbsp;&#8211;no-cacherev&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Do not cacherev tag even if different archive<br/>
&nbsp;&nbsp;&#8211;seal&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;create a version-0 revision<br/>
&nbsp;&nbsp;&#8211;fix&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;create a versionfix revision<br/>
&nbsp;&nbsp;-S, &#8211;setup&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Use&nbsp;`archive-setup&#8217;&nbsp;if necessary;&nbsp;implied by default.<br/>
&nbsp;&nbsp;&#8211;no-setup&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Do not use&nbsp;`archive-setup&#8217;&nbsp;even if necessary. </p>
<p> Create the continuation revision TAG-VERSION (branch point or tag) which is equivalent to SOURCE-REVISION (plus a log entry). </p>
<p> If no log entry is provided, a trivial log entry will be created. </p>
<h3>tla branch</h3>
<p> <code>create a continuation revision </code> </p>
<p> <code>Usage:</code> tla branch [options] [SOURCE] BRANCH </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;-l, &#8211;log FILE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;commit with log file FILE<br/>
&nbsp;&nbsp;&#8211;no-cacherev&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Do not cacherev tag even if different archive<br/>
&nbsp;&nbsp;&#8211;seal&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;create a version-0 revision<br/>
&nbsp;&nbsp;&#8211;fix&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;create a versionfix revision </p>
<p> Create the continuation revision BRANCH (branch point or tag) which is equivalent to SOURCE (plus a log entry). If no log entry is provided, a trivial log entry will be created. </p>
<p> If SOURCE is not specified, the current project tree revision is used, and the project tree is switched to BRANCH </p>
<h3>tla switch</h3>
<p> <code>change the working trees version</code> </p>
<p> <code>Usage:</code> tla switch [options] [package] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;.<br/>
&nbsp;&nbsp;-d, &#8211;dir DIR&nbsp;&nbsp;Change to DIR first.<br/>
&nbsp;&nbsp;-q, &#8211;quiet&nbsp;&nbsp;&nbsp;&nbsp;Suppress progress information </p>
<p> change the working trees version to that of package, and make equivalent to revision. Preserves uncommitted changes. </p>
<p> Note: tla automatically switches to the _latest_ revision in the supplied version if no revision explicitly specified. </p>
<h3>tla update</h3>
<p> <code>update a project tree</code> </p>
<p> <code>Usage:</code> tla update [options] [version/revision] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;-d, &#8211;dir DIR&nbsp;&nbsp;&nbsp;&nbsp;Update project tree in DIR&nbsp;(default&nbsp;`.&#8217;)<br/>
&nbsp;&nbsp;-N, &#8211;forward&nbsp;&nbsp;&nbsp;&nbsp;pass the &#8211;forward option to&nbsp;`patch&#8217;<br/>
&nbsp;&nbsp;&#8211;dest DEST&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Instead of modifying the project tree in-place,<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;make a copy of it to DEST and apply the result to that<br/>
&nbsp;&nbsp;&#8211;unescaped&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show filenames in unescaped form </p>
<p> Update a project tree by getting the latest revision of VERSION (or the default version of the project tree) and then applying a patch set of the differences between the project tree and the highest revision with which it is up-to-date. </p>
<p> If the merge involves conflicts, a warning message is printed, and the new project tree will contain &quot;.rej&quot; files. </p>
<h3>tla replay</h3>
<p> <code>apply revision changesets to a project tree</code> </p>
<p> <code>Usage:</code> tla replay [options] [version/revision&#8230;] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;&#8211;list FILE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;read a list of patches to apply<br/>
&nbsp;&nbsp;&#8211;new&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;replay only new patches<br/>
&nbsp;&nbsp;&#8211;reverse&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;reverse the named patch<br/>
&nbsp;&nbsp;-N, &#8211;forward&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;pass the &#8211;forward option to&nbsp;`patch&#8217;<br/>
&nbsp;&nbsp;-d, &#8211;dir DIR&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Operate on project tree in DIR&nbsp;(default&nbsp;`.&#8217;)<br/>
&nbsp;&nbsp;&#8211;dest DEST&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Instead of modifying the project tree in-place,<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;make a copy of it to DEST and apply the result to that<br/>
&nbsp;&nbsp;&#8211;skip-present&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;skip patches that contain 1 or more patch logs already in this tree<br/>
&nbsp;&nbsp;&#8211;unescaped&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show filenames in unescaped form </p>
<p> The result is formed by applying patches in the latest revision of VERSION (or the default version of the project tree), stopping after the first patch that causes conflicts. If multiple VERSIONs are specified, they are applied in turn. </p>
<p> If one or more specific REVISIONs (including patch-levels) is specified instead, only those patch sets, and no others, will be applied. </p>
<p> With the &#8211;list option, read a list of patches to apply from FILE (- for standard input). Complete revision names should be listed, one per line. replay will stop at the first patch in the list that causes a merge conflict, leaving behind files with names of the form: </p>
<p>,,replay.conflicts-in &#8212;&nbsp;&nbsp;the name of the patch that caused conflicts </p>
<p>,,replay.remaining&nbsp;&nbsp;&nbsp;&nbsp;&#8212;&nbsp;&nbsp;the list of patches not yet applied </p>
<h3>tla star-merge</h3>
<p> <code>merge mutually merged branches</code> </p>
<p> <code>Usage:</code> tla star-merge [options] [FROM] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Override tree archive<br/>
&nbsp;&nbsp;-c, &#8211;changes OUTPUT&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Generate but don&#8217;t apply the changeset.<br/>
&nbsp;&nbsp;-r, &#8211;reference VERSION&nbsp;&nbsp;Set reference version&nbsp;(default: project tree version)<br/>
&nbsp;&nbsp;-N, &#8211;forward&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;pass the &#8211;forward option to&nbsp;`patch&#8217;<br/>
&nbsp;&nbsp;-t, &#8211;three-way&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Perform a 3-way&nbsp;(diff3-style)&nbsp;merge.<br/>
&nbsp;&nbsp;-d, &#8211;dir DIR&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Operate on project tree in DIR&nbsp;(default&nbsp;`.&#8217;)<br/>
&nbsp;&nbsp;&#8211;unescaped&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show filenames in unescaped form </p>
<p> Merge changes from FROM into the project tree, considering common ancestry from the project tree reference version, REFERENCE (which defaults to the tree version of the project tree). If FROM is not given, it defaults to the tree revision. </p>
<p> The purpose of this command is to merge changes between development lines which may have merged in both directions. It uses merge history to attempt to minimize the spurious conflicts that can arise from `mutual merging&#8217;. </p>
<p> FROM indicates a revision (it may be specified as a version name, indicating the latest revision in that version). </p>
<p> TREE is the project tree into which the merge will occur. </p>
<p> Star-merge works by computing the most recent ANCESTOR revision of REFERENCE and FROM and then applying the changeset: </p>
<p>&nbsp;&nbsp;&nbsp;delta&nbsp;(ANCESTOR, FROM) </p>
<p> to TREE. </p>
<p> The &quot;most recent ancestor&quot; is defined as follows: </p>
<p> MAYBE_ANCESTOR_1 is defined as the highest patch level of FROM in REFERENCE for which both TREE and FROM have a patch log. In other words, it is the latest REFERENCE revision of FROM&#8217;s version already merged into TREE. </p>
<p> MAYBE_ANCESTOR_2 is defined as the highest patch level in REFERENCE for which both FROM and REFERENCE have a patch log. In other words, it is the latest revision of REFERENCE already merged into FROM. </p>
<p> MAYBE_ANCESTOR_2, if it is not &quot;nil&quot;, was merged into FROM at some revision of FROM&#8217;s version, which we can call LAST_MERGE_INTO_FROM. </p>
<p> If both MAYBE_ANCESTOR_1 or MAYBE_ANCESTOR_2 are nil, star-merge can do nothing. </p>
<p> If just one of MAYBE_ANCESTOR_1 is MAYBE_ANCESTOR_2 is not nil, then that non-nil value is ANCESTOR. </p>
<p> If both MAYBE_ANCESTOR_1 and MAYBE_ANCESTOR_2 are not nil, then LAST_MERGE_INTO_FROM and MAYBE_ANCESTOR_1 are compared (both are revisions in FROM&#8217;s version). If MAYBE_ANCESTOR_1 is the later revision, then MAYBE_ANCESTOR_1 is ANCESTOR, otherwise, MAYBE_ANCESTOR_2 is ANCESTOR. </p>
<h3>tla apply-delta</h3>
<p> <code>compute a changeset between any two trees or revisions and apply it to a project tree</code> </p>
<p> <code>Usage:</code> tla apply-delta [options] FROM(REVISION|DIR) TO(REVISION|DIR) </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;-N, &#8211;forward&nbsp;&nbsp;&nbsp;&nbsp;pass the &#8211;forward option to&nbsp;`patch&#8217;<br/>
&nbsp;&nbsp;&#8211;cache DIR&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;specify a cache root for pristine copies<br/>
&nbsp;&nbsp;-d, &#8211;dir DIR&nbsp;&nbsp;&nbsp;&nbsp;Operate on project tree in DIR&nbsp;(default&nbsp;`.&#8217;)<br/>
&nbsp;&nbsp;-t, &#8211;three-way&nbsp;&nbsp;Perform a 3-way&nbsp;(diff3-style)&nbsp;merge.<br/>
&nbsp;&nbsp;&#8211;dest DEST&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Instead of modifying the project tree in-place,<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;make a copy of it to DEST and apply the result to that<br/>
&nbsp;&nbsp;&#8211;unescaped&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show filenames in unescaped form </p>
<p> A delta between A and B (both of which may be either a full revision or a project tree) is computed, and then applied to the project tree. </p>
<p> Exit Status Codes: </p>
<p>&nbsp;0&nbsp;&nbsp;No conflict during patch<br/>
&nbsp;1&nbsp;&nbsp;Conflicts occurred during patch<br/>
&nbsp;3&nbsp;&nbsp;Internal Error </p>
<h3>tla missing</h3>
<p> <code>print patches missing from a project tree</code> </p>
<p> <code>Usage:</code> tla missing [options] [version] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;-q, &#8211;quiet&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;produce no ordinary output<br/>
&nbsp;&nbsp;-x, &#8211;exit-status&nbsp;&nbsp;&nbsp;exit non-0 if patches are missing<br/>
&nbsp;&nbsp;-d, &#8211;dir DIR&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;cd to DIR first<br/>
&nbsp;&nbsp;-r, &#8211;reverse&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;sort from newest to oldest<br/>
&nbsp;&nbsp;-s, &#8211;summary&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;display a summary of each missing patch<br/>
&nbsp;&nbsp;-c, &#8211;creator&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;display the creator of each missing patch<br/>
&nbsp;&nbsp;-D, &#8211;date&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;display the date of each missing patch<br/>
&nbsp;&nbsp;-f, &#8211;full&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print full revision names<br/>
&nbsp;&nbsp;&#8211;merges&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print a merge list for each missing patch<br/>
&nbsp;&nbsp;&#8211;skip-present&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;skip patches that contain 1 or more patch logs already in this tree </p>
<p> Print a list of patches missing in the project tree containing DIR (or the current directory) for VERSION (or the default version. of the project tree). </p>
<p> The flag &#8211;merges means, for each patch, to print the list of patches included in the patch in two columns. For example: </p>
<p>&nbsp;&nbsp;PATCH-A&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;PATCH-A<br/>
&nbsp;&nbsp;PATCH-A&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;PATCH-B<br/>
&nbsp;&nbsp;PATCH-A&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;PATCH-C </p>
<p> means that PATCH-A includes the changes from PATCH-B and PATCH-C. (Every patch includes at least itself.) </p>
<p> With -x, if there are missing patches, the command exits with status 1, otherwise with status 0. </p>
<p> With -q, produce no output. </p>
<p> WARNING: At this time, some error conditions *also* exit with error status 1, however, in situations where the caller is not concerned with errors, the exit status is still useful. </p>
<h3>tla join-branch</h3>
<p> <code>add a version as an ancestor of a project tree</code> </p>
<p> <code>Usage:</code> tla join-branch [options] version </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;-d, &#8211;dir DIR&nbsp;&nbsp;&nbsp;&nbsp;Operate on project tree in DIR&nbsp;(default&nbsp;`.&#8217;)<br/>
&nbsp;&nbsp;&#8211;dest DEST&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Instead of modifying the project tree in-place,<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;make a copy of it to DEST and apply the result to that<br/>
&nbsp;&nbsp;&#8211;unescaped&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show filenames in unescaped form </p>
<p> VERSION&#8211;base-0 must be a continuation (e.g. tag). The command replays the changeset for VERSION&#8211;base-0 in the project tree, which has the effect of adding the log for the branch (making the tag an ancestor of the resulting tree). </p>
<h3>tla sync-tree</h3>
<p> <code>unify a project tree&#8217;s patch-log with a given revision</code> </p>
<p> <code>Usage:</code> tla sync-tree [options] revision </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;-d, &#8211;dir DIR&nbsp;&nbsp;&nbsp;&nbsp;Operate on project tree in DIR&nbsp;(default&nbsp;`.&#8217;)<br/>
&nbsp;&nbsp;&#8211;dest DEST&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Instead of modifying the project tree in-place,<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;make a copy of it to DEST and apply the result to that<br/>
&nbsp;&nbsp;&#8211;unescaped&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show filenames in unescaped form </p>
<p> The new project tree is formed by getting the REVISION and adding all patch-log entries from REVISION. No actual merging is performed &#8212; only the patch-log is changed. </p>
<h3>tla delta</h3>
<p> <code>compute a changeset (or diff) between any two trees or revisions</code> </p>
<p> <code>Usage:</code> tla delta [options] (REVISION|TREE)-A (REVISION|TREE)-B [DESTDIR] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;&#8211;cache DIR&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;specify a cache root for pristine copies<br/>
&nbsp;&nbsp;-n, &#8211;no-changeset&nbsp;&nbsp;do not generate a changeset<br/>
&nbsp;&nbsp;&#8211;diffs&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print changeset report with diffs&nbsp;(implies -n)<br/>
&nbsp;&nbsp;&#8211;unescaped&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show filenames in unescaped form </p>
<p> Given (REVISION|TREE)-A and (REVISION|TREE)-B, tla will build a changeset that comprises the changes between REVISION-A and REVISION-B </p>
<p> Example:<br/>
&nbsp;&nbsp;tla delta tla&#8211;devo&#8211;1.1&#8211;patch-6&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;tla&#8211;devo&#8211;1.1&#8211;patch-8 ,,changes </p>
<p>&nbsp;&nbsp;Will pull patch-6 and patch-8 from tla&#8211;devo&#8211;1.1 and compute<br/>
&nbsp;&nbsp;a changeset, which will be saved in a newly created ,,changes<br/>
&nbsp;&nbsp;directory. If you would like a report instead,<br/>
&nbsp;&nbsp;append the &#8211;diffs option</p>
<h2>LOCAL CACHE COMMANDS</h2>
<h3>tla changes</h3>
<p> <code>report about local changes in a project tree</code> </p>
<p> <code>Usage:</code> tla changes [options] [revision] [&#8211; limit&#8230;] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;.<br/>
&nbsp;&nbsp;-d, &#8211;dir DIR&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Change to DIR first.<br/>
&nbsp;&nbsp;-o, &#8211;output DIR&nbsp;&nbsp;Save changeset in DIR&nbsp;(implies &#8211;keep).<br/>
&nbsp;&nbsp;-v, &#8211;verbose&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Verbose changeset report.<br/>
&nbsp;&nbsp;-q, &#8211;quiet&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Suppress progress information<br/>
&nbsp;&nbsp;&#8211;diffs&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Include diffs in the output.<br/>
&nbsp;&nbsp;-k, &#8211;keep&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Don&#8217;t remove the output directory on termination.<br/>
&nbsp;&nbsp;&#8211;link&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;hardlink unchanged files to revision library<br/>
&nbsp;&nbsp;&#8211;unescaped&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show filenames in unescaped form </p>
<p> Generate a patch report describing the differences between the project tree containing DIR (or the current directory) and REVISION. </p>
<p> The default patch level for a given version is the latest level for which the project tree has a patch. The default archive and version is as printed by &quot;tla tree-version&quot;. </p>
<h3>tla file-diff</h3>
<p> <code>show local changes to a file</code> </p>
<p> <code>Usage:</code> tla file-diff [options] file [revision] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;-N, &#8211;new-file&nbsp;&nbsp;Treat missing file as empty </p>
<p> Print diffs between FILE and the corresponding file in a cached copy of REVISION. </p>
<p> The default patch level for a given version is the latest level for which the project tree has a patch. The default archive and version is as printed by &quot;tla tree-version&quot;. </p>
<h3>tla file-find</h3>
<p> <code>find given version of file</code> </p>
<p> <code>Usage:</code> tla file-find [options] file [revision] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;-N, &#8211;new-file&nbsp;&nbsp;&nbsp;Print missing file as&nbsp;`/dev/null&#8217;<br/>
&nbsp;&nbsp;&#8211;unescaped&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show filenames in unescaped form </p>
<p> Print location of file corresponding to FILE in a cached copy of REVISION </p>
<p> The default patch level for a given version is the latest level for which the project tree has a patch. The default archive and version is as printed by &quot;tla tree-version&quot;. </p>
<h3>tla pristines</h3>
<p> <code>list pristine trees in a project tree</code> </p>
<p> <code>Usage:</code> tla pristines [options] [limit] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-d, &#8211;dir DIR&nbsp;&nbsp;&nbsp;cd to DIR first<br/>
&nbsp;&nbsp;-u, &#8211;unlocked&nbsp;&nbsp;return only unlocked pristines<br/>
&nbsp;&nbsp;-l, &#8211;locked&nbsp;&nbsp;&nbsp;&nbsp;return only locked pristines<br/>
&nbsp;&nbsp;-r, &#8211;reverse&nbsp;&nbsp;&nbsp;reverse sort order </p>
<p> Print the list of pristine revisions cached in project tree DIR (or the current directory). </p>
<h3>tla lock-pristine</h3>
<p> <code>lock (or unlock) a pristine tree</code> </p>
<p> <code>Usage:</code> tla lock-pristine [options] revision </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;-d, &#8211;dir DIR&nbsp;&nbsp;cd to DIR first<br/>
&nbsp;&nbsp;-u, &#8211;unlock&nbsp;&nbsp;&nbsp;unlock, rather than lock </p>
<p> Lock the indicated pristine REVISION in the project tree containing DIR (or the current directory). This prevents the revision from being automatically recycled. </p>
<h3>tla add-pristine</h3>
<p> <code>ensure that a project tree has a particular pristine revision</code> </p>
<p> <code>Usage:</code> tla add-pristine [options] revision </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;-d, &#8211;dir DIR&nbsp;&nbsp;cd to DIR first </p>
<p> Extract REVISION from an archive, creating a pristine copy. Store that pristine copy in the current directory&#8217;s project tree </p>
<h3>tla find-pristine</h3>
<p> <code>find and print the path to a pristine revision</code> </p>
<p> <code>Usage:</code> tla find-pristine [options] revision </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;-d, &#8211;dir DIR&nbsp;&nbsp;&nbsp;&nbsp;cd to DIR first<br/>
&nbsp;&nbsp;-u, &#8211;unlocked&nbsp;&nbsp;&nbsp;return only an unlocked pristine<br/>
&nbsp;&nbsp;-l, &#8211;locked&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;return only a locked pristine<br/>
&nbsp;&nbsp;-t, &#8211;tree-only&nbsp;&nbsp;search this tree only, not siblings<br/>
&nbsp;&nbsp;-s, &#8211;silent&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;exit status only </p>
<p> Print the location of a pristine copy of the indicated revision </p>
<h2>REVISION LIBRARY COMMANDS</h2>
<h3>tla my-revision-library</h3>
<p> <code>print or change your revision library path</code> </p>
<p> <code>Usage:</code> tla my-revision-library [options] [dir] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-e, &#8211;errname&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;specify program name for errors<br/>
&nbsp;&nbsp;-d, &#8211;delete&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;unspecify your revision library<br/>
&nbsp;&nbsp;-s, &#8211;silent&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;suppress reassuring messages<br/>
&nbsp;&nbsp;&#8211;search&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;use the full search path<br/>
&nbsp;&nbsp;&#8211;add&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;use the full add path<br/>
&nbsp;&nbsp;&#8211;search-only&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;use the search-only path<br/>
&nbsp;&nbsp;&#8211;add-only&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;use the add-only path<br/>
&nbsp;&nbsp;&#8211;first&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;prepend to the path if setting&nbsp;(default appends) </p>
<p> With no argument, and without -d, print the path to your revision library. </p>
<p> With an argument, record DIR as the path to your revision library in ~/.arch-params/=revision-library </p>
<p> With the option -d (&#8211;delete) and no argument, ensure that you do not have a revision library path set in ~/.arch-params. </p>
<p> If no revision library is set, the program exits with status 1, printing an error message unless the -s (&#8211;silent) option is given. </p>
<h3>tla library-dir</h3>
<p> <code>(alias for my-revision-library)</code> </p>
<p> <code>Usage:</code> tla library-dir [options] [dir] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-e, &#8211;errname&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;specify program name for errors<br/>
&nbsp;&nbsp;-d, &#8211;delete&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;unspecify your revision library<br/>
&nbsp;&nbsp;-s, &#8211;silent&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;suppress reassuring messages<br/>
&nbsp;&nbsp;&#8211;search&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;use the full search path<br/>
&nbsp;&nbsp;&#8211;add&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;use the full add path<br/>
&nbsp;&nbsp;&#8211;search-only&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;use the search-only path<br/>
&nbsp;&nbsp;&#8211;add-only&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;use the add-only path<br/>
&nbsp;&nbsp;&#8211;first&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;prepend to the path if setting&nbsp;(default appends) </p>
<p> With no argument, and without -d, print the path to your revision library. </p>
<p> With an argument, record DIR as the path to your revision library in ~/.arch-params/=revision-library </p>
<p> With the option -d (&#8211;delete) and no argument, ensure that you do not have a revision library path set in ~/.arch-params. </p>
<p> If no revision library is set, the program exits with status 1, printing an error message unless the -s (&#8211;silent) option is given. </p>
<h3>tla library-config</h3>
<p> <code>configure parameters of a revision library</code> </p>
<p> <code>Usage:</code> tla library-config [options] library-dir </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;&#8211;greedy&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;make the library greedy<br/>
&nbsp;&nbsp;&#8211;non-greedy&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;make the library not greedy<br/>
&nbsp;&nbsp;&#8211;sparse&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;make the library sparse<br/>
&nbsp;&nbsp;&#8211;non-sparse&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;make the library not sparse </p>
<p> Set/show various parameters for a revision library. </p>
<h3>tla library-find</h3>
<p> <code>find and print the location of a revision in the revision library</code> </p>
<p> <code>Usage:</code> tla library-find [options] revision </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;-e, &#8211;errname&nbsp;&nbsp;specify program name for errors<br/>
&nbsp;&nbsp;-s, &#8211;silent&nbsp;&nbsp;&nbsp;suppress reassuring messages </p>
<p> Find REVISION in your revision library and print its path. If the revision is not present, print an error message (unless &#8211;silent is specified) and exit with non-0 status. </p>
<h3>tla library-add</h3>
<p> <code>add a revision to the revision library</code> </p>
<p> <code>Usage:</code> tla library-add [options] revision </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;-s, &#8211;sparse&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Don&#8217;t fill in gaps in the library.<br/>
&nbsp;&nbsp;&#8211;non-sparse&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Fill in gaps in the library.<br/>
&nbsp;&nbsp;-L, &#8211;library LIB&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;specify which library to add to<br/>
&nbsp;&nbsp;&#8211;for-links PATH&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;require a lib on the same device as PATH<br/>
&nbsp;&nbsp;&#8211;unescaped&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show filenames in unescaped form </p>
<p> Add REVISION to your revision library. </p>
<p> This command has no effect and exits with status 0 if the indicated revision is already in the library. </p>
<h3>tla library-remove</h3>
<p> <code>remove a revision from the revision library</code> </p>
<p> <code>Usage:</code> tla library-remove [options] revision </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217; </p>
<p> Remove REVISION from your revision library. </p>
<p> If the revision is not present, print an error message and exit with non-0 status. </p>
<h3>tla library-archives</h3>
<p> <code>list the archives in your revision library</code> </p>
<p> <code>Usage:</code> tla library-archives [options] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit. </p>
<p> List all archives with records in the revision library. </p>
<h3>tla library-categories</h3>
<p> <code>list the categories in your revision library</code> </p>
<p> <code>Usage:</code> tla library-categories [options] [archive] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217; </p>
<p> List all categories within a given archive in the revision library. </p>
<h3>tla library-branches</h3>
<p> <code>list the branches in a library category</code> </p>
<p> <code>Usage:</code> tla library-branches [options] [category] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217; </p>
<p> List all branches within CATEGORY in the revision library. </p>
<h3>tla library-versions</h3>
<p> <code>list the versions in a library branch</code> </p>
<p> <code>Usage:</code> tla library-versions [options] [branch] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;-r, &#8211;reverse&nbsp;&nbsp;sort from newest to oldest </p>
<p> List all versions within a particular archive/branch with records in the revision library. </p>
<h3>tla library-revisions</h3>
<p> <code>list the revisions in a library version</code> </p>
<p> <code>Usage:</code> tla library-revisions [options] [version] </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;-r, &#8211;reverse&nbsp;&nbsp;sort from newest to oldest<br/>
&nbsp;&nbsp;-f, &#8211;full&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;list fully qualified names<br/>
&nbsp;&nbsp;-s, &#8211;summary&nbsp;&nbsp;print a summary of each patch<br/>
&nbsp;&nbsp;-c, &#8211;creator&nbsp;&nbsp;print the creator of each patch<br/>
&nbsp;&nbsp;-D, &#8211;date&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print the date of each patch </p>
<p> List all revisions within a particular archive/version with records in the revision library. </p>
<h3>tla library-log</h3>
<p> <code>output a log message from the revision library</code> </p>
<p> <code>Usage:</code> tla library-log [options] revision </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;-s, &#8211;silent&nbsp;&nbsp;&nbsp;suppress reassuring messages </p>
<p> Print the log message for REVISION from the library. </p>
<h3>tla library-file</h3>
<p> <code>find a file in a revision library</code> </p>
<p> <code>Usage:</code> tla library-file [options] file revision </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;&#8211;id&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;interpret FILE as an inventory id<br/>
&nbsp;&nbsp;&#8211;this&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;interpret FILE as a file within a project tree </p>
<p> Find FILE in REVISION in your revision library and print its path. If the revision or file is not present, print an error message and exit with non-0 status. </p>
<h2>PUBLISHED REVISIONS COMMANDS</h2>
<h3>tla grab</h3>
<p> <code>grab a published revision</code> </p>
<p> <code>Usage:</code> tla grab [options] location </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit. </p>
<p> Grabs a published revision from LOCATION. </p>
<h2>MISCELLANEOUS SCRIPTING SUPPORT</h2>
<h3>tla parse-package-name</h3>
<p> <code>parse a package name</code> </p>
<p> <code>Usage:</code> tla parse-package-name [options] name </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-A, &#8211;archive&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Override&nbsp;`my-default-archive&#8217;<br/>
&nbsp;&nbsp;-a, &#8211;arch&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print the archive name<br/>
&nbsp;&nbsp;&#8211;non-arch&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print the non-archive part of the name<br/>
&nbsp;&nbsp;-c, &#8211;category&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print the category name<br/>
&nbsp;&nbsp;-b, &#8211;branch&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print the branch name<br/>
&nbsp;&nbsp;-p, &#8211;package&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print the package name<br/>
&nbsp;&nbsp;-v, &#8211;vsn&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print the version id<br/>
&nbsp;&nbsp;&#8211;package-version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print the category&#8211;branch&#8211;version<br/>
&nbsp;&nbsp;-l, &#8211;lvl&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print the patch level<br/>
&nbsp;&nbsp;&#8211;patch-level&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;synonym for &#8211;lvl </p>
<p> Options -b, -B, -p, -v, and -l cancel each other. </p>
<p> For -b, -v, and -l, just the id string is printed without &quot;&#8211;&quot;. </p>
<p> For -p, the output is &quot;&lt;basename&gt;&#8211;&lt;branch&gt;&quot;. </p>
<h3>tla valid-package-name</h3>
<p> <code>test a package name for validity</code> </p>
<p> <code>Usage:</code> tla valid-package-name [options] name </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;-e, &#8211;errname&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;specify program name for errors<br/>
&nbsp;&nbsp;&#8211;archive&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;require and explicit archive<br/>
&nbsp;&nbsp;&#8211;no-archive&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;prohibit and explicit archive<br/>
&nbsp;&nbsp;-c, &#8211;category&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;require a category<br/>
&nbsp;&nbsp;-p, &#8211;package&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;require category, permit branch<br/>
&nbsp;&nbsp;-v, &#8211;vsn&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;require a version number<br/>
&nbsp;&nbsp;-l, &#8211;patch-level&nbsp;&nbsp;require a patch level<br/>
&nbsp;&nbsp;&#8211;lvl&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;synonym for &#8211;patch-level<br/>
&nbsp;&nbsp;-t, &#8211;tolerant&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;tolerate more specific names </p>
<p> Exit with status 0 if PACKAGE is a valid package name, status 1 otherwise. </p>
<p> By default, require a basename or basename plus branch label. </p>
<p> Options -v and -l cancel -b and vice versa. </p>
<p> Option -l implies -v. </p>
<p> If an error name is specified (-e or &#8211;errname), then invalid names cause an error message on stdout. Otherwise, the exit status is the only output. </p>
<p> By default, validation is strict. For example, -b checks for a valid basename and does not permit a branch label or version number. </p>
<p> With -t, more specific names are permitted. For example, -b will permit a branch name, version number, and patch level. </p>
<h3>tla escape</h3>
<p> <code>print strings in escaped or unescaped form</code> </p>
<p> <code>Usage:</code> tla escape [&#8211;unescaped] string </p>
<p>&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a help message and exit.<br/>
&nbsp;&nbsp;-H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display a verbose help message and exit.<br/>
&nbsp;&nbsp;-V, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;Display a release identifier string<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and exit.<br/>
&nbsp;&nbsp;&#8211;unescaped&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show filenames in unescaped form </p>
<p> Using Pika escaping rules. </p>
<h2>ENVIRONMENT</h2>
<dl>
<dt><i>EDITOR</i></dt>
<dd> If $<code>EDITOR</code> is set, use its value as the path of the text editor <code>arch</code> is to run when asking the user for text input. If unset, log messages must be given on the command line using the `-L&#8217; parameter or in the file created by `tla make-log&#8217;.</dd>
<dt><i>HOME</i></dt>
<dd> User&#8217;s home directory, where <code>arch</code> looks for <i>.arch-cache/</i> and <i>.arch-params/ .</i> </dd>
<dt><i>http_proxy HTTP_PROXY</i></dt>
<dd> If $<code>http_proxy</code> or $<code>HTTP_PROXY</code> is set, <code>arch</code> used its value as the URL of the proxy to use for WebDAV accesses. $<code>http_proxy</code> has higher priority than $<code>HTTP_PROXY</code>. If unset, no proxy is used.</dd>
<dt><i>TMPDIR</i></dt>
<dd> If $<code>TMPDIR</code> is set, <code>arch</code> creates temporary files in the given directory. Otherwise, it uses `/tmp&#8217;.</dd></dl>
<h2>FILES</h2>
<dl>
<dt><i>${HOME}/.arch-cache/</i></dt>
<dd> Directory where <code>arch</code> caches archive data</dd>
<dt><i>${HOME}/.arch-params/</i></dt>
<dd> Directory where all the user&#8217;s settings are stored.</dd>
<dt><i>${HOME}/.arch-params/hook</i></dt>
<dd> Hook script called after every execution of tla.</dd>
<dt><i>${HOME}/.arch-params/signing/</i></dt>
<dd> Directory where the commands for signing and checking signatures are stored.</dd></dl>
<h2>SEE ALSO</h2>
<p> <code><a rel="nofollow" href="http://gnuarch.org/,">http://gnuarch.org/,</a></code> <code><a rel="nofollow" href="http://wiki.gnuarch.org/">http://wiki.gnuarch.org/</a></code></p>

---

title: "bzr(1)"
name: "bzr"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bzr/"
description: "bzr – Bazaar next-generation distributed version control"
---

<p> bzr - Bazaar next-generation distributed version control  </p>
<h2>SYNOPSIS</h2>
<p> <code>bzr</code> <i>command</i> [ <i>command_options</i> ] <br/>
 <code>bzr</code> <code>help</code> <br/>
 <code>bzr</code> <code>help</code> <i>command</i>  </p>
<h2>DESCRIPTION</h2>
<p> Bazaar (or bzr) is a distributed version control system that is powerful, friendly, and scalable. Bazaar is a project of Canonical Ltd and part of the GNU Project to develop a free operating system. </p>
<p> Bazaar keeps track of changes to software source code (or similar information); lets you explore who changed it, when, and why; merges concurrent changes; and helps people work together in a team.  </p>
<h2>COMMAND OVERVIEW</h2>
<dl>
<dt><code>bzr add [FILE...]</code></dt>
<dd> <p> Add specified files or directories. </p>
 </dd>
<dt><code>bzr alias [NAME]</code></dt>
<dd> <p> Set/unset and display aliases. </p>
 </dd>
<dt><code>bzr annotate FILENAME</code></dt>
<dd> <p> Show the origin of each line in a file. </p>
 </dd>
<dt><code>bzr bind [LOCATION]</code></dt>
<dd> <p> Convert the current branch into a checkout of the supplied branch. </p>
 </dd>
<dt><code>bzr branch FROM_LOCATION [TO_LOCATION]</code></dt>
<dd> <p> Create a new branch that is a copy of an existing branch. </p>
 </dd>
<dt><code>bzr branches [LOCATION]</code></dt>
<dd> <p> List the branches available at the current location. </p>
 </dd>
<dt><code>bzr break-lock [LOCATION]</code></dt>
<dd> <p> Break a dead lock. </p>
 </dd>
<dt><code>bzr cat FILENAME</code></dt>
<dd> <p> Write the contents of a file as of a given revision to standard output. </p>
 </dd>
<dt><code>bzr check [PATH]</code></dt>
<dd> <p> Validate working tree structure, branch consistency and repository history. </p>
 </dd>
<dt><code>bzr checkout [BRANCH_LOCATION] [TO_LOCATION]</code></dt>
<dd> <p> Create a new checkout of an existing branch. </p>
 </dd>
<dt><code>bzr clean-tree</code></dt>
<dd> <p> Remove unwanted files from working tree. </p>
 </dd>
<dt><code>bzr commit [SELECTED...]</code></dt>
<dd> <p> Commit changes into a new revision. </p>
 </dd>
<dt><code>bzr config [NAME]</code></dt>
<dd> <p> Display, set or remove a configuration option. </p>
 </dd>
<dt><code>bzr conflicts</code></dt>
<dd> <p> List files with conflicts. </p>
 </dd>
<dt><code>bzr deleted</code></dt>
<dd> <p> List files deleted in the working tree. </p>
 </dd>
<dt><code>bzr diff [FILE...]</code></dt>
<dd> <p> Show differences in the working tree, between revisions or branches. </p>
 </dd>
<dt><code>bzr dpush [LOCATION]</code></dt>
<dd> <p> Push into a different VCS without any custom bzr metadata. </p>
 </dd>
<dt><code>bzr export DEST [BRANCH_OR_SUBDIR]</code></dt>
<dd> <p> Export current or past revision to a destination directory or archive. </p>
 </dd>
<dt><code>bzr help [TOPIC]</code></dt>
<dd> <p> Show help on a command or other topic. </p>
 </dd>
<dt><code>bzr ignore [NAME_PATTERN...]</code></dt>
<dd> <p> Ignore specified files or patterns. </p>
 </dd>
<dt><code>bzr ignored</code></dt>
<dd> <p> List ignored files and the patterns that matched them. </p>
 </dd>
<dt><code>bzr info [LOCATION]</code></dt>
<dd> <p> Show information about a working tree, branch or repository. </p>
 </dd>
<dt><code>bzr init [LOCATION]</code></dt>
<dd> <p> Make a directory into a versioned branch. </p>
 </dd>
<dt><code>bzr init-repository LOCATION</code></dt>
<dd> <p> Create a shared repository for branches to share storage space. </p>
 </dd>
<dt><code>bzr join TREE</code></dt>
<dd> <p> Combine a tree into its containing tree. </p>
 </dd>
<dt><code>bzr log [FILE...]</code></dt>
<dd> <p> Show historical log for a branch or subset of a branch. </p>
 </dd>
<dt><code>bzr ls [PATH]</code></dt>
<dd> <p> List files in a tree. </p>
 </dd>
<dt><code>bzr merge [LOCATION]</code></dt>
<dd> <p> Perform a three-way merge. </p>
 </dd>
<dt><code>bzr missing [OTHER_BRANCH]</code></dt>
<dd> <p> Show unmerged/unpulled revisions between two branches. </p>
 </dd>
<dt><code>bzr mkdir DIR...</code></dt>
<dd> <p> Create a new versioned directory. </p>
 </dd>
<dt><code>bzr mv [NAMES...]</code></dt>
<dd> <p> Move or rename a file. </p>
 </dd>
<dt><code>bzr nick [NICKNAME]</code></dt>
<dd> <p> Print or set the branch nickname. </p>
 </dd>
<dt><code>bzr pack [BRANCH_OR_REPO]</code></dt>
<dd> <p> Compress the data within a repository. </p>
 </dd>
<dt><code>bzr plugins</code></dt>
<dd> <p> List the installed plugins. </p>
 </dd>
<dt><code>bzr pull [LOCATION]</code></dt>
<dd> <p> Turn this branch into a mirror of another branch. </p>
 </dd>
<dt><code>bzr push [LOCATION]</code></dt>
<dd> <p> Update a mirror of this branch. </p>
 </dd>
<dt><code>bzr reconcile [BRANCH]</code></dt>
<dd> <p> Reconcile bzr metadata in a branch. </p>
 </dd>
<dt><code>bzr reconfigure [LOCATION]</code></dt>
<dd> <p> Reconfigure the type of a bzr directory. </p>
 </dd>
<dt><code>bzr remerge [FILE...]</code></dt>
<dd> <p> Redo a merge. </p>
 </dd>
<dt><code>bzr remove [FILE...]</code></dt>
<dd> <p> Remove files or directories. </p>
 </dd>
<dt><code>bzr remove-branch [LOCATION]</code></dt>
<dd> <p> Remove a branch. </p>
 </dd>
<dt><code>bzr remove-tree [LOCATION...]</code></dt>
<dd> <p> Remove the working tree from a given branch/checkout. </p>
 </dd>
<dt><code>bzr renames [DIR]</code></dt>
<dd> <p> Show list of renamed files. </p>
 </dd>
<dt><code>bzr resolve [FILE...]</code></dt>
<dd> <p> Mark a conflict as resolved. </p>
 </dd>
<dt><code>bzr revert [FILE...]</code></dt>
<dd> <p> Revert files to a previous revision. </p>
 </dd>
<dt><code>bzr revno [LOCATION]</code></dt>
<dd> <p> Show current revision number. </p>
 </dd>
<dt><code>bzr root [FILENAME]</code></dt>
<dd> <p> Show the tree root directory. </p>
 </dd>
<dt><code>bzr send [SUBMIT_BRANCH] [PUBLIC_BRANCH]</code></dt>
<dd> <p> Mail or create a merge-directive for submitting changes. </p>
 </dd>
<dt><code>bzr serve</code></dt>
<dd> <p> Run the bzr server. </p>
 </dd>
<dt><code>bzr shelve [FILE...]</code></dt>
<dd> <p> Temporarily set aside some changes from the current tree. </p>
 </dd>
<dt><code>bzr sign-my-commits [LOCATION] [COMMITTER]</code></dt>
<dd> <p> Sign all commits by a given committer. </p>
 </dd>
<dt><code>bzr split TREE</code></dt>
<dd> <p> Split a subdirectory of a tree into a separate tree. </p>
 </dd>
<dt><code>bzr status [FILE...]</code></dt>
<dd> <p> Display status summary. </p>
 </dd>
<dt><code>bzr switch [TO_LOCATION]</code></dt>
<dd> <p> Set the branch of a checkout and update. </p>
 </dd>
<dt><code>bzr tag [TAG_NAME]</code></dt>
<dd> <p> Create, remove or modify a tag naming a revision. </p>
 </dd>
<dt><code>bzr tags</code></dt>
<dd> <p> List tags. </p>
 </dd>
<dt><code>bzr testament [BRANCH]</code></dt>
<dd> <p> Show testament (signing-form) of a revision. </p>
 </dd>
<dt><code>bzr unbind</code></dt>
<dd> <p> Convert the current checkout into a regular branch. </p>
 </dd>
<dt><code>bzr uncommit [LOCATION]</code></dt>
<dd> <p> Remove the last committed revision. </p>
 </dd>
<dt><code>bzr unshelve [SHELF_ID]</code></dt>
<dd> <p> Restore shelved changes. </p>
 </dd>
<dt><code>bzr update [DIR]</code></dt>
<dd> <p> Update a working tree to a new revision. </p>
 </dd>
<dt><code>bzr upgrade [URL]</code></dt>
<dd> <p> Upgrade a repository, branch or working tree to a newer format. </p>
 </dd>
<dt><code>bzr verify-signatures [LOCATION]</code></dt>
<dd> <p> Verify all commit signatures. </p>
 </dd>
<dt><code>bzr version</code></dt>
<dd> <p> Show version of bzr. </p>
 </dd>
<dt><code>bzr version-info [LOCATION]</code></dt>
<dd> <p> Show version information about this tree. </p>
 </dd>
<dt><code>bzr view [FILE...]</code></dt>
<dd> <p> Manage filtered views. </p>
 </dd>
<dt><code>bzr whoami [NAME]</code></dt>
<dd> <p> Show or set bzr user id. </p>
 </dd></dl>
<h2>COMMAND REFERENCE</h2>
<h3>bzr --help</h3>
<p> Alias for &quot;help&quot;, see &quot;bzr help&quot;.  </p>
<h3>bzr -?</h3>
<p> Alias for &quot;help&quot;, see &quot;bzr help&quot;.  </p>
<h3>bzr -h</h3>
<p> Alias for &quot;help&quot;, see &quot;bzr help&quot;.  </p>
<h3>bzr ?</h3>
<p> Alias for &quot;help&quot;, see &quot;bzr help&quot;.  </p>
<h3>bzr add [FILE...]</h3>
<p> Options: <br/>
&nbsp;--dry-run&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show what would be done, but don&#8217;t <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;actually do anything. <br/>
&nbsp;--file-ids-from ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Lookup file ids from this tree. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--no-recurse&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Don&#8217;t recursively add the contents of <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;directories. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> See also: ignore, remove </p>
<p> Add specified files or directories. </p>
<p> In non-recursive mode, all the named items are added, regardless of whether they were previously ignored. A warning is given if any of the named files are already versioned. </p>
<p> In recursive mode (the default), files are treated the same way but the behaviour for directories is different. Directories that are already versioned do not give a warning. All directories, whether already versioned or not, are searched for files or subdirectories that are neither versioned or ignored, and these are added. This search proceeds recursively into versioned directories. If no names are given &#8216;.&#8216; is assumed. </p>
<p> A warning will be printed when nested trees are encountered, unless they are explicitly ignored. </p>
<p> Therefore simply saying &#8216;bzr add&#8217; will version all files that are currently unknown. </p>
<p> Adding a file whose parent directory is not versioned will implicitly add the parent, and so on up to the root. This means you should never need to explicitly add a directory, they&#8217;ll just get added when you add a file in the directory. </p>
<p> --dry-run will show which files would be added, but not actually add them. </p>
<p> --file-ids-from will try to use the file ids from the supplied path. It looks up ids trying to find a matching parent directory with the same filename, and then by pure path. This option is rarely needed but can be useful when adding the same logical file into two branches that will be merged later (without showing the two different adds as a conflict). It is also useful when merging another project into a subdirectory of this one. </p>
<p> Any files matching patterns in the ignore list will not be added unless they are explicitly mentioned. </p>
<p> In recursive mode, files larger than the configuration option add.maximum_file_size will be skipped. Named items are never skipped due to file size. </p>
<h3>bzr alias [NAME]</h3>
<p> Options: <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--remove&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Remove the alias. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> Set/unset and display aliases. </p>
<p> Examples: <br/>
&nbsp;Show the current aliases: </p>
<p> <br/>
&nbsp;&nbsp;bzr alias </p>
<p> <br/>
&nbsp;Show the alias specified for&nbsp;&#8216;ll&#8217;: </p>
<p> <br/>
&nbsp;&nbsp;bzr alias ll </p>
<p> <br/>
&nbsp;Set an alias for&nbsp;&#8216;ll&#8217;: </p>
<p> <br/>
&nbsp;&nbsp;bzr alias ll=&quot;log --line -r-10..-1&quot; </p>
<p> <br/>
&nbsp;To remove an alias for&nbsp;&#8216;ll&#8217;: </p>
<p> <br/>
&nbsp;&nbsp;bzr alias --remove ll </p>
<h3>bzr ann</h3>
<p> Alias for &quot;annotate&quot;, see &quot;bzr annotate&quot;.  </p>
<h3>bzr annotate FILENAME</h3>
<p> Options: <br/>
&nbsp;--all&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show annotations on all lines. <br/>
&nbsp;--directory ARG, -d&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Branch to operate on, instead of working <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;directory. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--long&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show commit date in annotations. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--revision ARG, -r&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;See&nbsp;&quot;help revisionspec&quot;&nbsp;for details. <br/>
&nbsp;--show-ids&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show internal object ids. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> Aliases: ann, blame, praise </p>
<p> Show the origin of each line in a file. </p>
<p> This prints out the given file with an annotation on the left side indicating which revision, author and date introduced the change. </p>
<p> If the origin is the same for a run of consecutive lines, it is shown only at the top, unless the --all option is given. </p>
<h3>bzr bind [LOCATION]</h3>
<p> Options: <br/>
&nbsp;--directory ARG, -d&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Branch to operate on, instead of working <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;directory. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> See also: checkouts, unbind </p>
<p> Convert the current branch into a checkout of the supplied branch. If no branch is supplied, rebind to the last bound location. </p>
<p> Once converted into a checkout, commits must succeed on the master branch before they will be applied to the local branch. </p>
<p> Bound branches use the nickname of its master branch unless it is set locally, in which case binding will update the local nickname to be that of the master. </p>
<h3>bzr blame</h3>
<p> Alias for &quot;annotate&quot;, see &quot;bzr annotate&quot;.  </p>
<h3>bzr branch FROM_LOCATION [TO_LOCATION]</h3>
<p> Options: <br/>
&nbsp;--bind&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Bind new branch to from location. <br/>
&nbsp;--files-from ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Get file contents from this tree. <br/>
&nbsp;--hardlink&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Hard-link working tree files where <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;possible. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--no-tree&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Create a branch without a working-tree. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--revision ARG, -r&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;See&nbsp;&quot;help revisionspec&quot;&nbsp;for details. <br/>
&nbsp;--stacked&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Create a stacked branch referring to the <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;source branch. The new branch will <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;depend on the availability of the source <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;branch for all operations. <br/>
&nbsp;--standalone&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Do not use a shared repository, even if <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;available. <br/>
&nbsp;--switch&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Switch the checkout in the current <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;directory to the new branch. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--use-existing-dir&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;By default branch will fail if the <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;target directory exists, but does not <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;already have a control directory.&nbsp;&nbsp;This <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;flag will allow branch to proceed. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> Aliases: get, clone </p>
<p> See also: checkout </p>
<p> Create a new branch that is a copy of an existing branch. </p>
<p> If the TO_LOCATION is omitted, the last component of the FROM_LOCATION will be used. In other words, &quot;branch ../foo/bar&quot; will attempt to create ./bar. If the FROM_LOCATION has no / or path separator embedded, the TO_LOCATION is derived from the FROM_LOCATION by stripping a leading scheme or drive identifier, if any. For example, &quot;branch lp:foo-bar&quot; will attempt to create ./foo-bar. </p>
<p> To retrieve the branch as of a particular revision, supply the --revision parameter, as in &quot;branch foo/bar -r 5&quot;. </p>
<p> The synonyms &#8216;clone&#8217; and &#8216;get&#8217; for this command are deprecated. </p>
<h3>bzr branches [LOCATION]</h3>
<p> Options: <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--recursive, -R&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Recursively scan for branches rather <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;than just looking in the specified <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;location. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> List the branches available at the current location. </p>
<p> This command will print the names of all the branches at the current location. </p>
<h3>bzr break-lock [LOCATION]</h3>
<p> Options: <br/>
&nbsp;--config&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;LOCATION is the directory where the <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;config lock is. <br/>
&nbsp;--force&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Do not ask for confirmation before <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;breaking the lock. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> Break a dead lock. </p>
<p> This command breaks a lock on a repository, branch, working directory or config file. </p>
<p> CAUTION: Locks should only be broken when you are sure that the process holding the lock has been stopped. </p>
<p> You can get information on what locks are open via the &#8216;bzr info [location]&#8216; command. </p>
<p> Examples: <br/>
&nbsp;bzr break-lock <br/>
&nbsp;bzr break-lock bzr+<a href="ssh://example.com/bzr/foo">ssh://example.com/bzr/foo</a> <br/>
&nbsp;bzr break-lock --conf&nbsp;~/.bazaar </p>
<h3>bzr cat FILENAME</h3>
<p> Options: <br/>
&nbsp;--directory ARG, -d&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Branch to operate on, instead of working <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;directory. <br/>
&nbsp;--filters&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Apply content filters to display the <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;convenience form. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--name-from-revision&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The path name in the old tree. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--revision ARG, -r&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;See&nbsp;&quot;help revisionspec&quot;&nbsp;for details. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> See also: ls </p>
<p> Write the contents of a file as of a given revision to standard output. </p>
<p> If no revision is nominated, the last revision is used. </p>
<p> Note: Take care to redirect standard output when using this command on a binary file. </p>
<h3>bzr check [PATH]</h3>
<p> Options: <br/>
&nbsp;--branch&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Check the branch related to the current <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;directory. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--repo&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Check the repository related to the <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;current directory. <br/>
&nbsp;--tree&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Check the working tree related to the <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;current directory. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> See also: reconcile </p>
<p> Validate working tree structure, branch consistency and repository history. </p>
<p> This command checks various invariants about branch and repository storage to detect data corruption or bzr bugs. </p>
<p> The working tree and branch checks will only give output if a problem is detected. The output fields of the repository check are: </p>
<p> revisions <br/>
&nbsp;This is just the number of revisions checked.&nbsp;&nbsp;It doesn&#8217;t <br/>
&nbsp;indicate a problem. </p>
<p> versionedfiles <br/>
&nbsp;This is just the number of versionedfiles checked.&nbsp;&nbsp;It <br/>
&nbsp;doesn&#8217;t indicate a problem. </p>
<p> unreferenced ancestors <br/>
&nbsp;Texts that are ancestors of other texts, but <br/>
&nbsp;are not properly referenced by the revision ancestry.&nbsp;&nbsp;This is a <br/>
&nbsp;subtle problem that Bazaar can work around. </p>
<p> unique file texts <br/>
&nbsp;This is the total number of unique file contents <br/>
&nbsp;seen in the checked revisions.&nbsp;&nbsp;It does not indicate a problem. </p>
<p> repeated file texts <br/>
&nbsp;This is the total number of repeated texts seen <br/>
&nbsp;in the checked revisions.&nbsp;&nbsp;Texts can be repeated when their file <br/>
&nbsp;entries are modified, but the file contents are not.&nbsp;&nbsp;It does not <br/>
&nbsp;indicate a problem. </p>
<p> If no restrictions are specified, all Bazaar data that is found at the given location will be checked. </p>
<p> Examples: </p>
<p> <br/>
&nbsp;Check the tree and branch at&nbsp;&#8216;foo&#8217;: </p>
<p> <br/>
&nbsp;&nbsp;bzr check --tree --branch foo </p>
<p> <br/>
&nbsp;Check only the repository at&nbsp;&#8216;bar&#8217;: </p>
<p> <br/>
&nbsp;&nbsp;bzr check --repo bar </p>
<p> <br/>
&nbsp;Check everything at&nbsp;&#8216;baz&#8217;: </p>
<p> <br/>
&nbsp;&nbsp;bzr check baz </p>
<h3>bzr checkin</h3>
<p> Alias for &quot;commit&quot;, see &quot;bzr commit&quot;.  </p>
<h3>bzr checkout [BRANCH_LOCATION] [TO_LOCATION]</h3>
<p> Options: <br/>
&nbsp;--files-from ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Get file contents from this tree. <br/>
&nbsp;--hardlink&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Hard-link working tree files where <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;possible. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--lightweight&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Perform a lightweight checkout. <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Lightweight checkouts depend on access <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;to the branch for every operation. <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Normal checkouts can perform common <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;operations like diff and status without <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;such access, and also support local <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;commits. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--revision ARG, -r&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;See&nbsp;&quot;help revisionspec&quot;&nbsp;for details. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> Alias: co </p>
<p> See also: branch, checkouts </p>
<p> Create a new checkout of an existing branch. </p>
<p> If BRANCH_LOCATION is omitted, checkout will reconstitute a working tree for the branch found in &#8216;.&#8216;. This is useful if you have removed the working tree or if it was never created - i.e. if you pushed the branch to its current location using SFTP. </p>
<p> If the TO_LOCATION is omitted, the last component of the BRANCH_LOCATION will be used. In other words, &quot;checkout ../foo/bar&quot; will attempt to create ./bar. If the BRANCH_LOCATION has no / or path separator embedded, the TO_LOCATION is derived from the BRANCH_LOCATION by stripping a leading scheme or drive identifier, if any. For example, &quot;checkout lp:foo-bar&quot; will attempt to create ./foo-bar. </p>
<p> To retrieve the branch as of a particular revision, supply the --revision parameter, as in &quot;checkout foo/bar -r 5&quot;. Note that this will be immediately out of date [so you cannot commit] but it may be useful (i.e. to examine old code.) </p>
<h3>bzr ci</h3>
<p> Alias for &quot;commit&quot;, see &quot;bzr commit&quot;.  </p>
<h3>bzr clean-tree</h3>
<p> Options: <br/>
&nbsp;--detritus&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Delete conflict files, merge and revert <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;backups, and failed selftest dirs. <br/>
&nbsp;--directory ARG, -d&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Branch to operate on, instead of working <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;directory. <br/>
&nbsp;--dry-run&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show files to delete instead of deleting <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;them. <br/>
&nbsp;--force&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Do not prompt before deleting. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--ignored&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Delete all ignored files. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--unknown&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Delete files unknown to bzr&nbsp;(default). <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> Remove unwanted files from working tree. </p>
<p> By default, only unknown files, not ignored files, are deleted. Versioned files are never deleted. </p>
<p> Another class is &#8216;detritus&#8217;, which includes files emitted by bzr during normal operations and selftests. (The value of these files decreases with time.) </p>
<p> If no options are specified, unknown files are deleted. Otherwise, option flags are respected, and may be combined. </p>
<p> To check what clean-tree will do, use --dry-run. </p>
<h3>bzr clone</h3>
<p> Alias for &quot;branch&quot;, see &quot;bzr branch&quot;.  </p>
<h3>bzr co</h3>
<p> Alias for &quot;checkout&quot;, see &quot;bzr checkout&quot;.  </p>
<h3>bzr commit [SELECTED...]</h3>
<p> Options: <br/>
&nbsp;--author ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Set the author&#8217;s name, if it&#8217;s different <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;from the committer. <br/>
&nbsp;--commit-time ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Manually set a commit time using commit <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;date format, e.g.&nbsp;&#8216;2009-10-10 08:00:00 <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;+0100&#8217;. <br/>
&nbsp;--exclude ARG, -x&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Do not consider changes made to a given <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;path. <br/>
&nbsp;--file MSGFILE, -F&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Take commit message from this file. <br/>
&nbsp;--fixes ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Mark a bug as being fixed by this <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;revision&nbsp;(see&nbsp;&quot;bzr help bugs&quot;). <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--local&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Perform a local commit in a bound <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;branch.&nbsp;&nbsp;Local commits are not pushed to <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;the master branch until a normal commit <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;is performed. <br/>
&nbsp;--lossy&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;When committing to a foreign version <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;control system do not push data that can <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;not be natively represented. <br/>
&nbsp;--message ARG, -m&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Description of the new revision. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--show-diff, -p&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;When no message is supplied, show the <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;diff along with the status summary in <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;the message editor. <br/>
&nbsp;--strict&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Refuse to commit if there are unknown <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;files in the working tree. <br/>
&nbsp;--unchanged&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Commit even if nothing has changed. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> Aliases: ci, checkin </p>
<p> See also: add, bugs, hooks, uncommit </p>
<p> Commit changes into a new revision. </p>
<p> An explanatory message needs to be given for each commit. This is often done by using the --message option (getting the message from the command line) or by using the --file option (getting the message from a file). If neither of these options is given, an editor is opened for the user to enter the message. To see the changed files in the boilerplate text loaded into the editor, use the --show-diff option. </p>
<p> By default, the entire tree is committed and the person doing the commit is assumed to be the author. These defaults can be overridden as explained below. </p>
<p> Selective commits: </p>
<p> <br/>
&nbsp;&nbsp;If selected files are specified, only changes to those files are <br/>
&nbsp;&nbsp;committed.&nbsp;&nbsp;If a directory is specified then the directory and <br/>
&nbsp;&nbsp;everything within it is committed. </p>
<p> <br/>
&nbsp;&nbsp;When excludes are given, they take precedence over selected files. <br/>
&nbsp;&nbsp;For example, to commit only changes within foo, but not changes <br/>
&nbsp;&nbsp;within foo/bar: </p>
<p> <br/>
&nbsp;bzr commit foo -x foo/bar </p>
<p> <br/>
&nbsp;&nbsp;A selective commit after a merge is not yet supported. </p>
<p> Custom authors: </p>
<p> <br/>
&nbsp;&nbsp;If the author of the change is not the same person as the committer, <br/>
&nbsp;&nbsp;you can specify the author&#8217;s name using the --author option. The <br/>
&nbsp;&nbsp;name should be in the same format as a committer-id, e.g. <br/>
&nbsp;&nbsp;&quot;John Doe&nbsp;&lt;jdoe [at] example.com&gt;&quot;. If there is more than one author of <br/>
&nbsp;&nbsp;the change you can specify the option multiple times, once for each <br/>
&nbsp;&nbsp;author. </p>
<p> Checks: </p>
<p> <br/>
&nbsp;&nbsp;A common mistake is to forget to add a new file or directory before <br/>
&nbsp;&nbsp;running the commit command. The --strict option checks for unknown <br/>
&nbsp;&nbsp;files and aborts the commit if any are found. More advanced pre-commit <br/>
&nbsp;&nbsp;checks can be implemented by defining hooks. See&nbsp;``bzr help hooks`` <br/>
&nbsp;&nbsp;for details. </p>
<p> Things to note: </p>
<p> <br/>
&nbsp;&nbsp;If you accidentially commit the wrong changes or make a spelling <br/>
&nbsp;&nbsp;mistake in the commit message say, you can use the uncommit command <br/>
&nbsp;&nbsp;to undo it. See&nbsp;``bzr help uncommit``&nbsp;for details. </p>
<p> <br/>
&nbsp;&nbsp;Hooks can also be configured to run after a commit. This allows you <br/>
&nbsp;&nbsp;to trigger updates to external systems like bug trackers. The --fixes <br/>
&nbsp;&nbsp;option can be used to record the association between a revision and <br/>
&nbsp;&nbsp;one or more bugs. See&nbsp;``bzr help bugs``&nbsp;for details. </p>
<h3>bzr config [NAME]</h3>
<p> Options: <br/>
&nbsp;--all&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display all the defined values for the <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;matching options. <br/>
&nbsp;--directory ARG, -d&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Branch to operate on, instead of working <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;directory. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--remove&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Remove the option from the configuration <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;file. <br/>
&nbsp;--scope ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Reduce the scope to the specified <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;configuration file. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> See also: configuration </p>
<p> Display, set or remove a configuration option. </p>
<p> Display the active value for a given option. </p>
<p> If --all is specified, NAME is interpreted as a regular expression and all matching options are displayed mentioning their scope. The active value that bzr will take into account is the first one displayed for each option. </p>
<p> If no NAME is given, --all .* is implied. </p>
<p> Setting a value is achieved by using name=value without spaces. The value is set in the most relevant scope and can be checked by displaying the option again. </p>
<h3>bzr conflicts</h3>
<p> Options: <br/>
&nbsp;--directory ARG, -d&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Branch to operate on, instead of working <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;directory. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--text&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;List paths of files with text conflicts. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> See also: conflict-types, resolve </p>
<p> List files with conflicts. </p>
<p> Merge will do its best to combine the changes in two branches, but there are some kinds of problems only a human can fix. When it encounters those, it will mark a conflict. A conflict means that you need to fix something, before you can commit. </p>
<p> Conflicts normally are listed as short, human-readable messages. If --text is supplied, the pathnames of files with text conflicts are listed, instead. (This is useful for editing all files with text conflicts.) </p>
<p> Use bzr resolve when you have fixed a problem. </p>
<h3>bzr del</h3>
<p> Alias for &quot;remove&quot;, see &quot;bzr remove&quot;.  </p>
<h3>bzr deleted</h3>
<p> Options: <br/>
&nbsp;--directory ARG, -d&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Branch to operate on, instead of working <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;directory. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--show-ids&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show internal object ids. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> See also: ls, status </p>
<p> List files deleted in the working tree. <br/>
&nbsp; </p>
<h3>bzr di</h3>
<p> Alias for &quot;diff&quot;, see &quot;bzr diff&quot;.  </p>
<h3>bzr dif</h3>
<p> Alias for &quot;diff&quot;, see &quot;bzr diff&quot;.  </p>
<h3>bzr diff [FILE...]</h3>
<p> Options: <br/>
&nbsp;--change ARG, -c&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Select changes introduced by the <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;specified revision. See also&nbsp;&quot;help <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;revisionspec&quot;. <br/>
&nbsp;--diff-options ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Pass these options to the external diff <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;program. <br/>
&nbsp;--format ARG, -F&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Diff format to use. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--new ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Branch/tree to compare to. <br/>
&nbsp;--old ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Branch/tree to compare from. <br/>
&nbsp;--prefix ARG, -p&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Set prefixes added to old and new <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;filenames, as two values separated by a <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;colon.&nbsp;(eg&nbsp;&quot;old/:new/&quot;). <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--revision ARG, -r&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;See&nbsp;&quot;help revisionspec&quot;&nbsp;for details. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--using ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Use this command to compare files. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> Aliases: di, dif </p>
<p> See also: status </p>
<p> Show differences in the working tree, between revisions or branches. </p>
<p> If no arguments are given, all changes for the current tree are listed. If files are given, only the changes in those files are listed. Remote and multiple branches can be compared by using the --old and --new options. If not provided, the default for both is derived from the first argument, if any, or the current tree if no arguments are given. </p>
<p> &quot;bzr diff -p1&quot; is equivalent to &quot;bzr diff --prefix old/:new/&quot;, and produces patches suitable for &quot;patch -p1&quot;. </p>
<p> Note that when using the -r argument with a range of revisions, the differences are computed between the two specified revisions. That is, the command does not show the changes introduced by the first revision in the range. This differs from the interpretation of revision ranges used by &quot;bzr log&quot; which includes the first revision in the range. </p>
<p> Exit values: <br/>
&nbsp;1 - changed <br/>
&nbsp;2 - unrepresentable changes <br/>
&nbsp;3 - error <br/>
&nbsp;0 - no change </p>
<p> Examples: <br/>
&nbsp;Shows the difference in the working tree versus the last commit: </p>
<p> <br/>
&nbsp;&nbsp;bzr diff </p>
<p> <br/>
&nbsp;Difference between the working tree and revision 1: </p>
<p> <br/>
&nbsp;&nbsp;bzr diff -r1 </p>
<p> <br/>
&nbsp;Difference between revision 3 and revision 1: </p>
<p> <br/>
&nbsp;&nbsp;bzr diff -r1..3 </p>
<p> <br/>
&nbsp;Difference between revision 3 and revision 1 for branch xxx: </p>
<p> <br/>
&nbsp;&nbsp;bzr diff -r1..3 xxx </p>
<p> <br/>
&nbsp;The changes introduced by revision 2&nbsp;(equivalent to -r1..2): </p>
<p> <br/>
&nbsp;&nbsp;bzr diff -c2 </p>
<p> <br/>
&nbsp;To see the changes introduced by revision X: <br/>
&nbsp; <br/>
&nbsp;&nbsp;bzr diff -cX </p>
<p> <br/>
&nbsp;Note that in the case of a merge, the -c option shows the changes <br/>
&nbsp;compared to the left hand parent. To see the changes against <br/>
&nbsp;another parent, use: </p>
<p> <br/>
&nbsp;&nbsp;bzr diff -r&lt;chosen_parent&gt;..X </p>
<p> <br/>
&nbsp;The changes between the current revision and the previous revision <br/>
&nbsp;(equivalent to -c-1 and -r-2..-1) </p>
<p> <br/>
&nbsp;&nbsp;bzr diff -r-2.. </p>
<p> <br/>
&nbsp;Show just the differences for file NEWS: </p>
<p> <br/>
&nbsp;&nbsp;bzr diff NEWS </p>
<p> <br/>
&nbsp;Show the differences in working tree xxx for file NEWS: </p>
<p> <br/>
&nbsp;&nbsp;bzr diff xxx/NEWS </p>
<p> <br/>
&nbsp;Show the differences from branch xxx to this working tree: </p>
<p> <br/>
&nbsp;&nbsp;bzr diff --old xxx </p>
<p> <br/>
&nbsp;Show the differences between two branches for file NEWS: </p>
<p> <br/>
&nbsp;&nbsp;bzr diff --old xxx --new yyy NEWS </p>
<p> <br/>
&nbsp;Same as&nbsp;&#8216;bzr diff&#8217;&nbsp;but prefix paths with old/&nbsp;and new/: </p>
<p> <br/>
&nbsp;&nbsp;bzr diff --prefix old/:new/ <br/>
&nbsp;&nbsp; <br/>
&nbsp;Show the differences using a custom diff program with options: <br/>
&nbsp; <br/>
&nbsp;&nbsp;bzr diff --using&nbsp;/usr/bin/diff --diff-options -wu </p>
<h3>bzr dpush [LOCATION]</h3>
<p> Options: <br/>
&nbsp;--directory ARG, -d&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Branch to push from, rather than the one <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;containing the working directory. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--no-rebase&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Do not rebase after push. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--remember&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Remember the specified location as a <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;default. <br/>
&nbsp;--strict&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Refuse to push if there are uncommitted <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;changes in the working tree, --no-strict <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;disables the check. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> Push into a different VCS without any custom bzr metadata. </p>
<p> This will afterwards rebase the local branch on the remote branch unless the --no-rebase option is used, in which case the two branches will be out of sync after the push. </p>
<h3>bzr export DEST [BRANCH_OR_SUBDIR]</h3>
<p> Options: <br/>
&nbsp;--directory ARG, -d&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Branch to operate on, instead of working <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;directory. <br/>
&nbsp;--filters&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Apply content filters to export the <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;convenient form. <br/>
&nbsp;--format ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Type of file to export to. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--per-file-timestamps&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Set modification time of files to that <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;of the last revision in which it was <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;changed. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--revision ARG, -r&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;See&nbsp;&quot;help revisionspec&quot;&nbsp;for details. <br/>
&nbsp;--root ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Name of the root directory inside the <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;exported file. <br/>
&nbsp;--uncommitted&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Export the working tree contents rather <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;than that of the last revision. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> Export current or past revision to a destination directory or archive. </p>
<p> If no revision is specified this exports the last committed revision. </p>
<p> Format may be an &quot;exporter&quot; name, such as tar, tgz, tbz2. If none is given, try to find the format with the extension. If no extension is found exports to a directory (equivalent to --format=dir). </p>
<p> If root is supplied, it will be used as the root directory inside container formats (tar, zip, etc). If it is not supplied it will default to the exported filename. The root option has no effect for &#8216;dir&#8217; format. </p>
<p> If branch is omitted then the branch containing the current working directory will be used. </p>
<p> Note: Export of tree with non-ASCII filenames to zip is not supported. </p>
<p> <br/>
&nbsp;&nbsp;=================&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;========================= <br/>
&nbsp;&nbsp;Supported formats&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Autodetected by extension <br/>
&nbsp;&nbsp;=================&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;========================= <br/>
&nbsp;&nbsp;dir&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(none) <br/>
&nbsp;&nbsp;tar&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;.tar <br/>
&nbsp;&nbsp;tbz2&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;.tar.bz2, .tbz2 <br/>
&nbsp;&nbsp;tgz&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;.tar.gz, .tgz <br/>
&nbsp;&nbsp;zip&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;.zip <br/>
&nbsp;&nbsp;=================&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;========================= </p>
<h3>bzr get</h3>
<p> Alias for &quot;branch&quot;, see &quot;bzr branch&quot;.  </p>
<h3>bzr help [TOPIC]</h3>
<p> Options: <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--long&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help on all commands. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> Aliases: ?, --help, -?, -h </p>
<p> See also: topics </p>
<p> Show help on a command or other topic. <br/>
&nbsp; </p>
<h3>bzr ignore [NAME_PATTERN...]</h3>
<p> Options: <br/>
&nbsp;--default-rules&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display the default ignore rules that <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;bzr uses. <br/>
&nbsp;--directory ARG, -d&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Branch to operate on, instead of working <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;directory. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> See also: ignored, patterns, status </p>
<p> Ignore specified files or patterns. </p>
<p> See ``bzr help patterns`` for details on the syntax of patterns. </p>
<p> If a .bzrignore file does not exist, the ignore command will create one and add the specified files or patterns to the newly created file. The ignore command will also automatically add the the use of the ignore command will require an explicit add command. </p>
<p> To remove patterns from the ignore list, edit the .bzrignore file. After adding, editing or deleting that file either indirectly by using this command or directly by using an editor, be sure to commit it. </p>
<p> Bazaar also supports a global ignore file ~/.bazaar/ignore. On Windows the global ignore file can be found in the application data directory as C:\Documents and Settings\&lt;user&gt;\Application Data\Bazaar\2.0\ignore. Global ignores are not touched by this command. The global ignore file can be edited directly using an editor. </p>
<p> Patterns prefixed with &#8216;!&#8216; are exceptions to ignore patterns and take precedence over regular ignores. Such exceptions are used to specify files that should be versioned which would otherwise be ignored. </p>
<p> Patterns prefixed with &#8216;!!&#8216; act as regular ignore patterns, but have precedence over the &#8216;!&#8216; exception patterns. </p>
<p> Notes: <br/>
&nbsp; * Ignore patterns containing shell wildcards must be quoted from <br/>
&nbsp;&nbsp;the shell on Unix. </p>
<p> * Ignore patterns starting with &quot;#&quot; act as comments in the ignore file. <br/>
&nbsp;&nbsp;To ignore patterns that begin with that character, use the&nbsp;&quot;RE:&quot;&nbsp;prefix. </p>
<p> Examples: <br/>
&nbsp;Ignore the top level Makefile: </p>
<p> <br/>
&nbsp;&nbsp;bzr ignore ./Makefile </p>
<p> <br/>
&nbsp;Ignore .class files in all directories...: </p>
<p> <br/>
&nbsp;&nbsp;bzr ignore&nbsp;&quot;*.class&quot; </p>
<p> <br/>
&nbsp;...but do not ignore&nbsp;&quot;special.class&quot;: </p>
<p> <br/>
&nbsp;&nbsp;bzr ignore&nbsp;&quot;!special.class&quot; </p>
<p> <br/>
&nbsp;Ignore files whose name begins with the&nbsp;&quot;#&quot;&nbsp;character: </p>
<p> <br/>
&nbsp;&nbsp;bzr ignore&nbsp;&quot;RE:^#&quot; </p>
<p> <br/>
&nbsp;Ignore .o files under the lib directory: </p>
<p> <br/>
&nbsp;&nbsp;bzr ignore&nbsp;&quot;lib/**/*.o&quot; </p>
<p> <br/>
&nbsp;Ignore .o files under the lib directory: </p>
<p> <br/>
&nbsp;&nbsp;bzr ignore&nbsp;&quot;RE:lib/.*\.o&quot; </p>
<p> <br/>
&nbsp;Ignore everything but the&nbsp;&quot;debian&quot;&nbsp;toplevel directory: </p>
<p> <br/>
&nbsp;&nbsp;bzr ignore&nbsp;&quot;RE:(?!debian/).*&quot; <br/>
&nbsp; <br/>
&nbsp;Ignore everything except the&nbsp;&quot;local&quot;&nbsp;toplevel directory, <br/>
&nbsp;but always ignore autosave files ending in&nbsp;~, even under local/: <br/>
&nbsp; <br/>
&nbsp;&nbsp;bzr ignore&nbsp;&quot;*&quot; <br/>
&nbsp;&nbsp;bzr ignore&nbsp;&quot;!./local&quot; <br/>
&nbsp;&nbsp;bzr ignore&nbsp;&quot;!!*~&quot; </p>
<h3>bzr ignored</h3>
<p> Options: <br/>
&nbsp;--directory ARG, -d&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Branch to operate on, instead of working <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;directory. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> See also: ignore, ls </p>
<p> List ignored files and the patterns that matched them. </p>
<p> List all the ignored files and the ignore pattern that caused the file to be ignored. </p>
<p> Alternatively, to list just the files: </p>
<p> <br/>
&nbsp;bzr ls --ignored </p>
<h3>bzr info [LOCATION]</h3>
<p> Options: <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> See also: repositories, revno, working-trees </p>
<p> Show information about a working tree, branch or repository. </p>
<p> This command will show all known locations and formats associated to the tree, branch or repository. </p>
<p> In verbose mode, statistical information is included with each report. To see extended statistic information, use a verbosity level of 2 or higher by specifying the verbose option multiple times, e.g. -vv. </p>
<p> Branches and working trees will also report any missing revisions. </p>
<p> Examples: </p>
<p> <br/>
&nbsp;&nbsp;Display information on the format and related locations: </p>
<p> <br/>
&nbsp;bzr info </p>
<p> <br/>
&nbsp;&nbsp;Display the above together with extended format information and <br/>
&nbsp;&nbsp;basic statistics&nbsp;(like the number of files in the working tree and <br/>
&nbsp;&nbsp;number of revisions in the branch and repository): </p>
<p> <br/>
&nbsp;bzr info -v </p>
<p> <br/>
&nbsp;&nbsp;Display the above together with number of committers to the branch: </p>
<p> <br/>
&nbsp;bzr info -vv </p>
<h3>bzr init [LOCATION]</h3>
<p> Options: <br/>
&nbsp;--append-revisions-only&nbsp;&nbsp;&nbsp;Never change revnos or the existing log. <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Append revisions to it only. <br/>
&nbsp;--create-prefix&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Create the path leading up to the branch <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;if it does not already exist. <br/>
&nbsp;--format ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Specify a format for this branch. See <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&quot;help formats&quot;. <br/>
&nbsp;--2a&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Format for the bzr 2.0 series. Uses <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;group-compress storage. Provides rich <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;roots which are a one-way transition. <br/>
&nbsp;--default&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Format for the bzr 2.0 series. Uses <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;group-compress storage. Provides rich <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;roots which are a one-way transition. <br/>
&nbsp;--development-colo&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The 2a format with experimental support <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;for colocated branches. <br/>
&nbsp;--pack-0.92&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Pack-based format used in 1.x series. <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Introduced in 0.92. Interoperates with <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;bzr repositories before 0.92 but cannot <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;be read by bzr&nbsp;&lt;&nbsp;0.92. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--no-tree&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Create a branch without a working tree. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> See also: branch, checkout, init-repository </p>
<p> Make a directory into a versioned branch. </p>
<p> Use this to create an empty branch, or before importing an existing project. </p>
<p> If there is a repository in a parent directory of the location, then the history of the branch will be stored in the repository. Otherwise init creates a standalone branch which carries its own history in the .bzr directory. </p>
<p> If there is already a branch at the location but it has no working tree, the tree can be populated with &#8216;bzr checkout&#8217;. </p>
<p> Recipe for importing a tree of files: </p>
<p> <br/>
&nbsp;cd&nbsp;~/project <br/>
&nbsp;bzr init <br/>
&nbsp;bzr add . <br/>
&nbsp;bzr status <br/>
&nbsp;bzr commit -m&nbsp;&quot;imported project&quot; </p>
<h3>bzr init-repo</h3>
<p> Alias for &quot;init-repository&quot;, see &quot;bzr init-repository&quot;.  </p>
<h3>bzr init-repository LOCATION</h3>
<p> Options: <br/>
&nbsp;--format ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Specify a format for this repository. <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;See&nbsp;&quot;bzr help formats&quot;&nbsp;for details. <br/>
&nbsp;--2a&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Format for the bzr 2.0 series. Uses <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;group-compress storage. Provides rich <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;roots which are a one-way transition. <br/>
&nbsp;--default&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Format for the bzr 2.0 series. Uses <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;group-compress storage. Provides rich <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;roots which are a one-way transition. <br/>
&nbsp;--development-colo&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The 2a format with experimental support <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;for colocated branches. <br/>
&nbsp;--pack-0.92&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Pack-based format used in 1.x series. <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Introduced in 0.92. Interoperates with <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;bzr repositories before 0.92 but cannot <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;be read by bzr&nbsp;&lt;&nbsp;0.92. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--no-trees&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Branches in the repository will default <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;to not having a working tree. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> Alias: init-repo </p>
<p> See also: branch, checkout, init, repositories </p>
<p> Create a shared repository for branches to share storage space. </p>
<p> New branches created under the repository directory will store their revisions in the repository, not in the branch directory. For branches with shared history, this reduces the amount of storage needed and speeds up the creation of new branches. </p>
<p> If the --no-trees option is given then the branches in the repository will not have working trees by default. They will still exist as directories on disk, but they will not have separate copies of the files at a certain revision. This can be useful for repositories that store branches which are interacted with through checkouts or remote branches, such as on a server. </p>
<p> Examples: <br/>
&nbsp;Create a shared repository holding just branches: </p>
<p> <br/>
&nbsp;&nbsp;bzr init-repo --no-trees repo <br/>
&nbsp;&nbsp;bzr init repo/trunk </p>
<p> <br/>
&nbsp;Make a lightweight checkout elsewhere: </p>
<p> <br/>
&nbsp;&nbsp;bzr checkout --lightweight repo/trunk trunk-checkout <br/>
&nbsp;&nbsp;cd trunk-checkout <br/>
&nbsp;&nbsp;(add files here) </p>
<h3>bzr join TREE</h3>
<p> Options: <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> See also: split </p>
<p> Combine a tree into its containing tree. </p>
<p> This command requires the target tree to be in a rich-root format. </p>
<p> The TREE argument should be an independent tree, inside another tree, but not part of it. (Such trees can be produced by &quot;bzr split&quot;, but also by running &quot;bzr branch&quot; with the target inside a tree.) </p>
<p> The result is a combined tree, with the subtree no longer an independent part. This is marked as a merge of the subtree into the containing tree, and all history is preserved. </p>
<h3>bzr log [FILE...]</h3>
<p> Options: <br/>
&nbsp;--authors ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;What names to list as authors - first, <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;all or committer. <br/>
&nbsp;--change ARG, -c&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show just the specified revision. See <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;also&nbsp;&quot;help revisionspec&quot;. <br/>
&nbsp;--exclude-common-ancestry Display only the revisions that are not <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;part of both ancestries&nbsp;(require <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;-rX..Y). <br/>
&nbsp;--forward&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show from oldest to newest. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--include-merged&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show merged revisions like --levels 0 <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;does. <br/>
&nbsp;--levels N, -n&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Number of levels to display - 0 for all, <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;1 for flat. <br/>
&nbsp;--limit N, -l&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Limit the output to the first N <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;revisions. <br/>
&nbsp;--log-format ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Use specified log format. <br/>
&nbsp;--gnu-changelog&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Format used by GNU ChangeLog files. <br/>
&nbsp;--line&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Log format with one line per revision. <br/>
&nbsp;--long&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Detailed log format. <br/>
&nbsp;--short&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Moderately short log format. <br/>
&nbsp;--match ARG, -m&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show revisions whose properties match <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;this expression. <br/>
&nbsp;--match-author ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show revisions whose authors match this <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;expression. <br/>
&nbsp;--match-bugs ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show revisions whose bugs match this <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;expression. <br/>
&nbsp;--match-committer ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show revisions whose committer matches <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;this expression. <br/>
&nbsp;--match-message ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show revisions whose message matches <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;this expression. <br/>
&nbsp;--omit-merges&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Do not report commits with more than one <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;parent. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--revision ARG, -r&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;See&nbsp;&quot;help revisionspec&quot;&nbsp;for details. <br/>
&nbsp;--show-diff, -p&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show changes made in each revision as a <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;patch. <br/>
&nbsp;--show-ids&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show internal object ids. <br/>
&nbsp;--signatures&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show digital signature validity. <br/>
&nbsp;--timezone ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display timezone as local, original, or <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;utc. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show files changed in each revision. </p>
<p> See also: log-formats, revisionspec </p>
<p> Show historical log for a branch or subset of a branch. </p>
<p> log is bzr&#8217;s default tool for exploring the history of a branch. The branch to use is taken from the first parameter. If no parameters are given, the branch containing the working directory is logged. Here are some simple examples: </p>
<p> <br/>
&nbsp;&nbsp;bzr log&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;log the current branch <br/>
&nbsp;&nbsp;bzr log foo.py&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;log a file in its branch <br/>
&nbsp;&nbsp;bzr log&nbsp;<a rel="nofollow" href="http://server/branch">http://server/branch</a>&nbsp;&nbsp;log a branch on a server </p>
<p> The filtering, ordering and information shown for each revision can be controlled as explained below. By default, all revisions are shown sorted (topologically) so that newer revisions appear before older ones and descendants always appear before ancestors. If displayed, merged revisions are shown indented under the revision in which they were merged. </p>
<p> Output control: </p>
<p> <br/>
&nbsp;&nbsp;The log format controls how information about each revision is <br/>
&nbsp;&nbsp;displayed. The standard log formats are called&nbsp;``long``,&nbsp;``short`` <br/>
&nbsp;&nbsp;and&nbsp;``line``. The default is long. See&nbsp;``bzr help log-formats`` <br/>
&nbsp;&nbsp;for more details on log formats. </p>
<p> <br/>
&nbsp;&nbsp;The following options can be used to control what information is <br/>
&nbsp;&nbsp;displayed: </p>
<p> <br/>
&nbsp;-l N&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;display a maximum of N revisions <br/>
&nbsp;-n N&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;display N levels of revisions&nbsp;(0 for all, 1 for collapsed) <br/>
&nbsp;-v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;display a status summary&nbsp;(delta)&nbsp;for each revision <br/>
&nbsp;-p&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;display a diff&nbsp;(patch)&nbsp;for each revision <br/>
&nbsp;--show-ids&nbsp;&nbsp;display revision-ids&nbsp;(and file-ids), not just revnos </p>
<p> <br/>
&nbsp;&nbsp;Note that the default number of levels to display is a function of the <br/>
&nbsp;&nbsp;log format. If the -n option is not used, the standard log formats show <br/>
&nbsp;&nbsp;just the top level&nbsp;(mainline). </p>
<p> <br/>
&nbsp;&nbsp;Status summaries are shown using status flags like A, M, etc. To see <br/>
&nbsp;&nbsp;the changes explained using words like&nbsp;``added``&nbsp;and&nbsp;``modified`` <br/>
&nbsp;&nbsp;instead, use the -vv option. </p>
<p> Ordering control: </p>
<p> <br/>
&nbsp;&nbsp;To display revisions from oldest to newest, use the --forward option. <br/>
&nbsp;&nbsp;In most cases, using this option will have little impact on the total <br/>
&nbsp;&nbsp;time taken to produce a log, though --forward does not incrementally <br/>
&nbsp;&nbsp;display revisions like --reverse does when it can. </p>
<p> Revision filtering: </p>
<p> <br/>
&nbsp;&nbsp;The -r option can be used to specify what revision or range of revisions <br/>
&nbsp;&nbsp;to filter against. The various forms are shown below: </p>
<p> <br/>
&nbsp;-rX&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;display revision X <br/>
&nbsp;-rX..&nbsp;&nbsp;&nbsp;&nbsp;display revision X and later <br/>
&nbsp;-r..Y&nbsp;&nbsp;&nbsp;&nbsp;display up to and including revision Y <br/>
&nbsp;-rX..Y&nbsp;&nbsp;&nbsp;display from X to Y inclusive </p>
<p> <br/>
&nbsp;&nbsp;See&nbsp;``bzr help revisionspec``&nbsp;for details on how to specify X and Y. <br/>
&nbsp;&nbsp;Some common examples are given below: </p>
<p> <br/>
&nbsp;-r-1&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show just the tip <br/>
&nbsp;-r-10..&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show the last 10 mainline revisions <br/>
&nbsp;-rsubmit:..&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show what&#8217;s new on this branch <br/>
&nbsp;-rancestor:path..&nbsp;&nbsp;&nbsp;show changes since the common ancestor of this <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;branch and the one at location path <br/>
&nbsp;-rdate:yesterday..&nbsp;&nbsp;show changes since yesterday </p>
<p> <br/>
&nbsp;&nbsp;When logging a range of revisions using -rX..Y, log starts at <br/>
&nbsp;&nbsp;revision Y and searches back in history through the primary <br/>
&nbsp;&nbsp;(&quot;left-hand&quot;)&nbsp;parents until it finds X. When logging just the <br/>
&nbsp;&nbsp;top level&nbsp;(using -n1), an error is reported if X is not found <br/>
&nbsp;&nbsp;along the way. If multi-level logging is used&nbsp;(-n0), X may be <br/>
&nbsp;&nbsp;a nested merge revision and the log will be truncated accordingly. </p>
<p> Path filtering: </p>
<p> <br/>
&nbsp;&nbsp;If parameters are given and the first one is not a branch, the log <br/>
&nbsp;&nbsp;will be filtered to show only those revisions that changed the <br/>
&nbsp;&nbsp;nominated files or directories. </p>
<p> <br/>
&nbsp;&nbsp;Filenames are interpreted within their historical context. To log a <br/>
&nbsp;&nbsp;deleted file, specify a revision range so that the file existed at <br/>
&nbsp;&nbsp;the end or start of the range. </p>
<p> <br/>
&nbsp;&nbsp;Historical context is also important when interpreting pathnames of <br/>
&nbsp;&nbsp;renamed files/directories. Consider the following example: </p>
<p> <br/>
&nbsp;&nbsp;*&nbsp;revision 1: add tutorial.txt <br/>
&nbsp;&nbsp;*&nbsp;revision 2: modify tutorial.txt <br/>
&nbsp;&nbsp;*&nbsp;revision 3: rename tutorial.txt to guide.txt;&nbsp;add tutorial.txt </p>
<p> <br/>
&nbsp;&nbsp;In this case: </p>
<p> <br/>
&nbsp;&nbsp;*&nbsp;``bzr log guide.txt``&nbsp;will log the file added in revision 1 </p>
<p> <br/>
&nbsp;&nbsp;*&nbsp;``bzr log tutorial.txt``&nbsp;will log the new file added in revision 3 </p>
<p> <br/>
&nbsp;&nbsp;*&nbsp;``bzr log -r2 -p tutorial.txt``&nbsp;will show the changes made to <br/>
&nbsp;the original file in revision 2. </p>
<p> <br/>
&nbsp;&nbsp;*&nbsp;``bzr log -r2 -p guide.txt``&nbsp;will display an error message as there <br/>
&nbsp;was no file called guide.txt in revision 2. </p>
<p> <br/>
&nbsp;&nbsp;Renames are always followed by log. By design, there is no need to <br/>
&nbsp;&nbsp;explicitly ask for this&nbsp;(and no way to stop logging a file back <br/>
&nbsp;&nbsp;until it was last renamed). </p>
<p> Other filtering: </p>
<p> <br/>
&nbsp;&nbsp;The --match option can be used for finding revisions that match a <br/>
&nbsp;&nbsp;regular expression in a commit message, committer, author or bug. <br/>
&nbsp;&nbsp;Specifying the option several times will match any of the supplied <br/>
&nbsp;&nbsp;expressions. --match-author, --match-bugs, --match-committer and <br/>
&nbsp;&nbsp;--match-message can be used to only match a specific field. </p>
<p> Tips &amp; tricks: </p>
<p> <br/>
&nbsp;&nbsp;GUI tools and IDEs are often better at exploring history than command <br/>
&nbsp;&nbsp;line tools: you may prefer qlog or viz from qbzr or bzr-gtk, the <br/>
&nbsp;&nbsp;bzr-explorer shell, or the Loggerhead web interface.&nbsp;&nbsp;See the Plugin <br/>
&nbsp;&nbsp;Guide&nbsp;&lt;<a rel="nofollow" href="http://doc.bazaar.canonical.com/plugins/en/">http://doc.bazaar.canonical.com/plugins/en/</a>&gt;&nbsp;and <br/>
&nbsp;&nbsp;&lt;<a rel="nofollow" href="http://wiki.bazaar.canonical.com/IDEIntegration">http://wiki.bazaar.canonical.com/IDEIntegration</a>&gt;.&nbsp;&nbsp; </p>
<p> <br/>
&nbsp;&nbsp;You may find it useful to add the aliases below to&nbsp;``bazaar.conf``: </p>
<p> <br/>
&nbsp;[ALIASES] <br/>
&nbsp;tip&nbsp;=&nbsp;log -r-1 <br/>
&nbsp;top&nbsp;=&nbsp;log -l10 --line <br/>
&nbsp;show&nbsp;=&nbsp;log -v -p </p>
<p> <br/>
&nbsp;&nbsp;``bzr tip``&nbsp;will then show the latest revision while&nbsp;``bzr top`` <br/>
&nbsp;&nbsp;will show the last 10 mainline revisions. To see the details of a <br/>
&nbsp;&nbsp;particular revision X,&nbsp;&nbsp;``bzr show -rX``. </p>
<p> <br/>
&nbsp;&nbsp;If you are interested in looking deeper into a particular merge X, <br/>
&nbsp;&nbsp;use&nbsp;``bzr log -n0 -rX``. </p>
<p> <br/>
&nbsp;&nbsp;``bzr log -v``&nbsp;on a branch with lots of history is currently <br/>
&nbsp;&nbsp;very slow. A fix for this issue is currently under development. <br/>
&nbsp;&nbsp;With or without that fix, it is recommended that a revision range <br/>
&nbsp;&nbsp;be given when using the -v option. </p>
<p> <br/>
&nbsp;&nbsp;bzr has a generic full-text matching plugin, bzr-search, that can be <br/>
&nbsp;&nbsp;used to find revisions matching user names, commit messages, etc. <br/>
&nbsp;&nbsp;Among other features, this plugin can find all revisions containing <br/>
&nbsp;&nbsp;a list of words but not others. </p>
<p> <br/>
&nbsp;&nbsp;When exploring non-mainline history on large projects with deep <br/>
&nbsp;&nbsp;history, the performance of log can be greatly improved by installing <br/>
&nbsp;&nbsp;the historycache plugin. This plugin buffers historical information <br/>
&nbsp;&nbsp;trading disk space for faster speed. </p>
<h3>bzr ls [PATH]</h3>
<p> Options: <br/>
&nbsp;--directory ARG, -d&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Branch to operate on, instead of working <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;directory. <br/>
&nbsp;--from-root&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Print paths relative to the root of the <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;branch. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--ignored, -i&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Print ignored files. <br/>
&nbsp;--kind ARG, -k&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;List entries of a particular kind: file, <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;directory, symlink. <br/>
&nbsp;--null, -0&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Use an ASCII NUL&nbsp;(\0)&nbsp;separator rather <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;than a newline. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--recursive, -R&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Recurse into subdirectories. <br/>
&nbsp;--revision ARG, -r&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;See&nbsp;&quot;help revisionspec&quot;&nbsp;for details. <br/>
&nbsp;--show-ids&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show internal object ids. <br/>
&nbsp;--unknown, -u&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Print unknown files. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. <br/>
&nbsp;--versioned, -V&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Print versioned files. </p>
<p> See also: cat, status </p>
<p> List files in a tree. <br/>
&nbsp; </p>
<h3>bzr merge [LOCATION]</h3>
<p> Options: <br/>
&nbsp;--change ARG, -c&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Select changes introduced by the <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;specified revision. See also&nbsp;&quot;help <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;revisionspec&quot;. <br/>
&nbsp;--directory ARG, -d&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Branch to merge into, rather than the <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;one containing the working directory. <br/>
&nbsp;--force&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Merge even if the destination tree has <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;uncommitted changes. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--interactive, -i&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Select changes interactively. <br/>
&nbsp;--merge-type ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Select a particular merge algorithm. <br/>
&nbsp;--diff3&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Merge using external diff3. <br/>
&nbsp;--lca&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;LCA-newness merge. <br/>
&nbsp;--merge3&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Native diff3-style merge. <br/>
&nbsp;--weave&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Weave-based merge. <br/>
&nbsp;--preview&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Instead of merging, show a diff of the <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;merge. <br/>
&nbsp;--pull&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;If the destination is already completely <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;merged into the source, pull from the <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;source rather than merging.&nbsp;&nbsp;When this <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;happens, you do not need to commit the <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;result. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--remember&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Remember the specified location as a <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;default. <br/>
&nbsp;--reprocess&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Reprocess to reduce spurious conflicts. <br/>
&nbsp;--revision ARG, -r&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;See&nbsp;&quot;help revisionspec&quot;&nbsp;for details. <br/>
&nbsp;--show-base&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show base revision text in conflicts. <br/>
&nbsp;--uncommitted&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Apply uncommitted changes from a working <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;copy, instead of branch changes. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> See also: remerge, send, status-flags, update </p>
<p> Perform a three-way merge. </p>
<p> The source of the merge can be specified either in the form of a branch, or in the form of a path to a file containing a merge directive generated with bzr send. If neither is specified, the default is the upstream branch or the branch most recently merged using --remember. The source of the merge may also be specified in the form of a path to a file in another branch: in this case, only the modifications to that file are merged into the current working tree. </p>
<p> When merging from a branch, by default bzr will try to merge in all new work from the other branch, automatically determining an appropriate base revision. If this fails, you may need to give an explicit base. </p>
<p> To pick a different ending revision, pass &quot;--revision OTHER&quot;. bzr will try to merge in all new work up to and including revision OTHER. </p>
<p> If you specify two values, &quot;--revision BASE..OTHER&quot;, only revisions BASE through OTHER, excluding BASE but including OTHER, will be merged. If this causes some revisions to be skipped, i.e. if the destination branch does not already contain revision BASE, such a merge is commonly referred to as a &quot;cherrypick&quot;. Unlike a normal merge, Bazaar does not currently track cherrypicks. The changes look like a normal commit, and the history of the changes from the other branch is not stored in the commit. </p>
<p> Revision numbers are always relative to the source branch. </p>
<p> Merge will do its best to combine the changes in two branches, but there are some kinds of problems only a human can fix. When it encounters those, it will mark a conflict. A conflict means that you need to fix something, before you can commit. </p>
<p> Use bzr resolve when you have fixed a problem. See also bzr conflicts. </p>
<p> If there is no default branch set, the first merge will set it (use --no-remember to avoid setting it). After that, you can omit the branch to use the default. To change the default, use --remember. The value will only be saved if the remote location can be accessed. </p>
<p> The results of the merge are placed into the destination working directory, where they can be reviewed (with bzr diff), tested, and then committed to record the result of the merge. </p>
<p> merge refuses to run if there are any uncommitted changes, unless --force is given. If --force is given, then the changes from the source will be merged with the current working tree, including any uncommitted changes in the tree. The --force option can also be used to create a merge revision which has more than two parents. </p>
<p> If one would like to merge changes from the working tree of the other branch without merging any committed revisions, the --uncommitted option can be given. </p>
<p> To select only some changes to merge, use &quot;merge -i&quot;, which will prompt you to apply each diff hunk and file change, similar to &quot;shelve&quot;. </p>
<p> Examples: <br/>
&nbsp;To merge all new revisions from bzr.dev: </p>
<p> <br/>
&nbsp;&nbsp;bzr merge ../bzr.dev </p>
<p> <br/>
&nbsp;To merge changes up to and including revision 82 from bzr.dev: </p>
<p> <br/>
&nbsp;&nbsp;bzr merge -r 82 ../bzr.dev </p>
<p> <br/>
&nbsp;To merge the changes introduced by 82, without previous changes: </p>
<p> <br/>
&nbsp;&nbsp;bzr merge -r 81..82 ../bzr.dev </p>
<p> <br/>
&nbsp;To apply a merge directive contained in&nbsp;/tmp/merge: </p>
<p> <br/>
&nbsp;&nbsp;bzr merge&nbsp;/tmp/merge </p>
<p> <br/>
&nbsp;To create a merge revision with three parents from two branches <br/>
&nbsp;feature1a and feature1b: </p>
<p> <br/>
&nbsp;&nbsp;bzr merge ../feature1a <br/>
&nbsp;&nbsp;bzr merge ../feature1b --force <br/>
&nbsp;&nbsp;bzr commit -m&nbsp;&#8216;revision with three parents&#8217; </p>
<h3>bzr missing [OTHER_BRANCH]</h3>
<p> Options: <br/>
&nbsp;--directory ARG, -d&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Branch to operate on, instead of working <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;directory. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--include-merged&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show all revisions in addition to the <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;mainline ones. <br/>
&nbsp;--log-format ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Use specified log format. <br/>
&nbsp;--gnu-changelog&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Format used by GNU ChangeLog files. <br/>
&nbsp;--line&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Log format with one line per revision. <br/>
&nbsp;--long&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Detailed log format. <br/>
&nbsp;--short&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Moderately short log format. <br/>
&nbsp;--mine-only&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display changes in the local branch <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;only. <br/>
&nbsp;--my-revision ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Filter on local branch revisions <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(inclusive). See&nbsp;&quot;help revisionspec&quot;&nbsp;for <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;details. <br/>
&nbsp;--other&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Same as --theirs-only. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--reverse&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Reverse the order of revisions. <br/>
&nbsp;--revision ARG, -r&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Filter on other branch revisions <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(inclusive). See&nbsp;&quot;help revisionspec&quot;&nbsp;for <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;details. <br/>
&nbsp;--show-ids&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show internal object ids. <br/>
&nbsp;--theirs-only&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display changes in the remote branch <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;only. <br/>
&nbsp;--this&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Same as --mine-only. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> See also: merge, pull </p>
<p> Show unmerged/unpulled revisions between two branches. </p>
<p> OTHER_BRANCH may be local or remote. </p>
<p> To filter on a range of revisions, you can use the command -r begin..end -r revision requests a specific revision, -r ..end or -r begin.. are also valid. <br/>
&nbsp;&nbsp; Exit values: <br/>
&nbsp;1 - some missing revisions <br/>
&nbsp;0 - no missing revisions </p>
<p> Examples: </p>
<p> <br/>
&nbsp;Determine the missing revisions between this and the branch at the <br/>
&nbsp;remembered pull location: </p>
<p> <br/>
&nbsp;&nbsp;bzr missing </p>
<p> <br/>
&nbsp;Determine the missing revisions between this and another branch: </p>
<p> <br/>
&nbsp;&nbsp;bzr missing&nbsp;<a rel="nofollow" href="http://server/branch">http://server/branch</a> </p>
<p> <br/>
&nbsp;Determine the missing revisions up to a specific revision on the other <br/>
&nbsp;branch: </p>
<p> <br/>
&nbsp;&nbsp;bzr missing -r ..-10 </p>
<p> <br/>
&nbsp;Determine the missing revisions up to a specific revision on this <br/>
&nbsp;branch: </p>
<p> <br/>
&nbsp;&nbsp;bzr missing --my-revision ..-10 </p>
<h3>bzr mkdir DIR...</h3>
<p> Options: <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--parents, -p&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;No error if existing, make parent <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;directories as needed. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> Create a new versioned directory. </p>
<p> This is equivalent to creating the directory and then adding it. </p>
<h3>bzr move</h3>
<p> Alias for &quot;mv&quot;, see &quot;bzr mv&quot;.  </p>
<h3>bzr mv [NAMES...]</h3>
<p> Options: <br/>
&nbsp;--after&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Move only the bzr identifier of the <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;file, because the file has already been <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;moved. <br/>
&nbsp;--auto&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Automatically guess renames. <br/>
&nbsp;--dry-run&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Avoid making changes when guessing <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;renames. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> Aliases: move, rename </p>
<p> Move or rename a file. </p>
<p> Usage: <br/>
&nbsp;bzr mv OLDNAME NEWNAME </p>
<p> <br/>
&nbsp;bzr mv SOURCE... DESTINATION </p>
<p> If the last argument is a versioned directory, all the other names are moved into it. Otherwise, there must be exactly two arguments and the file is changed to a new name. </p>
<p> If OLDNAME does not exist on the filesystem but is versioned and NEWNAME does exist on the filesystem but is not versioned, mv assumes that the file has been manually moved and only updates its internal inventory to reflect that change. The same is valid when moving many SOURCE files to a DESTINATION. </p>
<p> Files cannot be moved between branches. </p>
<h3>bzr nick [NICKNAME]</h3>
<p> Options: <br/>
&nbsp;--directory ARG, -d&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Branch to operate on, instead of working <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;directory. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> See also: info </p>
<p> Print or set the branch nickname. </p>
<p> If unset, the colocated branch name is used for colocated branches, and the branch directory name is used for other branches. To print the current nickname, execute with no argument. </p>
<p> Bound branches use the nickname of its master branch unless it is set locally. </p>
<h3>bzr pack [BRANCH_OR_REPO]</h3>
<p> Options: <br/>
&nbsp;--clean-obsolete-packs&nbsp;&nbsp;&nbsp;&nbsp;Delete obsolete packs to save disk <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;space. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> See also: repositories </p>
<p> Compress the data within a repository. </p>
<p> This operation compresses the data within a bazaar repository. As bazaar supports automatic packing of repository, this operation is normally not required to be done manually. </p>
<p> During the pack operation, bazaar takes a backup of existing repository data, i.e. pack files. This backup is eventually removed by bazaar automatically when it is safe to do so. To save disk space by removing the backed up pack files, the --clean-obsolete-packs option may be used. </p>
<p> Warning: If you use --clean-obsolete-packs and your machine crashes during or immediately after repacking, you may be left with a state where the deletion has been written to disk but the new packs have not been. In this case the repository may be unusable. </p>
<h3>bzr plugins</h3>
<p> Options: <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> List the installed plugins. </p>
<p> This command displays the list of installed plugins including version of plugin and a short description of each. </p>
<p> --verbose shows the path where each plugin is located. </p>
<p> A plugin is an external component for Bazaar that extends the revision control system, by adding or replacing code in Bazaar. Plugins can do a variety of things, including overriding commands, adding new commands, providing additional network transports and customizing log output. </p>
<p> See the Bazaar Plugin Guide &lt;<a rel="nofollow" href="http://doc.bazaar.canonical.com/plugins/en/">http://doc.bazaar.canonical.com/plugins/en/</a>&gt; for further information on plugins including where to find them and how to install them. Instructions are also provided there on how to write new plugins using the Python programming language. </p>
<h3>bzr praise</h3>
<p> Alias for &quot;annotate&quot;, see &quot;bzr annotate&quot;.  </p>
<h3>bzr pull [LOCATION]</h3>
<p> Options: <br/>
&nbsp;--directory ARG, -d&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Branch to pull into, rather than the one <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;containing the working directory. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--local&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Perform a local pull in a bound branch. <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Local pulls are not applied to the <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;master branch. <br/>
&nbsp;--overwrite&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Ignore differences between branches and <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;overwrite unconditionally. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--remember&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Remember the specified location as a <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;default. <br/>
&nbsp;--revision ARG, -r&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;See&nbsp;&quot;help revisionspec&quot;&nbsp;for details. <br/>
&nbsp;--show-base&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show base revision text in conflicts. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show logs of pulled revisions. </p>
<p> See also: push, send, status-flags, update </p>
<p> Turn this branch into a mirror of another branch. </p>
<p> By default, this command only works on branches that have not diverged. Branches are considered diverged if the destination branch&#8217;s most recent commit is one that has not been merged (directly or indirectly) into the parent. </p>
<p> If branches have diverged, you can use &#8216;bzr merge&#8217; to integrate the changes from one into the other. Once one branch has merged, the other should be able to pull it again. </p>
<p> If you want to replace your local changes and just want your branch to match the remote one, use pull --overwrite. This will work even if the two branches have diverged. </p>
<p> If there is no default location set, the first pull will set it (use --no-remember to avoid setting it). After that, you can omit the location to use the default. To change the default, use --remember. The value will only be saved if the remote location can be accessed. </p>
<p> The --verbose option will display the revisions pulled using the log_format configuration option. You can use a different format by overriding it with -Olog_format=&lt;other_format&gt;. </p>
<p> Note: The location can be specified either in the form of a branch, or in the form of a path to a file containing a merge directive generated with bzr send. </p>
<h3>bzr push [LOCATION]</h3>
<p> Options: <br/>
&nbsp;--create-prefix&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Create the path leading up to the branch <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;if it does not already exist. <br/>
&nbsp;--directory ARG, -d&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Branch to push from, rather than the one <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;containing the working directory. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--no-tree&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Don&#8217;t populate the working tree, even <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;for protocols that support it. <br/>
&nbsp;--overwrite&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Ignore differences between branches and <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;overwrite unconditionally. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--remember&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Remember the specified location as a <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;default. <br/>
&nbsp;--revision ARG, -r&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;See&nbsp;&quot;help revisionspec&quot;&nbsp;for details. <br/>
&nbsp;--stacked&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Create a stacked branch that references <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;the public location of the parent <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;branch. <br/>
&nbsp;--stacked-on ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Create a stacked branch that refers to <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;another branch for the commit history. <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only the work not present in the <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;referenced branch is included in the <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;branch created. <br/>
&nbsp;--strict&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Refuse to push if there are uncommitted <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;changes in the working tree, --no-strict <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;disables the check. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--use-existing-dir&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;By default push will fail if the target <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;directory exists, but does not already <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;have a control directory.&nbsp;&nbsp;This flag <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;will allow push to proceed. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> See also: pull, update, working-trees </p>
<p> Update a mirror of this branch. </p>
<p> The target branch will not have its working tree populated because this is both expensive, and is not supported on remote file systems. </p>
<p> Some smart servers or protocols *may* put the working tree in place in the future. </p>
<p> This command only works on branches that have not diverged. Branches are considered diverged if the destination branch&#8217;s most recent commit is one that has not been merged (directly or indirectly) by the source branch. </p>
<p> If branches have diverged, you can use &#8216;bzr push --overwrite&#8217; to replace the other branch completely, discarding its unmerged changes. </p>
<p> If you want to ensure you have the different changes in the other branch, do a merge (see bzr help merge) from the other branch, and commit that. After that you will be able to do a push without &#8216;--overwrite&#8217;. </p>
<p> If there is no default push location set, the first push will set it (use --no-remember to avoid setting it). After that, you can omit the location to use the default. To change the default, use --remember. The value will only be saved if the remote location can be accessed. </p>
<p> The --verbose option will display the revisions pushed using the log_format configuration option. You can use a different format by overriding it with -Olog_format=&lt;other_format&gt;. </p>
<h3>bzr reconcile [BRANCH]</h3>
<p> Options: <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> See also: check </p>
<p> Reconcile bzr metadata in a branch. </p>
<p> This can correct data mismatches that may have been caused by previous ghost operations or bzr upgrades. You should only need to run this command if &#8216;bzr check&#8217; or a bzr developer advises you to run it. </p>
<p> If a second branch is provided, cross-branch reconciliation is also attempted, which will check that data like the tree root id which was not present in very early bzr versions is represented correctly in both branches. </p>
<p> At the same time it is run it may recompress data resulting in a potential saving in disk space or performance gain. </p>
<p> The branch *MUST* be on a listable system such as local disk or sftp. </p>
<h3>bzr reconfigure [LOCATION]</h3>
<p> Options: <br/>
&nbsp;--bind-to ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Branch to bind checkout to. <br/>
&nbsp;--force&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Perform reconfiguration even if local <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;changes will be lost. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--repository_trees ARG&nbsp;&nbsp;&nbsp;&nbsp;Whether new branches in the repository <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;have trees. <br/>
&nbsp;--with-no-trees&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Reconfigure repository to not create <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;working trees on branches by default. <br/>
&nbsp;--with-trees&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Reconfigure repository to create working <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;trees on branches by default. <br/>
&nbsp;--repository_type ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Location fo the repository. <br/>
&nbsp;--standalone&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Reconfigure to be a standalone branch <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(i.e. stop using shared repository). <br/>
&nbsp;--use-shared&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Reconfigure to use a shared repository. <br/>
&nbsp;--stacked-on ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Reconfigure a branch to be stacked on <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;another branch. <br/>
&nbsp;--tree_type ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The relation between branch and tree. <br/>
&nbsp;--branch&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Reconfigure to be an unbound branch with <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;no working tree. <br/>
&nbsp;--checkout&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Reconfigure to be a bound branch with a <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;working tree. <br/>
&nbsp;--lightweight-checkout&nbsp;&nbsp;&nbsp;&nbsp;Reconfigure to be a lightweight checkout <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(with no local history). <br/>
&nbsp;--tree&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Reconfigure to be an unbound branch with <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;a working tree. <br/>
&nbsp;--unstacked&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Reconfigure a branch to be unstacked. <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;This may require copying substantial <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;data into it. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> See also: branches, checkouts, standalone-trees, working-trees </p>
<p> Reconfigure the type of a bzr directory. </p>
<p> A target configuration must be specified. </p>
<p> For checkouts, the bind-to location will be auto-detected if not specified. The order of preference is 1. For a lightweight checkout, the current bound location. 2. For branches that used to be checkouts, the previously-bound location. 3. The push location. 4. The parent location. If none of these is available, --bind-to must be specified. </p>
<h3>bzr remerge [FILE...]</h3>
<p> Options: <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--merge-type ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Select a particular merge algorithm. <br/>
&nbsp;--diff3&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Merge using external diff3. <br/>
&nbsp;--lca&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;LCA-newness merge. <br/>
&nbsp;--merge3&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Native diff3-style merge. <br/>
&nbsp;--weave&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Weave-based merge. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--reprocess&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Reprocess to reduce spurious conflicts. <br/>
&nbsp;--show-base&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show base revision text in conflicts. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> Redo a merge. </p>
<p> Use this if you want to try a different merge technique while resolving conflicts. Some merge techniques are better than others, and remerge lets you try different ones on different files. </p>
<p> The options for remerge have the same meaning and defaults as the ones for merge. The difference is that remerge can (only) be run when there is a pending merge, and it lets you specify particular files. </p>
<p> Examples: <br/>
&nbsp;Re-do the merge of all conflicted files, and show the base text in <br/>
&nbsp;conflict regions, in addition to the usual THIS and OTHER texts: </p>
<p> <br/>
&nbsp;&nbsp;bzr remerge --show-base </p>
<p> <br/>
&nbsp;Re-do the merge of&nbsp;&quot;foobar&quot;, using the weave merge algorithm, with <br/>
&nbsp;additional processing to reduce the size of conflict regions: </p>
<p> <br/>
&nbsp;&nbsp;bzr remerge --merge-type weave --reprocess foobar </p>
<h3>bzr remove [FILE...]</h3>
<p> Options: <br/>
&nbsp;--file-deletion-strategy ARGThe file deletion mode to be used. <br/>
&nbsp;--force&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Delete all the specified files, even if <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;they can not be recovered and even if <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;they are non-empty directories. <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(deprecated, use no-backup) <br/>
&nbsp;--keep&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Delete from bzr but leave the working <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;copy. <br/>
&nbsp;--no-backup&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Don&#8217;t backup changed files. <br/>
&nbsp;--safe&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Backup changed files&nbsp;(default). <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--new&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only remove files that have never been <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;committed. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> Aliases: rm, del </p>
<p> Remove files or directories. </p>
<p> This makes Bazaar stop tracking changes to the specified files. Bazaar will delete them if they can easily be recovered using revert otherwise they will be backed up (adding an extention of the form .~#~). If no options or parameters are given Bazaar will scan for files that are being tracked by Bazaar but missing in your tree and stop tracking them for you. </p>
<h3>bzr remove-branch [LOCATION]</h3>
<p> Options: <br/>
&nbsp;--directory ARG, -d&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Branch to operate on, instead of working <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;directory. <br/>
&nbsp;--force&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Remove branch even if it is the active <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;branch. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> Alias: rmbranch </p>
<p> Remove a branch. </p>
<p> This will remove the branch from the specified location but will keep any working tree or repository in place. </p>
<p> Examples: </p>
<p> <br/>
&nbsp;&nbsp;Remove the branch at repo/trunk: </p>
<p> <br/>
&nbsp;bzr remove-branch repo/trunk </p>
<h3>bzr remove-tree [LOCATION...]</h3>
<p> Options: <br/>
&nbsp;--force&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Remove the working tree even if it has <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;uncommitted or shelved changes. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> See also: checkout, working-trees </p>
<p> Remove the working tree from a given branch/checkout. </p>
<p> Since a lightweight checkout is little more than a working tree this will refuse to run against one. </p>
<p> To re-create the working tree, use &quot;bzr checkout&quot;. </p>
<h3>bzr rename</h3>
<p> Alias for &quot;mv&quot;, see &quot;bzr mv&quot;.  </p>
<h3>bzr renames [DIR]</h3>
<p> Options: <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> See also: status </p>
<p> Show list of renamed files. <br/>
&nbsp; </p>
<h3>bzr resolve [FILE...]</h3>
<p> Options: <br/>
&nbsp;--action ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;How to resolve the conflict. <br/>
&nbsp;--done&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Marks the conflict as resolved. <br/>
&nbsp;--take-other&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Resolve the conflict taking the merged <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;version into account. <br/>
&nbsp;--take-this&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Resolve the conflict preserving the <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;version in the working tree. <br/>
&nbsp;--all&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Resolve all conflicts in this tree. <br/>
&nbsp;--directory ARG, -d&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Branch to operate on, instead of working <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;directory. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> Alias: resolved </p>
<p> See also: conflicts </p>
<p> Mark a conflict as resolved. </p>
<p> Merge will do its best to combine the changes in two branches, but there are some kinds of problems only a human can fix. When it encounters those, it will mark a conflict. A conflict means that you need to fix something, before you can commit. </p>
<p> Once you have fixed a problem, use &quot;bzr resolve&quot; to automatically mark text conflicts as fixed, &quot;bzr resolve FILE&quot; to mark a specific conflict as resolved, or &quot;bzr resolve --all&quot; to mark all conflicts as resolved. </p>
<h3>bzr resolved</h3>
<p> Alias for &quot;resolve&quot;, see &quot;bzr resolve&quot;.  </p>
<h3>bzr revert [FILE...]</h3>
<p> Options: <br/>
&nbsp;--forget-merges&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Remove pending merge marker, without <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;changing any files. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--no-backup&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Do not save backups of reverted files. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--revision ARG, -r&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;See&nbsp;&quot;help revisionspec&quot;&nbsp;for details. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> See also: cat, export, merge, shelve </p>
<p> Revert files to a previous revision. </p>
<p> Giving a list of files will revert only those files. Otherwise, all files will be reverted. If the revision is not specified with &#8216;--revision&#8217;, the last committed revision is used. </p>
<p> To remove only some changes, without reverting to a prior version, use merge instead. For example, &quot;merge . -r -2..-3&quot; (don&#8217;t forget the &quot;.&quot;) will remove the changes introduced by the second last commit (-2), without affecting the changes introduced by the last commit (-1). To remove certain changes on a hunk-by-hunk basis, see the shelve command. </p>
<p> By default, any files that have been manually changed will be backed up first. (Files changed only by merge are not backed up.) Backup files have &#8216;.~#~&#8216; appended to their name, where # is a number. </p>
<p> When you provide files, you can use their current pathname or the pathname from the target revision. So you can use revert to &quot;undelete&quot; a file by name. If you name a directory, all the contents of that directory will be reverted. </p>
<p> If you have newly added files since the target revision, they will be removed. If the files to be removed have been changed, backups will be created as above. Directories containing unknown files will not be deleted. </p>
<p> The working tree contains a list of revisions that have been merged but not yet committed. These revisions will be included as additional parents of the next commit. Normally, using revert clears that list as well as reverting the files. If any files are specified, revert leaves the list of uncommitted merges alone and reverts only the files. Use ``bzr revert ` ` in the tree root to revert all files but keep the recorded merges, and ``bzr revert --forget-merges`` to clear the pending merge list without reverting any files. </p>
<p> Using &quot;bzr revert --forget-merges&quot;, it is possible to apply all of the changes from a branch in a single revision. To do this, perform the merge as desired. Then doing revert with the &quot;--forget-merges&quot; option will keep the content of the tree as it was, but it will clear the list of pending merges. The next commit will then contain all of the changes that are present in the other branch, but without any other parent revisions. Because this technique forgets where these changes originated, it may cause additional conflicts on later merges involving the same source and target branches. </p>
<h3>bzr revno [LOCATION]</h3>
<p> Options: <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--revision ARG, -r&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;See&nbsp;&quot;help revisionspec&quot;&nbsp;for details. <br/>
&nbsp;--tree&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show revno of working tree. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> See also: info </p>
<p> Show current revision number. </p>
<p> This is equal to the number of revisions on this branch. </p>
<h3>bzr rm</h3>
<p> Alias for &quot;remove&quot;, see &quot;bzr remove&quot;.  </p>
<h3>bzr rmbranch</h3>
<p> Alias for &quot;remove-branch&quot;, see &quot;bzr remove-branch&quot;.  </p>
<h3>bzr root [FILENAME]</h3>
<p> Options: <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> Show the tree root directory. </p>
<p> The root is the nearest enclosing directory with a .bzr control directory. </p>
<h3>bzr send [SUBMIT_BRANCH] [PUBLIC_BRANCH]</h3>
<p> Options: <br/>
&nbsp;--body ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Body for the email. <br/>
&nbsp;--format ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Use the specified output format. <br/>
&nbsp;--from ARG, -f&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Branch to generate the submission from, <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;rather than the one containing the <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;working directory. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--mail-to ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Mail the request to this address. <br/>
&nbsp;--message ARG, -m&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Message string. <br/>
&nbsp;--no-bundle&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Do not include a bundle in the merge <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;directive. <br/>
&nbsp;--no-patch&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Do not include a preview patch in the <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;merge directive. <br/>
&nbsp;--output ARG, -o&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Write merge directive to this file or <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;directory;&nbsp;use - for stdout. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--remember&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Remember submit and public branch. <br/>
&nbsp;--revision ARG, -r&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;See&nbsp;&quot;help revisionspec&quot;&nbsp;for details. <br/>
&nbsp;--strict&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Refuse to send if there are uncommitted <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;changes in the working tree, --no-strict <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;disables the check. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> See also: merge, pull </p>
<p> Mail or create a merge-directive for submitting changes. </p>
<p> A merge directive provides many things needed for requesting merges: </p>
<p> * A machine-readable description of the merge to perform </p>
<p> * An optional patch that is a preview of the changes requested </p>
<p> * An optional bundle of revision data, so that the changes can be applied <br/>
&nbsp;&nbsp;directly from the merge directive, without retrieving data from a <br/>
&nbsp;&nbsp;branch. </p>
<p> `bzr send` creates a compact data set that, when applied using bzr merge, has the same effect as merging from the source branch. </p>
<p> By default the merge directive is self-contained and can be applied to any branch containing submit_branch in its ancestory without needing access to the source branch. </p>
<p> If --no-bundle is specified, then Bazaar doesn&#8217;t send the contents of the revisions, but only a structured request to merge from the public_location. In that case the public_branch is needed and it must be up-to-date and accessible to the recipient. The public_branch is always included if known, so that people can check it later. </p>
<p> The submit branch defaults to the parent of the source branch, but can be overridden. Both submit branch and public branch will be remembered in branch.conf the first time they are used for a particular branch. The source branch defaults to that containing the working directory, but can be changed using --from. </p>
<p> Both the submit branch and the public branch follow the usual behavior with respect to --remember: If there is no default location set, the first send will set it (use --no-remember to avoid setting it). After that, you can omit the location to use the default. To change the default, use --remember. The value will only be saved if the location can be accessed. </p>
<p> In order to calculate those changes, bzr must analyse the submit branch. Therefore it is most efficient for the submit branch to be a local mirror. If a public location is known for the submit_branch, that location is used in the merge directive. </p>
<p> The default behaviour is to send the merge directive by mail, unless -o is given, in which case it is sent to a file. </p>
<p> Mail is sent using your preferred mail program. This should be transparent on Windows (it uses MAPI). On Unix, it requires the xdg-email utility. If the preferred client can&#8217;t be found (or used), your editor will be used. </p>
<p> To use a specific mail program, set the mail_client configuration option. (For Thunderbird 1.5, this works around some bugs.) Supported values for specific clients are &quot;claws&quot;, &quot;evolution&quot;, &quot;kmail&quot;, &quot;mail.app&quot; (MacOS X&#8217;s Mail.app), &quot;mutt&quot;, and &quot;thunderbird&quot;; generic options are &quot;default&quot;, &quot;editor&quot;, &quot;emacsclient&quot;, &quot;mapi&quot;, and &quot;xdg-email&quot;. Plugins may also add supported clients. </p>
<p> If mail is being sent, a to address is required. This can be supplied either on the commandline, by setting the submit_to configuration option in the branch itself or the child_submit_to configuration option in the submit branch. </p>
<p> Two formats are currently supported: &quot;4&quot; uses revision bundle format 4 and merge directive format 2. It is significantly faster and smaller than older formats. It is compatible with Bazaar 0.19 and later. It is the default. &quot;0.9&quot; uses revision bundle format 0.9 and merge directive format 1. It is compatible with Bazaar 0.12 - 0.18. </p>
<p> The merge directives created by bzr send may be applied using bzr merge or bzr pull by specifying a file containing a merge directive as the location. </p>
<p> bzr send makes extensive use of public locations to map local locations into URLs that can be used by other people. See `bzr help configuration` to set them, and use `bzr info` to display them. </p>
<h3>bzr serve</h3>
<p> Options: <br/>
&nbsp;--allow-writes&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;By default the server is a readonly <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;server.&nbsp;&nbsp;Supplying --allow-writes <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;enables write access to the contents of <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;the served directory and below.&nbsp;&nbsp;Note <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;that&nbsp;``bzr serve``&nbsp;does not perform <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;authentication, so unless some form of <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;external authentication is arranged <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;supplying this option leads to global <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;uncontrolled write access to your file <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;system. <br/>
&nbsp;--client-timeout ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Override the default idle client timeout <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(5min). <br/>
&nbsp;--directory ARG, -d&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Serve contents of this directory. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--inet&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Serve on stdin/out for use from inetd or <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;sshd. <br/>
&nbsp;--port ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Listen for connections on nominated port <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;of the form&nbsp;[hostname:]portnumber. <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Passing 0 as the port number will result <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;in a dynamically allocated port.&nbsp;&nbsp;The <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;default port depends on the protocol. <br/>
&nbsp;--protocol ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Protocol to serve. <br/>
&nbsp;--bzr&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The Bazaar smart server protocol over <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TCP.&nbsp;(default port: 4155) <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> Alias: server </p>
<p> Run the bzr server. </p>
<h3>bzr server</h3>
<p> Alias for &quot;serve&quot;, see &quot;bzr serve&quot;.  </p>
<h3>bzr shelve [FILE...]</h3>
<p> Options: <br/>
&nbsp;--all&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Shelve all changes. <br/>
&nbsp;--destroy&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Destroy removed changes instead of <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;shelving them. <br/>
&nbsp;--directory ARG, -d&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Branch to operate on, instead of working <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;directory. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--list&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;List shelved changes. <br/>
&nbsp;--message ARG, -m&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Message string. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--revision ARG, -r&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;See&nbsp;&quot;help revisionspec&quot;&nbsp;for details. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. <br/>
&nbsp;--writer ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Method to use for writing diffs. <br/>
&nbsp;--plain&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Plaintext diff output. </p>
<p> See also: configuration, unshelve </p>
<p> Temporarily set aside some changes from the current tree. </p>
<p> Shelve allows you to temporarily put changes you&#8217;ve made &quot;on the shelf&quot;, ie. out of the way, until a later time when you can bring them back from the shelf with the &#8216;unshelve&#8217; command. The changes are stored alongside your working tree, and so they aren&#8217;t propagated along with your branch nor will they survive its deletion. </p>
<p> If shelve --list is specified, previously-shelved changes are listed. </p>
<p> Shelve is intended to help separate several sets of changes that have been inappropriately mingled. If you just want to get rid of all changes and you don&#8217;t need to restore them later, use revert. If you want to shelve all text changes at once, use shelve --all. </p>
<p> If filenames are specified, only the changes to those files will be shelved. Other files will be left untouched. </p>
<p> If a revision is specified, changes since that revision will be shelved. </p>
<p> You can put multiple items on the shelf, and by default, &#8216;unshelve&#8217; will restore the most recently shelved changes. </p>
<p> For complicated changes, it is possible to edit the changes in a separate editor program to decide what the file remaining in the working copy should look like. To do this, add the configuration option </p>
<p> <br/>
&nbsp;change_editor&nbsp;=&nbsp;PROGRAM&nbsp;@new_path&nbsp;@old_path </p>
<p> where @new_path is replaced with the path of the new version of the file and @old_path is replaced with the path of the old version of the file. The PROGRAM should save the new file with the desired contents of the file in the working tree. <br/>
&nbsp; </p>
<h3>bzr sign-my-commits [LOCATION] [COMMITTER]</h3>
<p> Options: <br/>
&nbsp;--dry-run&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Don&#8217;t actually sign anything, just print <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;the revisions that would be signed. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> Sign all commits by a given committer. </p>
<p> If location is not specified the local tree is used. If committer is not specified the default committer is used. </p>
<p> This does not sign commits that already have signatures. </p>
<h3>bzr split TREE</h3>
<p> Options: <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> See also: join </p>
<p> Split a subdirectory of a tree into a separate tree. </p>
<p> This command will produce a target tree in a format that supports rich roots, like &#8216;rich-root&#8217; or &#8216;rich-root-pack&#8217;. These formats cannot be converted into earlier formats like &#8216;dirstate-tags&#8217;. </p>
<p> The TREE argument should be a subdirectory of a working tree. That subdirectory will be converted into an independent tree, with its own branch. Commits in the top-level tree will not apply to the new subtree. </p>
<h3>bzr st</h3>
<p> Alias for &quot;status&quot;, see &quot;bzr status&quot;.  </p>
<h3>bzr stat</h3>
<p> Alias for &quot;status&quot;, see &quot;bzr status&quot;.  </p>
<h3>bzr status [FILE...]</h3>
<p> Options: <br/>
&nbsp;--change ARG, -c&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Select changes introduced by the <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;specified revision. See also&nbsp;&quot;help <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;revisionspec&quot;. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--no-classify&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Do not mark object type using indicator. <br/>
&nbsp;--no-pending&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Don&#8217;t show pending merges. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--revision ARG, -r&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;See&nbsp;&quot;help revisionspec&quot;&nbsp;for details. <br/>
&nbsp;--short, -S&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Use short status indicators. <br/>
&nbsp;--show-ids&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show internal object ids. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. <br/>
&nbsp;--versioned, -V&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only show versioned files. </p>
<p> Aliases: st, stat </p>
<p> See also: diff, revert, status-flags </p>
<p> Display status summary. </p>
<p> This reports on versioned and unknown files, reporting them grouped by state. Possible states are: </p>
<p> added <br/>
&nbsp;Versioned in the working copy but not in the previous revision. </p>
<p> removed <br/>
&nbsp;Versioned in the previous revision but removed or deleted <br/>
&nbsp;in the working copy. </p>
<p> renamed <br/>
&nbsp;Path of this file changed from the previous revision; <br/>
&nbsp;the text may also have changed.&nbsp;&nbsp;This includes files whose <br/>
&nbsp;parent directory was renamed. </p>
<p> modified <br/>
&nbsp;Text has changed since the previous revision. </p>
<p> kind changed <br/>
&nbsp;File kind has been changed&nbsp;(e.g. from file to directory). </p>
<p> unknown <br/>
&nbsp;Not versioned and not matching an ignore pattern. </p>
<p> Additionally for directories, symlinks and files with a changed executable bit, Bazaar indicates their type using a trailing character: &#8216;/&#8216;, &#8216;@&#8216; or &#8216;*&#8216; respectively. These decorations can be disabled using the &#8216;--no-classify&#8217; option. </p>
<p> To see ignored files use &#8216;bzr ignored&#8217;. For details on the changes to file texts, use &#8216;bzr diff&#8217;. </p>
<p> Note that --short or -S gives status flags for each item, similar to Subversion&#8217;s status command. To get output similar to svn -q, use bzr status -SV. </p>
<p> If no arguments are specified, the status of the entire working directory is shown. Otherwise, only the status of the specified files or directories is reported. If a directory is given, status is reported for everything inside that directory. </p>
<p> Before merges are committed, the pending merge tip revisions are shown. To see all pending merge revisions, use the -v option. To skip the display of pending merge information altogether, use the no-pending option or specify a file/directory. </p>
<p> To compare the working directory to a specific revision, pass a single revision to the revision argument. </p>
<p> To see which files have changed in a specific revision, or between two revisions, pass a revision range to the revision argument. This will produce the same results as calling &#8216;bzr diff --summarize&#8217;. </p>
<h3>bzr switch [TO_LOCATION]</h3>
<p> Options: <br/>
&nbsp;--create-branch, -b&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Create the target branch from this one <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;before switching to it. <br/>
&nbsp;--directory ARG, -d&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Branch to operate on, instead of working <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;directory. <br/>
&nbsp;--force&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Switch even if local commits will be <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;lost. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--revision ARG, -r&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;See&nbsp;&quot;help revisionspec&quot;&nbsp;for details. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> Set the branch of a checkout and update. </p>
<p> For lightweight checkouts, this changes the branch being referenced. For heavyweight checkouts, this checks that there are no local commits versus the current bound branch, then it makes the local branch a mirror of the new location and binds to it. </p>
<p> In both cases, the working tree is updated and uncommitted changes are merged. The user can commit or revert these as they desire. </p>
<p> Pending merges need to be committed or reverted before using switch. </p>
<p> The path to the branch to switch to can be specified relative to the parent directory of the current branch. For example, if you are currently in a checkout of /path/to/branch, specifying &#8216;newbranch&#8217; will find a branch at /path/to/newbranch. </p>
<p> Bound branches use the nickname of its master branch unless it is set locally, in which case switching will update the local nickname to be that of the master. </p>
<h3>bzr tag [TAG_NAME]</h3>
<p> Options: <br/>
&nbsp;--delete&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Delete this tag rather than placing it. <br/>
&nbsp;--directory ARG, -d&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Branch in which to place the tag. <br/>
&nbsp;--force&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Replace existing tags. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--revision ARG, -r&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;See&nbsp;&quot;help revisionspec&quot;&nbsp;for details. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> See also: commit, tags </p>
<p> Create, remove or modify a tag naming a revision. </p>
<p> Tags give human-meaningful names to revisions. Commands that take a -r (--revision) option can be given -rtag:X, where X is any previously created tag. </p>
<p> Tags are stored in the branch. Tags are copied from one branch to another along when you branch, push, pull or merge. </p>
<p> It is an error to give a tag name that already exists unless you pass --force, in which case the tag is moved to point to the new revision. </p>
<p> To rename a tag (change the name but keep it on the same revsion), run ``bzr tag new-name -r tag:old-name`` and then ``bzr tag --delete oldname``. </p>
<p> If no tag name is specified it will be determined through the &#8216;automatic_tag_name&#8217; hook. This can e.g. be used to automatically tag upstream releases by reading configure.ac. See ``bzr help hooks`` for details. </p>
<h3>bzr tags</h3>
<p> Options: <br/>
&nbsp;--directory ARG, -d&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Branch whose tags should be displayed. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--revision ARG, -r&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;See&nbsp;&quot;help revisionspec&quot;&nbsp;for details. <br/>
&nbsp;--show-ids&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show internal object ids. <br/>
&nbsp;--sort ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Sort tags by different criteria. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> See also: tag </p>
<p> List tags. </p>
<p> This command shows a table of tag names and the revisions they reference. </p>
<h3>bzr testament [BRANCH]</h3>
<p> Options: <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--long&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Produce long-format testament. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--revision ARG, -r&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;See&nbsp;&quot;help revisionspec&quot;&nbsp;for details. <br/>
&nbsp;--strict&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Produce a strict-format testament. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> Show testament (signing-form) of a revision. </p>
<h3>bzr unbind</h3>
<p> Options: <br/>
&nbsp;--directory ARG, -d&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Branch to operate on, instead of working <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;directory. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> See also: bind, checkouts </p>
<p> Convert the current checkout into a regular branch. </p>
<p> After unbinding, the local branch is considered independent and subsequent commits will be local only. </p>
<h3>bzr uncommit [LOCATION]</h3>
<p> Options: <br/>
&nbsp;--dry-run&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Don&#8217;t actually make changes. <br/>
&nbsp;--force&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Say yes to all questions. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--keep-tags&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Keep tags that point to removed <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;revisions. <br/>
&nbsp;--local&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only remove the commits from the local <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;branch when in a checkout. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--revision ARG, -r&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;See&nbsp;&quot;help revisionspec&quot;&nbsp;for details. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> See also: commit </p>
<p> Remove the last committed revision. </p>
<p> --verbose will print out what is being removed. --dry-run will go through all the motions, but not actually remove anything. </p>
<p> If --revision is specified, uncommit revisions to leave the branch at the specified revision. For example, &quot;bzr uncommit -r 15&quot; will leave the branch at revision 15. </p>
<p> Uncommit leaves the working tree ready for a new commit. The only change it may make is to restore any pending merges that were present before the commit. </p>
<h3>bzr unshelve [SHELF_ID]</h3>
<p> Options: <br/>
&nbsp;--action ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The action to perform. <br/>
&nbsp;--apply&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Apply changes and remove from the shelf. <br/>
&nbsp;--delete-only&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Delete changes without applying them. <br/>
&nbsp;--dry-run&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show changes, but do not apply or remove <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;them. <br/>
&nbsp;--keep&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Apply changes but don&#8217;t delete them. <br/>
&nbsp;--preview&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Instead of unshelving the changes, show <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;the diff that would result from <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;unshelving. <br/>
&nbsp;--directory ARG, -d&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Branch to operate on, instead of working <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;directory. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> See also: shelve </p>
<p> Restore shelved changes. </p>
<p> By default, the most recently shelved changes are restored. However if you specify a shelf by id those changes will be restored instead. This works best when the changes don&#8217;t depend on each other. </p>
<h3>bzr up</h3>
<p> Alias for &quot;update&quot;, see &quot;bzr update&quot;.  </p>
<h3>bzr update [DIR]</h3>
<p> Options: <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--revision ARG, -r&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;See&nbsp;&quot;help revisionspec&quot;&nbsp;for details. <br/>
&nbsp;--show-base&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show base revision text in conflicts. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> Alias: up </p>
<p> See also: pull, status-flags, working-trees </p>
<p> Update a working tree to a new revision. </p>
<p> This will perform a merge of the destination revision (the tip of the branch, or the specified revision) into the working tree, and then make that revision the basis revision for the working tree. </p>
<p> You can use this to visit an older revision, or to update a working tree that is out of date from its branch. </p>
<p> If there are any uncommitted changes in the tree, they will be carried across and remain as uncommitted changes after the update. To discard these changes, use &#8216;bzr revert&#8217;. The uncommitted changes may conflict with the changes brought in by the change in basis revision. </p>
<p> If the tree&#8217;s branch is bound to a master branch, bzr will also update the branch from the master. </p>
<p> You cannot update just a single file or directory, because each Bazaar working tree has just a single basis revision. If you want to restore a file that has been removed locally, use &#8216;bzr revert&#8217; instead of &#8216;bzr update&#8217;. If you want to restore a file to its state in a previous revision, use &#8216;bzr revert&#8217; with a &#8216;-r&#8217; option, or use &#8216;bzr cat&#8217; to write out the old content of that file to a new location. </p>
<p> The &#8216;dir&#8217; argument, if given, must be the location of the root of a working tree to update. By default, the working tree that contains the current working directory is used. </p>
<h3>bzr upgrade [URL]</h3>
<p> Options: <br/>
&nbsp;--clean&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Remove the backup.bzr directory if <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;successful. <br/>
&nbsp;--dry-run&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show what would be done, but don&#8217;t <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;actually do anything. <br/>
&nbsp;--format ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Upgrade to a specific format.&nbsp;&nbsp;See&nbsp;&quot;bzr <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;help formats&quot;&nbsp;for details. <br/>
&nbsp;--2a&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Format for the bzr 2.0 series. Uses <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;group-compress storage. Provides rich <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;roots which are a one-way transition. <br/>
&nbsp;--default&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Format for the bzr 2.0 series. Uses <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;group-compress storage. Provides rich <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;roots which are a one-way transition. <br/>
&nbsp;--development-colo&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The 2a format with experimental support <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;for colocated branches. <br/>
&nbsp;--pack-0.92&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Pack-based format used in 1.x series. <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Introduced in 0.92. Interoperates with <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;bzr repositories before 0.92 but cannot <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;be read by bzr&nbsp;&lt;&nbsp;0.92. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> See also: check, formats, reconcile </p>
<p> Upgrade a repository, branch or working tree to a newer format. </p>
<p> When the default format has changed after a major new release of Bazaar, you may be informed during certain operations that you should upgrade. Upgrading to a newer format may improve performance or make new features available. It may however limit interoperability with older repositories or with older versions of Bazaar. </p>
<p> If you wish to upgrade to a particular format rather than the current default, that can be specified using the --format option. As a consequence, you can use the upgrade command this way to &quot;downgrade&quot; to an earlier format, though some conversions are a one way process (e.g. changing from the 1.x default to the 2.x default) so downgrading is not always possible. </p>
<p> A backup.bzr.~#~ directory is created at the start of the conversion process (where # is a number). By default, this is left there on completion. If the conversion fails, delete the new .bzr directory and rename this one back in its place. Use the --clean option to ask for the backup.bzr directory to be removed on successful conversion. Alternatively, you can delete it by hand if everything looks good afterwards. </p>
<p> If the location given is a shared repository, dependent branches are also converted provided the repository converts successfully. If the conversion of a branch fails, remaining branches are still tried. </p>
<p> For more information on upgrades, see the Bazaar Upgrade Guide, <a rel="nofollow" href="http://doc.bazaar.canonical.com/latest/en/upgrade-guide/.">http://doc.bazaar.canonical.com/latest/en/upgrade-guide/.</a> </p>
<h3>bzr verify-signatures [LOCATION]</h3>
<p> Options: <br/>
&nbsp;--acceptable-keys ARG, -k Comma separated list of GPG key patterns <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;which are acceptable for verification. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--revision ARG, -r&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;See&nbsp;&quot;help revisionspec&quot;&nbsp;for details. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> Verify all commit signatures. </p>
<p> Verifies that all commits in the branch are signed by known GnuPG keys. </p>
<h3>bzr version</h3>
<p> Options: <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--short&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Print just the version number. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> Show version of bzr. </p>
<h3>bzr version-info [LOCATION]</h3>
<p> Options: <br/>
&nbsp;--all&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Include all possible information. <br/>
&nbsp;--check-clean&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Check if tree is clean. <br/>
&nbsp;--format ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Select the output format. <br/>
&nbsp;--custom&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Version info in Custom template-based <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;format. <br/>
&nbsp;--python&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Version info in Python format. <br/>
&nbsp;--rio&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Version info in RIO&nbsp;(simple text)&nbsp;format <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(default). <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--include-file-revisions&nbsp;&nbsp;Include the last revision for each file. <br/>
&nbsp;--include-history&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Include the revision-history. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--revision ARG, -r&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;See&nbsp;&quot;help revisionspec&quot;&nbsp;for details. <br/>
&nbsp;--template ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Template for the output. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> Show version information about this tree. </p>
<p> You can use this command to add information about version into source code of an application. The output can be in one of the supported formats or in a custom format based on a template. </p>
<p> For example: </p>
<p> <br/>
&nbsp;&nbsp;bzr version-info --custom&nbsp;\ <br/>
&nbsp;--template=&quot;#define VERSION_INFO&nbsp;\&quot;Project 1.2.3&nbsp;(r{revno})\&quot;\n&quot; </p>
<p> will produce a C header file with formatted string containing the current revision number. Other supported variables in templates are: </p>
<p> <br/>
&nbsp;&nbsp;*&nbsp;{date}&nbsp;- date of the last revision <br/>
&nbsp;&nbsp;*&nbsp;{build_date}&nbsp;- current date <br/>
&nbsp;&nbsp;*&nbsp;{revno}&nbsp;- revision number <br/>
&nbsp;&nbsp;*&nbsp;{revision_id}&nbsp;- revision id <br/>
&nbsp;&nbsp;*&nbsp;{branch_nick}&nbsp;- branch nickname <br/>
&nbsp;&nbsp;*&nbsp;{clean}&nbsp;- 0 if the source tree contains uncommitted changes, <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;otherwise 1 </p>
<h3>bzr view [FILE...]</h3>
<p> Options: <br/>
&nbsp;--all&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Apply list or delete action to all <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;views. <br/>
&nbsp;--delete&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Delete the view. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--name ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Name of the view to define, list or <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;delete. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--switch ARG&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Name of the view to switch to. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> Manage filtered views. </p>
<p> Views provide a mask over the tree so that users can focus on a subset of a tree when doing their work. After creating a view, commands that support a list of files - status, diff, commit, etc - effectively have that list of files implicitly given each time. An explicit list of files can still be given but those files must be within the current view. </p>
<p> In most cases, a view has a short life-span: it is created to make a selected change and is deleted once that change is committed. At other times, you may wish to create one or more named views and switch between them. </p>
<p> To disable the current view without deleting it, you can switch to the pseudo view called ``off``. This can be useful when you need to see the whole tree for an operation or two (e.g. merge) but want to switch back to your view after that. </p>
<p> Examples: <br/>
&nbsp;&nbsp;To define the current view: </p>
<p> <br/>
&nbsp;bzr view file1 dir1 ... </p>
<p> <br/>
&nbsp;&nbsp;To list the current view: </p>
<p> <br/>
&nbsp;bzr view </p>
<p> <br/>
&nbsp;&nbsp;To delete the current view: </p>
<p> <br/>
&nbsp;bzr view --delete </p>
<p> <br/>
&nbsp;&nbsp;To disable the current view without deleting it: </p>
<p> <br/>
&nbsp;bzr view --switch off </p>
<p> <br/>
&nbsp;&nbsp;To define a named view and switch to it: </p>
<p> <br/>
&nbsp;bzr view --name view-name file1 dir1 ... </p>
<p> <br/>
&nbsp;&nbsp;To list a named view: </p>
<p> <br/>
&nbsp;bzr view --name view-name </p>
<p> <br/>
&nbsp;&nbsp;To delete a named view: </p>
<p> <br/>
&nbsp;bzr view --name view-name --delete </p>
<p> <br/>
&nbsp;&nbsp;To switch to a named view: </p>
<p> <br/>
&nbsp;bzr view --switch view-name </p>
<p> <br/>
&nbsp;&nbsp;To list all views defined: </p>
<p> <br/>
&nbsp;bzr view --all </p>
<p> <br/>
&nbsp;&nbsp;To delete all views: </p>
<p> <br/>
&nbsp;bzr view --delete --all </p>
<h3>bzr whoami [NAME]</h3>
<p> Options: <br/>
&nbsp;--branch&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Set identity for the current branch <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;instead of globally. <br/>
&nbsp;--directory ARG, -d&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Branch to operate on, instead of working <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;directory. <br/>
&nbsp;--email&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display email address only. <br/>
&nbsp;--help, -h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help message. <br/>
&nbsp;--quiet, -q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Only display errors and warnings. <br/>
&nbsp;--usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show usage message and options. <br/>
&nbsp;--verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display more information. </p>
<p> Show or set bzr user id. </p>
<p> Examples: <br/>
&nbsp;Show the email of the current user: </p>
<p> <br/>
&nbsp;&nbsp;bzr whoami --email </p>
<p> <br/>
&nbsp;Set the current user: </p>
<p> <br/>
&nbsp;&nbsp;bzr whoami&nbsp;&quot;Frank Chu&nbsp;&lt;fchu [at] example.com&gt;&quot; </p>
<h2>ENVIRONMENT</h2>
<dl>
<dt><i>BZRPATH</i></dt>
<dd> <p> Path where <code>bzr</code> is to look for shell plugin external commands. </p>
 </dd>
<dt><i>BZR_EMAIL</i></dt>
<dd> <p> E-Mail address of the user. Overrides default user config. </p>
 </dd>
<dt><i>EMAIL</i></dt>
<dd> <p> E-Mail address of the user. Overrides default user config. </p>
 </dd>
<dt><i>BZR_EDITOR</i></dt>
<dd> <p> Editor for editing commit messages </p>
 </dd>
<dt><i>EDITOR</i></dt>
<dd> <p> Editor for editing commit messages </p>
 </dd>
<dt><i>BZR_PLUGIN_PATH</i></dt>
<dd> <p> Paths where bzr should look for plugins </p>
 </dd>
<dt><i>BZR_HOME</i></dt>
<dd> <p> Home directory for bzr </p>
 </dd></dl>
<h2>FILES</h2>
<dl>
<dt><i>~/.bazaar/bazaar.conf</i></dt>
<dd> <p> Contains the user&#8217;s default configuration. The section <code>[DEFAULT]</code> is used to define general configuration that will be applied everywhere. The section <code>[ALIASES]</code> can be used to create command aliases for commonly used options. </p>
<p> A typical config file might look something like: </p>
<p> <br/>
 [DEFAULT] <br/>
 email=John Doe &lt;jdoe [at] isp.com&gt; <br/>
 [ALIASES] <br/>
 commit = commit --strict <br/>
 log10 = log --short -r -10..-1 </p>
 </dd></dl>
<h2>SEE ALSO</h2>
<p> <code><a rel="nofollow" href="http://bazaar.canonical.com/">http://bazaar.canonical.com/</a></code> </p>

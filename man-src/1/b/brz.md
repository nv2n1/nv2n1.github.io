---
title: "brz(1)"
name: "brz"
section: "1"
letter: "b"
url: "/docs/linux/man/1-brz/"
description: "brz – Breezy next-generation distributed version control"
---

<p>brz – Breezy next-generation distributed version control</p> <h2>SYNOPSIS</h2>
<pre><code>brz command [ command_options ]
brz help
brz help command</code></pre><h2>DESCRIPTION</h2>
<p>Breezy (or brz) is a distributed version control system that is powerful, friendly, and scalable. Breezy is a fork of the Bazaar version control system.</p>
<p>Breezy keeps track of changes to software source code (or similar information); lets you explore who changed it, when, and why; merges concurrent changes; and helps people work together in a team.</p> <h2>COMMAND OVERVIEW</h2>
<dl> 
<dt><b>brz add [FILE...]</b></dt> 
<dd>Add specified files or directories.</dd> 
<dt><b>brz alias [NAME]</b></dt> 
<dd>Set/unset and display aliases.</dd> 
<dt><b>brz annotate FILENAME</b></dt> 
<dd>Show the origin of each line in a file.</dd> 
<dt><b>brz bind [LOCATION]</b></dt> 
<dd>Convert the current branch into a checkout of the supplied branch.</dd> 
<dt><b>brz bisect SUBCOMMAND [ARGS...]</b></dt> 
<dd>Find an interesting commit using a binary search.</dd> 
<dt><b>brz branch FROM_LOCATION [TO_LOCATION]</b></dt> 
<dd>Create a new branch that is a copy of an existing branch.</dd> 
<dt><b>brz branches [LOCATION]</b></dt> 
<dd>List the branches available at the current location.</dd> 
<dt><b>brz break-lock [LOCATION]</b></dt> 
<dd>Break a dead lock.</dd> 
<dt><b>brz cat FILENAME</b></dt> 
<dd>Write the contents of a file as of a given revision to standard output.</dd> 
<dt><b>brz check [PATH]</b></dt> 
<dd>Validate working tree structure, branch consistency and repository history.</dd> 
<dt><b>brz checkout [BRANCH_LOCATION] [TO_LOCATION]</b></dt> 
<dd>Create a new checkout of an existing branch.</dd> 
<dt><b>brz clean-tree</b></dt> 
<dd>Remove unwanted files from working tree.</dd> 
<dt><b>brz clone FROM_LOCATION [TO_LOCATION]</b></dt> 
<dd>Clone a control directory.</dd> 
<dt><b>brz commit [SELECTED...]</b></dt> 
<dd>Commit changes into a new revision.</dd> 
<dt><b>brz config [NAME]</b></dt> 
<dd>Display, set or remove a configuration option.</dd> 
<dt><b>brz conflicts</b></dt> 
<dd>List files with conflicts.</dd> 
<dt><b>brz cp [NAMES...]</b></dt> 
<dd>Copy a file.</dd> 
<dt><b>brz deleted</b></dt> 
<dd>List files deleted in the working tree.</dd> 
<dt><b>brz diff [FILE...]</b></dt> 
<dd>Show differences in the working tree, between revisions or branches.</dd> 
<dt><b>brz export DEST [BRANCH_OR_SUBDIR]</b></dt> 
<dd>Export current or past revision to a destination directory or archive.</dd> 
<dt><b>brz grep PATTERN [PATH...]</b></dt> 
<dd>Print lines matching PATTERN for specified files and revisions.</dd> 
<dt><b>brz help [TOPIC]</b></dt> 
<dd>Show help on a command or other topic.</dd> 
<dt><b>brz ignore [NAME_PATTERN...]</b></dt> 
<dd>Ignore specified files or patterns.</dd> 
<dt><b>brz ignored</b></dt> 
<dd>List ignored files and the patterns that matched them.</dd> 
<dt><b>brz import SOURCE [TREE]</b></dt> 
<dd>Import sources from a directory, tarball or zip file</dd> 
<dt><b>brz info [LOCATION]</b></dt> 
<dd>Show information about a working tree, branch or repository.</dd> 
<dt><b>brz init [LOCATION]</b></dt> 
<dd>Make a directory into a versioned branch.</dd> 
<dt><b>brz init-shared-repository LOCATION</b></dt> 
<dd>Create a shared repository for branches to share storage space.</dd> 
<dt><b>brz join TREE</b></dt> 
<dd>Combine a tree into its containing tree.</dd> 
<dt><b>brz launchpad-login [NAME]</b></dt> 
<dd>Show or set the Launchpad user ID.</dd> 
<dt><b>brz launchpad-logout</b></dt> 
<dd>Unset the Launchpad user ID.</dd> 
<dt><b>brz launchpad-open [LOCATION]</b></dt> 
<dd>Open a Launchpad branch page in your web browser.</dd> 
<dt><b>brz link-tree LOCATION</b></dt> 
<dd>Hardlink matching files to another tree.</dd> 
<dt><b>brz log [FILE...]</b></dt> 
<dd>Show historical log for a branch or subset of a branch.</dd> 
<dt><b>brz lp-find-proposal</b></dt> 
<dd>Find the proposal to merge this revision.</dd> 
<dt><b>brz ls [PATH]</b></dt> 
<dd>List files in a tree.</dd> 
<dt><b>brz merge [LOCATION]</b></dt> 
<dd>Perform a three-way merge.</dd> 
<dt><b>brz missing [OTHER_BRANCH]</b></dt> 
<dd>Show unmerged/unpulled revisions between two branches.</dd> 
<dt><b>brz mkdir DIR...</b></dt> 
<dd>Create a new versioned directory.</dd> 
<dt><b>brz mv [NAMES...]</b></dt> 
<dd>Move or rename a file.</dd> 
<dt><b>brz nick [NICKNAME]</b></dt> 
<dd>Print or set the branch nickname.</dd> 
<dt><b>brz pack [BRANCH_OR_REPO]</b></dt> 
<dd>Compress the data within a repository.</dd> 
<dt><b>brz patch [FILENAME]</b></dt> 
<dd>Apply a named patch to the current tree.</dd> 
<dt><b>brz ping LOCATION</b></dt> 
<dd>Pings a Bazaar smart server.</dd> 
<dt><b>brz plugins</b></dt> 
<dd>List the installed plugins.</dd> 
<dt><b>brz pull [LOCATION]</b></dt> 
<dd>Turn this branch into a mirror of another branch.</dd> 
<dt><b>brz push [LOCATION]</b></dt> 
<dd>Update a mirror of this branch.</dd> 
<dt><b>brz reconcile [BRANCH]</b></dt> 
<dd>Reconcile brz metadata in a branch.</dd> 
<dt><b>brz reconfigure [LOCATION]</b></dt> 
<dd>Reconfigure the type of a brz directory.</dd> 
<dt><b>brz remerge [FILE...]</b></dt> 
<dd>Redo a merge.</dd> 
<dt><b>brz remove [FILE...]</b></dt> 
<dd>Remove files or directories.</dd> 
<dt><b>brz remove-branch [LOCATION]</b></dt> 
<dd>Remove a branch.</dd> 
<dt><b>brz remove-tree [LOCATION...]</b></dt> 
<dd>Remove the working tree from a given branch/checkout.</dd> 
<dt><b>brz renames [DIR]</b></dt> 
<dd>Show list of renamed files.</dd> 
<dt><b>brz resolve [FILE...]</b></dt> 
<dd>Mark a conflict as resolved.</dd> 
<dt><b>brz revert [FILE...]</b></dt> 
<dd>Set files in the working tree back to the contents of a previous revision.</dd> 
<dt><b>brz revno [LOCATION]</b></dt> 
<dd>Show current revision number.</dd> 
<dt><b>brz root [FILENAME]</b></dt> 
<dd>Show the tree root directory.</dd> 
<dt><b>brz send [SUBMIT_BRANCH] [PUBLIC_BRANCH]</b></dt> 
<dd>Mail or create a merge-directive for submitting changes.</dd> 
<dt><b>brz serve</b></dt> 
<dd>Run the brz server.</dd> 
<dt><b>brz shelve [FILE...]</b></dt> 
<dd>Temporarily set aside some changes from the current tree.</dd> 
<dt><b>brz sign-my-commits [LOCATION] [COMMITTER]</b></dt> 
<dd>Sign all commits by a given committer.</dd> 
<dt><b>brz split TREE</b></dt> 
<dd>Split a subdirectory of a tree into a separate tree.</dd> 
<dt><b>brz status [FILE...]</b></dt> 
<dd>Display status summary.</dd> 
<dt><b>brz switch [TO_LOCATION]</b></dt> 
<dd>Set the branch of a checkout and update.</dd> 
<dt><b>brz tag [TAG_NAME]</b></dt> 
<dd>Create, remove or modify a tag naming a revision.</dd> 
<dt><b>brz tags</b></dt> 
<dd>List tags.</dd> 
<dt><b>brz testament [BRANCH]</b></dt> 
<dd>Show testament (signing-form) of a revision.</dd> 
<dt><b>brz unbind</b></dt> 
<dd>Convert the current checkout into a regular branch.</dd> 
<dt><b>brz uncommit [LOCATION]</b></dt> 
<dd>Remove the last committed revision.</dd> 
<dt><b>brz unshelve [SHELF_ID]</b></dt> 
<dd>Restore shelved changes.</dd> 
<dt><b>brz update [DIR]</b></dt> 
<dd>Update a working tree to a new revision.</dd> 
<dt><b>brz upgrade [URL]</b></dt> 
<dd>Upgrade a repository, branch or working tree to a newer format.</dd> 
<dt><b>brz verify-signatures [LOCATION]</b></dt> 
<dd>Verify all commit signatures.</dd> 
<dt><b>brz version</b></dt> 
<dd>Show version of brz.</dd> 
<dt><b>brz version-info [LOCATION]</b></dt> 
<dd>Show version information about this tree.</dd> 
<dt><b>brz view [FILE...]</b></dt> 
<dd>Manage filtered views.</dd> 
<dt><b>brz whoami [NAME]</b></dt> 
<dd>Show or set brz user id.</dd>
</dl> <h2>COMMAND REFERENCE</h2> <h3>brz --help</h3>
<p>Alias for &quot;help&quot;, see &quot;brz help&quot;.</p> <h3>brz -?</h3>
<p>Alias for &quot;help&quot;, see &quot;brz help&quot;.</p> <h3>brz -h</h3>
<p>Alias for &quot;help&quot;, see &quot;brz help&quot;.</p> <h3>brz ?</h3>
<p>Alias for &quot;help&quot;, see &quot;brz help&quot;.</p> <h3>brz add [FILE...]</h3>
<p>Options: <br/> --dry-run Show what would be done, but don't <br/> actually do anything. <br/> --file-ids-from ARG Lookup file ids from this tree. <br/> --help, -h Show help message. <br/> --no-recurse, -N Don't recursively add the contents of <br/> directories. <br/> --quiet, -q Only display errors and warnings. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>See also: ignore, remove</p>
<p>Add specified files or directories.</p>
<p>In non-recursive mode, all the named items are added, regardless of whether they were previously ignored. A warning is given if any of the named files are already versioned.</p>
<p>In recursive mode (the default), files are treated the same way but the behaviour for directories is different. Directories that are already versioned do not give a warning. All directories, whether already versioned or not, are searched for files or subdirectories that are neither versioned or ignored, and these are added. This search proceeds recursively into versioned directories. If no names are given '.' is assumed.</p>
<p>A warning will be printed when nested trees are encountered, unless they are explicitly ignored.</p>
<p>Therefore simply saying 'brz add' will version all files that are currently unknown.</p>
<p>Adding a file whose parent directory is not versioned will implicitly add the parent, and so on up to the root. This means you should never need to explicitly add a directory, they'll just get added when you add a file in the directory.</p>
<p>--dry-run will show which files would be added, but not actually add them.</p>
<p>--file-ids-from will try to use the file ids from the supplied path. It looks up ids trying to find a matching parent directory with the same filename, and then by pure path. This option is rarely needed but can be useful when adding the same logical file into two branches that will be merged later (without showing the two different adds as a conflict). It is also useful when merging another project into a subdirectory of this one.</p>
<p>Any files matching patterns in the ignore list will not be added unless they are explicitly mentioned.</p>
<p>In recursive mode, files larger than the configuration option add.maximum_file_size will be skipped. Named items are never skipped due to file size.</p>
 <h3>brz alias [NAME]</h3>
<p>Options: <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --remove Remove the alias. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>Set/unset and display aliases.</p>
<p>Examples: <br/> Show the current aliases:</p>
<p> <br/> brz alias</p>
<p> <br/> Show the alias specified for 'll':</p>
<p> <br/> brz alias ll</p>
<p> <br/> Set an alias for 'll':</p>
<p> <br/> brz alias ll=&quot;log --line -r-10..-1&quot;</p>
<p> <br/> To remove an alias for 'll':</p>
<p> <br/> brz alias --remove ll</p>
 <h3>brz ann</h3>
<p>Alias for &quot;annotate&quot;, see &quot;brz annotate&quot;.</p> <h3>brz annotate FILENAME</h3>
<p>Options: <br/> --all Show annotations on all lines. <br/> --directory ARG, -d Branch to operate on, instead of working <br/> directory. <br/> --help, -h Show help message. <br/> --long Show commit date in annotations. <br/> --quiet, -q Only display errors and warnings. <br/> --revision ARG, -r See &quot;help revisionspec&quot; for details. <br/> --show-ids Show internal object ids. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>Aliases: ann, blame, praise</p>
<p>Show the origin of each line in a file.</p>
<p>This prints out the given file with an annotation on the left side indicating which revision, author and date introduced the change.</p>
<p>If the origin is the same for a run of consecutive lines, it is shown only at the top, unless the --all option is given.</p>
 <h3>brz bind [LOCATION]</h3>
<p>Options: <br/> --directory ARG, -d Branch to operate on, instead of working <br/> directory. <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>See also: checkouts, unbind</p>
<p>Convert the current branch into a checkout of the supplied branch. If no branch is supplied, rebind to the last bound location.</p>
<p>Once converted into a checkout, commits must succeed on the master branch before they will be applied to the local branch.</p>
<p>Bound branches use the nickname of its master branch unless it is set locally, in which case binding will update the local nickname to be that of the master.</p>
 <h3>brz bisect SUBCOMMAND [ARGS...]</h3>
<p>Options: <br/> --directory ARG, -d Branch to operate on, instead of working <br/> directory. <br/> --help, -h Show help message. <br/> --output ARG, -o Write log to this file. <br/> --quiet, -q Only display errors and warnings. <br/> --revision ARG, -r See &quot;help revisionspec&quot; for details. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>Find an interesting commit using a binary search.</p>
<p>Bisecting, in a nutshell, is a way to find the commit at which some testable change was made, such as the introduction of a bug or feature. By identifying a version which did not have the interesting change and a later version which did, a developer can test for the presence of the change at various points in the history, eventually ending up at the precise commit when the change was first introduced.</p>
<p>This command uses subcommands to implement the search, each of which changes the state of the bisection. The subcommands are:</p>
<p>brz bisect start <br/> Start a bisect, possibly clearing out a previous bisect.</p>
<p>brz bisect yes [-r rev] <br/> The specified revision (or the current revision, if not given) <br/> has the characteristic we're looking for,</p>
<p>brz bisect no [-r rev] <br/> The specified revision (or the current revision, if not given) <br/> does not have the characteristic we're looking for,</p>
<p>brz bisect move -r rev <br/> Switch to a different revision manually. Use if the bisect <br/> algorithm chooses a revision that is not suitable. Try to <br/> move as little as possible.</p>
<p>brz bisect reset <br/> Clear out a bisection in progress.</p>
<p>brz bisect log [-o file] <br/> Output a log of the current bisection to standard output, or <br/> to the specified file.</p>
<p>brz bisect replay &lt;logfile&gt; <br/> Replay a previously-saved bisect log, forgetting any bisection <br/> that might be in progress.</p>
<p>brz bisect run &lt;script&gt; <br/> Bisect automatically using &lt;script&gt; to determine 'yes' or 'no'. <br/> &lt;script&gt; should exit with: <br/> 0 for yes <br/> 125 for unknown (like build failed so we could not test) <br/> anything else for no</p>
 <h3>brz blame</h3>
<p>Alias for &quot;annotate&quot;, see &quot;brz annotate&quot;.</p> <h3>brz branch FROM_LOCATION [TO_LOCATION]</h3>
<p>Options: <br/> --bind Bind new branch to from location. <br/> --colocated-branch ARG, -bName of colocated branch to sprout. <br/> --files-from ARG Get file contents from this tree. <br/> --hardlink Hard-link working tree files where <br/> possible. <br/> --help, -h Show help message. <br/> --no-recurse-nested Do not recursively check out nested <br/> trees. <br/> --no-tree Create a branch without a working-tree. <br/> --quiet, -q Only display errors and warnings. <br/> --revision ARG, -r See &quot;help revisionspec&quot; for details. <br/> --stacked Create a stacked branch referring to the <br/> source branch. The new branch will <br/> depend on the availability of the source <br/> branch for all operations. <br/> --standalone Do not use a shared repository, even if <br/> available. <br/> --switch Switch the checkout in the current <br/> directory to the new branch. <br/> --usage Show usage message and options. <br/> --use-existing-dir By default branch will fail if the <br/> target directory exists, but does not <br/> already have a control directory. This <br/> flag will allow branch to proceed. <br/> --verbose, -v Display more information.</p>
<p>See also: checkout</p>
<p>Create a new branch that is a copy of an existing branch.</p>
<p>If the TO_LOCATION is omitted, the last component of the FROM_LOCATION will be used. In other words, &quot;branch ../foo/bar&quot; will attempt to create ./bar. If the FROM_LOCATION has no / or path separator embedded, the TO_LOCATION is derived from the FROM_LOCATION by stripping a leading scheme or drive identifier, if any. For example, &quot;branch lp:foo-bar&quot; will attempt to create ./foo-bar.</p>
<p>To retrieve the branch as of a particular revision, supply the --revision parameter, as in &quot;branch foo/bar -r 5&quot;.</p>
 <h3>brz branches [LOCATION]</h3>
<p>Options: <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --recursive, -R Recursively scan for branches rather <br/> than just looking in the specified <br/> location. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>List the branches available at the current location.</p>
<p>This command will print the names of all the branches at the current location.</p>
 <h3>brz break-lock [LOCATION]</h3>
<p>Options: <br/> --config LOCATION is the directory where the <br/> config lock is. <br/> --force Do not ask for confirmation before <br/> breaking the lock. <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>Break a dead lock.</p>
<p>This command breaks a lock on a repository, branch, working directory or config file.</p>
<p>CAUTION: Locks should only be broken when you are sure that the process holding the lock has been stopped.</p>
<p>You can get information on what locks are open via the 'brz info [location]' command.</p>
<p>Examples: <br/> brz break-lock <br/> brz break-lock brz+ssh://example.com/brz/foo <br/> brz break-lock --conf ~/.config/breezy</p>
 <h3>brz cat FILENAME</h3>
<p>Options: <br/> --directory ARG, -d Branch to operate on, instead of working <br/> directory. <br/> --filters Apply content filters to display the <br/> convenience form. <br/> --help, -h Show help message. <br/> --name-from-revision The path name in the old tree. <br/> --quiet, -q Only display errors and warnings. <br/> --revision ARG, -r See &quot;help revisionspec&quot; for details. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>See also: ls</p>
<p>Write the contents of a file as of a given revision to standard output.</p>
<p>If no revision is nominated, the last revision is used.</p>
<p>Note: Take care to redirect standard output when using this command on a binary file.</p>
 <h3>brz check [PATH]</h3>
<p>Options: <br/> --branch Check the branch related to the current <br/> directory. <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --repo Check the repository related to the <br/> current directory. <br/> --tree Check the working tree related to the <br/> current directory. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>See also: reconcile</p>
<p>Validate working tree structure, branch consistency and repository history.</p>
<p>This command checks various invariants about branch and repository storage to detect data corruption or brz bugs.</p>
<p>The working tree and branch checks will only give output if a problem is detected. The output fields of the repository check are:</p>
<p>revisions <br/> This is just the number of revisions checked. It doesn't <br/> indicate a problem.</p>
<p>versionedfiles <br/> This is just the number of versionedfiles checked. It <br/> doesn't indicate a problem.</p>
<p>unreferenced ancestors <br/> Texts that are ancestors of other texts, but <br/> are not properly referenced by the revision ancestry. This is a <br/> subtle problem that Breezy can work around.</p>
<p>unique file texts <br/> This is the total number of unique file contents <br/> seen in the checked revisions. It does not indicate a problem.</p>
<p>repeated file texts <br/> This is the total number of repeated texts seen <br/> in the checked revisions. Texts can be repeated when their file <br/> entries are modified, but the file contents are not. It does not <br/> indicate a problem.</p>
<p>If no restrictions are specified, all data that is found at the given location will be checked.</p>
<p>Examples:</p>
<p> <br/> Check the tree and branch at 'foo':</p>
<p> <br/> brz check --tree --branch foo</p>
<p> <br/> Check only the repository at 'bar':</p>
<p> <br/> brz check --repo bar</p>
<p> <br/> Check everything at 'baz':</p>
<p> <br/> brz check baz</p>
 <h3>brz checkin</h3>
<p>Alias for &quot;commit&quot;, see &quot;brz commit&quot;.</p> <h3>brz checkout [BRANCH_LOCATION] [TO_LOCATION]</h3>
<p>Options: <br/> --files-from ARG Get file contents from this tree. <br/> --hardlink Hard-link working tree files where <br/> possible. <br/> --help, -h Show help message. <br/> --lightweight Perform a lightweight checkout. <br/> Lightweight checkouts depend on access <br/> to the branch for every operation. <br/> Normal checkouts can perform common <br/> operations like diff and status without <br/> such access, and also support local <br/> commits. <br/> --quiet, -q Only display errors and warnings. <br/> --revision ARG, -r See &quot;help revisionspec&quot; for details. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>Alias: co</p>
<p>See also: branch, checkouts, remove-tree, working-trees</p>
<p>Create a new checkout of an existing branch.</p>
<p>If BRANCH_LOCATION is omitted, checkout will reconstitute a working tree for the branch found in '.'. This is useful if you have removed the working tree or if it was never created - i.e. if you pushed the branch to its current location using SFTP.</p>
<p>If the TO_LOCATION is omitted, the last component of the BRANCH_LOCATION will be used. In other words, &quot;checkout ../foo/bar&quot; will attempt to create./bar. If the BRANCH_LOCATION has no / or path separator embedded, the TO_LOCATION is derived from the BRANCH_LOCATION by stripping a leading scheme or drive identifier, if any. For example, &quot;checkout lp:foo-bar&quot; will attempt to create ./foo-bar.</p>
<p>To retrieve the branch as of a particular revision, supply the --revision parameter, as in &quot;checkout foo/bar -r 5&quot;. Note that this will be immediately out of date [so you cannot commit] but it may be useful (i.e. to examine old code.)</p>
 <h3>brz ci</h3>
<p>Alias for &quot;commit&quot;, see &quot;brz commit&quot;.</p> <h3>brz clean-tree</h3>
<p>Options: <br/> --detritus Delete conflict files, merge and revert <br/> backups, and failed selftest dirs. <br/> --directory ARG, -d Branch to operate on, instead of working <br/> directory. <br/> --dry-run Show files to delete instead of deleting <br/> them. <br/> --force Do not prompt before deleting. <br/> --help, -h Show help message. <br/> --ignored Delete all ignored files. <br/> --quiet, -q Only display errors and warnings. <br/> --unknown Delete files unknown to brz (default). <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>Remove unwanted files from working tree.</p>
<p>By default, only unknown files, not ignored files, are deleted. Versioned files are never deleted.</p>
<p>Another class is 'detritus', which includes files emitted by brz during normal operations and selftests. (The value of these files decreases with time.)</p>
<p>If no options are specified, unknown files are deleted. Otherwise, option flags are respected, and may be combined.</p>
<p>To check what clean-tree will do, use --dry-run.</p>
 <h3>brz clone FROM_LOCATION [TO_LOCATION]</h3>
<p>Options: <br/> --help, -h Show help message. <br/> --no-recurse-nested Do not recursively check out nested <br/> trees. <br/> --quiet, -q Only display errors and warnings. <br/> --revision ARG, -r See &quot;help revisionspec&quot; for details. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>Clone a control directory.</p>

 <h3>brz co</h3>
<p>Alias for &quot;checkout&quot;, see &quot;brz checkout&quot;.</p> <h3>brz commit [SELECTED...]</h3>
<p>Options: <br/> --author ARG Set the author's name, if it's different <br/> from the committer. <br/> --bugs ARG Link to a related bug. (see &quot;brz help <br/> bugs&quot;). <br/> --commit-time ARG Manually set a commit time using commit <br/> date format, e.g. '2009-10-10 08:00:00 <br/> +0100'. <br/> --exclude ARG, -x Do not consider changes made to a given <br/> path. <br/> --file MSGFILE, -F Take commit message from this file. <br/> --fixes ARG Mark a bug as being fixed by this <br/> revision (see &quot;brz help bugs&quot;). <br/> --help, -h Show help message. <br/> --local Perform a local commit in a bound <br/> branch. Local commits are not pushed to <br/> the master branch until a normal commit <br/> is performed. <br/> --lossy When committing to a foreign version <br/> control system do not push data that can <br/> not be natively represented. <br/> --message ARG, -m Description of the new revision. <br/> --quiet, -q Only display errors and warnings. <br/> --show-diff, -p When no message is supplied, show the <br/> diff along with the status summary in <br/> the message editor. <br/> --strict Refuse to commit if there are unknown <br/> files in the working tree. <br/> --unchanged Commit even if nothing has changed. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>Aliases: ci, checkin</p>
<p>See also: add, bugs, hooks, uncommit</p>
<p>Commit changes into a new revision.</p>
<p>An explanatory message needs to be given for each commit. This is often done by using the --message option (getting the message from the command line) or by using the --file option (getting the message from a file). If neither of these options is given, an editor is opened for the user to enter the message. To see the changed files in the boilerplate text loaded into the editor, use the --show-diff option.</p>
<p>By default, the entire tree is committed and the person doing the commit is assumed to be the author. These defaults can be overridden as explained below.</p>
<p>Selective commits:</p>
<p> <br/> If selected files are specified, only changes to those files are <br/> committed. If a directory is specified then the directory and <br/> everything within it is committed.</p>
<p> <br/> When excludes are given, they take precedence over selected files. <br/> For example, to commit only changes within foo, but not changes <br/> within foo/bar:</p>
<p> <br/> brz commit foo -x foo/bar</p>
<p> <br/> A selective commit after a merge is not yet supported.</p>
<p>Custom authors:</p>
<p> <br/> If the author of the change is not the same person as the committer, <br/> you can specify the author's name using the --author option. The <br/> name should be in the same format as a committer-id, e.g. <br/> &quot;John Doe &lt;jdoe@example.com&gt;&quot;. If there is more than one author of <br/> the change you can specify the option multiple times, once for each <br/> author.</p>
<p>Checks:</p>
<p> <br/> A common mistake is to forget to add a new file or directory before <br/> running the commit command. The --strict option checks for unknown <br/> files and aborts the commit if any are found. More advanced pre-commit <br/> checks can be implemented by defining hooks. See \*(Aq\*(Aqbrz help hooks\*(Aq\*(Aq <br/> for details.</p>
<p>Things to note:</p>
<p> <br/> If you accidentally commit the wrong changes or make a spelling <br/> mistake in the commit message say, you can use the uncommit command <br/> to undo it. See \*(Aq\*(Aqbrz help uncommit\*(Aq\*(Aq for details.</p>
<p> <br/> Hooks can also be configured to run after a commit. This allows you <br/> to trigger updates to external systems like bug trackers. The --fixes <br/> option can be used to record the association between a revision and <br/> one or more bugs. See \*(Aq\*(Aqbrz help bugs\*(Aq\*(Aq for details.</p>
 <h3>brz config [NAME]</h3>
<p>Options: <br/> --all Display all the defined values for the <br/> matching options. <br/> --directory ARG, -d Branch to operate on, instead of working <br/> directory. <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --remove Remove the option from the configuration <br/> file. <br/> --scope ARG Reduce the scope to the specified <br/> configuration file. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>See also: configuration</p>
<p>Display, set or remove a configuration option.</p>
<p>Display the active value for option NAME.</p>
<p>If --all is specified, NAME is interpreted as a regular expression and all matching options are displayed mentioning their scope and without resolving option references in the value). The active value that bzr will take into account is the first one displayed for each option.</p>
<p>If NAME is not given, --all .* is implied (all options are displayed for the current scope).</p>
<p>Setting a value is achieved by using NAME=value without spaces. The value is set in the most relevant scope and can be checked by displaying the option again.</p>
<p>Removing a value is achieved by using --remove NAME.</p>
 <h3>brz conflicts</h3>
<p>Options: <br/> --directory ARG, -d Branch to operate on, instead of working <br/> directory. <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --text List paths of files with text conflicts. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>See also: conflict-types, resolve</p>
<p>List files with conflicts.</p>
<p>Merge will do its best to combine the changes in two branches, but there are some kinds of problems only a human can fix. When it encounters those, it will mark a conflict. A conflict means that you need to fix something, before you can commit.</p>
<p>Conflicts normally are listed as short, human-readable messages. If --text is supplied, the pathnames of files with text conflicts are listed, instead. (This is useful for editing all files with text conflicts.)</p>
<p>Use brz resolve when you have fixed a problem.</p>
 <h3>brz copy</h3>
<p>Alias for &quot;cp&quot;, see &quot;brz cp&quot;.</p> <h3>brz cp [NAMES...]</h3>
<p>Options: <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>Alias: copy</p>
<p>Copy a file.</p>
<p>Usage: <br/> brz cp OLDNAME NEWNAME</p>
<p> <br/> brz cp SOURCE... DESTINATION</p>
<p>If the last argument is a versioned directory, all the other names are copied into it. Otherwise, there must be exactly two arguments and the file is copied to a new name.</p>
<p>Files cannot be copied between branches. Only files can be copied at the moment.</p>
 <h3>brz del</h3>
<p>Alias for &quot;remove&quot;, see &quot;brz remove&quot;.</p> <h3>brz deleted</h3>
<p>Options: <br/> --directory ARG, -d Branch to operate on, instead of working <br/> directory. <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --show-ids Show internal object ids. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>See also: ls, status</p>
<p>List files deleted in the working tree.</p>

 <h3>brz di</h3>
<p>Alias for &quot;diff&quot;, see &quot;brz diff&quot;.</p> <h3>brz dif</h3>
<p>Alias for &quot;diff&quot;, see &quot;brz diff&quot;.</p> <h3>brz diff [FILE...]</h3>
<p>Options: <br/> --change ARG, -c Select changes introduced by the <br/> specified revision. See also &quot;help <br/> revisionspec&quot;. <br/> --check-style Warn if trailing whitespace or spurious <br/> changes have been added. <br/> --color ARG Color mode to use. &quot;always&quot;: Always <br/> colorize output (default). &quot;auto&quot;: Only <br/> colorize output if terminal supports it <br/> and STDOUT is a TTY. &quot;never&quot;: Never <br/> colorize output. <br/> --context ARG How many lines of context to show. <br/> --diff-options ARG Pass these options to the external diff <br/> program. <br/> --format ARG, -F Diff format to use. <br/> --help, -h Show help message. <br/> --new ARG Branch/tree to compare to. <br/> --old ARG Branch/tree to compare from. <br/> --prefix ARG, -p Set prefixes added to old and new <br/> filenames, as two values separated by a <br/> colon. (eg &quot;old/:new/&quot;). <br/> --quiet, -q Only display errors and warnings. <br/> --revision ARG, -r See &quot;help revisionspec&quot; for details. <br/> --usage Show usage message and options. <br/> --using ARG Use this command to compare files. <br/> --verbose, -v Display more information.</p>
<p>Aliases: di, dif</p>
<p>See also: status</p>
<p>Show differences in the working tree, between revisions or branches.</p>
<p>If no arguments are given, all changes for the current tree are listed. If files are given, only the changes in those files are listed. Remote and multiple branches can be compared by using the --old and --new options. If not provided, the default for both is derived from the first argument, if any, or the current tree if no arguments are given.</p>
<p>&quot;brz diff -p1&quot; is equivalent to &quot;brz diff --prefix old/:new/&quot;, and produces patches suitable for &quot;patch -p1&quot;.</p>
<p>Note that when using the -r argument with a range of revisions, the differences are computed between the two specified revisions. That is, the command does not show the changes introduced by the first revision in the range. This differs from the interpretation of revision ranges used by &quot;brz log&quot; which includes the first revision in the range.</p>
<p>Exit values: <br/> 1 - changed <br/> 2 - unrepresentable changes <br/> 3 - error <br/> 0 - no change</p>
<p>Examples: <br/> Shows the difference in the working tree versus the last commit:</p>
<p> <br/> brz diff</p>
<p> <br/> Difference between the working tree and revision 1:</p>
<p> <br/> brz diff -r1</p>
<p> <br/> Difference between revision 3 and revision 1:</p>
<p> <br/> brz diff -r1..3</p>
<p> <br/> Difference between revision 3 and revision 1 for branch xxx:</p>
<p> <br/> brz diff -r1..3 xxx</p>
<p> <br/> The changes introduced by revision 2 (equivalent to -r1..2):</p>
<p> <br/> brz diff -c2</p>
<p> <br/> To see the changes introduced by revision X:</p>
<p> <br/> brz diff -cX</p>
<p> <br/> Note that in the case of a merge, the -c option shows the changes <br/> compared to the left hand parent. To see the changes against <br/> another parent, use:</p>
<p> <br/> brz diff -r&lt;chosen_parent&gt;..X</p>
<p> <br/> The changes between the current revision and the previous revision <br/> (equivalent to -c-1 and -r-2..-1)</p>
<p> <br/> brz diff -r-2..</p>
<p> <br/> Show just the differences for file NEWS:</p>
<p> <br/> brz diff NEWS</p>
<p> <br/> Show the differences in working tree xxx for file NEWS:</p>
<p> <br/> brz diff xxx/NEWS</p>
<p> <br/> Show the differences from branch xxx to this working tree:</p>
<p> <br/> brz diff --old xxx</p>
<p> <br/> Show the differences between two branches for file NEWS:</p>
<p> <br/> brz diff --old xxx --new yyy NEWS</p>
<p> <br/> Same as 'brz diff' but prefix paths with old/ and new/:</p>
<p> <br/> brz diff --prefix old/:new/</p>
<p> <br/> Show the differences using a custom diff program with options:</p>
<p> <br/> brz diff --using /usr/bin/diff --diff-options -wu</p>
 <h3>brz export DEST [BRANCH_OR_SUBDIR]</h3>
<p>Options: <br/> --directory ARG, -d Branch to operate on, instead of working <br/> directory. <br/> --filters Apply content filters to export the <br/> convenient form. <br/> --format ARG Type of file to export to. <br/> --help, -h Show help message. <br/> --per-file-timestamps Set modification time of files to that <br/> of the last revision in which it was <br/> changed. <br/> --quiet, -q Only display errors and warnings. <br/> --recurse-nested Include contents of nested trees. <br/> --revision ARG, -r See &quot;help revisionspec&quot; for details. <br/> --root ARG Name of the root directory inside the <br/> exported file. <br/> --uncommitted Export the working tree contents rather <br/> than that of the last revision. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>Export current or past revision to a destination directory or archive.</p>
<p>If no revision is specified this exports the last committed revision.</p>
<p>Format may be an &quot;exporter&quot; name, such as tar, tgz, tbz2. If none is given, try to find the format with the extension. If no extension is found exports to a directory (equivalent to --format=dir).</p>
<p>If root is supplied, it will be used as the root directory inside container formats (tar, zip, etc). If it is not supplied it will default to the exported filename. The root option has no effect for 'dir' format.</p>
<p>If branch is omitted then the branch containing the current working directory will be used.</p>
<p>Note: Export of tree with non-ASCII filenames to zip is not supported.</p>
<p> <br/> ================= ========================= <br/> Supported formats Autodetected by extension <br/> ================= ========================= <br/> dir (none) <br/> tar .tar <br/> tbz2 .tar.bz2, .tbz2 <br/> tgz .tar.gz, .tgz <br/> zip .zip <br/> ================= =========================</p>
 <h3>brz grep PATTERN [PATH...]</h3>
<p>Options: <br/> --color WHEN Show match in color. WHEN is never, <br/> always or auto. <br/> --diff, -p Grep for pattern in changeset for each <br/> revision. <br/> --exclude GLOB, -X Skip files whose base name matches GLOB. <br/> --files-with-matches, -l Print only the name of each input file <br/> in which PATTERN is found. <br/> --files-without-match, -L Print only the name of each input file <br/> in which PATTERN is not found. <br/> --fixed-string, -F Interpret PATTERN is a single fixed <br/> string (not regex). <br/> --from-root Search for pattern starting from the <br/> root of the branch. (implies <br/> --recursive) <br/> --help, -h Show help message. <br/> --ignore-case, -i Ignore case distinctions while matching. <br/> --include GLOB, -I Search only files whose base name <br/> matches GLOB. <br/> --levels N Number of levels to display - 0 for all, <br/> 1 for collapsed (1 is default). <br/> --line-number, -n Show 1-based line number. <br/> --no-recursive Don't recurse into subdirectories. <br/> (default is --recursive) <br/> --null, -Z Write an ASCII NUL (\0) separator <br/> between output lines rather than a <br/> newline. <br/> --quiet, -q Only display errors and warnings. <br/> --revision ARG, -r See &quot;help revisionspec&quot; for details. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>Print lines matching PATTERN for specified files and revisions.</p>
<p>This command searches the specified files and revisions for a given pattern. The pattern is specified as a Python regular expressions[1].</p>
<p>If the file name is not specified, the revisions starting with the current directory are searched recursively. If the revision number is not specified, the working copy is searched. To search the last committed revision, use the '-r -1' or '-r last:1' option.</p>
<p>Unversioned files are not searched unless explicitly specified on the command line. Unversioned directores are not searched.</p>
<p>When searching a pattern, the output is shown in the 'filepath:string' format. If a revision is explicitly searched, the output is shown as 'filepath~N:string', where N is the revision number.</p>
<p>--include and --exclude options can be used to search only (or exclude from search) files with base name matches the specified Unix style GLOB pattern. The GLOB pattern an use *, ?, and [...] as wildcards, and \\ to quote wildcard or backslash character literally. Note that the glob pattern is not a regular expression.</p>
<p>[1] http://docs.python.org/library/re.html#regular-expression-syntax</p>
 <h3>brz help [TOPIC]</h3>
<p>Options: <br/> --help, -h Show help message. <br/> --long Show help on all commands. <br/> --quiet, -q Only display errors and warnings. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>Aliases: ?, --help, -?, -h</p>
<p>See also: topics</p>
<p>Show help on a command or other topic.</p>

 <h3>brz ignore [NAME_PATTERN...]</h3>
<p>Options: <br/> --default-rules Display the default ignore rules that <br/> brz uses. <br/> --directory ARG, -d Branch to operate on, instead of working <br/> directory. <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>See also: ignored, patterns, status</p>
<p>Ignore specified files or patterns.</p>
<p>See \*(Aq\*(Aqbrz help patterns\*(Aq\*(Aq for details on the syntax of patterns.</p>
<p>If a .bzrignore file does not exist, the ignore command will create one and add the specified files or patterns to the newly created file. The ignore command will also automatically add the.bzrignore file to be versioned. Creating a .bzrignore file without the use of the ignore command will require an explicit add command.</p>
<p>To remove patterns from the ignore list, edit the .bzrignore file. After adding, editing or deleting that file either indirectly by using this command or directly by using an editor, be sure to commit it.</p>
<p>Breezy also supports a global ignore file ~/.config/breezy/ignore. On Windows the global ignore file can be found in the application data directory as C:\Documents and Settings\&lt;user&gt;\Application Data\Breezy\3.0\ignore. Global ignores are not touched by this command. The global ignore file can be edited directly using an editor.</p>
<p>Patterns prefixed with '!' are exceptions to ignore patterns and take precedence over regular ignores. Such exceptions are used to specify files that should be versioned which would otherwise be ignored.</p>
<p>Patterns prefixed with '!!' act as regular ignore patterns, but have precedence over the '!' exception patterns.</p>
<p>Notes:</p>
<p>* Ignore patterns containing shell wildcards must be quoted from <br/> the shell on Unix.</p>
<p>* Ignore patterns starting with &quot;#&quot; act as comments in the ignore file. <br/> To ignore patterns that begin with that character, use the &quot;RE:&quot; prefix.</p>
<p>Examples: <br/> Ignore the top level Makefile:</p>
<p> <br/> brz ignore ./Makefile</p>
<p> <br/> Ignore .class files in all directories...:</p>
<p> <br/> brz ignore &quot;*.class&quot;</p>
<p> <br/> ...but do not ignore &quot;special.class&quot;:</p>
<p> <br/> brz ignore &quot;!special.class&quot;</p>
<p> <br/> Ignore files whose name begins with the &quot;#&quot; character:</p>
<p> <br/> brz ignore &quot;RE:^#&quot;</p>
<p> <br/> Ignore .o files under the lib directory:</p>
<p> <br/> brz ignore &quot;lib/**/*.o&quot;</p>
<p> <br/> Ignore .o files under the lib directory:</p>
<p> <br/> brz ignore &quot;RE:lib/.*\.o&quot;</p>
<p> <br/> Ignore everything but the &quot;debian&quot; toplevel directory:</p>
<p> <br/> brz ignore &quot;RE:(?!debian/).*&quot;</p>
<p> <br/> Ignore everything except the &quot;local&quot; toplevel directory, <br/> but always ignore autosave files ending in ~, even under local/:</p>
<p> <br/> brz ignore &quot;*&quot; <br/> brz ignore &quot;!./local&quot; <br/> brz ignore &quot;!!*~&quot;</p>
 <h3>brz ignored</h3>
<p>Options: <br/> --directory ARG, -d Branch to operate on, instead of working <br/> directory. <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>See also: ignore, ls</p>
<p>List ignored files and the patterns that matched them.</p>
<p>List all the ignored files and the ignore pattern that caused the file to be ignored.</p>
<p>Alternatively, to list just the files:</p>
<p> <br/> brz ls --ignored</p>
 <h3>brz import SOURCE [TREE]</h3>
<p>Options: <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>Import sources from a directory, tarball or zip file</p>
<p>This command will import a directory, tarball or zip file into a bzr tree, replacing any versioned files already present. If a directory is specified, it is used as the target. If the directory does not exist, or is not versioned, it is created.</p>
<p>Tarballs may be gzip or bzip2 compressed. This is autodetected.</p>
<p>If the tarball or zip has a single root directory, that directory is stripped when extracting the tarball. This is not done for directories.</p>
 <h3>brz info [LOCATION]</h3>
<p>Options: <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>See also: repositories, revno, working-trees</p>
<p>Show information about a working tree, branch or repository.</p>
<p>This command will show all known locations and formats associated to the tree, branch or repository.</p>
<p>In verbose mode, statistical information is included with each report. To see extended statistic information, use a verbosity level of 2 or higher by specifying the verbose option multiple times, e.g. -vv.</p>
<p>Branches and working trees will also report any missing revisions.</p>
<p>Examples:</p>
<p> <br/> Display information on the format and related locations:</p>
<p> <br/> brz info</p>
<p> <br/> Display the above together with extended format information and <br/> basic statistics (like the number of files in the working tree and <br/> number of revisions in the branch and repository):</p>
<p> <br/> brz info -v</p>
<p> <br/> Display the above together with number of committers to the branch:</p>
<p> <br/> brz info -vv</p>
 <h3>brz init [LOCATION]</h3>
<p>Options: <br/> --append-revisions-only Never change revnos or the existing log. <br/> Append revisions to it only. <br/> --create-prefix Create the path leading up to the branch <br/> if it does not already exist. <br/> --format ARG Specify a format for this branch. See <br/> &quot;help formats&quot; for a full list. <br/> --2a Format for the bzr 2.0 series. <br/> --bzr Format for the bzr 2.0 series. <br/> --default Format for the bzr 2.0 series. <br/> --git GIT repository. <br/> --git-bare Bare GIT repository (no working tree). <br/> --help, -h Show help message. <br/> --no-tree Create a branch without a working tree. <br/> --quiet, -q Only display errors and warnings. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>See also: branch, checkout, init-shared-repository</p>
<p>Make a directory into a versioned branch.</p>
<p>Use this to create an empty branch, or before importing an existing project.</p>
<p>If there is a repository in a parent directory of the location, then the history of the branch will be stored in the repository. Otherwise init creates a standalone branch which carries its own history in the .bzr directory.</p>
<p>If there is already a branch at the location but it has no working tree, the tree can be populated with 'brz checkout'.</p>
<p>Recipe for importing a tree of files:</p>
<p> <br/> cd ~/project <br/> brz init <br/> brz add . <br/> brz status <br/> brz commit -m &quot;imported project&quot;</p>
 <h3>brz init-repo</h3>
<p>Alias for &quot;init-shared-repository&quot;, see &quot;brz init-shared-repository&quot;.</p> <h3>brz init-shared-repo</h3>
<p>Alias for &quot;init-shared-repository&quot;, see &quot;brz init-shared-repository&quot;.</p> <h3>brz init-shared-repository LOCATION</h3>
<p>Options: <br/> --format ARG Specify a format for this repository. <br/> See &quot;brz help formats&quot; for details. <br/> --2a Format for the bzr 2.0 series. <br/> --bzr Format for the bzr 2.0 series. <br/> --default Format for the bzr 2.0 series. <br/> --git GIT repository. <br/> --git-bare Bare GIT repository (no working tree). <br/> --help, -h Show help message. <br/> --no-trees Branches in the repository will default <br/> to not having a working tree. <br/> --quiet, -q Only display errors and warnings. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>Aliases: init-shared-repo, init-repo</p>
<p>See also: branch, checkout, init, repositories</p>
<p>Create a shared repository for branches to share storage space.</p>
<p>New branches created under the repository directory will store their revisions in the repository, not in the branch directory. For branches with shared history, this reduces the amount of storage needed and speeds up the creation of new branches.</p>
<p>If the --no-trees option is given then the branches in the repository will not have working trees by default. They will still exist as directories on disk, but they will not have separate copies of the files at a certain revision. This can be useful for repositories that store branches which are interacted with through checkouts or remote branches, such as on a server.</p>
<p>Examples: <br/> Create a shared repository holding just branches:</p>
<p> <br/> brz init-shared-repo --no-trees repo <br/> brz init repo/trunk</p>
<p> <br/> Make a lightweight checkout elsewhere:</p>
<p> <br/> brz checkout --lightweight repo/trunk trunk-checkout <br/> cd trunk-checkout <br/> (add files here)</p>
 <h3>brz join TREE</h3>
<p>Options: <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>See also: split</p>
<p>Combine a tree into its containing tree.</p>
<p>This command requires the target tree to be in a rich-root format.</p>
<p>The TREE argument should be an independent tree, inside another tree, but not part of it. (Such trees can be produced by &quot;brz split&quot;, but also by running &quot;brz branch&quot; with the target inside a tree.)</p>
<p>The result is a combined tree, with the subtree no longer an independent part. This is marked as a merge of the subtree into the containing tree, and all history is preserved.</p>
 <h3>brz launchpad-login [NAME]</h3>
<p>Options: <br/> --help, -h Show help message. <br/> --no-check Don't check that the user name is valid. <br/> --quiet, -q Only display errors and warnings. <br/> --service-root ARG Launchpad service root to connect to <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>Alias: lp-login</p>
<p>Show or set the Launchpad user ID.</p>
<p>When communicating with Launchpad, some commands need to know your Launchpad user ID. This command can be used to set or show the user ID that Bazaar will use for such communication.</p>
<p>Examples: <br/> Show the Launchpad ID of the current user:</p>
<p> <br/> brz launchpad-login</p>
<p> <br/> Set the Launchpad ID of the current user to 'bob':</p>
<p> <br/> brz launchpad-login bob</p>
 <h3>brz launchpad-logout</h3>
<p>Options: <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>Alias: lp-logout</p>
<p>Unset the Launchpad user ID.</p>
<p>When communicating with Launchpad, some commands need to know your Launchpad user ID. This command will log you out from Launchpad. This means that communication with Launchpad will happen over HTTPS, and will not require one of your SSH keys to be available.</p>
 <h3>brz launchpad-open [LOCATION]</h3>
<p>Options: <br/> --dry-run Do not actually open the browser. Just <br/> say the URL we would use. <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>Alias: lp-open</p>
<p>Open a Launchpad branch page in your web browser.</p>
 <h3>brz link-tree LOCATION</h3>
<p>Options: <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>Hardlink matching files to another tree.</p>
<p>Only files with identical content and execute bit will be linked.</p>
 <h3>brz log [FILE...]</h3>
<p>Options: <br/> --authors ARG What names to list as authors - first, <br/> all or committer. <br/> --change ARG, -c Show just the specified revision. See <br/> also &quot;help revisionspec&quot;. <br/> --exclude-common-ancestry Display only the revisions that are not <br/> part of both ancestries (require <br/> -rX..Y). <br/> --forward Show from oldest to newest. <br/> --help, -h Show help message. <br/> --include-merged Show merged revisions like --levels 0 <br/> does. <br/> --levels N, -n Number of levels to display - 0 for all, <br/> 1 for flat. <br/> --limit N, -l Limit the output to the first N <br/> revisions. <br/> --log-format ARG Use specified log format. <br/> --gnu-changelog Format used by GNU ChangeLog files. <br/> --line Log format with one line per revision. <br/> --long Detailed log format. <br/> --short Moderately short log format. <br/> --match ARG, -m Show revisions whose properties match <br/> this expression. <br/> --match-author ARG Show revisions whose authors match this <br/> expression. <br/> --match-bugs ARG Show revisions whose bugs match this <br/> expression. <br/> --match-committer ARG Show revisions whose committer matches <br/> this expression. <br/> --match-message ARG Show revisions whose message matches <br/> this expression. <br/> --omit-merges Do not report commits with more than one <br/> parent. <br/> --quiet, -q Only display errors and warnings. <br/> --revision ARG, -r See &quot;help revisionspec&quot; for details. <br/> --show-diff, -p Show changes made in each revision as a <br/> patch. <br/> --show-ids Show internal object ids. <br/> --signatures Show digital signature validity. <br/> --timezone ARG Display timezone as local, original, or <br/> utc. <br/> --usage Show usage message and options. <br/> --verbose, -v Show files changed in each revision.</p>
<p>See also: log-formats, revisionspec</p>
<p>Show historical log for a branch or subset of a branch.</p>
<p>log is brz's default tool for exploring the history of a branch. The branch to use is taken from the first parameter. If no parameters are given, the branch containing the working directory is logged. Here are some simple examples:</p>
<p> <br/> brz log log the current branch <br/> brz log foo.py log a file in its branch <br/> brz log http://server/branch log a branch on a server</p>
<p>The filtering, ordering and information shown for each revision can be controlled as explained below. By default, all revisions are shown sorted (topologically) so that newer revisions appear before older ones and descendants always appear before ancestors. If displayed, merged revisions are shown indented under the revision in which they were merged.</p>
<p>Output control:</p>
<p> <br/> The log format controls how information about each revision is <br/> displayed. The standard log formats are called \*(Aq\*(Aqlong\*(Aq\*(Aq, \*(Aq\*(Aqshort\*(Aq\*(Aq <br/> and \*(Aq\*(Aqline\*(Aq\*(Aq. The default is long. See \*(Aq\*(Aqbrz help log-formats\*(Aq\*(Aq <br/> for more details on log formats.</p>
<p> <br/> The following options can be used to control what information is <br/> displayed:</p>
<p> <br/> -l N display a maximum of N revisions <br/> -n N display N levels of revisions (0 for all, 1 for collapsed) <br/> -v display a status summary (delta) for each revision <br/> -p display a diff (patch) for each revision <br/> --show-ids display revision-ids (and file-ids), not just revnos</p>
<p> <br/> Note that the default number of levels to display is a function of the <br/> log format. If the -n option is not used, the standard log formats show <br/> just the top level (mainline).</p>
<p> <br/> Status summaries are shown using status flags like A, M, etc. To see <br/> the changes explained using words like \*(Aq\*(Aqadded\*(Aq\*(Aq and \*(Aq\*(Aqmodified\*(Aq\*(Aq <br/> instead, use the -vv option.</p>
<p>Ordering control:</p>
<p> <br/> To display revisions from oldest to newest, use the --forward option. <br/> In most cases, using this option will have little impact on the total <br/> time taken to produce a log, though --forward does not incrementally <br/> display revisions like --reverse does when it can.</p>
<p>Revision filtering:</p>
<p> <br/> The -r option can be used to specify what revision or range of revisions <br/> to filter against. The various forms are shown below:</p>
<p> <br/> -rX display revision X <br/> -rX.. display revision X and later <br/> -r..Y display up to and including revision Y <br/> -rX..Y display from X to Y inclusive</p>
<p> <br/> See \*(Aq\*(Aqbrz help revisionspec\*(Aq\*(Aq for details on how to specify X and Y. <br/> Some common examples are given below:</p>
<p> <br/> -r-1 show just the tip <br/> -r-10.. show the last 10 mainline revisions <br/> -rsubmit:.. show what's new on this branch <br/> -rancestor:path.. show changes since the common ancestor of this <br/> branch and the one at location path <br/> -rdate:yesterday.. show changes since yesterday</p>
<p> <br/> When logging a range of revisions using -rX..Y, log starts at <br/> revision Y and searches back in history through the primary <br/> (&quot;left-hand&quot;) parents until it finds X. When logging just the <br/> top level (using -n1), an error is reported if X is not found <br/> along the way. If multi-level logging is used (-n0), X may be <br/> a nested merge revision and the log will be truncated accordingly.</p>
<p>Path filtering:</p>
<p> <br/> If parameters are given and the first one is not a branch, the log <br/> will be filtered to show only those revisions that changed the <br/> nominated files or directories.</p>
<p> <br/> Filenames are interpreted within their historical context. To log a <br/> deleted file, specify a revision range so that the file existed at <br/> the end or start of the range.</p>
<p> <br/> Historical context is also important when interpreting pathnames of <br/> renamed files/directories. Consider the following example:</p>
<p> <br/> * revision 1: add tutorial.txt <br/> * revision 2: modify tutorial.txt <br/> * revision 3: rename tutorial.txt to guide.txt; add tutorial.txt</p>
<p> <br/> In this case:</p>
<p> <br/> * \*(Aq\*(Aqbrz log guide.txt\*(Aq\*(Aq will log the file added in revision 1</p>
<p> <br/> * \*(Aq\*(Aqbrz log tutorial.txt\*(Aq\*(Aq will log the new file added in revision 3</p>
<p> <br/> * \*(Aq\*(Aqbrz log -r2 -p tutorial.txt\*(Aq\*(Aq will show the changes made to <br/> the original file in revision 2.</p>
<p> <br/> * \*(Aq\*(Aqbrz log -r2 -p guide.txt\*(Aq\*(Aq will display an error message as there <br/> was no file called guide.txt in revision 2.</p>
<p> <br/> Renames are always followed by log. By design, there is no need to <br/> explicitly ask for this (and no way to stop logging a file back <br/> until it was last renamed).</p>
<p>Other filtering:</p>
<p> <br/> The --match option can be used for finding revisions that match a <br/> regular expression in a commit message, committer, author or bug. <br/> Specifying the option several times will match any of the supplied <br/> expressions. --match-author, --match-bugs, --match-committer and <br/> --match-message can be used to only match a specific field.</p>
<p>Tips &amp; tricks:</p>
<p> <br/> GUI tools and IDEs are often better at exploring history than command <br/> line tools: you may prefer qlog from qbzr, or the Loggerhead web <br/> interface. See the Breezy <br/> Plugin Guide &lt;https://www.breezy-vcs.org/doc/plugins/en/&gt; and <br/> &lt;http://wiki.breezy-vcs.org/IDEIntegration&gt;.</p>
<p> <br/> You may find it useful to add the aliases below to \*(Aq\*(Aqbreezy.conf\*(Aq\*(Aq:</p>
<p> <br/> [ALIASES] <br/> tip = log -r-1 <br/> top = log -l10 --line <br/> show = log -v -p</p>
<p> <br/> \*(Aq\*(Aqbrz tip\*(Aq\*(Aq will then show the latest revision while \*(Aq\*(Aqbrz top\*(Aq\*(Aq <br/> will show the last 10 mainline revisions. To see the details of a <br/> particular revision X, \*(Aq\*(Aqbrz show -rX\*(Aq\*(Aq.</p>
<p> <br/> If you are interested in looking deeper into a particular merge X, <br/> use \*(Aq\*(Aqbrz log -n0 -rX\*(Aq\*(Aq.</p>
<p> <br/> \*(Aq\*(Aqbrz log -v\*(Aq\*(Aq on a branch with lots of history is currently <br/> very slow. A fix for this issue is currently under development. <br/> With or without that fix, it is recommended that a revision range <br/> be given when using the -v option.</p>
<p> <br/> brz has a generic full-text matching plugin, brz-search, that can be <br/> used to find revisions matching user names, commit messages, etc. <br/> Among other features, this plugin can find all revisions containing <br/> a list of words but not others.</p>
<p> <br/> When exploring non-mainline history on large projects with deep <br/> history, the performance of log can be greatly improved by installing <br/> the historycache plugin. This plugin buffers historical information <br/> trading disk space for faster speed.</p>
 <h3>brz lp-find-proposal</h3>
<p>Options: <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --revision ARG, -r See &quot;help revisionspec&quot; for details. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>Find the proposal to merge this revision.</p>
<p>Finds the merge proposal(s) that discussed landing the specified revision. This works only if the if the merged_revno was recorded for the merge proposal. The proposal(s) are opened in a web browser.</p>
<p>Only the revision specified is searched for. To find the mainline revision that merged it into mainline, use the &quot;mainline&quot; revision spec.</p>
<p>So, to find the merge proposal that reviewed line 1 of README:</p>
<p> <br/> brz lp-find-proposal -r mainline:annotate:README:1</p>
 <h3>brz lp-login</h3>
<p>Alias for &quot;launchpad-login&quot;, see &quot;brz launchpad-login&quot;.</p> <h3>brz lp-logout</h3>
<p>Alias for &quot;launchpad-logout&quot;, see &quot;brz launchpad-logout&quot;.</p> <h3>brz lp-open</h3>
<p>Alias for &quot;launchpad-open&quot;, see &quot;brz launchpad-open&quot;.</p> <h3>brz ls [PATH]</h3>
<p>Options: <br/> --directory ARG, -d Branch to operate on, instead of working <br/> directory. <br/> --from-root Print paths relative to the root of the <br/> branch. <br/> --help, -h Show help message. <br/> --ignored, -i Print ignored files. <br/> --kind ARG, -k List entries of a particular kind: file, <br/> directory, symlink, tree-reference. <br/> --null, -0 Use an ASCII NUL (\0) separator rather <br/> than a newline. <br/> --quiet, -q Only display errors and warnings. <br/> --recursive, -R Recurse into subdirectories. <br/> --revision ARG, -r See &quot;help revisionspec&quot; for details. <br/> --show-ids Show internal object ids. <br/> --unknown, -u Print unknown files. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information. <br/> --versioned, -V Print versioned files.</p>
<p>See also: cat, status</p>
<p>List files in a tree.</p>

 <h3>brz merge [LOCATION]</h3>
<p>Options: <br/> --change ARG, -c Select changes introduced by the <br/> specified revision. See also &quot;help <br/> revisionspec&quot;. <br/> --directory ARG, -d Branch to merge into, rather than the <br/> one containing the working directory. <br/> --force Merge even if the destination tree has <br/> uncommitted changes. <br/> --help, -h Show help message. <br/> --interactive, -i Select changes interactively. <br/> --merge-type ARG Select a particular merge algorithm. <br/> --diff3 Merge using external diff3. <br/> --lca LCA-newness merge. <br/> --merge3 Native diff3-style merge. <br/> --weave Weave-based merge. <br/> --preview Instead of merging, show a diff of the <br/> merge. <br/> --pull If the destination is already completely <br/> merged into the source, pull from the <br/> source rather than merging. When this <br/> happens, you do not need to commit the <br/> result. <br/> --quiet, -q Only display errors and warnings. <br/> --remember Remember the specified location as a <br/> default. <br/> --reprocess Reprocess to reduce spurious conflicts. <br/> --revision ARG, -r See &quot;help revisionspec&quot; for details. <br/> --show-base Show base revision text in conflicts. <br/> --uncommitted Apply uncommitted changes from a working <br/> copy, instead of branch changes. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>See also: remerge, send, status-flags, update</p>
<p>Perform a three-way merge.</p>
<p>The source of the merge can be specified either in the form of a branch, or in the form of a path to a file containing a merge directive generated with brz send. If neither is specified, the default is the upstream branch or the branch most recently merged using --remember. The source of the merge may also be specified in the form of a path to a file in another branch: in this case, only the modifications to that file are merged into the current working tree.</p>
<p>When merging from a branch, by default brz will try to merge in all new work from the other branch, automatically determining an appropriate base revision. If this fails, you may need to give an explicit base.</p>
<p>To pick a different ending revision, pass &quot;--revision OTHER&quot;. brz will try to merge in all new work up to and including revision OTHER.</p>
<p>If you specify two values, &quot;--revision BASE..OTHER&quot;, only revisions BASE through OTHER, excluding BASE but including OTHER, will be merged. If this causes some revisions to be skipped, i.e. if the destination branch does not already contain revision BASE, such a merge is commonly referred to as a &quot;cherrypick&quot;. Unlike a normal merge, Breezy does not currently track cherrypicks. The changes look like a normal commit, and the history of the changes from the other branch is not stored in the commit.</p>
<p>Revision numbers are always relative to the source branch.</p>
<p>Merge will do its best to combine the changes in two branches, but there are some kinds of problems only a human can fix. When it encounters those, it will mark a conflict. A conflict means that you need to fix something, before you can commit.</p>
<p>Use brz resolve when you have fixed a problem. See also brz conflicts.</p>
<p>If there is no default branch set, the first merge will set it (use --no-remember to avoid setting it). After that, you can omit the branch to use the default. To change the default, use --remember. The value will only be saved if the remote location can be accessed.</p>
<p>The results of the merge are placed into the destination working directory, where they can be reviewed (with brz diff), tested, and then committed to record the result of the merge.</p>
<p>merge refuses to run if there are any uncommitted changes, unless --force is given. If --force is given, then the changes from the source will be merged with the current working tree, including any uncommitted changes in the tree. The --force option can also be used to create a merge revision which has more than two parents.</p>
<p>If one would like to merge changes from the working tree of the other branch without merging any committed revisions, the --uncommitted option can be given.</p>
<p>To select only some changes to merge, use &quot;merge -i&quot;, which will prompt you to apply each diff hunk and file change, similar to &quot;shelve&quot;.</p>
<p>Examples: <br/> To merge all new revisions from brz.dev:</p>
<p> <br/> brz merge ../brz.dev</p>
<p> <br/> To merge changes up to and including revision 82 from brz.dev:</p>
<p> <br/> brz merge -r 82 ../brz.dev</p>
<p> <br/> To merge the changes introduced by 82, without previous changes:</p>
<p> <br/> brz merge -r 81..82 ../brz.dev</p>
<p> <br/> To apply a merge directive contained in /tmp/merge:</p>
<p> <br/> brz merge /tmp/merge</p>
<p> <br/> To create a merge revision with three parents from two branches <br/> feature1a and feature1b:</p>
<p> <br/> brz merge ../feature1a <br/> brz merge ../feature1b --force <br/> brz commit -m 'revision with three parents'</p>
 <h3>brz missing [OTHER_BRANCH]</h3>
<p>Options: <br/> --directory ARG, -d Branch to operate on, instead of working <br/> directory. <br/> --help, -h Show help message. <br/> --include-merged Show all revisions in addition to the <br/> mainline ones. <br/> --log-format ARG Use specified log format. <br/> --gnu-changelog Format used by GNU ChangeLog files. <br/> --line Log format with one line per revision. <br/> --long Detailed log format. <br/> --short Moderately short log format. <br/> --mine-only Display changes in the local branch <br/> only. <br/> --my-revision ARG Filter on local branch revisions <br/> (inclusive). See &quot;help revisionspec&quot; for <br/> details. <br/> --other Same as --theirs-only. <br/> --quiet, -q Only display errors and warnings. <br/> --reverse Reverse the order of revisions. <br/> --revision ARG, -r Filter on other branch revisions <br/> (inclusive). See &quot;help revisionspec&quot; for <br/> details. <br/> --show-ids Show internal object ids. <br/> --theirs-only Display changes in the remote branch <br/> only. <br/> --this Same as --mine-only. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>See also: merge, pull</p>
<p>Show unmerged/unpulled revisions between two branches.</p>
<p>OTHER_BRANCH may be local or remote.</p>
<p>To filter on a range of revisions, you can use the command -r begin..end -r revision requests a specific revision, -r ..end or -r begin.. are also valid.</p>
<p>Exit values: <br/> 1 - some missing revisions <br/> 0 - no missing revisions</p>
<p>Examples:</p>
<p> <br/> Determine the missing revisions between this and the branch at the <br/> remembered pull location:</p>
<p> <br/> brz missing</p>
<p> <br/> Determine the missing revisions between this and another branch:</p>
<p> <br/> brz missing http://server/branch</p>
<p> <br/> Determine the missing revisions up to a specific revision on the other <br/> branch:</p>
<p> <br/> brz missing -r ..-10</p>
<p> <br/> Determine the missing revisions up to a specific revision on this <br/> branch:</p>
<p> <br/> brz missing --my-revision ..-10</p>
 <h3>brz mkdir DIR...</h3>
<p>Options: <br/> --help, -h Show help message. <br/> --parents, -p No error if existing, make parent <br/> directories as needed. <br/> --quiet, -q Only display errors and warnings. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>Create a new versioned directory.</p>
<p>This is equivalent to creating the directory and then adding it.</p>
 <h3>brz move</h3>
<p>Alias for &quot;mv&quot;, see &quot;brz mv&quot;.</p> <h3>brz mv [NAMES...]</h3>
<p>Options: <br/> --after Move only the brz identifier of the <br/> file, because the file has already been <br/> moved. <br/> --auto Automatically guess renames. <br/> --dry-run Avoid making changes when guessing <br/> renames. <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>Aliases: move, rename</p>
<p>Move or rename a file.</p>
<p>Usage: <br/> brz mv OLDNAME NEWNAME</p>
<p> <br/> brz mv SOURCE... DESTINATION</p>
<p>If the last argument is a versioned directory, all the other names are moved into it. Otherwise, there must be exactly two arguments and the file is changed to a new name.</p>
<p>If OLDNAME does not exist on the filesystem but is versioned and NEWNAME does exist on the filesystem but is not versioned, mv assumes that the file has been manually moved and only updates its internal inventory to reflect that change. The same is valid when moving many SOURCE files to a DESTINATION.</p>
<p>Files cannot be moved between branches.</p>
 <h3>brz nick [NICKNAME]</h3>
<p>Options: <br/> --directory ARG, -d Branch to operate on, instead of working <br/> directory. <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>See also: info</p>
<p>Print or set the branch nickname.</p>
<p>If unset, the colocated branch name is used for colocated branches, and the branch directory name is used for other branches. To print the current nickname, execute with no argument.</p>
<p>Bound branches use the nickname of its master branch unless it is set locally.</p>
 <h3>brz pack [BRANCH_OR_REPO]</h3>
<p>Options: <br/> --clean-obsolete-packs Delete obsolete packs to save disk <br/> space. <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>See also: repositories</p>
<p>Compress the data within a repository.</p>
<p>This operation compresses the data within a bazaar repository. As bazaar supports automatic packing of repository, this operation is normally not required to be done manually.</p>
<p>During the pack operation, bazaar takes a backup of existing repository data, i.e. pack files. This backup is eventually removed by bazaar automatically when it is safe to do so. To save disk space by removing the backed up pack files, the --clean-obsolete-packs option may be used.</p>
<p>Warning: If you use --clean-obsolete-packs and your machine crashes during or immediately after repacking, you may be left with a state where the deletion has been written to disk but the new packs have not been. In this case the repository may be unusable.</p>
 <h3>brz patch [FILENAME]</h3>
<p>Options: <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --silent Suppress chatter. <br/> --strip ARG, -p Strip the smallest prefix containing num <br/> leading slashes from filenames. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>Apply a named patch to the current tree.</p>
 <h3>brz ping LOCATION</h3>
<p>Options: <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>Pings a Bazaar smart server.</p>
<p>This command sends a 'hello' request to the given location using the brz smart protocol, and reports the response.</p>
 <h3>brz plugins</h3>
<p>Options: <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>List the installed plugins.</p>
<p>This command displays the list of installed plugins including version of plugin and a short description of each.</p>
<p>--verbose shows the path where each plugin is located.</p>
<p>A plugin is an external component for Breezy that extends the revision control system, by adding or replacing code in Breezy. Plugins can do a variety of things, including overriding commands, adding new commands, providing additional network transports and customizing log output.</p>
<p>See the Breezy Plugin Guide &lt;https://www.breezy-vcs.org/doc/plugins/en/&gt; for further information on plugins including where to find them and how to install them. Instructions are also provided there on how to write new plugins using the Python programming language.</p>
 <h3>brz praise</h3>
<p>Alias for &quot;annotate&quot;, see &quot;brz annotate&quot;.</p> <h3>brz pull [LOCATION]</h3>
<p>Options: <br/> --directory ARG, -d Branch to pull into, rather than the one <br/> containing the working directory. <br/> --help, -h Show help message. <br/> --local Perform a local pull in a bound branch. <br/> Local pulls are not applied to the <br/> master branch. <br/> --overwrite Ignore differences between branches and <br/> overwrite unconditionally. <br/> --overwrite-tags Overwrite tags only. <br/> --quiet, -q Only display errors and warnings. <br/> --remember Remember the specified location as a <br/> default. <br/> --revision ARG, -r See &quot;help revisionspec&quot; for details. <br/> --show-base Show base revision text in conflicts. <br/> --usage Show usage message and options. <br/> --verbose, -v Show logs of pulled revisions.</p>
<p>See also: push, send, status-flags, update</p>
<p>Turn this branch into a mirror of another branch.</p>
<p>By default, this command only works on branches that have not diverged. Branches are considered diverged if the destination branch's most recent commit is one that has not been merged (directly or indirectly) into the parent.</p>
<p>If branches have diverged, you can use 'brz merge' to integrate the changes from one into the other. Once one branch has merged, the other should be able to pull it again.</p>
<p>If you want to replace your local changes and just want your branch to match the remote one, use pull --overwrite. This will work even if the two branches have diverged.</p>
<p>If there is no default location set, the first pull will set it (use --no-remember to avoid setting it). After that, you can omit the location to use the default. To change the default, use --remember. The value will only be saved if the remote location can be accessed.</p>
<p>The --verbose option will display the revisions pulled using the log_format configuration option. You can use a different format by overriding it with -Olog_format=&lt;other_format&gt;.</p>
<p>Note: The location can be specified either in the form of a branch, or in the form of a path to a file containing a merge directive generated with brz send.</p>
 <h3>brz push [LOCATION]</h3>
<p>Options: <br/> --create-prefix Create the path leading up to the branch <br/> if it does not already exist. <br/> --directory ARG, -d Branch to push from, rather than the one <br/> containing the working directory. <br/> --help, -h Show help message. <br/> --lossy Allow lossy push, i.e. dropping metadata <br/> that can't be represented in the target. <br/> --no-tree Don't populate the working tree, even <br/> for protocols that support it. <br/> --overwrite Ignore differences between branches and <br/> overwrite unconditionally. <br/> --overwrite-tags Overwrite tags only. <br/> --quiet, -q Only display errors and warnings. <br/> --remember Remember the specified location as a <br/> default. <br/> --revision ARG, -r See &quot;help revisionspec&quot; for details. <br/> --stacked Create a stacked branch that references <br/> the public location of the parent <br/> branch. <br/> --stacked-on ARG Create a stacked branch that refers to <br/> another branch for the commit history. <br/> Only the work not present in the <br/> referenced branch is included in the <br/> branch created. <br/> --strict Refuse to push if there are uncommitted <br/> changes in the working tree, --no-strict <br/> disables the check. <br/> --usage Show usage message and options. <br/> --use-existing-dir By default push will fail if the target <br/> directory exists, but does not already <br/> have a control directory. This flag <br/> will allow push to proceed. <br/> --verbose, -v Display more information.</p>
<p>See also: pull, update, working-trees</p>
<p>Update a mirror of this branch.</p>
<p>The target branch will not have its working tree populated because this is both expensive, and is not supported on remote file systems.</p>
<p>Some smart servers or protocols *may* put the working tree in place in the future.</p>
<p>This command only works on branches that have not diverged. Branches are considered diverged if the destination branch's most recent commit is one that has not been merged (directly or indirectly) by the source branch.</p>
<p>If branches have diverged, you can use 'brz push --overwrite' to replace the other branch completely, discarding its unmerged changes.</p>
<p>If you want to ensure you have the different changes in the other branch, do a merge (see brz help merge) from the other branch, and commit that. After that you will be able to do a push without '--overwrite'.</p>
<p>If there is no default push location set, the first push will set it (use --no-remember to avoid setting it). After that, you can omit the location to use the default. To change the default, use --remember. The value will only be saved if the remote location can be accessed.</p>
<p>The --verbose option will display the revisions pushed using the log_format configuration option. You can use a different format by overriding it with -Olog_format=&lt;other_format&gt;.</p>
 <h3>brz reconcile [BRANCH]</h3>
<p>Options: <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>See also: check</p>
<p>Reconcile brz metadata in a branch.</p>
<p>This can correct data mismatches that may have been caused by previous ghost operations or brz upgrades. You should only need to run this command if 'brz check' or a brz developer advises you to run it.</p>
<p>If a second branch is provided, cross-branch reconciliation is also attempted, which will check that data like the tree root id which was not present in very early brz versions is represented correctly in both branches.</p>
<p>At the same time it is run it may recompress data resulting in a potential saving in disk space or performance gain.</p>
<p>The branch *MUST* be on a listable system such as local disk or sftp.</p>
 <h3>brz reconfigure [LOCATION]</h3>
<p>Options: <br/> --bind-to ARG Branch to bind checkout to. <br/> --force Perform reconfiguration even if local <br/> changes will be lost. <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --repository_trees ARG Whether new branches in the repository <br/> have trees. <br/> --with-no-trees Reconfigure repository to not create <br/> working trees on branches by default. <br/> --with-trees Reconfigure repository to create working <br/> trees on branches by default. <br/> --repository_type ARG Location fo the repository. <br/> --standalone Reconfigure to be a standalone branch <br/> (i.e. stop using shared repository). <br/> --use-shared Reconfigure to use a shared repository. <br/> --stacked-on ARG Reconfigure a branch to be stacked on <br/> another branch. <br/> --tree_type ARG The relation between branch and tree. <br/> --branch Reconfigure to be an unbound branch with <br/> no working tree. <br/> --checkout Reconfigure to be a bound branch with a <br/> working tree. <br/> --lightweight-checkout Reconfigure to be a lightweight checkout <br/> (with no local history). <br/> --tree Reconfigure to be an unbound branch with <br/> a working tree. <br/> --unstacked Reconfigure a branch to be unstacked. <br/> This may require copying substantial <br/> data into it. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>See also: branches, checkouts, standalone-trees, working-trees</p>
<p>Reconfigure the type of a brz directory.</p>
<p>A target configuration must be specified.</p>
<p>For checkouts, the bind-to location will be auto-detected if not specified. The order of preference is 1. For a lightweight checkout, the current bound location. 2. For branches that used to be checkouts, the previously-bound location. 3. The push location. 4. The parent location. If none of these is available, --bind-to must be specified.</p>
 <h3>brz remerge [FILE...]</h3>
<p>Options: <br/> --help, -h Show help message. <br/> --merge-type ARG Select a particular merge algorithm. <br/> --diff3 Merge using external diff3. <br/> --lca LCA-newness merge. <br/> --merge3 Native diff3-style merge. <br/> --weave Weave-based merge. <br/> --quiet, -q Only display errors and warnings. <br/> --reprocess Reprocess to reduce spurious conflicts. <br/> --show-base Show base revision text in conflicts. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>Redo a merge.</p>
<p>Use this if you want to try a different merge technique while resolving conflicts. Some merge techniques are better than others, and remerge lets you try different ones on different files.</p>
<p>The options for remerge have the same meaning and defaults as the ones for merge. The difference is that remerge can (only) be run when there is a pending merge, and it lets you specify particular files.</p>
<p>Examples: <br/> Re-do the merge of all conflicted files, and show the base text in <br/> conflict regions, in addition to the usual THIS and OTHER texts:</p>
<p> <br/> brz remerge --show-base</p>
<p> <br/> Re-do the merge of &quot;foobar&quot;, using the weave merge algorithm, with <br/> additional processing to reduce the size of conflict regions:</p>
<p> <br/> brz remerge --merge-type weave --reprocess foobar</p>
 <h3>brz remove [FILE...]</h3>
<p>Options: <br/> --file-deletion-strategy ARGThe file deletion mode to be used. <br/> --keep Delete from brz but leave the working <br/> copy. <br/> --no-backup Don't backup changed files. <br/> --safe Backup changed files (default). <br/> --help, -h Show help message. <br/> --new Only remove files that have never been <br/> committed. <br/> --quiet, -q Only display errors and warnings. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>Aliases: rm, del</p>
<p>Remove files or directories.</p>
<p>This makes Breezy stop tracking changes to the specified files. Breezy will delete them if they can easily be recovered using revert otherwise they will be backed up (adding an extension of the form .~#~). If no options or parameters are given Breezy will scan for files that are being tracked by Breezy but missing in your tree and stop tracking them for you.</p>
 <h3>brz remove-branch [LOCATION]</h3>
<p>Options: <br/> --directory ARG, -d Branch to operate on, instead of working <br/> directory. <br/> --force Remove branch even if it is the active <br/> branch. <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>Alias: rmbranch</p>
<p>Remove a branch.</p>
<p>This will remove the branch from the specified location but will keep any working tree or repository in place.</p>
<p>Examples:</p>
<p> <br/> Remove the branch at repo/trunk:</p>
<p> <br/> brz remove-branch repo/trunk</p>
 <h3>brz remove-tree [LOCATION...]</h3>
<p>Options: <br/> --force Remove the working tree even if it has <br/> uncommitted or shelved changes. <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>See also: checkout, working-trees</p>
<p>Remove the working tree from a given branch/checkout.</p>
<p>Since a lightweight checkout is little more than a working tree this will refuse to run against one.</p>
<p>To re-create the working tree, use &quot;brz checkout&quot;.</p>
 <h3>brz rename</h3>
<p>Alias for &quot;mv&quot;, see &quot;brz mv&quot;.</p> <h3>brz renames [DIR]</h3>
<p>Options: <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>See also: status</p>
<p>Show list of renamed files.</p>

 <h3>brz resolve [FILE...]</h3>
<p>Options: <br/> --action ARG How to resolve the conflict. <br/> --auto Detect whether conflict has been <br/> resolved by user. <br/> --done Marks the conflict as resolved. <br/> --take-other Resolve the conflict taking the merged <br/> version into account. <br/> --take-this Resolve the conflict preserving the <br/> version in the working tree. <br/> --all Resolve all conflicts in this tree. <br/> --directory ARG, -d Branch to operate on, instead of working <br/> directory. <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>Alias: resolved</p>
<p>See also: conflicts</p>
<p>Mark a conflict as resolved.</p>
<p>Merge will do its best to combine the changes in two branches, but there are some kinds of problems only a human can fix. When it encounters those, it will mark a conflict. A conflict means that you need to fix something, before you can commit.</p>
<p>Once you have fixed a problem, use &quot;brz resolve&quot; to automatically mark text conflicts as fixed, &quot;brz resolve FILE&quot; to mark a specific conflict as resolved, or &quot;brz resolve --all&quot; to mark all conflicts as resolved.</p>
 <h3>brz resolved</h3>
<p>Alias for &quot;resolve&quot;, see &quot;brz resolve&quot;.</p> <h3>brz revert [FILE...]</h3>
<p>Options: <br/> --forget-merges Remove pending merge marker, without <br/> changing any files. <br/> --help, -h Show help message. <br/> --no-backup Do not save backups of reverted files. <br/> --quiet, -q Only display errors and warnings. <br/> --revision ARG, -r See &quot;help revisionspec&quot; for details. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>See also: cat, export, merge, shelve</p>
<p>Set files in the working tree back to the contents of a previous revision.</p>
<p>Giving a list of files will revert only those files. Otherwise, all files will be reverted. If the revision is not specified with '--revision', the working tree basis revision is used. A revert operation affects only the working tree, not any revision history like the branch and repository or the working tree basis revision.</p>
<p>To remove only some changes, without reverting to a prior version, use merge instead. For example, &quot;merge . -r -2..-3&quot; (don't forget the &quot;.&quot;) will remove the changes introduced by the second last commit (-2), without affecting the changes introduced by the last commit (-1). To remove certain changes on a hunk-by-hunk basis, see the shelve command. To update the branch to a specific revision or the latest revision and update the working tree accordingly while preserving local changes, see the update command.</p>
<p>Uncommitted changes to files that are reverted will be discarded. However, by default, any files that have been manually changed will be backed up first. (Files changed only by merge are not backed up.) Backup files have '.~#~' appended to their name, where # is a number.</p>
<p>When you provide files, you can use their current pathname or the pathname from the target revision. So you can use revert to &quot;undelete&quot; a file by name. If you name a directory, all the contents of that directory will be reverted.</p>
<p>If you have newly added files since the target revision, they will be removed. If the files to be removed have been changed, backups will be created as above. Directories containing unknown files will not be deleted.</p>
<p>The working tree contains a list of revisions that have been merged but not yet committed. These revisions will be included as additional parents of the next commit. Normally, using revert clears that list as well as reverting the files. If any files are specified, revert leaves the list of uncommitted merges alone and reverts only the files. Use \*(Aq\*(Aqbrz revert.\*(Aq\*(Aq in the tree root to revert all files but keep the recorded merges, and \*(Aq\*(Aqbrz revert --forget-merges\*(Aq\*(Aq to clear the pending merge list without reverting any files.</p>
<p>Using &quot;brz revert --forget-merges&quot;, it is possible to apply all of the changes from a branch in a single revision. To do this, perform the merge as desired. Then doing revert with the &quot;--forget-merges&quot; option will keep the content of the tree as it was, but it will clear the list of pending merges. The next commit will then contain all of the changes that are present in the other branch, but without any other parent revisions. Because this technique forgets where these changes originated, it may cause additional conflicts on later merges involving the same source and target branches.</p>
 <h3>brz revno [LOCATION]</h3>
<p>Options: <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --revision ARG, -r See &quot;help revisionspec&quot; for details. <br/> --tree Show revno of working tree. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>See also: info</p>
<p>Show current revision number.</p>
<p>This is equal to the number of revisions on this branch.</p>
 <h3>brz rm</h3>
<p>Alias for &quot;remove&quot;, see &quot;brz remove&quot;.</p> <h3>brz rmbranch</h3>
<p>Alias for &quot;remove-branch&quot;, see &quot;brz remove-branch&quot;.</p> <h3>brz root [FILENAME]</h3>
<p>Options: <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>Show the tree root directory.</p>
<p>The root is the nearest enclosing directory with a control directory.</p>
 <h3>brz send [SUBMIT_BRANCH] [PUBLIC_BRANCH]</h3>
<p>Options: <br/> --body ARG Body for the email. <br/> --format ARG Use the specified output format. <br/> --from ARG, -f Branch to generate the submission from, <br/> rather than the one containing the <br/> working directory. <br/> --help, -h Show help message. <br/> --mail-to ARG Mail the request to this address. <br/> --message ARG, -m Message string. <br/> --no-bundle Do not include a bundle in the merge <br/> directive. <br/> --no-patch Do not include a preview patch in the <br/> merge directive. <br/> --output ARG, -o Write merge directive to this file or <br/> directory; use - for stdout. <br/> --quiet, -q Only display errors and warnings. <br/> --remember Remember submit and public branch. <br/> --revision ARG, -r See &quot;help revisionspec&quot; for details. <br/> --strict Refuse to send if there are uncommitted <br/> changes in the working tree, --no-strict <br/> disables the check. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>See also: merge, pull</p>
<p>Mail or create a merge-directive for submitting changes.</p>
<p>A merge directive provides many things needed for requesting merges:</p>
<p>* A machine-readable description of the merge to perform</p>
<p>* An optional patch that is a preview of the changes requested</p>
<p>* An optional bundle of revision data, so that the changes can be applied <br/> directly from the merge directive, without retrieving data from a <br/> branch.</p>
<p>\*(Aqbrz send\*(Aq creates a compact data set that, when applied using brz merge, has the same effect as merging from the source branch.</p>
<p>By default the merge directive is self-contained and can be applied to any branch containing submit_branch in its ancestory without needing access to the source branch.</p>
<p>If --no-bundle is specified, then Breezy doesn't send the contents of the revisions, but only a structured request to merge from the public_location. In that case the public_branch is needed and it must be up-to-date and accessible to the recipient. The public_branch is always included if known, so that people can check it later.</p>
<p>The submit branch defaults to the parent of the source branch, but can be overridden. Both submit branch and public branch will be remembered in branch.conf the first time they are used for a particular branch. The source branch defaults to that containing the working directory, but can be changed using --from.</p>
<p>Both the submit branch and the public branch follow the usual behavior with respect to --remember: If there is no default location set, the first send will set it (use --no-remember to avoid setting it). After that, you can omit the location to use the default. To change the default, use --remember. The value will only be saved if the location can be accessed.</p>
<p>In order to calculate those changes, brz must analyse the submit branch. Therefore it is most efficient for the submit branch to be a local mirror. If a public location is known for the submit_branch, that location is used in the merge directive.</p>
<p>The default behaviour is to send the merge directive by mail, unless -o is given, in which case it is sent to a file.</p>
<p>Mail is sent using your preferred mail program. This should be transparent on Windows (it uses MAPI). On Unix, it requires the xdg-email utility. If the preferred client can't be found (or used), your editor will be used.</p>
<p>To use a specific mail program, set the mail_client configuration option. Supported values for specific clients are &quot;claws&quot;, &quot;evolution&quot;, &quot;kmail&quot;, &quot;mail.app&quot; (MacOS X's Mail.app), &quot;mutt&quot;, and &quot;thunderbird&quot;; generic options are &quot;default&quot;, &quot;editor&quot;, &quot;emacsclient&quot;, &quot;mapi&quot;, and &quot;xdg-email&quot;. Plugins may also add supported clients.</p>
<p>If mail is being sent, a to address is required. This can be supplied either on the commandline, by setting the submit_to configuration option in the branch itself or the child_submit_to configuration option in the submit branch.</p>
<p>The merge directives created by brz send may be applied using brz merge or brz pull by specifying a file containing a merge directive as the location.</p>
<p>brz send makes extensive use of public locations to map local locations into URLs that can be used by other people. See \*(Aqbrz help configuration\*(Aq to set them, and use \*(Aqbrz info\*(Aq to display them.</p>
 <h3>brz serve</h3>
<p>Options: <br/> --allow-writes By default the server is a readonly <br/> server. Supplying --allow-writes <br/> enables write access to the contents of <br/> the served directory and below. Note <br/> that \*(Aq\*(Aqbrz serve\*(Aq\*(Aq does not perform <br/> authentication, so unless some form of <br/> external authentication is arranged <br/> supplying this option leads to global <br/> uncontrolled write access to your file <br/> system. <br/> --client-timeout ARG Override the default idle client timeout <br/> (5min). <br/> --directory ARG, -d Serve contents of this directory. <br/> --help, -h Show help message. <br/> --inet Serve on stdin/out for use from inetd or <br/> sshd. <br/> --listen ARG Listen for connections on nominated <br/> address. <br/> --port ARG Listen for connections on nominated <br/> port. Passing 0 as the port number will <br/> result in a dynamically allocated port. <br/> The default port depends on the <br/> protocol. <br/> --protocol ARG Protocol to serve. <br/> --bzr The Bazaar smart server protocol over <br/> TCP. (default port: 4155) <br/> --git Git Smart server protocol over TCP. <br/> (default port: 9418) <br/> --git-receive-pack Git Smart server receive pack command. <br/> (inetd mode only) <br/> --git-upload-pack Git Smart server upload pack command. <br/> (inetd mode only) <br/> --quiet, -q Only display errors and warnings. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>Alias: server</p>
<p>Run the brz server.</p>
 <h3>brz server</h3>
<p>Alias for &quot;serve&quot;, see &quot;brz serve&quot;.</p> <h3>brz shelve [FILE...]</h3>
<p>Options: <br/> --all Shelve all changes. <br/> --destroy Destroy removed changes instead of <br/> shelving them. <br/> --directory ARG, -d Branch to operate on, instead of working <br/> directory. <br/> --help, -h Show help message. <br/> --list List shelved changes. <br/> --message ARG, -m Message string. <br/> --quiet, -q Only display errors and warnings. <br/> --revision ARG, -r See &quot;help revisionspec&quot; for details. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information. <br/> --writer ARG Method to use for writing diffs. <br/> --plain Plaintext diff output.</p>
<p>See also: configuration, unshelve</p>
<p>Temporarily set aside some changes from the current tree.</p>
<p>Shelve allows you to temporarily put changes you've made &quot;on the shelf&quot;, ie. out of the way, until a later time when you can bring them back from the shelf with the 'unshelve' command. The changes are stored alongside your working tree, and so they aren't propagated along with your branch nor will they survive its deletion.</p>
<p>If shelve --list is specified, previously-shelved changes are listed.</p>
<p>Shelve is intended to help separate several sets of changes that have been inappropriately mingled. If you just want to get rid of all changes and you don't need to restore them later, use revert. If you want to shelve all text changes at once, use shelve --all.</p>
<p>If filenames are specified, only the changes to those files will be shelved. Other files will be left untouched.</p>
<p>If a revision is specified, changes since that revision will be shelved.</p>
<p>You can put multiple items on the shelf, and by default, 'unshelve' will restore the most recently shelved changes.</p>
<p>For complicated changes, it is possible to edit the changes in a separate editor program to decide what the file remaining in the working copy should look like. To do this, add the configuration option</p>
<p> <br/> change_editor = PROGRAM {new_path} {old_path}</p>
<p>where {new_path} is replaced with the path of the new version of the file and {old_path} is replaced with the path of the old version of the file. The PROGRAM should save the new file with the desired contents of the file in the working tree.</p>
 <h3>brz sign-my-commits [LOCATION] [COMMITTER]</h3>
<p>Options: <br/> --dry-run Don't actually sign anything, just print <br/> the revisions that would be signed. <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>Sign all commits by a given committer.</p>
<p>If location is not specified the local tree is used. If committer is not specified the default committer is used.</p>
<p>This does not sign commits that already have signatures.</p>
 <h3>brz split TREE</h3>
<p>Options: <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>See also: join</p>
<p>Split a subdirectory of a tree into a separate tree.</p>
<p>This command will produce a target tree in a format that supports rich roots, like 'rich-root' or 'rich-root-pack'. These formats cannot be converted into earlier formats like 'dirstate-tags'.</p>
<p>The TREE argument should be a subdirectory of a working tree. That subdirectory will be converted into an independent tree, with its own branch. Commits in the top-level tree will not apply to the new subtree.</p>
 <h3>brz st</h3>
<p>Alias for &quot;status&quot;, see &quot;brz status&quot;.</p> <h3>brz stat</h3>
<p>Alias for &quot;status&quot;, see &quot;brz status&quot;.</p> <h3>brz status [FILE...]</h3>
<p>Options: <br/> --change ARG, -c Select changes introduced by the <br/> specified revision. See also &quot;help <br/> revisionspec&quot;. <br/> --help, -h Show help message. <br/> --no-classify Do not mark object type using indicator. <br/> --no-pending Don't show pending merges. <br/> --quiet, -q Only display errors and warnings. <br/> --revision ARG, -r See &quot;help revisionspec&quot; for details. <br/> --short, -S Use short status indicators. <br/> --show-ids Show internal object ids. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information. <br/> --versioned, -V Only show versioned files.</p>
<p>Aliases: st, stat</p>
<p>See also: diff, revert, status-flags</p>
<p>Display status summary.</p>
<p>This reports on versioned and unknown files, reporting them grouped by state. Possible states are:</p>
<p>added <br/> Versioned in the working copy but not in the previous revision.</p>
<p>removed <br/> Versioned in the previous revision but removed or deleted <br/> in the working copy.</p>
<p>renamed <br/> Path of this file changed from the previous revision; <br/> the text may also have changed. This includes files whose <br/> parent directory was renamed.</p>
<p>modified <br/> Text has changed since the previous revision.</p>
<p>kind changed <br/> File kind has been changed (e.g. from file to directory).</p>
<p>unknown <br/> Not versioned and not matching an ignore pattern.</p>
<p>Additionally for directories, symlinks and files with a changed executable bit, Breezy indicates their type using a trailing character: '/', '@' or '*' respectively. These decorations can be disabled using the '--no-classify' option.</p>
<p>To see ignored files use 'brz ignored'. For details on the changes to file texts, use 'brz diff'.</p>
<p>Note that --short or -S gives status flags for each item, similar to Subversion's status command. To get output similar to svn -q, use brz status -SV.</p>
<p>If no arguments are specified, the status of the entire working directory is shown. Otherwise, only the status of the specified files or directories is reported. If a directory is given, status is reported for everything inside that directory.</p>
<p>Before merges are committed, the pending merge tip revisions are shown. To see all pending merge revisions, use the -v option. To skip the display of pending merge information altogether, use the no-pending option or specify a file/directory.</p>
<p>To compare the working directory to a specific revision, pass a single revision to the revision argument.</p>
<p>To see which files have changed in a specific revision, or between two revisions, pass a revision range to the revision argument. This will produce the same results as calling 'brz diff --summarize'.</p>
 <h3>brz switch [TO_LOCATION]</h3>
<p>Options: <br/> --create-branch, -b Create the target branch from this one <br/> before switching to it. <br/> --directory ARG, -d Branch to operate on, instead of working <br/> directory. <br/> --force Switch even if local commits will be <br/> lost. <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --revision ARG, -r See &quot;help revisionspec&quot; for details. <br/> --store Store and restore uncommitted changes in <br/> the branch. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>Set the branch of a checkout and update.</p>
<p>For lightweight checkouts, this changes the branch being referenced. For heavyweight checkouts, this checks that there are no local commits versus the current bound branch, then it makes the local branch a mirror of the new location and binds to it.</p>
<p>In both cases, the working tree is updated and uncommitted changes are merged. The user can commit or revert these as they desire.</p>
<p>Pending merges need to be committed or reverted before using switch.</p>
<p>The path to the branch to switch to can be specified relative to the parent directory of the current branch. For example, if you are currently in a checkout of /path/to/branch, specifying 'newbranch' will find a branch at /path/to/newbranch.</p>
<p>Bound branches use the nickname of its master branch unless it is set locally, in which case switching will update the local nickname to be that of the master.</p>
 <h3>brz tag [TAG_NAME]</h3>
<p>Options: <br/> --delete Delete this tag rather than placing it. <br/> --directory ARG, -d Branch in which to place the tag. <br/> --force Replace existing tags. <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --revision ARG, -r See &quot;help revisionspec&quot; for details. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>See also: commit, tags</p>
<p>Create, remove or modify a tag naming a revision.</p>
<p>Tags give human-meaningful names to revisions. Commands that take a -r (--revision) option can be given -rtag:X, where X is any previously created tag.</p>
<p>Tags are stored in the branch. Tags are copied from one branch to another along when you branch, push, pull or merge.</p>
<p>It is an error to give a tag name that already exists unless you pass --force, in which case the tag is moved to point to the new revision.</p>
<p>To rename a tag (change the name but keep it on the same revsion), run \*(Aq\*(Aqbrz tag new-name -r tag:old-name\*(Aq\*(Aq and then \*(Aq\*(Aqbrz tag --delete oldname\*(Aq\*(Aq.</p>
<p>If no tag name is specified it will be determined through the 'automatic_tag_name' hook. This can e.g. be used to automatically tag upstream releases by reading configure.ac. See \*(Aq\*(Aqbrz help hooks\*(Aq\*(Aq for details.</p>
 <h3>brz tags</h3>
<p>Options: <br/> --directory ARG, -d Branch whose tags should be displayed. <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --revision ARG, -r See &quot;help revisionspec&quot; for details. <br/> --show-ids Show internal object ids. <br/> --sort ARG Sort tags by different criteria. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>See also: tag</p>
<p>List tags.</p>
<p>This command shows a table of tag names and the revisions they reference.</p>
 <h3>brz testament [BRANCH]</h3>
<p>Options: <br/> --help, -h Show help message. <br/> --long Produce long-format testament. <br/> --quiet, -q Only display errors and warnings. <br/> --revision ARG, -r See &quot;help revisionspec&quot; for details. <br/> --strict Produce a strict-format testament. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>Show testament (signing-form) of a revision.</p>
 <h3>brz unbind</h3>
<p>Options: <br/> --directory ARG, -d Branch to operate on, instead of working <br/> directory. <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>See also: bind, checkouts</p>
<p>Convert the current checkout into a regular branch.</p>
<p>After unbinding, the local branch is considered independent and subsequent commits will be local only.</p>
 <h3>brz uncommit [LOCATION]</h3>
<p>Options: <br/> --dry-run Don't actually make changes. <br/> --force Say yes to all questions. <br/> --help, -h Show help message. <br/> --keep-tags Keep tags that point to removed <br/> revisions. <br/> --local Only remove the commits from the local <br/> branch when in a checkout. <br/> --quiet, -q Only display errors and warnings. <br/> --revision ARG, -r See &quot;help revisionspec&quot; for details. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>See also: commit</p>
<p>Remove the last committed revision.</p>
<p>--verbose will print out what is being removed. --dry-run will go through all the motions, but not actually remove anything.</p>
<p>If --revision is specified, uncommit revisions to leave the branch at the specified revision. For example, &quot;brz uncommit -r 15&quot; will leave the branch at revision 15.</p>
<p>Uncommit leaves the working tree ready for a new commit. The only change it may make is to restore any pending merges that were present before the commit.</p>
 <h3>brz unshelve [SHELF_ID]</h3>
<p>Options: <br/> --action ARG The action to perform. <br/> --apply Apply changes and remove from the shelf. <br/> --delete-only Delete changes without applying them. <br/> --dry-run Show changes, but do not apply or remove <br/> them. <br/> --keep Apply changes but don't delete them. <br/> --preview Instead of unshelving the changes, show <br/> the diff that would result from <br/> unshelving. <br/> --directory ARG, -d Branch to operate on, instead of working <br/> directory. <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>See also: shelve</p>
<p>Restore shelved changes.</p>
<p>By default, the most recently shelved changes are restored. However if you specify a shelf by id those changes will be restored instead. This works best when the changes don't depend on each other.</p>
 <h3>brz up</h3>
<p>Alias for &quot;update&quot;, see &quot;brz update&quot;.</p> <h3>brz update [DIR]</h3>
<p>Options: <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --revision ARG, -r See &quot;help revisionspec&quot; for details. <br/> --show-base Show base revision text in conflicts. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>Alias: up</p>
<p>See also: pull, status-flags, working-trees</p>
<p>Update a working tree to a new revision.</p>
<p>This will perform a merge of the destination revision (the tip of the branch, or the specified revision) into the working tree, and then make that revision the basis revision for the working tree.</p>
<p>You can use this to visit an older revision, or to update a working tree that is out of date from its branch.</p>
<p>If there are any uncommitted changes in the tree, they will be carried across and remain as uncommitted changes after the update. To discard these changes, use 'brz revert'. The uncommitted changes may conflict with the changes brought in by the change in basis revision.</p>
<p>If the tree's branch is bound to a master branch, brz will also update the branch from the master.</p>
<p>You cannot update just a single file or directory, because each Breezy working tree has just a single basis revision. If you want to restore a file that has been removed locally, use 'brz revert' instead of 'brz update'. If you want to restore a file to its state in a previous revision, use 'brz revert' with a '-r' option, or use 'brz cat' to write out the old content of that file to a new location.</p>
<p>The 'dir' argument, if given, must be the location of the root of a working tree to update. By default, the working tree that contains the current working directory is used.</p>
 <h3>brz upgrade [URL]</h3>
<p>Options: <br/> --clean Remove the backup.bzr directory if <br/> successful. <br/> --dry-run Show what would be done, but don't <br/> actually do anything. <br/> --format ARG Upgrade to a specific format. See &quot;brz <br/> help formats&quot; for details. <br/> --2a Format for the bzr 2.0 series. <br/> --bzr Format for the bzr 2.0 series. <br/> --default Format for the bzr 2.0 series. <br/> --git GIT repository. <br/> --git-bare Bare GIT repository (no working tree). <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>See also: check, formats, reconcile</p>
<p>Upgrade a repository, branch or working tree to a newer format.</p>
<p>When the default format has changed after a major new release of Bazaar/Breezy, you may be informed during certain operations that you should upgrade. Upgrading to a newer format may improve performance or make new features available. It may however limit interoperability with older repositories or with older versions of Bazaar or Breezy.</p>
<p>If you wish to upgrade to a particular format rather than the current default, that can be specified using the --format option. As a consequence, you can use the upgrade command this way to &quot;downgrade&quot; to an earlier format, though some conversions are a one way process (e.g. changing from the 1.x default to the 2.x default) so downgrading is not always possible.</p>
<p>A backup.bzr.~#~ directory is created at the start of the conversion process (where # is a number). By default, this is left there on completion. If the conversion fails, delete the new .bzr directory and rename this one back in its place. Use the --clean option to ask for the backup.bzr directory to be removed on successful conversion. Alternatively, you can delete it by hand if everything looks good afterwards.</p>
<p>If the location given is a shared repository, dependent branches are also converted provided the repository converts successfully. If the conversion of a branch fails, remaining branches are still tried.</p>
<p>For more information on upgrades, see the Breezy Upgrade Guide, https://www.breezy-vcs.org/doc/en/upgrade-guide/.</p>
 <h3>brz verify-signatures [LOCATION]</h3>
<p>Options: <br/> --acceptable-keys ARG, -k Comma separated list of GPG key patterns <br/> which are acceptable for verification. <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --revision ARG, -r See &quot;help revisionspec&quot; for details. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>Verify all commit signatures.</p>
<p>Verifies that all commits in the branch are signed by known GnuPG keys.</p>
 <h3>brz version</h3>
<p>Options: <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --short Print just the version number. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>Show version of brz.</p>
 <h3>brz version-info [LOCATION]</h3>
<p>Options: <br/> --all Include all possible information. <br/> --check-clean Check if tree is clean. <br/> --format ARG Select the output format. <br/> --custom Version info in Custom template-based <br/> format. <br/> --python Version info in Python format. <br/> --rio Version info in RIO (simple text) format <br/> (default). <br/> --yaml Version info in YAML format. <br/> --help, -h Show help message. <br/> --include-file-revisions Include the last revision for each file. <br/> --include-history Include the revision-history. <br/> --quiet, -q Only display errors and warnings. <br/> --revision ARG, -r See &quot;help revisionspec&quot; for details. <br/> --template ARG Template for the output. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>Show version information about this tree.</p>
<p>You can use this command to add information about version into source code of an application. The output can be in one of the supported formats or in a custom format based on a template.</p>
<p>For example:</p>
<p> <br/> brz version-info --custom \ <br/> --template=&quot;#define VERSION_INFO \&quot;Project 1.2.3 (r{revno})\&quot;\n&quot;</p>
<p>will produce a C header file with formatted string containing the current revision number. Other supported variables in templates are:</p>
<p> <br/> * {date} - date of the last revision <br/> * {build_date} - current date <br/> * {revno} - revision number <br/> * {revision_id} - revision id <br/> * {branch_nick} - branch nickname <br/> * {clean} - 0 if the source tree contains uncommitted changes, <br/> otherwise 1</p>
 <h3>brz view [FILE...]</h3>
<p>Options: <br/> --all Apply list or delete action to all <br/> views. <br/> --delete Delete the view. <br/> --help, -h Show help message. <br/> --name ARG Name of the view to define, list or <br/> delete. <br/> --quiet, -q Only display errors and warnings. <br/> --switch ARG Name of the view to switch to. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>Manage filtered views.</p>
<p>Views provide a mask over the tree so that users can focus on a subset of a tree when doing their work. After creating a view, commands that support a list of files - status, diff, commit, etc - effectively have that list of files implicitly given each time. An explicit list of files can still be given but those files must be within the current view.</p>
<p>In most cases, a view has a short life-span: it is created to make a selected change and is deleted once that change is committed. At other times, you may wish to create one or more named views and switch between them.</p>
<p>To disable the current view without deleting it, you can switch to the pseudo view called \*(Aq\*(Aqoff\*(Aq\*(Aq. This can be useful when you need to see the whole tree for an operation or two (e.g. merge) but want to switch back to your view after that.</p>
<p>Examples: <br/> To define the current view:</p>
<p> <br/> brz view file1 dir1 ...</p>
<p> <br/> To list the current view:</p>
<p> <br/> brz view</p>
<p> <br/> To delete the current view:</p>
<p> <br/> brz view --delete</p>
<p> <br/> To disable the current view without deleting it:</p>
<p> <br/> brz view --switch off</p>
<p> <br/> To define a named view and switch to it:</p>
<p> <br/> brz view --name view-name file1 dir1 ...</p>
<p> <br/> To list a named view:</p>
<p> <br/> brz view --name view-name</p>
<p> <br/> To delete a named view:</p>
<p> <br/> brz view --name view-name --delete</p>
<p> <br/> To switch to a named view:</p>
<p> <br/> brz view --switch view-name</p>
<p> <br/> To list all views defined:</p>
<p> <br/> brz view --all</p>
<p> <br/> To delete all views:</p>
<p> <br/> brz view --delete --all</p>
 <h3>brz whoami [NAME]</h3>
<p>Options: <br/> --branch Set identity for the current branch <br/> instead of globally. <br/> --directory ARG, -d Branch to operate on, instead of working <br/> directory. <br/> --email Display email address only. <br/> --help, -h Show help message. <br/> --quiet, -q Only display errors and warnings. <br/> --usage Show usage message and options. <br/> --verbose, -v Display more information.</p>
<p>Show or set brz user id.</p>
<p>Examples: <br/> Show the email of the current user:</p>
<p> <br/> brz whoami --email</p>
<p> <br/> Set the current user:</p>
<p> <br/> brz whoami &quot;Frank Chu &lt;fchu@example.com&gt;&quot;</p>
 <h2>ENVIRONMENT</h2>
<dl> 
<dt><i>BRZPATH</i></dt> 
<dd>Path where brz is to look for shell plugin external commands.</dd> 
<dt><i>BRZ_EMAIL</i></dt> 
<dd>E-Mail address of the user. Overrides EMAIL.</dd> 
<dt><i>EMAIL</i></dt> 
<dd>E-Mail address of the user.</dd> 
<dt><i>BRZ_EDITOR</i></dt> 
<dd>Editor for editing commit messages. Overrides EDITOR.</dd> 
<dt><i>EDITOR</i></dt> 
<dd>Editor for editing commit messages.</dd> 
<dt><i>BRZ_PLUGIN_PATH</i></dt> 
<dd>Paths where brz should look for plugins.</dd> 
<dt><i>BRZ_DISABLE_PLUGINS</i></dt> 
<dd>Plugins that brz should not load.</dd> 
<dt><i>BRZ_PLUGINS_AT</i></dt> 
<dd>Plugins to load from a directory not in BRZ_PLUGIN_PATH.</dd> 
<dt><i>BRZ_HOME</i></dt> 
<dd>Directory holding breezy config dir. Overrides HOME.</dd> 
<dt><i>BRZ_HOME (Win32)</i></dt> 
<dd>Directory holding breezy config dir. Overrides APPDATA and HOME.</dd> 
<dt><i>BZR_REMOTE_PATH</i></dt> 
<dd>Full name of remote 'brz' command (for brz+ssh:// URLs).</dd> 
<dt><i>BRZ_SSH</i></dt> 
<dd>Path to SSH client, or one of paramiko, openssh, sshcorp, plink or lsh.</dd> 
<dt><i>BRZ_LOG</i></dt> 
<dd>Location of brz.log (use '/dev/null' to suppress log).</dd> 
<dt><i>BRZ_LOG (Win32)</i></dt> 
<dd>Location of brz.log (use 'NUL' to suppress log).</dd> 
<dt><i>BRZ_COLUMNS</i></dt> 
<dd>Override implicit terminal width.</dd> 
<dt><i>BRZ_CONCURRENCY</i></dt> 
<dd>Number of processes that can be run concurrently (selftest)</dd> 
<dt><i>BRZ_PROGRESS_BAR</i></dt> 
<dd>Override the progress display. Values are 'none' or 'text'.</dd> 
<dt><i>BRZ_PDB</i></dt> 
<dd>Control whether to launch a debugger on error.</dd> 
<dt><i>BRZ_SIGQUIT_PDB</i></dt> 
<dd>Control whether SIGQUIT behaves normally or invokes a breakin debugger.</dd> 
<dt><i>BRZ_TEXTUI_INPUT</i></dt> 
<dd>Force console input mode for prompts to line-based (instead of char-based).</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>~/.config/breezy/breezy.conf</i></dt> 
<dd>Contains the user's default configuration. The section <b>[DEFAULT]</b> is used to define general configuration that will be applied everywhere. The section <b>[ALIASES]</b> can be used to create command aliases for commonly used options. <p>A typical config file might look something like:</p> <p>[DEFAULT] <br/> email=John Doe &lt;jdoe@isp.com&gt; <br/> [ALIASES] <br/> commit = commit --strict <br/> log10 = log --short -r -10..-1</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="https://www.breezy-vcs.org/"><b>https://www.breezy-vcs.org/</b></a></p>

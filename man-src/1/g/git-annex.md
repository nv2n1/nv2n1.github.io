---

title: "git-annex(1)"
name: "git-annex"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex/"
description: "git-annex – manage files with git, without checking their contents in"
---

<p>git-annex – manage files with git, without checking their contents in</p> <h2>SYNOPSIS</h2>
<pre><code>git annex command [params ...]</code></pre><h2>DESCRIPTION</h2>
<p>git-annex allows managing files with git, without checking the file contents into git. While that may seem paradoxical, it is useful when dealing with files larger than git can currently easily handle, whether due to limitations in memory, checksumming time, or disk space.</p>
<p>Even without file content tracking, being able to manage files with git, move files around and delete files with versioned directory trees, and use branches and distributed clones, are all very handy reasons to use git. And annexed files can co-exist in the same git repository with regularly versioned files, which is convenient for maintaining documents, Makefiles, etc that are associated with annexed files but that benefit from full revision control.</p>
<p>When a file is annexed, its content is moved into a key-value store, and a symlink is made that points to the content. These symlinks are checked into git and versioned like regular files. You can move them around, delete them, and so on. Pushing to another git repository will make git-annex there aware of the annexed file, and it can be used to retrieve its content from the key-value store.</p> <h2>EXAMPLES</h2><p> # git annex get video/hackity_hack_and_kaxxt.mov <br/> get video/hackity_hack_and_kaxxt.mov (not available) <br/> I was unable to access these remotes: server <br/> Try making some of these repositories available: <br/> 5863d8c0-d9a9-11df-adb2-af51e6559a49 -- my home file server <br/> 58d84e8a-d9ae-11df-a1aa-ab9aa8c00826 -- portable USB drive <br/> ca20064c-dbb5-11df-b2fe-002170d25c55 -- backup SATA drive <br/> failed <br/> # sudo mount /media/usb <br/> # git remote add usbdrive /media/usb <br/> # git annex get video/hackity_hack_and_kaxxt.mov <br/> get video/hackity_hack_and_kaxxt.mov (from usbdrive...) ok</p>
<p> <br/> # git annex add iso <br/> add iso/Debian_5.0.iso ok</p>
<p> <br/> # git annex drop iso/Debian_4.0.iso <br/> drop iso/Debian_4.0.iso ok</p>
<p> <br/> # git annex move iso --to=usbdrive <br/> move iso/Debian_5.0.iso (moving to usbdrive...) ok</p> <h2>COMMONLY USED COMMANDS</h2>
<dl> 
<dt><b>help</b></dt> 
 
 
<dd>Display built-in help.</dd> 
 
<dd>For help on a specific command, use <b>git annex help command</b></dd> 
<dt><b>add [path ...]</b></dt> 
<dd>Adds files to the annex.</dd> 
 
<dd>See git-annex-add(1) for details.</dd> 
<dt><b>get [path ...]</b></dt> 
<dd>Makes the content of annexed files available in this repository.</dd> 
 
<dd>See git-annex-get(1) for details.</dd> 
<dt><b>drop [path ...]</b></dt> 
<dd>Drops the content of annexed files from this repository.</dd> 
 
<dd>See git-annex-drop(1) for details.</dd> 
<dt><b>move [path ...] [--from=remote|--to=remote]</b></dt> 
<dd>Moves the content of files from or to another remote.</dd> 
 
<dd>See git-annex-move(1) for details.</dd> 
<dt><b>copy [path ...] [--from=remote|--to=remote]</b></dt> 
<dd>Copies the content of files from or to another remote.</dd> 
 
<dd>See git-annex-copy(1) for details.</dd> 
<dt><b>status [path ...]</b></dt> 
<dd>Show the working tree status. (deprecated)</dd> 
 
<dd>See git-annex-status(1) for details.</dd> 
<dt><b>unlock [path ...]</b></dt> 
<dd>Unlock annexed files for modification.</dd> 
 
<dd>See git-annex-unlock(1) for details.</dd> 
<dt><b>edit [path ...]</b></dt> 
<dd>This is an alias for the unlock command. May be easier to remember, if you think of this as allowing you to edit an annexed file.</dd> 
<dt><b>lock [path ...]</b></dt> 
<dd>Use this to undo an unlock command if you don't want to modify the files, or have made modifications you want to discard.</dd> 
 
<dd>See git-annex-lock(1) for details.</dd> 
<dt><b>pull [remote ...]</b></dt> 
<dd>Pull content from remotes.</dd> 
 
<dd>See git-annex-pull(1) for details.</dd> 
<dt><b>push [remote ...]</b></dt> 
<dd>Push content to remotes.</dd> 
 
<dd>See git-annex-push(1) for details.</dd> 
<dt><b>sync [remote ...]</b></dt> 
<dd>Synchronize local repository with remotes.</dd> 
 
<dd>See git-annex-sync(1) for details.</dd> 
<dt><b>assist [remote ...]</b></dt> 
<dd>Add files and sync changes with remotes.</dd> 
 
<dd>See git-annex-assist(1) for details.</dd> 
<dt><b>satisfy [remote ...]</b></dt> 
<dd>Satisfy preferred content settings by transferring and dropping content.</dd> 
 
<dd>See git-annex-satisfy(1) for details.</dd> 
<dt><b>mirror [path ...] [--to=remote|--from=remote]</b></dt> 
<dd>Mirror content of files to/from another repository.</dd> 
 
<dd>See git-annex-mirror(1) for details.</dd> 
<dt><b>addurl [url ...]</b></dt> 
<dd>Downloads each url to its own file, which is added to the annex.</dd> 
 
<dd>See git-annex-addurl(1) for details.</dd> 
<dt><b>rmurl file url</b></dt> 
<dd>Record that the file is no longer available at the url.</dd> 
 
<dd>See git-annex-rmurl(1) for details.</dd> 
<dt><b>import --from remote branch[:subdir] | [path ...]</b></dt> 
<dd>Add a tree of files to the repository.</dd> 
 
<dd>See git-annex-import(1) for details.</dd> 
<dt><b>importfeed [url ...]</b></dt> 
<dd>Imports the contents of podcast feeds into the annex.</dd> 
 
<dd>See git-annex-importfeed(1) for details.</dd> 
<dt><b>export treeish --to remote</b></dt> 
<dd>Export content to a remote.</dd> 
 
<dd>See git-annex-export(1) for details.</dd> 
<dt><b>undo [filename|directory] ...</b></dt> 
<dd>Undo last change to a file or directory.</dd> 
 
<dd>See git-annex-undo(1) for details.</dd> 
<dt><b>addcomputed</b></dt> 
<dd>Adds computed files to the repository.</dd> 
 
<dd>See git-annex-addcomputed(1) for details.</dd> 
<dt><b>recompute</b></dt> 
<dd>Recomputes computed files.</dd> 
 
<dd>See git-annex-recompute(1) for details.</dd> 
<dt><b>findcomputed</b></dt> 
<dd>Lists computed files.</dd> 
 
<dd>See git-annex-findcomputed(1) for details.</dd> 
<dt><b>multicast</b></dt> 
<dd>Multicast file distribution.</dd> 
 
<dd>See git-annex-multicast(1) for details.</dd> 
<dt><b>watch</b></dt> 
<dd>Daemon to watch for changes and autocommit.</dd> 
 
<dd>See git-annex-watch(1) for details.</dd> 
<dt><b>assistant</b></dt> 
<dd>Daemon to automatically sync changes.</dd> 
 
<dd>See git-annex-assistant(1) for details.</dd> 
<dt><b>webapp</b></dt> 
<dd>Opens a web app, that allows easy setup of a git-annex repository, and control of the git-annex assistant. If the assistant is not already running, it will be started.</dd> 
 
<dd>See git-annex-webapp(1) for details.</dd> 
<dt><b>p2phttp</b></dt> 
<dd>Allows a git-annex repository to be accessed over HTTP using git-annex p2p protocol.</dd> 
 
<dd>See git-annex-p2phttp(1) for details.</dd> 
<dt><b>remotedaemon</b></dt> 
<dd>Persistant communication with remotes.</dd> 
 
<dd>See git-annex-remotedaemon(1) for details.</dd>
</dl> <h2>REPOSITORY SETUP COMMANDS</h2>
<dl> 
<dt><b>init [description]</b></dt> 
 
 
<dd>Until a repository (or one of its remotes) has been initialized, git-annex will refuse to operate on it, to avoid accidentally using it in a repository that was not intended to have an annex.</dd> 
 
<dd>See git-annex-init(1) for details.</dd> 
<dt><b>describe repository description</b></dt> 
<dd>Changes the description of a repository.</dd> 
 
<dd>See git-annex-describe(1) for details.</dd> 
<dt><b>initremote name type=value [param=value ...]</b></dt> 
<dd>Creates a new special remote, and adds it to <b>.git/config</b>.</dd> 
 
<dd>See git-annex-initremote(1) for details.</dd> 
<dt><b>enableremote name [param=value ...]</b></dt> 
<dd>Enables use of an existing special remote in the current repository.</dd> 
 
<dd>See git-annex-enableremote(1) for details.</dd> 
<dt><b>configremote name [param=value ...]</b></dt> 
<dd>Changes configuration of an existing special remote.</dd> 
 
<dd>See git-annex-configremote(1) for details.</dd> 
<dt><b>renameremote</b></dt> 
<dd>Renames a special remote.</dd> 
 
<dd>See git-annex-renameremote(1) for details.</dd> 
<dt><b>enable-tor</b></dt> 
<dd>Sets up tor hidden service.</dd> 
 
<dd>See git-annex-enable-tor(1) for details.</dd> 
<dt><b>numcopies [N]</b></dt> 
<dd>Configure desired number of copies.</dd> 
 
<dd>See git-annex-numcopies(1) for details.</dd> 
<dt><b>mincopies [N]</b></dt> 
<dd>Configure minimum number of copies.</dd> 
 
<dd>See git-annex-mincopies(1) for details.</dd> 
<dt><b>trust [repository ...]</b></dt> 
<dd>Records that a repository is trusted to not unexpectedly lose content. Use with care.</dd> 
 
<dd>See git-annex-trust(1) for details.</dd> 
<dt><b>untrust [repository ...]</b></dt> 
<dd>Records that a repository is not trusted and could lose content at any time.</dd> 
 
<dd>See git-annex-untrust(1) for details.</dd> 
<dt><b>semitrust [repository ...]</b></dt> 
<dd>Returns a repository to the default semi trusted state.</dd> 
 
<dd>See git-annex-semitrust(1) for details.</dd> 
<dt><b>group repository groupname</b></dt> 
<dd>Add a repository to a group.</dd> 
 
<dd>See git-annex-group(1) for details.</dd> 
<dt><b>ungroup repository groupname</b></dt> 
<dd>Removes a repository from a group.</dd> 
 
<dd>See git-annex-ungroup(1) for details.</dd> 
<dt><b>wanted repository [expression]</b></dt> 
<dd>Get or set preferred content expression.</dd> 
 
<dd>See git-annex-wanted(1) for details.</dd> 
<dt><b>groupwanted groupname [expression]</b></dt> 
<dd>Get or set groupwanted expression.</dd> 
 
<dd>See git-annex-groupwanted(1) for details.</dd> 
<dt><b>required repository [expression]</b></dt> 
<dd>Get or set required content expression.</dd> 
 
<dd>See git-annex-required(1) for details.</dd> 
<dt><b>maxsize repository [size]</b></dt> 
<dd>Get or set maximum size of repository.</dd> 
<dt><b>initcluster</b></dt> 
<dd>Initializes a new cluster.</dd> 
 
<dd>See git-annex-initcluster(1) for details.</dd> 
<dt><b>updatecluster</b></dt> 
<dd>Update records of cluster nodes.</dd> 
 
<dd>See git-annex-updatecluster(1) for details.</dd> 
<dt><b>extendcluster</b></dt> 
<dd>Adds an additional gateway to a cluster.</dd> 
 
<dd>See git-annex-extendcluster(1) for details.</dd> 
<dt><b>updateproxy</b></dt> 
<dd>Update records with proxy configuration.</dd> 
 
<dd>See git-annex-updateproxy(1) for details.</dd> 
<dt><b>schedule repository [expression]</b></dt> 
<dd>Get or set scheduled jobs.</dd> 
 
<dd>See git-annex-schedule(1) for details.</dd> 
<dt><b>config</b></dt> 
<dd>Get and set other configuration stored in git-annex branch.</dd> 
 
<dd>See git-annex-config(1) for details.</dd> 
<dt><b>vicfg</b></dt> 
<dd>Opens EDITOR on a temp file containing most of the above configuration settings, as well as a few others, and when it exits, stores any changes made back to the git-annex branch.</dd> 
 
<dd>See git-annex-vicfg(1) for details.</dd> 
<dt><b>adjust</b></dt> 
<dd>Switches a repository to use an adjusted branch, which can automatically unlock all files, etc.</dd> 
 
<dd>See git-annex-adjust(1) for details.</dd> 
<dt><b>direct</b></dt> 
<dd>Switches a repository to use direct mode. (deprecated)</dd> 
 
<dd>See git-annex-direct(1) for details.</dd> 
<dt><b>indirect</b></dt> 
<dd>Switches a repository to use indirect mode. (deprecated)</dd> 
 
<dd>See git-annex-indirect(1) for details.</dd>
</dl> <h2>REPOSITORY MAINTENANCE COMMANDS</h2>
<dl> 
<dt><b>fsck [path ...]</b></dt> 
 
 
<dd>Checks the annex consistency, and warns about or fixes any problems found. This is a good complement to <b>git fsck</b>.</dd> 
 
<dd>See git-annex-fsck(1) for details.</dd> 
<dt><b>expire [repository:]time ...</b></dt> 
<dd>Expires repositories that have not recently performed an activity (such as a fsck).</dd> 
 
<dd>See git-annex-expire(1) for details.</dd> 
<dt><b>unused</b></dt> 
<dd>Checks the annex for data that does not correspond to any files present in any tag or branch, and prints a numbered list of the data.</dd> 
 
<dd>See git-annex-unused(1) for details.</dd> 
<dt><b>dropunused [number|range ...]</b></dt> 
<dd>Drops the data corresponding to the numbers, as listed by the last <b>git annex unused</b></dd> 
 
<dd>See git-annex-dropunused(1) for details.</dd> 
<dt><b>addunused [number|range ...]</b></dt> 
<dd>Adds back files for the content corresponding to the numbers or ranges, as listed by the last <b>git annex unused</b>.</dd> 
 
<dd>See git-annex-addunused(1) for details.</dd> 
<dt><b>fix [path ...]</b></dt> 
<dd>Fixes up symlinks that have become broken to again point to annexed content.</dd> 
 
<dd>See git-annex-fix(1) for details.</dd> 
<dt><b>merge</b></dt> 
<dd>Automatically merge changes from remotes.</dd> 
 
<dd>See git-annex-merge(1) for details.</dd> 
<dt><b>upgrade</b></dt> 
<dd>Upgrades the repository.</dd> 
 
<dd>See git-annex-upgrade(1) for details.</dd> 
<dt><b>dead [repository ...] [--key key]</b></dt> 
<dd>Indicates that a repository or a single key has been irretrievably lost.</dd> 
 
<dd>See git-annex-dead(1) for details.</dd> 
<dt><b>forget</b></dt> 
<dd>Causes the git-annex branch to be rewritten, throwing away historical data about past locations of files.</dd> 
 
<dd>See git-annex-forget(1) for details.</dd> 
<dt><b>filter-branch</b></dt> 
<dd>Produces a filtered version of the git-annex branch.</dd> 
 
<dd>See git-annex-filter-branch(1) for details.</dd> 
<dt><b>repair</b></dt> 
<dd>This can repair many of the problems with git repositories that <b>git fsck</b> detects, but does not itself fix. It's useful if a repository has become badly damaged. One way this can happen is if a repository used by git-annex is on a removable drive that gets unplugged at the wrong time.</dd> 
 
<dd>See git-annex-repair(1) for details.</dd> 
<dt><b>p2p</b></dt> 
<dd>Configure peer-2-Peer links between repositories.</dd> 
 
<dd>See git-annex-p2p(1) for details.</dd>
</dl> <h2>QUERY COMMANDS</h2>
<dl> 
<dt><b>find [path ...]</b></dt> 
 
 
<dd>Outputs a list of annexed files in the specified path. With no path, finds files in the current directory and its subdirectories.</dd> 
 
<dd>See git-annex-find(1) for details.</dd> 
<dt><b>whereis [path ...]</b></dt> 
<dd>Displays information about where the contents of files are located.</dd> 
 
<dd>See git-annex-whereis(1) for details.</dd> 
<dt><b>list [path ...]</b></dt> 
<dd>Displays a table of remotes that contain the contents of the specified files. This is similar to whereis but a more compact display.</dd> 
 
<dd>See git-annex-list(1) for details.</dd> 
<dt><b>whereused</b></dt> 
<dd>Finds what files use or used a key.</dd> 
<dt><b>log [path ...]</b></dt> 
<dd>Displays the location log for the specified file or files, showing each repository they were added to (&quot;+&quot;) and removed from (&quot;-&quot;).</dd> 
 
<dd>See git-annex-log(1) for details.</dd> 
<dt><b>oldkeys [path ...]</b></dt> 
<dd>List keys used for old versions of files.</dd> 
 
<dd>See git-annex-oldkeys(1) for details.</dd> 
<dt><b>info [directory|file|remote|uuid ...]</b></dt> 
<dd>Displays statistics and other information for the specified item, which can be a directory, or a file, or a remote, or the uuid of a repository.</dd> 
 
<dd>When no item is specified, displays statistics and information for the repository as a whole.</dd> 
 
<dd>See git-annex-info(1) for details.</dd> 
<dt><b>version</b></dt> 
<dd>Shows the version of git-annex, as well as repository version information.</dd> 
 
<dd>See git-annex-version(1) for details.</dd> 
<dt><b>map</b></dt> 
<dd>Generate map of repositories.</dd> 
 
<dd>See git-annex-map(1) for details.</dd> 
<dt><b>inprogress</b></dt> 
<dd>Access files while they're being downloaded.</dd> 
 
<dd>See git-annex-inprogress(1) for details.</dd> 
<dt><b>findkeys</b></dt> 
<dd>Similar to <b>git-annex find</b>, but operating on keys.</dd> 
 
<dd>See git-annex-findkeys(1) for details.</dd>
</dl> <h2>METADATA COMMANDS</h2>
<dl> 
<dt><b>metadata [path ...]</b></dt> 
 
 
<dd>The content of an annexed file can have any number of metadata fields attached to it to describe it. Each metadata field can in turn have any number of values.</dd> 
 
<dd>This command can be used to set metadata, or show the currently set metadata.</dd> 
 
<dd>See git-annex-metadata(1) for details.</dd> 
<dt><b>view [tag ...] [field=value ...] [field=glob ...] [?tag ...] [field?=glob] [!tag ...] [field!=value ...]</b></dt> 
<dd>Uses metadata to build a view branch of the files in the current branch, and checks out the view branch. Only files in the current branch whose metadata matches all the specified field values and tags will be shown in the view.</dd> 
 
<dd>See git-annex-view(1) for details.</dd> 
<dt><b>vpop [N]</b></dt> 
<dd>Switches from the currently active view back to the previous view. Or, from the first view back to original branch.</dd> 
 
<dd>See git-annex-vpop(1) for details.</dd> 
<dt><b>vfilter [tag ...] [field=value ...] [!tag ...] [field!=value ...]</b></dt> 
<dd>Filters the current view to only the files that have the specified field values and tags.</dd> 
 
<dd>See git-annex-vfilter(1) for details.</dd> 
<dt><b>vadd [field=glob ...] [field=value ...] [tag ...]</b></dt> 
<dd>Changes the current view, adding an additional level of directories to categorize the files.</dd> 
 
<dd>See git-annex-vfilter(1) for details.</dd> 
<dt><b>vcycle</b></dt> 
<dd>When a view involves nested subdirectories, this cycles the order.</dd> 
 
<dd>See git-annex-vcycle(1) for details.</dd>
</dl> <h2>UTILITY COMMANDS</h2>
<dl> 
<dt><b>migrate [path ...]</b></dt> 
 
 
<dd>Changes the specified annexed files to use a different key-value backend.</dd> 
 
<dd>See git-annex-migrate(1) for details.</dd> 
<dt><b>reinject src dest</b></dt> 
<dd>Moves the src file into the annex as the content of the dest file. This can be useful if you have obtained the content of a file from elsewhere and want to put it in the local annex.</dd> 
 
<dd>See git-annex-reinject(1) for details.</dd> 
<dt><b>unannex [path ...]</b></dt> 
<dd>Use this to undo an accidental <b>git annex add</b> command. It puts the file back how it was before the add.</dd> 
 
<dd>See git-annex-unannex(1) for details.</dd> 
<dt><b>uninit</b></dt> 
<dd>De-initialize git-annex and clean out repository.</dd> 
 
<dd>See git-annex-uninit(1) for details.</dd> 
<dt><b>reinit uuid|description</b></dt> 
<dd>Initialize repository, reusing old UUID.</dd> 
 
<dd>See git-annex-reinit(1) for details.</dd>
</dl> <h2>PLUMBING COMMANDS</h2>
<dl> 
<dt><b>pre-commit [path ...]</b></dt> 
 
 
<dd>This is meant to be called from git's pre-commit hook. <b>git annex init</b> automatically creates a pre-commit hook using this.</dd> 
 
<dd>See git-annex-pre-commit(1) for details.</dd> 
<dt><b>post-receive</b></dt> 
<dd>This is meant to be called from git's post-receive hook. <b>git annex init</b> automatically creates a post-receive hook using this.</dd> 
 
<dd>See git-annex-post-receive(1) for details.</dd> 
<dt><b>lookupkey [file ...]</b></dt> 
<dd>Looks up key used for file.</dd> 
 
<dd>See git-annex-lookupkey(1) for details.</dd> 
<dt><b>calckey [file ...]</b></dt> 
<dd>Calculates the key that would be used to refer to a file.</dd> 
 
<dd>See git-annex-calckey(1) for details.</dd> 
<dt><b>contentlocation [key ..]</b></dt> 
<dd>Looks up location of annexed content for a key.</dd> 
 
<dd>See git-annex-contentlocation(1) for details.</dd> 
<dt><b>examinekey [key ...]</b></dt> 
<dd>Print information that can be determined purely by looking at the key.</dd> 
 
<dd>See git-annex-examinekey(1) for details.</dd> 
<dt><b>matchexpression</b></dt> 
<dd>Checks if a preferred content expression matches provided data.</dd> 
 
<dd>See git-annex-matchexpression(1) for details.</dd> 
<dt><b>fromkey [key file]</b></dt> 
<dd>Manually set up a file in the git repository to link to a specified key.</dd> 
 
<dd>See git-annex-fromkey(1) for details.</dd> 
<dt><b>registerurl [key url]</b></dt> 
<dd>Registers an url for a key.</dd> 
 
<dd>See git-annex-registerurl(1) for details.</dd> 
<dt><b>unregisterurl [key url]</b></dt> 
<dd>Unregisters an url for a key.</dd> 
 
<dd>See git-annex-unregisterurl(1) for details.</dd> 
<dt><b>reregisterurl [key url]</b></dt> 
<dd>Updates url registration information.</dd> 
 
<dd>See git-annex-reregisterurl(1) for details.</dd> 
<dt><b>setkey key file</b></dt> 
<dd>Moves a file into the annex as the content of a key.</dd> 
 
<dd>See git-annex-setkey(1) for details.</dd> 
<dt><b>dropkey [key ...]</b></dt> 
<dd>Drops annexed content for specified keys.</dd> 
 
<dd>See git-annex-dropkey(1) for details.</dd> 
<dt><b>transferkey key [--from=remote|--to=remote]</b></dt> 
<dd>Transfers a key from or to a remote.</dd> 
 
<dd>See git-annex-transferkey(1) for details.</dd> 
<dt><b>transferrer</b></dt> 
<dd>Used internally by git-annex to transfer content.</dd> 
 
<dd>See git-annex-transferrer(1) for details.</dd> 
<dt><b>transferkeys</b></dt> 
<dd>Used internally by old versions of the assistant.</dd> 
 
<dd>See git-annex-transferkey(1) for details.</dd> 
<dt><b>setpresentkey key uuid [1|0]</b></dt> 
<dd>This plumbing-level command changes git-annex's records about whether the specified key's content is present in a remote with the specified uuid.</dd> 
 
<dd>See git-annex-setpresentkey(1) for details.</dd> 
<dt><b>readpresentkey key uuid</b></dt> 
<dd>Read records of where key is present.</dd> 
 
<dd>See git-annex-readpresentkey(1) for details.</dd> 
<dt><b>checkpresentkey key remote</b></dt> 
<dd>Check if key is present in remote.</dd> 
 
<dd>See git-annex-checkpresentkey(1) for details.</dd> 
<dt><b>rekey [file key ...]</b></dt> 
<dd>Change keys used for files.</dd> 
 
<dd>See git-annex-rekey(1) for details.</dd> 
<dt><b>resolvemerge</b></dt> 
<dd>Resolves a conflicted merge, by adding both conflicting versions of the file to the tree, using variants of their filename. This is done automatically when using <b>git annex sync</b> or <b>git-annex pull</b> or <b>git annex merge</b>.</dd> 
 
<dd>See git-annex-resolvemerge(1) for details.</dd> 
<dt><b>diffdriver</b></dt> 
<dd>This can be used to make <b>git diff</b> diff the content of annexed files.</dd> 
 
<dd>See git-annex-diffdriver(1) for details.</dd> 
<dt><b>smudge</b></dt> 
<dd>This command lets git-annex be used as a git filter driver, allowing annexed files in the git repository to be unlocked regular files instead of symlinks.</dd> 
 
<dd>See git-annex-smudge(1) for details.</dd> 
<dt><b>filter-process</b></dt> 
<dd>An alternative implementation of a git filter driver, that is faster in some situations and slower in others than <b>git-annex smudge</b>.</dd> 
 
<dd>See git-annex-filter-process(1) for details.</dd> 
<dt><b>restage</b></dt> 
<dd>Restages unlocked files in the git index.</dd> 
 
<dd>See git-annex-restage(1) for details.</dd> 
<dt><b>findref [ref]</b></dt> 
<dd>Lists files in a git ref. (deprecated)</dd> 
 
<dd>See git-annex-findref(1) for details.</dd> 
<dt><b>proxy -- git cmd [options]</b></dt> 
<dd>Bypass direct mode guard. (deprecated)</dd> 
 
<dd>See git-annex-proxy(1) for details.</dd>
</dl> <h2>TESTING COMMANDS</h2>
<dl> 
<dt><b>test</b></dt> 
 
 
<dd>This runs git-annex's built-in test suite.</dd> 
 
<dd>See git-annex-test(1) for details.</dd> 
<dt><b>testremote remote</b></dt> 
<dd>This tests a remote by generating some random objects and sending them to the remote, then redownloading them, removing them from the remote, etc.</dd> 
 
<dd>It's safe to run in an existing repository (the repository contents are not altered), although it may perform expensive data transfers.</dd> 
 
<dd>See git-annex-testremote(1) for details.</dd> 
<dt><b>sim</b></dt> 
<dd>This simulates a network of git-annex repositories. It can be used to test a configuration before using it in the real world.</dd> 
 
<dd>See git-annex-sim(1) for details.</dd> 
<dt><b>fuzztest</b></dt> 
<dd>Generates random changes to files in the current repository, for use in testing the assistant.</dd> 
 
<dd>See git-annex-fuzztest(1) for details.</dd> 
<dt><b>benchmark</b></dt> 
<dd>This runs git-annex's built-in benchmarks, if it was built with benchmarking support.</dd> 
 
<dd>See git-annex-benchmark(1) for details.</dd>
</dl> <h2>ADDON COMMANDS</h2>
<p>In addition to all the commands listed above, more commands can be added to git-annex by dropping commands named like &quot;git-annex-foo&quot; into a directory in the PATH.</p> <h2>CONFIGURATION</h2>
<p>Like other git commands, git-annex is configured via <b>.git/config</b>. These settings, as well as relevant git config settings, are the ones git-annex uses.</p>
<p>(Some of these settings can also be set, across all clones of the repository, using git-annex-config. See its man page for a list.)</p>
<dl> 
<dt><b>annex.uuid</b></dt> 
<dd>A unique UUID for this repository (automatically set).</dd> 
<dt><b>annex.backend</b></dt> 
<dd>Name of the default key-value backend to use when adding new files to the repository. See git-annex-backends(1) for information about available backends.</dd> 
 
<dd>This is overridden by annex annex.backend configuration in the .gitattributes files, and by the --backend option.</dd> 
 
<dd>(This used to be named <b>annex.backends</b>, and that will still be used if set.)</dd> 
<dt><b>annex.securehashesonly</b></dt> 
<dd>Set to true to indicate that the repository should only use cryptographically secure hashes (SHA2, SHA3) and not insecure hashes (MD5, SHA1) for content.</dd> 
 
<dd>When this is set, the contents of files using cryptographically insecure hashes will not be allowed to be added to the repository.</dd> 
 
<dd>Also, <b>git-annex fsck</b> will complain about any files present in the repository that use insecure hashes. And, <b>git-annex import --no-content</b> will refuse to import files from special remotes using insecure hashes.</dd> 
 
<dd>To configure the behavior in new clones of the repository, this can be set using git-annex-config.</dd> 
<dt><b>annex.maxextensionlength</b></dt> 
<dd>Maximum length, in bytes, of what is considered a filename extension. This is used when adding a file to a backend that preserves filename extensions, and also when generating a view branch.</dd> 
 
<dd>The default length is 4, which allows extensions like &quot;jpeg&quot;. The dot before the extension is not counted part of its length.</dd> 
<dt><b>annex.maxextensions</b></dt> 
<dd>Maximum number of filename extensions to preserve when using a backend that preserves filename extensions, and also when generating a view branch.</dd> 
 
<dd>The default is 2, which allows for compound extensions like &quot;.tar.gz&quot;. When set to 1, it will only preserve the last extension, eg &quot;.gz&quot;.</dd> 
<dt><b>annex.diskreserve</b></dt> 
<dd>Amount of disk space to reserve. Disk space is checked when transferring annexed content to avoid running out, and additional free space can be reserved via this option, to make space for other data (such as git commit logs). Can be specified with any commonly used units, for example, &quot;0.5 gb&quot;, &quot;500M&quot;, or &quot;100 KiloBytes&quot;</dd> 
 
<dd>The default reserve is 100 megabytes.</dd> 
<dt><b>annex.fullybalancedthreshhold</b></dt> 
<dd>Configures the percent full a repository must be in order for the &quot;fullybalanced&quot; preferred content expression to consider it to be full. The default is 90.</dd> 
<dt><b>annex.skipunknown</b></dt> 
<dd>Set to true to make commands like &quot;git-annex get&quot; silently skip over items that are listed in the command line, but are not checked into git.</dd> 
 
<dd>Set to false to make it an error for commands like &quot;git-annex get&quot; to be asked to operate on files that are not checked into git. (This is the default in recent versions of git-annex.)</dd> 
 
<dd>Note that, when annex.skipunknown is false, a command like &quot;git-annex get .&quot; will fail if no files in the current directory are checked into git. Commands like &quot;git-annex get foo/&quot; will fail if no files in the directory are checked into git, but if at least one file is, it will ignore other files that are not. This is all the same as the behavior of &quot;git-ls files --error-unmatch&quot;.</dd> 
 
<dd>Also note that git-annex skips files that are checked into git, but are not annexed files; this setting does not affect that.</dd> 
<dt><b>annex.largefiles</b></dt> 
<dd>Used to configure which files are large enough to be added to the annex. It is an expression that matches the large files, eg &quot;<b>include=*.mp3 or largerthan=500kb</b>&quot; See git-annex-matching-expression(1) for details on the syntax.</dd> 
 
<dd>Overrides any annex.largefiles attributes in <b>.gitattributes</b> files.</dd> 
 
<dd>To configure a default annex.largefiles for all clones of the repository, this can be set in git-annex-config(1).</dd> 
 
<dd>This configures the behavior of both git-annex and git when adding files to the repository. By default, <b>git-annex add</b> adds all files to the annex (except dotfiles and files in dotdirs), and <b>git add</b> adds files to git (unless they were added to the annex previously). When annex.largefiles is configured, both <b>git annex add</b> and <b>git add</b> will add matching large files to the annex, and the other files to git.</dd> 
 
<dd>Other git-annex commands also honor annex.largefiles, including <b>git annex import</b>, <b>git annex addurl</b>, <b>git annex importfeed</b>, <b>git-annex assist</b>, and the <b>git-annex assistant</b>.</dd> 
<dt><b>annex.dotfiles</b></dt> 
<dd>Normally, dotfiles and files inside dotdirs are assumed to be configuration files like .gitignore, whose content should always be part of the git repository, so they will not be added to the annex. Setting annex.dotfiles to true makes these files be added to the annex the same as any other file.</dd> 
 
<dd>To annex only some dotfiles, set this and configure annex.largefiles to match the ones you want. For example, to match only dotfiles ending in &quot;.big&quot;</dd> 
 
<dd>git config annex.largefiles &quot;(include=.*.big or include=*/.*.big) or (exclude=.* and exclude=*/.*)&quot; <br/> git config annex.dotfiles true</dd> 
 
<dd>To configure a default annex.dotfiles for all clones of the repository, this can be set in git-annex-config(1).</dd> 
<dt><b>annex.gitaddtoannex</b></dt> 
<dd>Setting this to false will prevent <b>git add</b> from adding files to the annex, despite the annex.largefiles configuration.</dd> 
<dt><b>annex.addsmallfiles</b></dt> 
<dd>Controls whether small files (files not matching annex.largefiles, or dotfiles) should be checked into git by <b>git annex add</b>. Defaults to true; set to false to instead make small files be skipped.</dd> 
<dt><b>annex.addunlocked</b></dt> 
<dd>Commands like <b>git-annex add</b> default to adding files to the repository in locked form. This can make them add the files in unlocked form, the same as if git-annex-unlock(1) were run on the files.</dd> 
 
<dd>This can be set to &quot;true&quot; to add everything unlocked, or it can be a more complicated expression that matches files by name, size, or content. See git-annex-matching-expression(1) for details.</dd> 
 
<dd>To configure a default annex.addunlocked for all clones of the repository, this can be set in git-annex-config(1).</dd> 
 
<dd>Using <b>git add</b> always adds files in unlocked form and it is not affected by this setting. The assistant defaults to adding all files unlocked, unless <b>annex.assistant.allowunlocked</b> is set.</dd> 
 
<dd>When a repository has core.symlinks set to false, or has an adjusted unlocked branch checked out, this setting is ignored, and files are always added to the repository in unlocked form.</dd> 
<dt><b>annex.assistant.allowunlocked</b></dt> 
<dd>The <b>git-annex assistant</b> defaults to adding all files unlocked, so that files can be modified without the user needing to do anything to unlock them.</dd> 
 
<dd>If this is set to <b>true</b> then it will instead use the <b>annex.addunlocked</b> configuration to decide which files to add unlocked.</dd> 
<dt><b>annex.numcopies</b></dt> 
<dd>This is a deprecated setting. You should instead use the <b>git annex numcopies</b> command to configure how many copies of files are kept across all repositories, or the annex.numcopies .gitattributes setting.</dd> 
 
<dd>This config setting is only looked at when <b>git annex numcopies</b> has never been configured, and when there's no annex.numcopies setting in the .gitattributes file.</dd> 
<dt><b>annex.genmetadata</b></dt> 
<dd>Set this to <b>true</b> to make git-annex automatically generate some metadata when adding files to the repository.</dd> 
 
<dd>In particular, it stores year, month, and day metadata, from the file's modification date.</dd> 
 
<dd>When importfeed is used, it stores additional metadata from the feed, such as the author, title, etc.</dd> 
<dt><b>annex.used-refspec</b></dt> 
<dd>This controls which refs <b>git-annex unused</b> considers to be used. See REFSPEC FORMAT in git-annex-unused(1) for details.</dd> 
<dt><b>annex.jobs</b></dt> 
<dd>Configure the number of concurrent jobs to run. Default is 1.</dd> 
 
<dd>Only git-annex commands that support the --jobs option will use this.</dd> 
 
<dd>Setting this to &quot;cpus&quot; will run one job per CPU core.</dd> 
 
<dd>When the <b>--batch</b> option is used, this configuration is ignored.</dd> 
<dt><b>annex.adjustedbranchrefresh</b></dt> 
<dd>When git-annex-adjust(1) is used to set up an adjusted branch that needs to be refreshed after getting or dropping files, this config controls how frequently the branch is refreshed.</dd> 
 
<dd>Refreshing the branch takes some time, so doing it after every file can be too slow. (It also can generate a lot of dangling git objects.) The default value is 0 (or false), which does not refresh the branch. Setting 1 (or true) will refresh only once, after git-annex has made other changes. Setting 2 refreshes after every file, 3 after every other file, and so on; setting 100 refreshes after every 99 files.</dd> 
 
<dd>(If git-annex gets faster in the future, refresh rates will increase proportional to the speed improvements.)</dd> 
<dt><b>annex.queuesize</b></dt> 
<dd>git-annex builds a queue of git commands, in order to combine similar commands for speed. By default the size of the queue is limited to 10240 commands; this can be used to change the size. If you have plenty of memory and are working with very large numbers of files, increasing the queue size can speed it up.</dd> 
<dt><b>annex.bloomcapacity</b></dt> 
<dd>The <b>git annex unused</b> and <b>git annex sync --content</b> commands use a bloom filter to determine what files are present in eg, the work tree. The default bloom filter is sized to handle up to 500000 files. If your repository is larger than that, you should increase this value. Larger values will make <b>git-annex unused</b> and <b>git annex sync --content</b> consume more memory; run <b>git annex info</b> for memory usage numbers.</dd> 
<dt><b>annex.bloomaccuracy</b></dt> 
<dd>Adjusts the accuracy of the bloom filter used by <b>git annex unused</b> and <b>git annex sync --content</b>. The default accuracy is 10000000 -- 1 unused file out of 10000000 will be missed by <b>git annex unused</b>. Increasing the accuracy will make <b>git annex unused</b> consume more memory; run <b>git annex info</b> for memory usage numbers.</dd> 
<dt><b>annex.sshcaching</b></dt> 
<dd>By default, git-annex caches ssh connections using ssh's ControlMaster and ControlPersist settings (if built using a new enough ssh). To disable this, set to <b>false</b>.</dd> 
<dt><b>annex.adviceNoSshCaching</b></dt> 
<dd>When git-annex is unable to use ssh connection caching, or has been configured not to, and concurrency is enabled, it will warn that this might result in multiple ssh processes prompting for passwords at the same time. To disable that warning, eg if you have configured ssh connection caching yourself, or have ssh agent caching passwords, set this to <b>false</b>.</dd> 
<dt><b>annex.alwayscommit</b></dt> 
<dd>By default, git-annex automatically commits data to the git-annex branch after each command is run. If you have a series of commands that you want to make a single commit, you can run the commands with <b>-c annex.alwayscommit=false</b>. You can later commit the data by running <b>git annex merge</b> (or by automatic merges) or <b>git annex sync</b>.</dd> 
<dt><b>annex.commitmessage</b></dt> 
<dd>When git-annex updates the git-annex branch, it usually makes up its own commit message (eg &quot;update&quot;), since users rarely look at or care about changes to that branch. If you do care, you can specify this setting by running commands with <b>-c annex.commitmessage=whatever</b></dd> 
 
<dd>This works well in combination with annex.alwayscommit=false, to gather up a set of changes and commit them with a message you specify.</dd> 
<dt><b>annex.commitmessage-command</b></dt> 
<dd>This command is run and its output is used as the commit message to the git-annex branch.</dd> 
 
<dd>Alternatively, a hook script can be installed in <b>.git/hooks/commitmessage-annex</b></dd> 
<dt><b>annex.post-update-command</b></dt> 
<dd>This command is run after git-annex updates the git-annex branch.</dd> 
 
<dd>When publishing a git-annex repository by http, this can be used to run <b>git update-server-info</b></dd> 
 
<dd>Alternatively, a hook script can be installed in <b>.git/hooks/post-update-annex</b></dd> 
<dt><b>annex.pre-commit-command</b></dt> 
<dd>This command is run whenever a commit is made to the HEAD branch of the git repository, either by git commit, or by git-annex.</dd> 
 
<dd>Alternatively, a hook script can be installed in <b>.git/hooks/pre-commit-annex</b></dd> 
<dt><b>annex.pre-init-command</b></dt> 
<dd>This command is run before the repository is initialized, either by <b>git-annex init</b>, or automatic initialization. It can configure the repository in any way needed. If it exits nonzero, the repository initialization will fail.</dd> 
 
<dd>Alternatively, a hook script can be installed in <b>.git/hooks/pre-init-annex</b></dd> 
<dt><b>annex.alwayscompact</b></dt> 
<dd>By default, git-annex compacts data it records in the git-annex branch. Setting this to false avoids doing that compaction in some cases, which can speed up operations that populate the git-annex branch with a lot of data. However, when used with operations that overwrite old values in the git-annex branch, that may cause the git-annex branch to use more disk space, and so slow down reading data from it.</dd> 
 
<dd>An example of a command that can be sped up by using <b>-c annex.alwayscompact=false</b> is <b>git-annex registerurl --batch</b>, when adding a large number of urls to the same key.</dd> 
 
<dd>This option was first supported by git-annex version 10.20220724. It is not entirely safe to set this option in a repository that may also be used by an older version of git-annex at the same time as a version that supports this option.</dd> 
<dt><b>annex.allowsign</b></dt> 
<dd>By default git-annex avoids gpg signing commits that it makes when they're not the purpose of a command, but only a side effect. That default avoids lots of gpg password prompts when commit.gpgSign is set. A command like <b>git annex sync</b> or <b>git annex merge</b> will gpg sign its commit, but a command like <b>git annex get</b>, that updates the git-annex branch, will not. The assistant also avoids signing commits.</dd> 
 
<dd>Setting annex.allowsign to true lets all commits be signed, as controlled by commit.gpgSign and other git configuration.</dd> 
<dt><b>annex.merge-annex-branches</b></dt> 
<dd>By default, git-annex branches that have been pulled from remotes are automatically merged into the local git-annex branch, so that git-annex has the most up-to-date possible knowledge.</dd> 
 
<dd>To avoid that merging, set this to &quot;false&quot;.</dd> 
 
<dd>This can be useful particularly when you don't have write permission to the repository. While git-annex is mostly able to work in a read-only repository with unmerged git-annex branches, some things do not work, and when it does work it will be slower due to needing to look at each of the unmerged branches.</dd> 
<dt><b>annex.private</b></dt> 
<dd>When this is set to true, no information about the repository will be recorded in the git-annex branch.</dd> 
 
<dd>For example, to make a repository without any mention of it ever appearing in the git-annex branch:</dd> 
 
<dd>git init myprivate <br/> cd myprivaterepo <br/> git config annex.private true <br/> git annex init</dd> 
<dt><b>annex.hardlink</b></dt> 
<dd>Set this to <b>true</b> to make file contents be hard linked between the repository and its remotes when possible, instead of a more expensive copy.</dd> 
 
<dd>Use with caution -- This can invalidate numcopies counting, since with hard links, fewer copies of a file can exist. So, it is a good idea to mark a repository using this setting as untrusted.</dd> 
 
<dd>When a repository is set up using <b>git clone --shared</b>, git-annex init will automatically set annex.hardlink and mark the repository as untrusted.</dd> 
 
<dd>When <b>annex.thin</b> is also set, setting <b>annex.hardlink</b> has no effect.</dd> 
<dt><b>annex.thin</b></dt> 
<dd>Set this to <b>true</b> to make unlocked files be a hard link to their content in the annex, rather than a second copy. This can save considerable disk space, but when a modification is made to a file, you will lose the local (and possibly only) copy of the old version. Any other, locked files in the repository that pointed to that content will get broken as well (<b>git-annex fsck</b> will detect and clean up after that). So, enable this with care.</dd> 
 
<dd>After setting (or unsetting) this, you should run <b>git annex fix</b> to fix up the annexed files in the work tree to be hard links (or copies).</dd> 
 
<dd>Note that this has no effect when the filesystem does not support hard links. And when multiple files in the work tree have the same content, only one of them gets hard linked to the annex.</dd> 
<dt><b>annex.supportunlocked</b></dt> 
<dd>By default git-annex supports unlocked files as well as locked files, so this defaults to true. If set to false, git-annex will only support locked files. That will avoid doing the work needed to support unlocked files.</dd> 
 
<dd>Note that setting this to false does not prevent a repository from having unlocked files added to it, and in that case the content of the files will not be accessible until they are locked.</dd> 
 
<dd>After changing this config, you need to re-run <b>git-annex init</b> for it to take effect.</dd> 
<dt><b>annex.url</b></dt> 
<dd>When a remote has a http url, the first time git-annex uses the remote it will check if it can download its <b>.git/config</b> file. If it is able to, and the file has this config set to an &quot;annex+http&quot; or &quot;annex+https&quot; url, that url will be copied into <b>remote.&lt;name&gt;.annexUrl</b>.</dd> 
<dt><b>annex.resolvemerge</b></dt> 
<dd>Set to false to prevent merge conflicts in the checked out branch being automatically resolved by the <b>git-annex assitant</b>, <b>git-annex assist</b>, <b>git-annex sync</b>, <b>git-annex pull</b>, <b>git-annex merge</b>, and the git-annex post-receive hook.</dd> 
 
<dd>To configure the behavior in all clones of the repository, this can be set in git-annex-config(1).</dd> 
<dt><b>annex.synccontent</b></dt> 
<dd>Set to true to make <b>git-annex sync</b> default to transferring annexed content.</dd> 
 
<dd>Set to false to prevent <b>git-annex assist</b>, <b>git-annex pull</b> and <b>git-annex push</b> from transferring annexed content.</dd> 
 
<dd>To configure the behavior in all clones of the repository, this can be set in git-annex-config(1).</dd> 
<dt><b>annex.synconlyannex</b></dt> 
<dd>Set to true to make <b>git-annex assist</b>, <b>git-annex sync</b>, <b>git-annex pull</b>, and <b>git-annex push</b> default to only operating on the git-annex branch and annexed content.</dd> 
 
<dd>To configure the behavior in all clones of the repository, this can be set in git-annex-config(1).</dd> 
<dt><b>annex.syncmigrations</b></dt> 
<dd>Set to false to prevent <b>git-annex sync</b> and <b>git-annex pull</b> from scanning for migrations and updating the local repository for those migrations.</dd> 
<dt><b>annex.viewunsetdirectory</b></dt> 
<dd>This configures the name of a directory that is used in a view to contain files that do not have metadata set. The default name for the directory is <b>&quot;_&quot;</b>. See git-annex-view(1) for details.</dd> 
<dt><b>annex.debug</b></dt> 
<dd>Set to true to enable debug logging by default.</dd> 
<dt><b>annex.debugfilter</b></dt> 
<dd>Set to configure which debug messages to display (when debug message display has been enabled by annex.debug or --debug). The value is one or more module names, separated by commas.</dd> 
<dt><b>annex.version</b></dt> 
<dd>The current version of the git-annex repository. This is maintained by git-annex and should never be manually changed.</dd> 
<dt><b>annex.autoupgraderepository</b></dt> 
<dd>When an old git-annex repository version is no longer supported, git-annex will normally automatically upgrade the repository to the new version. It may also sometimes upgrade from an old repository version that is still supported but that is not as good as a later version.</dd> 
 
<dd>If this is set to false, git-annex won't automatically upgrade the repository. If the repository version is not supported, git-annex will instead exit with an error message. If it is still supported, git-annex will continue to work.</dd> 
 
<dd>You can run <b>git annex upgrade</b> yourself when you are ready to upgrade the repository.</dd> 
<dt><b>annex.crippledfilesystem</b></dt> 
<dd>Set to true if the repository is on a crippled filesystem, such as FAT, which does not support symbolic links, or hard links, or unix permissions. This is automatically probed by &quot;git annex init&quot;.</dd> 
<dt><b>annex.pidlock</b></dt> 
<dd>Normally, git-annex uses fine-grained lock files to allow multiple processes to run concurrently without getting in each others' way. That works great, unless you are using git-annex on a filesystem that does not support POSIX fcntl locks. This is sometimes the case when using NFS or Lustre filesystems.</dd> 
 
<dd>To support such situations, you can set annex.pidlock to true, and it will fall back to a single top-level pid file lock.</dd> 
 
<dd>Although, often, you'd really be better off fixing your networked filesystem configuration to support POSIX locks.. And, some networked filesystems are so inconsistent that one node can't reliably tell when the other node is holding a pid lock. Caveat emptor.</dd> 
<dt><b>annex.pidlocktimeout</b></dt> 
<dd>git-annex will wait up to this many seconds for the pid lock file to go away, and will then abort if it cannot continue. Default: 300</dd> 
 
<dd>When using pid lock files, it's possible for a stale lock file to get left behind by previous run of git-annex that crashed or was interrupted. This is mostly avoided, but can occur especially when using a network file system. This timeout prevents git-annex waiting forever in such a situation.</dd> 
<dt><b>annex.dbdir</b></dt> 
<dd>The directory where git-annex should store its sqlite databases. The default location is inside <b>.git/annex/</b>.</dd> 
 
<dd>Certian filesystems, such as cifs, may not support locking operations that sqlite needs, and setting this to a directory on another filesystem can work around such a problem.</dd> 
 
<dd>This can safely be set to the same directory in the configuration of multiple repositories; each repository will use a subdirectory for its sqlite database.</dd> 
<dt><b>annex.cachecreds</b></dt> 
<dd>When &quot;true&quot; (the default), git-annex will cache credentials used to access special remotes in files in .git/annex/creds/ that only you can read. To disable that caching, set to &quot;false&quot;, and credentials will only be read from the environment, or if they have been embedded in encrypted form in the git repository, will be extracted and decrypted each time git-annex needs to access the remote.</dd> 
<dt><b>annex.secure-erase-command</b></dt> 
<dd>This can be set to a command that should be run whenever git-annex removes the content of a file from the repository.</dd> 
 
<dd>In the command line, %file is replaced with the file that should be erased.</dd> 
 
<dd>For example, to use the wipe command, set it to <b>wipe -f %file</b>.</dd> 
 
<dd>Alternatively to setting the git config, a hook script can be installed in <b>.git/hooks/secure-erase-annex</b>. The hook is passed the file to be erased as its only parameter.</dd> 
<dt><b>annex.freezecontent-command</b>, <b>annex.thawcontent-command</b></dt> 
<dd>Usually the write permission bits are unset to protect annexed objects from being modified or deleted. Freezecontent is run after git-annex has removed (or attempted to remove) the write bit, and can be used to prevent writing in some other way. Thawcontent should undo its effect, and is run before git-annex restores the write bit.</dd> 
 
<dd>In the command line, %path is replaced with the file or directory to operate on.</dd> 
 
<dd>(When annex.crippledfilesystem is set, git-annex will not try to remove/restore the write bit, but it will still run freezecontent and thawcontent.)</dd> 
 
<dd>Alternatively to setting the git config, hook scripts can be installed in <b>.git/hooks/freezecontent-annex</b> and <b>.git/hooks/thawcontent-annex</b>. The hook is passed the file or directory to operate on as its only parameter.</dd> 
<dt><b>annex.tune.objecthash1</b>, <b>annex.tune.objecthashlower</b>, <b>annex.tune.branchhash1</b></dt> 
<dd>These can be passed to <b>git annex init</b> to tune the repository. They cannot be safely changed in a running repository and should never be set in global git configuration. For details, see &lt;https://git-annex.branchable.com/tuning/&gt;.</dd> 
<dt><b>annex.cluster.&lt;name&gt;</b></dt> 
<dd>This is set to make the repository be a gateway to a cluster. The value is the cluster UUID. Note that cluster UUIDs are not the same as repository UUIDs, and a repository UUID cannot be used here.</dd> 
 
<dd>Usually this is set up by running git-annex-initcluster or git-annex-extendcluster.</dd>
</dl> <h2>CONFIGURATION OF REMOTES</h2>
<p>Remotes are configured using these settings in <b>.git/config</b>.</p>
<dl> 
<dt><b>remote.&lt;name&gt;.annex-cost</b></dt> 
<dd>When determining which repository to transfer annexed files from or to, ones with lower costs are preferred. The default cost is 100 for local repositories, and 200 for remote repositories.</dd> 
<dt><b>remote.&lt;name&gt;.annex-cost-command</b></dt> 
<dd>If set, the command is run, and the number it outputs is used as the cost. This allows varying the cost based on e.g., the current network.</dd> 
<dt><b>remote.&lt;name&gt;.annex-start-command</b></dt> 
<dd>A command to run when git-annex begins to use the remote. This can be used to, for example, mount the directory containing the remote.</dd> 
 
<dd>The command may be run repeatedly when multiple git-annex processes are running concurrently.</dd> 
<dt><b>remote.&lt;name&gt;.annex-stop-command</b></dt> 
<dd>A command to run when git-annex is done using the remote.</dd> 
 
<dd>The command will only be run once *all* running git-annex processes are finished using the remote.</dd> 
<dt><b>remote.&lt;name&gt;.annex-shell</b></dt> 
<dd>Specify an alternative git-annex-shell executable on the remote instead of looking for &quot;git-annex-shell&quot; on the PATH.</dd> 
 
<dd>This is useful if the git-annex-shell program is outside the PATH or has a non-standard name.</dd> 
<dt><b>remote.&lt;name&gt;.annex-ignore</b></dt> 
<dd>If set to <b>true</b>, prevents git-annex from storing or retrieving annexed file contents on this remote by default. (You can still request it be used with the <b>--from</b> and <b>--to</b> options.)</dd> 
 
<dd>This is, for example, useful if the remote is located somewhere without git-annex-shell. (For example, if it's on GitHub). Or, it could be used if the network connection between two repositories is too slow to be used normally.</dd> 
 
<dd>This does not prevent <b>git-annex sync</b>, <b>git-annex pull</b>, <b>git-annex push</b>, <b>git-annex assist</b> or the <b>git-annex assistant</b> from operating on the git repository. It only affects annexed content.</dd> 
<dt><b>remote.&lt;name&gt;.annex-ignore-command</b></dt> 
<dd>If set, the command is run, and if it exits nonzero, that's the same as setting annex-ignore to true. This allows controlling behavior based on e.g., the current network.</dd> 
<dt><b>remote.&lt;name&gt;.annex-sync</b></dt> 
<dd>If set to <b>false</b>, prevents <b>git-annex sync</b> (and <b>git-annex pull</b>, <b>git-annex push</b>, <b>git-annex assist</b>, and the <b>git-annex assistant</b>) from operating on this remote by default.</dd> 
<dt><b>remote.&lt;name&gt;.annex-sync-command</b></dt> 
<dd>If set, the command is run, and if it exits nonzero, that's the same as setting annex-sync to false. This allows controlling behavior based on e.g., the current network.</dd> 
<dt><b>remote.&lt;name&gt;.annex-pull</b></dt> 
<dd>If set to <b>false</b>, prevents <b>git-annex pull</b>, <b>git-annex sync</b>, <b>git-annex assist</b> and the <b>git-annex assistant</b> from ever pulling (or fetching) from the remote.</dd> 
<dt><b>remote.&lt;name&gt;.annex-push</b></dt> 
<dd>If set to <b>false</b>, prevents <b>git-annex push</b>, <b>git-annex sync</b>, <b>git-annex assist</b> and the <b>git-annex assistant</b> from ever pushing to the remote.</dd> 
<dt><b>remote.&lt;name&gt;.annex-readonly</b></dt> 
<dd>If set to <b>true</b>, prevents git-annex from making changes to a remote. This prevents <b>git-annex sync</b> and <b>git-annex assist</b> from pushing changes to a git repository. And it prevents storing or removing files from read-only remote.</dd> 
<dt><b>remote.&lt;name&gt;.annex-verify</b>, <b>annex.verify</b></dt> 
<dd>By default, git-annex will verify the checksums of objects downloaded from remotes. If you trust a remote and don't want the overhead of these checksums, you can set this to <b>false</b>.</dd> 
 
<dd>Note that even when this is set to <b>false</b>, git-annex does verification in some edge cases, where it's likely the case than an object was downloaded incorrectly, or when needed for security.</dd> 
<dt><b>remote.&lt;name&gt;.annex-fastcopy</b>, <b>annex.fastcopy</b></dt> 
<dd>Set to &quot;true&quot; to optimize copying files to/from a remote.</dd> 
 
<dd>Setting this allows <b>cp</b> to use the <b>copy_file_range</b> system call. (When the <b>cp</b> command supports it.) The benefit depends on the filesystem. For example, on NFS, this can allow a server-side copy to be done. On ext4, this avoids some memory transfer overhead, but the file still needs to be copied. There is no benefit on btrfs, since git-annex does the equivilantly fast CoW reflinking on btrfs by default.</dd> 
 
<dd>This will do little to improve copy speed when git-annex needs to read the copied file in order to verify it. So for maximum speed, as well as setting this option, set <b>remote.&lt;name&gt;.annex-verify</b> or <b>annex.verify</b> to false.</dd> 
 
<dd>Currently, setting this prevents resuming interrupted copies where they left off. An interrupted copy will be re-run from the beginning.</dd> 
<dt><b>remote.&lt;name&gt;.annex-tracking-branch</b></dt> 
<dd>This is for use with special remotes that support exports and imports.</dd> 
 
<dd>When set to eg, &quot;master&quot;, this tells git-annex that you want the special remote to track that branch.</dd> 
 
<dd>When set to eg, &quot;master:subdir&quot;, the special remote tracks only the subdirectory of that branch.</dd> 
 
<dd>Setting this enables some other commands to work with these special remotes: <b>git-annex pull</b> will import changes from the remote and merge them into the annex-tracking-branch. And <b>git-annex push</b> will export changes to the remote. Higher-level commands <b>git-annex sync --content</b> and <b>git-annex assist</b> both import and export.</dd> 
<dt><b>remote.&lt;name&gt;.annex-export-tracking</b></dt> 
<dd>Deprecated name for <b>remote.&lt;name&gt;.annex-tracking-branch</b>. Will still be used if it's configured and <b>remote.&lt;name&gt;.annex-tracking-branch</b> is not.</dd> 
<dt><b>remote.&lt;name&gt;.annexUrl</b></dt> 
<dd>Can be used to specify a different url than the regular <b>remote.&lt;name&gt;.url</b> for git-annex to use for accessing the remote. Similar to the <b>pushUrl</b> used by git-push.</dd> 
 
<dd>When this is set to an annex+http or annex+https url, that url is used for git-annex operations only, and the <b>remote.&lt;name&gt;.url</b> is used for git operations. This allows using git-annex-p2phttp to serve a git-annex repository over http.</dd> 
 
<dd>When this and the <b>remote.&lt;name&gt;.url</b> contain the same hostname, and this is an annex+http(s) url, and that is also a http(s) url, git-annex assumes that the same username and password can be used for both urls. When password caching is configured, this allows you to only be prompted once for a password when using both git and git-annex. See <a href="/docs/linux/man/7-gitcredentials/">gitcredentials</a>(7) for how to set up password caching.</dd> 
<dt><b>url.&lt;base&gt;.annexInsteadOf</b></dt> 
<dd>This works similarly to git's <b>url.&lt;base&gt;.pushInsteadOf</b>, rewriting a remote url that starts with the value of this config to instead start with <b>&lt;base&gt;</b>.</dd> 
 
<dd>The rewritten url is used by git-annex for accessing the remote, and works the same as <b>remote.&lt;name&gt;.annexUrl</b>, including supporting annex+http urls.</dd> 
 
<dd>Note that git-annex also supports git's <b>url.&lt;base&gt;.insteadOf</b> configuration. When both are set, the remote's url is first rewritten by insteadOf, and that rewritten url can then be further rewritten using annexInsteadOf.</dd> 
<dt><b>remote.&lt;name&gt;.annex-uuid</b></dt> 
<dd>git-annex caches UUIDs of remote repositories here.</dd> 
<dt><b>remote.&lt;name&gt;.annex-config-uuid</b></dt> 
<dd>Used for some special remotes, points to a different special remote configuration to use.</dd> 
<dt><b>remote.&lt;name&gt;.annex-retry</b>, <b>annex.retry</b></dt> 
<dd>Number of times a transfer that fails can be retried. (default 0)</dd> 
<dt><b>remote.&lt;name&gt;.annex-forward-retry</b>, <b>annex.forward-retry</b></dt> 
<dd>If a transfer made some forward progress before failing, this allows it to be retried even when <b>annex.retry</b> does not. The value is the maximum number of times to do that. (default 5)</dd> 
 
<dd>When both <b>annex.retry</b> and this are set, the maximum number of retries is the larger of the two.</dd> 
<dt><b>remote.&lt;name&gt;.annex-retry-delay</b>, <b>annex.retry-delay</b></dt> 
<dd>Number of seconds to delay before the first retry of a transfer. When making multiple retries of the same transfer, the delay doubles after each retry. (default 1)</dd> 
<dt><b>remote.&lt;name&gt;.annex-bwlimit</b>, <b>annex.bwlimit</b></dt> 
<dd>This can be used to limit how much bandwidth is used for a transfer from or to a remote.</dd> 
 
<dd>For example, to limit transfers to 1 mebibyte per second: <b>git config annex.bwlimit &quot;1MiB&quot;</b></dd> 
 
<dd>This will work with many remotes, including git remotes, but not for remotes where the transfer is run by a separate program than git-annex.</dd> 
<dt><b>remote.&lt;name&gt;.annex-bwlimit-download</b>, <b>annex.bwlimit-download</b></dt> 
<dd>Limit bandwith for downloads from a remote.</dd> 
 
<dd>Overrides <b>remote.&lt;name&gt;.annex-bwlimit</b> and <b>annex.bwlimit</b></dd> 
<dt><b>remote.&lt;name&gt;.annex-bwlimit-upload</b>, <b>annex.bwlimit-upload</b></dt> 
<dd>Limit bandwith for uploads to a remote.</dd> 
 
<dd>Overrides <b>remote.&lt;name&gt;.annex-bwlimit</b> and <b>annex.bwlimit</b></dd> 
<dt><b>remote.&lt;name&gt;.annex-stalldetection</b>, <b>annex.stalldetection</b></dt> 
<dd>Configuring this lets stalled or too-slow transfers be detected, and dealt with, so rather than getting stuck, git-annex will cancel the stalled operation. The transfer will be considered to have failed, so settings like annex.retry will control what it does next.</dd> 
 
<dd>The default is to automatically detect when transfers that have probably stalled, and suggest configuring this, but not cancel the stalled operations. For this to work, a remote needs to update its progress consistently. Remotes that do not will not have automatic stall detection done. And it may take a while for git-annex to decide a remote is really stalled when using automatic stall detection, since it needs to be conservative about what looks like a stall.</dd> 
 
<dd>Set to &quot;false&quot; to avoid all attempts at stall detection.</dd> 
 
<dd>To detect and cancel stalled transfers, set this to a value in the form &quot;$amount/$timeperiod&quot; which specifies how much data git-annex should expect to see flowing, minimum, over a given period of time.</dd> 
 
<dd>For example, to detect outright stalls where no data has been transferred after 30 seconds: <b>git config annex.stalldetection &quot;1KB/30s&quot;</b></dd> 
 
<dd>Or, if you have a remote on a USB drive that is normally capable of several megabytes per second, but has bad sectors where it gets stuck for a long time, you could use: <b>git config remote.usbdrive.annex-stalldetection &quot;1MB/1m&quot;</b></dd> 
 
<dd>Some remotes don't report transfer progress, and stalls cannot be detected when using those.</dd> 
 
<dd>Some remotes only report transfer progress occasionally, eg after each chunk. To avoid false timeouts in such a situation, if the first progress update takes longer to arrive than the configured time period, the stall detection will be automically adjusted to use a longer time period. For example, if the first progress update comes after 10 minutes, but annex.stalldetection is &quot;1MB/1m&quot;, it will be treated as eg &quot;30MB/30m&quot;.</dd> 
 
<dd>Configuring stall detection can make git-annex use more resources. To be able to cancel stalls, git-annex has to run transfers in separate processes (one per concurrent job). So it may need to open more connections to a remote than usual, or the communication with those processes may make it a bit slower.</dd> 
<dt><b>remote.&lt;name&gt;.annex-stalldetection-download</b>, <b>annex.stalldetection-download</b></dt> 
<dd>Stall detection for downloads from a remote.</dd> 
 
<dd>For example, if a remote is often fast, but sometimes is very slow, and there is another remote that is consistently medium speed and that contains the same data, this could be set to treat the fast remote as stalled when it's slow. Then a command like <b>git-annex get</b> will fall back to downloading from the medium speed remote.</dd> 
 
<dd>Overrides <b>remote.&lt;name&gt;.annex-stalldetection</b>, <b>annex.stalldetection</b></dd> 
<dt><b>remote.&lt;name&gt;.annex-stalldetection-upload</b>, <b>annex.stalldetection-upload</b></dt> 
<dd>Stall detection for uploads to a remote.</dd> 
 
<dd>Overrides <b>remote.&lt;name&gt;.annex-stalldetection</b>, <b>annex.stalldetection</b></dd> 
<dt><b>remote.&lt;name&gt;.annex-checkuuid</b></dt> 
<dd>This only affects remotes that have their url pointing to a directory on the same system. git-annex normally checks the uuid of such remotes each time it's run, which lets it transparently deal with different drives being mounted to the location at different times.</dd> 
 
<dd>Setting annex-checkuuid to false will prevent it from checking the uuid at startup (although the uuid is still verified before making any changes to the remote repository). This may be useful to set to prevent unnecessary spin-up or automounting of a drive.</dd> 
<dt><b>remote.&lt;name&gt;.annex-trustlevel</b></dt> 
<dd>Configures a local trust level for the remote. This overrides the value configured by the trust and untrust commands. The value can be any of &quot;trusted&quot;, &quot;semitrusted&quot; or &quot;untrusted&quot;.</dd> 
<dt><b>remote.&lt;name&gt;.annex-speculate-present</b></dt> 
<dd>Set to &quot;true&quot; to make git-annex speculate that this remote may contain the content of any file, even though its normal location tracking does not indicate that it does. This will cause git-annex to try to get all file contents from the remote. Can be useful in setting up a caching remote.</dd> 
<dt><b>remote.&lt;name&gt;.annex-proxy</b></dt> 
<dd>Set to &quot;true&quot; to make the local repository able to act as a proxy to this remote. The remote can be a git-annex repository or a special remote.</dd> 
 
<dd>After configuring this, run [[git-annex-updateproxy](1) to store the new configuration in the git-annex branch.</dd> 
<dt><b>remote.&lt;name&gt;.annex-proxied-by</b></dt> 
<dd>Usually this is used internally, when git-annex sets up proxied remotes, and will not need to be configured. The value is the UUID of the git-annex repository that proxies access to this remote.</dd> 
<dt><b>remote.&lt;name&gt;.annex-cluster-node</b></dt> 
<dd>Set to the name of a cluster to make this remote be part of the cluster. Names of multiple clusters can be separated by whitespace to make a remote be part of more than one cluster.</dd> 
 
<dd>After configuring this, run [[git-annex-updatecluster](1) to store the new configuration in the git-annex branch.</dd> 
<dt><b>remote.&lt;name&gt;.annex-cluster-gateway</b></dt> 
<dd>Set to the UUID of a cluster that this remote serves as a gateway for. Multiple UUIDs can be listed, separated by whitespace. When the local repository is also a gateway for that cluster, it will proxy for the nodes of the remote gateway.</dd> 
 
<dd>Usually this is set up by running git-annex-extendcluster.</dd> 
<dt><b>remote.&lt;name&gt;.annex-private</b></dt> 
<dd>When this is set to true, no information about the remote will be recorded in the git-annex branch. This is mostly useful for special remotes, and is set when using git-annex-initremote(1) with the <b>--private</b> option.</dd> 
<dt><b>remote.&lt;name&gt;.annex-max-git-bundles</b>, <b>annex.max-git-bundles</b></dt> 
<dd>When using git-remote-annex to store a git repository in a special remote, this configures how many separate git bundle objects to store in the special remote before re-uploading a single git bundle that contains the entire git repository.</dd> 
 
<dd>The default is 100, which aims to avoid often needing to often re-upload, while preventing a clone or fetch needing to download too many objects. Set to 0 to disable re-uploading.</dd> 
<dt><b>remote.&lt;name&gt;.annex-allow-encrypted-gitrepo</b></dt> 
<dd>Setting this to true allows using git-remote-annex to push the git repository to an encrypted special remote.</dd> 
 
<dd>That is not allowed by default, because it is impossible to git clone from an encrypted special remote, since it needs encryption keys stored in the remote. So take care that, if you set this, you don't rely on the encrypted special remote being the only copy of your git repository.</dd> 
<dt><b>remote.&lt;name&gt;.annex-bare</b></dt> 
<dd>Can be used to tell git-annex if a remote is a bare repository or not. Normally, git-annex determines this automatically.</dd> 
<dt><b>remote.&lt;name&gt;.annex-availability</b></dt> 
<dd>This configuration setting is no longer used.</dd> 
<dt><b>remote.&lt;name&gt;.annex-ssh-options</b></dt> 
<dd>Options to use when using ssh to talk to this remote.</dd> 
<dt><b>remote.&lt;name&gt;.annex-rsync-options</b></dt> 
<dd>Options to use when using rsync to or from this remote. For example, to force IPv6, and limit the bandwidth to 100Kbyte/s, set it to <b>-6 --bwlimit 100</b></dd> 
 
<dd>Note that git-annex-shell has a whitelist of allowed rsync options, and others will not be be passed to the remote rsync. So using some options may break the communication between the local and remote rsyncs.</dd> 
<dt><b>remote.&lt;name&gt;.annex-rsync-upload-options</b></dt> 
<dd>Options to use when using rsync to upload a file to a remote.</dd> 
 
<dd>These options are passed after other applicable rsync options, so can be used to override them. For example, to limit upload bandwidth to 10Kbyte/s, set <b>--bwlimit 10</b>.</dd> 
<dt><b>remote.&lt;name&gt;.annex-rsync-download-options</b></dt> 
<dd>Options to use when using rsync to download a file from a remote.</dd> 
 
<dd>These options are passed after other applicable rsync options, so can be used to override them.</dd> 
<dt><b>remote.&lt;name&gt;.annex-rsync-transport</b></dt> 
<dd>The remote shell to use to connect to the rsync remote. Possible values are <b>ssh</b> (the default) and <b>rsh</b>, together with their arguments, for instance <b>ssh -p 2222 -c blowfish</b>; Note that the remote hostname should not appear there, see <a href="/docs/linux/man/1-rsync/">rsync</a>(1) for details. When the transport used is <b>ssh</b>, connections are automatically cached unless <b>annex.sshcaching</b> is unset.</dd> 
<dt><b>remote.&lt;name&gt;.annex-bup-split-options</b></dt> 
<dd>Options to pass to bup split when storing content in this remote. For example, to limit the bandwidth to 100Kbyte/s, set it to <b>--bwlimit 100k</b> (There is no corresponding option for bup join.)</dd> 
<dt><b>remote.&lt;name&gt;.annex-gnupg-options</b></dt> 
<dd>Options to pass to GnuPG when it's encrypting data. For instance, to use the AES cipher with a 256 bits key and disable compression, set it to <b>--cipher-algo AES256 --compress-algo none</b>. (These options take precedence over the default GnuPG configuration, which is otherwise used.)</dd> 
<dt><b>remote.&lt;name&gt;.annex-gnupg-decrypt-options</b></dt> 
<dd>Options to pass to GnuPG when it's decrypting data. (These options take precedence over the default GnuPG configuration, which is otherwise used.)</dd> 
<dt><b>remote.&lt;name&gt;.annex-shared-sop-command</b></dt> 
<dd>Use this command, which is an implementation of the Stateless OpenPGP command line interface, rather than GnuPG for encrypting and decrypting data. This is only used when a special remote is configured with encryption=shared.</dd> 
 
<dd>For example, to use Sequoia PGP's sqop command, set this to &quot;sqop&quot;.</dd> 
<dt><b>remote.&lt;name&gt;.annex-shared-sop-profile</b></dt> 
<dd>When encrypting with a Stateless OpenPGP command, this can be used to specify the profile to use, such as &quot;rfc4880&quot;.</dd> 
 
<dd>For a list of available profiles, run eg &quot;sqop list-profiles encrypt&quot;</dd> 
 
<dd>sqop list-profiles encrypt</dd> 
<dt><b>annex.ssh-options</b>, <b>annex.rsync-options</b>,</dt> 
<dd><b>annex.rsync-upload-options</b>, <b>annex.rsync-download-options</b>, <b>annex.bup-split-options</b>, <b>annex.gnupg-options</b>, <b>annex.gnupg-decrypt-options</b>, <b>annex.shared-sop-command</b>, <b>annex.shared-sop-profile</b></dd> 
 
<dd>Default options to use if a remote does not have more specific options as described above.</dd> 
<dt><b>remote.&lt;name&gt;.annex-rsyncurl</b></dt> 
<dd>Used by rsync special remotes, this configures the location of the rsync repository to use. Normally this is automatically set up by <b>git annex initremote</b>, but you can change it if needed.</dd> 
<dt><b>remote.&lt;name&gt;.annex-buprepo</b></dt> 
<dd>Used by bup special remotes, this configures the location of the bup repository to use. Normally this is automatically set up by <b>git annex initremote</b>, but you can change it if needed.</dd> 
<dt><b>remote.&lt;name&gt;.annex-borgrepo</b></dt> 
<dd>Used by borg special remotes, this configures the location of the borg repository to use. Normally this is automatically set up by <b>git annex initremote</b>, but you can change it if needed.</dd> 
<dt><b>remote.&lt;name&gt;.annex-compute</b></dt> 
<dd>Used to identify compute special remotes. Normally this is automatically set up by <b>git annex initremote</b>.</dd> 
<dt><b>remote.&lt;name&gt;.annex-ddarrepo</b></dt> 
<dd>Used by ddar special remotes, this configures the location of the ddar repository to use. Normally this is automatically set up by <b>git annex initremote</b>, but you can change it if needed.</dd> 
<dt><b>remote.&lt;name&gt;.annex-directory</b></dt> 
<dd>Used by directory special remotes, this configures the location of the directory where annexed files are stored for this remote. Normally this is automatically set up by <b>git annex initremote</b>, but you can change it if needed.</dd> 
<dt><b>remote.&lt;name&gt;.annex-adb</b></dt> 
<dd>Used to identify remotes on Android devices accessed via adb. Normally this is automatically set up by <b>git annex initremote</b>.</dd> 
<dt><b>remote.&lt;name&gt;.annex-androiddirectory</b></dt> 
<dd>Used by adb special remotes, this is the directory on the Android device where files are stored for this remote. Normally this is automatically set up by <b>git annex initremote</b>, but you can change it if needed.</dd> 
<dt><b>remote.&lt;name&gt;.annex-androidserial</b></dt> 
<dd>Used by adb special remotes, this is the serial number of the Android device used by the remote. Normally this is automatically set up by <b>git annex initremote</b>, but you can change it if needed, eg when upgrading to a new Android device.</dd> 
<dt><b>remote.&lt;name&gt;.annex-s3</b></dt> 
<dd>Used to identify Amazon S3 special remotes. Normally this is automatically set up by <b>git annex initremote</b>.</dd> 
<dt><b>remote.&lt;name&gt;.annex-glacier</b></dt> 
<dd>Used to identify Amazon Glacier special remotes. Normally this is automatically set up by <b>git annex initremote</b>.</dd> 
<dt><b>remote.&lt;name&gt;.annex-rclone</b></dt> 
<dd>Used to identify rclone special remotes. Normally this is automatically set up by <b>git annex initremote</b>.</dd> 
<dt><b>remote.&lt;name&gt;.annex-web</b></dt> 
<dd>Used to identify web special remotes. Normally this is automatically set up by <b>git annex initremote</b>.</dd> 
<dt><b>remote.&lt;name&gt;.annex-webdav</b></dt> 
<dd>Used to identify webdav special remotes. Normally this is automatically set up by <b>git annex initremote</b>.</dd> 
<dt><b>remote.&lt;name&gt;.annex-tahoe</b></dt> 
<dd>Used to identify tahoe special remotes. Points to the configuration directory for tahoe.</dd> 
<dt><b>remote.&lt;name&gt;.annex-gcrypt</b></dt> 
<dd>Used to identify gcrypt special remotes. Normally this is automatically set up by <b>git annex initremote</b>.</dd> 
 
<dd>It is set to &quot;true&quot; if this is a gcrypt remote. If the gcrypt remote is accessible over ssh and has git-annex-shell available to manage it, it's set to &quot;shell&quot;.</dd> 
<dt><b>remote.&lt;name&gt;.annex-git-lfs</b></dt> 
<dd>Used to identify git-lfs special remotes. Normally this is automatically set up by <b>git annex initremote</b>.</dd> 
 
<dd>It is set to &quot;true&quot; if this is a git-lfs remote.</dd> 
<dt><b>remote.&lt;name&gt;.annex-httpalso</b></dt> 
<dd>Used to identify httpalso special remotes. Normally this is automatically set up by <b>git annex initremote</b>.</dd> 
<dt><b>remote.&lt;name&gt;.annex-mask</b></dt> 
<dd>Used by mask special remotes, this is set to the name of the remote that is masked. If this is set to &quot;true&quot;, then any remote with the right UUID will be used. Normally this is automatically set up by <b>git annex initremote</b>.</dd> 
<dt><b>remote.&lt;name&gt;.annex-externaltype</b></dt> 
<dd>Used by external special remotes to record the type of the remote.</dd> 
 
<dd>Eg, if this is set to &quot;foo&quot;, git-annex will run a &quot;git-annex-remote-foo&quot; program to communicate with the external special remote.</dd> 
 
<dd>If this is set to &quot;readonly&quot;, then git-annex will not run any external special remote program, but will try to access things stored in the remote using http. That only works for some external special remotes, so consult the documentation of the one you are using.</dd> 
<dt><b>remote.&lt;name&gt;.annex-hooktype</b></dt> 
<dd>Used by hook special remotes to record the type of the remote.</dd> 
<dt><b>annex.web-options</b>, <b>remote.&lt;name&gt;.annex-web-options</b></dt> 
<dd>Options to pass to curl when git-annex uses it to download urls (rather than the default built-in url downloader).</dd> 
 
<dd>For example, to force IPv4 only, set it to &quot;-4&quot;.</dd> 
 
<dd>Setting this makes git-annex use curl, but only when annex.security.allowed-ip-addresses is configured in a specific way. See its documentation.</dd> 
 
<dd>Setting this prevents git-annex from using git-credential for prompting for http passwords. Instead, you can include &quot;--netrc&quot; to make curl use your ~/.netrc file and record the passwords there.</dd> 
<dt><b>annex.youtube-dl-options</b></dt> 
<dd>Options to pass to yt-dlp. For example if youtube is requiring cookies to download from it, use something like &quot;--cookies-from-browser firefox&quot;</dd> 
 
<dd>Some options may break git-annex's integration with yt-dlp. For example, the --output option could cause it to store files somewhere git-annex won't find them. Avoid setting here or in the yt-dlp config file any options that cause it to download more than one file, or to store the file anywhere other than the current working directory.</dd> 
<dt><b>annex.youtube-dl-command</b></dt> 
<dd>Deprecated and unused. git-annex always runs &quot;yt-dlp&quot;, since the &quot;youtube-dl&quot; command has been deprecated.</dd> 
<dt><b>annex.aria-torrent-options</b></dt> 
<dd>Options to pass to aria2c when using it to download a torrent.</dd> 
<dt><b>annex.http-headers</b></dt> 
<dd>HTTP headers to send when downloading from the web. Multiple lines of this option can be set, one per header.</dd> 
<dt><b>annex.http-headers-command</b></dt> 
<dd>If set, the command is run and each line of its output is used as a HTTP header. This overrides annex.http-headers.</dd> 
 
<dd>Alternatively, a hook script can be installed in <b>.git/hooks/http-headers-annex</b></dd> 
<dt><b>annex.security.allowed-url-schemes</b></dt> 
<dd>List of URL schemes that git-annex is allowed to download content from. The default is &quot;http https ftp&quot;.</dd> 
 
<dd>Think very carefully before changing this; there are security implications. For example, if it's changed to allow &quot;file&quot; URLs, then anyone who can get a commit into your git-annex repository could <b>git-annex addurl</b> a pointer to a private file located outside that repository, possibly causing it to be copied into your repository and transferred on to other remotes, exposing its content.</dd> 
 
<dd>Any url schemes supported by curl can be listed here, but you will also need to configure annex.security.allowed-ip-addresses to allow using curl.</dd> 
 
<dd>Some special remotes support their own domain-specific URL schemes; those are not affected by this configuration setting.</dd> 
<dt><b>annex.security.allowed-ip-addresses</b></dt> 
<dd>By default, git-annex only makes connections to public IP addresses; it will refuse to use HTTP and other servers on localhost or on a private network.</dd> 
 
<dd>This setting can override that behavior, allowing access to particular IP addresses that would normally be blocked. For example &quot;127.0.0.1 ::1&quot; allows access to localhost (both IPV4 and IPV6). To allow access to all IP addresses, use &quot;all&quot;</dd> 
 
<dd>Think very carefully before changing this; there are security implications. Anyone who can get a commit into your git-annex repository could <b>git annex addurl</b> an url on a private server, possibly causing it to be downloaded into your repository and transferred to other remotes, exposing its content.</dd> 
 
<dd>Note that, since the interfaces of curl and yt-dlp do not allow these IP address restrictions to be enforced, curl and yt-dlp will never be used unless annex.security.allowed-ip-addresses=all.</dd> 
 
<dd>To allow accessing local or private IP addresses on only specific ports, use the syntax &quot;[addr]:port&quot;. For example, &quot;[127.0.0.1]:80 [127.0.0.1]:443 [::1]:80 [::1]:443&quot; allows localhost on the http ports only.</dd> 
<dt><b>annex.security.allowed-http-addresses</b></dt> 
<dd>Old name for annex.security.allowed-ip-addresses. If set, this is treated the same as having annex.security.allowed-ip-addresses set.</dd> 
<dt><b>annex.security.allow-unverified-downloads</b></dt> 
<dd>For security reasons, git-annex refuses to download content from most special remotes when it cannot check a hash to verify that the correct content was downloaded. This particularly impacts downloading the content of URL or WORM keys, which lack hashes.</dd> 
 
<dd>The best way to avoid problems due to this is to migrate files away from such keys, before their content reaches a special remote. See git-annex-migrate(1).</dd> 
 
<dd>When the content is only available from a special remote, you can use this configuration to force git-annex to download it. But you do so at your own risk, and it's very important you read and understand the information below first!</dd> 
 
<dd>Downloading unverified content from encrypted special remotes is prevented, because the special remote could send some other encrypted content than what you expect, causing git-annex to decrypt data that you never checked into git-annex, and risking exposing the decrypted data to any non-encrypted remotes you send content to.</dd> 
 
<dd>Downloading unverified content from (non-encrypted) external special remotes is prevented, because they could follow http redirects to web servers on localhost or on a private network, or in some cases to a file:/// url.</dd> 
 
<dd>If you decide to bypass this security check, the best thing to do is to only set it temporarily while running the command that gets the file. The value to set the config to is &quot;ACKTHPPT&quot;. For example:</dd> 
 
<dd>git -c annex.security.allow-unverified-downloads=ACKTHPPT annex get myfile</dd> 
 
<dd>It would be a good idea to check that it downloaded the file you expected, too.</dd> 
<dt><b>remote.&lt;name&gt;.annex-security-allow-unverified-downloads</b></dt> 
<dd>Per-remote configuration of annex.security.allow-unverified-downloads.</dd> 
<dt><b>annex.security.allowed-compute-programs</b></dt> 
<dd>This is a space separated list of compute programs eg &quot;git-annex-compute-foo git-annex-compute-bar&quot;. Listing a compute program here allows compute special remotes that use that program to be enabled by <b>git-annex enableremote</b> or autoenabled.</dd>
</dl> <h2>CONFIGURATION OF ASSISTANT</h2>
<dl> 
<dt><b>annex.delayadd</b></dt> 
 
 
<dd>Makes the watch and assistant commands delay for the specified number of seconds before adding a newly created file to the annex. Normally this is not needed, because they already wait for all writers of the file to close it.</dd> 
 
<dd>Note that this only delays adding files created while the daemon is running. Changes made when it is not running will be added immediately the next time it is started up.</dd> 
<dt><b>annex.expireunused</b></dt> 
<dd>Controls what the assistant does about unused file contents that are stored in the repository.</dd> 
 
<dd>The default is <b>false</b>, which causes all old and unused file contents to be retained, unless the assistant is able to move them to some other repository (such as a backup repository).</dd> 
 
<dd>Can be set to a time specification, like &quot;7d&quot; or &quot;1m&quot;, and then file contents that have been known to be unused for a week or a month will be deleted.</dd> 
<dt><b>annex.fscknudge</b></dt> 
<dd>When set to false, prevents the webapp from reminding you when using repositories that lack consistency checks.</dd> 
<dt><b>annex.autoupgrade</b></dt> 
<dd>When set to ask (the default), the webapp will check for new versions and prompt if they should be upgraded to. When set to true, automatically upgrades without prompting (on some supported platforms). When set to false, disables any upgrade checking.</dd> 
 
<dd>Note that upgrade checking is only done when git-annex is installed from one of the prebuilt images from its website. This does not bypass e.g., a Linux distribution's own upgrade handling code.</dd> 
 
<dd>This setting also controls whether to restart the git-annex assistant when the git-annex binary is detected to have changed. That is useful no matter how you installed git-annex.</dd> 
<dt><b>annex.autocommit</b></dt> 
<dd>Set to false to prevent the <b>git-annex assistant</b>, <b>git-annex assist</b>, and <b>git-annex sync</b> from automatically committing changes to files in the repository.</dd> 
 
<dd>To configure the behavior in all clones of the repository, this can be set in git-annex-config(1).</dd> 
<dt><b>annex.startupscan</b></dt> 
<dd>Set to false to prevent the git-annex assistant from scanning the repository for new and changed files on startup. This will prevent it from noticing changes that were made while it was not running, but can be a useful performance tweak for a large repository.</dd> 
<dt><b>annex.listen</b></dt> 
<dd>Configures which IP address the webapp listens on. The default is localhost. Can be either an IP address, or a hostname that resolves to the desired address.</dd> 
<dt><b>annex.port</b></dt> 
<dd>Configures which port address the webapp listens on. The default is to pick an unused port.</dd>
</dl> <h2>CONFIGURATION VIA .gitattributes</h2>
<p>The key-value backend used when adding a new file to the annex can be configured on a per-file-type basis via <b>.gitattributes</b> files. In the file, the <b>annex.backend</b> attribute can be set to the name of the backend to use. (See git-annex-backends(1) for information about available backends.) For example, this here's how to use the WORM backend by default, but the SHA256E backend for ogg files:</p>
<p> <br/> * annex.backend=WORM <br/> *.ogg annex.backend=SHA256E</p>
<p>There is a annex.largefiles attribute, which is used to configure which files are large enough to be added to the annex. Since attributes cannot contain spaces, it is difficult to use for more complex annex.largefiles settings. Setting annex.largefiles in git-annex-config(1) is an easier way to configure it across all clones of the repository. See git-annex-matching-expression(1) for details on the syntax.</p>
<p>The numcopies and mincopies settings can also be configured on a per-file-type basis via the <b>annex.numcopies</b> and <b>annex.mincopies</b> attributes in <b>.gitattributes</b> files. This overrides other settings. For example, this makes two copies be needed for wav files and 3 copies for flac files:</p>
<p> <br/> *.wav annex.numcopies=2 <br/> *.flac annex.numcopies=3</p>
<p>These settings are honored by git-annex whenever it's operating on a matching file. However, when using --all, --unused, or --key to specify keys to operate on, git-annex is operating on keys and not files, so will not honor the settings from .gitattributes. For this reason, the git annex numcopies<b> and </b>git annex mincopies commands are useful to configure a global default.</p>
<p>Also note that when using views, only the toplevel .gitattributes file is preserved in the view, so other settings in other files won't have any effect.</p> <h2>EXIT STATUS</h2>
<p>git-annex itself will exit 0 on success and 1 on failure, unless the <b>--size-limit</b> or <b>--time-limit</b> option is hit, in which case it exits 101.</p>
<p>A few git-annex subcommands have other exit statuses used to indicate specific problems, which are documented on their individual man pages.</p> <h2>ENVIRONMENT</h2>
<p>These environment variables are used by git-annex when set:</p>
<dl> 
<dt><b>GIT_WORK_TREE</b>, <b>GIT_DIR</b></dt> 
<dd>Handled the same as they are by git, see <a href="/docs/linux/man/1-git/">git</a>(1)</dd> 
<dt><b>GIT_SSH</b>, <b>GIT_SSH_COMMAND</b></dt> 
<dd>Handled similarly to the same as described in <a href="/docs/linux/man/1-git/">git</a>(1). The one difference is that git-annex will sometimes pass an additional &quot;-n&quot; parameter to these, as the first parameter, to prevent ssh from reading from stdin. Since that can break existing uses of these environment variables that don't expect the extra parameter, you will need to set <b>GIT_ANNEX_USE_GIT_SSH=1</b> to make git-annex support these.</dd> 
 
<dd>Note that setting either of these environment variables prevents git-annex from automatically enabling ssh connection caching (see <b>annex.sshcaching</b>), so it will slow down some operations with remotes over ssh. It's up to you to enable ssh connection caching if you need it; see ssh's documentation.</dd> 
 
<dd>Also, <b>annex.ssh-options</b> and <b>remote.&lt;name&gt;.annex-ssh-options</b> won't have any effect when these envionment variables are set.</dd> 
 
<dd>Usually it's better to configure any desired options through your ~/.ssh/config file, or by setting <b>annex.ssh-options</b>.</dd> 
<dt><b>GIT_ANNEX_VECTOR_CLOCK</b></dt> 
<dd>Normally git-annex timestamps lines in the log files committed to the git-annex branch. Setting this environment variable to a number will make git-annex use that (or a larger number) rather than the current number of seconds since the UNIX epoch. Note that decimal seconds are supported.</dd> 
 
<dd>This is only provided for advanced users who either have a better way to tell which commit is current than the local clock, or who need to avoid embedding timestamps for policy reasons.</dd> 
<dt>Some special remotes use additional environment variables</dt> 
<dd>for authentication etc. For example, <b>AWS_ACCESS_KEY_ID</b> and <b>GIT_ANNEX_P2P_AUTHTOKEN</b>. See special remote documentation.</dd>
</dl> <h2>FILES</h2>
<p>These files are used by git-annex:</p>
<p><b>.git/annex/objects/</b> in your git repository contains the annexed file contents that are currently available. Annexed files in your git repository symlink to that content.</p>
<p><b>.git/annex/</b> in your git repository contains other run-time information used by git-annex.</p>
<p><b>~/.config/git-annex/autostart</b> is a list of git repositories to start the git-annex assistant in.</p> <h2>SEE ALSO</h2>
<p>More git-annex documentation is available on its web site, &lt;https://git-annex.branchable.com/&gt;</p>
<p>If git-annex is installed from a package, a copy of its documentation should be included, in, for example, <b>/usr/share/doc/git-annex/</b>.</p>
<dl> 
<dt><a href="/docs/linux/man/1-git-annex-shell/">git-annex-shell</a>(1)</dt> 
 
<dt>git-remote-annex(1)</dt> 
 
<dt>git-remote-tor-annex(1)</dt> 

</dl> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
<p>&lt;https://git-annex.branchable.com/&gt;</p>

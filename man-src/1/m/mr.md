---

title: "mr(1)"
name: "mr"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mr/"
description: "mr – a tool to manage all your version control repos"
---

<p>mr – a tool to manage all your version control repos</p> <h2>SYNOPSIS</h2>
<p>mr [options] checkout</p><p>mr [options] update</p><p>mr [options] status</p><p>mr [options] clean [-f]</p><p>mr [options] commit [-m "message"]</p><p>mr [options] record [-m "message"]</p><p>mr [options] fetch</p><p>mr [options] push</p><p>mr [options] diff</p><p>mr [options] log</p><p>mr [options] grep pattern</p><p>mr [options] run command [param ...]</p><p>mr [options] bootstrap src [directory]</p><p>mr [options] register [repository]</p><p>mr [options] config section ["setting=[value]" ...]</p><p>mr [options] action [params ...]</p><p>mr [options] [online|offline]</p><p>mr [options] remember action [params ...]</p><h2>DESCRIPTION</h2>
<p><b>mr</b> is a tool to manage all your version control repos. It can checkout, update, or perform other actions on a set of repositories as if they were one combined repository. It supports any combination of Subversion, git, cvs, mercurial, bzr, darcs, fossil and veracity repositories, and support for other version control systems can easily be added.</p>
<p><b>mr</b> cds into and operates on all registered repositories at or below your working directory. Or, if you are in a subdirectory of a repository that contains no other registered repositories, it will stay in that directory, and work on only that repository,</p>
<p><b>mr</b> is configured by .mrconfig files, which list the repositories. It starts by reading the .mrconfig file in your home directory, and this can in turn chain load .mrconfig files from repositories. It also automatically looks for a .mrconfig file in the current directory, or in one of its parent directories.</p>
<p>These predefined commands should be fairly familiar to users of any version control system:</p>
<dl> 
<dt>checkout (or co)</dt> 
<dd>Checks out any repositories that are not already checked out.</dd> 
<dt>update</dt> 
<dd>Updates each repository from its configured remote repository. <p>If a repository isn't checked out yet, it will first check it out.</p> </dd> 
<dt>status</dt> 
<dd>Displays a status report for each repository, showing what uncommitted changes are present in the repository. For distributed version control systems, also shows unpushed local branches.</dd> 
<dt>clean</dt> 
<dd>Print ignored files, untracked files and other cruft in the working directory. <p>The optional -f parameter allows removing the files as well as printing them.</p> </dd> 
<dt>commit (or ci)</dt> 
<dd>Commits changes to each repository. (By default, changes are pushed to the remote repository too, when using distributed systems like git. If you don't like this default, you can change it in your .mrconfig, or use record instead.) <p>The optional -m parameter allows specifying a commit message.</p> </dd> 
<dt>record</dt> 
<dd>Records changes to the local repository, but does not push them to the remote repository. Only supported for distributed version control systems. <p>The optional -m parameter allows specifying a commit message.</p> </dd> 
<dt>fetch</dt> 
<dd>Fetches from each repository's remote repository, but does not update the working copy. Only supported for some distributed version control systems.</dd> 
<dt>push</dt> 
<dd>Pushes committed local changes to the remote repository. A no-op for centralized version control systems.</dd> 
<dt>diff</dt> 
<dd>Show a diff of uncommitted changes.</dd> 
<dt>log</dt> 
<dd>Show the commit log.</dd> 
<dt>grep pattern</dt> 
<dd>Searches for a pattern in each repository using the grep subcommand. Uses ack or ack-grep on VCS that do not have their own. Ignores the return value from grep subcommands so that you can use &quot;mr -m grep foo&quot; and not get output in non-matching repositories.</dd> 
<dt>run command [param ...]</dt> 
<dd>Runs the specified command in each repository.</dd>
</dl>
<p>These commands are also available:</p>
<dl> 
<dt>bootstrap src [directory]</dt> 
<dd>Causes mr to retrieve the source &quot;src&quot; and use it as a .mrconfig file to checkout the repositories listed in it, into the specified directory. <p><b>mr</b> understands several types of sources:</p> </dd>
</dl> <dl> 
<dt>URL for curl</dt> 
<dd>&quot;src&quot; may be an URL understood by <b>curl</b>.</dd> 
<dt>copy via ssh</dt> 
<dd>To use <b>scp</b> to download, the &quot;src&quot; may have the form &quot;ssh://[user@]host:file&quot;.</dd> 
<dt>local file</dt> 
<dd>You can retrieve the config file by other means and pass its <b>path</b> as &quot;src&quot;.</dd> 
<dt>standard input</dt> 
<dd>If source &quot;src&quot; consists in a single dash &quot;-&quot;, config file is read from standard input.</dd>
</dl> <p>The directory will be created if it does not exist. If no directory is specified, the current directory will be used.</p>
<p>As a special case, if source &quot;src&quot; includes a repository named &quot;.&quot;, that is checked out into the top of the specified directory.</p> <dl> 
<dt>list (or ls)</dt> 
<dd>List the repositories that mr will act on.</dd> 
<dt>register</dt> 
<dd>Register an existing repository in a mrconfig file. By default, the repository in the current directory is registered, or you can specify a directory to register. <p>The mrconfig file that is modified is chosen by either the -c option, or by looking for the closest known one at or in a parent of the current directory.</p> </dd> 
<dt>config</dt> 
<dd>Adds, modifies, removes, or prints a value from a mrconfig file. The next parameter is the name of the section the value is in. To add or modify values, use one or more instances of &quot;setting=value&quot;. Use &quot;setting=&quot; to remove a setting. Use just &quot;setting&quot; to get the value of a that setting. <p>For example, to add (or edit) a repository in src/foo:</p>  <pre>  mr config src/foo checkout=&quot;svn co svn://example.com/foo/trunk foo&quot;
    </pre> <p>To show the command that mr uses to update the repository in src/foo:</p>  <pre>  mr config src/foo update
    </pre> <p>To see the built-in library of shell functions contained in mr:</p>  <pre>  mr config DEFAULT lib
    </pre> <p>The mrconfig file that is used is chosen by either the -c option, or by looking for the closest known one at or in a parent of the current directory.</p> </dd> 
<dt>offline</dt> 
<dd>Advises mr that it is in offline mode. Any commands that fail in offline mode will be remembered, and retried when mr is told it's online.</dd> 
<dt>online</dt> 
<dd>Advices mr that it is in online mode again. Commands that failed while in offline mode will be re-run.</dd> 
<dt>remember</dt> 
<dd>Remember a command, to be run later when mr re-enters online mode. This implicitly puts mr into offline mode. The command can be any regular mr command. This is useful when you know that a command will fail due to being offline, and so don't want to run it right now at all, but just remember to run it when you go back online.</dd> 
<dt>help</dt> 
<dd>Displays this help.</dd>
</dl>
<p>Actions can be abbreviated to any unambiguous substring, so &quot;mr st&quot; is equivalent to &quot;mr status&quot;, and &quot;mr up&quot; is equivalent to &quot;mr update&quot;</p>
<p>Additional parameters can be passed to most commands, and are passed on unchanged to the underlying version control system. This is mostly useful if the repositories mr will act on all use the same version control system.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-d directory</dt> 
 
<dt>--directory directory</dt> 
<dd>Specifies the topmost directory that <b>mr</b> should work in. The default is the current working directory.</dd> 
<dt>-c mrconfig</dt> 
 
<dt>--config mrconfig</dt> 
<dd>Use the specified mrconfig file. The default is to use both <i>~/.mrconfig</i> as well as look for a <i>.mrconfig</i> file in the current directory, or in one of its parent directories.</dd> 
<dt>-f</dt> 
 
<dt>--force</dt> 
<dd>Force mr to act on repositories that would normally be skipped due to their configuration.</dd> 
<dt>--force-env</dt> 
<dd>Force mr to execute even though potentially dangerous environment variables are set.</dd> 
<dt>-v</dt> 
 
<dt>--verbose</dt> 
<dd>Be verbose.</dd> 
<dt>-m</dt> 
 
<dt>--minimal</dt> 
<dd>Minimise output. If a command fails or there is any output then the usual output will be shown.</dd> 
<dt>-q</dt> 
 
<dt>--quiet</dt> 
<dd>Be quiet. This suppresses mr's usual output, as well as any output from commands that are run (including stderr output). If a command fails, the output will be shown.</dd> 
<dt>-k</dt> 
 
<dt>--insecure</dt> 
<dd>Accept untrusted SSL certificates when bootstrapping.</dd> 
<dt>-s</dt> 
 
<dt>--stats</dt> 
<dd>Expand the statistics line displayed at the end to include information about exactly which repositories failed and were skipped, if any.</dd> 
<dt>-i</dt> 
 
<dt>--interactive</dt> 
<dd>Interactive mode. If a repository fails to be processed, a subshell will be started which you can use to resolve or investigate the problem. Exit the subshell to continue the mr run.</dd> 
<dt>-n [number]</dt> 
 
<dt>--no-recurse [number]</dt> 
<dd>If no number if specified, just operate on the repository for the current directory, do not recurse into deeper repositories. <p>If a number is specified, will recurse into repositories at most that many subdirectories deep. For example, with -n 2 it would recurse into ./src/foo, but not ./src/packages/bar.</p> </dd> 
<dt>-j [number]</dt> 
 
<dt>--jobs [number]</dt> 
<dd>Run the specified number of jobs in parallel, or an unlimited number of jobs with no number specified. This can greatly speed up operations such as updates. It is not recommended for interactive operations. <p>Note that running more than 10 jobs at a time is likely to run afoul of ssh connection limits. Running between 3 and 5 jobs at a time will yield a good speedup in updates without loading the machine too much.</p> </dd> 
<dt>--cache</dt> 
<dd>Saves the command output and return values to files in the <i>~/.mrcache/</i> directory tree after executing each command. <p>Ignored when being run from subdirs of a repo unless --top is enabled.</p> <p>This is used by the &quot;cache-mr-status.sh&quot; shell extension.</p> </dd> 
<dt>--cached</dt> 
<dd>For repos where the cache is populated, prints the cached output instead of executing the commands. For repos with an unpopulated cache, executes the commands and stores output into the cache. <p>Ignored when being run from subdirs of a repo unless --top is enabled.</p> <p>This is most useful when the &quot;cache-mr-status.sh&quot; shell extension is enabled.</p> </dd> 
<dt>--uncache</dt> 
<dd>For repos where the cache is populated, remove the cached output before executing any commands. <p>This may be useful to users of the &quot;cache-mr-status.sh&quot; shell extension.</p> </dd> 
<dt>--top</dt> 
<dd>When being run from subdirs of a repo, change directory to the top of the repo before running any commands. <p>This is used by the &quot;cache-mr-status.sh&quot; shell extension.</p> </dd> 
<dt>-t</dt> 
 
<dt>--trust-all</dt> 
<dd>Trust all mrconfig files even if they are not listed in <i>~/.mrtrust</i>. Use with caution.</dd> 
<dt>-p</dt> 
 
<dt>--path</dt> 
<dd>This obsolete flag is ignored.</dd>
</dl> <h2>MRCONFIG FILES</h2>
<p>Here is an example <i>.mrconfig</i> file:</p>

<pre>  [src]
  checkout = svn checkout svn://svn.example.com/src/trunk src
  chain = true
  [src/linux-2.6]
  checkout = git clone git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux-2.6.git &amp;&amp;
        cd linux-2.6 &amp;&amp;
        git checkout -b mybranch origin/master
</pre>
<p>The <i>.mrconfig</i> file uses a variant of the INI file format. Lines starting with &quot;#&quot; are comments. Values can be continued to the following line by indenting the line with whitespace.</p>
<p>The &quot;DEFAULT&quot; section allows setting default values for the sections that come after it.</p>
<p>The &quot;ALIAS&quot; section allows adding aliases for actions. Each setting is an alias, and its value is the action to use.</p>
<p>All other sections add repositories. The section header specifies the directory where the repository is located. This is relative to the directory that contains the mrconfig file, but you can also choose to use absolute paths. (Note that you can use environment variables in section names; they will be passed through the shell for expansion. For example, &quot;[$HOSTNAME]&quot;, or &quot;[${HOSTNAME}foo]&quot;).</p>
<p>Within a section, each setting defines a shell command to run to handle a given action. mr contains default handlers for &quot;update&quot;, &quot;status&quot;, &quot;commit&quot;, and other standard actions.</p>
<p>Normally you only need to specify what to do for &quot;checkout&quot;. Here you specify the command to run in order to create a checkout of the repository. The command will be run in the parent directory, and must create the repository's directory. So use &quot;git clone&quot;, &quot;svn checkout&quot;, &quot;bzr branch&quot; or &quot;bzr checkout&quot; (for a bound branch), etc.</p>
<p>Note that these shell commands are run in a &quot;set -e&quot; shell environment, where any additional parameters you pass are available in $@. All commands other than &quot;checkout&quot; are run inside the repository, though not necessarily at the top of it.</p>
<p>The &quot;MR_REPO&quot; environment variable is set to the path to the top of the repository. (For the &quot;register&quot; action, &quot;MR_REPO&quot; is instead set to the basename of the directory that should be created when checking the repository out.)</p>
<p>The &quot;MR_CONFIG&quot; environment variable is set to the .mrconfig file that defines the repo being acted on, or, if the repo is not yet in a config file, the <i>.mrconfig</i> file that should be modified to register the repo.</p>
<p>The &quot;MR_ACTION&quot; environment variable is set to the command being run (update, checkout, etc).</p>
<p>A few settings have special meanings:</p>
<dl> 
<dt>skip</dt> 
<dd>If &quot;skip&quot; is set and its command returns true, then <b>mr</b> will skip acting on that repository. The command is passed the action name in $1. <p>Here are two examples. The first skips the repo unless mr is run by joey. The second uses the hours_since function (included in mr's built-in library) to skip updating the repo unless it's been at least 12 hours since the last update.</p>  <pre>  [mystuff]
  checkout = ...
  skip = test `whoami` != joey
  [linux]
  checkout = ...
  skip = [ &quot;$1&quot; = update ] &amp;&amp; ! hours_since &quot;$1&quot; 12
    </pre> <p>Another way to use skip is for a lazy checkout. This makes mr skip operating on a repo unless it already exists. To enable the repo, you have to explicitly check it out (using &quot;mr --force -d foo checkout&quot;).</p>  <pre>  [foo]
  checkout = ...
  skip = lazy
    </pre> </dd> 
<dt>order</dt> 
<dd>The &quot;order&quot; setting can be used to override the default ordering of repositories. The default order value is 10. Use smaller values to make repositories be processed earlier, and larger values to make repositories be processed later. <p>Note that if a repository is located in a subdirectory of another repository, ordering it to be processed earlier is not recommended.</p> </dd> 
<dt>chain</dt> 
<dd>If &quot;chain&quot; is set and its command returns true, then <b>mr</b> will try to load a <i>.mrconfig</i> file from the root of the repository.</dd> 
<dt>include</dt> 
<dd>If &quot;include&quot; is set, its command is ran, and should output additional mrconfig file content. The content is included as if it were part of the including file. <p>Unlike everything else, &quot;include&quot; does not need to be placed within a section.</p> <p><b>mr</b> ships several libraries that can be included to add support for additional version control type things (unison, git-svn, git-fake-bare, git-subtree). To include them all, you could use:</p>  <pre>  include = cat /usr/share/mr/*
    </pre> <p>See the individual files for details.</p> </dd> 
<dt>deleted</dt> 
<dd>If &quot;deleted&quot; is set and its command returns true, then <b>mr</b> will treat the repository as deleted. It won't ever actually delete the repository, but it will warn if it sees the repository's directory. This is useful when one mrconfig file is shared among multiple machines, to keep track of and remember to delete old repositories.</dd> 
<dt>lib</dt> 
<dd>The &quot;lib&quot; setting can contain some shell code that will be run before each command, this can be a useful way to define shell functions for other commands to use. <p>Unlike most other settings, this can be specified multiple times, in which case the chunks of shell code are accumulatively concatenated together.</p> </dd> 
<dt>fixups</dt> 
<dd>If &quot;fixups&quot; is set, its command is run whenever a repository is checked out, or updated. This provides an easy way to do things like permissions fixups, or other tweaks to the repository content, whenever the repository is changed.</dd> 
<dt>jobs</dt> 
<dd>If &quot;jobs&quot; is set, run the specified number of jobs in parallel. This can greatly speed up operations such as updates. <p>Note that running more than 10 jobs at a time is likely to run afoul of ssh connection limits. Running between 3 and 5 jobs at a time will yield a good speedup in updates without loading the machine too much.</p> </dd> 
<dt>VCS_action</dt> 
<dd>When looking for a command to run for a given action, mr first looks for a setting with the same name as the action. If that is not found, it looks for a setting named &quot;VCS_action&quot; (substituting in the name of the version control system and the action). If that is not found, it looks for a setting named &quot;action_default&quot; (substituting in the name of the action). <p>Internally, mr has settings for &quot;git_update&quot;, &quot;svn_update&quot;, etc. To change the action that is performed for a given version control system, you can override these VCS specific actions. To add a new version control system, you can just add VCS specific actions for it.</p> </dd> 
<dt>pre_ and post_</dt> 
<dd>If &quot;pre_action&quot; is set, its command is run before mr performs the specified action. Similarly, &quot;post_action&quot; commands are run after mr successfully performs the specified action. For example, &quot;pre_commit&quot; is run before committing; &quot;post_update&quot; is run after updating.</dd> 
<dt>_prepend</dt> 
<dd>Any setting can be suffixed with &quot;_prepend&quot;, to prepend an additional value to the existing value of the setting. A line ending is added between the additional value and the existing value. In this way, actions can be constructed accumulatively. <p>This is useful for applying modifier commands such as nice, ionice or nocache. To apply modifier commands, ensure you end this suffix with a shell line continuation character (the backslash &quot;\&quot; in most shells) so that the line ending added by this suffix is ignored.</p> </dd> 
<dt>_append</dt> 
<dd>Any setting can be suffixed with &quot;_append&quot;, to append an additional value to the existing value of the setting. Line endings are added at the end of the existing value and after the additional value. In this way, actions can be constructed accumulatively.</dd> 
<dt>_default</dt> 
<dd>Any setting can be suffixed with &quot;_default&quot;, to set the value for the setting when a VCS-specific setting cannot be found. This is mostly for making actions do nothing for most VCS actions by setting action_default to &quot;true&quot; and then setting the action for each VCS that has the action. <p>This is used by the mr &quot;upgrade&quot; extension.</p> </dd> 
<dt>VCS_test</dt> 
<dd>The name of the version control system is itself determined by running each defined &quot;VCS_test&quot; action, until one succeeds.</dd>
</dl> <h2>UNTRUSTED MRCONFIG FILES</h2>
<p>Since mrconfig files can contain arbitrary shell commands, they can do anything. This flexibility is good, but it also allows a malicious mrconfig file to delete your whole home directory. Such a file might be contained inside a repository that your main <i>~/.mrconfig</i> checks out. To avoid worries about evil commands in a mrconfig file, mr defaults to reading all mrconfig files other than the main <i>~/.mrconfig</i> in untrusted mode. In untrusted mode, mrconfig files are limited to running only known safe commands (like &quot;git clone&quot;) in a carefully checked manner.</p>
<p>To configure mr to trust other mrconfig files, list them in <i>~/.mrtrust</i>. One mrconfig file should be listed per line. Either the full pathname should be listed, or the pathname can start with <i>~/</i> to specify a file relative to your home directory.</p> <h2>OFFLINE LOG FILE</h2>
<p>The <i>~/.mrlog</i> file contains commands that mr has remembered to run later, due to being offline. You can delete or edit this file to remove commands, or even to add other commands for 'mr online' to run. If the file is present, mr assumes it is in offline mode.</p> <h2>EXTENSIONS</h2>
<p>mr can be extended to support things such as unison and git-svn. Some files providing such extensions are available in <i>/usr/share/mr/</i>. Some files providing mr shell extensions are in <i>/usr/share/mr.sh/</i>. See the documentation in the files for details about using them.</p> <h2>EXIT STATUS</h2>
<p>mr returns nonzero if a command failed in any of the repositories.</p> <h2>AUTHOR</h2>
<p>Copyright 2007-2011 Joey Hess &lt;joey@kitenet.net&gt;</p>
<p>Licensed under the GNU GPL version 2 or higher.</p>
<p>&lt;https://myrepos.branchable.com/&gt;</p>

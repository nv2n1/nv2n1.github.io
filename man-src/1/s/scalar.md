---
title: "scalar(1)"
name: "scalar"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scalar/"
description: "scalar – A tool for managing large Git repositories"
---

<p>scalar – A tool for managing large Git repositories</p> <h2>SYNOPSIS</h2>
<pre><code>scalar clone [--single-branch] [--branch &lt;main-branch&gt;] [--full-clone]
        [--[no-]src] [--[no-]tags] [--[no-]maintenance] &lt;url&gt; [&lt;enlistment&gt;]
scalar list
scalar register [--[no-]maintenance] [&lt;enlistment&gt;]
scalar unregister [&lt;enlistment&gt;]
scalar run ( all | config | commit-graph | fetch | loose-objects | pack-files ) [&lt;enlistment&gt;]
scalar reconfigure [--maintenance=(enable|disable|keep)] [ --all | &lt;enlistment&gt; ]
scalar diagnose [&lt;enlistment&gt;]
scalar delete &lt;enlistment&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Scalar is a repository management tool that optimizes Git for use in large repositories. Scalar improves performance by configuring advanced Git settings, maintaining repositories in the background, and helping to reduce data sent across the network.</p>
<p>An important Scalar concept is the enlistment: this is the top-level directory of the project. It usually contains the subdirectory <b>src/</b> which is a Git worktree. This encourages the separation between tracked files (inside <b>src/</b>) and untracked files, such as build artifacts (outside <b>src/</b>). When registering an existing Git worktree with Scalar whose name is not <b>src</b>, the enlistment will be identical to the worktree.</p>
<p>The <b>scalar</b> command implements various subcommands, and different options depending on the subcommand. With the exception of <b>clone</b>, <b>list</b> and <b>reconfigure</b> <b>--all</b>, all subcommands expect to be run in an enlistment.</p>
<p>The following options can be specified <i>before</i> the subcommand:</p>
<p>-C &lt;directory&gt;</p>
<p>Before running the subcommand, change the working directory. This option imitates the same option of <b><a href="/docs/linux/man/1-git/">git</a></b>(1).</p>
<p>-c &lt;key&gt;=&lt;value&gt;</p>
<p>For the duration of running the specified subcommand, configure this setting. This option imitates the same option of <b><a href="/docs/linux/man/1-git/">git</a></b>(1).</p> <h2>COMMANDS</h2> <h3>Clone</h3>
<p>clone [&lt;options&gt;] &lt;url&gt; [&lt;enlistment&gt;]</p>
<p>Clones the specified repository, similar to <b><a href="/docs/linux/man/1-git-clone/">git-clone</a></b>(1). By default, only commit and tree objects are cloned. Once finished, the worktree is located at <i>&lt;enlistment&gt;</i><b>/src</b>.</p><p>The sparse-checkout feature is enabled (except when run with <b>--full-clone</b>) and the only files present are those in the top-level directory. Use <b>git</b> <b>sparse-checkout</b> <b>set</b> to expand the set of directories you want to see, or <b>git</b> <b>sparse-checkout</b> <b>disable</b> to expand to all files (see <b><a href="/docs/linux/man/1-git-sparse-checkout/">git-sparse-checkout</a></b>(1) for more details). You can explore the subdirectories outside your sparse-checkout by using <b>git</b> <b>ls-tree</b> <b>HEAD</b>[<b>:</b><i>&lt;directory&gt;</i>].</p> <p>-b &lt;name&gt;, --branch &lt;name&gt;</p>
<p>Instead of checking out the branch pointed to by the cloned repository’s HEAD, check out the <i>&lt;name&gt;</i> branch instead.</p>
<p>--single-branch, --no-single-branch</p>
<p>Clone only the history leading to the tip of a single branch, either specified by the <b>--branch</b> option or the primary branch remote’s <b>HEAD</b> points at.</p><p>Further fetches into the resulting repository will only update the remote-tracking branch for the branch this option was used for the initial cloning. If the HEAD at the remote did not point at any branch when <b>--single-branch</b> clone was made, no remote-tracking branch is created.</p> <p>--src, --no-src</p>
<p>By default, <b>scalar</b> <b>clone</b> places the cloned repository within a <i>&lt;entlistment&gt;</i><b>/src</b> directory. Use <b>--no-src</b> to place the cloned repository directly in the <i>&lt;enlistment&gt;</i> directory.</p>
<p>--tags, --no-tags</p>
<p>By default, <b>scalar</b> <b>clone</b> will fetch the tag objects advertised by the remote and future <b>git</b> <b>fetch</b> commands will do the same. Use <b>--no-tags</b> to avoid fetching tags in <b>scalar</b> <b>clone</b> and to configure the repository to avoid fetching tags in the future. To fetch tags after cloning with <b>--no-tags</b>, run <b>git</b> <b>fetch</b> <b>--tags</b>.</p>
<p>--full-clone, --no-full-clone</p>
<p>A sparse-checkout is initialized by default. This behavior can be turned off via <b>--full-clone</b>.</p>
<p>--maintenance, --no-maintenance</p>
<p>By default, <b>scalar</b> <b>clone</b> configures the enlistment to use Git’s background maintenance feature. Use the <b>--no-maintenance</b> to skip this configuration.</p> <h3>List</h3>
<p>list</p>
<p>List enlistments that are currently registered by Scalar. This subcommand does not need to be run inside an enlistment.</p> <h3>Register</h3>
<p>register [&lt;enlistment&gt;]</p>
<p>Adds the enlistment’s repository to the list of registered repositories and starts background maintenance. If <i>&lt;enlistment&gt;</i> is not provided, then the enlistment associated with the current working directory is registered.</p><p>Note: when this subcommand is called in a worktree that is called <b>src/</b>, its parent directory is considered to be the Scalar enlistment. If the worktree is <i>not</i> called <b>src/</b>, it itself will be considered to be the Scalar enlistment.</p> <p>--maintenance, --no-maintenance</p>
<p>By default, <b>scalar</b> <b>register</b> configures the enlistment to use Git’s background maintenance feature. Use the <b>--no-maintenance</b> to skip this configuration. This does not disable any maintenance that may already be enabled in other ways.</p> <h3>Unregister</h3>
<p>unregister [&lt;enlistment&gt;]</p>
<p>Remove the specified repository from the list of repositories registered with Scalar and stop the scheduled background maintenance.</p> <h3>Run</h3>
<p>scalar run ( all | config | commit-graph | fetch | loose-objects | pack-files ) [&lt;enlistment&gt;]</p>
<p>Run the given maintenance task (or all tasks, if <b>all</b> was specified). Except for <b>all</b> and <b>config</b>, this subcommand simply hands off to <b><a href="/docs/linux/man/1-git-maintenance/">git-maintenance</a></b>(1) (mapping <b>fetch</b> to <b>prefetch</b> and <b>pack-files</b> to <b>incremental-repack</b>).</p><p>These tasks are run automatically as part of the scheduled maintenance, as soon as the repository is registered with Scalar. It should therefore not be necessary to run this subcommand manually.</p>
<p>The <b>config</b> task is specific to Scalar and configures all those opinionated default settings that make Git work more efficiently with large repositories. As this task is run as part of <b>scalar</b> <b>clone</b> automatically, explicit invocations of this task are rarely needed.</p> <h3>Reconfigure</h3>
<p>After a Scalar upgrade, or when the configuration of a Scalar enlistment was somehow corrupted or changed by mistake, this subcommand allows to reconfigure the enlistment.</p>
<p>--all</p>
<p>When <b>--all</b> is specified, reconfigure all enlistments currently registered with Scalar by the <b>scalar.repo</b> config key. Use this option after each upgrade to get the latest features.</p>
<p>--maintenance=(enable|disable|keep)</p>
<p>By default, Scalar configures the enlistment to use Git’s background maintenance feature; this is the same as using the ‘enable` value for this option. Use the <b>disable</b> value to remove each considered enlistment from background maintenance. Use `keep’ to leave the background maintenance configuration untouched for these repositories.</p> <h3>Diagnose</h3>
<p>diagnose [&lt;enlistment&gt;]</p>
<p>When reporting issues with Scalar, it is often helpful to provide the information gathered by this command, including logs and certain statistics describing the data shape of the current enlistment.</p><p>The output of this command is a <b>.zip</b> file that is written into a directory adjacent to the worktree in the <b>src</b> directory.</p> <h3>Delete</h3>
<p>delete &lt;enlistment&gt;</p>
<p>This subcommand lets you delete an existing Scalar enlistment from your local file system, unregistering the repository.</p> <h2>RECOMMENDED CONFIG VALUES</h2>
<p>As part of both <b>scalar</b> <b>clone</b> and <b>scalar</b> <b>register</b>, certain Git config values are set to optimize for large repositories or cross-platform support. These options are updated in new Git versions according to the best known advice for large repositories, and users can get the latest recommendations by running <b>scalar</b> <b>reconfigure</b> [<b>--all</b>].</p>
<p>This section lists justifications for the config values that are set in the latest version.</p>
<p>am.keepCR=true</p>
<p>This setting is important for cross-platform development across Windows and non-Windows platforms and keeping carriage return (<b>\r</b>) characters in certain workflows.</p>
<p>commitGraph.changedPaths=true</p>
<p>This setting helps the background maintenance steps that compute the serialized commit-graph to also store changed-path Bloom filters. This accelerates file history commands and allows users to automatically benefit without running a foreground command.</p>
<p>commitGraph.generationVersion=1</p>
<p>While the preferred version is 2 for performance reasons, existing users that had version 1 by default will need special care in upgrading to version 2. This is likely to change in the future as the upgrade story solidifies.</p>
<p>core.autoCRLF=false</p>
<p>This removes the transformation of worktree files to add CRLF line endings when only LF line endings exist. This is removed for performance reasons. Repositories that use tools that care about CRLF line endings should commit the necessary files with those line endings instead.</p>
<p>core.logAllRefUpdates=true</p>
<p>This enables the reflog on all branches. While this is a performance cost for large repositories, it is frequently an important data source for users to get out of bad situations or to seek support from experts.</p>
<p>core.safeCRLF=false</p>
<p>Similar to <b>core.autoCRLF=false</b>, this disables checks around whether the CRLF conversion is reversible. This is a performance improvement, but can be dangerous if <b>core.autoCRLF</b> is reenabled by the user.</p>
<p>credential.https://dev.azure.com.useHttpPath=true</p>
<p>This setting enables the <b>credential.useHttpPath</b> feature only for web URLs for Azure DevOps. This is important for users interacting with that service using multiple organizations and thus multiple credential tokens.</p>
<p>feature.experimental=false</p>
<p>This disables the &quot;experimental&quot; optimizations grouped under this feature config. The expectation is that all valuable optimizations are also set explicitly by Scalar config, and any differences are intentional. Notable differences include several bitmap-related config options which are disabled for client-focused Scalar repos.</p>
<p>feature.manyFiles=false</p>
<p>This disables the &quot;many files&quot; optimizations grouped under this feature config. The expectation is that all valuable optimizations are also set explicitly by Scalar config, and any differences are intentional.</p>
<p>fetch.showForcedUpdates=false</p>
<p>This disables the check at the end of <b>git</b> <b>fetch</b> that notifies the user if the ref update was a forced update (one where the previous position is not reachable from the latest position). This check can be very expensive in large repositories, so is disabled and replaced with an advice message. Set <b>advice.fetchShowForcedUpdates=false</b> to disable this advice message.</p>
<p>fetch.unpackLimit=1</p>
<p>This setting prevents Git from unpacking packfiles into loose objects as they are downloaded from the server. The default limit of 100 was intended as a way to prevent performance issues from too many packfiles, but Scalar uses background maintenance to group packfiles and cover them with a multi-pack-index, removing this issue.</p>
<p>fetch.writeCommitGraph=false</p>
<p>This config setting was created to help users automatically update their commit-graph files as they perform fetches. However, this takes time from foreground fetches and pulls and Scalar uses background maintenance for this function instead.</p>
<p>gc.auto=0</p>
<p>This disables automatic garbage collection, since Scalar uses background maintenance to keep the repository data in good shape.</p>
<p>gui.GCWarning=false</p>
<p>Since Scalar disables garbage collection by setting <b>gc.auto=0</b>, the <b>git-gui</b> tool may start to warn about this setting. Disable this warning as Scalar’s background maintenance configuration makes the warning irrelevant.</p>
<p>index.skipHash=true</p>
<p>Disable computing the hash of the index contents as it is being written. This assists with performance, especially for large index files.</p>
<p>index.threads=true</p>
<p>This tells Git to automatically detect how many threads it should use when reading the index due to the default value of <b>core.preloadIndex</b>, which enables parallel index reads. This explicit setting also enables <b>index.recordOffsetTable=true</b> to speed up parallel index reads.</p>
<p>index.version=4</p>
<p>This index version adds compression to the path names, reducing the size of the index in a significant way for large repos. This is an important performance boost.</p>
<p>log.excludeDecoration=refs/prefetch/*</p>
<p>Since Scalar enables background maintenance with the <b>incremental</b> strategy, this setting avoids polluting <b>git</b> <b>log</b> output with refs stored by the background prefetch operations.</p>
<p>merge.renames=true</p>
<p>When computing merges in large repos, it is particularly important to detect renames to maximize the potential for a result that will validate correctly. Users performing merges locally are more likely to be doing so because a server-side merge (via pull request or similar) resulted in conflicts. While this is the default setting, it is set specifically to override a potential change to <b>diff.renames</b> which a user may set for performance reasons.</p>
<p>merge.stat=false</p>
<p>This disables a diff output after computing a merge. This improves performance of <b>git</b> <b>merge</b> for large repos while reducing noisy output.</p>
<p>pack.useBitmaps=false</p>
<p>This disables the use of <b>.bitmap</b> files attached to packfiles. Bitmap files are optimized for server-side use, not client-side use. Scalar disables this to avoid some performance issues that can occur if a user accidentally creates <b>.bitmap</b> files.</p>
<p>pack.usePathWalk=true</p>
<p>This enables the <b>--path-walk</b> option to <b>git</b> <b>pack-objects</b> by default. This can accelerate the computation and compression of packfiles created by <b>git</b> <b>push</b> and other repack operations.</p>
<p>receive.autoGC=false</p>
<p>Similar to <b>gc.auto</b>, this setting is disabled in preference of background maintenance.</p>
<p>status.aheadBehind=false</p>
<p>This disables the ahead/behind calculation that would normally happen during a <b>git</b> <b>status</b> command. This information is frequently ignored by users but can be expensive to calculate in large repos that receive thousands of commits per day. The calculation is replaced with an advice message that can be disabled by disabling the <b>advice.statusAheadBehind</b> config.</p>
<p>The following settings are different based on which platform is in use:</p>
<p>core.untrackedCache=(true|false)</p>
<p>The untracked cache feature is important for performance benefits on large repositories, but has demonstrated some bugs on Windows filesystems. Thus, this is set for other platforms but disabled on Windows.</p>
<p>http.sslBackend=schannel</p>
<p>On Windows, the <b>openssl</b> backend has some issues with certain types of remote providers and certificate types. Override the default setting to avoid these common problems.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-clone/">git-clone</a></b>(1), <b><a href="/docs/linux/man/1-git-maintenance/">git-maintenance</a></b>(1).</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>

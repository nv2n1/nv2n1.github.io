---

title: "fedpkg(1)"
name: "fedpkg"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fedpkg/"
description: "fedpkg – RPM Packaging utility"
---

<p> fedpkg &#8211; RPM Packaging utility</p>
<h2>SYNOPSIS</h2>
<p> <code>fedpkg</code> [ <i>global_options</i> ] <i>command</i> [ <i>command_options</i> ] [ <i>command_arguments</i> ]<br/>
 <code>fedpkg</code> <code>help</code><br/>
 <code>fedpkg</code> <i>command</i> <code>--help</code></p>
<h2>DESCRIPTION</h2>
<p> <code>fedpkg</code> is a script to interact with the RPM Packaging system.</p>
<h3>Global Options</h3>
<p>&nbsp;&nbsp;&#8211;config CONFIG, -C CONFIG<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Specify a config file to use<br/>
&nbsp;&nbsp;&#8211;dist DIST&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Override the discovered distribution<br/>
&nbsp;&nbsp;&#8211;module-name MODULE_NAME<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Override the module name. Otherwise it is discovered<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;from: Git push URL or Git URL&nbsp;(last part of path with<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;.git extension removed)&nbsp;or from name macro in spec<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;file. In that order.<br/>
&nbsp;&nbsp;&#8211;user USER&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Override the discovered user name<br/>
&nbsp;&nbsp;&#8211;password PASSWORD&nbsp;&nbsp;&nbsp;Password for Koji login<br/>
&nbsp;&nbsp;&#8211;runas RUNAS&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Run Koji commands as a different user<br/>
&nbsp;&nbsp;&#8211;path PATH&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Define the directory to work in&nbsp;(defaults to cwd)<br/>
&nbsp;&nbsp;&#8211;verbose, -v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Run with verbose debug output<br/>
&nbsp;&nbsp;&#8211;debug, -d&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Run with debug output<br/>
&nbsp;&nbsp;-q&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Run quietly only displaying errors</p>
<h2>COMMAND OVERVIEW</h2>
<dl>
<dt><code>fedpkg build [-h] [--arches [ARCHES [ARCHES &#8230;]]] [--md5] [--nowait] [--target TARGET] [--background] [--skip-nvr-check] [--skip-tag] [--scratch] [--srpm [SRPM]]</code></dt>
<dd> Request build</dd>
<dt><code>fedpkg chain-build [-h] [--arches [ARCHES [ARCHES &#8230;]]] [--md5] [--nowait] [--target TARGET] [--background] package [package &#8230;]</code></dt>
<dd> Build current package in order with other packages</dd>
<dt><code>fedpkg ci [-h] [-c] [--raw] [-t] [-m MESSAGE] [-F FILE] [-p] [-s] [files [files &#8230;]]</code></dt>
<dd> Alias for commit</dd>
<dt><code>fedpkg clean [-h] [--dry-run] [-x]</code></dt>
<dd> Remove untracked files</dd>
<dt><code>fedpkg clog [-h] [--raw]</code></dt>
<dd> Make a clog file containing top changelog entry</dd>
<dt><code>fedpkg clone [-h] [--branches] [--branch BRANCH] [--anonymous] module [clone_target]</code></dt>
<dd> Clone and checkout a module</dd>
<dt><code>fedpkg co [-h] [--branches] [--branch BRANCH] [--anonymous] module [clone_target]</code></dt>
<dd> Alias for clone</dd>
<dt><code>fedpkg commit [-h] [-c] [--raw] [-t] [-m MESSAGE] [-F FILE] [-p] [-s] [files [files &#8230;]]</code></dt>
<dd> Commit changes</dd>
<dt><code>fedpkg compile [-h] [--builddir BUILDDIR] [--arch ARCH] [--short-circuit] [--nocheck]</code></dt>
<dd> Local test rpmbuild compile</dd>
<dt><code>fedpkg container-build [-h] [--repo-url [URL [URL &#8230;]]] [--osbs-config PATH] [--instance SECTION] [--scratch] [--target TARGET] [--build-with {koji,osbs}] [--nowait]</code></dt>
<dd> build a container</dd>
<dt><code>fedpkg container-build-setup [-h] (--get-autorebuild | --set-autorebuild {true,false})</code></dt>
<dd> set options for container-build</dd>
<dt><code>fedpkg copr-build [-h] [--nowait] project</code></dt>
<dd> Build package in Copr</dd>
<dt><code>fedpkg diff [-h] [--cached] [files [files &#8230;]]</code></dt>
<dd> Show changes between commits, commit and working tree, etc</dd>
<dt><code>fedpkg gimmespec [-h]</code></dt>
<dd> Print the spec file name</dd>
<dt><code>fedpkg gitbuildhash [-h] build</code></dt>
<dd> Print the git hash used to build the provided n-v-r</dd>
<dt><code>fedpkg giturl [-h]</code></dt>
<dd> Print the git url for building</dd>
<dt><code>fedpkg help [-h]</code></dt>
<dd> Show usage</dd>
<dt><code>fedpkg import [-h] [--skip-diffs] srpm</code></dt>
<dd> Import srpm content into a module</dd>
<dt><code>fedpkg install [-h] [--builddir BUILDDIR] [--arch ARCH] [--short-circuit] [--nocheck]</code></dt>
<dd> Local test rpmbuild install</dd>
<dt><code>fedpkg lint [-h] [--info] [--rpmlintconf RPMLINTCONF]</code></dt>
<dd> Run rpmlint against local spec and build output if present.</dd>
<dt><code>fedpkg local [-h] [--builddir BUILDDIR] [--arch ARCH] [--md5]</code></dt>
<dd> Local test rpmbuild binary</dd>
<dt><code>fedpkg mock-config [-h] [--target TARGET] [--arch ARCH]</code></dt>
<dd> Generate a mock config</dd>
<dt><code>fedpkg mockbuild [-h] [--root ROOT] [--md5] [--no-clean] [--no-cleanup-after] [--no-clean-all]</code></dt>
<dd> Local test build using mock</dd>
<dt><code>fedpkg new [-h]</code></dt>
<dd> Diff against last tag</dd>
<dt><code>fedpkg new-sources [-h] files [files &#8230;]</code></dt>
<dd> Upload new source files</dd>
<dt><code>fedpkg patch [-h] [--rediff] suffix</code></dt>
<dd> Create and add a gendiff patch file</dd>
<dt><code>fedpkg prep [-h] [--builddir BUILDDIR] [--arch ARCH]</code></dt>
<dd> Local test rpmbuild prep</dd>
<dt><code>fedpkg pull [-h] [--rebase] [--no-rebase]</code></dt>
<dd> Pull changes from the remote repository and update the working copy.</dd>
<dt><code>fedpkg push [-h] [--force]</code></dt>
<dd> Push changes to remote repository</dd>
<dt><code>fedpkg retire [-h] reason</code></dt>
<dd> Retire a package</dd>
<dt><code>fedpkg scratch-build [-h] [--arches [ARCHES [ARCHES &#8230;]]] [--md5] [--nowait] [--target TARGET] [--background] [--srpm [SRPM]]</code></dt>
<dd> Request scratch build</dd>
<dt><code>fedpkg sources [-h] [--outdir OUTDIR]</code></dt>
<dd> Download source files</dd>
<dt><code>fedpkg srpm [-h] [--md5]</code></dt>
<dd> Create a source rpm</dd>
<dt><code>fedpkg switch-branch [-h] [-l] [--fetch] [branch]</code></dt>
<dd> Work with branches</dd>
<dt><code>fedpkg tag [-h] [-f] [-m MESSAGE] [-c] [--raw] [-F FILE] [-l] [-d] [tag]</code></dt>
<dd> Management of git tags</dd>
<dt><code>fedpkg unused-patches [-h]</code></dt>
<dd> Print list of patches not referenced by name in the specfile</dd>
<dt><code>fedpkg update [-h]</code></dt>
<dd> Submit last build as update</dd>
<dt><code>fedpkg upload [-h] files [files &#8230;]</code></dt>
<dd> Upload source files</dd>
<dt><code>fedpkg verify-files [-h] [--builddir BUILDDIR] [--arch ARCH]</code></dt>
<dd> Locally verify %%files section</dd>
<dt><code>fedpkg verrel [-h]</code></dt>
<dd> Print the name-version-release</dd></dl>
<h2>COMMAND REFERENCE</h2>
<h3>fedpkg build</h3>
<p>&nbsp;&nbsp;usage: fedpkg build&nbsp;[-h]&nbsp;[&#8211;arches&nbsp;[ARCHES&nbsp;[ARCHES &#8230;]]]&nbsp;[&#8211;md5]&nbsp;[&#8211;nowait]<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[&#8211;target TARGET]&nbsp;[&#8211;background]&nbsp;[&#8211;skip-nvr-check]<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[&#8211;skip-tag]&nbsp;[&#8211;scratch]&nbsp;[&#8211;srpm&nbsp;[SRPM]]<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;This command requests a build of the package in the build system. By default<br/>
&nbsp;&nbsp;it discovers the target to build for based on branch data, and uses the latest<br/>
&nbsp;&nbsp;commit as the build source.<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;optional arguments:<br/>
&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show this help message and exit<br/>
&nbsp;&#8211;arches&nbsp;[ARCHES&nbsp;[ARCHES &#8230;]]<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Build for specific arches<br/>
&nbsp;&#8211;md5&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Use md5 checksums&nbsp;(for older rpm hosts)<br/>
&nbsp;&#8211;nowait&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Don&#8217;t wait on build<br/>
&nbsp;&#8211;target TARGET&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Define build target to build into<br/>
&nbsp;&#8211;background&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Run the build at a low priority<br/>
&nbsp;&#8211;skip-nvr-check&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Submit build to buildsystem without check if NVR was<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;already build. NVR is constructed locally and may be<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;different from NVR constructed during build on<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;builder.<br/>
&nbsp;&#8211;skip-tag&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Do not attempt to tag package<br/>
&nbsp;&#8211;scratch&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Perform a scratch build<br/>
&nbsp;&#8211;srpm&nbsp;[SRPM]&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Build from an srpm. If no srpm is provided with this<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;option an srpm will be generated from current module<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;content.<br/>
&nbsp;&nbsp;</p>
<h3>fedpkg chain-build</h3>
<p>&nbsp;&nbsp;usage: fedpkg chain-build&nbsp;[-h]&nbsp;[&#8211;arches&nbsp;[ARCHES&nbsp;[ARCHES &#8230;]]]&nbsp;[&#8211;md5]<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[&#8211;nowait]&nbsp;[&#8211;target TARGET]&nbsp;[&#8211;background]<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;package&nbsp;[package &#8230;]<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;Build current package in order with other packages.<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;example: fedpkg chain-build libwidget libgizmo<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;The current package is added to the end of the CHAIN list.<br/>
&nbsp;&nbsp;Colons&nbsp;(:)&nbsp;can be used in the CHAIN parameter to define groups of<br/>
&nbsp;&nbsp;packages.&nbsp;&nbsp;Packages in any single group will be built in parallel<br/>
&nbsp;&nbsp;and all packages in a group must build successfully and populate<br/>
&nbsp;&nbsp;the repository before the next group will begin building.<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;For example:<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;fedpkg chain-build libwidget libaselib : libgizmo :<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;will cause libwidget and libaselib to be built in parallel, followed<br/>
&nbsp;&nbsp;by libgizmo and then the current directory package. If no groups are<br/>
&nbsp;&nbsp;defined, packages will be built sequentially.<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;positional arguments:<br/>
&nbsp;package&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;List the packages and order you want to build in<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;optional arguments:<br/>
&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show this help message and exit<br/>
&nbsp;&#8211;arches&nbsp;[ARCHES&nbsp;[ARCHES &#8230;]]<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Build for specific arches<br/>
&nbsp;&#8211;md5&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Use md5 checksums&nbsp;(for older rpm hosts)<br/>
&nbsp;&#8211;nowait&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Don&#8217;t wait on build<br/>
&nbsp;&#8211;target TARGET&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Define build target to build into<br/>
&nbsp;&#8211;background&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Run the build at a low priority<br/>
&nbsp;&nbsp;</p>
<h3>fedpkg ci</h3>
<p>&nbsp;&nbsp;usage: fedpkg ci&nbsp;[-h]&nbsp;[-c]&nbsp;[&#8211;raw]&nbsp;[-t]&nbsp;[-m MESSAGE]&nbsp;[-F FILE]&nbsp;[-p]&nbsp;[-s]<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[files&nbsp;[files &#8230;]]<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;Alias for commit.<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;positional arguments:<br/>
&nbsp;files&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Optional list of specific files to commit<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;optional arguments:<br/>
&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show this help message and exit<br/>
&nbsp;-c, &#8211;clog&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Generate the commit message from the Changelog section<br/>
&nbsp;&#8211;raw&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Make the clog raw<br/>
&nbsp;-t, &#8211;tag&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Create a tag for this commit<br/>
&nbsp;-m MESSAGE, &#8211;message MESSAGE<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Use the given&nbsp;&lt;msg&gt;&nbsp;as the commit message<br/>
&nbsp;-F FILE, &#8211;file FILE&nbsp;&nbsp;Take the commit message from the given file<br/>
&nbsp;-p, &#8211;push&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Commit and push as one action<br/>
&nbsp;-s, &#8211;signoff&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Include a signed-off-by<br/>
&nbsp;&nbsp;</p>
<h3>fedpkg clean</h3>
<p>&nbsp;&nbsp;usage: fedpkg clean&nbsp;[-h]&nbsp;[&#8211;dry-run]&nbsp;[-x]<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;This command can be used to clean up your working directory. By default it<br/>
&nbsp;&nbsp;will follow .gitignore rules.<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;optional arguments:<br/>
&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show this help message and exit<br/>
&nbsp;&#8211;dry-run, -n&nbsp;&nbsp;Perform a dry-run<br/>
&nbsp;-x&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Do not follow .gitignore rules<br/>
&nbsp;&nbsp;</p>
<h3>fedpkg clog</h3>
<p>&nbsp;&nbsp;usage: fedpkg clog&nbsp;[-h]&nbsp;[&#8211;raw]<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;This will create a file named&nbsp;&quot;clog&quot;&nbsp;that contains the latest rpm changelog<br/>
&nbsp;&nbsp;entry. The leading&nbsp;&quot;-&nbsp;&quot;&nbsp;text will be stripped.<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;optional arguments:<br/>
&nbsp;-h, &#8211;help&nbsp;&nbsp;show this help message and exit<br/>
&nbsp;&#8211;raw&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Generate a more&nbsp;&quot;raw&quot;&nbsp;clog without twiddling the contents<br/>
&nbsp;&nbsp;</p>
<h3>fedpkg clone</h3>
<p>&nbsp;&nbsp;usage: fedpkg clone&nbsp;[-h]&nbsp;[&#8211;branches]&nbsp;[&#8211;branch BRANCH]&nbsp;[&#8211;anonymous]<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;module&nbsp;[clone_target]<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;This command will clone the named module from the configured repository base<br/>
&nbsp;&nbsp;URL. By default it will also checkout the master branch for your working copy.<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;positional arguments:<br/>
&nbsp;module&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Name of the module to clone<br/>
&nbsp;clone_target&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Directory in which to clone the module<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;optional arguments:<br/>
&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show this help message and exit<br/>
&nbsp;&#8211;branches, -B&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Do an old style checkout with subdirs for branches<br/>
&nbsp;&#8211;branch BRANCH, -b BRANCH<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Check out a specific branch<br/>
&nbsp;&#8211;anonymous, -a&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Check out a module anonymously<br/>
&nbsp;&nbsp;</p>
<h3>fedpkg co</h3>
<p>&nbsp;&nbsp;usage: fedpkg co&nbsp;[-h]&nbsp;[&#8211;branches]&nbsp;[&#8211;branch BRANCH]&nbsp;[&#8211;anonymous]<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;module&nbsp;[clone_target]<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;Alias for clone.<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;positional arguments:<br/>
&nbsp;module&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Name of the module to clone<br/>
&nbsp;clone_target&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Directory in which to clone the module<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;optional arguments:<br/>
&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show this help message and exit<br/>
&nbsp;&#8211;branches, -B&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Do an old style checkout with subdirs for branches<br/>
&nbsp;&#8211;branch BRANCH, -b BRANCH<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Check out a specific branch<br/>
&nbsp;&#8211;anonymous, -a&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Check out a module anonymously<br/>
&nbsp;&nbsp;</p>
<h3>fedpkg commit</h3>
<p>&nbsp;&nbsp;usage: fedpkg commit&nbsp;[-h]&nbsp;[-c]&nbsp;[&#8211;raw]&nbsp;[-t]&nbsp;[-m MESSAGE]&nbsp;[-F FILE]&nbsp;[-p]&nbsp;[-s]<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[files&nbsp;[files &#8230;]]<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;This invokes a git commit. All tracked files with changes will be committed<br/>
&nbsp;&nbsp;unless a specific file list is provided.&nbsp;$EDITOR will be used to generate a<br/>
&nbsp;&nbsp;changelog message unless one is given to the command. A push can be done at<br/>
&nbsp;&nbsp;the same time.<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;positional arguments:<br/>
&nbsp;files&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Optional list of specific files to commit<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;optional arguments:<br/>
&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show this help message and exit<br/>
&nbsp;-c, &#8211;clog&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Generate the commit message from the Changelog section<br/>
&nbsp;&#8211;raw&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Make the clog raw<br/>
&nbsp;-t, &#8211;tag&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Create a tag for this commit<br/>
&nbsp;-m MESSAGE, &#8211;message MESSAGE<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Use the given&nbsp;&lt;msg&gt;&nbsp;as the commit message<br/>
&nbsp;-F FILE, &#8211;file FILE&nbsp;&nbsp;Take the commit message from the given file<br/>
&nbsp;-p, &#8211;push&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Commit and push as one action<br/>
&nbsp;-s, &#8211;signoff&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Include a signed-off-by<br/>
&nbsp;&nbsp;</p>
<h3>fedpkg compile</h3>
<p>&nbsp;&nbsp;usage: fedpkg compile&nbsp;[-h]&nbsp;[&#8211;builddir BUILDDIR]&nbsp;[&#8211;arch ARCH]<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[&#8211;short-circuit]&nbsp;[&#8211;nocheck]<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;This command calls rpmbuild to compile the source. By default the prep and<br/>
&nbsp;&nbsp;configure stages will be done as well, unless the short-circuit option is<br/>
&nbsp;&nbsp;used.<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;optional arguments:<br/>
&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show this help message and exit<br/>
&nbsp;&#8211;builddir BUILDDIR&nbsp;&nbsp;Define an alternate builddir<br/>
&nbsp;&#8211;arch ARCH&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Prep for a specific arch<br/>
&nbsp;&#8211;short-circuit&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;short-circuit compile<br/>
&nbsp;&#8211;nocheck&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;nocheck compile<br/>
&nbsp;&nbsp;</p>
<h3>fedpkg container-build</h3>
<p>&nbsp;&nbsp;usage: fedpkg container-build&nbsp;[-h]&nbsp;[&#8211;repo-url&nbsp;[URL&nbsp;[URL &#8230;]]]<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[&#8211;osbs-config PATH]&nbsp;[&#8211;instance SECTION]<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[&#8211;scratch]&nbsp;[&#8211;target TARGET]<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[&#8211;build-with&nbsp;{koji,osbs}]&nbsp;[&#8211;nowait]<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;build a container.<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;optional arguments:<br/>
&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show this help message and exit<br/>
&nbsp;&#8211;repo-url&nbsp;[URL&nbsp;[URL &#8230;]]<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;URL of yum repo file<br/>
&nbsp;&#8211;target TARGET&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Override the default target<br/>
&nbsp;&#8211;build-with&nbsp;{koji,osbs}<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Build container with specified builder type. Default<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;is koji<br/>
&nbsp;&#8211;nowait&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Don&#8217;t wait on build<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;osbs:<br/>
&nbsp;&#8211;osbs-config PATH&nbsp;&nbsp;&nbsp;&nbsp;path to file with configuration of osbs<br/>
&nbsp;&#8211;instance SECTION&nbsp;&nbsp;&nbsp;&nbsp;use specific instance specified by section name in<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;config<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;koji:<br/>
&nbsp;&#8211;scratch&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Scratch build<br/>
&nbsp;&nbsp;</p>
<h3>fedpkg container-build-setup</h3>
<p>&nbsp;&nbsp;usage: fedpkg container-build-setup&nbsp;[-h]<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(&#8211;get-autorebuild | &#8211;set-autorebuild&nbsp;{true,false})<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;set options for container-build.<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;optional arguments:<br/>
&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show this help message and exit<br/>
&nbsp;&#8211;get-autorebuild&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Get autorebuild value<br/>
&nbsp;&#8211;set-autorebuild&nbsp;{true,false}<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Turn autorebuilds on/off<br/>
&nbsp;&nbsp;</p>
<h3>fedpkg copr-build</h3>
<p>&nbsp;&nbsp;usage: fedpkg copr-build&nbsp;[-h]&nbsp;[&#8211;nowait]&nbsp;project<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;Build package in Copr.<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;Note: you need to have set up correct api key. For more information<br/>
&nbsp;&nbsp;see API KEY section of&nbsp;<a href="/docs/linux/man/1-copr-cli/">copr-cli</a>(1)&nbsp;man page.<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;positional arguments:<br/>
&nbsp;project&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Name of the project in format USER/PROJECT<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;optional arguments:<br/>
&nbsp;-h, &#8211;help&nbsp;&nbsp;show this help message and exit<br/>
&nbsp;&#8211;nowait&nbsp;&nbsp;&nbsp;&nbsp;Don&#8217;t wait on build<br/>
&nbsp;&nbsp;</p>
<h3>fedpkg diff</h3>
<p>&nbsp;&nbsp;usage: fedpkg diff&nbsp;[-h]&nbsp;[&#8211;cached]&nbsp;[files&nbsp;[files &#8230;]]<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;Use git diff to show changes that have been made to tracked files. By default<br/>
&nbsp;&nbsp;cached changes&nbsp;(changes that have been git added)&nbsp;will not be shown.<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;positional arguments:<br/>
&nbsp;files&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Optionally diff specific files<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;optional arguments:<br/>
&nbsp;-h, &#8211;help&nbsp;&nbsp;show this help message and exit<br/>
&nbsp;&#8211;cached&nbsp;&nbsp;&nbsp;&nbsp;View staged changes<br/>
&nbsp;&nbsp;</p>
<h3>fedpkg gimmespec</h3>
<p>&nbsp;&nbsp;usage: fedpkg gimmespec&nbsp;[-h]<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;Print the spec file name.<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;optional arguments:<br/>
&nbsp;-h, &#8211;help&nbsp;&nbsp;show this help message and exit<br/>
&nbsp;&nbsp;</p>
<h3>fedpkg gitbuildhash</h3>
<p>&nbsp;&nbsp;usage: fedpkg gitbuildhash&nbsp;[-h]&nbsp;build<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;This will show you the commit hash string used to build the provided build<br/>
&nbsp;&nbsp;n-v-r<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;positional arguments:<br/>
&nbsp;build&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;name-version-release of the build to query.<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;optional arguments:<br/>
&nbsp;-h, &#8211;help&nbsp;&nbsp;show this help message and exit<br/>
&nbsp;&nbsp;</p>
<h3>fedpkg giturl</h3>
<p>&nbsp;&nbsp;usage: fedpkg giturl&nbsp;[-h]<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;This will show you which git URL would be used in a build command. It uses the<br/>
&nbsp;&nbsp;git hashsum of the HEAD of the current branch&nbsp;(which may not be pushed).<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;optional arguments:<br/>
&nbsp;-h, &#8211;help&nbsp;&nbsp;show this help message and exit<br/>
&nbsp;&nbsp;</p>
<h3>fedpkg help</h3>
<p>&nbsp;&nbsp;usage: fedpkg help&nbsp;[-h]<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;Show usage.<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;optional arguments:<br/>
&nbsp;-h, &#8211;help&nbsp;&nbsp;show this help message and exit<br/>
&nbsp;&nbsp;</p>
<h3>fedpkg import</h3>
<p>&nbsp;&nbsp;usage: fedpkg import&nbsp;[-h]&nbsp;[&#8211;skip-diffs]&nbsp;srpm<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;This will extract sources, patches, and the spec file from an srpm and update<br/>
&nbsp;&nbsp;the current module accordingly. It will import to the current branch by<br/>
&nbsp;&nbsp;default.<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;positional arguments:<br/>
&nbsp;srpm&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Source rpm to import<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;optional arguments:<br/>
&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;show this help message and exit<br/>
&nbsp;&#8211;skip-diffs&nbsp;&nbsp;Don&#8217;t show diffs when import srpms<br/>
&nbsp;&nbsp;</p>
<h3>fedpkg install</h3>
<p>&nbsp;&nbsp;usage: fedpkg install&nbsp;[-h]&nbsp;[&#8211;builddir BUILDDIR]&nbsp;[&#8211;arch ARCH]<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[&#8211;short-circuit]&nbsp;[&#8211;nocheck]<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;This will call rpmbuild to run the install section. All leading sections will<br/>
&nbsp;&nbsp;be processed as well, unless the short-circuit option is used.<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;optional arguments:<br/>
&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show this help message and exit<br/>
&nbsp;&#8211;builddir BUILDDIR&nbsp;&nbsp;Define an alternate builddir<br/>
&nbsp;&#8211;arch ARCH&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Prep for a specific arch<br/>
&nbsp;&#8211;short-circuit&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;short-circuit install<br/>
&nbsp;&#8211;nocheck&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;nocheck install<br/>
&nbsp;&nbsp;</p>
<h3>fedpkg lint</h3>
<p>&nbsp;&nbsp;usage: fedpkg lint&nbsp;[-h]&nbsp;[&#8211;info]&nbsp;[&#8211;rpmlintconf RPMLINTCONF]<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;Rpmlint can be configured using the &#8211;rpmlintconf/-r option or by setting a<br/>
&nbsp;&nbsp;.rpmlint file in the working directory<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;optional arguments:<br/>
&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show this help message and exit<br/>
&nbsp;&#8211;info, -i&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display explanations for reported messages<br/>
&nbsp;&#8211;rpmlintconf RPMLINTCONF, -r RPMLINTCONF<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Use a specific configuration file for rpmlint<br/>
&nbsp;&nbsp;</p>
<h3>fedpkg local</h3>
<p>&nbsp;&nbsp;usage: fedpkg local&nbsp;[-h]&nbsp;[&#8211;builddir BUILDDIR]&nbsp;[&#8211;arch ARCH]&nbsp;[&#8211;md5]<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;Locally test run of rpmbuild producing binary RPMs. The rpmbuild output will<br/>
&nbsp;&nbsp;be logged into a file named .build-%{version}-%{release}.log<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;optional arguments:<br/>
&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show this help message and exit<br/>
&nbsp;&#8211;builddir BUILDDIR&nbsp;&nbsp;Define an alternate builddir<br/>
&nbsp;&#8211;arch ARCH&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Prep for a specific arch<br/>
&nbsp;&#8211;md5&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Use md5 checksums&nbsp;(for older rpm hosts)<br/>
&nbsp;&nbsp;</p>
<h3>fedpkg mock-config</h3>
<p>&nbsp;&nbsp;usage: fedpkg mock-config&nbsp;[-h]&nbsp;[&#8211;target TARGET]&nbsp;[&#8211;arch ARCH]<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;This will generate a mock config based on the buildsystem target<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;optional arguments:<br/>
&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show this help message and exit<br/>
&nbsp;&#8211;target TARGET&nbsp;&nbsp;Override target used for config<br/>
&nbsp;&#8211;arch ARCH&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Override local arch<br/>
&nbsp;&nbsp;</p>
<h3>fedpkg mockbuild</h3>
<p>&nbsp;&nbsp;usage: fedpkg mockbuild&nbsp;[-h]&nbsp;[&#8211;root ROOT]&nbsp;[&#8211;md5]&nbsp;[&#8211;no-clean]<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[&#8211;no-cleanup-after]&nbsp;[&#8211;no-clean-all]<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;This will use the mock utility to build the package for the distribution<br/>
&nbsp;&nbsp;detected from branch information. This can be overridden using the global<br/>
&nbsp;&nbsp;&#8211;dist option. Your user must be in the local&nbsp;&quot;mock&quot;&nbsp;group.<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;optional arguments:<br/>
&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show this help message and exit<br/>
&nbsp;&#8211;root ROOT&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Override mock root<br/>
&nbsp;&#8211;md5&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Use md5 checksums&nbsp;(for older rpm hosts)<br/>
&nbsp;&#8211;no-clean, -n&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Do not clean chroot before building package<br/>
&nbsp;&#8211;no-cleanup-after&nbsp;&nbsp;Do not clean chroot after building&nbsp;(if automatic cleanup<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;is enabled<br/>
&nbsp;&#8211;no-clean-all, -N&nbsp;&nbsp;Alias for both &#8211;no-clean and &#8211;no-cleanup-after<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;If config file for mock isn&#8217;t found in the&nbsp;/etc/mock directory, a temporary<br/>
&nbsp;&nbsp;config directory for mock is created and populated with a config file created<br/>
&nbsp;&nbsp;with mock-config.<br/>
&nbsp;&nbsp;</p>
<h3>fedpkg new</h3>
<p>&nbsp;&nbsp;usage: fedpkg new&nbsp;[-h]<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;This will use git to show a diff of all the changes&nbsp;(even uncommitted changes)<br/>
&nbsp;&nbsp;since the last git tag was applied.<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;optional arguments:<br/>
&nbsp;-h, &#8211;help&nbsp;&nbsp;show this help message and exit<br/>
&nbsp;&nbsp;</p>
<h3>fedpkg new-sources</h3>
<p>&nbsp;&nbsp;usage: fedpkg new-sources&nbsp;[-h]&nbsp;files&nbsp;[files &#8230;]<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;This will upload new source files to the lookaside cache and remove any<br/>
&nbsp;&nbsp;existing ones. The&nbsp;&quot;sources&quot;&nbsp;and .gitignore files will be updated with the new<br/>
&nbsp;&nbsp;uploaded file(s).<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;positional arguments:<br/>
&nbsp;files<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;optional arguments:<br/>
&nbsp;-h, &#8211;help&nbsp;&nbsp;show this help message and exit<br/>
&nbsp;&nbsp;</p>
<h3>fedpkg patch</h3>
<p>&nbsp;&nbsp;usage: fedpkg patch&nbsp;[-h]&nbsp;[&#8211;rediff]&nbsp;suffix<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;Create and add a gendiff patch file.<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;positional arguments:<br/>
&nbsp;suffix&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Look for files with this suffix to diff<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;optional arguments:<br/>
&nbsp;-h, &#8211;help&nbsp;&nbsp;show this help message and exit<br/>
&nbsp;&#8211;rediff&nbsp;&nbsp;&nbsp;&nbsp;Recreate gendiff file retaining comments Saves old patch file<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;with a suffix of&nbsp;~<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;Patch file will be named: package-version-suffix.patch and the file will be<br/>
&nbsp;&nbsp;added to the repo index<br/>
&nbsp;&nbsp;</p>
<h3>fedpkg prep</h3>
<p>&nbsp;&nbsp;usage: fedpkg prep&nbsp;[-h]&nbsp;[&#8211;builddir BUILDDIR]&nbsp;[&#8211;arch ARCH]<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;Use rpmbuild to&nbsp;&quot;prep&quot;&nbsp;the sources&nbsp;(unpack the source archive(s)&nbsp;and apply any<br/>
&nbsp;&nbsp;patches.)<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;optional arguments:<br/>
&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show this help message and exit<br/>
&nbsp;&#8211;builddir BUILDDIR&nbsp;&nbsp;Define an alternate builddir<br/>
&nbsp;&#8211;arch ARCH&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Prep for a specific arch<br/>
&nbsp;&nbsp;</p>
<h3>fedpkg pull</h3>
<p>&nbsp;&nbsp;usage: fedpkg pull&nbsp;[-h]&nbsp;[&#8211;rebase]&nbsp;[&#8211;no-rebase]<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;This command uses git to fetch remote changes and apply them to the current<br/>
&nbsp;&nbsp;working copy. A rebase option is available which can be used to avoid merges.<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;optional arguments:<br/>
&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;show this help message and exit<br/>
&nbsp;&#8211;rebase&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Rebase the locally committed changes on top of the remote<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;changes after fetching. This can avoid a merge commit, but does<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;rewrite local history.<br/>
&nbsp;&#8211;no-rebase&nbsp;&nbsp;Do not rebase, overriding .git settings to the contrary<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;See git pull &#8211;help for more details<br/>
&nbsp;&nbsp;</p>
<h3>fedpkg push</h3>
<p>&nbsp;&nbsp;usage: fedpkg push&nbsp;[-h]&nbsp;[&#8211;force]<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;Push changes to remote repository.<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;optional arguments:<br/>
&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;show this help message and exit<br/>
&nbsp;&#8211;force, -f&nbsp;&nbsp;Force push<br/>
&nbsp;&nbsp;</p>
<h3>fedpkg retire</h3>
<p>&nbsp;&nbsp;usage: fedpkg retire&nbsp;[-h]&nbsp;reason<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;This command will remove all files from the repo, leave a dead.package file,<br/>
&nbsp;&nbsp;push the changes and retire the package in pkgdb.<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;positional arguments:<br/>
&nbsp;reason&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Reason for retiring the package<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;optional arguments:<br/>
&nbsp;-h, &#8211;help&nbsp;&nbsp;show this help message and exit<br/>
&nbsp;&nbsp;</p>
<h3>fedpkg scratch-build</h3>
<p>&nbsp;&nbsp;usage: fedpkg scratch-build&nbsp;[-h]&nbsp;[&#8211;arches&nbsp;[ARCHES&nbsp;[ARCHES &#8230;]]]&nbsp;[&#8211;md5]<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[&#8211;nowait]&nbsp;[&#8211;target TARGET]&nbsp;[&#8211;background]<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[&#8211;srpm&nbsp;[SRPM]]<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;This command will request a scratch build of the package. Without providing an<br/>
&nbsp;&nbsp;srpm, it will attempt to build the latest commit, which must have been pushed.<br/>
&nbsp;&nbsp;By default all appropriate arches will be built.<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;optional arguments:<br/>
&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show this help message and exit<br/>
&nbsp;&#8211;arches&nbsp;[ARCHES&nbsp;[ARCHES &#8230;]]<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Build for specific arches<br/>
&nbsp;&#8211;md5&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Use md5 checksums&nbsp;(for older rpm hosts)<br/>
&nbsp;&#8211;nowait&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Don&#8217;t wait on build<br/>
&nbsp;&#8211;target TARGET&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Define build target to build into<br/>
&nbsp;&#8211;background&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Run the build at a low priority<br/>
&nbsp;&#8211;srpm&nbsp;[SRPM]&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Build from an srpm. If no srpm is provided with this<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;option an srpm will be generated from the current<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;module content.<br/>
&nbsp;&nbsp;</p>
<h3>fedpkg sources</h3>
<p>&nbsp;&nbsp;usage: fedpkg sources&nbsp;[-h]&nbsp;[&#8211;outdir OUTDIR]<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;Download source files.<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;optional arguments:<br/>
&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show this help message and exit<br/>
&nbsp;&#8211;outdir OUTDIR&nbsp;&nbsp;Directory to download files into&nbsp;(defaults to pwd)<br/>
&nbsp;&nbsp;</p>
<h3>fedpkg srpm</h3>
<p>&nbsp;&nbsp;usage: fedpkg srpm&nbsp;[-h]&nbsp;[&#8211;md5]<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;Create a source rpm.<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;optional arguments:<br/>
&nbsp;-h, &#8211;help&nbsp;&nbsp;show this help message and exit<br/>
&nbsp;&#8211;md5&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Use md5 checksums&nbsp;(for older rpm hosts)<br/>
&nbsp;&nbsp;</p>
<h3>fedpkg switch-branch</h3>
<p>&nbsp;&nbsp;usage: fedpkg switch-branch&nbsp;[-h]&nbsp;[-l]&nbsp;[&#8211;fetch]&nbsp;[branch]<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;This command can switch to a local git branch. If provided with a remote<br/>
&nbsp;&nbsp;branch name that does not have a local match it will create one. It can also<br/>
&nbsp;&nbsp;be used to list the existing local and remote branches.<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;positional arguments:<br/>
&nbsp;branch&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Branch name to switch to<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;optional arguments:<br/>
&nbsp;-h, &#8211;help&nbsp;&nbsp;show this help message and exit<br/>
&nbsp;-l, &#8211;list&nbsp;&nbsp;List both remote-tracking branches and local branches<br/>
&nbsp;&#8211;fetch&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Fetch new data from remote before switch<br/>
&nbsp;&nbsp;</p>
<h3>fedpkg tag</h3>
<p>&nbsp;&nbsp;usage: fedpkg tag&nbsp;[-h]&nbsp;[-f]&nbsp;[-m MESSAGE]&nbsp;[-c]&nbsp;[&#8211;raw]&nbsp;[-F FILE]&nbsp;[-l]&nbsp;[-d]<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[tag]<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;This command uses git to create, list, or delete tags.<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;positional arguments:<br/>
&nbsp;tag&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Name of the tag<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;optional arguments:<br/>
&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show this help message and exit<br/>
&nbsp;-f, &#8211;force&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Force the creation of the tag<br/>
&nbsp;-m MESSAGE, &#8211;message MESSAGE<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Use the given&nbsp;&lt;msg&gt;&nbsp;as the tag message<br/>
&nbsp;-c, &#8211;clog&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Generate the tag message from the spec changelog<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;section<br/>
&nbsp;&#8211;raw&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Make the clog raw<br/>
&nbsp;-F FILE, &#8211;file FILE&nbsp;&nbsp;Take the tag message from the given file<br/>
&nbsp;-l, &#8211;list&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;List all tags with a given pattern, or all if not<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;pattern is given<br/>
&nbsp;-d, &#8211;delete&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Delete a tag<br/>
&nbsp;&nbsp;</p>
<h3>fedpkg unused-patches</h3>
<p>&nbsp;&nbsp;usage: fedpkg unused-patches&nbsp;[-h]<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;Print list of patches not referenced by name in the specfile.<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;optional arguments:<br/>
&nbsp;-h, &#8211;help&nbsp;&nbsp;show this help message and exit<br/>
&nbsp;&nbsp;</p>
<h3>fedpkg update</h3>
<p>&nbsp;&nbsp;usage: fedpkg update&nbsp;[-h]<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;This will create a bodhi update request for the current package n-v-r.<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;optional arguments:<br/>
&nbsp;-h, &#8211;help&nbsp;&nbsp;show this help message and exit<br/>
&nbsp;&nbsp;</p>
<h3>fedpkg upload</h3>
<p>&nbsp;&nbsp;usage: fedpkg upload&nbsp;[-h]&nbsp;files&nbsp;[files &#8230;]<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;This command will add a new source archive to the lookaside cache. The sources<br/>
&nbsp;&nbsp;and .gitignore file will be updated with the new file(s).<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;positional arguments:<br/>
&nbsp;files<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;optional arguments:<br/>
&nbsp;-h, &#8211;help&nbsp;&nbsp;show this help message and exit<br/>
&nbsp;&nbsp;</p>
<h3>fedpkg verify-files</h3>
<p>&nbsp;&nbsp;usage: fedpkg verify-files&nbsp;[-h]&nbsp;[&#8211;builddir BUILDDIR]&nbsp;[&#8211;arch ARCH]<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;Locally run&nbsp;&#8216;rpmbuild -bl&#8217;&nbsp;to verify the spec file&#8217;s&nbsp;%files sections. This<br/>
&nbsp;&nbsp;requires a successful run of the&nbsp;&#8216;compile&#8217;&nbsp;target.<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;optional arguments:<br/>
&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show this help message and exit<br/>
&nbsp;&#8211;builddir BUILDDIR&nbsp;&nbsp;Define an alternate builddir<br/>
&nbsp;&#8211;arch ARCH&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Prep for a specific arch<br/>
&nbsp;&nbsp;</p>
<h3>fedpkg verrel</h3>
<p>&nbsp;&nbsp;usage: fedpkg verrel&nbsp;[-h]<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;Print the name-version-release.<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;optional arguments:<br/>
&nbsp;-h, &#8211;help&nbsp;&nbsp;show this help message and exit<br/>
&nbsp;&nbsp;</p>
<h2>SEE ALSO</h2>
<p> <code><a rel="nofollow" href="https://fedorahosted.org/fedora-packager/">https://fedorahosted.org/fedora-packager/</a></code> </p>

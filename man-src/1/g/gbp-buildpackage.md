---
title: "gbp-buildpackage(1)"
name: "gbp-buildpackage"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbp-buildpackage/"
description: "gbp-buildpackage – Build Debian source and binary packages from a Git repository"
---

<p>gbp-buildpackage – Build Debian source and binary packages from a Git repository</p> <h2>SYNOPSIS</h2>
<pre><code>gbp buildpackage
[--git-[no-]ignore-new] [--git-tag] [--git-verbose] [--git-color=[auto|on|off]] [--git-color-scheme= COLOR_SCHEME] [--git-notify=[auto|on|off]] [--git-upstream-branch= TREEISH] [--git-debian-branch= BRANCH_NAME] [--git-ignore-branch] [--git-[no-]submodules] [--git-builder= BUILD_CMD] [--git-cleaner= CLEAN_CMD] [--git-[no-]overlay] [--git-[no-]pbuilder] [--git-[no-]qemubuilder] [--git-dist= DIST] [--git-arch= ARCH] [--git-[no-]pbuilder-autoconf] [--git-pbuilder-options= PBUILDER_OPTIONS] [--git-[no-]sign-tags] [--git-keyid= GPG-KEYID] [--git-preexport= COMMAND] [--git-postexport= COMMAND] [--git-prebuild= COMMAND] [--git-postbuild= COMMAND] [--git-posttag= COMMAND] [--git-[no-]hooks] [--git-debian-tag= tag-format] [--git-debian-tag-msg= tag-msg-format] [--git-upstream-tag= tag-format] [--git-force-create] [--git-no-create-orig] [--git-upstream-signatures=[auto|on|off]] [--git-upstream-tree= [BRANCH|SLOPPY|TAG|TREEISH]] [--git-tarball-dir= DIRECTORY] [--git-compression= TYPE] [--git-compression-level= LEVEL] [--git-component= component]... [--git-export-dir= DIRECTORY] [--git-export= TREEISH] [--git-[no-]pristine-tar] [--git-[no-]pristine-tar-commit] [--git-[no-]-purge] [--git-tag-only] [--git-retag] [OPTION_PASSED_TO_BUILD_CMD]...</code></pre><h2>DESCRIPTION</h2>
<p><b>gbp buildpackage</b> is used to build Debian source and .deb packages from a Git repository. For a complete description of concepts, git repository layout and recommended workflows, see the online manual at https://gbp.sigxcpu.org/manual/</p>
<p><b>gbp buildpackage</b> will, in order:</p>
<dl> 
<dt>•</dt> 
<dd>Verify that it is being executed from the proper location.</dd> 
<dt>•</dt> 
<dd>Verify that the repository doesn't contain any uncommitted source changes.</dd> 
<dt>•</dt> 
<dd>Verify that it is being executed from the correct branch.</dd> 
<dt>•</dt> 
<dd>(Optionally) run a clean command specified with <b>--git-cleaner</b>.</dd> 
<dt>•</dt> 
<dd>(Optionally) export the source tree to a separate build area.</dd> 
<dt>•</dt> 
<dd>Build an orig tarball if it doesn't exist. Optionally using pristine-tar.</dd> 
<dt>•</dt> 
<dd>(Optionally) call a pre build hook.</dd> 
<dt>•</dt> 
<dd>Call <a href="/docs/linux/man/1-debuild/">debuild</a>(1) or Cowbuilder (via <b>--git-pbuilder</b>) or the application specified via <b>--git-builder</b> passing along all arguments given to <b>gbp buildpackage</b> on the command line that don't start with --git-.</dd> 
<dt>•</dt> 
<dd>(Optionally) tag the current commit after a successful build.</dd> 
<dt>•</dt> 
<dd>(Optionally) call a post build hook - e.g. to run <b>lintian</b>.</dd> 
<dt>•</dt> 
<dd>(Optionally) call a post tag hook - e.g. to push the results to a remote repository after creating the tag.</dd>
</dl> <h2>OPTIONS</h2>
<p>All options are prefixed with <b>git-</b> to distinguish options for <b>gbp buildpackage</b> from options passed to the <i>BUILD_CMD</i>:</p> <h3>UPSTREAM TARBALL CREATION OPTIONS</h3>
<p>When <b>gbp buildpackage</b> doesn't find a suitable upstream tarball it will create one either using pristine-tar or <b>git archive</b>. These options determine how the tarball is created:</p>
<dl> 
<dt><b>--git-pristine-tar</b></dt> 
<dd>Use pristine-tar when generating the upstream tarball if it doesn't exist. If this mode is enabled the <b>--git-upstream-tag</b>, <b>--git-upstream-tree</b> options have no effect when creating tarballs.</dd> 
<dt><b>--git-upstream-tag=</b><i>TAG-FORMAT</i></dt> 
<dd>Use this tag format when looking for tags of upstream versions to build the upstream tarballs. Default is <i>upstream/%(version)s</i>. This must be set correctly if you don't want to pass any other options. The default matches what <b>gbp import-orig</b> uses to create tags.</dd> 
<dt><b>--git-upstream-tree=</b><i>[BRANCH|SLOPPY|TAG|TREEISH]</i></dt> 
<dd>How to find the upstream sources used to generate the tarball. <i>TAG</i> (the default) looks at a tag corresponding to the version in the changelog. <i>BRANCH</i> looks at the upstream branch given via the <b>--git-upstream-branch</b> option. The <i>SLOPPY</i> option looks at the debian branch given via the <b>--git-debian-branch</b> and drops the <i>debian/</i> dir. <p>Other values are interpreted as treeishs.</p> <p>This doesn't have any effect if <b>--git-pristine-tar</b> is being used.</p> </dd> 
<dt><b>--git-upstream-branch</b>=<i>BRANCH_NAME</i></dt> 
<dd>Branch to build the orig tarball from if <b>--git-upstream-tree</b> is set to <i>BRANCH</i>. Default is <i>upstream</i>.</dd> 
<dt><b>--git-tarball-dir=</b><i>DIRECTORY</i></dt> 
<dd>Search for upstream tarballs in <i>DIRECTORY</i> instead of generating them. If a tarball is not found here it will be generated nevertheless. <i>DIRECTORY</i> can contain a version format substitution pattern, eg: <i>foo-%(version)s</i>.</dd> 
<dt><b>--git-component=</b><i>COMPONENT</i></dt> 
<dd>When generating tarballs create an additional upstream tarball of directory <i>COMPONENT</i> in the source tree. Using additional upstream tarballs is a feature of the 3.0 (quilt) source format. See the <b>dpkg-source</b> manpage for details. Note that the <i>--git-pristine-tar-commit</i> option is currently incompatible with this option. <p>This is considered an experimental feature and might change incompatibly.</p> </dd> 
<dt><b>--git-pristine-tar-commit</b></dt> 
<dd>Commit the pristine-tar delta to the pristine-tar branch if a new tarball was generated and the pristine-tar data isn't already there.</dd> 
<dt><b>--git-force-create</b></dt> 
<dd>Force creation of an upstream tarball (overwriting a pre-existing one if present).</dd> 
<dt><b>--git-no-create-orig</b></dt> 
<dd>Don't try to create any upstream tarballs or to create symlinks to existing tarballs in <b>tarball-dir</b>.</dd> 
<dt><b>--git-upstream-signatures=</b>[auto|on|off]</dt> 
<dd>Whether to export the upstream tarball with signatures.</dd> 
<dt><b>--git-[no-]submodules</b></dt> 
<dd>Include Git submodules in the orig tarball if present.</dd> 
<dt><b>--git-compression=</b><i>TYPE</i></dt> 
<dd>Specifies the upstream tarball compression type. This will be used to locate and build the upstream tarball if necessary. The default is <i>auto</i> which derives the compression type from the pristine-tar branch if available and falls back to gzip otherwise. Other options are <i>gzip</i>, <i>bzip2</i>, <i>lzma</i> and <i>xz</i>.</dd> 
<dt><b>--git-compression-level=</b><i>LEVEL</i></dt> 
<dd>Specifies the upstream tarball compression level if an upstream tarball needs to be built.</dd>
</dl> <h3>PACKAGE BUILD OPTIONS</h3>
<p><b>gbp buildpackage</b> can invoke different types of builders to produce the source and binary packages. These options determine which builder is invoked and how.</p>
<dl> 
<dt><b>--git-builder=</b><i>BUILD_CMD</i></dt> 
<dd>Use <i>BUILD_CMD</i> instead of <b>debuild -i -I</b>. If you want to use Cowbuilder or Pbuilder see the <b>--git-pbuilder</b>.</dd> 
<dt><b>--git-cleaner=</b><i>CLEAN_CMD</i></dt> 
<dd>Use <i>CLEAN_CMD</i> to clean the source tree before the build. The default is <b>/bin/true</b> (no cleaning).</dd> 
<dt><b>--git-pbuilder</b></dt> 
<dd>Build the package using <b>git-pbuilder</b> (which uses <b>cowbuilder</b> by default). Note that this overwrites any <b>--git-builder</b> and <b>--git-cleaner</b> options.</dd> 
<dt><b>--git-qemubuilder</b></dt> 
<dd>Build package using <b>git-pbuilder</b> with <b>qemubuilder</b>. Note that this overwrites any <b>--git-builder</b> and <b>--git-cleaner</b> options.</dd> 
<dt><b>--git-dist=</b><i>DIST</i></dt> 
<dd>Build for distribution <i>DIST</i> when using <b>git-pbuilder</b> (either via <b>--git-pbuilder</b>, <b>--git-qemubuilder</b> or the corresponding configuration file options). If unset build for the unstable distribution. The special value DEP-14 will set the distribution to build for from the branch name. I.e. if you're starting the build from a branch named <i>debian/wheezy-backports</i> the distribution is set to <i>wheezy-backports</i> or if the branch is named <i>debian/12-bookworm</i> the distribution is set to <i>bookworm</i> (the numeric prefix is stripped). If the branch is named <i>downstream/sid</i> the distribution is set to <i>downstream_sid</i>.</dd> 
<dt><b>--git-arch=</b><i>ARCH</i></dt> 
<dd>Build for architecture <i>ARCH</i> when using <b>git-pbuilder</b> (either via <b>--git-pbuilder</b>, <b>--git-qemubuilder</b> or the corresponding configuration file options). If unset no architecture is passed to <b>git-pbuilder</b>.</dd> 
<dt><b>--git-pbuilder-autoconf</b></dt> 
<dd>Whether to try to autoconfigure <b>git-pbuilder</b> or to rely on the settings in .pbuilderrc. See the <b>git-pbuilder</b> manpage for details. Only takes effect when using <b>git-pbuilder</b> (either via <b>--git-pbuilder</b>, <b>--git-qemubuilder</b> or the corresponding configuration file options).</dd> 
<dt><b>--git-pbuilder-options</b></dt> 
<dd>Options to pass to pbuilder when building via <b>git-pbuilder</b> (either via <b>--git-pbuilder</b>, <b>--git-qemubuilder</b> or the corresponding configuration file options). It does so by using the <b>GIT_PBUILDER_OPTIONS</b> environment variable to pass options to <b>git-pbuilder</b>. <p>As an example, to tell pbuilder to use an alternate .pbuilderrc file, you may run <b>gbp buildpackage</b> with <b>--git-pbuilder-options=</b><i>&quot;--configfile</i> <i>/tmp/my/pbuilderrc&quot;</i>. See <b>pbuilder</b>(8) for more options to pass through here.</p> <p>If unset the <b>GIT_PBUILDER_OPTIONS</b> environment variable will be left untouched.</p> </dd> 
<dt><b>--git-notify=</b>[auto|on|off]</dt> 
<dd>Whether to send a desktop notification after the build. This needs python3-notify2 installed.</dd>
</dl> <h3>HOOK OPTIONS</h3>
<p>Hooks allow you to run arbitrary commands at different stages of the build. These options configure what will be run:</p>
<dl> 
<dt><b>--git-preexport=</b><i>COMMAND</i></dt> 
<dd>Execute <i>COMMAND</i> before exporting the source tree. Valid only if --git-export-dir has been specified. <p>Exported environment variables are: <b>GBP_GIT_DIR</b> (the repository the package is being built from), <b>GBP_BUILD_DIR</b> (the build dir).</p> </dd> 
<dt><b>--git-postexport=</b><i>COMMAND</i></dt> 
<dd>Execute <i>COMMAND</i> after exporting the source tree. Valid only if --git-export-dir has been specified. The working directory of this hook is the toplevel directory of the exported source tree. <p>Exported environment variables are: <b>GBP_GIT_DIR</b> (the repository the package is being built from), <b>GBP_TMP_DIR</b> (the temporary directory where the sources have been initially exported).</p> </dd> 
<dt><b>--git-prebuild=</b><i>COMMAND</i></dt> 
<dd>Execute <i>COMMAND</i> from the build directory before calling debuild or the application specified via <b>--git-builder</b>. <p>Exported environment variables are: <b>GBP_GIT_DIR</b> (the repository the package is being built from), <b>GBP_BUILD_DIR</b> (the build dir).</p> </dd> 
<dt><b>--git-postbuild=</b><i>COMMAND</i></dt> 
<dd>Execute <i>COMMAND</i> after successful build. The working directory of this hook is the directory the package was built in. <p>Exported environment variables are: <b>GBP_CHANGES_FILE</b> (the name of the generated changes file), <b>GBP_BUILD_DIR</b> (the build dir).</p> </dd> 
<dt><b>--git-posttag=</b><i>COMMAND</i></dt> 
<dd>Execute <i>COMMAND</i> after tagging a new version. The working directory of this hook is the toplevel directory of the Git repository. <p>Exported environment variables are: <b>GBP_TAG</b> (the name of the generated tag), <b>GBP_BRANCH</b> (the branch the package was built from) and <b>GBP_SHA1</b> (the sha1 of the commit the tag was created at).</p> </dd> 
<dt><b>--git-[no-]hooks</b></dt> 
<dd>Enable running all (cleaner, preexport, postexport, prebuild, postbuild, and posttag) hooks. Note: the <b>--git-builder</b> command is not affected by this option.</dd>
</dl> <h3>TAGGING OPTIONS</h3>
<dl> 
<dt><b>--git-tag</b></dt> 
<dd>Add a git tag after a successful build. It tags the currently checked out commit except when you're on a patch-queue branch. In that case the corresponding debian branch is tagged. <p>This is a command line only option that cannot be specified via <i>gbp.conf</i>.</p> </dd> 
<dt><b>--git-[no-]sign-tags</b></dt> 
<dd>GPG sign all created tags.</dd> 
<dt><b>--git-keyid=</b><i>GPG-KEYID</i></dt> 
<dd>Use this keyid for gpg signing tags.</dd> 
<dt><b>--git-debian-tag=</b><i>TAG-FORMAT</i></dt> 
<dd>Use this tag format when tagging Debian versions, default is <i>debian/%(version)s</i>.</dd> 
<dt><b>--git-debian-tag-msg=</b><i>tag-msg-format</i></dt> 
<dd>Use this tag message format when signing Debian versions, default is <i>%(pkg)s Debian release %(version)s</i></dd> 
<dt><b>--git-retag</b></dt> 
<dd>Don't fail tag operations if a tag with the same version already exists. This is a command line only option that cannot be specified via <i>gbp.conf</i>.</dd> 
<dt><b>--git-tag-only</b></dt> 
<dd>Don't build, only tag and run post-tag hooks. This is a command line only option that cannot be specified via <i>gbp.conf</i>.</dd>
</dl> <h3>BUILD AREA OPTIONS</h3>
<p><b>gbp buildpackage</b> can export the source tree to a different build-area before performing the build. This options specify if and how this is done:</p>
<dl> 
<dt><b>--git-export-dir=</b><i>DIRECTORY</i></dt> 
<dd>Export the current branch head (or the treeish object given via <b>--git-export</b> to <i>DIRECTORY</i> before building. If unset the source will not be exported before starting the build.</dd> 
<dt><b>--git-export=</b><i>TREEISH</i></dt> 
<dd>Instead of exporting the current branch head, export the treeish object <i>TREEISH</i>. The special name <i>INDEX</i> exports the current index whereas the special name <i>WC</i> exports the current working copy as is. <p>Note that using <i>WC</i> enables the <b>--git-ignore-branch</b> and <b>--git-ignore-new</b> options as well since when exporting the working copy there's no point in enforcing any branch or modification checks.</p> </dd> 
<dt><b>--git[-no]-purge</b></dt> 
<dd>Purge (remove) temporary build area after build. This is the default but it can be turned off for e.g. debugging purposes.</dd> 
<dt><b>--git-[no-]overlay</b></dt> 
<dd>Extract upstream tarball from <b>tarball-dir</b> when using the <b>export-dir</b> option (in analogy to mergeWithUpstream in svn-bp). Also remove debian/ if contained in the upstream tarball in case of 2.0 and 3.0 source formats. <p>This option allows one to keep only the debian/ dir in the version control system.</p> </dd>
</dl> <h3>SAFETY OPTIONS</h3>
<p>In order to make sure what you build is what you upload <b>gbp buildpackage</b> performs several safety checks. These options allow one to configure and disable them:</p>
<dl> 
<dt><b>--git-debian-branch</b>=<i>BRANCH_NAME</i></dt> 
<dd>If you're not on this branch when invoking <b>gbp buildpackage</b> it will fail. Default is <i>master</i>. This is done to make sure you don't accidentally release from a topic branch. Not being on this branch will be ignored when using <b>--git-ignore-new</b>.</dd> 
<dt><b>--git-ignore-branch</b></dt> 
<dd>Don't check if the current branch matches <i>DEBIAN-BRANCH</i>.</dd> 
<dt><b>--git-[no-]ignore-new</b></dt> 
<dd>Don't abort if there are uncommitted changes in the source tree or the current branch doesn't match the <i>DEBIAN-BRANCH</i>.</dd>
</dl> <h3>COLOR AND VERBOSITY OPTIONS</h3>
<dl> 
<dt><b>--git-verbose</b></dt> 
<dd>Verbose execution. Useful for debugging and bug reports.</dd> 
<dt><b>--git-color=</b>[auto|on|off]</dt> 
<dd>Whether to use colored output.</dd> 
<dt><b>--git-color-scheme</b>=<i>COLOR_SCHEME</i></dt> 
<dd>Colors to use in output (when color is enabled). The format for COLOR_SCHEME is '&lt;debug&gt;:&lt;info&gt;:&lt;warning&gt;:&lt;error&gt;'. Numerical values and color names are accepted, empty fields imply the default color. For example --git-color-scheme='cyan:34::' would show debug messages in cyan, info messages in blue and other messages in default (i.e. warning and error messages in red).</dd>
</dl> <h2>EXAMPLES</h2>
<p>Build a package without passing any arguments, simply using package specific options from <i>debian/gbp.conf</i> and user scpecific options from <i>~/.gbp.conf</i> (if any). By default will run <b>debuild</b> in current directory:</p>

<pre>      gbp buildpackage
    </pre>
<p>Build a source-only package that can be signed and uploaded to Debian:</p>

<pre>      gbp buildpackage -S -d
    </pre>
<p>Build a Debian package using <b>git-pbuilder</b> which in turn invokes <b>cowbuilder</b>. Instruct cowbuilder to build within a Wheezy chroot for i386.</p>

<pre>      <b>gbp buildpackage</b> --git-pbuilder --git-arch=i386 --git-dist=wheezy
    </pre>
<p>Note that the above needs a <b>cowbuilder</b> chroot already. This can be created using:</p>

<pre>      DIST=wheezy ARCH=i386 <b>git-pbuilder</b> create
    </pre>
<p>To export the source tree without performing any build you can use:</p>

<pre>      gbp buildpackage --git-export-dir=/where/to/export --git-builder=/bin/true --git-no-pbuilder --git-no-hooks --git-no-purge
    </pre> <h2>CONFIGURATION FILES</h2>
<p>Several <i>gbp.conf</i> files are parsed to set defaults for the above command-line arguments. See the <b>gbp.conf</b>(5) manpage for details.</p>
<p>All options in the config files must be specified without the 'git-' prefix. So e.g. <b>--git-debian-branch</b>=<i>debian/latest</i> becomes in <i>gbp.conf</i>:</p>

<pre>      [buildpackage]
      debian-branch = debian/latest
    </pre> <h2>SEE ALSO</h2>
<p><b>gbp-import-dsc</b>(1), <b>gbp-import-dscs</b>(1), <b>gbp-import-orig</b>(1), <b>gbp-dch</b>(1), <b>git-pbuilder</b>(1), <b>cowbuilder</b>(8), <b><a href="/docs/linux/man/1-dpkg-source/">dpkg-source</a></b>(1), <b><a href="/docs/linux/man/1-git-submodule/">git-submodule</a></b>(1), <b>gbp.conf</b>(5), <b><a href="/docs/linux/man/1-debuild/">debuild</a></b>(1), <b><a href="/docs/linux/man/1-git/">git</a></b>(1), <b>pristine-tar</b>(1), <br/> The Git-Buildpackage Manual ⟨file:///usr/share/doc/git-buildpackage/manual-html/index.html⟩</p> <h2>AUTHOR</h2>
<p>Guido Günther &lt;agx@sigxcpu.org&gt;</p>

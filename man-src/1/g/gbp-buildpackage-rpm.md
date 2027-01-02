---
title: "gbp-buildpackage-rpm(1)"
name: "gbp-buildpackage-rpm"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbp-buildpackage-rpm/"
description: "gbp-buildpackage-rpm – Build RPM packages from a Git repository"
---

<p>gbp-buildpackage-rpm – Build RPM packages from a Git repository</p> <h2>SYNOPSIS</h2>
<pre><code>gbp buildpackage-rpm
[--git-[no-]ignore-new] [--git-tag] [--git-verbose] [--git-color=[auto|on|off]] [--git-color-scheme= COLOR_SCHEME] [--git-notify=[auto|on|off]] [--git-tmp-dir= DIRECTORY] [--git-vendor= VENDOR] [--git-native[auto|on|off]] [--git-upstream-branch= TREEISH] [--git-packaging-branch= BRANCH_NAME] [--git-ignore-branch] [--git-[no-]submodules] [--git-builder= BUILD_CMD] [--git-cleaner= CLEAN_CMD] [--git-[no-]sign-tags] [--git-keyid= GPG-KEYID] [--git-posttag= COMMAND] [--git-postbuild= COMMAND] [--git-postexport= COMMAND] [--git-prebuild= COMMAND] [--git-preexport= COMMAND] [--git-[no-]build] [--git-[no-]hooks] [--git-packaging-tag= TAG-FORMAT] [--git-upstream-tag= TAG-FORMAT] [--git-force-create] [--git-no-create-orig] [--git-upstream-tree= [TAG|BRANCH|TREEISH]] [--git-tarball-dir= DIRECTORY] [--git-compression-level= LEVEL] [--git-export-dir= DIRECTORY] [--git-export= TREEISH] [--git-packaging-dir= DIRECTORY] [--git-spec-file= FILEPATH] [--git-export-sourcedir= DIRECTORY] [--git-export-specdir= DIRECTORY] [--git-[no-]pristine-tar] [--git-[no-]pristine-tar-commit] [--git-tag-only] [--git-retag] [--git-mock] [--git-dist= DISTRIBUTION] [--git-arch= ARCHITECTURE] [--git-mock-options= OPTIONS] [--git-mock-root= ROOT] [--git-spec-vcs-tag= TAG_FORMAT]</code></pre><h2>DESCRIPTION</h2>
<p><b>gbp buildpackage-rpm</b> is used to build RPM packages from a Git repository. It is an RPM counterpart for the <b>gbp buildpackage</b> tool that is designed for building Debian packages.</p>
<p><b>gbp buildpackage-rpm</b> will, in order:</p>
<dl> 
<dt>•</dt> 
<dd>Verify that it is being executed from the proper location.</dd> 
<dt>•</dt> 
<dd>Verify that the repository doesn't contain any uncommitted source changes.</dd> 
<dt>•</dt> 
<dd>Verify that it is being executed from the correct branch.</dd> 
<dt>•</dt> 
<dd>Export packaging files to a separate build area.</dd> 
<dt>•</dt> 
<dd>Create an orig source tarball if it doesn't exist.</dd> 
<dt>•</dt> 
<dd>Call <a href="/docs/linux/man/1-rpmbuild/">rpmbuild</a>(1) (or the application specified via <b>--git-builder</b>), passing along all command line arguments that don't start with --git-.</dd> 
<dt>•</dt> 
<dd>(Optionally) tag the tree after a successful build.</dd> 
<dt>•</dt> 
<dd>(Optionally) call a post build hook - e.g. to run <b>rpmlint</b>.</dd> 
<dt>•</dt> 
<dd>(Optionally) call a post tag hook - e.g. to push the results to a remote repository after creating the tag.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--git-[no-]ignore-new</b></dt> 
<dd>Don't abort if there are uncommitted changes in the source tree or the current branch doesn't match the <i>PACKAGING-BRANCH</i>.</dd> 
<dt><b>--git-tag</b></dt> 
<dd>Add a git tag after a successful build.</dd> 
<dt><b>--git-builder=</b><i>BUILD_CMD</i></dt> 
<dd>Use <i>BUILD_CMD</i> instead of <b>rpmbuild -ba</b>.</dd> 
<dt><b>--git-cleaner=</b><i>CLEAN_CMD</i></dt> 
<dd>Use <i>CLEAN_CMD</i>.</dd> 
<dt><b>--git-verbose</b></dt> 
<dd>Verbose execution</dd> 
<dt><b>--git-color=</b>[auto|on|off]</dt> 
<dd>Whether to use colored output.</dd> 
<dt><b>--git-color-scheme=</b><i>COLOR_SCHEME</i></dt> 
<dd>Colors to use in output (when color is enabled). The format for COLOR_SCHEME is '&lt;debug&gt;:&lt;info&gt;:&lt;warning&gt;:&lt;error&gt;'. Numerical values and color names are accepted, empty fields imply the default color. For example --git-color-scheme='cyan:34::' would show debug messages in cyan, info messages in blue and other messages in default (i.e. warning and error messages in red).</dd> 
<dt><b>--git-notify=</b>[auto|on|off]</dt> 
<dd>Whether to send a desktop notification after the build.</dd> 
<dt><b>--git-tmp-dir</b>=<i>DIRECTORY</i></dt> 
<dd>Base directory under which temporary directories are created.</dd> 
<dt><b>--git-vendor</b>=<i>VENDOR</i></dt> 
<dd>Distribution vendor name.</dd> 
<dt><b>--git-native=</b>[auto|on|off]</dt> 
<dd>Define the 'nativity' of a package. The default value <i>auto</i> makes <b>gbp buildpackage-rpm</b> to guess. Guessing is based on the existence of upstream branch.</dd> 
<dt><b>--git-upstream-branch</b>=<i>BRANCH_NAME</i></dt> 
<dd>Branch to build the orig tarball from if <b>--git-upstream-tree</b> is set to <i>BRANCH</i>. Default is <i>upstream</i>.</dd> 
<dt><b>--git-packaging-branch</b>=<i>BRANCH_NAME</i></dt> 
<dd>If you're not on this branch when invoking <b>gbp buildpackage-rpm</b> it will fail. Default is <i>master</i>. This is done to make sure you don't accidentally release from a topic branch. Not being on this branch will be ignored when using <b>--git-ignore-new</b>.</dd> 
<dt><b>--git-ignore-branch</b></dt> 
<dd>Don't check if the current branch matches <i>PACKAGING-BRANCH</i>.</dd> 
<dt><b>--git-[no-]submodules</b></dt> 
<dd>Include git submodules in the orig tarball.</dd> 
<dt><b>--git-[no-]sign-tags</b></dt> 
<dd>GPG sign all created tags.</dd> 
<dt><b>--git-keyid=</b><i>GPG-KEYID</i></dt> 
<dd>Use this keyid for gpg signing tags.</dd> 
<dt><b>--git-posttag=</b><i>COMMAND</i></dt> 
<dd>Execute <i>COMMAND</i> after tagging a new version. <p>Exported environment variables are: <b>GBP_TAG</b> (the name of the generated tag), <b>GBP_BRANCH</b> (the branch the package was built from) and <b>GBP_SHA1</b> (the sha1 of the commit the tag was created at).</p> </dd> 
<dt><b>--git-postbuild=</b><i>COMMAND</i></dt> 
<dd>Execute <i>COMMAND</i> after successful build. <p>Exported environment variables are: <b>GBP_CHANGES_FILE</b> (the name of the generated changes file), <b>GBP_BUILD_DIR</b> (the build dir).</p> </dd> 
<dt><b>--git-preexport=</b><i>COMMAND</i></dt> 
<dd>Execute <i>COMMAND</i> before exporting the source tree. <p>Exported environment variables are: <b>GBP_GIT_DIR</b> (the repository the package is being built from), <b>GBP_TMP_DIR</b> (the temporary directory where the sources have been initially exported).</p> </dd> 
<dt><b>--git-postexport=</b><i>COMMAND</i></dt> 
<dd>Execute <i>COMMAND</i> after exporting the source tree. <p>Exported environment variables are: <b>GBP_GIT_DIR</b> (the repository the package is being built from), <b>GBP_TMP_DIR</b> (the temporary directory where the sources have been initially exported).</p> </dd> 
<dt><b>--git-prebuild=</b><i>COMMAND</i></dt> 
<dd>Execute <i>COMMAND</i> from the build directory before calling rpmbuild or the application specified via <b>--git-builder</b>. <p>Exported environment variables are: <b>GBP_GIT_DIR</b> (the repository the package is being built from), <b>GBP_BUILD_DIR</b> (the build dir).</p> </dd> 
<dt><b>--git-[no-]build</b></dt> 
<dd>Enable builder. Note: <b>--git-no-build</b> causes the postbuild hook to be disabled, too.</dd> 
<dt><b>--git-[no-]hooks</b></dt> 
<dd>Enable running all (cleaner, preexport, postexport, prebuild, postbuild, and posttag) hooks. Note: the <b>--git-builder</b> command is not affected by this option.</dd> 
<dt><b>--git-packaging-tag=</b><i>TAG-FORMAT</i></dt> 
<dd>Use this tag format when tagging released versions of the package.</dd> 
<dt><b>--git-upstream-tag=</b><i>TAG-FORMAT</i></dt> 
<dd>Use this tag format when looking for tags of upstream versions, default is <i>upstream/%(version)s</i>.</dd> 
<dt><b>--git-force-create</b></dt> 
<dd>Force creation of an orig tarball (overwriting a pre-existing one if present).</dd> 
<dt><b>--git-no-create-orig</b></dt> 
<dd>Don't try to create any orig tarball.</dd> 
<dt><b>--git-export-dir=</b><i>DIRECTORY</i></dt> 
<dd>Export the packaging files from the current branch head (or the treeish object given via <b>--git-export</b> to <i>DIRECTORY</i> before building.</dd> 
<dt><b>--git-export-sourcedir</b>=<i>DIRECTORY</i> , <b>--git-export-specdir</b>=<i>DIRECTORY</i></dt> 
<dd>Subdirectories under export directory where packaging files are exported. The default build options of rpmbuild builder are also adjusted accordingly.</dd> 
<dt><b>--git-export=</b><i>TREEISH</i></dt> 
<dd>Instead of exporting the current branch head, export the treeish object <i>TREEISH</i>. The special name <i>INDEX</i> exports the current index, <i>WC</i>) exports all files in the current working directory.</dd> 
<dt><b>--git-packaging-dir=</b><i>DIRECTORY</i></dt> 
<dd>Subdirectory that contains the RPM packaging files.</dd> 
<dt><b>--git-spec-file=</b><i>FILEPATH</i></dt> 
<dd>Relative path to the spec file to use. Special value <i>auto</i> causes <b>gbp buildpackage-rpm</b> to search and guess. Other values cause the <b>--git-packaging-dir</b> option to be ignored: the directory of the spec file is used, instead.</dd> 
<dt><b>--git-upstream-tree=</b><i>[TAG|BRANCH|TREEISH]</i></dt> 
<dd>How to find the upstream sources used to generate the tarball. <i>TAG</i> looks at a tag corresponding to the version in the changelog. <i>BRANCH</i> looks at the upstream branch given via the <b>--git-upstream-branch</b> option. Other values are interpreted as treeishs. <p>This doesn't have any effect if <b>--git-pristine-tar</b> is being used.</p> </dd> 
<dt><b>--git-tarball-dir=</b><i>DIRECTORY</i></dt> 
<dd>Search for original tarballs in <i>DIRECTORY</i> instead of generating them.</dd> 
<dt><b>--git-compression-level=</b><i>LEVEL</i></dt> 
<dd>Specifies the upstream tarball compression level if an upstream tarball needs to be built.</dd> 
<dt><b>--git-tag-only</b></dt> 
<dd>Don't build, only tag and run post-tag hooks.</dd> 
<dt><b>--git-retag</b></dt> 
<dd>Don't fail tag operations if a tag with the same version already exists, but, overwrite the existing tag, instead.</dd> 
<dt><b>--git-pristine-tar</b></dt> 
<dd>Use pristine-tar when generating the upstream tarball if it doesn't exist.</dd> 
<dt><b>--git-pristine-tar-commit</b></dt> 
<dd>Commit the pristine-tar delta to the pristine-tar branch if a new tarball was generated and the pristine-tar data isn't already there.</dd> 
<dt><b>--git-mock</b></dt> 
<dd>Use mock to build the rpms by invoking <b>gbp-builder-mock</b>.</dd> 
<dt><b>--git-dist</b></dt> 
<dd>Build for this distribution when using mock (e.g.: epel-6).</dd> 
<dt><b>--git-arch</b></dt> 
<dd>Build for this architecture when using mock, default is to build for the current host architecture.</dd> 
<dt><b>--git-mock-root</b></dt> 
<dd>The mock root to use. Defaults to <i>DIST</i>-<i>ARCH</i> from above.</dd> 
<dt><b>--git-mock-options</b></dt> 
<dd>Additional options to pass to mock. Default is to pass no additional options.</dd> 
<dt><b>--git-spec-vcs-tag</b>=<i>TAG_FORMAT</i></dt> 
<dd><b>gbp buildpackage-rpm</b> always automatically sets/updates the 'VCS:' tag in the spec file after exporting. This option defines the format string for the 'VCS:' tag. An empty value causes no 'VCS:' tag to be inserted and possible old 'VCS:' tag to be removed. Otherwise, the old 'VCS:' tag is updated or a new 'VCS:' tag is added if one does not exist. In the format string '%(tagname)s' expands to the long tag name (from git-describe) and '%(commit)s' expans to the sha1 of the exported commit.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Only build a source RPM with <b>rpmbuild</b></p>

<pre>      <b>gbp buildpackage-rpm</b> -bs
    </pre>
<p>Build an RPM package with <b>rpmbuild</b> on a custom branch with the uncommitted changes included.</p>

<pre>      <b>gbp buildpackage-rpm</b> --git-ignore-branch --git-export=WC
    </pre> <h2>CONFIGURATION FILES</h2>
<p>Several <i>gbp.conf</i> files are parsed to set defaults for the above command-line arguments. See the <b>gbp.conf</b>(5) manpage for details.</p>
<p>All options in the config files are specified without the 'git-' prefix.</p> <h2>SEE ALSO</h2>
<p><b>gbp-import-srpm</b>(1), <b>gbp-pq-rpm</b>(1), <b>gbp-rpm-ch</b>(1), <b><a href="/docs/linux/man/8-rpmbuild/">rpmbuild</a></b>(8), <b><a href="/docs/linux/man/1-mock/">mock</a></b>(1), <b>gbp.conf</b>(5), <b><a href="/docs/linux/man/1-debuild/">debuild</a></b>(1), <b><a href="/docs/linux/man/1-git/">git</a></b>(1), <b>pristine-tar</b>(1), <br/> The Git-Buildpackage Manual ⟨file:///usr/share/doc/git-buildpackage/manual-html/index.html⟩</p> <h2>AUTHOR</h2>
<p>Markus Lehtonen &lt;markus.lehtonen@linux.intel.com&gt;</p>

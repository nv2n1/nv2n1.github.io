---
title: "svn-buildpackage(1)"
name: "svn-buildpackage"
section: "1"
letter: "s"
url: "/docs/linux/man/1-svn-buildpackage/"
description: "svn-buildpackage – build Debian packages from SVN repository"
---

<p>svn-buildpackage – build Debian packages from SVN repository</p> <h2>SYNOPSIS</h2>
<pre><code>svn-buildpackage [[ OPTIONS... ] [ OPTIONS for dpkg-buildpackage ]]</code></pre><h2>DESCRIPTION</h2>
<p>Builds a Debian package from a Subversion repository. The source code repository must be in the format created by <b>svn-inject</b>, and this script must be executed from the working directory (trunk/<i>package</i>).</p>
<p>By default, the working directory is used as the main source directory (assuming the whole upstream source is being stored in the repository). The alternative is so called &quot;merge mode&quot;. With this method, only the debian directory (and maybe some other modified files) are stored in the repository. At build time, the contents of the svn trunk are copied to the extracted tarball contents (and can overwrite parts of it). To choose this working model, set the <b>svn</b> property <i>mergeWithUpstream</i> on the debian directory</p>
 <pre>$ svn propset mergeWithUpstream 1 debian
      </pre> <p><i>mergeWithUpstream</i> requires that the build system can prepare a tarball, typically using <b>make dist</b> and autotools. All upstream packages will have some form of tarball creation support and native packages that use autotools or which have internal tarball support can use <i>mergeWithUpstream</i> to handle generated files that are needed to build the package but are not present in SVN. See the HOWTO guide for examples of how this can be done. Native packages that do not use autotools and do not have internal tarball support can still add generated files to the source package tarball using the <i>useNativeDist</i> make target in the top level Makefile. This custom target must be idempotent and only modify / generate the desired files using only the exported SVN source and build dependencies. To allow <b>svn-buildpackage</b> to use an <b>make native-dist</b> target in your top level Makefile, set the <i>useNativeDist</i> property on the ./debian/ directory:</p>
 <pre>$ svn propset useNativeDist 1 debian
      </pre> <p>The default behaviour of <b>svn-buildpackage</b> is as follows:</p>
<p>Check the working directory, complain on uncommited files (also see <b>--svn-ignore-new</b>)</p>
<p>Copy the orig tarball to the build area if necessary (also see <b>--svn-no-links</b>)</p>
<p>Extract the tarball (in merge mode) or export the svn work directory to the build directory (also see below and <b>--svn-no-links</b>)</p>
<p>Build with <b>dpkg-buildpackage</b> (also see <b>--svn-builder</b>, <b>--svn-lintian</b>, etc.)</p>
<p>Create a changelog entry for the future version</p> <h2>OPTIONS</h2>
<p><b>svn-buildpackage</b> accepts the following options on the command-line:</p>
<p><b>--svn-builder=COMMAND</b></p>
<p>Specifies alternative build command instead of <b>dpkg-buildpackage</b>, eg. <b>debuild</b>, <b>pdebuild</b>, etc. Every parameter that <b>svn-buildpackage</b> doesn't know (<i>--svn-*</i>) is passed to <b>COMMAND</b>. There is no difference between the command line and config file parameters . They are used at the same time.</p><p>WARNING: shell quotation rules do not completely apply here, better use wrappers for complex constructs. Using this option may break <i>--svn-lintian</i> and <i>--svn-move</i> functionality. Some functions may be disabled when a custom build command is used because the output file location is not predictable.</p>
<p>Default: use <b>dpkg-buildpackage</b>.</p> <p><b>--svn-ignore-new</b> | <b>--svn-ignore</b></p>
<p>Don't stop on svn conflicts or new/changed files. To set this behaviour for single files set the <b>deb:ignoreM</b> property to 1 on them. Also see documentation of the svn:ignore property in the SVN book.</p><p>Default: Stop on conflicts or new/changed files.</p> <p><b>--svn-dont-clean</b></p>
<p>Don't run debian/rules clean.</p><p>Default: clean first</p> <p><b>--svn-no-links</b></p>
<p>Don't use file links but try to export or do hard copies of the working directory. This is useful if your package fails to build because some files, empty directories, broken links, ... cannot be transported with in the default link-copy mode.</p><p>Default: use links where possible.</p> <p><b>--svn-dont-purge</b></p>
<p>Don't remove the build directory when the build is done.</p><p>Default: remove after successful build.</p> <p><b>--svn-reuse</b></p>
<p>If possible, reuse an existing build directory in subsequent builds. The build directory is not purged after the build, it is not renamed when a build starts and the files are just copied over into it. Useful in <i>mergeWithUpstream</i> mode with large packages.</p><p>Default: build directory is removed.</p> <p><b>--svn-rm-prev-dir</b></p>
<p>If a previous build directory is found, remove it before building instead of renaming it. If <i>--svn-reuse</i> is also given in the same line, the reuse behaviour occurs.</p><p>Default: rename old directories with a '<b>obsolete</b>' suffix.</p> <p><b>--svn-export</b></p>
<p>Just export the working directory and do necessary code merge operations, then exit.</p><p>Default: Off.</p> <p><b>--svn-tag</b></p>
<p>Final build: Tag, export, build cleanly &amp; make new changelog entry.</p><p>Default: Off.</p> <p><b>--svn-tag-only</b> | <b>--svn-only-tag</b></p>
<p>Don't build the package, do only the tag copy.</p><p>Default: Off.</p> <p><b>--svn-retag</b></p>
<p>If an existing target directory has been found while trying to create the tag copy, remove the target directory first.</p><p>Default: Off.</p> <p><b>--svn-noautodch</b></p>
<p>No new Debian changelog entry is added automatically.</p><p>Default: A new <i>UNRELEASED</i> changelog entry is set via <b>dch</b>.</p> <p><b>--svn-lintian</b></p>
<p>Run lintian on the resulting changes file when done.</p><p>Default: Off.</p> <p><b>--svn-move</b></p>
<p>When done, move the created files (as listed in .changes) to the parent directory, relative to the one where <b>svn-buildpackage</b> was started.</p><p>Default: Off.</p> <p><b>--svn-move-to=...</b></p>
<p>Specifies the target directory to which to move the generated files.</p><p>Default: Off. (Files are left where the build command puts them.)</p> <p><b>--svn-pkg=packagename</b></p>
<p>Overrides the detected package name. Use with caution since it could be set too late during the processing (eg. still have the old value when expanding shell variables).</p><p>Default: Off.</p> <p><b>--svn-arch=ARCH</b></p>
<p>Allows specifying the build architecture (e.g. i386 build on an amd64 machine).</p><p>Default: Off.</p> <p><b>--svn-override=var=value,anothervar=value</b></p>
<p>Overrides any config variable that has been autodetected or found in <i>.svn/deb-layout</i>.</p><p>Default: Off.</p> <p><b>--svn-prebuild</b> | <b>--svn-postbuild</b> | <b>--svn-pretag</b> | <b>--svn-posttag</b></p>
<p>Commands (hooks) to be executed before/after the build/tag command invocations, e.g. to download the orig tarballs from the archive. Shell code can be emdded here though it is not recommended. Various helping variables are available in the environment, see ENVIRONMENT VARIABLES below for detailed explanation.</p><p>Please note that the prebuild and postbuild hooks replace the normal prebuild and postbuild actions of <b>svn-buildpackage</b>. For prebuild, this means that the build dependencies will not be checked. For postbuild, this means that the resulting files won't be moved, and lintian will not be run.</p>
<p>Defaults: Off.</p> <p><b>--svn-noninteractive</b></p>
<p>With this parameter <b>svn-buildpackage</b> will not interact with the user.</p><p>Default: Off.</p> <p><b>--svn-savecfg</b></p>
<p>By default, <b>svn-buildpackage</b> used to create .svn/deb-layout on every invocation. Since version 0.6.22 this behaviour is deprecated.</p><p>With this parameter <b>svn-buildpackage</b> will (partly) replicate the old behaviour. In contrast to the deprecated behaviour, the <i>.svn/deb-layout</i> is regarded as a local override; the old behaviour simply ignored any versioned layout information if it found <i>.svn/deb-layout</i>.</p>
<p>This option was provided since it can be useful when creating a local override file.</p>
<p>Default: Off.</p> <p><b>--svn-download-orig</b></p>
<p>This option makes <b>svn-buildpackage</b> try to download the upstream tarball using <b>apt</b> and <b>uscan</b>.</p><p>Default: Off.</p> <p><b>--svn-verbose</b></p>
<p>More verbose program output.</p><p>Default: Off.</p> <p><b>-h</b> | <b>--help</b></p>
<p>Show the help message.</p> <h2>EXAMPLES</h2>
<p>For more detailed information on how to use <b>svn-buildpackage</b>, see the HOWTO <b>http://svn-bp.alioth.debian.org/</b>[1].</p>
<p>To start working with existing native Debian package from a *.dsc file, import it into the repository with command:</p>
 <pre>svn-inject package_0.1.dsc svn://host/debian/devel/packages
        </pre> <p>To start working with existing upstream package in Debian from a *.dsc file, import it into the repository with command:</p>
 <pre>svn-inject -o package_0.1-2.dsc svn://host/debian/devel/packages
        </pre> <p>Before building an upstream package, ensure the original source is available, e.g. if <b>uscan</b> is working:</p>
 <pre>svn mkdir ../tarballs
svn propset svn:ignore &quot;*&quot; ../tarballs
uscan --force-download --destdir ../tarballs
        </pre> <p>To test building the package from Subversion repository, use command below. Refer to <b><a href="/docs/linux/man/1-dpkg-buildpackage/">dpkg-buildpackage</a></b>(1) manual page for the <b>-us</b> etc. options:</p>
 <pre>svn-buildpackage --svn-lintian -us -uc -rfakeroot
        </pre> <p>To check that package build in a clean state, test it with <b>pbuilder</b>(1):</p>
 <pre>svn mkdir ../build-area  # To store results
svn propset svn:ignore &quot;*&quot; ../build-area
svn-buildpackage --svn-ignore-new --svn-builder=pdebuild
        </pre> <p>When a new upstream release becomes available, commit all changes and have the working tree in clean state. Then use <b>svn-upgrade</b>(1) to import the new release:</p>
 <pre>svn status   # Check that there are no uncommited changes
svn-upgrade --verbose ../package-2.0.tar.gz
        </pre> <h2>CONFIGURATION FILE</h2>
<p><b>svn-buildpackage</b>'s behaviour can be modified using the file ~/.svn-buildpackage.conf. Additional parts can be added in each package working directory using the file .svn/svn-buildpackage.conf. It is essentially a list of the long command line options (without leading minus signs), one argument per line (without quotes surrounding multi-word arguments). The variables are expanded with the system shell if shell variables are found there. Avoid ~ sign because of unreliable expansion: it is better to use $HOME instead. Example:</p>
 <pre>svn-builder=debuild -EPATH
svn-no-links
svn-override=origDir=$HOME/debian/upstream/$PACKAGE
# svn-ignore-new
#svn-lintian
        </pre> <h2>DIRECTORY LAYOUT HANDLING</h2>
<p>By default, <b>svn-buildpackage</b> expects a configuration file with path/url declaration, .svn/deb-layout. The values there can be overridden with the <b>--svn-override</b> option, see above. If a config file could not be found, the settings are autodetected following the usual assumptions about local directories and repository layout. In addition, the contents of a custom file debian/svn-deblayout will be imported during the initial configuration. Package maintainers can store this file in the repository to pass correct defaults to new <b>svn-buildpackage</b> users. The format is the same as in the file .svn/deb-layout. As an alternative to the debian/svn-deblayout file, maintainers can set Subversion properties for the debian/ directory; any properties of debian/ which have a name of the form <i>svn-bp:</i><i></i><i>PROP</i> will be the source of a <i>PROP</i> setting which has the value indicated by the first line of the property value. If a full svn URL is not given, the repository root will be prepended to this value.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables are exported by <b>svn-buildpackage</b> and can be used in hook commands or the package build system.</p>
<p>PACKAGE, package</p>
<p>The source package name.</p>
<p>SVN_BUILDPACKAGE</p>
<p>Version of <b>svn-buildpackage</b>.</p>
<p>TAG_VERSION, debian_version</p>
<p>The complete Debian version string, also used for the tag copy.</p>
<p>non_epoch_version</p>
<p>Same as <b>debian_version</b> but without any epoch strings.</p>
<p>upstream_version</p>
<p>Same as debian_version but without Debian extensions</p>
<p>guess_loc</p>
<p>Guessed upstream source package name in the pool, something like libm/libmeta-html-perl_3.2.1.0.orig.tar.gz</p>
<p>DIFFSRC</p>
<p>(experimental) shows the location of generated diff file</p>
<p>All the layout properties are exported to the environment, too. The following ones have meaning to <b>svn-buildpackage</b>.</p>
<p>buildArea</p>
<p>the location of build area directory</p>
<p>trunkUrl</p>
<p>the URL of the trunk directory for the current package.</p>
<p>tagsUrl</p>
<p>the URL of the tags base directory for the current package.</p>
<p>origDir</p>
<p>the local directory where the orig tarball should be located.</p>
<p>origUrl</p>
<p>the URL from where the orig tarball for the current package can be pulled from.</p>
<p>The following variables are understood by <b>svn-buildpackage</b>:</p>
<p>FORCETAG</p>
<p>Ignore the signs of an incomplete changelog and tag the repository anyway.</p>
<p>FORCEEXPORT</p>
<p>Export upstream source from the repository even if <b>mergeWithUpstream</b> property is set.</p>
<p>DEBIAN_FRONTEND</p>
<p>If <b>DEBIAN_FRONTEND</b> is set to 'noninteractive' <b>--svn-noninteractive</b> is called silently.</p> <h2>RECOMMENDATIONS</h2>
<p>Use shell aliases. Here are some examples for Bash:</p>
 <pre>alias svn-b=&quot;svn-buildpackage -us -uc -rfakeroot --svn-ignore&quot;
alias svn-br=&quot;svn-b --svn-dont-purge --svn-reuse&quot;
alias svn-bt=&quot;svn-buildpackage --svn-tag -rfakeroot&quot;
        </pre> <p>Those commands have respective meanings: build regardless of new or changed files; build regardless of new or changed files and reuse the build directory; build (for upload) and tag.</p>
<p>SSH is the easiest way to access remote repositories, although it usually requires entering a password more frequently with <b>svn-buildpackage</b>. Workarounds include using an ssh key without a passphrase (although this is insecure and still relatively slow), or the SSH connection caching feature present in recent versions of SSH. For details, see the <b>svn-buildpackage</b> manual.</p>
<p>Another way to get a remote link is using the Subversion DAV module (with SSL and Apache user authentication), see the <b>svn-buildpackage</b> HOWTO manual for details.</p> <h2>SEE ALSO</h2>
<p><b>/usr/share/doc/svn-buildpackage/</b>()</p>
<p>The svn-buildpackage HOWTO manual</p>
<p><b>svn-inject</b>(1)</p>
<p>puts a Debian source package into Subversion repository</p>
<p><b>svn-upgrade</b>(1)</p>
<p>upgrade source package from a new upstream revision</p>
<p><b><a href="/docs/linux/man/1-svn/">svn</a></b>(1)</p>
<p>Subversion command line client tool</p>
<p><b><a href="/docs/linux/man/1-dpkg-buildpackage/">dpkg-buildpackage</a></b>(1)</p>
<p>Debian source package tools</p>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1)</p>
<p>Debian package checker</p> <h2>AUTHORS</h2>
<p><b>Eduard Bloch</b></p>
<p>This manual page was written by Eduard Bloch in roff.</p>
<p><b>Goneri Le Bouder</b></p>
<p>Converted manpages to SGML.</p>
<p><b>Neil Williams</b></p>
<p>Converted manpages to DocBook XML and current Debian maintainer</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009 Eduard Bloch</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>http://svn-bp.alioth.debian.org/</dd>
</dl>
<p>http://svn-bp.alioth.debian.org/</p>

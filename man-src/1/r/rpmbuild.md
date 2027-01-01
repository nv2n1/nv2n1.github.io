---
title: "rpmbuild(1)"
name: "rpmbuild"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rpmbuild/"
description: "rpmbuild – Build RPM Package(s)"
---

<p>rpmbuild – Build RPM Package(s)</p> <h2>SYNOPSIS</h2>
<p>rpmbuild -b​STAGE [options] SPEC_FILE ...</p><p>rpmbuild -r​STAGE [options] SOURCE_PACKAGE ...</p><p>rpmbuild -t​STAGE [options] TAR_ARCHIVE ...</p><p>rpmbuild {--rebuild|--recompile} [options] SOURCE_PACKAGE ...</p><h2>DESCRIPTION</h2>
<p><b>rpmbuild</b> is used to build software packages in the RPM format, in an automated and repeatable manner.</p>
<p>An RPM package file (or <i>package</i>) consists of an archive of files and metadata used to install or erase the archived files. The metadata includes helper scripts, file attributes, and descriptive information about the package.</p>
<p>Packages come in two varieties: binary packages, used to encapsulate software to be installed, and source packages, containing the source code and recipe necessary to produce binary packages.</p> <h2>OPERATIONS</h2>
<p><b>-b</b>​<i>STAGE</i></p>
<p>Build <i>STAGE</i> from a spec file.</p>
<p><b>-r</b>​<i>STAGE</i></p>
<p>Build <i>STAGE</i> from a source RPM package.</p>
<p><b>-t</b>​<i>STAGE</i></p>
<p>Build <i>STAGE</i> from a <b><a href="/docs/linux/man/5-tar/">tar</a></b>(5) archive.</p>
<p><b>--rebuild</b>, <b>--recompile</b></p>
<p>Compatibility aliases for <b>-ra</b>.</p>
<p><i>STAGE</i> is a single-letter argument that specifies the target stage to build. This also executes all preceding stages unless stated (or configured) otherwise. Additional steps beyond the one specified, such as clean up, may also execute. See <b>BUILD PROCESS</b> and <b>OPTIONS</b> for details.</p> <h3>Building packages</h3>
<p>Use these <i>STAGE</i> arguments to produce RPM package files ready for installation and/or distribution.</p>
<p><b>a</b></p>
<p>Build both source and binary packages. This is not an actual stage but a combination of <b>b</b> and <b>s</b>, with the difference that packages built this way carry a &quot;cookie&quot; to indicate they came from the same build. On success, the build directory is removed.</p>
<p><b>b</b></p>
<p>Build just the binary packages. On success, the build directory is removed.</p>
<p><b>r</b></p>
<p>Build just the source package, checking for dynamic build dependencies. Executes the <b>%prep</b> and <b>%generate_buildrequires</b> stages before creating a package. See the <b>DYNAMIC BUILD DEPENDENCIES</b> section for details.</p>
<p><b>s</b></p>
<p>Build just the source package. No build stages are executed.</p> <h3>Partial builds</h3>
<p>Use these <i>STAGE</i> arguments to build or test the encapsulated software without producing RPM package files. Useful when packaging new software in RPM format and/or troubleshooting.</p>
<p>The corresponding spec sections are shown in parentheses where applicable.</p>
<p><b>p</b> (%prep)</p>
<p>Unpack the sources and apply any patches.</p>
<p><b>d</b> (%generate_buildrequires)</p>
<p>Check dynamic build dependencies and build the <i>buildreqs.nosrc.rpm</i> package if any are missing. Don't build anything else.</p>
<p><b>f</b> (%conf)</p>
<p>Configure the sources. This generally involves the equivalent of <b>./configure</b>.</p>
<p><b>c</b> (%build)</p>
<p>Compile the sources. This generally involves the equivalent of <b>make</b>.</p>
<p><b>i</b> (%install)</p>
<p>Install the binaries into the build root. This generally involves the equivalent of a <b>make install</b>.</p><p>For historical reasons, this also includes the %check stage by default.</p> <p><b>k</b> (%check)</p>
<p>Run any checks specified in the spec. This generally involves the equivalent of <b>make check</b>.</p>
<p><b>l</b></p>
<p>Do a &quot;list check&quot; - the <b>%files</b> section from the spec file is macro expanded, and checks are made to verify that each file exists. This requires a previous build up to the <b>%install</b> stage to have taken place.</p> <h2>ARGUMENTS</h2>
<p><i>SPEC_FILE</i></p>
<p>An RPM spec file.</p>
<p><i>SOURCE_PACKAGE</i></p>
<p>An RPM source package (with a <i>.src.rpm</i> extension)</p>
<p><i>TAR_ARCHIVE</i></p>
<p>A <b><a href="/docs/linux/man/5-tar/">tar</a></b>(5) archive, optionally compressed. To be directly buildable with <b>rpmbuild</b>, an archive must contain a spec file either by the name <i>Specfile</i> or one with a <i>.spec</i> extension.</p> <h2>OPTIONS</h2>
<p><b>--build-in-place</b></p>
<p>Build from locally checked out sources in the current working directory. The build tree is set up as if <b>%setup</b> was used, but <b>%builddir</b>/<b>%buildsubdir</b> points back to the current working directory. <b>%prep</b> is skipped entirely.</p>
<p><b>--clean</b></p>
<p>Remove the build tree after the packages are made (default).</p>
<p><b>--nobuild</b></p>
<p>Do not execute any build stages. Useful for testing out spec files.</p>
<p><b>--nocheck</b></p>
<p>Do not execute <b>%check</b> build stage even if present in spec.</p>
<p><b>--noclean</b></p>
<p>Do not execute <b>%clean</b> build stage even if present in spec.</p>
<p><b>--nodebuginfo</b></p>
<p>Do not generate debuginfo packages.</p>
<p><b>--nodeps</b></p>
<p>Do not verify build dependencies.</p>
<p><b>--noprep</b></p>
<p>Do not execute <b>%prep</b> build stage even if present in spec. This assumes there has been another <b>rpmbuild</b> run in which <b>%prep</b> has been already executed.</p>
<p><b>--rmsource</b></p>
<p>Remove the sources after the build (may also be used standalone, e.g. <b>rpmbuild</b> <b>--rmsource foo.spec</b>). Note that by definition, <b>NoSource</b> and <b>NoPatch</b> files are not sources and so, are not affected by this option.</p>
<p><b>--rmspec</b></p>
<p>Remove the spec file after the build (may also be used standalone, e.g. <b>rpmbuild</b> <b>--rmspec foo.spec</b>).</p>
<p><b>--rpmfcdebug</b></p>
<p>Print debug information on file classification and dependency generation.</p>
<p><b>--scm</b>=<i>SCM</i></p>
<p>Select the <i>SCM</i> to use with <b>%autosetup</b>, if one is not set in the spec file. Note that not all values for <i>SCM</i>, e.g., <b>patch</b> (the default) and <b>gendiff</b>, <b>git</b>, or <b>quilt</b> work interchangeably with all other patches and options stated in the %autosetup line, especially option <b>-p</b><b>N</b>.</p>
<p><b>--short-circuit</b></p>
<p>Skip straight to specified stage (i.e., skip all stages leading up to the specified stage). Only valid with <b>-bc</b>, <b>-bi</b>, and <b>-bb</b>. Useful for local testing only. Packages built this way will be marked with an unsatisfiable dependency to prevent their accidental use.</p>
<p><b>--with</b> <i>OPTION</i></p>
<p>Enable configure <i>OPTION</i> for build.</p>
<p><b>--without</b> <i>OPTION</i></p>
<p>Disable configure <i>OPTION</i> for build.</p>
<p>See <b>rpm-common</b>(8) for the options common to all operations.</p> <h2>BUILD PROCESS</h2>
<p>Packages are built in a number of logical steps, outlined below. The steps are executed from top to bottom, skipping any that aren't applicable to the spec.</p>
<p>Those steps that produce (intermediate) build artifacts or diagnostic output are called <i>stages</i>. They are denoted by a single-letter identifier in parentheses. You can tell <b>rpmbuild</b> to stop the build process at any stage (see <b>OPERATIONS</b> for details).</p>
<p>Some steps are implemented as build scriptlets whose contents is dumped in the <b>rpmbuild</b> output for diagnostic purposes. Their names are shown in parentheses following any stage identifier, prefixed with <b>%</b> if they correspond to a spec section or directive.</p>
<p>Binary packages are produced separately for one or more platforms, called <i>build</i> <i>targets</i>. By default, the current platform is the only build target. This can be overridden with <b>--target</b> or by declaring a <b>BuildArch</b> in the spec. See also <b>BUGS</b> for some related known issues.</p>

<ul> <li>Unpack source package or tar archive if either is given</li> <li>Determine build targets and repeat following steps for each in turn</li> <li>Load <b>rpm-config</b>(5), <b>rpm-rpmrc</b>(5) and <b>rpmbuild-config</b>(5) files for next build target</li> <li>Parse spec file</li> <li>Check static build dependencies</li> <li>Setup build workspace</li>
</ul> <ul> <li>Create build directory and set <b>%builddir</b> to its path (<b>mkbuilddir</b>)</li> <li>Export build environment to <b>%builddir</b>/<i>rpmbuild.env</i> file</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Execute build scriptlets to populate <b>%buildroot</b></dd>
</dl> <ul> <li>Unpack sources and apply any patches (<b>p</b>, <b>%prep</b>)</li> <li>Generate dynamic build dependencies (<b>d</b>, <b>%generate_buildrequires</b>)</li> <li>Check dynamic build dependencies</li> <li>Configure sources (<b>f</b>, <b>%conf</b>)</li> <li>Compile sources (<b>c</b>, <b>%build</b>)</li> <li>Install binaries into <b>%buildroot</b> (<b>i</b>, <b>%install</b>)</li> <li>Read dynamic spec parts</li> <li>Execute tests (<b>k</b>, <b>%check</b>)</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Process files to be packaged</dd>
</dl> <ul> <li>Populate file list for source packages</li> <li>Populate file list for binary packages based on <b>%files</b> manifest(s)</li>
</ul> <ul> <li>Add regular entries from <b>%buildroot</b></li> <li>Copy special entries to <b>%buildroot</b> (<b>%doc</b>, <b>%license</b>)</li> <li>Add special entries from <b>%buildroot</b></li>
</ul> <ul> <li>Perform file classification</li> <li>Generate runtime dependencies using <b>rpm-dependency-generators</b>(7)</li> <li>Check file list against <b>%buildroot</b> (<b>l</b>)</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Create packages</dd>
</dl> <ul> <li>Write binary packages to disk (<b>b</b>)</li> <li>Write source packages to disk (<b>s</b>)</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Clean up</dd>
</dl> <ul> <li>OBSOLETE: Perform explicit clean up (<b>%clean</b>)</li> <li>Perform implicit clean up (<b>rmbuild</b>)</li>
</ul> <p>For more information on the syntax, see <b>rpm-spec</b>(5).</p> <h2>DYNAMIC BUILD DEPENDENCIES</h2>
<p>When the <b>%generate_buildrequires</b> stage runs and some of the newly generated BuildRequires are not satisfied, <b>rpmbuild</b> creates an intermediate source package ending in <i>buildreqs.nosrc.rpm</i>, which has the new BuildRequires, and exits with code 11. This package can then be used in place of the original source package to resolve and install the missing build dependencies in the usual way, such as with <b>dnf-builddep</b>(8).</p>
<p>Multiple layers of dynamic build dependencies may exist in a spec file; the presence of specific BuildRequires on the system may yield new BuildRequires next time a build is performed with the same source package. The easiest way to ensure that all dynamic build dependencies are satisfied is to run the <b>-br</b> option, install the new dependencies of the <i>buildreqs.nosrc.rpm</i> package and repeat the whole procedure until <b>rpmbuild</b> no longer exits with code 11.</p>
<p>If the <b>-br</b> option is coupled with <b>--nodeps</b>, exit code 11 is always returned and a <i>buildreqs.nosrc.rpm</i> package is always created.</p> <h2>ENVIRONMENT</h2>
<p><b>RPM_BUILD_NCPUS</b></p>
<p>Overrides autodetection for the number of CPUs to use for parallelized sections of the build.</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a nonzero failure code otherwise.</p>
<p>Packages with a <b>%generate_buildrequires</b> section will return with code 11 when there are unmet <b>DYNAMIC BUILD DEPENDENCIES</b>.</p> <h2>EXAMPLES</h2>
<p><b>rpmbuild --rebuild hello-1.0-1.src.rpm</b></p>
<p>Build binary and source packages from the <i>hello-1.0-1.src.rpm</i> source package.</p>
<p><b>rpmbuild -bb --nocheck --with openssl hello.spec</b></p>
<p>Build binary packages from the <i>hello.spec</i> spec file, skipping the <b>%check</b> stage if present and enabling support for <b>openssl</b> build conditional (assuming one is specified in the spec).</p>
<p><b>rpmbuild -ta hello-2.0.tar.gz</b></p>
<p>Build binary and source packages from the compressed <i>hello-2.0.tar.gz</i> tarball, assuming the archive contains a legitimate spec file (see <i>TAR_ARCHIVE</i> for details).</p>
<p><b>rpmbuild -bc hello.spec</b></p>
<p>Build <i>hello.spec</i> up to and including the <b>%build</b> stage, ie. without producing actual packages.</p>
<p><b>rpmbuild -bi --short-circuit hello.spec</b></p>
<p>Only execute the <b>%install</b> stage of <i>hello.spec</i>, skipping all previous stages. This assumes a preceding run of at least up to the <b>%build</b> stage, see previous example. Useful to avoid full rebuilds when working on the <b>%files</b> section of a package.</p> <h2>FILES</h2>
<p>See <b>rpm-common</b>(8)</p> <h2>BUGS</h2>
<p>Building a spec that declares a <b>BuildArch</b> may cause unexpected behavior, in particular:</p>

<dl> 
<dt>•</dt> 
<dd>Macros defined before the <b>BuildArch</b> line will be expanded twice, which can yield unexpected results with <b>%global</b> in particular</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd>Using a <b>--target</b> that disagrees with the <b>BuildArch</b> results in undefined behavior</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gendiff/">gendiff</a></b>(1), <b><a href="/docs/linux/man/3-popt/">popt</a></b>(3), <b><a href="/docs/linux/man/8-rpm/">rpm</a></b>(8), <b>rpm-common</b>(8), <b>rpmbuild-config</b>(5), <b>rpm2cpio</b>(1), <b><a href="/docs/linux/man/8-rpmkeys/">rpmkeys</a></b>(8), <b>rpmspec</b>(1), <b>rpmsign</b>(1), <b>rpm-setup-autosign</b>(1) <b>rpm-macros</b>(7)</p>
<p><b>http://www.rpm.org/</b></p>

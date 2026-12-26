---

title: "dpkg-buildpackage(1)"
name: "dpkg-buildpackage"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpkg-buildpackage/"
description: "dpkg-buildpackage – build binary or source packages from sources"
---

<p>dpkg-buildpackage – build binary or source packages from sources</p> <h2>SYNOPSIS</h2>
<pre><code>dpkg-buildpackage [option...] [--] [filename.dsc|directory]</code></pre><h2>DESCRIPTION</h2>
<p><b>dpkg-buildpackage</b> is a program that automates the process of building a Debian package.</p>
<p>The <i>filename</i>.dsc and <i>directory</i> arguments are supported since dpkg 1.22.7. Their semantics are experimental.</p>
<p>It consists of the following steps:</p>
<dl> 
<dt><b>1.</b></dt> 
<dd>It runs the <b>preinit</b> hook before reading any source file. If a <b>.dsc</b> file has been specified it unpacks it anew and changes directory to it, if a <i>directory</i> has been specified it changes directory to it, otherwise it expects the current directory to contain the source tree. It prepares the build environment by setting various environment variables (see <b>ENVIRONMENT</b>), runs the <b>init</b> hook, and calls <b>dpkg-source --before-build</b> (unless <b>-T</b> or <b>--target</b> has been used).</dd> 
<dt><b>2.</b></dt> 
<dd>It checks that the build-dependencies and build-conflicts are satisfied (unless <b>-d</b> or <b>--no-check-builddeps</b> is specified).</dd> 
<dt><b>3.</b></dt> 
<dd>If one or more specific targets have been selected with the <b>-T</b> or <b>--target</b> option, it calls those targets and stops here. Otherwise it runs the <b>preclean</b> hook and calls <b>fakeroot debian/rules clean</b> to clean the build-tree (unless <b>-nc</b> or <b>--no-pre-clean</b> is specified).</dd> 
<dt><b>4.</b></dt> 
<dd>It runs the <b>source</b> hook and calls <b>dpkg-source -b</b> to generate the source package (if a <b>source</b> build has been requested with <b>--build</b> or equivalent options, and if no <b>.dsc</b> has been specified).</dd> 
<dt><b>5.</b></dt> 
<dd>It runs the <b>build</b> hook and calls <b>debian/rules</b> <i>build-target</i>, then runs the <b>binary</b> hook followed by <b>fakeroot debian/rules</b> <i>binary-target</i> (unless a source-only build has been requested with <b>--build=source</b> or equivalent options). Note that <i>build-target</i> and <i>binary-target</i> are either <b>build</b> and <b>binary</b> (default case, or if an <b>any</b> and <b>all</b> build has been requested with <b>--build</b> or equivalent options), or <b>build-arch</b> and <b>binary-arch</b> (if an <b>any</b> and not <b>all</b> build has been requested with <b>--build</b> or equivalent options), or <b>build-indep</b> and <b>binary-indep</b> (if an <b>all</b> and not <b>any</b> build has been requested with <b>--build</b> or equivalent options).</dd> 
<dt><b>6.</b></dt> 
<dd>It runs the <b>buildinfo</b> hook and calls <b>dpkg-genbuildinfo</b> to generate a <b>.buildinfo</b> file. Several <b>dpkg-buildpackage</b> options are forwarded to <b>dpkg-genbuildinfo</b>. If a <i>.dsc</i> has been specified, then it will be referenced in the generated <b>.buildinfo</b> file, as we can ascertain the provenance of the source tree.</dd> 
<dt><b>7.</b></dt> 
<dd>It runs the <b>changes</b> hook and calls <b>dpkg-genchanges</b> to generate a <b>.changes</b> file. The name of the <b>.changes</b> file will depend on the type of build and will be as specific as necessary but not more; the name will be:</dd>
</dl> <dl> 
<dt><i>source-name</i><b>_</b><i>binary-version</i><b>_</b><i>arch</i><b>.changes</b></dt> 
<dd>for a build that includes <b>any</b></dd> 
<dt><i>source-name</i><b>_</b><i>binary-version</i><b>_</b><b>all.changes</b></dt> 
<dd>otherwise for a build that includes <b>all</b></dd> 
<dt><i>source-name</i><b>_</b><i>source-version</i><b>_</b><b>source.changes</b>.</dt> 
<dd>otherwise for a build that includes <b>source</b></dd>
</dl> <p>Many <b>dpkg-buildpackage</b> options are forwarded to <b>dpkg-genchanges</b>.</p> <dl> 
<dt><b>8.</b></dt> 
<dd>It runs the <b>postclean</b> hook and if <b>-tc</b> or <b>--post-clean</b> is specified, it will call <b>fakeroot debian/rules clean</b> again.</dd> 
<dt><b>9.</b></dt> 
<dd>It calls <b>dpkg-source --after-build</b>.</dd> 
<dt><b>10.</b></dt> 
<dd>It runs the <b>check</b> hook and calls a package checker for the <b>.changes</b> file (if a command is specified in <b>DEB_CHECK_COMMAND</b> or with <b>--check-command</b>).</dd> 
<dt><b>11.</b></dt> 
<dd>It runs the <b>sign</b> hook and signs using the OpenPGP backend (as long as it is not an UNRELEASED build, or <b>--no-sign</b> is specified) to sign the <b>.dsc</b> file (if any, unless <b>-us</b> or <b>--unsigned-source</b> is specified), the <b>.buildinfo</b> file (unless <b>-ui</b>, <b>--unsigned-buildinfo</b>, <b>-uc</b> or <b>--unsigned-changes</b> is specified) and the <b>.changes</b> file (unless <b>-uc</b> or <b>--unsigned-changes</b> is specified).</dd> 
<dt><b>12.</b></dt> 
<dd>If a <b>.dsc</b> file has been specified, it removes the extracted source directory.</dd> 
<dt><b>13.</b></dt> 
<dd>It runs the <b>done</b> hook.</dd>
</dl> <h2>OPTIONS</h2>
<p>All long options can be specified both on the command line and in the <b>dpkg-buildpackage</b> system and user configuration files. Each line in the configuration file is either an option (exactly the same as the command line option but without leading hyphens) or a comment (if it starts with a ‘<b>#</b>’).</p>
<dl> 
<dt><b>--build=</b><i>type</i></dt> 
<dd>Specifies the build <i>type</i> from a comma-separated list of components (since dpkg 1.18.5). All the specified components get combined to select the single build type to use, which implies a single build run with a single <i>.changes</i> file generated. Passed to <b>dpkg-genchanges</b>. <p>The allowed values are:</p> </dd>
</dl> <dl> 
<dt><b>source</b></dt> 
<dd>Builds the source package. <p><b>Note</b>: When using this value standalone and if what you want is simply to (re-)build the source package from a clean source tree, using <b>dpkg-source</b> directly is always a better option as it does not require any build dependencies to be installed which are otherwise needed to be able to call the <b>clean</b> target.</p> </dd> 
<dt><b>any</b></dt> 
<dd>Builds the architecture specific binary packages.</dd> 
<dt><b>all</b></dt> 
<dd>Builds the architecture independent binary packages.</dd> 
<dt><b>binary</b></dt> 
<dd>Builds the architecture specific and independent binary packages. This is an alias for <b>any,all</b>.</dd> 
<dt><b>full</b></dt> 
<dd>Builds everything. This is an alias for <b>source,any,all</b>, and the same as the default case when no build option is specified.</dd>
</dl> 
<dl> 
<dt><b>-g</b></dt> 
<dd>Equivalent to <b>--build=source,all</b> (since dpkg 1.17.11).</dd> 
<dt><b>-G</b></dt> 
<dd>Equivalent to <b>--build=source,any</b> (since dpkg 1.17.11).</dd> 
<dt><b>-b</b></dt> 
<dd>Equivalent to <b>--build=binary</b> or <b>--build=any,all</b>.</dd> 
<dt><b>-B</b></dt> 
<dd>Equivalent to <b>--build=any</b>.</dd> 
<dt><b>-A</b></dt> 
<dd>Equivalent to <b>--build=all</b>.</dd> 
<dt><b>-S</b></dt> 
<dd>Equivalent to <b>--build=source</b>.</dd> 
<dt><b>-F</b></dt> 
<dd>Equivalent to <b>--build=full</b>, <b>--build=source,binary</b> or <b>--build=source,any,all</b> (since dpkg 1.15.8).</dd> 
<dt><b>--target=</b><i>target</i>[,...]</dt> 
 
<dt><b>--target</b> <i>target</i>[,...]</dt> 
 
<dt><b>-T</b>, <b>--rules-target=</b><i>target</i>[,...]</dt> 
<dd>Calls <b>debian/rules</b> <i>target</i> once per target specified, after having setup the build environment (except for calling <b>dpkg-source --before-build</b>), and stops the package build process here (since dpkg 1.15.0, long option since dpkg 1.18.8, multi-target support since dpkg 1.18.16). If <b>--as-root</b> is also given, then the command is executed as root (see <b>--root-command</b>). Note that known targets that are required to be run as root do not need this option (i.e. the <b>clean</b>, <b>binary</b>, <b>binary-arch</b> and <b>binary-indep</b> targets).</dd> 
<dt><b>--as-root</b></dt> 
<dd>Only meaningful together with <b>--target</b> (since dpkg 1.15.0). Requires that the target be run with root rights.</dd> 
<dt><b>-si</b></dt> 
 
<dt><b>-sa</b></dt> 
 
<dt><b>-sd</b></dt> 
 
<dt><b>-v</b><i>version</i></dt> 
 
<dt><b>-C</b><i>changes-description</i></dt> 
 
<dt><b>-m</b><i>maintainer-address</i></dt> 
 
<dt><b>-e</b><i>maintainer-address</i></dt> 
<dd>Passed unchanged to <b>dpkg-genchanges</b>. See its manual page.</dd> 
<dt><b>--build-by=</b><i>maintainer-address</i></dt> 
 
<dt><b>--source-by=</b><i>maintainer-address</i> (since dpkg 1.21.10)</dt> 
<dd>Pass as <b>-m</b> to <b>dpkg-genchanges</b>. See its manual page.</dd> 
<dt><b>--release-by=</b><i>maintainer-address</i></dt> 
 
<dt><b>--changed-by=</b><i>maintainer-address</i> (since dpkg 1.21.10)</dt> 
<dd>Pass as <b>-e</b> to <b>dpkg-genchanges</b>. See its manual page.</dd> 
<dt><b>-a</b>, <b>--host-arch</b> <i>architecture</i></dt> 
<dd>Specify the Debian architecture we build for (long option since dpkg 1.17.17). The architecture of the machine we build on is determined automatically, and is also the default for the host machine.</dd> 
<dt><b>-t</b>, <b>--host-type</b> <i>gnu-system-type</i></dt> 
<dd>Specify the GNU system type we build for (long option since dpkg 1.17.17). It can be used in place of <b>--host-arch</b> or as a complement to override the default GNU system type of the host Debian architecture.</dd> 
<dt><b>--target-arch</b> <i>architecture</i></dt> 
<dd>Specify the Debian architecture the binaries built will build for (since dpkg 1.17.17). The default value is the host machine.</dd> 
<dt><b>--target-type</b> <i>gnu-system-type</i></dt> 
<dd>Specify the GNU system type the binaries built will build for (since dpkg 1.17.17). It can be used in place of <b>--target-arch</b> or as a complement to override the default GNU system type of the target Debian architecture.</dd> 
<dt><b>-P</b>, <b>--build-profiles=</b><i>profile</i>[<b>,</b>...]</dt> 
<dd>Specify the profile(s) we build, as a comma-separated list (since dpkg 1.17.2, long option since dpkg 1.18.8). The default behavior is to build for no specific profile. Also sets them (as a space separated list) as the <b>DEB_BUILD_PROFILES</b> environment variable which allows, for example, <b>debian/rules</b> files to use this information for conditional builds.</dd> 
<dt><b>-j</b>, <b>--jobs</b>[=<i>jobs</i>|<b>auto</b>]</dt> 
<dd>Specifies the number of jobs allowed to be run simultaneously (since dpkg 1.14.7, long option since dpkg 1.18.8). The number of jobs matching the number of online processors if <b>auto</b> is specified (since dpkg 1.17.10), or unlimited number if <i>jobs</i> is not specified. The default behavior is <b>auto</b> (since dpkg 1.18.11) in non-forced mode (since dpkg 1.21.10), and as such it is always safer to use with any package including those that are not parallel-build safe. Setting the number of jobs to <b>1</b> will restore serial execution. <p>Will add <b>parallel=</b><i>jobs</i> or <b>parallel</b> to the <b>DEB_BUILD_OPTIONS</b> environment variable which allows debian/rules files to opt-in to use this information for their own purposes. The <i>jobs</i> value will override the <b>parallel=</b><i>jobs</i> or <b>parallel</b> option in the <b>DEB_BUILD_OPTIONS</b> environment variable. Note that the <b>auto</b> value will get replaced by the actual number of currently active processors, and as such will not get propagated to any child process. If the number of online processors cannot be inferred then the code will fallback to using serial execution (since dpkg 1.18.15), although this should only happen on exotic and unsupported systems.</p> </dd> 
<dt><b>-J</b>, <b>--jobs-try</b>[=<i>jobs</i>|<b>auto</b>]</dt> 
<dd>This option (since dpkg 1.18.2, long option since dpkg 1.18.8) is equivalent to the <b>-j</b> above. <p>Since the behavior for <b>-j</b> changed in dpkg 1.21.10 to the opt-in mode, you can use this option instead if you need to guarantee semantics across dpkg release series.</p> </dd> 
<dt><b>--jobs-force</b>[=<i>jobs</i>|<b>auto</b>]</dt> 
<dd>This option (since dpkg 1.21.10) is equivalent to the <b>--jobs</b> option except that it will enable forced parallel mode, by adding the <b>make</b> <b>-j</b> option with the computed number of parallel jobs to the <b>MAKEFLAGS</b> environment variable. <p>This should cause all subsequent make invocations to inherit the option, thus forcing the parallel setting on the packaging (and possibly the upstream build system if that uses <b><a href="/docs/linux/man/1-make/">make</a></b>(1)) regardless of their support for parallel builds, which might cause build failures.</p> <p><b>Note</b>: Any Makefile that is not parallel-safe should be considered to be buggy. These should either be made parallel-safe, or marked as not being safe with the <b><a href="/docs/linux/man/1-make/">make</a></b>(1) <b>.NOTPARALLEL</b> target.</p> </dd> 
<dt><b>-D</b>, <b>--check-builddeps</b></dt> 
<dd>Check build dependencies and conflicts; abort if unsatisfied (long option since dpkg 1.18.8). This is the default behavior.</dd> 
<dt><b>-d</b>, <b>--no-check-builddeps</b></dt> 
<dd>Do not check build dependencies and conflicts (long option since dpkg 1.18.8).</dd> 
<dt><b>--ignore-builtin-builddeps</b></dt> 
<dd>Do not check built-in build dependencies and conflicts (since dpkg 1.18.2). These are the distribution specific implicit build dependencies usually required in a build environment, the so called Build-Essential package set.</dd> 
<dt><b>--rules-requires-root</b></dt> 
<dd>Do not honor the <b>Rules-Requires-Root</b> field, falling back to its legacy default value <b>binary-targets</b> (since dpkg 1.19.1).</dd> 
<dt><b>-nc</b>, <b>--no-pre-clean</b></dt> 
<dd>Do not clean the source tree before building (long option since dpkg 1.18.8). Implies <b>-b</b> if nothing else has been selected among <b>-F</b>, <b>-g</b>, <b>-G</b>, <b>-B</b>, <b>-A</b> or <b>-S</b>. Implies <b>-d</b> with <b>-S</b> (since dpkg 1.18.0).</dd> 
<dt><b>--pre-clean</b></dt> 
<dd>Clean the source tree before building (since dpkg 1.18.8). This is the default behavior.</dd> 
<dt><b>-tc</b>, <b>--post-clean</b></dt> 
<dd>Clean the source tree (using <i>gain-root-command</i> <b>debian/rules clean</b>) after the package has been built (long option since dpkg 1.18.8).</dd> 
<dt><b>--no-post-clean</b></dt> 
<dd>Do not clean the source tree after the package has been built (since dpkg 1.19.1). This is the default behavior.</dd> 
<dt><b>--sanitize-env</b></dt> 
<dd>Sanitize the build environment (since dpkg 1.20.0). This will reset or remove environment variables, umask, and any other process attributes that might otherwise adversely affect the build of packages. Because the official entry point to build packages is <b>debian/rules</b>, packages cannot rely on these settings being in place, and thus should work even when they are not. What to sanitize is vendor specific.</dd> 
<dt><b>-r</b>, <b>--root-command=</b><i>gain-root-command</i></dt> 
<dd>When <b>dpkg-buildpackage</b> needs to execute part of the build process as root, it prefixes the command it executes with <i>gain-root-command</i> if one has been specified (long option since dpkg 1.18.8). Otherwise, if none has been specified, <b>fakeroot</b> will be used by default, if the command is present. <i>gain-root-command</i> should start with the name of a program on the <b>PATH</b> and will get as arguments the name of the real command to run and the arguments it should take. <i>gain-root-command</i> can include parameters (they must be space-separated) but no shell metacharacters. <i>gain-root-command</i> might typically be <b>fakeroot</b>, <b>sudo</b>, <b>super</b> or <b>really</b>. <b>su</b> is not suitable, since it can only invoke the user's shell with <b>-c</b> instead of passing arguments individually to the command to be run.</dd> 
<dt><b>-R</b>, <b>--rules-file=</b><i>rules-file</i></dt> 
<dd>Building a Debian package usually involves invoking <b>debian/rules</b> as a command with several standard parameters (since dpkg 1.14.17, long option since dpkg 1.18.8). With this option it's possible to use another program invocation to build the package (it can include space separated parameters). Alternatively it can be used to execute the standard rules file with another make program (for example by using <b>/usr/local/bin/make -f debian/rules</b> as <i>rules-file</i>).</dd> 
<dt><b>--check-command=</b><i>check-command</i></dt> 
<dd>Command used to check the <b>.changes</b> file itself and any artifact built referenced in the file (since dpkg 1.17.6). The command should take the <b>.changes</b> pathname as an argument. This command will usually be <b>lintian</b>.</dd> 
<dt><b>--check-option=</b><i>opt</i></dt> 
<dd>Pass option <i>opt</i> to the <i>check-command</i> specified with <b>DEB_CHECK_COMMAND</b> or <b>--check-command</b> (since dpkg 1.17.6). Can be used multiple times.</dd> 
<dt><b>--hook-</b><i>hook-name</i><b>=</b><i>hook-command</i></dt> 
<dd>Set the specified shell code <i>hook-command</i> as the hook <i>hook-name</i>, which will run at the times specified in the run steps (since dpkg 1.17.6). The hooks will always be executed even if the following action is not performed (except for the <b>binary</b> hook). All the hooks will run in the unpacked source directory. <p>Some hooks can receive addition information through environment variables (since dpkg 1.22.0). All hooks get the hook name in the <b>DPKG_BUILDPACKAGE_HOOK_NAME</b> environment variable (since dpkg 1.22.0).</p> <p><b>Note</b>: Hooks can affect the build process, and cause build failures if their commands fail, so watch out for unintended consequences.</p> <p>The current <i>hook-name</i> supported are:</p> </dd>
</dl> <dl> 
<dt><b>preinit</b></dt> 
 
<dt><b>init</b></dt> 
 
<dt><b>preclean</b></dt> 
 
<dt><b>source</b></dt> 
<dd>Gets <b>DPKG_BUILDPACKAGE_HOOK_SOURCE_OPTIONS</b> with the space-separated lists of options that will passed to the <b>dpkg-source</b> call.</dd> 
<dt><b>build</b></dt> 
<dd>Gets <b>DPKG_BUILDPACKAGE_HOOK_BUILD_TARGET</b> with the name of the <b>debian/rules</b> build target called. Before dpkg 1.22.7 the variable was only set if the target was called.</dd> 
<dt><b>binary</b></dt> 
<dd>Gets <b>DPKG_BUILDPACKAGE_HOOK_BINARY_TARGET</b> with the name of the <b>debian/rules</b> binary target called, but only if called.</dd> 
<dt><b>buildinfo</b></dt> 
<dd>Gets <b>DPKG_BUILDPACKAGE_HOOK_BUILDINFO_OPTIONS</b> with the space-separated lists of options that will passed to the <b>dpkg-genbuildinfo</b> call.</dd> 
<dt><b>changes</b></dt> 
<dd>Gets <b>DPKG_BUILDPACKAGE_HOOK_CHANGES_OPTIONS</b> with the space-separated lists of options that will passed to the <b>dpkg-genchanges</b> call.</dd> 
<dt><b>postclean</b></dt> 
 
<dt><b>check</b></dt> 
<dd>Gets <b>DPKG_BUILDPACKAGE_HOOK_CHECK_OPTIONS</b> with the space-separated lists of options that will passed to the check command call.</dd> 
<dt><b>sign</b></dt> 
 
<dt><b>done</b></dt> 

</dl> <p>The <i>hook-command</i> supports the following substitution format string, which will get applied to it before execution:</p>
<dl> 
<dt><b>%%</b></dt> 
<dd>A single % character.</dd> 
<dt><b>%a</b><b></b></dt> 
<dd>A boolean value (0 or 1), representing whether the following action is being performed.</dd> 
<dt><b>%p</b><b></b></dt> 
<dd>The source package name.</dd> 
<dt><b>%v</b><b></b></dt> 
<dd>The source package version.</dd> 
<dt><b>%s</b><b></b></dt> 
<dd>The source package version (without the epoch).</dd> 
<dt><b>%u</b><b></b></dt> 
<dd>The upstream version.</dd>
</dl> 
<dl> 
<dt><b>--buildinfo-file=</b><i>filename</i></dt> 
<dd>Set the <i>filename</i> for the generated <b>.buildinfo</b> file (since dpkg 1.21.0).</dd> 
<dt><b>--buildinfo-option=</b><i>opt</i></dt> 
<dd>Pass option <i>opt</i> to <b>dpkg-genbuildinfo</b> (since dpkg 1.18.11). Can be used multiple times.</dd> 
<dt><b>--sign-backend=</b><i>sign-backend</i></dt> 
<dd>Specify an OpenPGP backend interface to use when invoking the <i>sign-command</i> (since dpkg 1.21.10). <p>The default is <b>auto</b>, where the best current backend available will be used. The specific OpenPGP backends supported in order of preference are:</p> </dd>
</dl> <dl> 
<dt><b>sop</b></dt> 
<dd>Any conforming Stateless OpenPGP (SOP) implementation, such as sqop, rsop, gosop or pgpainless-cli.</dd> 
<dt><b>sq</b></dt> 
<dd>From Sequoia-PGP.</dd> 
<dt><b>gpg</b></dt> 
<dd>From GnuPG.</dd>
</dl> 
<dl> 
<dt><b>-p</b>, <b>--sign-command=</b><i>sign-command</i></dt> 
<dd>When <b>dpkg-buildpackage</b> needs to execute an OpenPGP backend command to sign a source control (<b>.dsc</b>) file, a <b>.buildinfo</b> file or a <b>.changes</b> file it will run <i>sign-command</i> (searching the <b>PATH</b> if necessary) instead of the default or auto-detected backend command (long option since dpkg 1.18.8). <i>sign-command</i> will get all the backend specific arguments according to the <b>--sign-backend</b> selected. <i>sign-command</i> should not contain spaces or any other shell metacharacters.</dd> 
<dt><b>-k</b>, <b>--sign-keyid=</b><i>key-id</i></dt> 
 
<dt><b>--sign-key=</b><i>key-id</i></dt> 
<dd>Specify an OpenPGP key-ID (either a fingerprint or a user-ID) for the secret key to use when signing packages (<b>--sign-key</b> since dpkg 1.18.8, <b>--sign-keyid</b> since dpkg 1.21.10).</dd> 
<dt><b>--sign-keyfile=</b><i>key-file</i></dt> 
<dd>Specify an OpenPGP <i>key-file</i> containing the secret key to use when signing packages (since dpkg 1.21.10). <p><b>Note</b>: For security reasons the <i>key-file</i> is best kept locked with a password.</p> </dd> 
<dt><b>-us</b>, <b>--unsigned-source</b></dt> 
<dd>Do not sign the source package (long option since dpkg 1.18.8).</dd> 
<dt><b>-ui</b>, <b>--unsigned-buildinfo</b></dt> 
<dd>Do not sign the <b>.buildinfo</b> file (since dpkg 1.18.19).</dd> 
<dt><b>-uc</b>, <b>--unsigned-changes</b></dt> 
<dd>Do not sign the <b>.buildinfo</b> and <b>.changes</b> files (long option since dpkg 1.18.8).</dd> 
<dt><b>--no-sign</b></dt> 
<dd>Do not sign any file, this includes the source package, the <b>.buildinfo</b> file and the <b>.changes</b> file (since dpkg 1.18.20).</dd> 
<dt><b>--force-sign</b></dt> 
<dd>Force the signing of the resulting files (since dpkg 1.17.0), regardless of <b>-us</b>, <b>--unsigned-source</b>, <b>-ui</b>, <b>--unsigned-buildinfo</b>, <b>-uc</b>, <b>--unsigned-changes</b> or other internal heuristics.</dd> 
<dt><b>-sn</b></dt> 
 
<dt><b>-ss</b></dt> 
 
<dt><b>-sA</b></dt> 
 
<dt><b>-sk</b></dt> 
 
<dt><b>-su</b></dt> 
 
<dt><b>-sr</b></dt> 
 
<dt><b>-sK</b></dt> 
 
<dt><b>-sU</b></dt> 
 
<dt><b>-sR</b></dt> 
 
<dt><b>-i</b>, <b>--diff-ignore</b>[=<i>regex</i>]</dt> 
 
<dt><b>-I</b>, <b>--tar-ignore</b>[=<i>pattern</i>]</dt> 
 
<dt><b>-z</b>, <b>--compression-level=</b><i>level</i></dt> 
 
<dt><b>-Z</b>, <b>--compression=</b><i>compressor</i></dt> 
<dd>Passed unchanged to <b>dpkg-source</b>. See its manual page.</dd> 
<dt><b>--source-option=</b><i>opt</i></dt> 
<dd>Pass option <i>opt</i> to <b>dpkg-source</b> (since dpkg 1.15.6). Can be used multiple times.</dd> 
<dt><b>--changes-file=</b><i>filename</i></dt> 
<dd>Set the <i>filename</i> for the generated <b>.changes</b> file (since dpkg 1.21.0).</dd> 
<dt><b>--changes-option=</b><i>opt</i></dt> 
<dd>Pass option <i>opt</i> to <b>dpkg-genchanges</b> (since dpkg 1.15.6). Can be used multiple times.</dd> 
<dt><b>--admindir=</b><i>dir</i></dt> 
 
<dt><b>--admindir</b> <i>dir</i></dt> 
<dd>Change the location of the <b>dpkg</b> database (since dpkg 1.14.0). The default location is <i>/var/lib/dpkg</i>.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Show the usage message and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version and exit.</dd>
</dl> <h2>ENVIRONMENT</h2> <h3>External environment</h3>
<dl> 
<dt><b>DEB_CHECK_COMMAND</b></dt> 
<dd>If set, it will be used as the command to check the <b>.changes</b> file (since dpkg 1.17.6). Overridden by the <b>--check-command</b> option.</dd> 
<dt><b>DEB_SIGN_KEYID</b></dt> 
<dd>If set, it will be used to sign the <b>.changes</b>, <b>.buildinfo</b> and <b>.dsc</b> files (since dpkg 1.17.2). Overridden by the <b>--sign-keyid</b> option.</dd> 
<dt><b>DEB_SIGN_KEYFILE</b></dt> 
<dd>If set, it will be used to sign the <b>.changes</b>, <b>.buildinfo</b> and <b>.dsc</b> files (since dpkg 1.21.10). Overridden by the <b>--sign-keyfile</b> option.</dd> 
<dt><b>DEB_BUILD_OPTIONS</b></dt> 
<dd>If set, it will contain a space-separated list of options that affect the behavior of some dpkg tools involved in package building, and might affect the package build process if the code in <i>debian/rules</i> honors them. These options can have parameters specified immediately after an equal sign (‘<b>=</b>‘). For options that support multiple parameters, these will not be separated by spaces, as these are reserved to separate options. <p>The following are the options known and supported by dpkg tools, other options honored by <i>debian/rules</i> might be defined by distribution specific policies.</p> </dd>
</dl> <dl> 
<dt><b>parallel=</b><i>N</i></dt> 
<dd>The <i>debian/rules</i> in the packaging might use this option to set up the build process to use <i>N</i> parallel jobs. It is overridden by the <b>--jobs</b> and <b>--jobs-force</b> options.</dd> 
<dt><b>nocheck</b></dt> 
<dd><b>dpkg-buildpackage</b> will ignore the <b>DEB_CHECK_COMMAND</b> variable. The <i>debian/rules</i> in the packaging is not expected to run test suites during the build.</dd> 
<dt><b>noopt</b></dt> 
<dd>If <i>debian/rules</i> calls <b>dpkg-buildflags</b> to set up the build flags, those will be set to not enable any optimizations.</dd> 
<dt><b>nostrip</b></dt> 
<dd>The <i>debian/rules</i> in the packaging should ensure that objects do not get the debugging information stripped. If <i>debian/rules</i> includes the <b>mk/buildtools.mk</b> make fragment the <b>STRIP</b> make variable will respect this option.</dd> 
<dt><b>terse</b></dt> 
<dd><b>dpkg-buildpackage</b> will append the <b>--no-print-directory</b> <b><a href="/docs/linux/man/1-make/">make</a></b>(1) flag to the <b>MAKEFLAGS</b> environment variable. The <i>debian/rules</i> in the packaging should reduce verbosity, while not being completely quiet.</dd> 
<dt><b>hardening=</b><i>feature-spec</i></dt> 
 
<dt><b>reproducible=</b><i>feature-spec</i></dt> 
 
<dt><b>abi=</b><i>feature-spec</i></dt> 
 
<dt><b>future=</b><i>feature-spec</i></dt> 
 
<dt><b>qa=</b><i>feature-spec</i></dt> 
 
<dt><b>optimize=</b><i>feature-spec</i></dt> 
 
<dt><b>sanitize=</b><i>feature-spec</i></dt> 
<dd>These are feature areas that control build flag features. See <b><a href="/docs/linux/man/1-dpkg-buildflags/">dpkg-buildflags</a></b>(1) for further details.</dd>
</dl> 
<dl> 
<dt><b>DEB_BUILD_PROFILES</b></dt> 
<dd>If set, it will be used as the active build profile(s) for the package being built (since dpkg 1.17.2). It is a space separated list of profile names. Overridden by the <b>-P</b> option.</dd> 
<dt><b>DPKG_COLORS</b></dt> 
<dd>Sets the color mode (since dpkg 1.18.5). The currently accepted values are: <b>auto</b> (default), <b>always</b> and <b>never</b>.</dd> 
<dt><b>DPKG_NLS</b></dt> 
<dd>If set, it will be used to decide whether to activate Native Language Support, also known as internationalization (or i18n) support (since dpkg 1.19.0). The accepted values are: <b>0</b> and <b>1</b> (default).</dd>
</dl> <h3>Internal environment</h3>
<p>Even if <b>dpkg-buildpackage</b> exports some variables, <b>debian/rules</b> should not rely on their presence and should instead use the respective interface to retrieve the needed values, because that file is the main entry point to build packages and running it standalone should be supported.</p>
<dl> 
<dt><b>DEB_BUILD_*</b></dt> 
 
<dt><b>DEB_HOST_*</b></dt> 
 
<dt><b>DEB_TARGET_*</b></dt> 
<dd><b>dpkg-architecture</b> is called with the <b>-a</b> and <b>-t</b> parameters forwarded. Any variable that is output by its <b>-s</b> option is integrated in the build environment.</dd> 
<dt><b>DEB_RULES_REQUIRES_ROOT</b></dt> 
<dd>This variable is set to the value obtained from the <b>Rules-Requires-Root</b> field, the dpkg-build-api level or from the command-line. When set, it will be a valid value for the <b>Rules-Requires-Root</b> field. It is used to notify <b>debian/rules</b> whether the <b>rootless-builds.txt</b> specification is supported.</dd> 
<dt><b>DEB_GAIN_ROOT_CMD</b></dt> 
<dd>This variable is set to <i>gain-root-command</i> when the field <b>Rules-Requires-Root</b> is set to a value different to <b>no</b> and <b>binary-targets</b>.</dd> 
<dt><b>SOURCE_DATE_EPOCH</b></dt> 
<dd>This variable is set to the Unix timestamp since the epoch of the latest entry in <i>debian/changelog</i>, if it is not already defined.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/dpkg/buildpackage.conf</i></dt> 
<dd>System wide configuration file</dd> 
<dt><i>$XDG_CONFIG_HOME</i><i>/dpkg/buildpackage.conf</i> or</dt> 
 
<dt><i>$HOME</i><i>/.config/dpkg/buildpackage.conf</i></dt> 
<dd>User configuration file.</dd>
</dl> <h2>NOTES</h2> <h3>Compiler flags are no longer exported</h3>
<p>Between dpkg 1.14.17 and 1.16.1, <b>dpkg-buildpackage</b> exported compiler flags (<b>CFLAGS</b>, <b>CXXFLAGS</b>, <b>FFLAGS</b>, <b>CPPFLAGS</b> and <b>LDFLAGS</b>) with values as returned by <b>dpkg-buildflags</b>. This is no longer the case.</p> <h3>Default build targets</h3>
<p><b>dpkg-buildpackage</b> is using the <b>build-arch</b> and <b>build-indep</b> targets since dpkg 1.16.2. Before dpkg 1.22.7, there was code to try to detect the missing targets and fallback on the <b>build</b> target. Those targets are thus mandatory.</p> <h2>SECURITY</h2>
<p>Building binary or source packages should only be performed over trusted source data.</p> <h2>BUGS</h2>
<p>It should be possible to specify spaces and shell metacharacters and initial arguments for <i>gain-root-command</i> and <i>sign-command</i>.</p> <h2>SEE ALSO</h2>
<p><i>/usr/share/doc/dpkg/spec/rootless-builds.txt</i>, <b><a href="/docs/linux/man/1-dpkg-source/">dpkg-source</a></b>(1), <b><a href="/docs/linux/man/1-dpkg-architecture/">dpkg-architecture</a></b>(1), <b><a href="/docs/linux/man/1-dpkg-buildflags/">dpkg-buildflags</a></b>(1), <b><a href="/docs/linux/man/1-dpkg-genbuildinfo/">dpkg-genbuildinfo</a></b>(1), <b><a href="/docs/linux/man/1-dpkg-genchanges/">dpkg-genchanges</a></b>(1), <b><a href="/docs/linux/man/1-fakeroot/">fakeroot</a></b>(1), <b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1), SOP &lt;https://datatracker.ietf.org/doc/draft-dkg-openpgp-stateless-cli/&gt;, <b>sq</b>(1), <b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1).</p>

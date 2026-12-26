---
title: "debhelper(7)"
name: "debhelper"
section: "7"
letter: "d"
url: "/docs/linux/man/7-debhelper/"
description: "debhelper – the debhelper tool suite"
---

<p>debhelper – the debhelper tool suite</p> <h2>SYNOPSIS</h2>
<pre><code>dh_* [-v] [-a] [-i] [--no-act] [-ppackage] [-Npackage] [-Ptmpdir]</code></pre><h2>DESCRIPTION</h2>
<p>Debhelper is used to help you build a Debian package. The philosophy behind debhelper is to provide a collection of small, simple, and easily understood tools that are used in <i>debian/rules</i> to automate various common aspects of building a package. This means less work for you, the packager. It also, to some degree means that these tools can be changed if Debian policy changes, and packages that use them will require only a rebuild to comply with the new policy.</p>
<p>A typical <i>debian/rules</i> file that uses debhelper will call several debhelper commands in sequence, or use <b><a href="/docs/linux/man/1-dh/">dh</a></b>(1) to automate this process. Examples of rules files that use debhelper are in <i>/usr/share/doc/debhelper/examples/</i></p>
<p>To create a new Debian package using debhelper, you can just copy one of the sample rules files and edit it by hand. Or you can try the <b>dh-make</b> package, which contains a dh_make command that partially automates the process. For a more gentle introduction, the <b>maint-guide</b> Debian package contains a tutorial about making your first package using debhelper.</p>
<p>Except where the tool explicitly denotes otherwise, all of the debhelper tools assume that they run from the root directory of an unpacked source package. This is so they can locate files like <i>debian/control</i> when needed.</p> <h2>DEBHELPER COMMANDS</h2>
<p>Here is the list of debhelper commands you can use. See their man pages for additional documentation.</p>
<dl> 
<dt><b>dh_assistant</b>(1)</dt> 
<dd>tool for supporting debhelper tools and provide introspection</dd> 
<dt><b><a href="/docs/linux/man/1-dh_auto_build/">dh_auto_build</a></b>(1)</dt> 
<dd>automatically builds a package</dd> 
<dt><b><a href="/docs/linux/man/1-dh_auto_clean/">dh_auto_clean</a></b>(1)</dt> 
<dd>automatically cleans up after a build</dd> 
<dt><b><a href="/docs/linux/man/1-dh_auto_configure/">dh_auto_configure</a></b>(1)</dt> 
<dd>automatically configure a package prior to building</dd> 
<dt><b><a href="/docs/linux/man/1-dh_auto_install/">dh_auto_install</a></b>(1)</dt> 
<dd>automatically runs make install or similar</dd> 
<dt><b><a href="/docs/linux/man/1-dh_auto_test/">dh_auto_test</a></b>(1)</dt> 
<dd>automatically runs a package's test suites</dd> 
<dt><b><a href="/docs/linux/man/1-dh_bugfiles/">dh_bugfiles</a></b>(1)</dt> 
<dd>install bug reporting customization files into package build directories</dd> 
<dt><b><a href="/docs/linux/man/1-dh_builddeb/">dh_builddeb</a></b>(1)</dt> 
<dd>build Debian binary packages</dd> 
<dt><b><a href="/docs/linux/man/1-dh_clean/">dh_clean</a></b>(1)</dt> 
<dd>clean up package build directories</dd> 
<dt><b><a href="/docs/linux/man/1-dh_compress/">dh_compress</a></b>(1)</dt> 
<dd>compress files and fix symlinks in package build directories</dd> 
<dt><b>dh_computeautosubstvars</b>(1)</dt> 
<dd>compute substvars relevant to most packages</dd> 
<dt><b><a href="/docs/linux/man/1-dh_dwz/">dh_dwz</a></b>(1)</dt> 
<dd>optimize DWARF debug information in ELF binaries via dwz</dd> 
<dt><b><a href="/docs/linux/man/1-dh_fixperms/">dh_fixperms</a></b>(1)</dt> 
<dd>fix permissions of files in package build directories</dd> 
<dt><b><a href="/docs/linux/man/1-dh_gencontrol/">dh_gencontrol</a></b>(1)</dt> 
<dd>generate and install control file</dd> 
<dt><b><a href="/docs/linux/man/1-dh_icons/">dh_icons</a></b>(1)</dt> 
<dd>Update caches of Freedesktop icons</dd> 
<dt><b><a href="/docs/linux/man/1-dh_install/">dh_install</a></b>(1)</dt> 
<dd>install files into package build directories</dd> 
<dt><b>dh_installalternatives</b>(1)</dt> 
<dd>install declarative alternative rules</dd> 
<dt><b><a href="/docs/linux/man/1-dh_installcatalogs/">dh_installcatalogs</a></b>(1)</dt> 
<dd>install and register SGML Catalogs</dd> 
<dt><b><a href="/docs/linux/man/1-dh_installchangelogs/">dh_installchangelogs</a></b>(1)</dt> 
<dd>install changelogs into package build directories</dd> 
<dt><b><a href="/docs/linux/man/1-dh_installcron/">dh_installcron</a></b>(1)</dt> 
<dd>install cron scripts into etc/cron.*</dd> 
<dt><b><a href="/docs/linux/man/1-dh_installdeb/">dh_installdeb</a></b>(1)</dt> 
<dd>install files into the DEBIAN directory</dd> 
<dt><b><a href="/docs/linux/man/1-dh_installdebconf/">dh_installdebconf</a></b>(1)</dt> 
<dd>install files used by debconf in package build directories</dd> 
<dt><b><a href="/docs/linux/man/1-dh_installdirs/">dh_installdirs</a></b>(1)</dt> 
<dd>create subdirectories in package build directories</dd> 
<dt><b><a href="/docs/linux/man/1-dh_installdocs/">dh_installdocs</a></b>(1)</dt> 
<dd>install documentation into package build directories</dd> 
<dt><b><a href="/docs/linux/man/1-dh_installemacsen/">dh_installemacsen</a></b>(1)</dt> 
<dd>register an Emacs add on package</dd> 
<dt><b><a href="/docs/linux/man/1-dh_installexamples/">dh_installexamples</a></b>(1)</dt> 
<dd>install example files into package build directories</dd> 
<dt><b><a href="/docs/linux/man/1-dh_installgsettings/">dh_installgsettings</a></b>(1)</dt> 
<dd>install GSettings overrides and set dependencies</dd> 
<dt><b><a href="/docs/linux/man/1-dh_installifupdown/">dh_installifupdown</a></b>(1)</dt> 
<dd>install if-up and if-down hooks</dd> 
<dt><b><a href="/docs/linux/man/1-dh_installinfo/">dh_installinfo</a></b>(1)</dt> 
<dd>install info files</dd> 
<dt><b><a href="/docs/linux/man/1-dh_installinit/">dh_installinit</a></b>(1)</dt> 
<dd>install service init files into package build directories</dd> 
<dt><b>dh_installinitramfs</b>(1)</dt> 
<dd>install initramfs hooks and setup maintscripts</dd> 
<dt><b><a href="/docs/linux/man/1-dh_installlogcheck/">dh_installlogcheck</a></b>(1)</dt> 
<dd>install logcheck rulefiles into etc/logcheck/</dd> 
<dt><b><a href="/docs/linux/man/1-dh_installlogrotate/">dh_installlogrotate</a></b>(1)</dt> 
<dd>install logrotate config files</dd> 
<dt><b><a href="/docs/linux/man/1-dh_installman/">dh_installman</a></b>(1)</dt> 
<dd>install man pages into package build directories</dd> 
<dt><b><a href="/docs/linux/man/1-dh_installmenu/">dh_installmenu</a></b>(1)</dt> 
<dd>install Debian menu files into package build directories</dd> 
<dt><b><a href="/docs/linux/man/1-dh_installmime/">dh_installmime</a></b>(1)</dt> 
<dd>install mime files into package build directories</dd> 
<dt><b><a href="/docs/linux/man/1-dh_installmodules/">dh_installmodules</a></b>(1)</dt> 
<dd>register kernel modules</dd> 
<dt><b><a href="/docs/linux/man/1-dh_installpam/">dh_installpam</a></b>(1)</dt> 
<dd>install pam support files</dd> 
<dt><b><a href="/docs/linux/man/1-dh_installppp/">dh_installppp</a></b>(1)</dt> 
<dd>install ppp ip-up and ip-down files</dd> 
<dt><b><a href="/docs/linux/man/1-dh_installsystemd/">dh_installsystemd</a></b>(1)</dt> 
<dd>install systemd unit files</dd> 
<dt><b>dh_installsystemduser</b>(1)</dt> 
<dd>install systemd unit files</dd> 
<dt><b>dh_installsysusers</b>(1)</dt> 
<dd>install and integrates systemd sysusers files</dd> 
<dt><b>dh_installtmpfiles</b>(1)</dt> 
<dd>install tmpfiles.d configuration files</dd> 
<dt><b><a href="/docs/linux/man/1-dh_installudev/">dh_installudev</a></b>(1)</dt> 
<dd>install udev rules files</dd> 
<dt><b><a href="/docs/linux/man/1-dh_installwm/">dh_installwm</a></b>(1)</dt> 
<dd>register a window manager</dd> 
<dt><b><a href="/docs/linux/man/1-dh_installxfonts/">dh_installxfonts</a></b>(1)</dt> 
<dd>register X fonts</dd> 
<dt><b><a href="/docs/linux/man/1-dh_link/">dh_link</a></b>(1)</dt> 
<dd>create symlinks in package build directories</dd> 
<dt><b><a href="/docs/linux/man/1-dh_lintian/">dh_lintian</a></b>(1)</dt> 
<dd>install lintian override files into package build directories</dd> 
<dt><b><a href="/docs/linux/man/1-dh_listpackages/">dh_listpackages</a></b>(1)</dt> 
<dd>list binary packages debhelper will act on</dd> 
<dt><b><a href="/docs/linux/man/1-dh_makeshlibs/">dh_makeshlibs</a></b>(1)</dt> 
<dd>automatically create shlibs file and call dpkg-gensymbols</dd> 
<dt><b><a href="/docs/linux/man/1-dh_md5sums/">dh_md5sums</a></b>(1)</dt> 
<dd>generate DEBIAN/md5sums file</dd> 
<dt><b><a href="/docs/linux/man/1-dh_missing/">dh_missing</a></b>(1)</dt> 
<dd>check for missing files</dd> 
<dt><b><a href="/docs/linux/man/1-dh_movefiles/">dh_movefiles</a></b>(1)</dt> 
<dd>move files out of debian/tmp into subpackages</dd> 
<dt><b>dh_movetousr</b>(1)</dt> 
<dd>canonicalize location according to merged-/usr</dd> 
<dt><b><a href="/docs/linux/man/1-dh_perl/">dh_perl</a></b>(1)</dt> 
<dd>calculates Perl dependencies and cleans up after MakeMaker</dd> 
<dt><b><a href="/docs/linux/man/1-dh_prep/">dh_prep</a></b>(1)</dt> 
<dd>perform cleanups in preparation for building a binary package</dd> 
<dt><b><a href="/docs/linux/man/1-dh_shlibdeps/">dh_shlibdeps</a></b>(1)</dt> 
<dd>calculate shared library dependencies</dd> 
<dt><b><a href="/docs/linux/man/1-dh_strip/">dh_strip</a></b>(1)</dt> 
<dd>strip executables, shared libraries, and some static libraries</dd> 
<dt><b><a href="/docs/linux/man/1-dh_systemd_enable/">dh_systemd_enable</a></b>(1)</dt> 
<dd>enable/disable systemd unit files</dd> 
<dt><b><a href="/docs/linux/man/1-dh_systemd_start/">dh_systemd_start</a></b>(1)</dt> 
<dd>start/stop/restart systemd unit files</dd> 
<dt><b><a href="/docs/linux/man/1-dh_testdir/">dh_testdir</a></b>(1)</dt> 
<dd>test directory before building Debian package</dd> 
<dt><b><a href="/docs/linux/man/1-dh_testroot/">dh_testroot</a></b>(1)</dt> 
<dd>ensure that a package is built with necessary level of root permissions</dd> 
<dt><b><a href="/docs/linux/man/1-dh_ucf/">dh_ucf</a></b>(1)</dt> 
<dd>register configuration files with ucf</dd> 
<dt><b><a href="/docs/linux/man/1-dh_update_autotools_config/">dh_update_autotools_config</a></b>(1)</dt> 
<dd>Update autotools config files</dd> 
<dt><b><a href="/docs/linux/man/1-dh_usrlocal/">dh_usrlocal</a></b>(1)</dt> 
<dd>migrate usr/local directories to maintainer scripts</dd>
</dl> <h3>Deprecated Commands</h3>
<p>A few debhelper commands are deprecated and should not be used.</p>
<dl> 
<dt><b><a href="/docs/linux/man/1-dh_installmanpages/">dh_installmanpages</a></b>(1)</dt> 
<dd>old-style man page installer (deprecated)</dd>
</dl> <h3>Other Commands</h3>
<p>If a program's name starts with <b>dh_</b>, and the program is not on the above lists, then it is not part of the debhelper package, but it should still work like the other programs described on this page.</p> <h2>DEBHELPER CONFIG FILES</h2>
<p>Many debhelper commands make use of files in <i>debian/</i> to control what they do. Besides the common <i>debian/changelog</i> and <i>debian/control</i>, which are in all packages, not just those using debhelper, some additional files can be used to configure the behavior of specific debhelper commands. These files are typically named debian/<i>package</i>.foo (where <i>package</i> of course, is replaced with the package that is being acted on).</p>
<p>For example, <b>dh_installdocs</b> uses files named <i>debian/package.docs</i> to list the documentation files it will install. See the man pages of individual commands for details about the names and formats of the files they use. Generally, these files will list files to act on, one file per line. Some programs in debhelper use pairs of files and destinations or slightly more complicated formats.</p>
<p>Note if there is only one binary package listed in <i>debian/control</i>, then debhelper will use <i>debian/foo</i> when there's no <i>debian/package.foo</i> file. In compat levels before compat 15, this fallback also occurs for the first binary package listed in <i>debian/control</i> when there are multiple binary packages. However, it is often a good idea to keep the <i>package.</i> prefix as it is more explicit and also required when upgrading to compat 15.</p>
<p>Additionally, there are some special cases where debhelper will always fallback to a prefix-less version. These are cases such as <i>debian/copyright</i> and <i>debian/changelog</i>, where the files are generally used and needed for all binary packages.</p>
<p>In some rare cases, you may want to have different versions of these files for different architectures or OSes. If files named debian/<i>package</i>.foo.<i>ARCH</i> or debian/<i>package</i>.foo.<i>OS</i> exist, where <i>ARCH</i> and <i>OS</i> are the same as the output of &quot;<b>dpkg-architecture -qDEB_HOST_ARCH</b>&quot; / &quot;<b>dpkg-architecture -qDEB_HOST_ARCH_OS</b>&quot;, then they will be used in preference to other, more general files.</p>
<p>Mostly, these config files are used to specify lists of various types of files. Documentation or example files to install, files to move, and so on. When appropriate, in cases like these, you can use standard shell wildcard characters (<b>?</b> and <b>*</b> and <b>[</b><i>..</i><b>]</b> character classes) in the files. You can also put comments in these files; lines beginning with <b>#</b> are ignored.</p>
<p>The syntax of these files is intentionally kept very simple to make them easy to read, understand, and modify.</p> <h3>Substitutions in debhelper config files</h3>
<p>In compatibility level 13 and later, it is possible to use simple substitutions in debhelper config files for the following tools:</p>
<ul> <li>dh_clean</li> <li>dh_install</li> <li>dh_installcatalogs</li> <li>dh_installdeb</li> <li>dh_installdirs</li> <li>dh_installdocs</li> <li>dh_installexamples</li> <li>dh_installinfo</li> <li>dh_installman</li> <li>dh_installwm</li> <li>dh_link</li> <li>dh_missing</li> <li>dh_ucf</li>
</ul>
<p>All substitution variables are of the form <i>${foo}</i> and the braces are mandatory. Variable names are case-sensitive and consist of alphanumerics (a-zA-Z0-9), hyphens (-), underscores (_), and colons (:). The first character must be an alphanumeric.</p>
<p>If you need a literal dollar sign that cannot trigger a substitution, you can either use the <b>${Dollar}</b> substitution or the sequence <b>${}</b>.</p>
<p>The following expansions are available:</p>
<dl> 
<dt><b>DEB_HOST_*</b>, <b>DEB_BUILD_*</b>, <b>DEB_TARGET_*</b></dt> 
<dd>Expands to the relevant <b><a href="/docs/linux/man/1-dpkg-architecture/">dpkg-architecture</a></b>(1) value (similar to <i>dpkg-architecture -qVARIABLE_HERE</i>). <p>When in doubt, the <b>DEB_HOST_*</b> variant is the one that will work both for native and cross builds.</p> <p>For performance reasons, debhelper will attempt to resolve these names from the environment first before consulting <b><a href="/docs/linux/man/1-dpkg-architecture/">dpkg-architecture</a></b>(1). This is mostly mentioned for completeness as it will not matter for most cases.</p> </dd> 
<dt><b>Dollar</b></dt> 
<dd>Expands to a single literal <b>$</b>-symbol. This symbol will <i>never</i> be considered part of a substitution variable. That is:  <pre>   # Triggers an error
   ${NO_SUCH_TOKEN}
   # Expands to the literal value &quot;${NO_SUCH_TOKEN}&quot;
   ${Dollar}{NO_SUCH_TOKEN}
    </pre> <p>This variable equivalent to the sequence <b>${}</b> and the two can be used interchangeably.</p> </dd> 
<dt><b>Newline</b>, <b>Space</b>, <b>Tab</b></dt> 
<dd>Expands to a single ASCII newline, space and tab respectively. <p>This can be useful if you need to include a literal whitespace character (e.g. space) where it would otherwise be stripped or used as a separator.</p> </dd> 
<dt><b>env:</b><b><i>NAME</i></b></dt> 
<dd>Expands to the environment variable <i>NAME</i>. The environment variable must be set (but can be set to the empty string).</dd>
</dl>
<p>Note that all variables must expand to a defined value. As an example, if debhelper sees <i>${env:FOO}</i>, then it will insist that the environment variable <i>FOO</i> is set (it can be set to the empty string).</p>
<p><i>Substitution limits</i></p>
<p>To avoid infinite loops and resource exhaustion, debhelper will stop with an error if the token contains many substitution variables (50) or the total size of the expanded value exceed a certain size (4096 characters or 3x length of the original input - whichever is bigger).</p>
<p>Note the limit is per token. Every helper decides its own definition of a token. The common case of files like <i>debian/package.install</i>, each token is a file/path name.</p>
<p><i>Substitution limitations: filtering</i></p>
<p>The built-in substitution cannot be used to &quot;filter&quot; out content. Attempts to create &quot;comments&quot; or &quot;empty lines&quot; via substitution will result in those variables being considered a token in its own right with the content given.</p>
<p>If you want filtering, consider using an executable debhelper config file with <b>dh-exec</b> as interpreter. The <b>dh-exec</b> tool supports several features out of the box. Though keep in mind that <b>dh-exec</b> has its own substitution logic that can feature interact with the one from debhelper.</p> <h3>Executable debhelper config files</h3>
<p>If you need additional flexibility, many of the debhelper tools (e.g. <b><a href="/docs/linux/man/1-dh_install/">dh_install</a></b>(1)) support executing a config file as a script.</p>
<p>To use this feature, simply mark the config file as executable (e.g. <b>chmod +x debian/</b><b><i>package</i></b><b>.install</b>) and the tool will attempt to execute it and use the output of the script. In many cases, you can use <b>dh-exec</b>(1) as interpreter of the config file to retain most of the original syntax while getting the additional flexibility you need.</p>
<p>When using executable debhelper config files, please be aware of the following:</p>
<ul> <li>The executable config file <b>must</b> exit with success (i.e. its return code should indicate success).</li> <li>In compatibility level 13+, the output will be subject to substitutions (see &quot;Substitutions in debhelper config files&quot;) where the tool support these. Remember to be careful if your generator <i>also</i> provides substitutions as this can cause unnecessary confusion. Notably, the commonly used <b>dh-exec</b> tool has its own substitution support. <p>Otherwise, the output will be used exactly as-is. Notably, debhelper will <i>not</i> expand wildcards or strip comments or strip whitespace in the output it reads. The <b>dh-exec</b> tool has an output filter on by default that will prune these things out.</p> </li>
</ul>
<p>If you need the package to build on a file system where you cannot disable the executable bit, then you can use <b>dh-exec</b>(1) and its <b>strip-output</b> script.</p> <h2>SHARED DEBHELPER OPTIONS</h2>
<p>The following command line options are supported by all debhelper programs.</p>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose mode: show commands that modify the package build directory. <p>Note that verbose mode may also output other &quot;internal&quot; commands that do not directly affect the package build directory.</p> </dd> 
<dt><b>--no-act</b></dt> 
<dd>Do not really do anything. If used with -v, the result is that the command will output what it would have done.</dd> 
<dt><b>-a</b>, <b>--arch</b></dt> 
<dd>Act on architecture dependent packages that should be built for the <b>DEB_HOST_ARCH</b> architecture.</dd> 
<dt><b>-i</b>, <b>--indep</b></dt> 
<dd>Act on all architecture independent packages.</dd> 
<dt><b>-p</b><i>package</i>, <b>--package=</b><i>package</i></dt> 
<dd>Act on the package named <i>package</i>. This option may be specified multiple times to make debhelper operate on a given set of packages.</dd> 
<dt><b>-s</b>, <b>--same-arch</b></dt> 
<dd>Deprecated alias of <b>-a</b>. <p>This option is removed in compat 12.</p> </dd> 
<dt><b>-N</b><i>package</i>, <b>--no-package=</b><i>package</i></dt> 
<dd>Do not act on the specified package even if an <b>-a</b>, <b>-i</b>, or <b>-p</b> option lists the package as one that should be acted on.</dd> 
<dt><b>--remaining-packages</b></dt> 
<dd>Do not act on the packages which have already been acted on by this debhelper command earlier (i.e. if the command is present in the package debhelper log). For example, if you need to call the command with special options only for a couple of binary packages, pass this option to the last call of the command to process the rest of packages with default settings.</dd> 
<dt><b>-P</b><i>tmpdir</i>, <b>--tmpdir=</b><i>tmpdir</i></dt> 
<dd>Use <i>tmpdir</i> for package build directory. The default is debian/<i>package</i></dd> 
<dt><b>--mainpackage=</b><i>package</i></dt> 
<dd><b>Deprecated</b>: This option has no practical use in compat 15 or later as the behaviour it affects is removed in compat 15. <p>This little-used option changes the package which debhelper considers the &quot;main package&quot;, that is, the first one listed in <i>debian/control</i>, and the one for which <i>debian/foo</i> files can be used instead of the usual <i>debian/package.foo</i> files.</p> </dd> 
<dt><b>-O=</b><i>option</i>|<i>bundle</i></dt> 
<dd>This is used by <b><a href="/docs/linux/man/1-dh/">dh</a></b>(1) when passing user-specified options to all the commands it runs. If the command supports the specified option or option bundle, it will take effect. If the command does not support the option (or any part of an option bundle), it will be ignored.</dd>
</dl> <h2>COMMON DEBHELPER OPTIONS</h2>
<p>The following command line options are supported by some debhelper programs. See the man page of each program for a complete explanation of what each option does.</p>
<dl> 
<dt><b>-n</b></dt> 
<dd>Do not modify <i>postinst</i>, <i>postrm</i>, etc. scripts.</dd> 
<dt><b>-X</b><i>item</i>, <b>--exclude=</b><i>item</i></dt> 
<dd>Exclude an item from processing. This option may be used multiple times, to exclude more than one thing. The <i>item</i> is typically part of a filename, and any file containing the specified text will be excluded.</dd> 
<dt><b>-A</b>, <b>--all</b></dt> 
<dd>Makes files or other items that are specified on the command line take effect in ALL packages acted on, not just the first.</dd>
</dl> <h2>BUILD SYSTEM OPTIONS</h2>
<p>The following command line options are supported by all of the <b>dh_auto_</b><i>*</i> debhelper programs. These programs support a variety of build systems, and normally heuristically determine which to use, and how to use them. You can use these command line options to override the default behavior. Typically these are passed to <b><a href="/docs/linux/man/1-dh/">dh</a></b>(1), which then passes them to all the <b>dh_auto_</b><i>*</i> programs.</p>
<dl> 
<dt><b>-S</b><i>buildsystem</i>, <b>--buildsystem=</b><i>buildsystem</i></dt> 
<dd>Force use of the specified <i>buildsystem</i>, instead of trying to auto-select one which might be applicable for the package. <p>Pass <b>none</b> as <i>buildsystem</i> to disable auto-selection.</p> </dd> 
<dt><b>-D</b><i>directory</i>, <b>--sourcedir=</b><i>directory</i>, <b>--sourcedirectory=</b><i>directory</i></dt> 
<dd>Assume that the original package source tree is at the specified <i>directory</i> rather than the top level directory of the Debian source package tree. <p><b>Warning</b>: The <b>--sourcedir</b> variant matches a similar named option in <b>dh_install</b> and <b>dh_missing</b> (etc.) for historical reasons. While they have a similar name, they have very distinct purposes and in some cases it can cause errors when this variant is passed to <b>dh</b> (when then passes it on to all tools).</p> </dd> 
<dt><b>-B</b>[<i>directory</i>], <b>--builddir</b>[<i>=directory</i>], <b>--builddirectory</b>[<i>=directory</i>]</dt> 
<dd>Enable out of source building and use the specified <i>directory</i> as the build directory. If <i>directory</i> parameter is omitted, a default build directory will be chosen. <p>If this option is not specified, building will be done in source by default unless the build system requires or prefers out of source tree building. In such a case, the default build directory will be used even if <b>--builddirectory</b> is not specified.</p> <p>If the build system prefers out of source tree building but still allows in source building, the latter can be re-enabled by passing a build directory path that is the same as the source directory path.</p> </dd> 
<dt><b>--parallel</b>, <b>--no-parallel</b></dt> 
<dd>Control whether parallel builds should be used if underlying build system supports them. The number of parallel jobs is controlled by the <b>DEB_BUILD_OPTIONS</b> environment variable (&quot;Debian Policy, section 4.9.1&quot;) at build time. It might also be subject to a build system specific limit. <p>If neither option is specified, debhelper currently defaults to <b>--parallel</b> in compat 10 (or later) and <b>--no-parallel</b> otherwise.</p> <p>As an optimization, <b>dh</b> will try to avoid passing these options to subprocesses, if they are unnecessary and the only options passed. Notably this happens when <b>DEB_BUILD_OPTIONS</b> does not have a <i>parallel</i> parameter (or its value is 1).</p> </dd> 
<dt><b>--max-parallel=</b><i>maximum</i></dt> 
<dd>This option implies <b>--parallel</b> and allows further limiting the number of jobs that can be used in a parallel build. If the package build is known to only work with certain levels of concurrency, you can set this to the maximum level that is known to work, or that you wish to support. <p>Notably, setting the maximum to 1 is effectively the same as using <b>--no-parallel</b>.</p> </dd> 
<dt><b>--reload-all-buildenv-variables</b></dt> 
<dd>By default, <b><a href="/docs/linux/man/1-dh/">dh</a></b>(1) will compute several environment variables (e.g. by using <b><a href="/docs/linux/man/1-dpkg-buildflags/">dpkg-buildflags</a></b>(1)) and cache them to avoid having all <b>dh_auto_*</b> tool recompute them. <p>When passing this option, the concrete <b>dh_auto_*</b> tool will ignore the cache from <b><a href="/docs/linux/man/1-dh/">dh</a></b>(1) and retrigger a rebuild of these variables. This is useful in the very rare case where the package need to do multiple builds but with different <b>...FLAGS</b> options. A concrete example would be needing to change the <b>-O</b> parameter in <b>CFLAGS</b> in the second build:</p>  <pre>    export DEB_CFLAGS_MAINT_APPEND=-O3
    %:
        dh $@
    override_dh_auto_configure:
        dh_auto_configure -Bbuild-deb ...
        DEB_CFLAGS_MAINT_APPEND=-Os dh_auto_configure \
           --reload-all-buildenv-variables -Bbuild-udeb ...
    </pre> <p>Without <b>--reload-all-buildenv-variables</b> in the second call to <b><a href="/docs/linux/man/1-dh_auto_configure/">dh_auto_configure</a></b>(1), the change in <b>DEB_CFLAGS_MAINT_APPEND</b> would be ignored as <b><a href="/docs/linux/man/1-dh_auto_configure/">dh_auto_configure</a></b>(1) would use the cached value of <b>CFLAGS</b> set by <b><a href="/docs/linux/man/1-dh/">dh</a></b>(1).</p> <p>This option is only available with <b>debhelper (&gt;= 12.7~)</b> when the package uses compatibility level 9 or later.</p> </dd> 
<dt><b>--list</b>, <b>-l</b></dt> 
<dd>List all build systems supported by debhelper on this system. The list includes both default and third party build systems (marked as such). Also shows which build system would be automatically selected, or which one is manually specified with the <b>--buildsystem</b> option.</dd>
</dl> <h2>COMPATIBILITY LEVELS</h2>
<p>From time to time, major non-backwards-compatible changes need to be made to debhelper, to keep it clean and well-designed as needs change and its author gains more experience. To prevent such major changes from breaking existing packages, the concept of debhelper compatibility levels was introduced. You must tell debhelper which compatibility level it should use, and it modifies its behavior in various ways.</p>
<p>In current debhelper, you can specify the compatibility level in <i>debian/control</i> by adding a Build-Depends on the debhelper-compat package. For example, to use v14 mode, ensure <i>debian/control</i> has:</p>

<pre>  Build-Depends: debhelper-compat (= 14)
</pre>
<p>This also serves as an appropriate versioned build dependency on a sufficient version of the debhelper package, so you do not need to specify a separate versioned build dependency on the debhelper package unless you need a specific point release of debhelper (such as for the introduction of a new feature or bugfix within a compatibility level).</p>
<p>Note that debhelper does not provide debhelper-compat for experimental or beta compatibility levels; packages experimenting with those compatibility levels should put the compat level in the <b>X-DH-Compat</b> field of the <b>Source</b> stanza of the <i>debian/control</i> file (or, if only for selected commands, the <b>DH_COMPAT</b> environment variable).</p>
<p>Historically, debhelper required specifying the compatibility level in the file <i>debian/compat</i>, and debhelper up to version 14 supports this for backward compatibility. To use this method, the <i>debian/compat</i> file should contain the compatibility level as a single number, and no other content. If you specify the compatibility level by this method, your package will also need a versioned build dependency on a version of the debhelper package equal to (or greater than) the compatibility level your package uses. So, if you specify compatibility level 14 in <i>debian/compat</i>, ensure <i>debian/control</i> has:</p>

<pre>  Build-Depends: debhelper (&gt;= 14~)
</pre>
<p>Note that you must use exactly one method for specifying the default debhelper compat level of the package. Whenever possible, the debhelper-compat build-dependency is recommended.</p>
<p>If needed be, the <b>DH_COMPAT</b> environment variable can be used to override the compat level for a given command. The feature is mostly useful for either temporarily upgrading a few commands to a new compat level or keeping a few commands on a lower compat level. The feature is best used sparingly as it effectively introduces special-cases into the <i>debian/rules</i> file that may be surprising to maintainers or reviewers (or, in the long term, to yourself). Setting a global <b>DH_COMPAT</b> environment variable is not recommended.</p>
<p>Unless otherwise indicated, all debhelper documentation assumes that you are using the most recent compatibility level, and in most cases does not indicate if the behavior is different in an earlier compatibility level, so if you are not using the most recent compatibility level, you're advised to read below for notes about what is different in earlier compatibility levels.</p> <h3>Supported compatibility levels</h3>
<p>The list of supported compatibility levels and the related upgrade check list has moved to <b>debhelper-compat-upgrade-checklist</b>(7).</p> <h2>NOTES</h2> <h3>Multiple binary package support</h3>
<p>If your source package generates more than one binary package, debhelper programs will default to acting on all binary packages when run. If your source package happens to generate one architecture dependent package, and another architecture independent package, this is not the correct behavior, because you need to generate the architecture dependent packages in the binary-arch <i>debian/rules</i> target, and the architecture independent packages in the binary-indep <i>debian/rules</i> target.</p>
<p>To facilitate this, as well as give you more control over which packages are acted on by debhelper programs, all debhelper programs accept the <b>-a</b>, <b>-i</b>, <b>-p</b>, and <b>-s</b> parameters. These parameters are cumulative. If none are given, debhelper programs default to acting on all packages listed in the control file, with the exceptions below.</p>
<p>First, any package whose <b>Architecture</b> field in <b>debian/control</b> does not match the <b>DEB_HOST_ARCH</b> architecture will be excluded (&quot;Debian Policy, section 5.6.8&quot;).</p>
<p>Also, some additional packages may be excluded based on the contents of the <b>DEB_BUILD_PROFILES</b> environment variable and <b>Build-Profiles</b> fields in binary package stanzas in <b>debian/control</b>, according to the draft policy at &lt;https://wiki.debian.org/BuildProfileSpec&gt;.</p>
<p><i>Interaction between package selections and Build-Profiles</i></p>
<p>Build-Profiles affect which packages are included in the package selections mechanisms in debhelper. Generally, the package selections are described from the assumption that all packages are enabled. This section describes how the selections react when a package is disabled due to the active Build-Profiles (or lack of active Build-Profiles).</p>
<dl> 
<dt>-a/--arch, -i/--indep OR no selection options (a raw &quot;dh_X&quot; call)</dt> 
<dd>The package disabled by Build-Profiles is silently excluded from the selection. <p>Note you will receive a warning if <i>all</i> packages related to these selections are disabled. In that case, it generally does not make sense to do the build in the first place.</p> </dd> 
<dt>-N <i>package</i> / --no-package <i>package</i></dt> 
<dd>The option is accepted and effectively does nothing.</dd> 
<dt>-p <i>package</i> / --package <i>package</i></dt> 
<dd>The option is accepted, but debhelper will not act on the package.</dd>
</dl>
<p>Note that it does not matter whether a package is enabled or disabled by default.</p> <h3>Automatic generation of Debian install scripts</h3>
<p>Some debhelper commands will automatically generate parts of Debian maintainer scripts. If you want these automatically generated things included in your existing Debian maintainer scripts, then you need to add <b>#DEBHELPER#</b> to your scripts, in the place the code should be added. <b>#DEBHELPER#</b> will be replaced by any auto-generated code when you run <b>dh_installdeb</b>.</p>
<p>If a script does not exist at all and debhelper needs to add something to it, then debhelper will create the complete script.</p>
<p>When inserting the <b>#DEBHELPER#</b> token into a script, consider whether any of the hand written code has a compelling reason to appear <i>before</i> the <b>#DEBHELPER#</b> token. The <b>#DEBHELPER#</b> token will generally contain the code that start (<i>postinst</i>) or stop (<i>prerm</i>/<i>preinst</i>) any services the package is providing. Often (but not always), it is better to let the code from <b>#DEBHELPER#</b> run first. Common exceptions include things like <b>set -e</b>, initializing <b>debconf</b> (when needed) and special-cases like generation or hand-written management of configuration files. These things should generally occur before the <b>#DEBHELPER#</b> token.</p>
<p>All debhelper commands that automatically generate code in this way let it be disabled by the -n parameter (see above).</p>
<p>Note that the inserted code will be shell code, so you cannot directly use it in a Perl script. If you would like to embed it into a Perl script, here is one way to do that (note that I made sure that $1, $2, etc are set with the set command):</p>

<pre>  my $temp=&quot;set -e\nset -- @ARGV\n&quot; . &lt;&lt; 'EOF';
  #DEBHELPER#
  EOF
  if (system($temp)) {
     my $exit_code = ($? &gt;&gt; 8) &amp; 0xff;
     my $signal = $? &amp; 0x7f;
     if ($exit_code) {
         die(&quot;The debhelper script failed with error code: ${exit_code}&quot;);
     } else {
         die(&quot;The debhelper script was killed by signal: ${signal}&quot;);
     }
  }
</pre> <h3>Automatic injection of substvar dependencies.</h3>
<p>Starting with compat 14, <b>dh_gencontrol</b> will automatically apply relationship substvars to relevant fields. That means that many substvars such as <b>${misc:Depends}</b> and <b>${shlibs:Depends}</b> no longer need to be explicitly mentioned in <i>debian/control</i>. This applies to any substvar named after a field that the installed version of <b>dpkg</b> considers a relation or dependency-like field. For example: <b>${*:Pre-Depends}</b>, <b>${*:Depends}</b>, <b>${*:Recommends}</b>, <b>${*:Conflicts}</b>, <b>${*:Breaks}</b>, <b>${*:Replaces}</b>, <b>${*:Provides}</b>, <b>${*:Built-Using}</b>, <b>${*:Static-Built-Using}</b>, etc.</p> <h3>Automatic generation of miscellaneous dependencies.</h3>
<p>Some debhelper commands may make the generated package need to depend on some other packages. For example, if you use <b><a href="/docs/linux/man/1-dh_installdebconf/">dh_installdebconf</a></b>(1), your package will generally need to depend on debconf. Or if you use <b><a href="/docs/linux/man/1-dh_installxfonts/">dh_installxfonts</a></b>(1), your package will generally need to depend on a particular version of xutils. Keeping track of these miscellaneous dependencies can be annoying since they are dependent on how debhelper does things, so debhelper offers a way to automate it.</p>
<p>As of compat 14, debhelper will automatically inject the relevant dependencies for you, since the dependency is done via a &quot;relationship substvar&quot; (see &lt;https://lists.debian.org/debian-devel/2024/02/msg00230.html&gt; and &lt;https://lists.debian.org/debian-devel/2024/03/msg00030.html&gt; for details).</p>
<p>In earlier compat levels, you have to manually specify the relevant substvars in the relevant fields. Typically, <b>${misc:Depends}</b> for the <b>Depends</b> field and <b>${misc:Pre-Depends}</b> for the <b>Pre-Depends</b> fields.</p>
<p>The variables listed here are releated to miscellaneous dependencies (<b>${misc:*}</b>) and are entirely independent of the standard <b>${shlibs:Depends}</b> generated by <b><a href="/docs/linux/man/1-dh_makeshlibs/">dh_makeshlibs</a></b>(1), and the <b>${perl:Depends}</b> generated by <b><a href="/docs/linux/man/1-dh_perl/">dh_perl</a></b>(1). For compat 13 and earlier you will also have to add these to the respective fields when relevant.</p> <h3>Package build directories</h3>
<p>By default, all debhelper programs assume that the temporary directory used for assembling the tree of files in a package is debian/<i>package</i>.</p>
<p>Sometimes, you might want to use some other temporary directory. This is supported by the <b>-P</b> flag. For example, &quot;<b>dh_installdocs -Pdebian/tmp</b>&quot;, will use <b>debian/tmp</b> as the temporary directory. Note that if you use <b>-P</b>, the debhelper programs can only be acting on a single package at a time. So if you have a package that builds many binary packages, you will need to also use the <b>-p</b> flag to specify which binary package the debhelper program will act on.</p> <h3>udebs</h3>
<p>Debhelper includes support for udebs. To create a udeb with debhelper, add &quot;<b>Package-Type: udeb</b>&quot; to the package's stanza in <i>debian/control</i>. Debhelper will try to create udebs that comply with debian-installer policy, by making the generated package files end in <i>.udeb</i>, not installing any documentation into a udeb, skipping over <i>preinst</i>, <i>postrm</i>, <i>prerm</i>, and <i>config</i> scripts, etc.</p> <h2>ENVIRONMENT</h2>
<p>This section describes some of the environment variables that influences the behaviour of debhelper or which debhelper interacts with.</p>
<p>It is important to note that these must be actual environment variables in order to affect the behaviour of debhelper (not simply <i>Makefile</i> variables). To specify them properly in <i>debian/rules</i>, be sure to &quot;<b>export</b>&quot; them. For example, &quot;<b>export DH_VERBOSE</b>&quot;.</p>
<dl> 
<dt><b>DH_VERBOSE</b></dt> 
<dd>Set to a non-empty value to enable verbose mode. Please see the <b>-v</b> / <b>--verbose</b> option for details.</dd> 
<dt><b>DH_QUIET</b></dt> 
<dd>Set to a non-empty value to enable quiet mode. Debhelper will not output commands calling the upstream build system nor will dh print which subcommands are called and depending on the upstream build system might make that more quiet, too. This makes it easier to spot important messages but makes the output quite useless as buildd log. <p>Ignored if DH_VERBOSE is also set or <b>-v</b> / <b>--verbose</b> is passed.</p> </dd> 
<dt><b>DH_COMPAT</b></dt> 
<dd>Temporarily specifies what compatibility level debhelper should run at, overriding the default compat level of the source package.</dd> 
<dt><b>DH_NO_ACT</b></dt> 
<dd>Set to <b>1</b> to enable no-act mode.</dd> 
<dt><b>DH_OPTIONS</b></dt> 
<dd>All debhelper tools will parse command line arguments listed in this variable before any command option (as if they had been prepended to the command line arguments). Unfortunately, some third-party provided tools may not support this variable and will ignore these command line arguments. <p>When using <b><a href="/docs/linux/man/1-dh/">dh</a></b>(1), it can be passed options that will be passed on to each debhelper command, which is generally better than using DH_OPTIONS.</p> </dd> 
<dt><b>DH_ALWAYS_EXCLUDE</b></dt> 
<dd>If set, this adds the value the variable is set to to the <b>-X</b> options of all commands that support the <b>-X</b> option. Moreover, <b>dh_builddeb</b> will <b>rm -rf</b> anything that matches the value in your package build tree. <p>This can be useful if you are doing a build from a CVS source tree, in which case setting <b>DH_ALWAYS_EXCLUDE=CVS</b> will prevent any CVS directories from sneaking into the package you build. Or, if a package has a source tarball that (unwisely) includes CVS directories, you might want to export <b>DH_ALWAYS_EXCLUDE=CVS</b> in <i>debian/rules</i>, to make it take effect wherever your package is built.</p> <p>Multiple things to exclude can be separated with colons, as in <b>DH_ALWAYS_EXCLUDE=CVS:.svn</b></p> </dd> 
<dt><b>DH_EXTRA_ADDONS</b></dt> 
<dd>If set, this adds the specified dh addons to be run in the appropriate places in the sequence of commands. This is equivalent to specifying the addon to run with the --with flag in the debian/rules file. Any --without calls specifying an addon in this environment variable will not be run. <p>This is intended to be used by downstreams or specific local configurations that require a debhelper addon to be run during multiple builds without having to patch a large number of rules file. If at all possible, this should be avoided in favor of a --with flag in the rules file.</p> </dd> 
<dt><b>DH_COLORS</b>, <b>DPKG_COLORS</b></dt> 
<dd>These variables can be used to control whether debhelper commands should use colors in their textual output. Can be set to &quot;always&quot;, &quot;auto&quot; (the default), or &quot;never&quot;. <p>Note that <b>DPKG_COLOR</b> also affects a number of dpkg related tools and debhelper uses it on the assumption that you want the same color setting for dpkg and debhelper. In the off-hand chance you want different color setting for debhelper, you can use <b>DH_COLORS</b> instead or in addition to <b>DPKG_COLORS</b>.</p> </dd> 
<dt><b>NO_COLOR</b></dt> 
<dd>If no explicit request for color has been given (e.g. <b>DH_COLORS</b> and <b>DPKG_COLORS</b> are both unset), the presence of this environment variable cause the default color setting to be &quot;never&quot;. <p>The variable is defined according to &lt;https://no-color.org/&gt;. In this project, the environment variables (such as <b>DH_COLORS</b>) are considered an explicit request for color.</p> </dd> 
<dt><b>CFLAGS</b>, <b>CPPFLAGS</b>, <b>CXXFLAGS</b>, <b>OBJCFLAGS</b>, <b>OBJCXXFLAGS</b>, <b>GCJFLAGS</b>, <b>FFLAGS</b>, <b>FCFLAGS</b>, <b>LDFLAGS</b></dt> 
<dd>By default (in any non-deprecated compat level), debhelper will automatically set these flags by using <b><a href="/docs/linux/man/1-dpkg-buildflags/">dpkg-buildflags</a></b>(1), when they are unset. If you need to change the default flags, please use the features from <b><a href="/docs/linux/man/1-dpkg-buildflags/">dpkg-buildflags</a></b>(1) to do this (e.g. <b>DEB_BUILD_MAINT_OPTIONS=hardening=all</b> or <b>DEB_CPPFLAGS_MAINT_APPEND=-DCUSTOM_MACRO=true</b>) rather than setting the concrete variable directly.</dd> 
<dt><b>HOME</b>, <b>XDG_*</b></dt> 
<dd>In compat 13 and later, these environment variables are reset before invoking the upstream build system via the <b>dh_auto_*</b> helpers. The variables <b>HOME</b> (all <b>dh_auto_*</b> helpers) and <b>XDG_RUNTIME_DIR</b> (<b>dh_auto_test</b> only) will be set to a writable directory. All remaining variables and <b>XDG_RUNTIME_DIR</b> (except for during <b>dh_auto_test</b>) will be cleared. <p>The <b>HOME</b> directory will be created as an empty directory but it will be reused between calls to <b>dh_auto_*</b>. Any content will persist until explicitly deleted or <b>dh_clean</b>.</p> </dd> 
<dt><b>DEB_BUILD_OPTIONS</b></dt> 
<dd>Please see &quot;Supported flags in DEB_BUILD_OPTIONS&quot; for this environment variable. <p>Please note that this variable should <i>not</i> be altered by package maintainers inside <i>debian/rules</i> to change the behaviour of debhelper. Instead, where the package maintainer need these features, they should look disabling the relevant feature directly (e.g. by overriding the concrete tools).</p> </dd> 
<dt><b>DEB_BUILD_MAINT_OPTIONS</b></dt> 
<dd>This is a dpkg specific environment variable (see e.g. <b><a href="/docs/linux/man/1-dpkg-buildflags/">dpkg-buildflags</a></b>(1)). The debhelper tool suite silently ignores it. <p>It is documented here because it has a similar name to <b>DEB_BUILD_OPTIONS</b>, which make some people mistakenly assume that debhelper will also react to this variable.</p> </dd>
</dl> <h3>Supported flags in DEB_BUILD_OPTIONS</h3>
<p>The debhelper tool suite reacts to the following flags in <b>DEB_BUILD_OPTIONS</b>.</p>
<dl> 
<dt><b>dherroron=obsolete-compat-levels</b></dt> 
<dd><i>This is a debhelper specific value.</i> <p>When <b>dherroron</b> is present and set to <b>obsolete-compat-levels</b>, then debhelper tools will promote deprecation warnings for usage of old soon to be removed compat levels into errors.</p> <p>This is useful for automated checking for code relying on deprecated compat levels that is scheduled for removal.</p> <p>This option is intended for testing purposes; not production builds.</p> </dd> 
<dt><b>nostrip</b></dt> 
<dd><i>This value will change the content of the debs being built. The .deb</i> <i>packages built when this is set is therefore not bit-for-bit reproducible</i> <i>with a regular build in the general case.</i> <p>This value will cause the official debhelper tools will skip actions and helpers that either remove, detach or deduplicate debugging symbols in ELF binaries.</p> <p>This value affects <b><a href="/docs/linux/man/1-dh_dwz/">dh_dwz</a></b>(1) and <b><a href="/docs/linux/man/1-dh_strip/">dh_strip</a></b>(1).</p> </dd> 
<dt><b>nocheck</b></dt> 
<dd>This value will cause the official debhelper build systems to skip runs of upstream test suites. <p>Package maintainers looking to avoid running the upstream tests should <b>not</b> rely on this. Instead, they can add an empty override target to skip <b>dh_auto_test</b>.</p> <p>This value affects <b><a href="/docs/linux/man/1-dh_auto_test/">dh_auto_test</a></b>(1).</p> </dd> 
<dt><b>nodoc</b></dt> 
<dd><i>This value will change the content of the debs being built. The .deb</i> <i>packages built when this is set is therefore not bit-for-bit reproducible</i> <i>with a regular build in the general case.</i> <p>This value will cause several debhelper tools to skip installation of documentation such as manpages or upstream provided documentation. Additionally, the tools will also ignore if declared documentation is &quot;missing&quot; on the assumption that the documentation has not been built.</p> <p>This value effects tools <i>like</i> <b><a href="/docs/linux/man/1-dh_installdocs/">dh_installdocs</a></b>(1), which <i>knows</i> it is working with documentation.</p> </dd> 
<dt><b>notrimdch</b></dt> 
<dd><i>This value will change the content of the debs being built. The .deb</i> <i>packages built when this is set is therefore not bit-for-bit reproducible</i> <i>with a regular build in the general case.</i> <p>This value will cause <b><a href="/docs/linux/man/1-dh_installchangelogs/">dh_installchangelogs</a></b>(1) to act as if it had been passed the <b>--no-trim</b> option, forcing it to forgo removing older entries from changelogs.</p> </dd> 
<dt><b>noautodbgsym</b>, <b>noddebs</b></dt> 
<dd><i>The official name is noautodbgsym. The noddebs variant is accepted</i> <i>for historical reasons.</i> <p>This value causes debhelper to skip the generation of automatically generated debug symbol packages.</p> <p>This value affects <b><a href="/docs/linux/man/1-dh_strip/">dh_strip</a></b>(1).</p> </dd> 
<dt><b>parallel=N</b></dt> 
<dd>This value enables debhelper to use up to <b>N</b> threads or processes (subject to parameters like <b>--no-parallel</b> and <b>--max-parallel=M</b>). Not all debhelper tools work with parallel tasks and may silently ignore the request. <p>This value affects many debhelper tools. Most notably <b>dh_auto_*</b>, which will attempt to run the underlying upstream build system with that number of threads.</p> </dd> 
<dt><b>terse</b></dt> 
<dd>This value will cause the official debhelper build systems to configure upstream builds to be terse (i.e. reduce verbosity in their output). This is subject to the upstream and the debhelper build system supporting such features. <p>This value affects most <b>dh_auto_*</b> tools directly. For commands provided by the debhelper package, it also causes the tools to act like the <b>DH_QUIET</b> environment variable was non-empty.</p> </dd>
</dl>
<p>Unknown flags are silently ignored.</p>
<p>Note third-party debhelper-like tools or third-party provided build systems may or may not react to the above flags. This tends to depend on implementation details of the tool.</p> <h2>SEE ALSO</h2>
<dl> 
<dt><b>debhelper-compat-upgrade-checklist</b>(7)</dt> 
<dd>List of supported compat levels and an upgrade checklist for each of them.</dd> 
<dt><i>/usr/share/doc/debhelper/examples/</i></dt> 
<dd>A set of example <i>debian/rules</i> files that use debhelper.</dd> 
<dt>&lt;http://joeyh.name/code/debhelper/&gt;</dt> 
<dd>Debhelper web site.</dd>
</dl> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joeyh@debian.org&gt;</p>

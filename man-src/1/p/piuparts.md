---
title: "piuparts(1)"
name: "piuparts"
section: "1"
letter: "p"
url: "/docs/linux/man/1-piuparts/"
description: "piuparts – .deb installation, upgrade, and removal testing suite"
---

<p>piuparts – .deb installation, upgrade, and removal testing suite</p>
 <h2>SYNOPSIS</h2>
<pre><code>piuparts [-a -p -v -V] [-d distro] [-i filename] [-I regexp] [-l logfile] [-m URL] [--bindmount dir] [package ...] [changes_file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>piuparts</b> tests that Debian packages handle installation, upgrading, and removal correctly. It does this by creating a minimal Debian installation in a chroot, and installing, upgrading, and removing packages in that environment, and comparing the state of the directory tree before and after. <b>piuparts</b> reports any files that have been added, removed, or modified during this process.</p>
<p><b>piuparts</b> is meant as a quality assurance tool for people who create Debian packages to test them before they upload them to the Debian package archive.</p>
<p>By default, piuparts can do three different tests:</p> <ul> <li>A simple install-purge test within one Debian distribution (chosen with the <b>-d</b> option, unstable by default). It sets up the chroot with the desired distribution, then installs and purges the packages, and reports problems.</li> <li>A simple install-upgrade-purge test within one Debian distribution. This test is like the install-purge test, but it installs the packages first via <b>apt-get</b> and then upgrades them with the package files given on the command line. If the command line has package names (option <b>--apt</b> used), or no tested package is known to <b>apt-get</b> (new packages), this test is skipped, otherwise it is performed automatically.</li> <li>An upgrade test between Debian releases. This test is enabled by using the <b>-d</b> option multiple times and disables the other two tests. It sets up the chroot with the first distribution named, then upgrades it to each successive one, and then remembers the directory tree state at the end. After this, it starts over with the chroot of the first distribution, installs the desired packages (via <b>apt-get install</b>), and does the successive upgrading (via <b>apt-get dist-upgrade</b>). Then, if package files (and not just package names) were given on the command line, it installs them. Finally, it reports problems against the state of the directory tree at the last distribution compared with the state without the packages having been installed. This test can be quite slow to execute. Note that this does not work with experimental, because <b>apt-get</b> does not automatically upgrade to packages in experimental. To test a particular package or group of packages in experimental, use the second test.</li>
</ul><p>Command line arguments are the paths to package files (e.g., <b>piuparts_1.0-1_all.deb</b>), paths to changes files (e.g., <b>piuparts_1.0-1_i386.changes</b>), or names of packages, if the <b>--apt</b> option is given.</p>
<p>When processing changes files, by default, all packages in a changes file will be processed together with all individual packages given on the command line. Then each package given on the command line is processed in a single group. If <b>--single-changes-list</b> is used, the packages in all changes files are processed together along with any individual packages that were given on the command line. To avoid this behaviour, it is possible to specify <b>--single-packages</b>.</p>
<p><b>piuparts</b> outputs to the standard output some log messages to show what is going on. If a log file is used, the messages go there as well.</p>
<p><b>piuparts</b> requires root rights to test packages. It does not have to be run in the initial namespace though. When running it as non-root, it'll create a new Linux namespace and rerun itself as root inside said namespace. For this to work, your user needs have an subuid range (which happens by default since a few years) and you need to install the <i>uidmap</i> package to provide setuid helpers <b>newuidmap</b> and <b>newgidmap</b>.</p> <h2>OPTIONS</h2>
<p>Options must come before the other command line arguments.</p> <dl> 
<dt><b>-a, --apt</b></dt> 
<dd>The package arguments on the command line are to be treated as package names and installed via <b>apt-get install</b> instead of being names of package files, to be installed via <b>dpkg -i</b>.</dd>
</dl><dl> 
<dt><b>--allow-database</b></dt> 
<dd>Allow starting MySQL and PostgreSQL database servers in the chroot for packages requiring database access in their maintainer scripts. Do not use this option if there is already a database server running on the system running <b>piuparts</b> (or <b>piuparts-slave</b>)! In master-slave setups with multiple slaves running on one host collisions may occur, these will be detected by <b>detect_piuparts_issues</b> and the affected packages will be tested again.</dd>
</dl><dl> 
<dt><b>--arch arch</b></dt> 
<dd>Create chroot and run tests for (non-default) architecture <i>arch</i>. The default is the output from <b>dpkg --print-architecture</b>.</dd>
</dl><dl> 
<dt><b>-b tarball, --basetgz tarball</b></dt> 
<dd>Use <b>tarball</b> as the contents of the initial chroot, instead of building a new one with <b>debootstrap</b>. <p>The tarball can be created with the <b>-s</b> option, or you can use one that <b>pbuilder</b> has created (see <b>-p</b>). If you create one manually, make sure the root of the chroot is the root of the tarball. Despite the option name implying gzip compression, the compression scheme is deduced by <b>tar</b> from the filename suffix.</p> </dd>
</dl><dl> 
<dt><b>--bindmount dir</b></dt> 
<dd>Bind-mount a directory inside the chroot.</dd>
</dl><dl> 
<dt><b>--bootstrapcmd cmd</b></dt> 
<dd>Set alternative chroot bootstrap command (including command line options). The default is <b>debootstrap --variant=minbase</b>. Needs to be compatible with typical <b>debootstrap</b> command line options such as <b>--arch</b> and <b>--include</b>. For <b>mmdebstrap</b> use: <b>--bootstrapcmd=mmdebstrap --skip=check/empty --variant=minbase</b>.</dd>
</dl><dl> 
<dt><b>-d name, --distribution name</b></dt> 
<dd>Which Debian distribution to use: a code name (for example <b>bullseye</b>, <b>bookworm</b> or <b>sid</b>) or <b>experimental</b>. The default is <b>sid</b> (= <b>unstable</b>).</dd>
</dl><dl> 
<dt><b>-D flavor, --defaults flavor</b></dt> 
<dd>Use default settings suitable for a particular flavor of Debian: either <b>debian</b> or <b>ubuntu</b>. The default is <b>debian</b>.</dd>
</dl><dl> 
<dt><b>--do-not-verify-signatures</b></dt> 
<dd>Do not verify signatures from the Release files when running debootstrap. Also set <b>APT::Get::AllowUnauthenticated</b> accordingly in <b>/etc/apt/apt.conf</b> in the chroots.</dd>
</dl><dl> 
<dt><b>--dpkg-force-confdef</b></dt> 
<dd>Make <b>dpkg</b> use <b>--force-confdef</b>, which lets <b>dpkg</b> always choose the default action when a modified conffile is found. This option will make <b>piuparts</b> ignore errors it was designed to report and therefore should only be used to hide problems in depending packages. <i>This option shall normally not be used.</i> (See #466118 &lt;https://bugs.debian.org/466118&gt;.)</dd>
</dl><dl> 
<dt><b>--dpkg-noforce-unsafe-io</b></dt> 
<dd>Prevent running <b>dpkg</b> with <b>--force-unsafe-io</b>. <b>--force-unsafe-io</b> causes <b>dpkg</b> to skip certain file system syncs known to cause substantial performance degradation on some filesystems. Thus, including this option reverts to safe but slower behavior. The <b>--dpkg-noforce-unsafe-io</b> is required for running tests on distributions older than squeeze.</dd>
</dl><dl> 
<dt><b>--no-eatmydata</b></dt> 
<dd>Prevent use of eatmydata. The --no-eatmydata option is required for running tests on squeeze or older distributions.</dd>
</dl><dl> 
<dt><b>--extra-old-packages pkg1[,pkg2]...</b></dt> 
<dd>Install additional old packages before upgrading. Allows testing package renames/merges where the old package is no longer available in the new distribution and the new one utilizes Conflicts/Replaces. The argument is a comma separated list of package names and the option can be given multiple times. For install/purge tests these packages will be installed before the package that is to be tested.</dd>
</dl><dl> 
<dt><b>-e dirname, --existing-chroot dirname</b></dt> 
<dd>Use the specified directory as source for the new chroot, instead of building a new one with debootstrap. This is similar to <b>--basetgz</b>, but the contents are not archived. See also the <b>--hard-link</b> option.</dd>
</dl><dl> 
<dt><b>--distupgrade-to-testdebs</b></dt> 
<dd>Use the &quot;testdebs&quot; repository to override the packages in the distupgrade target distribution. This allows one to test complex upgrade paths before the packages enter the archive.</dd>
</dl><dl> 
<dt><b>--extra-repo deb-line</b></dt> 
<dd>Provide an additional (unparsed) line to be appended to <b>sources.list</b>, for example:</dd>
</dl> 
<pre>'deb &lt;URL&gt; &lt;distrib&gt; &lt;components&gt;'
 or
'deb file:// &lt;/bind/mount&gt; ./'
</pre>
<p>Useful for e.g. backports, security or local repositories that cannot be handled by <b>--mirror</b>. May be repeated to add more than one line.</p><dl> 
<dt><b>--fake-essential-packages pkg1[,pkg2]...</b></dt> 
<dd>Install additional packages in the base chroot that are not removed after the test. These are available during purge and for checking against mistreatment. Takes a comma separated list of package names and can be given multiple times.</dd>
</dl><dl> 
<dt><b>--hard-link</b></dt> 
<dd>When the <b>--existing-chroot</b> option is used, and the source directory is on the same filesystem, hard-link files instead of copying them. This is faster, but any modifications to files will be reflected in the originals.</dd>
</dl><dl> 
<dt><b>-i filename, --ignore filename</b></dt> 
<dd>Add a filename to the list of filenames to be ignored when comparing changes before and after installation. By default, <b>piuparts</b> ignores files that always change during a package installation and uninstallation, such as <b>dpkg</b> status files. The filename should be relative to the root of the chroot (e.g., <b>var/lib/dpkg/status</b>). Filenames prefixed with a <b>:</b> will be logged verbosely if found. This option can be used as many times as necessary.</dd>
</dl><dl> 
<dt><b>-I regexp, --ignore-regexp regexp</b></dt> 
<dd>Add a regular expression pattern to the list of patterns for filenames to be ignored when comparing changes before and after installation. Patterns prefixed with a <b>:</b> will log verbosely all matching files. This option can be used as many times as necessary.</dd>
</dl><dl> 
<dt><b>--install-purge-install</b></dt> 
<dd>Purge package after installation and reinstall. All dependencies are available during purge.</dd>
</dl><dl> 
<dt><b>--install-recommends</b></dt> 
<dd>Enable installation of Recommends.</dd>
</dl><dl> 
<dt><b>--install-suggests</b></dt> 
<dd>Enable installation of Suggests.</dd>
</dl><dl> 
<dt><b>--install-remove-install</b></dt> 
<dd>Remove package after installation and reinstall. For testing installation in config-files-remaining state.</dd>
</dl><dl> 
<dt><b>-k, --keep-env</b></dt> 
<dd>Depending on which option is passed, keep the environment used for testing after the program ends</dd>
</dl> <ul> <li>By default it doesn't remove the temporary directory for the chroot,</li> <li>or if <b>--schroot</b> is used, the schroot session is not terminated,</li> <li>or if <b>--docker-image</b> is used, the container created is not destroyed.</li>
</ul>
<dl> 
<dt><b>-K filename, --keyring filename</b></dt> 
<dd>Use <b>filename</b> as the keyring to use with debootstrap when creating chroots.</dd>
</dl><dl> 
<dt><b>--keep-sources-list</b></dt> 
<dd>Don't modify the chroot's <b>/etc/apt/sources.list</b>.</dd>
</dl><dl> 
<dt><b>--list-installed-files</b></dt> 
<dd>List the files added to the chroot after the installation of the package and after the installation of the package dependencies.</dd>
</dl><dl> 
<dt><b>--lvm-volume lvm-volume</b></dt> 
<dd>Use the specified <i>lvm-volume</i> as source for the chroot, instead of building a new one with debootstrap. This creates a snapshot of the given LVM volume and mounts it to the chroot path.</dd>
</dl><dl> 
<dt><b>--lvm-snapshot-size snapshot-size</b></dt> 
<dd>Use the specified <i>snapshot-size</i> as snapshot size when creating a new LVM snapshot (default: 1G)</dd>
</dl><dl> 
<dt><b>-l filename, --log-file filename</b></dt> 
<dd>Append log file to <b>filename</b> in addition to the standard output.</dd>
</dl><dl> 
<dt><b>--log-level level</b></dt> 
<dd>Display messages from loglevel <i>level</i>, possible values are: <i>error</i>, <i>info</i>, <i>dump</i>, <i>debug</i>. The default is <i>dump</i>.</dd>
</dl><dl> 
<dt><b>--max-command-output-size size</b></dt> 
<dd>Set the maximum permitted command output to <i>size</i> (in MB) for debugging runs exceeding the default of 8 MB.</dd>
</dl><dl> 
<dt><b>--merged-usr</b></dt> 
<dd>When using debootstrap to create the chroot, use the <b>--merged-usr</b> option to create a chroot with <b>/bin</b>, <b>/lib</b>, <b>/sbin</b> being symlinks to their <b>/usr</b> counterparts.</dd>
</dl><dl> 
<dt><b>--no-merged-usr</b></dt> 
<dd>When using debootstrap to create the chroot, use the <b>--no-merged-usr</b> option.</dd>
</dl><dl> 
<dt><b>-m URL, --mirror URL</b></dt> 

</dl> <p>Which Debian mirror to use. The default is the first mirror named in <b>/etc/apt/sources.list</b> or <b>http://deb.debian.org/debian</b> if none is found. This option may be used multiple times to use multiple mirrors. Only the first mirror is used with <b>debootstrap</b>.</p><p>The 'components' that are used for a mirror can also be set with this option: a space separated list within the same argument (so you need to quote the entire argument in the shell). If no components are given explicitly, the usual Debian components are used (<i>main</i>, <i>contrib</i>, <i>non-free</i> and <i>non-free-firmware</i>). For the mirrors read from <b>/etc/apt/sources.list</b>, the components are read from the same place.</p>
<p>Note that <b>file:</b> addresses work if the directories are made accessible from within the chroot with <b>--bindmount</b>.</p><dl> 
<dt><b>--no-adequate</b></dt> 
<dd>Don't run <b>adequate</b> after installation. The default is to run <b>adequate</b>, provided it is installed.</dd>
</dl><dl> 
<dt><b>--no-check-valid-until</b></dt> 
<dd>Set <b>apt</b> option <b>Acquire::Check-Valid-Until=false</b> in the chroot to ignore the expiration of Release files. This is needed for testing archived releases.</dd>
</dl><dl> 
<dt><b>--no-diversions</b></dt> 
<dd>Don't check for broken diversions.</dd>
</dl><dl> 
<dt><b>-n, --no-ignores</b></dt> 
<dd>Forget all built-in and other ignores that have been set so far. Any <b>-i</b> or <b>-I</b> arguments that come after this one will be obeyed, but none of the ones that come before.</dd>
</dl><dl> 
<dt><b>-N, --no-symlinks</b></dt> 
<dd>Don't check for broken symlinks.</dd>
</dl><dl> 
<dt><b>--fail-if-inadequate</b></dt> 
<dd>Fail on inadequate results from running <b>adequate</b>. The default is to just issue those errors as warnings.</dd>
</dl><dl> 
<dt><b>--fail-on-broken-symlinks</b></dt> 
<dd>Fail on broken symlinks. The default is to just issue those errors as warnings.</dd>
</dl><dl> 
<dt><b>--no-upgrade-test</b></dt> 
<dd>Skip testing upgrade from an existing version in the archive.</dd>
</dl><dl> 
<dt><b>--no-install-purge-test</b></dt> 
<dd>Skip the install and purge test.</dd>
</dl><dl> 
<dt><b>-p, --pbuilder</b></dt> 
<dd>Use <b>/var/cache/pbuilder/base.tgz</b> as the base tarball. This is a shorthand so that you don't need to use <b>-b</b> for it.</dd>
</dl><dl> 
<dt><b>--pedantic-purge-test</b></dt> 
<dd>Be pedantic when checking if a purged package leaves files behind. If this option is not set, files left in <b>/tmp</b> are ignored.</dd>
</dl><dl> 
<dt><b>--proxy URL</b></dt> 
<dd>Use the proxy at <i>URL</i> to access the Debian mirror(s). Takes precedence over the <b>http_proxy</b> environment variable. Using a local proxy is recommended because <b>piuparts</b> may use large amounts of bandwidth to repeatedly download the same files.</dd>
</dl><dl> 
<dt><b>-s filename, --save filename</b></dt> 
<dd>Save the chroot, after it has been set up, as a tarball into <b>filename</b>. It can then be used with <b>-b</b>.</dd>
</dl><dl> 
<dt><b>-B filename, --end-meta filename</b></dt> 
<dd>Load chroot package selection and file meta data from <b>filename</b>. See the function <b>install_and_upgrade_between_distros()</b> in <b>piuparts.py</b> for defaults. Mostly useful for large scale distro upgrade tests.</dd>
</dl><dl> 
<dt><b>-S filename, --save-end-meta filename</b></dt> 
<dd>Save chroot package selection and file meta data in <b>filename</b> for later use. See the function <b>install_and_upgrade_between_distros()</b> in <b>piuparts.py</b> for defaults. Mostly useful for large scale distro upgrade tests.</dd>
</dl><dl> 
<dt><b>--scriptsdir directory</b></dt> 
<dd>Directory where are custom scripts are placed. By default, this is not set. For more information about this, read <b>README_server.txt</b></dd>
</dl><dl> 
<dt><b>--schroot SCHROOT-NAME</b></dt> 
<dd>Use schroot session named <i>SCHROOT-NAME</i> for the testing environment, instead of building a new one with <b>debootstrap</b>.</dd>
</dl><dl> 
<dt><b>--docker-image DOCKER-IMAGE</b></dt> 
<dd>Use a container created from the docker image <i>DOCKER-IMAGE</i> for the testing environment, instead of building a new one with <b>debootstrap</b>. This only supports <b>overlay2</b> for now and it uses the <b>MergedDir</b> layer where <b>piuparts</b> can access, add, edit and remove files easily by directly accessing the directory.</dd>
</dl><dl> 
<dt><b>--single-changes-list</b></dt> 
<dd>When processing changes files, <b>piuparts</b> will process the packages in each individual changes file separately. This option will set <b>piuparts</b> to scan the packages of all changes files together along with any individual package files that may have been given on the command line.</dd>
</dl><dl> 
<dt><b>--single-packages</b></dt> 
<dd>Process every package file or package name individually, thus <b>piuparts</b> process runs multiple times. This option can be useful with conflicting packages.</dd>
</dl><dl> 
<dt><b>--shell-on-error</b></dt> 
<dd>Start an interactive shell in the chroot after an error occurred. This should help debugging failures directly inside the <b>piuparts</b> test environment. The chroot cleanup will continue after the shell terminates. Note: This does not work if the <b>piuparts</b> command is prefixed with 'timeout', which is usually the case in command lines directly copied from logfiles from a master-slave setup. Removing the 'timeout' part is sufficient.</dd>
</dl><dl> 
<dt><b>--skip-minimize</b></dt> 
<dd>Allow skip minimize chroot step. This is useful when you want to test several packages with <b>piuparts</b>. You can prepare a tarball already minimized and skip this step in all the tests. This is the default now.</dd>
</dl><dl> 
<dt><b>--minimize</b></dt> 
<dd>Minimize the chroot with debfoster. This used to be the default until #539142 &lt;https://bugs.debian.org/539142&gt; was fixed.</dd>
</dl><dl> 
<dt><b>--skip-cronfiles-test</b></dt> 
<dd>Skip testing the output from the cron files left in the system after remove a package.</dd>
</dl><dl> 
<dt><b>--skip-logrotatefiles-test</b></dt> 
<dd>Skip testing the output from the logrotate files left in the system after remove a package.</dd>
</dl><dl> 
<dt><b>--testdebs-repo deb-line</b></dt> 
<dd>Provide an additional line to be appended to sources.list, for example:</dd>
</dl> 
<pre>'deb [ trusted=yes ] &lt;URL&gt; &lt;distrib&gt; &lt;components&gt;'
 or
'deb [ trusted=yes ] file:// &lt;/bind/mount&gt; ./'
</pre>
<p>If only an URL or local path is given as argument, <b>deb [ trusted=yes ]</b>, <b>file://</b>, and <b>./</b> will be prepended/appended as needed. The &quot;testdebs&quot; repository provides the packages to be tested (and some additional dependencies, if needed, e.g. all packages built from the same source package as the (binary) package being tested) and can be used for testing complex installation and upgrade scenarios involving dependencies that are not yet in the archive. This repository will be available only for installing the target packages. Dependency resolution will be done by <b>apt-get</b>. The packages to be tested can be passed as <b>.deb</b>s or as package names (with <b>--apt</b>).</p>
<p>The <b>trusted=yes</b> option causes this (and only this) repository to be trustworthy even if the Packages file is not signed, such that a (globally acting) <b>--do-not-verify-signatures</b> will not be needed.</p><dl> 
<dt><b>-t directory, --tmpdir directory</b></dt> 
<dd>Use <i>directory</i> as the place where temporary files and directories are created. The default is the environment variable <b>TMPDIR</b>, or <b>/tmp</b> if not set. Note: the temporary directory must <i>not</i> be mounted with the <i>nodev</i> or <i>nosuid</i> mount option.</dd>
</dl><dl> 
<dt><b>--update-retries num-retries</b></dt> 
<dd>Rerun <b>apt-get update</b> up to <i>num-retries</i> times. Useful to work around temporary network failures and hashsum mismatch errors.</dd>
</dl><dl> 
<dt><b>--upgrade-before-dist-upgrade</b></dt> 
<dd>Perform two-stage upgrades: <b>apt-get upgrade &amp;&amp; apt-get dist-upgrade</b>.</dd>
</dl><dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>This option no longer has any meaning, but it is still accepted for backwards compatibility.</dd>
</dl><dl> 
<dt><b>-V, --version</b></dt> 
<dd>Write out the version number of the program.</dd>
</dl><dl> 
<dt><b>--warn-on-debsums-errors</b></dt> 
<dd>Print a warning rather than failing if debsums reports modified files.</dd>
</dl><dl> 
<dt><b>--warn-on-leftovers-after-purge</b></dt> 
<dd>Print a warning rather than failing if files are left behind after purge.</dd>
</dl><dl> 
<dt><b>--warn-on-others</b></dt> 
<dd>Print a warning rather than failing if files are left behind, modified, or removed by a package that was not given on the command-line. <p>This way, you can basically isolate the purge test to your own packages. If a package that is brought in as a dependency doesn't purge cleanly, the test will not fail because of it (but a warning message will be printed).</p> <p>Behavior with multiple packages given on the command-line could be problematic, particularly if the dependency tree of one package in the list includes another in the list. Therefore, it is recommended to use this option with one package at a time.</p> </dd>
</dl><dl> 
<dt><b>--warn-on-usr-move disabled|warn|fail</b></dt> 
<dd>Whether to enable the test (with a warning or a failure) that checks if files are moved between <b>/</b><i>bin|sbin|lib*</i> and <b>/usr/</b><i>bin|sbin|lib*</i>. Accepted values: <i>disabled</i> (default), <i>warn</i>, <i>fail</i>.</dd>
</dl><h2>EXAMPLES</h2>
<p>Assume that you have just built a new version of your Debian package, to be uploaded to Debian unstable. It is in <b>../foo_1.0-2_i386.deb</b> and you would like to know whether it installs and uninstalls properly. Here's what you would do:</p> 
<pre>piuparts ../foo_1.0-2_i386.deb
</pre>
<p>If the package exists in the Debian archive already, the above command also tests that it upgrades properly.</p>
<p>To do the same test, but using a particular mirror, and only the main component, you would do this:</p> 
<pre>piuparts -m 'http://gytha/debian main' ../foo_1.0-2_i386.deb
</pre>
<p>If you want to do the same as above but for your changes files, pass in your changes files when running <b>piuparts</b>, and <b>piuparts</b> will process each package in the changes files as though you had passed all those packages on the command line to <b>piuparts</b> yourself. For example:</p> 
<pre>piuparts ../foo_1.0-2_i386.changes
piuparts -m 'http://gytha/debian main' ../foo_1.0-2_i386.changes
</pre>
<p>If you want to test that a package installs properly in the stable (currently bullseye) Debian release, then can be upgraded to the testing (currently bookworm) and unstable (sid) versions, and then uninstalled without problems, you would give the following command:</p> 
<pre>piuparts -a -d bullseye -d bookworm -d sid foo
</pre>
<h2>ENVIRONMENT</h2> <dl> 
<dt><b>TMPDIR</b></dt> 
<dd>Location for temporary files and directories. If not set, use <b>/tmp</b>. See also the <b>--tmpdir</b> option.</dd>
</dl><h2>NOTES</h2>
<p>Output of commands run by <b>piuparts</b> is limited to three megabytes. To change this limit, the source code needs to be edited. Commands exceeding this limit will be aborted.</p> <h2>SEE ALSO</h2>
<p><b>pbuilder(1)</b>, <b><a href="/docs/linux/man/8-debootstrap/">debootstrap</a>(8)</b></p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (&lt;liw@iki.fi&gt;) and others</p>

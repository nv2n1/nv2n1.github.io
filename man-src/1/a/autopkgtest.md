---
title: "autopkgtest(1)"
name: "autopkgtest"
section: "1"
letter: "a"
url: "/docs/linux/man/1-autopkgtest/"
description: "autopkgtest – test an installed binary package using the source package's tests"
---

<p>autopkgtest – test an installed binary package using the source package's tests</p> <h2>SYNOPSIS</h2>
<pre><code>autopkgtest [options...] [testbinary...] testsrc -- virt-server [virt-server-arg...]</code></pre><h2>DESCRIPTION</h2>
<p>autopkgtest runs tests on binary Debian packages, as installed on a system (called &quot;testbed&quot;). The tests are supplied in the source package.</p>
<p>autopkgtest runs each test supplied by a particular package and reports the results. It drives the specified virtualisation regime as appropriate, parses the test description metadata, and arranges for data to be copied to and from the testbed as required.</p>
<p>See /usr/share/doc/autopkgtest/README.running-tests.rst.gz for an introduction about how to use autopkgtest.</p>
 <h2>TESTING A DEBIAN PACKAGE</h2>
<p>Positional (non-option) arguments specify exactly one source package (containing the test code) and optionally some binary packages to test.</p>
<p>testsrc can be one of:</p>

<dl> 
<dt><b>.dsc file</b></dt> 
<dd>Run tests from Debian <i>.dsc</i> source package. By default the package will also be built and the resulting binaries will be used to satisfy test dependencies; to disable that, specify the <b>-B</b>/<b>--no-built-binaries</b> option.  </dd> 
<dt><b>source package directory</b></dt> 
<dd>Run tests from a Debian source tree directory. If that is an unbuilt tree, this is very similar to specifying a <b>.dsc</b>. If that is a built tree, all test dependencies get satisfied by archive packages, unless you explicitly specify locally built .debs as well. <p><b>Attention:</b> If you just specify a bare directory name which is a legal Debian source package name, it will be interpreted as the latter (see below). In this case, prefix the directory name with <b>./</b>.</p>  </dd> 
<dt><b>current directory</b></dt> 
<dd>If no source package is specified on the command line and the current directory is a Debian source package, this will be tested.  </dd> 
<dt><b>source package name</b></dt> 
<dd>Downloads the given source package name with <b>apt-get source</b> in the testbed and run its tests. This is similar to specifying a .dsc but avoids copying the source from the host to the testbed. Possibly built binaries (if the test specifies <b>build-needed) will</b> <b>not</b> be used to satisfy dependencies, as usually in this mode you want to test binaries from a real archive.  </dd> 
<dt><b>git URL or URL#branch</b></dt> 
<dd>Git-clones the given URL (which must contain an unbuilt Debian source tree) and runs the tests from that. If <i>branch</i> is given, this branch will be checked out instead of the default (usually &quot;master&quot;). This can also be a more general refspec such as #refs/pull/123/head&quot; for a GitHub pull request. <p>This is very similar to cloning manually and specifying the checkout directory as test; i. e. this is commonly used with <b>--no-built-binaries</b>. The <b>git</b> package will be installed if necessary.</p>  </dd> 
<dt><b>.changes file</b></dt> 
<dd>Run tests from the .dsc source package in the given .changes file. If the .changes contains .deb packages, they will be used for the test. Acts as if you had specified the .debs and .dsc from the .changes file as explicit arguments. Note that if the .changes contains <i>only</i> debs, the corresponding .dsc still needs to be specified alongside, or the current directory must be the source package.  </dd>
</dl>
<p>All other positional arguments must be .deb binary packages. They will be used for both build and test dependencies of the source package. If any binary package is given, then <b>--no-built-binaries</b> is implied.</p>
 <h2>TEST OPTIONS</h2>
<dl> 
<dt><b>-a</b> ARCH<b> | --test-architecture=</b>ARCH</dt> 
<dd> <p>Make the testbed a multiarch system, set up the environment for cross-building (possibly installing extra build dependencies), and run tests for the specified foreign architecture rather than for the testbed native architecture. Assumes that ARCH binaries can be run on the testbed, possibly via qemu-user-binfmt or qemu-user.</p>  </dd> 
<dt><b>-B</b> | <b>--no-built-binaries</b></dt> 
<dd>Binaries from unbuilt source packages (see above) will not be built or ignored, and dependencies are satisfied with packages from the archive. Note that the source package still gets built if a test requires <b>build-needed</b>.  </dd> 
<dt><b>--override-control=</b><i>PATH</i></dt> 
<dd>Read the test metadata from <i>PATH</i> instead of <b>debian/tests/control</b>.  </dd> 
<dt><b>--test-name=</b><i>TEST</i></dt> 
<dd>Run only the given test name (from test control file). If this option is used more than once, all the named tests are run.  </dd> 
<dt><b>--skip-test=</b><i>TEST</i></dt> 
<dd>Skip the given test name (from test control file). If this option is used more than once, all the named tests are skipped.  </dd>
</dl> <h2>LOGGING OPTIONS</h2>
<p>If you don't specify any option, <b>autopkgtest</b> only writes its output/results to stderr.</p>

<dl> 
<dt><b>-o</b><i> dir</i><b> | --output-dir=</b><i>dir</i></dt> 
<dd>Specifies that test artifacts (stderr and stdout from the tests, the log file, built binary packages etc.) should be placed in the given directory. <i>dir</i> must not exist yet or be empty, otherwise <b>autopkgtest</b> will refuse to use it.  </dd> 
<dt><b>-l</b><i> logfile</i><b> | --log-file=</b><i>logfile</i></dt> 
<dd>Specifies that the trace log should be written to <i>logfile</i> instead of to <i>output-dir</i>.  </dd> 
<dt><b>--summary=</b><i>summary</i></dt> 
<dd>Specifies that a summary of the outcome should be written to <i>summary</i>. The events in the summary are written to the log in any case.  </dd> 
<dt><b>-q</b> | <b>--quiet</b></dt> 
<dd>Do not send a copy of <b>autopkgtest</b>'s trace logstream to stderr. This option does not affect the copy sent to <i>logfile</i> or <i>output-dir</i>. Note that without the trace logstream it can be very hard to diagnose problems.  </dd>
</dl> <h2>TEST BED SETUP OPTIONS</h2>
<dl> 
<dt><b>--setup-commands=</b><i>commands</i></dt> 
<dd>Run <i>commands</i> before running any test, but after adding and updating APT sources specified via <b>--add-apt-source</b>, <b>--add-apt-release</b>, or <b>--apt-pocket</b>. This can be used to do anything that isn't supported by an existing autopkgtest option. If <i>commands</i> is an existing file name, the commands are read from that; otherwise it is a string with the actual commands that gets run as-is. File names without directory will be searched in both the current directory and in <b>/usr/share/autopkgtest/setup-commands/</b> so you do not need to give the full path for setup scripts shipped with autopkgtest. <p>Normally, if the setup commands fail, autopkgtest will consider this a transient testbed error (exit code 16). However, if the setup commands exit with code 100, autopkgtest will consider this an &quot;erroneous package&quot; (exit code 12) instead, so this can be used to e. g. detect upgrade errors to a new version. Note that apt exits with exit code 100 in these cases.</p> <p>This option can be specified multiple times.</p> <p>If <b>--user</b> is given or the test bed provides a <b>suggested-normal-user</b> capability, the <b>$AUTOPKGTEST_NORMAL_USER</b> environment variable will be set to that user.</p> <p>If the setup commands affect anything in boot directories (like /boot or /lib/systemd/system) and the testbed supports rebooting, the testbed will be rebooted after the setup commands. This can be suppressed by creating a file <b>/run/autopkgtest_no_reboot.stamp</b>.</p> <p><b>Warning:</b> The way that autopkgtest uses this user means it will be completely trusted by root inside the testbed.</p>  </dd> 
<dt><b>--setup-commands-boot=</b><i>commands</i></dt> 
<dd>Run <i>commands</i> after the <b>--setup-commands</b>, and after every reboot. For example, these commands could be used to add files in a tmpfs. <p>These commands never cause the testbed to be rebooted (because that could lead to an infinite loop). Otherwise, they are just like the <b>--setup-commands</b>.</p> <p>This option can be specified multiple times.</p>  </dd> 
<dt><b>--add-apt-source='</b><i>deb|deb-src [ options ] MIRROR SUITE COMPONENT...</i><b>'</b></dt> 
 
<dt><b>--add-apt-source=ppa:</b><i>[USER</i><b>:</b><i>TOKEN</i><b>@</b><i>]OWNER</i><b>/</b><i>PPA[</i><b>:</b><i>FINGERPRINT]</i></dt> 
 
<dt><b>--add-apt-source=</b><i>FILENAME</i></dt> 
<dd> <p>Add the given apt source to the APT sources.list. Specifying this option triggers an <b>apt-get update</b>. Multiple sources can be specified at once by separating them with a newline, but specifying this option multiple times is to be preferred instead.</p> <p>When the <b>ppa:</b> syntax is used, both binary (&quot;deb&quot;) and source (&quot;deb-src&quot;) entries are added. Also, when <i>USER</i> and <i>TOKEN</i> are specified, then the PPA in assumed to be private and <i>FINGERPRINT</i> becomes a mandatory field. Note that autopkgtest can leak <i>TOKEN</i> in many ways, notably when running in debug mode. If credentials are private then autopkgtest should be run on a trusted platform.</p> <p>When the <b>FILENAME</b> syntax is used, the contents of the specified file are configured as sources on the testbed. <i>FILENAME</i> should end with <i>.list</i> or <i>.sources</i>.</p>  </dd> 
<dt><b>--add-apt-release=</b><i>RELEASE</i></dt> 
<dd>Add the given <i>RELEASE</i> to the APT sources.list. Mirrors, components and options are taken from the suite found to provide <b>base-files</b> before APT sources are extended by autopkgtest. All &quot;deb&quot; sources.list entries for this release will used as a template for adding <i>RELEASE</i>. Both binary (&quot;deb&quot;) and source (&quot;deb-src&quot;) entries are added. Specifying this option triggers an <b>apt-get update</b>. This option can be specified multiple times. <p>Note that autopkgtest ignores the &quot;NotAutomatic: yes&quot; setting that added releases may declare, e.g. Debian &quot;experimental&quot;, the Debian &quot;backports&quot; pocket, or the Ubuntu &quot;proposed&quot; pocket since 24.04 LTS (Noble Numbat).</p>  </dd> 
<dt><b>--apt-pocket=</b><i>POCKET[</i><b>=</b><i>PACKAGELIST]</i></dt> 
<dd>Add the given <i>POCKET</i> to the APT sources.list. The pocket &quot;base&quot; release assumed to be the suite found providing <b>base-files</b> before APT sources are extended by autopkgtest. Specifying this option triggers an <b>apt-get update</b>. <p>Specifying <i>PACKAGELIST</i> allows one to pull only specific packages from the pocket. It is equivalent to <b>--pin-packages=</b><i>BASE-POCKET</i><b>=</b><i>PACKAGELIST</i>, where <i>BASE</i> is the pocket base release as defined above. Refer to <b>--pin-packages</b> for more information on the <i>PACKAGELIST</i> syntax.</p>  </dd> 
<dt><b>--pin-packages=</b><i>RELEASE</i><b>=</b><i>PACKAGE</i><b>[,</b><i>PACKAGE2</i><b>,...]</b></dt> 
<dd>Set up apt pinning to use only specified packages from <i>RELEASE.</i> This can be used for minimizing dependencies taken from <i>RELEASE</i> so that package updates in that release can be tested independently from each other for better isolation. If <i>PACKAGE</i> is specified as <b>src:</b><i>SRCPACKAGE</i>, pinning will cover all binary packages built by source package <i>SRCPACKAGE</i>. <p><b>Attention:</b> This does not currently resolve some situations where dependencies of the given packages can only be resolved in <i>RELEASE</i>. In this case the apt pinning will be removed and package installation will be retried with the entirety of <i>RELEASE</i>, unless <b>--no-apt-fallback</b> is specified.</p>  </dd> 
<dt><b>--no-apt-fallback</b></dt> 
<dd>Disable the apt-get fallback which is used with <b>--pin-packages</b> or <b>--apt-pocket</b> in case installation of dependencies fails due to strict pinning.   </dd> 
<dt><b>--apt-upgrade</b> | <b>-U</b></dt> 
<dd>Run <b>apt-get update</b>, <b>upgrade</b>, <b>autopurge</b> in the testbed before running the tests. Any <b>--add-apt-source</b> or <b>--apt-pocket</b> options take effect first, so this will upgrade packages from those sources if appropriate.  </dd> 
<dt><b>--apt-default-release=</b><i>SUITE</i></dt> 
<dd>Select the release that should provide the test dependencies that are not explicitly pinned via <b>--apt-pocket</b> or <b>--pin-packages</b>. Specifying this option is normally not necessary: suitable pinning it configured automatically. This option is equivalent to setting <b>APT::Default-Release</b>.  </dd> 
<dt><b>--copy=</b><i>HOSTPATH:TESTBEDPATH</i></dt> 
<dd>Copy file or directory from host into testbed after opening. This happens before <b>--setup-commands</b> thus you can use these files in the setup commands.  </dd> 
<dt><b>--env=</b><i>VAR=value</i></dt> 
<dd>Set arbitrary environment variable in the build and test. Can be specified multiple times.  </dd> 
<dt><b>--ignore-restrictions=</b><i>RESTRICTION</i><b>,</b><i>RESTRICTION...</i></dt> 
<dd>If a test would normally be skipped because it has <b>Restrictions: </b><i>RESTRICTION,</i> run it anyway. Can be specified multiple times. <p>For example, you might ignore the restriction <b>isolation-machine</b> when using the <b>null</b> virtualization server if you know that <b>autopkgtest</b> itself is running on an expendable virtual machine. These options also work for unknown restrictions, so they can be used when experimenting with new restrictions.</p>  </dd>
</dl> <h2>USER/PRIVILEGE HANDLING OPTIONS</h2>
<dl> 
<dt><b>-u</b><i> user</i><b> | --user=</b><i>user</i></dt> 
<dd>Run builds and tests as <i>user</i> on the testbed. This needs root on the testbed; if root on the testbed is not available then builds and tests run as whatever user is provided.  </dd> 
<dt><b>--gain-root=</b><i>gain-root</i></dt> 
<dd>Prefixes <b>debian/rules binary</b> with gain-root<b>.</b> The default is not to use anything, except that if <b>--user</b> is supplied or root on the testbed is not available the default is <b>fakeroot</b>.  </dd> 
<dt><b>--insecure</b></dt> 
<dd>Relaxes file permissions etc., to try to make things not fail with permission errors. <p>Passing this option might allow tests to corrupt the testbed (if it doesn't support resetting), or to escape from it, or for untrusted processes on the host or the testbed to take over the account running autopkgtest.</p> <p>It is safe to pass --insecure on a dedicated throwaway host.</p> <p>This partially restores the behaviour of autopkgtest 5.47 and earlier, which had several world-writable directories.</p> </dd>
</dl> <h2>DEBUGGING OPTIONS</h2>
<dl> 
<dt><b>--debug</b>|<b>-d</b></dt> 
<dd>Include additional debugging information in the trace log. Each additional <b>-d</b> increases the debugging level; the current maximum is <b>-ddd</b>. If you like to see what's going on, -d<b> or</b> <b></b>-dd<b> is recommended.</b>  </dd> 
<dt><b>--shell-fail</b>|<b>-s</b></dt> 
<dd>Run an interactive shell in the testbed after a failed build, test, or dependency installation.  </dd> 
<dt><b>--shell</b></dt> 
<dd>Run an interactive shell in the testbed after every test.  </dd>
</dl> <h2>TIMEOUT OPTIONS</h2>
<dl> 
<dt><b>--timeout</b>=<b><i>seconds</i></b></dt> 
<dd>Define the global timeout, limiting the time allowed to perform the build (if one is required) and run the tests. If the global timeout is reached during the build, the run will be aborted in the same way as if the build had failed. If the global timeout is exceeded while running a test, the test is aborted and any remaining tests are skipped. (default: 0s, meaning a global timeout is not in effect). The value must be specified as an integer number of seconds.  </dd> 
<dt><b>--timeout-</b><i>which</i><b>=</b><i>seconds</i></dt> 
<dd>Use a different timeout for operations on or with the testbed. There are five timeouts affected by five values of <i>which</i>: <b>short</b>: supposedly short operations like setting up the testbed's apt and checking the state (default: 100s); <b>install</b>: installation of packages including dependencies (default: 3,000s); <b>test</b>: test runs (default: 10,000s); <b>copy</b>: copy files/directories between host and testbed (default: 300s); and <b>build</b>: builds (default: 100,000s). The value must be specified as an integer number of seconds.  </dd> 
<dt><b>--timeout-factor</b>=<i>double</i></dt> 
<dd>Multiply all of the default timeouts by the specified factor (see <b>--timeout-</b><i>which</i> above). Only the defaults are affected; explicit timeout settings are used exactly as specified.  </dd>
</dl> <h2>LOCALE OPTIONS</h2>
<dl> 
<dt><b>--set-lang=</b><i>langval</i></dt> 
<dd>When running commands on the testbed, sets the <b>LANG</b> environment variable to <i>langval</i>. The default in <b>autopkgtest</b> is to set it to <b>C.UTF-8</b>.  </dd>
</dl> <h2>OTHER OPTIONS</h2>
<dl> 
<dt><b>--no-auto-control</b></dt> 
<dd>Disable automatic test generation with autodep8, even if it is installed. In that case, packages without tests will exit with code 8 (&quot;No tests in this package&quot;) just like without autodep8.   </dd> 
<dt><b>--build-parallel=</b><i>N</i></dt> 
<dd>Set <i>parallel=N</i> DEB_BUILD_OPTION for building packages. By default this is the number of available processors. This is mostly useful in containers where you can restrict the available RAM, but not restrict the number of CPUs.  </dd> 
<dt><b>--needs-internet=</b><i>run</i><b>|</b><i>try</i><b>|</b><i>skip</i></dt> 
<dd>Define how to handle the needs-internet restriction. With &quot;try&quot; tests with needs-internet restrictions will be run, but if they fail they will be treated as flaky tests. With &quot;skip&quot; these tests will skipped immediately and will not be run. With &quot;run&quot; the restriction is basically ignored, this is the default.  </dd> 
<dt><b>-V</b>|<b>--validate</b></dt> 
<dd>Validate the test control file and exit without running any tests.  </dd> 
<dt><b>-h</b>|<b>--help</b></dt> 
<dd>Show command line help and exit.   </dd>
</dl> <h2>VIRTUALIZATION SERVER</h2>
<dl> 
<dt><b>--</b> <i>virt-server virt-server-arg</i>...</dt> 
<dd>Specifies the virtualisation regime server, as a command and arguments to invoke. <p>In the autopkgtest invocation, all the arguments and options after <b>--</b> are passed to the virtualisation server.</p>  </dd>
</dl>
<p>The autopkgtest package provides several virtualisation servers, named <b>autopkgtest-virt-*</b> (e.g. <b>autopkgtest-virt-qemu</b>, <b>autopkgtest-virt-unshare</b>, ...), each coming with its own manpage. When one if these virtualisation servers is to be used, the <b>autopkgtest-virt-</b> prefix in the command can be omitted.</p>
<p>The virtualisation server choice depends on several factors, such as the desired level of isolation of the testbed and the user's preference towards specific tools. If unsure, the <b>qemu</b> virt server offers VM isolation (thus allowing tests with the isolation-machine restriction) and only relies on QEMU being available. See autopkgtest-virt-qemu(1) for more information.</p>
 <h2>OUTPUT FORMAT</h2>
<p>During a normal test run, one line is printed for each test. This consists of a short string identifying the test, some horizontal whitespace, and one of <b>PASS</b>, <b>PASS</b> <i>details</i>, <b>FAIL</b> <i>reason</i>, <b>SKIP</b> <i>reason</i>, or <b>FLAKY</b> <i>reason</i> where the pass/fail indication is separated by any reason or details by some horizontal whitespace.</p>
<p>The string to identify the test consists of a short alphanumeric string invented by <b>autopkgtest</b> to distinguish different command-line arguments, the <i>argid</i>, followed by a hyphen and the test name.</p>
<p><b>SKIP</b> indicates that a test was not run, or that the test code was started but detected that the test could not complete, for instance because a required resource was not available.</p>
<p><b>FLAKY</b> indicates that a test would ordinarily have failed, but because this particular test is known to be unreliable, the failure was ignored.</p>
<p>Sometimes a <b>SKIP</b> will be reported when the name of the test is not known or not applicable: for example, when there are no tests in the package, or a there is a test stanza which contains features not understood by this version of <b>autopkgtest</b>. In this case <b>*</b> will appear where the name of the test should be.</p>
<p>If <b>autopkgtest</b> detects that erroneous package(s) are involved, it will print the two lines <b>blame: </b><i>blamed-thing</i><b>...</b> and <b>badpkg: </b><i>message</i>. Here each whitespace-separated <i>blamed-thing</i> is one of <b>arg:</b><i>argument</i> (representing a pathname found in a command line argument), <b>dsc:</b><i>package</i> (a source package name), <b>deb:</b><i>package</i> (a binary package name) or possibly other strings to be determined. This indicates which arguments and/or packages might have contributed to the problem; the ones which were processed most recently and which are therefore most likely to be the cause of a problem are listed last.</p>
<p>Other possible errors are: <b>erroneous package: </b><i>message</i>, <b>testbed failure: </b><i>message</i>, or <b>quitting: </b><i>message</i>.</p>
 <h2>CONFIGURATION FILES</h2>
<p>If you use lots of options or nontrivial virt server arguments, you can put any part of the command line into a text file, with one line per option. E. g. you can create a file <i>sid.cfg</i> with contents like</p>
 <pre>-s
--output-dir=/tmp/testout
--apt-upgrade
--
qemu
/path/to/sid.img
</pre> <p>and then run</p>
 <pre>autopkgtest foo_1_amd64.changes @sid.cfg
</pre> <p>The contents of the configuration file will be expanded in-place as if you would have given its contents on the command line. Please ensure that you <b>don't place spaces</b> between short options and their values, they would become a part of the argument value.</p>

 <h2>EXIT STATUS</h2>
<p>0	all tests passed <br/> 2	at least one test was skipped (or at least one flaky test failed) <br/> 4	at least one test failed <br/> 6	at least one test failed and at least one test skipped <br/> 8	no tests in this package, or all non-superficial tests were skipped <br/> 12	erroneous package <br/> 14	erroneous package and at least one test skipped <br/> 16	failure to open, close, or communicate with testbed <br/> 20	other unexpected failures including bad usage</p>
 <h2>SEE ALSO</h2>
<p><b>/usr/share/doc/autopkgtest/README.running-tests.rst.gz</b> <br/> <b>/usr/share/doc/autopkgtest/README.package-tests.rst.gz</b></p>
 <h2>AUTHORS AND COPYRIGHT</h2>
<p>This manpage is part of autopkgtest, a tool for testing Debian binary packages. autopkgtest is Copyright (C) 2006-2014 Canonical Ltd.</p>
<p>See <b>/usr/share/doc/autopkgtest/CREDITS</b> for the list of contributors and full copying conditions.</p>

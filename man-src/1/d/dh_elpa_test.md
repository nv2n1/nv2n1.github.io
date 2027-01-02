---
title: "dh_elpa_test(1)"
name: "dh_elpa_test"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_elpa_test/"
description: "dh_elpa_test – run ELPA package testsuites"
---

<p>dh_elpa_test – run ELPA package testsuites</p> <h2>SYNOPSIS</h2>
<pre><code>dh_elpa_test [debhelper options] [--autopkgtest] [pkg-file]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_elpa_test</b> is a debhelper program that is responsible for running the testsuites of ELPA packages, when those test suites use ERT or <b>buttercup</b>(1). <b><a href="/docs/linux/man/1-dh_auto_test/">dh_auto_test</a></b>(1) is rarely suitable.</p>
<p>Testing with <b>buttercup</b>(1) will be activated if the package build-depends on elpa-buttercup. Testing with ERT will be activated if ERT test files can be found. Neither kind of test will be activated unless the debhelper compat level is 10 or higher.</p>
<p><b>dh_elpa_test</b> overrides <b><a href="/docs/linux/man/1-dh_auto_test/">dh_auto_test</a></b>(1). If you need to switch back to use <b><a href="/docs/linux/man/1-dh_auto_test/">dh_auto_test</a></b>(1), use the <b>disable</b> configuration key, below.</p> <h2>FILES</h2>
<dl> 
<dt>debian/elpa-test</dt> 
<dd>Configuration for running the package's test suite. Each line is of the form <i>key</i> = <i>value</i>, with <i>key</i> drawn from the list of configuration options below. <p>Note that you should not surround values with double quotation marks. This is convenient for including lisp. Configuration values cannot cover more than one line. Lines preceded with a # are ignored as comments.</p> <p>This configuration file is optional; in many cases, <b>dh_elpa_test</b> can figure out how to run the test suite itself.</p> </dd>
</dl> <h2>CONFIGURATION KEYS</h2>
<dl> 
<dt><b>disable</b></dt> 
<dd>If this key is set to any value, <b>dh_elpa</b>(1) will not invoke <b>dh_elpa_test</b>.</dd> 
<dt><b>buttercup_load_path</b></dt> 
<dd>A comma-separated list of directories to add to the load-path when <b>buttercup</b>(1) invokes Emacs. Will be passed to <b>buttercup</b>(1) with its <b>-L</b> command line argument.</dd> 
<dt><b>buttercup_eval</b></dt> 
<dd>Emacs Lisp code to be run by buttercup's --eval option.</dd> 
<dt><b>buttercup_patterns</b></dt> 
<dd>A comma-separated list of Emacs regular expressions jointly matching all and only the files containing Buttercup tests that you wish to run. If this key is not defined, all tests that can be found will be run. Will be passed to <b>buttercup</b>(1) with its <b>-p</b> command line argument.</dd> 
<dt><b>ert_exclude</b></dt> 
<dd>A comma-separated list of file globs matching files containing ERT tests that should not be run. <p>The '*' character in globs in this configuration key does NOT match '/' directory separators.</p> </dd> 
<dt><b>ert_helper</b></dt> 
<dd>The name of a *.el file containing Emacs Lisp code that will run the ERT test suite. When this key is not defined, <b>dh_elpa_test</b> calls the function <b>(ert-run-tests-batch-and-exit)</b>. <p>Your helper code should ensure that Emacs exits nonzero if there were any test failures, or exits zero if the test suite passed.</p> <p>Note that this is not the way to load test helpers that do needed work but don't actually run the tests. For that, you can use something like</p> </dd>
</dl> 
<pre>    ert_eval = (load-file &quot;test-helper.el&quot;)
</pre> 
<dl> 
<dt><b>ert_eval</b></dt> 
<dd>Emacs Lisp code to be run prior to running ERT tests by the Emacs instance spawned by <b>dh_elpa_test</b> to run those tests.</dd> 
<dt><b>ert_load_path</b></dt> 
<dd>A comma-separated list of directories to add to the load-path when <b>dh_elpa_test</b> invokes Emacs to run ERT tests.</dd> 
<dt><b>ert_selectors</b></dt> 
<dd>A Lisp expression specifying a set of tests. This is the same as ERT test selectors and will be passed to ERT through command line. Note that this is disabled when <b>ert_eval</b> is specified, and you'll have to manually specify the selectors in the helper script.</dd> 
<dt><b>autopkgtest_keep</b></dt> 
<dd>A comma-separated list of file globs matching files that should not be moved out of the source tree before running DEP8 tests (see the <b>--autopkgtest</b> option below). <p>The '*' character in globs in this configuration key matches '/' directory separators.</p> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--autopkgtest</b></dt> 
<dd>Operate in autopkgtest mode. <b>dh_elpa_test</b> will rename non-test *.el files so that Emacs will not load them. This ensures that the test test the installed binary package rather than the unpacked source package. <p>To exclude files from this removal, specify them in the <b>autopkgtest_keep</b> configuration option (see above).</p> </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>Older versions of <b>dh_elpa_test</b> were configured using environment variables corresponding to some of the above configuration keys. For example, the <b>ert_eval</b> configuration key replaced environment variable <b>DH_ELPA_TEST_ERT_EVAL</b>. Their use is now deprecated. If the debian/elpa-test file exists, they will be ignored.</p> <h2>CONTROLLING INVOCATION</h2>
<p>The following recipes can be combined to enable an appropriate combination of build time and autopkgtest time tests.</p> <h3>DISABLING BUILD TIME TESTS</h3>
<p>To disable running tests at build time, you have two choices. You can override <b>dh_elpa_test</b> (not <b>dh_auto_test</b>), or you can use the <b>disable</b> key in <b>debian/elpa-test</b>. Note that the latter will also (mostly) disable autopkgtests (see below).</p> <h3>ENABLING AUTOPKGTESTS</h3>
<p>To enable running autopkgtests via <b>dh_elpa_test</b>, add &quot;Testsuite: autpkgtest-pkg-elpa&quot; to <b>debian/control</b>. With <b>disable</b> in <b>debian/elpa-test</b>, only <b>superficial</b> tests, namely installing the binary packages and byte-compiling any that use <b>dh_elpa</b>.</p> <h3>ENABLING DH_AUTO_TEST</h3>
<p>By default <b>dh_elpa_test</b> replaces <b>dh_auto_test</b>. You can re-enable <b>dh_auto_test</b> either with the <b>disable</b> key discussed above, or by overriding <b>dh_elpa_test</b> to call <b>dh_auto_test</b>.</p>

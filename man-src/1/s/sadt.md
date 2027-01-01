---
title: "sadt(1)"
name: "sadt"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sadt/"
description: "sadt – simple DEP-8 test runner"
---

<p>sadt – simple DEP-8 test runner</p> <h2>SYNOPSIS</h2>
<pre><code>sadt [options] [test-name...]</code></pre><h2>DESCRIPTION</h2>
<p><b>sadt</b> is a simple implementation of DEP-8 (“automatic as-installed package testing”) test runner.</p>
<p>It is your responsibility to satisfy tests' dependencies. <b>sadt</b> won't attempt to install any missing packages. If a test's dependencies cannot be satisfied by packages that are currently installed, the test will be skipped.</p>
<p><b>sadt</b> won't build the package even if a test declares the <b>build-needed</b> restriction. Instead, such a test will be skipped. However, you can build the package manually, and then tell <b>sadt</b> to assume that the package is already built using the <b>-b</b>/<b>--built-source-tree</b>.</p>
<p><b>sadt</b> doesn't implement any virtualisation arrangements, therefore it skips tests that declare the <b>breaks-testbed</b> restriction.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Make the output more verbose.</dd> 
<dt><b>-b</b>, <b>--built-source-tree</b></dt> 
<dd>Assume that the source tree is already built. This is equivalent to <b>--ignore-restriction=build-needed</b>.</dd> 
<dt><b>--run-autodep8</b>, <b>--no-run-autodep8</b></dt> 
<dd>Control whether to run <b>autodep8</b>(1) to determine the tests to run. By default, autodep8 will be run.</dd> 
<dt><b>--ignore-restriction</b>=<i>restriction</i></dt> 
<dd>Don't skip tests that declare the <i>restriction</i>.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show a help message and exit.</dd>
</dl> <h2>CONFORMING TO</h2>
<p>README.package-tests shipped by autopkgtest 2.7.2</p> <h2>SEE ALSO</h2>
<p><b>autopkgtest</b>(1)</p>

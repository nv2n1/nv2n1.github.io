---
title: "libinput-test-suite(1)"
name: "libinput-test-suite"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libinput-test-suite/"
description: "libinput-test-suite – run the libinput test suite"
---

<p>libinput-test-suite – run the libinput test suite</p> <h2>SYNOPSIS</h2>
<pre><code>libinput test-suite [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>libinput test-suite</b> command runs the libinput test suite. Its primary purpose is to verify distribution composes after package updates. Test suite failures usually indicate missing patches and/or incompatible lower system layers.</p>
<p><b>The test suite should not be run by users. Data loss is possible.</b></p>
<p>The test suite must be run as root. The test suite installs several files on the host system (see section <b>FILES</b>), runs system commands and creates virtual kernel devices via uinput. These devices will interfere with any active session and may cause data loss.</p>
<p>It is recommended that the test suite is run in a virtual machine and/or on a system not otherwise in use. A graphical environment is not required to run the test suite.</p>
 <h2>OPTIONS</h2>
<p>Note that the options may change in future releases of libinput. Test names, test device names and test group names may change at any time.</p>
<dl> 
<dt><b>--filter-test <i>&quot;testname&quot;</i><b></b></b></dt> 
<dd>A glob limiting the tests to run. Specifying a filter sets the <b>--jobs</b> default to 1.</dd> 
<dt><b>--filter-device <i>&quot;devicename&quot;</i><b></b></b></dt> 
<dd>A glob limiting the devices to run tests for. Specifying a filter sets the <b>--jobs</b> default to 1.</dd> 
<dt><b>--filter-group <i>&quot;groupname&quot;</i><b></b></b></dt> 
<dd>A glob limiting the tests to (arbitrarily named) groups. Specifying a filter sets the <b>--jobs</b> default to 1.</dd> 
<dt><b>--filter-deviceless</b></dt> 
<dd><b>FOR INTERNAL USE ONLY</b></dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print help</dd> 
<dt><b>-j, --jobs 8</b></dt> 
<dd>Number of parallel processes to run. Default: 8.</dd> 
<dt><b>--list</b></dt> 
<dd>List all test cases and the devices they are run for. Test names, test device names and test group names may change at any time.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Enable verbose output, including libinput debug messages.</dd>
</dl> <h2>FILES</h2>
<p>The following directories are modified:</p>

<dl> 
<dt><b>/usr/share/libinput</b></dt> 
<dd>Test device-specific quirks are installed in this directory with a custom prefix. Files in this directory are untouched but new files are installed and removed on exit. Existing files (e.g. from a previous aborted run) with the same name will be silently overwritten and removed.</dd> 
<dt><b>/run/udev/rules.d</b></dt> 
<dd>Test-specific udev rules are installed in this directory and removed on exit.</dd>
</dl> <h2>SYSTEM SETUP</h2>
<p>The <b><a href="/docs/linux/man/5-xorg-conf-d/">xorg.conf.d</a>(5)</b> snippet below ensures the X server ignores the test devices created by this test suite:</p>
 <pre><b>Section &quot;InputClass&quot;</b>
<b>        Identifier &quot;Ignore libinput test suite devices&quot;</b>
<b>        MatchProduct &quot;litest&quot;</b>
<b>        Option &quot;Ignore&quot; &quot;on&quot;</b>
<b>EndSection</b></pre> <p>No configuration is required for Wayland compositors. libinput's default mode will ignore test devices from this test suite.</p> <h2>BUGS</h2>
<p>Some tests are sensitive to timing. Where a system is under heavy load, a test may fail. Re-running the test with <b>--filter-test</b> can help verify whether a test case failure was a true failure.</p> <h2>LIBINPUT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-libinput/">libinput</a>(1)</b> suite</p>

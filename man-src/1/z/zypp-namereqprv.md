---
title: "zypp-NameReqPrv(1)"
name: "zypp-namereqprv"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zypp-namereqprv/"
description: "zypp-NameReqPrv – Investigate packages and dependencies in solver test-cases"
---

<p>zypp-NameReqPrv – Investigate packages and dependencies in solver test-cases</p> <h2>SYNOPSIS</h2>
<pre><code>zypp-NameReqPrv [--root DIR] [[OPTIONS] NAME...]...</code></pre><h2>DESCRIPTION</h2>
<p>Load all enabled repositories (without refresh) and search for occurrences of regular expression <i>NAME</i> in package names or dependencies. In case <i>DIR</i> denotes a directory containing a solver test-case, repositories and settings provided by the test-case are loaded instead.</p>
<p>A solver test-case is an abstract of repositories, packages, hardware and dependency resolution related settings which can be created by using zyppers <b>--debug-solver</b> option. Attached to a bug report the test-case helps investigating the reported behavior. Options and output of this command are tailored to this use-case and may change as needed.</p>
<p>Reported matches show the packages <i>internal id</i>, <i>name</i>, <i>version</i> and <i>architecture</i>, <i>priority</i> and name of the providing <i>repository</i>, <i>vendor</i>, <i>buildtime</i> and the locations matching <i>NAME</i>.</p>
 <pre>2431  zypper-1.9.16-22.2.x86_64  (99)@System  openSUSE  1400499579
                                              nam: zypper
40947  zypper-1.9.3-1.1.x86_64    (99)repo-oss (13.1)  openSUSE     1383049437
                                                       nam: zypper
56140  zypper-1.9.16-22.2.x86_64  (99)repo-oss-update (13.1)  openSUSE     1400499579
                                                              nam: zypper</pre> <h2>OPTIONS</h2>
<p><b>--root</b> <i>DIR</i></p>
<p>Load repos from the system located below <i>DIR</i>. If <i>DIR</i> denotes a solver test-case, the test-case is loaded.</p>
<p><b>--installed</b></p>
<p>Process installed packages only.</p>
<p><b>-i</b>/<b>-I</b></p>
<p>Turn on/off case insensitive search (default on)</p>
<p><b>-n</b>/<b>-N</b></p>
<p>Turn on/off looking for names (default on)</p>
<p><b>-p</b>/<b>-P</b></p>
<p>Turn on/off looking for provides (default off)</p>
<p><b>-r</b>/<b>-R</b></p>
<p>Turn on/off looking for requires (default off)</p>
<p><b>-c</b>/<b>-C</b></p>
<p>Turn on/off looking for conflicts (default off)</p>
<p><b>-o</b>/<b>-O</b></p>
<p>Turn on/off looking for obsoletes (default off)</p>
<p><b>-m</b>/<b>-M</b></p>
<p>Turn on/off looking for recommends (default off)</p>
<p><b>-s</b>/<b>-S</b></p>
<p>Turn on/off looking for supplements (default off)</p>
<p><b>-a</b></p>
<p>Short for <b>-n -p -r</b></p>
<p><b>-A</b></p>
<p>Short for <b>-n -P -R</b></p>
<p><b>-D</b> <i>PKG</i></p>
<p>Dump dependencies of package <i>PKG</i> (exact name).</p> <h2>AUTHORS</h2>
<p>Michael Andres <i></i> &lt;ma@suse.de&gt;</p> <h2>SEE ALSO</h2>
<p>zypper(8)</p>

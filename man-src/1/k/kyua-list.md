---
title: "kyua-list(1)"
name: "kyua-list"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kyua-list/"
description: "kyua list – Lists test cases and their metadata"
---

<p><code>kyua list</code> – Lists test cases and their metadata</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>kyua list</code></td> <td>[<code>--build-root</code> <var>path</var>] [<code>--kyuafile</code> <var>file</var>] [<code>--verbose</code>] <var>test_case1</var> [<var>.. test_caseN</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>kyua list</code> command scans all the test programs and test cases in a test suite (as defined by a kyuafile(5)) and prints a list of all their names, optionally accompanied by any metadata properties they have.</p>
<p>The optional arguments to <code>kyua list</code> are used to select which test programs or test cases to run. These are filters and are described below in Test filters.</p>
<p>This command must be run within a test suite or a test suite must be provided with the <code>--kyuafile</code> flag.</p>
<p>The following subcommand options are recognized:</p>
<dl> 
<dt><code>--build-root</code> <var>path</var></dt> 
<dd>Specifies the build root in which to find the test programs referenced by the Kyuafile, if different from the Kyuafile's directory. See Build directories below for more information.</dd> 
<dt><code>--kyuafile</code> <var>path</var>, <code>-k</code> <var>path</var></dt> 
<dd>Specifies the Kyuafile to process. Defaults to a Kyuafile file in the current directory.</dd> 
<dt><code>--verbose</code>, <code>-v</code></dt> 
<dd>Prints metadata properties for every test case.</dd>
</dl> <h3>Build directories</h3>
<p><i>Build directories</i> (or object directories, target directories, product directories, etc.) is the concept that allows a developer to keep the source tree clean from build products by asking the build system to place such build products under a separate subtree.</p>
<p>Most build systems today support build directories. For example, the GNU Automake/Autoconf build system exposes such concept when invoked as follows:</p> <pre>$ cd my-project-1.0
$ mkdir build
$ cd build
$ ../configure
$ make</pre> <p>Under such invocation, all the results of the build are left in the my-project-1.0/build/ subdirectory while maintaining the contents of my-project-1.0/ intact.</p>
<p>Because build directories are an integral part of most build systems, and because they are a tool that developers use frequently, <code>kyua list</code> supports build directories too. This manifests in the form of <code>kyua list</code> being able to run tests from build directories while reading the (often immutable) test suite definition from the source tree.</p>
<p>One important property of build directories is that they follow (or need to follow) the exact same layout as the source tree. For example, consider the following directory listings:</p> <pre>src/Kyuafile
src/bin/ls/
src/bin/ls/Kyuafile
src/bin/ls/ls.c
src/bin/ls/ls_test.c
src/sbin/su/
src/sbin/su/Kyuafile
src/sbin/su/su.c
src/sbin/su/su_test.c

obj/bin/ls/
obj/bin/ls/ls*
obj/bin/ls/ls_test*
obj/sbin/su/
obj/sbin/su/su*
obj/sbin/su/su_test*</pre> <p>Note how the directory layout within src/ matches that of obj/. The src/ directory contains only source files and the definition of the test suite (the Kyuafiles), while the obj/ directory contains only the binaries generated during a build.</p>
<p>All commands that deal with the workspace support the <code>--build-root</code> <var>path</var> option. When this option is provided, the directory specified by the option is considered to be the root of the build directory. For example, considering our previous fake tree layout, we could invoke <code>kyua list</code> as any of the following:</p> <pre>$ kyua list --kyuafile=src/Kyuafile --build-root=obj
$ cd src &amp;&amp; kyua list --build-root=../obj</pre> <h3>Test filters</h3>
<p>A <i>test filter</i> is a string that is used to match test cases or test programs in a test suite. Filters have the following form:</p> <pre>test_program_name[:test_case_name]</pre> <p>Where ‘test_program_name’ is the name of a test program or a subdirectory in the test suite, and ‘test_case_name’ is the name of a test case.</p> <h2>EXIT STATUS</h2>
<p>The <code>kyua list</code> command returns 0 on success or 1 if any of the given test case filters does not match any test case.</p>
<p>Additional exit codes may be returned as described in kyua(1).</p> <h2>SEE ALSO</h2>
<p>kyua(1), kyuafile(5)</p>

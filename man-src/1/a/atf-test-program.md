---
title: "atf-test-program(1)"
name: "atf-test-program"
section: "1"
letter: "a"
url: "/docs/linux/man/1-atf-test-program/"
description: "atf-test-program – common interface to ATF test programs"
---

<p><code>atf-test-program</code> – common interface to ATF test programs</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>atf-test-program</code></td> <td>[<code>-r</code> <var>resfile</var>] [<code>-s</code> <var>srcdir</var>] [<code>-v</code> <var>var1=value1</var> [.. <code>-v</code> <var>varN=valueN</var>]] <var>test_case</var></td> </tr>
</table><table> <tr> <td><code>atf-test-program</code></td> <td><code>-l</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Test programs written using the ATF libraries all share a common user interface, which is what this manual page describes. <i>NOTE: There is no binary known as</i> <code>atf-test-program</code>; <i>what is described in this manual page is the command-line interface</i> <i>exposed by the atf-c, atf-c++ and atf-sh bindings</i>.</p>
<p>In the first synopsis form, the test program will execute the provided test case and print its results to the standard output, unless otherwise stated by the <code>-r</code> flag. Optionally, the test case name can be suffixed by ‘:cleanup’, in which case the cleanup routine of the test case will be executed instead of the test case body; see <a href="/docs/linux/man/4-atf-test-case/">atf-test-case</a>(4). Note that the test case is <i>executed without isolation</i>, so it can and probably will create and modify files in the current directory. To execute test cases in a controller manner, you need a runtime engine that understands the ATF interface. The recommended runtime engine is kyua(1). You should only execute test cases by hand for debugging purposes.</p>
<p>In the second synopsis form, the test program will list all available test cases alongside their meta-data properties in a format that is machine parseable. This list is processed by kyua(1) to know how to execute the test cases of a given test program.</p>
<p>The following options are available:</p>
<dl> 
<dt><code>-l</code></dt> 
<dd>Lists available test cases alongside a brief description for each of them.</dd> 
<dt><code>-r</code> <var>resfile</var></dt> 
<dd>Specifies the file that will receive the test case result. If not specified, the test case prints its results to stdout. If the result of a test case needs to be parsed by another program, you must use this option to redirect the result to a file and then read the resulting file from the other program. Note: <i>do not try to process the stdout of the test case</i> because your program may break in the future.</dd> 
<dt><code>-s</code> <var>srcdir</var></dt> 
<dd>The path to the directory where the test program is located. This is needed in all cases, except when the test program is being executed from the current directory. The test program will use this path to locate any helper data files or utilities.</dd> 
<dt><code>-v</code> <var>var=value</var></dt> 
<dd>Sets the configuration variable <var>var</var> to the value <var>value</var>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>kyua(1)</p>

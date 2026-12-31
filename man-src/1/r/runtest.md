---

title: "runtest(1)"
name: "runtest"
section: "1"
letter: "r"
url: "/docs/linux/man/1-runtest/"
description: "runtest – DejaGnu test driver"
---

<p>runtest – DejaGnu test driver</p> <h2>SYNOPSIS</h2>
<pre><code>runtest [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p><i>DejaGnu</i> is a framework for testing programs using Expect. <b>runtest</b> is the driver program for <i>DejaGnu.</i> It controls what tests to run and how to run them.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--all, -a</b></dt> 
<dd>Output all test results. By default, only unexpected results are displayed.</dd> 
<dt><b>--build</b><i> TRIPLET</i></dt> 
<dd>The configuration TRIPLET for the build system.</dd> 
<dt><b>--debug</b></dt> 
<dd>Turn on <b>Expect</b> internal debugging output. The output is logged to a file called <b>dbg.log</b>.</dd> 
<dt><b>--directory</b><i> DIRECTORY</i></dt> 
<dd>Run only tests in the specified DIRECTORY.</dd> 
<dt><b>--global_init</b><i> NAME</i></dt> 
<dd>The NAME to use for the global init file in libdir. The default is <b>site.exp</b> if this option is not given.</dd> 
<dt><b>--help</b></dt> 
<dd>Prints a usage message and then exits.</dd> 
<dt><b>--host</b><i> TRIPLET</i></dt> 
<dd>The configuration TRIPLET for the host system.</dd> 
<dt><b>--host_board</b><i> NAME</i></dt> 
<dd>The host board definition to use.</dd> 
<dt><b>--ignore</b><i> test1.exp test2.exp ...</i></dt> 
<dd>Do not run the specified tests.</dd> 
<dt><b>--local_init</b><i> NAME</i></dt> 
<dd>The NAME to use for the testsuite local init file in both the current directory and objdir. The default is <b>site.exp</b> if this option is not given.</dd> 
<dt><b>--log_dialog</b></dt> 
<dd>Emit Expect output to standard output.</dd> 
<dt><b>--mail</b><i> ´name1 name2 ...´</i></dt> 
<dd>Electronic mail addresses to receive test results.</dd> 
<dt><b>--objdir</b><i> PATH</i></dt> 
<dd><i>PATH</i> is a directory containing compiled test code.</dd> 
<dt><b>--outdir</b><i> DIRECTORY</i></dt> 
<dd>The name of a DIRECTORY for test log output.</dd> 
<dt><b>--reboot</b></dt> 
<dd>Reboot the target board when <b>runtest</b> initializes (if supported).</dd> 
<dt><b>--srcdir</b><i> PATH</i></dt> 
<dd><i>PATH</i> is a directory containing test directories.</dd> 
<dt><b>--strace</b><i> N</i></dt> 
<dd>Turns on <b>Expect</b> internal tracing to <i>N</i> levels deep. The output is logged to a file called <b>dbg.log</b>.</dd> 
<dt><b>--target</b><i> TRIPLET</i></dt> 
<dd>The configuration TRIPLET for the target.</dd> 
<dt><b>--target_board</b><i> NAME</i></dt> 
<dd>A list of target board NAMEs to run tests on.</dd> 
<dt><b>--tool</b><i> TOOLNAME</i></dt> 
<dd>Specify the tool to be tested. <i>TOOLNAME</i> controls the test suite applied, and the associated initialization module.</dd> 
<dt><b>--tool_exec</b><i> PATH</i></dt> 
<dd>Specify the PATH to the executable to test.</dd> 
<dt><b>--tool_opts</b><i> OPTIONS</i></dt> 
<dd>Additional OPTIONS to pass to the tool.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Turns on more debugging output from test cases and DejaGnu utility code. Use more than once to increase output further.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Prints out the versions of DejaGnu, Expect and Tcl.</dd> 
<dt><b>-x, --xml</b></dt> 
<dd>Generate XML output. The output file is named after the tool with an .xml extension.</dd> 
<dt><b>-D[number]</b></dt> 
<dd>Activate the Tcl debugger. <b>number</b> can be either 1 or 0. If it is 1, then the Expect shell will break when it starts to run. The interrupt key will cause DejaGnu to drop to the debugger prompt. If it is 0, DejaGnu starts as usual, but Control-C drops to the debugger prompt.</dd> 
<dt>Any file name on the command line is assumed to be a subset of the</dt> 
<dd>test names to run. Usually these are the names of the test scripts (eg. foo.exp).</dd>
</dl>
<p>Makefile-style variables are used to specify tool names and their flags; these and other configuration dependent values are saved in the file <b>site.exp</b>, created during configuration.</p> <h3>Exit status:</h3>
<dl> 
<dt>0</dt> 
<dd>if all tests passed including expected failures and unsupported tests,</dd> 
<dt>1</dt> 
<dd>if any test failed, passed unexpectedly, or was unresolved,</dd> 
<dt>2</dt> 
<dd>if Expect encountered any error in the test scripts.</dd>
</dl> <h2>AUTHOR</h2>
<p>Rob Savoye (rob@welcomehome.org)</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-dejagnu@gnu.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005-2016, 2018, 2020 Free Software Foundation, Inc.</p>
<p>This is free software. You may redistribute copies of it under the terms of the GNU General Public License &lt;http://www.gnu.org/licenses/gpl.html&gt;. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>DejaGnu</b> is maintained as a Texinfo manual. If the <b>info</b> program is properly installed at your site, the command</p>
<dl> 
 
<dd><b>info dejagnu</b></dd>
</dl>
<p>should give you access to the complete manual.</p>

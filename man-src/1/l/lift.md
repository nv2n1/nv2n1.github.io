---
title: "lift(1)"
name: "lift"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lift/"
description: "lift – Run a Lift test suite"
---

<p>lift – Run a Lift test suite</p> <h2>SYNOPSIS</h2>
<pre><code>lift [OPTION]... [TEST]...</code></pre><h2>DESCRIPTION</h2>
<p>The lift command runs all or parts of a Lift test suite. By default, with no option, <i>lift</i> run all test it discovers in the current directory and its sub-directories.</p>
<p>Lift stands for Lift Integration-Functional Testing.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Show an help message and exit.</dd> 
<dt><b><b>-V</b>, <b>--version</b></b></dt> 
<dd>Show the lift version.</dd> 
<dt><b><b>-q</b>, <b>--quiet</b></b></dt> 
<dd>Do not print the output of tests as they run.</dd> 
<dt><b><b>-d</b>, <b>--detailed-summary</b></b></dt> 
<dd>Print the output of failed tests in the final summary.</dd> 
<dt><b><b>-n</b>, <b>--no-color</b></b></dt> 
<dd>Disable colored output. Maybe useful, for example if colors interfere with your term.</dd> 
<dt><b><b>--regex</b></b></dt> 
<dd>Process <i>TEST</i> strings as standard Python regex. See below for more information.</dd> 
<dt><b><b>--no-upper-inheritance</b></b></dt> 
<dd>Do not load remotes/environment from upper level <i>lift.yaml</i> files. By default, lift will look for <i>lift.yaml</i> files in upper level folders in order to find settings to inherit for the current test file. This option disable this behaviour and consider the current test directory as a top level one.</dd> 
<dt><b><b>--put-remotes-in-environment</b></b></dt> 
<dd>All defined remotes will be passed as environment variables to tests. Variables will be in the following form: <i>LIFT_REMOTE_remotename=login:password@host</i>. Note that the password (along with the &quot;:&quot; separator) will not be there if it was not defined in the first place. <b>SECURITY WARNING</b>: Do not use this option if some of your binary tests can not be trusted to keep these credentials for themselves.</dd> 
<dt><b><b>-f</b> <i>FOLDER</i>, <b>--folder</b> <i>FOLDER</i></b></dt> 
<dd>Specify the root folder in which tests will be looked for. By default, use the current working directory.</dd> 
<dt><b><b>-r</b> <i>REMOTE</i>, <b>--remote</b> <i>REMOTE</i></b></dt> 
<dd>Define a remote. The value should be in the following form: <i>REMOTENAME=USERNAME:PASSWORD@HOST</i>. Note that the PASSWORD field (along with the &quot;:&quot; separator) is optional if SSH keys are properly set. This option can be used multiple times to define multiple remotes. Remotes defined via this option supersede those defined via lift.yaml files.</dd> 
<dt><b><b>--with-xunit</b></b></dt> 
<dd>Provide test results in the standard XUnit XML format.</dd> 
<dt><b><b>--xunit-file</b> <i>XUNIT_FILE</i></b></dt> 
<dd>Specify the path of the XML file to store the XUnit report in. The default is <i>lift.xml</i> in the current working directory.</dd>
</dl><h2>RUN SPECIFIC TESTS</h2>
<p>You can select specific tests to run directly on the command line. You can use the test string format as found in the normal lift output, ie. &quot;FOLDER/TEST_NAME&quot;.</p>
<p>If you set the &quot;--regex&quot; option, expressions will be matched as standard Python regex. For example, &quot;.*foo&quot; will match all tests containing the word &quot;foo&quot;.</p>
<p>See &lt;http://docs.python.org/library/re.html&gt; for more information on the Python regex syntax.</p> <h2>SEE ALSO</h2>
<p>For the test suite definition, see <b>lift.yaml</b> (1)</p> <h2>AUTHOR</h2>
<p>Written an maintained by Nicolas Delvaux &lt;contact@nicolas-delvaux.org&gt;</p> <h2>COPYRIGHT</h2>
<p>GPL2+</p>

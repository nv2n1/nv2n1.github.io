---
title: "kyua(1)"
name: "kyua"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kyua/"
description: "kyua – Testing framework for infrastructure software"
---

<p><code>kyua</code> – Testing framework for infrastructure software</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>kyua</code></td> <td>[<code>--config</code> <var>file</var>] [<code>--logfile</code> <var>file</var>] [<code>--loglevel</code> <var>level</var>] [<code>--variable</code> <var>name=value</var>] <var>command</var> [<var>command_options</var>] [<var>command_arguments</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><i>If you are here looking for details on how to run the test suite in</i> /usr/tests (<i>or</i> /usr/tests), <i>please start by reading the</i> tests(7) <i>manual page that should be supplied by your system</i>.</p>
<p>Kyua is a testing framework for infrastructure software, originally designed to equip BSD-based operating systems with a test suite. This means that Kyua is lightweight and simple, and that Kyua integrates well with various build systems and continuous integration frameworks.</p>
<p>Kyua features an expressive test suite definition language, a safe runtime engine for test suites and a powerful report generation engine.</p>
<p>Kyua is for both developers and users, from the developer applying a simple fix to a library to the system administrator deploying a new release on a production machine.</p>
<p>Kyua is able to execute test programs written with a plethora of testing libraries and languages. The test program library of choice is ATF, which <code>kyua</code>'s design originated from. However, framework-less test programs and TAP-compliant test programs can also be executed through <code>kyua</code></p> <h3>Overview</h3>
<p>As can be observed in the synopsis, the interface of <code>kyua</code> implements a common subcommand-based interface. The arguments to the tool specify, in this order: a set of common options that all the commands accept, a required <var>command</var> name that specifies what <code>kyua</code> should do, and a set of possibly-optional <var>command_options</var> and <var>command_arguments</var> that are specific to the chosen command.</p>
<p>The following options are recognized by all the commands. Keep in mind that these must always be specified before the command name.</p>
<dl> 
<dt><code>--config</code> <var>path</var>, <code>-c</code> <var>path</var></dt> 
<dd>Specifies the configuration file to process, which must be in the format described in kyua.conf(5). The special value ‘none’ explicitly disables the loading of any configuration file. <p>Defaults to ~/.kyua/kyua.conf if it exists, otherwise to /etc/kyua/kyua.conf if it exists, or else to ‘none’.</p> </dd> 
<dt><code>--logfile</code> <var>path</var></dt> 
<dd>Specifies the location of the file to which <code>kyua</code> will log run time events useful for postmortem debugging. <p>The default depends on different environment variables as described in Logging, but typically the file will be stored within the user's home directory.</p> </dd> 
<dt><code>--loglevel</code> <var>level</var></dt> 
<dd>Specifies the maximum logging level to record in the log file. See Logging for more details. <p>The default is ‘info’.</p> </dd> 
<dt><code>--variable</code> <var>name=value</var>, <code>-v</code> <var>name=value</var></dt> 
<dd>Sets the <var>name</var> configuration variable to <var>value</var>. The values set through this option have preference over the values set in the configuration file. <p>The specified variable can either be a builtin variable or a test-suite specific variable. See kyua.conf(5) for more details.</p> </dd>
</dl>
<p>The following commands are generic and do not have any relation to the execution of tests or the inspection of their results:</p> <dl> 
<dt><var>about</var></dt> 
<dd>Shows general program information. See kyua-about(1).</dd> 
<dt><var>config</var></dt> 
<dd>Inspects the values of the configuration variables. See kyua-config(1).</dd> 
<dt><var>db-exec</var></dt> 
<dd>Executes an arbitrary SQL statement on a results file and prints the resulting table. See kyua-db-exec(1).</dd> 
<dt><var>help</var></dt> 
<dd>Shows usage information. See kyua-help(1).</dd>
</dl> <p>The following commands are used to generate reports based on the data previously recorded in a results file:</p> <dl> 
<dt><var>report</var></dt> 
<dd>Generates a plaintext report. Combined with its <code>--verbose</code> flag and the ability to only display specific test cases, this command can also be used to debug test failures post-facto on the console. See kyua-report(1).</dd> 
<dt><var>report-html</var></dt> 
<dd>Generates an HTML report. See kyua-report-html(1).</dd> 
<dt><var>report-junit</var></dt> 
<dd>Generates a JUnit report. See kyua-report-junit(1).</dd>
</dl> <p>The following commands are used to interact with a test suite:</p> <dl> 
<dt><var>debug</var></dt> 
<dd>Executes a single test case in a controlled environment for debugging purposes. See kyua-debug(1).</dd> 
<dt><var>list</var></dt> 
<dd>Lists test cases defined in a test suite by a kyuafile(5) and, optionally, displays their metadata. See kyua-list(1).</dd> 
<dt><var>test</var></dt> 
<dd>Runs tests defined in a test suite by a kyuafile(5). See kyua-test(1).</dd>
</dl> <h3>Logging</h3>
<p><code>kyua</code> has a logging facility that collects all kinds of events at run time. These events are always logged to a file so that the log is available when it is most needed: right after a non-reproducible problem happens. The only way to disable logging is by sending the log to /dev/null.</p>
<p>The location of the log file can be manually specified with the <code>--logfile</code> option, which applies to all commands. If no file is explicitly specified, the location of the log files is chosen in this order:</p>
<ol> <li>${HOME}/.kyua/logs/ if <var>HOME</var> is defined.</li> <li>${TMPDIR}/ if <var>TMPDIR</var> is defined.</li> <li>/tmp/.</li>
</ol>
<p>And the default naming scheme of the log files is: ‘&lt;progname&gt;.&lt;timestamp&gt;.log’.</p>
<p>The messages stored in the log file have a level (or severity) attached to them. These are:</p> <dl> 
<dt>error</dt> 
<dd>Fatal error messages. The program generally terminates after these, either in a clean manner or by crashing.</dd> 
<dt>warning</dt> 
<dd>Non-fatal error messages. These generally report a condition that must be addressed but the application can continue to run.</dd> 
<dt>info</dt> 
<dd>Informational messages. These tell the user what the program was doing at a general level of operation.</dd> 
<dt>debug</dt> 
<dd>Detailed informational messages. These are often useful when debugging problems in the application, as they contain lots of internal details.</dd>
</dl> <p>The default log level is ‘info’ unless explicitly overridden with <code>--loglevel</code>.</p>
<p>The log file is a plain text file containing one line per log record. The format of each line is as follows:</p> <pre>timestamp entry_type pid file:line: message</pre> <p><var>entry_type</var> can be one of: ‘E’ for an error, ‘W’ for a warning, ‘I’ for an informational message and ‘D’ for a debug message.</p> <h3>Bug reporting</h3>
<p>If you think you have encountered a bug in <code>kyua</code>, please take the time to let the developers know about it. This will ensure that the bug is addressed and potentially fixed in the next Kyua release.</p>
<p>The first step in reporting a bug is to check if there already is a similar bug in the database. You can check what issues are currently in the database by going to:</p> <pre>https://github.com/jmmv/kyua/issues/</pre> <p>If there is no existing issue that describes an issue similar to the one you are experiencing, you can open a new one by visiting:</p> <pre>https://github.com/jmmv/kyua/issues/new/</pre> <p>When doing so, please include as much detail as possible. Among other things, explain what operating system and platform you are running <code>kyua</code> on, what were you trying to do, what exact messages you saw on the screen, how did you expect the program to behave, and any other details that you may find relevant.</p>
<p>Also, please include a copy of the log file corresponding to the problem you are experiencing. Unless you have changed the location of the log files, you can most likely find them in ~/.kyua/logs/. If the problem is reproducible, it is good idea to regenerate the log file with an increased log level so as to provide more information. For example:</p> <pre>$ kyua --logfile=problem.log --loglevel=debug \
    [rest of the command line]</pre> <h2>ENVIRONMENT</h2>
<p>The following variables are recognized and can be freely tuned by the end user:</p>
<dl> 
<dt><var>COLUMNS</var></dt> 
<dd>The width of the screen, in number of characters. <code>kyua</code> uses this to wrap long lines. If not present, the width of the screen is determined from the terminal stdout is connected to, and, if the guessing fails, this defaults to infinity.</dd> 
<dt><var>HOME</var></dt> 
<dd>Path to the user's home directory. <code>kyua</code> uses this location to determine paths to configuration files and default log files.</dd> 
<dt><var>TMPDIR</var></dt> 
<dd>Path to the system-wide temporary directory. <code>kyua</code> uses this location to place the work directory of test cases, among other things. <p>The default value of this variable depends on the operating system. In general, it is /tmp.</p> </dd>
</dl>
<p>The following variables are also recognized, but you should not need to set them during normal operation. They are only provided to override the value of built-in values, which is useful when testing <code>kyua</code> itself:</p>
<dl> 
<dt><var>KYUA_CONFDIR</var></dt> 
<dd>Path to the system-wide configuration files for <code>kyua</code>. <p>Defaults to /etc/kyua.</p> </dd> 
<dt><var>KYUA_DOCDIR</var></dt> 
<dd>Path to the location of installed documentation. <p>Defaults to /usr/share/doc/kyua.</p> </dd> 
<dt><var>KYUA_MISCDIR</var></dt> 
<dd>Path to the location of the installed miscellaneous scripts and data files provided by <code>kyua</code>. <p>Defaults to /usr/share/kyua/misc.</p> </dd> 
<dt><var>KYUA_STOREDIR</var></dt> 
<dd>Path to the location of the installed store support files; e.g., the directory containing the SQL database schema. <p>Defaults to /usr/share/kyua/store.</p> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>~/.kyua/store/</dt> 
<dd>Default location for the results files.</dd> 
<dt>~/.kyua/kyua.conf</dt> 
<dd>User-specific configuration file.</dd> 
<dt>~/.kyua/logs/</dt> 
<dd>Default location for the collected log files.</dd> 
<dt>/etc/kyua/kyua.conf</dt> 
<dd>System-wide configuration file.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><code>kyua</code> returns 0 on success, 1 on a controlled error condition in the given subcommand, 2 on a general unexpected error and 3 on a usage error.</p>
<p>The documentation of the subcommands in the corresponding manual pages only details the difference between a successful exit (0) and the detection of a controlled error (1). Even though when those manual pages do not describe any other exit statuses, codes above 1 can be returned.</p> <h2>SEE ALSO</h2>
<p>kyua.conf(5), kyuafile(5), atf(7), tests(7)</p> <h2>AUTHORS</h2>
<p>The original author of <code>kyua</code> was Julio Merino.</p>
<p>For more details on the people that made <code>kyua</code> possible and the license terms, run:</p> <pre>$ kyua about</pre>

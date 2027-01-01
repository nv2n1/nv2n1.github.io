---

title: "spamassassin-run(1)"
name: "spamassassin-run"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spamassassin-run/"
description: "spamassassin – simple front-end filtering script for SpamAssassin"
---

<p>spamassassin – simple front-end filtering script for SpamAssassin</p> <h2>SYNOPSIS</h2>
<p>spamassassin [options] [ &lt; mailmessage | path ... ]</p><p>spamassassin -d [ &lt; mailmessage | path ... ]</p><p>spamassassin -r [ &lt; mailmessage | path ... ]</p><p>spamassassin -k [ &lt; mailmessage | path ... ]</p><p>spamassassin -W|-R [ &lt; mailmessage | path ... ]</p><p>Options:</p><pre><code> -L, --local                       Local tests only (no online tests)
 -r, --report                      Report message as spam
 -k, --revoke                      Revoke message as spam
 -d, --remove-markup               Remove spam reports from a message
 -C path, --configpath=path, --config-file=path
                                   Path to standard configuration dir
 -p prefs, --prefspath=file, --prefs-file=file
                                   Set user preferences file
 --siteconfigpath=path             Path for site configs
                                   (def: /etc/spamassassin)
 --cf='config line'                Additional line of configuration
 --pre='config line'               Additional line of ".pre" (prepended to configuration)
 -x, --nocreate-prefs              Don't create user preferences file
 -e, --exit-code                   Exit with a non-zero exit code if the
                                   tested message was spam
 --mbox                            read in messages in mbox format
 --mbx                             read in messages in UW mbx format
 -t, --test-mode                   Pipe message through and add extra
                                   report to the bottom
 --lint                            Lint the rule set: report syntax errors
 -W, --add-to-welcomelist          Add addresses in mail to persistent address welcomelist
 --add-to-blocklist                Add addresses in mail to persistent address blocklist
 -R, --remove-from-welcomelist     Remove all addresses found in mail from
                                   persistent address list
 --add-addr-to-welcomelist=addr    Add addr to persistent address welcomelist
 --add-addr-to-blocklist=addr      Add addr to persistent address blocklist
 --remove-addr-from-welcomelist=addr Remove addr from persistent address welcomelist
 --remove-addr-from-blocklist=addr Remove addr from persistent address blocklist
 -u username, --username=username  Override username taken from the runtime
                                   environment, used with SQL
 -4 --ipv4only, --ipv4-only, --ipv4 Use IPv4, disable use of IPv6 for DNS etc.
 -6                                Use IPv6, disable use of IPv4 where possible
 --progress                        Print progress bar
 -D, --debug [area,...]            Print debugging messages
 -V, --version                     Print version
 -h, --help                        Print usage message</code></pre><h2>DESCRIPTION</h2>
<p>spamassassin is a simple front-end filter for SpamAssassin.</p>
<p>Using the SpamAssassin rule base, it uses a wide range of heuristic tests on mail headers and body text to identify &quot;spam&quot;, also known as unsolicited bulk email. Once identified, the mail is then tagged as spam for later filtering using the user's own mail user-agent application.</p>
<p>The default tagging operations that take place are detailed in &quot;TAGGING&quot; in spamassassin.</p>
<p>By default, message(s) are read in from STDIN (&lt; <i>mailmessage</i>), or from specified files and directories (<i>path</i> ...) STDIN and files are assumed to be in <i>file</i> format, with a single message per file. Directories are assumed to be in a format where each file in the directory contains only one message (directories are not recursed and filenames containing whitespace or beginning with &quot;.&quot; or &quot;,&quot; are skipped). The options <i>--mbox</i> and <i>--mbx</i> can override the assumed format, see the appropriate OPTION information below.</p>
<p>Files compressed with gzip/bzip2/xz/lz4/lzip/lzo are uncompressed automatically. See &quot;Mail::SpamAssassin::ArchiveIterator&quot; for more details.</p>
<p>Please note that SpamAssassin is not designed to scan huge messages. Messages larger than ~10-20MB should not be fed to SpamAssassin, as memory consumption will increase rapidly.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-e</b>, <b>--error-code</b>, <b>--exit-code</b></dt> 
<dd>Exit with a non-zero error code, if the message is determined to be spam.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help message and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version and exit.</dd> 
<dt><b>-t</b>, <b>--test-mode</b></dt> 
<dd>Test mode. Pipe message through and add extra report. Note that the report text assumes that the message is spam, since in normal use it is only visible in this case. Pay attention to the score instead. <p>If you run this with <b>-d</b>, the message will first have SpamAssassin markup removed before being tested.</p> </dd> 
<dt><b>-r</b>, <b>--report</b></dt> 
<dd>Report this message as manually-verified spam. This will submit the mail message read from STDIN to various spam-blocker databases. Currently, these are the Distributed Checksum Clearinghouse &quot;https://www.dcc-servers.net/dcc/&quot;, Pyzor &quot;https://www.pyzor.org/&quot;, Vipul's Razor &quot;http://razor.sourceforge.net/&quot;, and SpamCop &quot;https://www.spamcop.net/&quot;. <p>If the message contains SpamAssassin markup, the markup will be stripped out automatically before submission. The support modules for DCC, Pyzor, and Razor must be installed for spam to be reported to each service. SpamCop reports will have greater effect if you register and set the &quot;spamcop_to_address&quot; option.</p> <p>The message will also be submitted to SpamAssassin's learning systems; currently this is the internal Bayesian statistical-filtering system (the BAYES rules). (Note that if you <i>only</i> want to perform statistical learning, and do not want to report mail to third-parties, you should use the &quot;sa-learn&quot; command directly instead.)</p> </dd> 
<dt><b>-k</b>, <b>--revoke</b></dt> 
<dd>Revoke this message. This will revoke the mail message read from STDIN from various spam-blocker databases. Currently, these are Vipul's Razor. <p>Revocation support for the Distributed Checksum Clearinghouse, Pyzor, and SpamCop is not currently available.</p> <p>If the message contains SpamAssassin markup, the markup will be stripped out automatically before submission. The support modules for Razor must be installed for spam to be revoked from the service.</p> <p>The message will also be submitted as 'ham' (non-spam) to SpamAssassin's learning systems; currently this is the internal Bayesian statistical-filtering system (the BAYES rules). (Note that if you <i>only</i> want to perform statistical learning, and do not want to report mail to third-parties, you should use the &quot;sa-learn&quot; command directly instead.)</p> </dd> 
<dt><b>--lint</b></dt> 
<dd>Syntax check (lint) the rule set and configuration files, reporting typos and rules that do not compile correctly. Exits with 0 if there are no errors, or greater than 0 if any errors are found.</dd> 
<dt><b>-W</b>, <b>--add-to-welcomelist</b></dt> 
<dd>Previously --add-to-whitelist which will work interchangeably until 4.1. <p>Add all email addresses, in the headers and body of the mail message read from STDIN, to a persistent address welcomelist. Note that you must be running &quot;spamassassin&quot; or &quot;spamd&quot; with a persistent address list plugin enabled for this to work.</p> </dd> 
<dt><b>--add-to-blocklist</b></dt> 
<dd>Previously --add-to-blacklist which will work interchangeably until 4.1. <p>Add all email addresses, in the headers and body of the mail message read from STDIN, to the persistent address blocklist. Note that you must be running &quot;spamassassin&quot; or &quot;spamd&quot; with a persistent address list plugin enabled for this to work.</p> </dd> 
<dt><b>-R</b>, <b>--remove-from-welcomelist</b></dt> 
<dd>Previously --remove-from-whitelist which will work interchangeably until 4.1. <p>Remove all email addresses, in the headers and body of the mail message read from STDIN, from a persistent address list. STDIN must contain a full email message, so to remove a single address you should use <b>--remove-addr-from-welcomelist</b> instead.</p> <p>Note that you must be running &quot;spamassassin&quot; or &quot;spamd&quot; with a persistent address list plugin enabled for this to work.</p> </dd> 
<dt><b>--add-addr-to-welcomelist</b></dt> 
<dd>Previously --add-addr-to-whitelist which will work interchangeably until 4.1. <p>Add the named email address to a persistent address welcomelist. Note that you must be running &quot;spamassassin&quot; or &quot;spamd&quot; with a persistent address list plugin enabled for this to work.</p> </dd> 
<dt><b>--add-addr-to-blocklist</b></dt> 
<dd>Previously --add-addr-to-blacklist which will work interchangeably until 4.1. <p>Add the named email address to a persistent address blocklist. Note that you must be running &quot;spamassassin&quot; or &quot;spamd&quot; with a persistent address list plugin enabled for this to work.</p> </dd> 
<dt><b>--remove-addr-from-welcomelist</b></dt> 
<dd>Previously --remove-addr-from-whitelist which will work interchangeably until 4.1. <p>Remove the named email address from a persistent address welcomelist. Note that you must be running &quot;spamassassin&quot; or &quot;spamd&quot; with a persistent address list plugin enabled for this to work.</p> </dd> 
<dt><b>--remove-addr-from-blocklist</b></dt> 
<dd>Remove the named email address from a persistent address blocklist. Note that you must be running &quot;spamassassin&quot; or &quot;spamd&quot; with a persistent address list plugin enabled for this to work.</dd> 
<dt><b>-u</b> <i>username</i>, <b>--username</b>=<i>username</i></dt> 
<dd>If specified this username will override the username taken from the runtime environment. You can use this option to specify users in a virtual user configuration when using SQL as the Bayes backend. <p>NOTE: This option will not change to the given <i>username</i>, it will only attempt to act on behalf of that user. Because of this you will need to have proper permissions to be able to change files owned by <i>username</i>. In the case of SQL this generally is not a problem.</p> </dd> 
<dt><b> --ipv4only</b>, <b>--ipv4-only</b>, <b>--ipv4</b></dt> 
<dd>Do not use IPv6 for DNS tests. Normally, SpamAssassin will try to detect if IPv6 is available, using only IPv4 if it is not. Use if the existing tests for IPv6 availability produce incorrect results or crashes.</dd> 
<dt><b>-L</b>, <b>--local</b></dt> 
<dd>Do only the ''local'' tests, ones that do not require an internet connection to operate. Normally, SpamAssassin will try to detect whether you are connected to the net before doing these tests anyway, but for faster checks you may wish to use this. <p>Note that SpamAssassin's network rules are run in parallel. This can cause overhead in terms of the number of file descriptors required if <b>--local</b> is not used; it is recommended that the minimum limit on fds be raised to at least 256 for safety.</p> </dd> 
<dt><b>-d</b>, <b>--remove-markup</b></dt> 
<dd>Remove SpamAssassin markup (the &quot;SpamAssassin results&quot; report, X-Spam-Status headers, etc.) from the mail message. The resulting message, which will be more or less identical to the original, pre-SpamAssassin input, will be output to STDOUT. <p>(Note: the message will not be exactly identical; some headers will be reformatted due to some features of the Mail::Internet package, but the body text will be.)</p> </dd> 
<dt><b>-C</b> <i>path</i>, <b>--configpath</b>=<i>path</i>, <b>--config-file</b>=<i>path</i></dt> 
<dd>Use the specified path for locating the distributed configuration files. Ignore the default directories (usually &quot;/usr/share/spamassassin&quot; or similar).</dd> 
<dt><b>--siteconfigpath</b>=<i>path</i></dt> 
<dd>Use the specified path for locating site-specific configuration files. Ignore the default directories (usually &quot;/etc/spamassassin&quot; or similar).</dd> 
<dt><b>--cf='config line'</b></dt> 
<dd>Add additional lines of configuration directly from the command-line, parsed after the configuration files are read. Multiple <b>--cf</b> arguments can be used, and each will be considered a separate line of configuration. For example:  <pre>        spamassassin -t --cf=&quot;body NEWRULE /text/&quot; --cf=&quot;score NEWRULE 3.0&quot;
    </pre> </dd> 
<dt><b>--pre='config line'</b></dt> 
<dd>Add additional lines of .pre configuration directly from the command-line, parsed before the configuration files are read. Multiple <b>--pre</b> arguments can be used, and each will be considered a separate line of configuration. For example:  <pre>        spamassassin -t --pre=&quot;loadplugin Mail::SpamAssassin::Plugin::Foobar&quot;
    </pre> </dd> 
<dt><b>-p</b> <i>prefs</i>, <b>--prefspath</b>=<i>prefs</i>, <b>--prefs-file</b>=<i>prefs</i></dt> 
<dd>Read user score preferences from <i>prefs</i> (usually &quot;$HOME/.spamassassin/user_prefs&quot;).</dd> 
<dt><b>--progress</b></dt> 
<dd>Prints a progress bar (to STDERR) showing the current progress. This option will only be useful if you are redirecting STDOUT (and not STDERR). In the case where no valid terminal is found this option will behave very much like the --showdots option in other SpamAssassin programs.</dd> 
<dt><b>-D</b> [<i>area,...</i>], <b>--debug</b> [<i>area,...</i>]</dt> 
<dd>Produce debugging output. If no areas are listed, all debugging information is printed. Diagnostic output can also be enabled for each area individually; <i>area</i> is the area of the code to instrument. For example, to produce diagnostic output on bayes, learn, and dns, use:  <pre>        spamassassin -D bayes,learn,dns
    </pre> <p>Use an empty string (-D '') to indicate no areas when the next item on the command line is a path, to prevent the path from being parsed as an area.</p> <p>Higher priority informational messages that are suitable for logging in normal circumstances are available with an area of &quot;info&quot;.</p> <p>For more information about which areas (also known as channels) are available, please see the documentation at:</p>  <pre>        L&lt;https://wiki.apache.org/spamassassin/DebugChannels&gt;
    </pre> </dd> 
<dt><b>-x</b>, <b>--nocreate-prefs</b></dt> 
<dd>Disable creation of user preferences file.</dd> 
<dt><b>--mbox</b></dt> 
<dd>Specify that the input message(s) are in mbox format. mbox is a standard Unix message folder format.</dd> 
<dt><b>--mbx</b></dt> 
<dd>Specify that the input message(s) are in UW .mbx format. mbx is the mailbox format used within the University of Washington's IMAP implementation; see &quot;https://en.wikipedia.org/wiki/UW_IMAP&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-sa-learn/">sa-learn</a></b>(1) <b><a href="/docs/linux/man/1-spamd/">spamd</a></b>(1) <b><a href="/docs/linux/man/1-spamc/">spamc</a></b>(1) <b>Mail::SpamAssassin::Conf</b>(3) <b>Mail::SpamAssassin</b>(3)</p> <h2>PREREQUISITES</h2>
<p>&quot;Mail::SpamAssassin&quot;</p> <h2>BUGS</h2>
<p>See &lt;https://bz.apache.org/SpamAssassin/&gt;</p> <h2>AUTHORS</h2>
<p>The SpamAssassin(tm) Project &lt;https://spamassassin.apache.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>SpamAssassin is distributed under the Apache License, Version 2.0, as described in the file &quot;LICENSE&quot; included with the distribution.</p>

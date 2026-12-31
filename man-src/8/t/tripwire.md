---
title: "tripwire(8)"
name: "tripwire"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tripwire/"
description: "tripwire – a file integrity checker for UNIX-like systems"
---

<p>tripwire – a file integrity checker for UNIX-like systems</p> <h2>SYNOPSIS</h2>
<pre><code>tripwire { -m i | --init } [ options... ]
tripwire { -m c | --check } [ options... ]
[ object1 [ object2... ]]
tripwire { -m u | --update } [ options... ]
tripwire { -m p | --update-policy } [ options... ]
policyfile.txt
tripwire { -m t | --test } [ options... ]</code></pre><h2>DESCRIPTION</h2> <h3>Database Initialization Mode</h3>
<p>Running <b>tripwire</b> in Database Initialization mode is typically one of the first steps in setting up <i>Tripwire</i> for regular operation. This mode creates a baseline database in the location specified by the DBFILE variable in the <i>Tripwire</i> configuration file. The database is essentially a snapshot of the objects residing on the system. During later <i>Tripwire</i> integrity checks, this database serves as the basis for comparison.</p>
<p>When run in Database Initialization mode, <b>tripwire</b> reads the policy file, generates a database based on its contents, and then cryptographically signs the resulting database. Options can be entered on the command line to specify which policy, configuration, and key files are used to create the database. The filename for the database can be specified as well. If no options are specified, the default values from the current configuration file are used.</p> <h3>Integrity Checking Mode</h3>
<p>After building the <i>Tripwire</i> database, the next step is typically to run <b>tripwire</b> in Integrity Checking mode. This mode scans the system for violations, as specified in the policy file. Using the policy file rules, <i>Tripwire</i> will compare the state of the current file system against the initial baseline database. An integrity checking report is printed to <i>stdout</i> and is saved in the location specified by the REPORTFILE setting in the <i>Tripwire</i> configuration file.</p>
<p>The generated report describes each policy file violation in detail, depending on whether the specified file system object was added, deleted, or changed. Each report item lists the properties of the object as it currently resides on the file system, and, if appropriate, the old value stored in the database. If there are differences between the database and the current system, the administrator can either fix the problem by replacing the current file with the correct file (e.g., an intruder replaced <i>/bin/login</i>), or update the database to reflect the new file (e.g., a fellow system administrator installed a new version of <i>/usr/local/bin/emacs</i>). The (<b>-I</b> or <b>--interactive</b>) option launches an editor that allows the user to update the database quickly. The Database Update mode of <b>tripwire</b> can also be used.</p> <h3>Database Update Mode</h3>
<p>Running <b>tripwire</b> in Database Update mode allows any differences between the database and the current system to be reconciled. This will prevent the violation from showing up in future reports. If the reported change is unexpected and potentially malicious, then the changed file should be replaced with the original version. If there is a valid reason for the change, the database must be changed to match the current files.</p>
<p>In Database Update mode, the items to be changed are specified in a &quot;ballot box&quot; in the plain text report that is launched in an editor program. The entries to be updated are specified by leaving the &quot;x&quot; next to each policy violation. After the user exits the editor and provides the correct local passphrase, <b>tripwire</b> will update the database. Options to control this operation include the (<b>-Z</b> or <b>--secure-mode</b>) and (<b>-a</b> or <b>--accept-all</b>) flags.</p> <h3>Policy Update Mode</h3>
<p>Policy update mode is used by <b>tripwire</b> to change or update the policy file and to synchronize an earlier database with new policy file information. The filename of the new clear text version of the policy file is specified on the command line. The new policy file is compared to the existing version, and the database is updated according to the new policy rules. Any changes in the database since the last integrity check will be detected and reported. How these violations are interpreted depends on the security mode specified with the (<b>-Z</b> or <b>--secure-mode</b>) option. In <b>high</b> security mode (the default), <i>Tripwire</i> will print a list of violations and exit without making changes to the database. In <b>low</b> security mode, the violations are still reported, but changes to the database are made automatically.</p>
<p>Because the policy and database files are binary-encoded and cryptographically signed, the user will be prompted for the site and local passphrases to change the policy settings. After the database is successfully updated, the database and policy files are re-encoded and signed.</p> <h3>Test Mode</h3>
<p>Test mode is used to check the operation of the <i>Tripwire</i> email notification system. When run in this mode, <i>Tripwire</i> will use the email notification settings specified in the configuration file to send a test email message. If MAILMETHOD is set to SMTP, the SMTPHOST and SMTPPORT values will be used to send email. If MAILMETHOD is set to SENDMAIL, the MAILPROGRAM value will be used. If email notification is working correctly, the address specified on the command line will receive the following message:</p>

<pre>To: user@domain.com 
From: user &lt;user@domain.com&gt; 
Subject: Test email message from Tripwire 
If you receive this message, email notification
from Tripwire is working correctly.</pre><p>Test mode only tests email notification for the address specified on the command-line, and does not check for errors in the syntax used with the emailto attribute in the policy file.</p> <h2>OPTIONS</h2> <h3>Database Initialization mode:</h3> <table> <tr> <td><b>-m i</b></td> <td><b>--init</b></td> </tr> <tr> <td><b>-v</b></td> <td><b>--verbose</b></td> </tr> <tr> <td><b>-s</b></td> <td><b>--silent</b>,<b> --quiet</b></td> </tr> <tr> <td><b>-c </b><i>cfgfile</i><b></b></td> <td><b>--cfgfile </b><i>cfgfile</i><b></b></td> </tr> <tr> <td><b>-p </b><i>polfile</i><b></b></td> <td><b>--polfile </b><i>polfile</i><b></b></td> </tr> <tr> <td><b>-d </b><i>database</i><b></b></td> <td><b>--dbfile </b><i>database</i><b></b></td> </tr> <tr> <td><b>-S </b><i>sitekey</i><b></b></td> <td><b>--site-keyfile </b><i>sitekey</i><b></b></td> </tr> <tr> <td><b>-L </b><i>localkey</i><b></b></td> <td><b>--local-keyfile </b><i>localkey</i><b></b></td> </tr> <tr> <td><b>-P </b><i>passphrase</i><b></b></td> <td><b>--local-passphrase </b><i>passphrase</i><b></b></td> </tr> <tr> <td><b>-e</b></td> <td><b>--no-encryption</b></td> </tr>
</table> <dl> 
<dt><b>-m i</b>, <b>--init</b></dt> 
<dd>Mode selector.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose output mode. Mutually exclusive with (<b>-s</b>).</dd> 
<dt><b>-s</b>, <b>--silent</b>, <b>--quiet</b></dt> 
<dd>Silent output mode. Mutually exclusive with (<b>-v</b>).</dd> 
<dt><b>-c</b><i> cfgfile, </i><b>--cfgfile</b><i> cfgfile</i></dt> 
<dd>Use the specified configuration file.</dd> 
<dt><b>-p</b><i> polfile, </i><b>--polfile</b><i> polfile</i></dt> 
<dd>Use the specified policy file.</dd> 
<dt><b>-d</b><i> database, </i><b>--dbfile</b><i> database</i></dt> 
<dd>Write to the specified database file.</dd> 
<dt><b>-S</b><i> sitekey, </i><b>--site-keyfile</b><i> sitekey</i></dt> 
<dd>Use the specified site key file to read the configuration and policy files.</dd> 
<dt><b>-L</b><i> localkey, </i><b>--local-keyfile</b><i> localkey</i></dt> 
<dd>Use the specified local key file to write the new database file. Mutually exclusive with (<b>-e</b>).</dd> 
<dt><b>-P</b><i> passphrase, </i><b>--local-passphrase</b><i> passphrase</i></dt> 
<dd>Specifies passphrase to be used with local key to sign the new database. Mutually exclusive with (<b>-e</b>).</dd> 
<dt><b>-e</b>, <b>--no-encryption</b></dt> 
<dd>Do not sign the database being stored. The database file will still be compressed and will not be human-readable. Mutually exclusive with (<b>-L</b>) and (<b>-P</b>).  </dd>
</dl> <h3>Integrity Checking mode:</h3> <table> <tr> <td><b>-m c</b></td> <td><b>--check</b></td> </tr> <tr> <td><b>-I</b></td> <td><b>--interactive</b></td> </tr> <tr> <td><b>-v</b></td> <td><b>--verbose</b></td> </tr> <tr> <td><b>-s</b></td> <td><b>--silent</b>,<b> --quiet</b></td> </tr> <tr> <td><b>-c </b><i>cfgfile</i><b></b></td> <td><b>--cfgfile </b><i>cfgfile</i><b></b></td> </tr> <tr> <td><b>-p </b><i>polfile</i><b></b></td> <td><b>--polfile </b><i>polfile</i><b></b></td> </tr> <tr> <td><b>-d </b><i>database</i><b></b></td> <td><b>--dbfile </b><i>database</i><b></b></td> </tr> <tr> <td><b>-r </b><i>report</i><b></b></td> <td><b>--twrfile </b><i>report</i><b></b></td> </tr> <tr> <td><b>-S </b><i>sitekey</i><b></b></td> <td><b>--site-keyfile </b><i>sitekey</i><b></b></td> </tr> <tr> <td><b>-L </b><i>localkey</i><b></b></td> <td><b>--local-keyfile </b><i>localkey</i><b></b></td> </tr> <tr> <td><b>-P </b><i>passphrase</i><b></b></td> <td><b>--local-passphrase </b><i>passphrase</i><b></b></td> </tr> <tr> <td><b>-n</b></td> <td><b>--no-tty-output</b></td> </tr> <tr> <td><b>-V </b><i>editor</i><b></b></td> <td><b>--visual </b><i>editor</i><b></b></td> </tr> <tr> <td><b>-E</b></td> <td><b>--signed-report</b></td> </tr> <tr> <td><b>-i </b><i>list</i><b></b></td> <td><b>--ignore </b><i>list</i><b></b></td> </tr> <tr> <td><b>-l </b>{ <i>level</i> | <i>name</i> }<i></i></td> <td><b>--severity </b>{ <i>level</i> | <i>name</i> }<i></i></td> </tr> <tr> <td><b>-R </b><i>rule</i><b></b></td> <td><b>--rule-name </b><i>rule</i><b></b></td> </tr> <tr> <td><b>-x </b><i>section</i><b></b></td> <td><b>--section </b><i>section</i><b></b></td> </tr> <tr> <td><b>-M</b></td> <td><b>--email-report</b></td> </tr> <tr> <td><b>-t </b>{ 0|1|2|3|4 }<b></b></td> <td><b>--email-report-level </b>{ 0|1|2|3|4 }<b></b></td> </tr> <tr> <td><b>-h</b></td> <td><b>--hexadecimal</b></td> </tr>
</table><p>[ <i>object1</i> [ <i>object2...</i> ]]</p>
<dl> 
<dt><b>-m c</b>, <b>--check</b></dt> 
<dd>Mode selector.</dd> 
<dt><b>-I</b>, <b>--interactive</b></dt> 
<dd>At the end of integrity checking, the resulting report is opened in an editor where database updates can be easily specified using the ballot boxes included in the report.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose output mode. Mutually exclusive with (<b>-s</b>).</dd> 
<dt><b>-s</b>, <b>--silent</b>, <b>--quiet</b></dt> 
<dd>Silent output mode. Mutually exclusive with (<b>-v</b>).</dd> 
<dt><b>-c</b><i> cfgfile, </i><b>--cfgfile</b><i> cfgfile</i></dt> 
<dd>Use the specified configuration file.</dd> 
<dt><b>-p</b><i> polfile, </i><b>--polfile</b><i> polfile</i></dt> 
<dd>Use the specified policy file.</dd> 
<dt><b>-d</b><i> database, </i><b>--dbfile</b><i> database</i></dt> 
<dd>Use the specified database file.</dd> 
<dt><b>-r</b><i> report, </i><b>--twrfile</b><i> report</i></dt> 
<dd>Write the specified report file.</dd> 
<dt><b>-S</b><i> sitekey, </i><b>--site-keyfile</b><i> sitekey</i></dt> 
<dd>Use the specified site key file to read the configuration and policy files.</dd> 
<dt><b>-L</b><i> localkey, </i><b>--local-keyfile</b><i> localkey</i></dt> 
<dd>Use the specified local key file to read the database file and, if (<b>-E</b>) is specified, to write the report file.</dd> 
<dt><b>-P</b><i> passphrase, </i><b>--local-passphrase</b><i> passphrase</i></dt> 
<dd>Specifies passphrase to be used with local key to sign the database when (<b>-I</b>) is used, and to sign the report when (<b>-E</b>) is used. Valid only with (<b>-I</b>) or (<b>-E</b>).</dd> 
<dt><b>-n</b>, <b>--no-tty-output</b></dt> 
<dd>Suppress the report from being printed at the console.</dd> 
<dt><b>-V</b><i> editor, </i><b>--visual</b><i> editor</i></dt> 
<dd>Use the specified editor to edit the update ballot boxes. Meaningful only with (<b>-I</b>).</dd> 
<dt><b>-E</b>, <b>--signed-report</b></dt> 
<dd>Specifies that the <i>Tripwire</i> report will be signed. If no passphrase is specified on the command line, <b>tripwire</b> will prompt for the local passphrase.</dd> 
<dt><b>-i</b><i> list, </i><b>--ignore</b><i> list</i></dt> 
<dd>Do not compute or compare the properties specified in <i>list</i>. Any of the letter codes (abcdgimnprstulCHMS) specified in propertymasks can be excluded. Use of this option overrides information from the policy file. The format to be used for <i>list</i> is a double-quoted, comma-delimited list of properties (e.g. <i>--ignore &quot;p,c,m&quot;</i>).</dd> 
<dt><b>-l </b>{ <i>level </i>| <i>name </i>}, <b>--severity </b>{ <i>level </i>| <i>name </i>}</dt> 
<dd>Check only policy rules with severity greater than or equal to the given level. The level may be specified as a number or as a name. Severity names are defined as follows: <pre>	Low	33
	Medium	66
	High	100</pre> Mutually exclusive with (<b>-R</b>).</dd> 
<dt><b>-R</b><i> rule, </i><b>--rule-name</b><i> rule</i></dt> 
<dd>Check only the specified policy rule. Mutually exclusive with (<b>-R</b>).</dd> 
<dt><b>-x</b><i> section, </i><b>--section</b><i> section</i></dt> 
<dd>Only check the rules in the specified section of the policy file. For <i>Tripwire 2.4</i>, FS is the only meaningful argument for this flag.</dd> 
<dt><b>-M</b>, <b>--email-report</b></dt> 
<dd>Specifies that reports be emailed to the recipient(s) designated in the policy file.</dd> 
<dt><b>-t</b><i> level, </i><b>--email-report-level</b><i> level</i></dt> 
<dd>Specifies the detail level of email reports, overriding the EMAILREPORTLEVEL variable in the configuration file. <i>level</i> must be a number from 0 to 4. Valid only with (<b>-M</b>).</dd> 
<dt><b>-h</b>, <b>--hexadecimal</b></dt> 
<dd>Display hash values as hexadecimal in email reports</dd> 
<dt>[ <i>object1</i> [ <i>object2...</i> ]]</dt> 
<dd>List of files and directories that should be integrity checked. Default is all files. If files are specified for checking, the <b>--severity</b> and <b>--rule-name</b> options will be ignored.  </dd>
</dl> <h3>Database Update mode:</h3> <table> <tr> <td><b>-m u</b></td> <td><b>--update</b></td> </tr> <tr> <td><b>-v</b></td> <td><b>--verbose</b></td> </tr> <tr> <td><b>-s</b></td> <td><b>--silent</b>,<b> --quiet</b></td> </tr> <tr> <td><b>-c </b><i>cfgfile</i><b></b></td> <td><b>--cfgfile </b><i>cfgfile</i><b></b></td> </tr> <tr> <td><b>-p </b><i>polfile</i><b></b></td> <td><b>--polfile </b><i>polfile</i><b></b></td> </tr> <tr> <td><b>-d </b><i>database</i><b></b></td> <td><b>--dbfile </b><i>database</i><b></b></td> </tr> <tr> <td><b>-r </b><i>report</i><b></b></td> <td><b>--twrfile </b><i>report</i><b></b></td> </tr> <tr> <td><b>-S </b><i>sitekey</i><b></b></td> <td><b>--site-keyfile </b><i>sitekey</i><b></b></td> </tr> <tr> <td><b>-L </b><i>localkey</i><b></b></td> <td><b>--local-keyfile </b><i>localkey</i><b></b></td> </tr> <tr> <td><b>-P </b><i>passphrase</i><b></b></td> <td><b>--local-passphrase </b><i>passphrase</i><b></b></td> </tr> <tr> <td><b>-V </b><i>editor</i><b></b></td> <td><b>--visual </b><i>editor</i><b></b></td> </tr> <tr> <td><b>-a</b></td> <td><b>--accept-all</b></td> </tr> <tr> <td><b>-Z </b>{ low | high }<b></b></td> <td><b>--secure-mode </b>{ low | high }<b></b></td> </tr>
</table> <dl> 
<dt><b>-m u</b>, <b>--update</b></dt> 
<dd>Mode selector.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose output mode. Mutually exclusive with (<b>-s</b>).</dd> 
<dt><b>-s</b>, <b>--silent</b>, <b>--quiet</b></dt> 
<dd>Silent output mode. Mutually exclusive with (<b>-v</b>).</dd> 
<dt><b>-c</b><i> cfgfile, </i><b>--cfgfile</b><i> cfgfile</i></dt> 
<dd>Use the specified configuration file.</dd> 
<dt><b>-p</b><i> polfile, </i><b>--polfile</b><i> polfile</i></dt> 
<dd>Use the specified policy file.</dd> 
<dt><b>-d</b><i> database, </i><b>--dbfile</b><i> database</i></dt> 
<dd>Update the specified database file.</dd> 
<dt><b>-r</b><i> report, </i><b>--twrfile</b><i> report</i></dt> 
<dd>Read the specified report file.</dd> 
<dt><b>-S</b><i> sitekey, </i><b>--site-keyfile</b><i> sitekey</i></dt> 
<dd>Use the specified site key file to read the configuration and policy files.</dd> 
<dt><b>-L</b><i> localkey, </i><b>--local-keyfile</b><i> localkey</i></dt> 
<dd>Use the specified local key file to read the database file and report file, and to re-write the database file.</dd> 
<dt><b>-P</b><i> passphrase, </i><b>--local-passphrase</b><i> passphrase</i></dt> 
<dd>Specifies passphrase to be used with local key to sign the database.</dd> 
<dt><b>-V</b><i> editor, </i><b>--visual</b><i> editor</i></dt> 
<dd>Use the specified editor to edit the update ballot boxes. Mutually exclusive with (<b>-a</b>).</dd> 
<dt><b>-a</b>, <b>--accept-all</b></dt> 
<dd>Specifies that all the entries in the report file are updated without prompting. Mutually exclusive with (<b>-V</b>).</dd> 
<dt><b>-Z </b>{ low | high }, <b>--secure-mode </b>{ low | high }</dt> 
<dd>Specifies the security level, which affects how certain conditions are handled when inconsistent information is found between the report file and the current database: <p>High: In <b>high</b> security mode, if a file does not match the properties in the report file, Tripwire reports the differences as warnings, and exits without changing the database.</p> <p>Low: In <b>low</b> security mode, inconsistencies are reported as warnings, but the changes are still made to the database.</p>  </dd>
</dl> <h3>Policy Update mode:</h3> <table> <tr> <td><b>-m p</b></td> <td><b>--update-policy</b></td> </tr> <tr> <td><b>-v</b></td> <td><b>--verbose</b></td> </tr> <tr> <td><b>-s</b></td> <td><b>--silent</b>,<b> --quiet</b></td> </tr> <tr> <td><b>-c </b><i>cfgfile</i><b></b></td> <td><b>--cfgfile </b><i>cfgfile</i><b></b></td> </tr> <tr> <td><b>-p </b><i>polfile</i><b></b></td> <td><b>--polfile </b><i>polfile</i><b></b></td> </tr> <tr> <td><b>-d </b><i>database</i><b></b></td> <td><b>--dbfile </b><i>database</i><b></b></td> </tr> <tr> <td><b>-S </b><i>sitekey</i><b></b></td> <td><b>--site-keyfile </b><i>sitekey</i><b></b></td> </tr> <tr> <td><b>-L </b><i>localkey</i><b></b></td> <td><b>--local-keyfile </b><i>localkey</i><b></b></td> </tr> <tr> <td><b>-P </b><i>passphrase</i><b></b></td> <td><b>--local-passphrase </b><i>passphrase</i><b></b></td> </tr> <tr> <td><b>-Q </b><i>passphrase</i><b></b></td> <td><b>--site-passphrase </b><i>passphrase</i><b></b></td> </tr> <tr> <td><b>-Z </b>{ low | high }<b></b></td> <td><b>--secure-mode </b>{ low | high }<b></b></td> </tr>
</table><p><i>policyfile.txt</i></p>
<dl> 
<dt><b>-m p</b>, <b>--update-policy</b></dt> 
<dd>Mode selector.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose output mode. Mutually exclusive with (<b>-s</b>).</dd> 
<dt><b>-s</b>, <b>--silent</b>, <b>--quiet</b></dt> 
<dd>Silent output mode. Mutually exclusive with (<b>-v</b>).</dd> 
<dt><b>-c</b><i> cfgfile, </i><b>--cfgfile</b><i> cfgfile</i></dt> 
<dd>Use the specified configuration file.</dd> 
<dt><b>-p</b><i> polfile, </i><b>--polfile</b><i> polfile</i></dt> 
<dd>Write the specified policy file.</dd> 
<dt><b>-d</b><i> database, </i><b>--dbfile</b><i> database</i></dt> 
<dd>Use the specified database file.</dd> 
<dt><b>-S</b><i> sitekey, </i><b>--site-keyfile</b><i> sitekey</i></dt> 
<dd>Use the specified site key file to read the configuration file, and read and write the policy file.</dd> 
<dt><b>-L</b><i> localkey, </i><b>--local-keyfile</b><i> localkey</i></dt> 
<dd>Use the specified local key file to read and write the database file.</dd> 
<dt><b>-P</b><i> passphrase, </i><b>--local-passphrase</b><i> passphrase</i></dt> 
<dd>Specifies passphrase to be used with local key to sign the database.</dd> 
<dt><b>-Q</b><i> passphrase, </i><b>--site-passphrase</b><i> passphrase</i></dt> 
<dd>Specifies passphrase to be used with site key to sign the new policy file.</dd> 
<dt><b>-Z </b>{ low | high }, <b>--secure-mode </b>{ low | high }</dt> 
<dd>Specifies the security level, which affects how certain conditions are handled when the existing filesystem does not match the database information. Since the database produced at the end of a policy update becomes the baseline for future integrity checks, this consistency-checking ensures that no substantive filesystem changes have occurred since the last integrity check. <p>High: In <b>high</b> security mode, if a file on the filesystem does not match the properties in the database file, Tripwire reports the differences as warnings, and exits without changing the database or the policy file.</p> <p>Low: In <b>low</b> security mode, inconsistencies are reported as warnings, but the changes are still made to the database and policy file.</p> </dd> 
<dt><i>policyfile.txt</i></dt> 
<dd>Specifies the text policy file that will become the new policy file.  </dd>
</dl> <h3>Test mode:</h3> <table> <tr> <td><b>-m t</b></td> <td><b>--test</b></td> </tr> <tr> <td><b>-e </b><i>user@domain.com</i><b></b></td> <td><b>--email </b><i>user@domain.com</i><b></b></td> </tr>
</table> <dl> 
<dt><b>-m t</b>, <b>--test</b></dt> 
<dd>Mode selector.</dd> 
<dt><b>-e</b><i> user@domain.com, </i><b>--email</b><i> user@domain.com</i></dt> 
<dd>Use the specified email address. This parameter must be supplied when test mode is used. Only one address may be specified.</dd>
</dl> <h2>EXIT STATUS</h2> <h3>Integrity Checking Mode</h3>
<p><b>tripwire</b> exits 0 if no changes are detected. Otherwise the exit value is a bit mask:</p>
<dl> 
<dt><b>1</b> At least one file or directory has been added.</dt> 
 
<dt><b>2</b> At least one file or directory has been modified.</dt> 
 
<dt><b>4</b> At least one file or directory has been modified.</dt> 
 
<dt><b>8</b> Error(s) occurred during the check.</dt> 

</dl> <h3>All Other Modes</h3>
<p><b>tripwire</b> exits 0 on success, 8 on error.</p> <h2>VERSION INFORMATION</h2>
<p>This man page describes <b>tripwire</b> version 2.4</p> <h2>AUTHORS</h2>
<p>Tripwire, Inc.</p> <h2>COPYING PERMISSIONS</h2>
<p>Permission is granted to make and distribute verbatim copies of this man page provided the copyright notice and this permission notice are preserved on all copies.</p>
<p>Permission is granted to copy and distribute modified versions of this man page under the conditions for verbatim copying, provided that the entire resulting derived work is distributed under the terms of a permission notice identical to this one.</p>
<p>Permission is granted to copy and distribute translations of this man page into another language, under the above conditions for modified versions, except that this permission notice may be stated in a translation approved by Tripwire, Inc.</p>
<p>Copyright 2000-2018 Tripwire, Inc. Tripwire is a registered trademark of Tripwire, Inc. in the United States and other countries. All rights reserved.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-twintro/">twintro</a></b>(8), <b><a href="/docs/linux/man/8-twadmin/">twadmin</a></b>(8), <b><a href="/docs/linux/man/8-twprint/">twprint</a></b>(8), <b><a href="/docs/linux/man/8-siggen/">siggen</a></b>(8), <b><a href="/docs/linux/man/4-twconfig/">twconfig</a></b>(4), <b><a href="/docs/linux/man/4-twpolicy/">twpolicy</a></b>(4), <b><a href="/docs/linux/man/5-twfiles/">twfiles</a></b>(5)</p>
<p><i>The Design and Implementation of Tripwire: A UNIX File Integrity Checker</i> by Gene Kim and Eugene Spafford. Purdue Technical Report CSD-TR-93-071.</p>

---
title: "lynis(8)"
name: "lynis"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lynis/"
description: "Lynis – System and security auditing tool"
---

<p><b></b> <b></b><b></b> <b></b><b></b> <b>Lynis </b><b>- System and security auditing tool</b> <b></b><b></b></p> <h2>SYNOPSIS</h2>
<pre><code>lynis [scan mode] [other options]</code></pre><h2>DESCRIPTION</h2>
<p><b>Lynis</b> is a security auditing tool for Linux, macOS, and other systems based on UNIX. The tool checks the system and the software configuration, to see if there is any room for improvement the security defenses. All details are stored in a log file. Findings and other discovered data is stored in a report file. This can be used to compare differences between audits. <b>Lynis</b> can run interactively or as a cronjob. Root permissions (e.g. sudo) are not required, however provide more details during the audit.</p>
<p>The following system areas may be checked:</p>
<dl> 
 
<dd>- Boot loader files</dd> 
 
<dd>- Configuration files</dd> 
 
<dd>- Software packages</dd> 
 
<dd>- Directories and files related to logging and auditing</dd> 
 

</dl> <h2>FIRST TIME USAGE</h2>
<p>When running <b>Lynis</b> for the first time, run: lynis audit system</p>
 <h2>COMMANDS</h2>
<dl> 
<dt>audit &lt;type&gt;</dt> 
<dd>Perform an audit of the selected type</dd> 
<dt>upload-only</dt> 
<dd>Upload the available report data file <p>See HELPERS section for more commands.</p>  </dd>
</dl> <h2>SCAN TYPES</h2>
<dl> 
<dt>audit system</dt> 
<dd>Performs a system audit, which is the most common audit.</dd> 
<dt>audit system remote &lt;host&gt;</dt> 
<dd>Provide commands to do a remote scan.</dd>
</dl>
<p>For more scan modes, see the helper utilities.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--auditor &lt;name&gt;</b></dt> 
<dd>Define the name of the auditor/pentester. When a full name is used, add double quotes, like &quot;Your Name&quot;.</dd> 
<dt><b>--cronjob</b></dt> 
<dd>Perform automatic scan with cron safe options (no colors, no questions, no breaks).</dd> 
<dt><b>--debug</b></dt> 
<dd>Display debug information to screen for troubleshooting purposes.</dd> 
<dt><b>--developer</b></dt> 
<dd>Display detailed information useful for developers when creating tests.</dd> 
<dt><b>--forensics</b></dt> 
<dd>Perform the audit on a running or mounted system (see --rootdir)</dd> 
<dt><b>--help</b></dt> 
<dd>Show available commands and most-used options.</dd> 
<dt><b>--logfile &lt;/path/to/logfile&gt;</b></dt> 
<dd>Defines location and name of log file, instead of default /var/log/lynis.log.</dd> 
<dt><b>--man</b></dt> 
<dd>Show the man page. Useful for systems that do not have the man page installed.</dd> 
<dt><b>--no-colors</b></dt> 
<dd>Disable colored output.</dd> 
<dt><b>--no-log</b></dt> 
<dd>Redirect all logging information to /dev/null, prevents sensitive information to be written to disk.</dd> 
<dt><b>--no-plugins</b></dt> 
<dd>Do not run any of the enabled plugins.</dd> 
<dt><b>--pentest</b></dt> 
<dd>Run a non-privileged scan, usually used for penetration testing. Some of the tests will be skipped if they require root permissions.</dd> 
<dt><b>--plugin-dir &lt;/path/to/plugins&gt;</b></dt> 
<dd>Define location where plugins can be found.</dd> 
<dt><b>--profile &lt;file&gt;</b></dt> 
<dd>Provide alternative profile to perform the scan.</dd> 
<dt><b>--quick (-Q)</b></dt> 
<dd>Do a quick scan (default: don't wait for user input).</dd> 
<dt><b>--quiet (-q)</b></dt> 
<dd>Run quietly and do not show anything to the screen. Will also enable quick mode.</dd> 
<dt><b>--report-file &lt;file&gt;</b></dt> 
<dd>Provide an alternative name for report file.</dd> 
<dt><b>--reverse-colors</b></dt> 
<dd>Optimize screen output for light backgrounds.</dd> 
<dt><b>--tests TEST-IDs</b></dt> 
<dd>Only run the specific test(s). When using multiple tests, add quotes around the line.</dd> 
<dt><b>--tests-from-category &lt;category&gt;</b></dt> 
<dd>Tests are only performed if they belong to the defined category. Use the command  'show categories' to determine all valid options.</dd> 
<dt><b>--tests-from-group &lt;group&gt;</b></dt> 
<dd>Similar to --tests-from-category. Only perform tests from a particular group. Use 'show groups' to determine valid options.</dd> 
<dt><b>--use-cwd</b></dt> 
<dd>Run from the current working directory.</dd> 
<dt><b>--upload</b></dt> 
<dd>Upload data to Lynis Enterprise server (profile option: upload=yes).</dd> 
<dt><b>--verbose</b></dt> 
<dd>Show more details on screen, such as components that could not found. These details are hidden by default.</dd> 
<dt><b>--wait</b></dt> 
<dd>Wait for user to continue. This adds a break after each section (opposed of --quick).</dd> 
<dt><b>--warnings-only</b></dt> 
<dd>Run quietly, except show warnings.</dd>
</dl>
<p>Multiple parameters are allowed, though some parameters can only be used together with others. When running Lynis without any parameters, help will be shown and the program will exit.</p> <h2>HELPERS</h2>
<p>Lynis has special helpers to do certain tasks. This way the framework of Lynis is used, while at the same time storing most of the functionality in a separated file. This speeds up execution and keeps the code clean.</p>

<dl> 
<dt>audit</dt> 
<dd>Run audit on the system or on other targets</dd> 
<dt>configure &lt;parameter&gt;</dt> 
<dd>Change or add settings to the config file</dd> 
<dt>generate &lt;parameter&gt;</dt> 
<dd>Generate specific details such as host IDs</dd> 
<dt>show &lt;parameter&gt;</dt> 
<dd>Show information, such as configuration and paths</dd> 
<dt>update &lt;parameter&gt;</dt> 
<dd>Perform activities regarding updating</dd>
</dl>
<p>To use a helper, run 'lynis' followed by the helper name.</p>
 <h2>EXIT CODES</h2>
<p>Lynis uses exit codes to signal any invoking script. Currently the following codes are used:</p>
<dl> 
<dt>0</dt> 
<dd>Program exited normally</dd> 
<dt>1</dt> 
<dd>Fatal error</dd> 
<dt>64</dt> 
<dd>An unknown parameter is used, or incomplete</dd> 
<dt>65</dt> 
<dd>Incorrect data encountered</dd> 
<dt>66</dt> 
<dd>Can't open file or directory</dd> 
<dt>78</dt> 
<dd>Lynis found 1 or more warnings or configurations errors (with error-on-warnings=yes)  </dd>
</dl> <h2>BUGS</h2>
<p>Bugs can be reported via GitHub at https://github.com/CISOfy/lynis or via support@cisofy.com</p>
 <h2>DOCUMENTATION</h2>
<p>Supporting documentation can be found via https://cisofy.com/support/</p>
 <h2>LICENSING</h2>
<p>Lynis is licensed as GPLv3. The tool was created by Michael Boelen in 2007. Since 2013 its development has been taken over by CISOfy under the management of Michael Boelen. Plugins may have a different license.</p>
 <h2>CONTACT INFORMATION</h2>
<p>Support requests and project related questions can be addressed via e-mail: lynis-dev@cisofy.com.</p>

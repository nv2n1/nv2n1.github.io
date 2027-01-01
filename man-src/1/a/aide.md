---

title: "aide(1)"
name: "aide"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aide/"
description: "aide – Advanced Intrusion Detection Environment"
---

<p><b>aide</b> - Advanced Intrusion Detection Environment</p> <h2>SYNOPSIS</h2>
<pre><code>aide [parameters] command</code></pre><h2>DESCRIPTION</h2>
<p><b>AIDE</b> is an intrusion detection system for checking the integrity of files.</p>
 <h2>COMMANDS</h2>
<dl> 
<dt>--check, -C</dt> 
<dd>Checks the database for inconsistencies. You must have an initialized database to do this. This is also the default command. Without any command <b>aide</b> does a check.</dd> 
<dt>--init, -i</dt> 
<dd>Initialize the database. You must initialize a database and move it to the appropriate place (see <b>database_in</b> config option) before you can use the --check command.</dd> 
<dt>--dry-init, -n (added in AIDE v0.17)</dt> 
<dd>Traverse the file system, match each file against the rule tree and report to stdout. <p>Neither reports nor the database are written in this mode.</p> <p>To change the log level in this mode please use the <b>--log-level</b> command line parameter.</p> <p>In this mode aide exits with status 0.</p>  </dd> 
<dt>--update, -u</dt> 
<dd>Checks the database and updates the database non-interactively. The input and output databases must be different.</dd> 
<dt>--compare, -E</dt> 
<dd>Compares two databases. They must be defined in config file with database=&lt;url&gt; and database_new=&lt;url&gt;.</dd> 
<dt>--list (added in AIDE v0.19)</dt> 
<dd>List the entries of the database in human readable format (analogous to the detailed report output of new files). Note that the checksums are base16 encoded.</dd> 
<dt>--config-check, -D</dt> 
<dd>Stops after reading in the configuration file. Any errors will be reported. To change the log level in this mode please use the <b>--log-level</b> command line parameter.</dd> 
<dt>--path-check=<i>file_type</i>[=<i>file_system_type</i>]:<i>path</i>, -p <i>file_type</i>[=<i>file_system_type</i>]:<i>path</i> (added in AIDE v0.17)</dt> 
<dd>Read configuration and match provided file_type, optionally file system type (added in AIDE v0.19, Linux only) and path against rule tree. <p>The path is independent of what is in the actual file system and needs to be absolute. See RESTRICTED RULES section in aide.conf (5) for supported file types and file system types.</p> <p>Please note that the specified file system type is only applied to the file and not to the parent directories of the path. If a restricted rule cannot be matched against a parent directory due to the missing file system type aide raises a warning.</p> <p>To change the log level in this mode please use the <b>--log-level</b> command line parameter.</p> <p>In this mode aide exits with status 0 if the file would be added to the tree, 1 if not and 2 if the file does not match the specified limit.</p>  </dd>
</dl> <h2>PARAMETERS</h2>
<dl> 
<dt>--config=<b>configfile</b> , -c <b>configfile</b></dt> 
<dd>Configuration is read from file <b>configfile</b> (see <b>--version</b> output for default value). Use '-' for stdin.</dd> 
<dt>--limit=<b>REGEX</b> , -l <b>REGEX</b> (added in AIDE v0.16)</dt> 
<dd>Limit command to entries matching REGEX. Note that the REGEX only matches at the first position.  </dd>
</dl>
<p><b>Example</b></p><p>Only check and update the database entries matching /etc (i.e. the /etc directory) while leaving all other entries unchecked and unchanged:</p> <pre>aide --update --limit /etc</pre> 
<dl> 
<dt>--before=&quot;<b>configparameters</b>&quot; , -B &quot;<b>configparameters</b>&quot;</dt> 
<dd>These <b>configparameters</b> are handled before the reading of the configuration file. See aide.conf (5) for more details on what to put here.</dd> 
<dt>--after=&quot;<b>configparameters</b>&quot; , -A &quot;<b>configparameters</b>&quot;</dt> 
<dd>These <b>configparameters</b> are handled after the reading of the configuration file. See aide.conf (5) for more details on what to put here.</dd> 
<dt>--log-level=<b>log_level</b>,-L<b>log_level</b> (added in AIDE v0.17)</dt> 
<dd>The log level to use (see aide.conf (5) for available log levels and more details). This overwrites the log_level value set in any configuration file.</dd> 
<dt>--verbose=<b>verbosity_level</b>,-V<b>verbosity_level</b> (REMOVED in AIDE v0.17)</dt> 
<dd>Removed, use <b>log_level</b> and <b>report_level</b> config options instead (see aide.conf (5) for details).</dd> 
<dt>--report=<b>reporter</b>,-r <b>reporter</b> (REMOVED in AIDE v0.17)</dt> 
<dd>Removed, use <b>report_url</b> config option instead (see aide.conf (5) for details).</dd> 
<dt>--workers=<b>WORKERS</b> , -W <b>WORKERS</b> (added in AIDE v0.18)</dt> 
<dd>Specifies the number of workers (see aide.conf (5) for details). This overwrites the num_workers value set in any configuration file.</dd> 
<dt>--no-progress (added in AIDE v0.19)</dt> 
<dd>Turn progress off explicitly. By default progress is shown if standard error is connected to a terminal.</dd> 
<dt>--no-color (added in AIDE v0.19)</dt> 
<dd>Turn colored log output off explicitly. By default colored log output is enabled if standard error is connected to a terminal.</dd> 
<dt>--version,-v</dt> 
<dd>Print version information and exit.</dd> 
<dt>--help,-h</dt> 
<dd>Prints out the standard help message.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>Normally, the exit status is 0 if no errors occurred. Except when the <b>--check</b>, <b>--compare</b> or <b>--update</b> command was requested, in which case the exit status is defined as:</p>
<dl> 
<dt>1 * (new files reported?) +</dt> 
 
<dt>2 * (removed files reported?) +</dt> 
 
<dt>4 * (changed files reported?)</dt> 

</dl>
<p>Since those three cases can occur together, the respective error codes are added. For example, if there are new files and removed files reported, the exit status will be 1 + 2 = 3.</p>
<p>Additionally, the following exit codes are defined for generic error conditions:</p>
<dl> 
<dt>14 Writing error</dt> 
 
<dt>15 Invalid argument error</dt> 
 
<dt>16 Unimplemented function error</dt> 
 
<dt>17 Configuration error</dt> 
 
<dt>18 IO error</dt> 
 
<dt>19 Version mismatch error</dt> 
 
<dt>20 EXEC error</dt> 
 
<dt>21 File lock error</dt> 
 
<dt>22 Memory allocation error</dt> 
 
<dt>23 Thread error</dt> 
 
<dt>24 Database error</dt> 
 
<dt>25 received SIGINT, SIGTERM or SIGHUP</dt> 

</dl> <h2>SIGNAL HANDLING</h2>
<dl> 
<dt><b>SIGINT</b>, <b>SIGTERM</b>, <b>SIGHUP</b></dt> 
<dd> <p>Remove an incompletely written database (only if database file was created by aide) and exit (code 25).</p>  </dd> 
<dt><b>SIGUSR1</b></dt> 
<dd> <p>Toggle the log_level between current and debug level.</p> <p><b>SIGUSR1</b> is only handled after config parsing.</p>  </dd> 
<dt><b>SIGWINCH</b></dt> 
<dd> <p>Resize the progress bar (if enabled).</p>  </dd>
</dl> <h2>NOTES</h2>
<dl> 
<dt>Checksum encoding</dt> 
<dd> <p>The checksums in the database and in the output are by default base64 encoded (see also report_base16 option). To decode them you can use the following shell command:</p> <p>echo &lt;encoded_checksum&gt; | base64 -d | hexdump -v -e '32/1 &quot;%02x&quot; &quot;\n&quot;'</p>  </dd> 
<dt>Control characters</dt> 
<dd> <p>Control characters (00-31 and 127) are always escaped in log and plain report output. They are escaped by a literal backslash (\) followed by exactly 3 digits representing the character in octal notation (e.g. a newline is output as &quot;<b>\012</b>&quot;). A literal backslash is not escaped unless it is followed by 3 digits (0-9), in this case the literal backslash is escaped as &quot;<b>\134</b>&quot;. Reports in JSON format are escaped according to the JSON specs (e.g. a newline is output as &quot;<b>\b</b>&quot; or an escape (<b>ESC</b>) is output as &quot;<b>\u001b</b>&quot;)</p>  </dd>
</dl> <h2>FILES</h2>
<p>See <b>--version</b> output for the default <b>config file</b> and the default <b>database_in</b> and <b>database_out</b> config values.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-aide-conf/">aide.conf</a></b>(5)</p> <h2>BUGS</h2>
<p>There are probably bugs in this release. Please report them at https://github.com/aide/aide/issues .</p> <h2>DISCLAIMER</h2>
<p>All trademarks are the property of their respective owners. No animals were harmed while making this webpage or this piece of software. Although some pizza delivery guy's feelings were hurt.</p>

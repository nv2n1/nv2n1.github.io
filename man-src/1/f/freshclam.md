---

title: "freshclam(1)"
name: "freshclam"
section: "1"
letter: "f"
url: "/docs/linux/man/1-freshclam/"
description: "freshclam – update virus databases"
---

<p> freshclam &#8211; update virus databases</p>
<h2>SYNOPSIS</h2>
<p> freshclam [options]</p>
<h2>DESCRIPTION</h2>
<p> freshclam is a virus database update tool for ClamAV.</p>
<h2>OPTIONS</h2>
<p> Freshclam reads its configuration from freshclam.conf. The settings can be overwritten with command line options.</p>
<dl>
<dt><code>-h, --help</code></dt>
<dd> Output help information and exit.</dd>
<dt><code>-V, --version</code></dt>
<dd> Print version number and exit.</dd>
<dt><code>-v, --verbose</code></dt>
<dd> Be verbose. This option causes freshclam to print much additional information.</dd>
<dt><code>--debug</code></dt>
<dd> Enable debug messages from LibClamAV.</dd>
<dt><code>--quiet</code></dt>
<dd> Be quiet &#8211; output only error messages.</dd>
<dt><code>--no-warnings</code></dt>
<dd> Don&#8217;t print and log warnings.</dd>
<dt><code>--stdout</code></dt>
<dd> Write all messages to stdout.</dd>
<dt><code>--config-file=FILE</dt>
<dd> Read configuration from FILE.</dd>
<dt>-l FILE, --log=FILE</code></dt>
<dd> Log report to FILE.</dd>
<dt><code>-d, --daemon</code></dt>
<dd> Run in a daemon mode. Defaults to 12 checks per day unless otherwise specified by &#8211;checks or freshclam.conf.</dd>
<dt><code>-p FILE, --pid=FILE</code></dt>
<dd> Write daemon&#8217;s pid to FILE.</dd>
<dt><code>-u USER, --user USER</code></dt>
<dd> Run as USER. By default (when started by root) freshclam drops privileges and operates as the &#8221; user.</dd>
<dt><code>--no-dns</code></dt>
<dd> This option forces old non-DNS verification method (without a TTL delay).</dd>
<dt><code>-c #n, --checks=#n</code></dt>
<dd> Check #n times per day for a new database. #n must be between 1 and 50.</dd>
<dt><code>--datadir=DIRECTORY</code></dt>
<dd> Install new database in DIRECTORY. The directory must be writable for the &#8221; user or unprivileged user running freshclam.</dd>
<dt><code>--daemon-notify=/path/to/clamd.conf</code></dt>
<dd> Notify the daemon about the new database. By default it reads a hardcoded config file but you can use a different one. Both local and TCP sockets are supported.</dd>
<dt><code>-a IP, --local-address=IP</code></dt>
<dd> Use (local) IP for HTTP downloads. Useful for multi-homed systems. If binding fails for whatever reason, a warning is issued and freshclam behaves like without this flag.</dd>
<dt><code>--on-update-execute=COMMAND</code></dt>
<dd> Execute COMMAND after successful update.</dd>
<dt><code>--on-error-execute=COMMAND</code></dt>
<dd> Execute COMMAND if error occurred. Remember, that virus database freshness is the most important thing in anti-virus system. With this option freshclam can alert you (eg. send SMS) when something is going wrong.</dd>
<dt><code>--on-outdated-execute=COMMAND</code></dt>
<dd> Execute COMMAND when freshclam reports outdated version. In the command string %v will be replaced by the new version number.</dd>
<dt><code>--list-mirrors</code></dt>
<dd> Print mirror details from mirrors.dat (cache file for the mirror manager).</dd>
<dt><code>--submit-stats[=/path/to/clamd.conf]</code></dt>
<dd> Upload detection statistics to the ClamAV Project (see <a href="/docs/linux/man/5-freshclam-conf/">freshclam.conf</a>(5):SubmitDetectionStats for more details). No database update will be performed. This option only works in the interactive mode.</dd>
<dt><code>--update-db=DBNAME</code></dt>
<dd> With this option you can limit updates to a subset of database files. The DBNAME should be &quot;main&quot;, &quot;daily&quot;, &quot;bytecode&quot;, &quot;safebrowsing&quot; or one of the 3rd party database names. This option can be used multiple times and only works with the official and 3rd party databases distrubuted through the ClamAV mirrors, your custom databases (specified with DatabaseCustomURL in freshclam.conf) will not be ignored.</dd>
<dt><code>--enable-stats</code></dt>
<dd> Enable submission of statistical data.</dd>
<dt><code>--stats-host-id=UUID</code></dt>
<dd> HostID in the form of an UUID to use when submitting statistical information.</dd></dl>
<h2>EXAMPLES</h2>
<dl>
<dt>(0) Download database to default directory:</dt>
<dd>
<p> <code>freshclam</code></p>
</dd><dt>(1) Download database to current directory:</dt>
<dd>
<p> <code>freshclam --datadir=.</code></p>
</dd><dt>(2) Run as a daemon and check 2 times per day for new database:</dt>
<dd>
<p> <code>freshclam -d -c 2</code></dd></dl>
<h2>RETURN CODES</h2>
<p> Some return codes of freshclam can be overwritten with a built-in command EXIT_n which can be passed to &#8211;on-*-execute, eg. &#8211;on-update-execute=EXIT_1 will force freshclam to always return 1 after successful database update.</p>
<dl>
<dt>0 : Database is up-to-date or successfully updated.</dt>
<dt>40: Unknown option passed.</dt>
<dt>50: Can&#8217;t change directory.</dt>
<dt>51: Can&#8217;t check MD5 sum.</dt>
<dt>52: Connection (network) problem.</dt>
<dt>53: Can&#8217;t unlink file.</dt>
<dt>54: MD5 or digital signature verification error.</dt>
<dt>55: Error reading file.</dt>
<dt>56: Config file error.</dt>
<dt>57: Can&#8217;t create new file.</dt>
<dt>58: Can&#8217;t read database from remote server.</dt>
<dt>59: Mirrors are not fully synchronized (try again later).</dt>
<dt>60: Can&#8217;t get information about &#8221; user from /etc/passwd.</dt>
<dt>61: Can&#8217;t drop privileges.</dt>
<dt>62: Can&#8217;t initialize logger.</dt>
</dl>
<h2>FILES</h2>
<p> /etc/freshclam.conf</p>
<h2>CREDITS</h2>
<p> Please check the full documentation for credits.</p>
<h2>AUTHOR</h2>
<p> Tomasz Kojm &lt;tkojm [at] clamav.net&gt;, Kevin Lin &lt;klin [at] sourcefire.com&gt;</p>
<h2>SEE ALSO</h2>
<p> <a href="/docs/linux/man/5-freshclam-conf/">freshclam.conf</a>(5), <a href="/docs/linux/man/8-clamd/">clamd</a>(8), <a href="/docs/linux/man/5-clamd-conf/">clamd.conf</a>(5), <a href="/docs/linux/man/1-clamscan/">clamscan</a>(1) </p>

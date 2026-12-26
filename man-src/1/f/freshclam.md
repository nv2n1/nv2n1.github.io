---

title: "freshclam(1)"
name: "freshclam"
section: "1"
letter: "f"
url: "/docs/linux/man/1-freshclam/"
description: "freshclam – update virus databases"
---

<p>freshclam – update virus databases</p> <h2>SYNOPSIS</h2>
<pre><code>freshclam [options]</code></pre><h2>DESCRIPTION</h2>
<p>freshclam is a virus database update tool for ClamAV.</p> <h2>OPTIONS</h2>
<p>FreshClam reads its configuration from freshclam.conf. The settings can be overwritten with command line options.</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Output help information and exit.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print version number and exit.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Be verbose. This option causes freshclam to print much additional information.</dd> 
<dt><b>--debug</b></dt> 
<dd>Enable debug messages from LibClamAV.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Be quiet - output only error messages.</dd> 
<dt><b>--no-warnings</b></dt> 
<dd>Don't print and log warnings.</dd> 
<dt><b>--stdout</b></dt> 
<dd>Write all messages to stdout.</dd> 
<dt><b>--show-progress</b></dt> 
<dd>Show download progress percentage.</dd> 
<dt><b>--config-file=FILE</b></dt> 
<dd>Read configuration from FILE.</dd> 
<dt><b>-l FILE, --log=FILE</b></dt> 
<dd>Log report to FILE.</dd> 
<dt><b>-d, --daemon</b></dt> 
<dd>Run in a daemon mode. Defaults to 12 checks per day unless otherwise specified by --checks or freshclam.conf.</dd> 
<dt><b>-p FILE, --pid=FILE</b></dt> 
<dd>Write the daemon's pid to FILE.</dd> 
<dt><b>-F, --foreground</b></dt> 
<dd>Don't fork into background (for use in daemon mode).</dd> 
<dt><b>-u USER, --user USER</b></dt> 
<dd>Run as USER. By default (when started by root) freshclam drops privileges and operates as the 'clamav' user.</dd> 
<dt><b>--no-dns</b></dt> 
<dd>This option forces old non-DNS verification method (without a TTL delay).</dd> 
<dt><b>-c #n, --checks=#n</b></dt> 
<dd>Check #n times per day for a new database. #n must be between 1 and 50.</dd> 
<dt><b>--datadir=DIRECTORY</b></dt> 
<dd>Install new database in DIRECTORY. The directory must be writable for the 'clamav' user or unprivileged user running freshclam, already exist, and be an absolute path.</dd> 
<dt><b>--daemon-notify=/path/to/clamd.conf</b></dt> 
<dd>Notify the daemon about the new database. By default it reads a hardcoded config file but you can use a different one. Both local and TCP sockets are supported.</dd> 
<dt><b>-a IP, --local-address=IP</b></dt> 
<dd>Use (local) IP for HTTP downloads. Useful for multi-homed systems. If binding fails for whatever reason, a warning is issued and freshclam behaves like without this flag.</dd> 
<dt><b>--on-update-execute=COMMAND</b></dt> 
<dd>Execute COMMAND after successful update.</dd> 
<dt><b>--on-error-execute=COMMAND</b></dt> 
<dd>Execute COMMAND if error occurred. Remember, that virus database freshness is the most important thing in anti-virus system. With this option freshclam can alert you (eg. send SMS) when something is going wrong.</dd> 
<dt><b>--on-outdated-execute=COMMAND</b></dt> 
<dd>Execute COMMAND when freshclam reports outdated version. In the command string %v will be replaced by the new version number.</dd> 
<dt><b>--update-db=DBNAME</b></dt> 
<dd>With this option you can limit updates to a subset of database files. The DBNAME should be &quot;main&quot;, &quot;daily&quot;, &quot;bytecode&quot;, &quot;safebrowsing&quot; or one of the 3rd party database names. This option can be used multiple times and only works with the official and 3rd party databases distributed through the ClamAV mirrors, your custom databases (specified with DatabaseCustomURL in freshclam.conf) will not be ignored.  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>freshclam uses the following environment variables:</p>
<dl> 
<dt><b>CURL_CA_BUNDLE</b></dt> 
<dd>(Linux/Unix only, excluding macOS) May be set to the path of a file (bundle) containing one or more CA certificates. This will override the default openssl certificate path.</dd> 
<dt><b>FRESHCLAM_CLIENT_CERT</b></dt> 
<dd>May be set to the path of a file (PEM) containing the client certificate. This may be used for client authentication.</dd> 
<dt><b>FRESHCLAM_CLIENT_KEY</b></dt> 
<dd>May be set to the path of a file (PEM) containing the client private key. This is required if FRESHCLAM_CLIENT_CERT is set.</dd> 
<dt><b>FRESHCLAM_CLIENT_KEY_PASSWD</b></dt> 
<dd>May be set to a password for the client key PEM file. This is required if FRESHCLAM_CLIENT_KEY is set and the PEM file is password protected.</dd> 
<dt><b>CVD_CERTS_DIR</b></dt> 
<dd>Specify a directory containing the root CA cert needed to verify detached CVD digital signatures. If not provided, then freshclam will look in the default directory.  </dd> 
<dt>Note that the CURL_CA_BUNDLE environment variable is also used by the curl command line tool for the same purpose.</dt> 

</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>(0) Download database to default directory:</dt> 
<dd> <p><b>freshclam</b></p> </dd> 
<dt>(1) Download database to current directory:</dt> 
<dd> <p><b>freshclam --datadir=.</b></p> </dd> 
<dt>(2) Run as a daemon and check 2 times per day for new database:</dt> 
<dd> <p><b>freshclam -d -c 2</b></p>  </dd>
</dl> <h2>RETURN CODES</h2>
<p>Some return codes of freshclam can be overwritten with a built-in command EXIT_n which can be passed to --on-*-execute, eg. --on-update-execute=EXIT_1 will force freshclam to always return 1 after successful database update.</p>
<dl> 
<dt>0 : Database is up-to-date or successfully updated.</dt> 
 
<dt>40: Unknown option passed.</dt> 
 
<dt>50: Can't change directory.</dt> 
 
<dt>51: Can't check MD5 sum.</dt> 
 
<dt>52: Connection (network) problem.</dt> 
 
<dt>53: Can't unlink file.</dt> 
 
<dt>54: MD5 or digital signature verification error.</dt> 
 
<dt>55: Error reading file.</dt> 
 
<dt>56: Config file error.</dt> 
 
<dt>57: Can't create new file.</dt> 
 
<dt>58: Can't read database from remote server.</dt> 
 
<dt>59: Mirrors are not fully synchronized (try again later).</dt> 
 
<dt>60: Can't get information about 'clamav' user from /etc/passwd.</dt> 
 
<dt>61: Can't drop privileges.</dt> 
 
<dt>62: Can't initialize logger.</dt> 

</dl> <h2>FILES</h2>
<p>/etc/clamav/freshclam.conf</p> <h2>CREDITS</h2>
<p>Please check the full documentation for credits.</p> <h2>AUTHOR</h2>
<p>Tomasz Kojm &lt;tkojm@clamav.net&gt;, Kevin Lin &lt;klin@sourcefire.com&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-freshclam-conf/">freshclam.conf</a>(5), <a href="/docs/linux/man/8-clamd/">clamd</a>(8), <a href="/docs/linux/man/5-clamd-conf/">clamd.conf</a>(5), <a href="/docs/linux/man/1-clamscan/">clamscan</a>(1)</p>

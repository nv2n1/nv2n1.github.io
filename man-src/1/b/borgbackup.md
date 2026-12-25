---
title: "borgbackup(1)"
name: "borgbackup"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borgbackup/"
description: "borg – deduplicating and encrypting backup tool"
---

<p>borg - deduplicating and encrypting backup tool</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] &lt;command&gt; [options] [arguments]</code></pre><h2>DESCRIPTION</h2>
<p>BorgBackup (short: Borg) is a deduplicating backup program. Optionally, it supports compression and authenticated encryption.</p>
<p>The main goal of Borg is to provide an efficient and secure way to backup data. The data deduplication technique used makes Borg suitable for daily backups since only changes are stored. The authenticated encryption technique makes it suitable for backups to not fully trusted targets.</p>
<p>Borg stores a set of files in an <i>archive</i>. A <i>repository</i> is a collection of <i>archives</i>. The format of repositories is Borg-specific. Borg does not distinguish archives from each other in any way other than their name, it does not matter when or where archives were created (e.g. different hosts).</p> <h2>EXAMPLES</h2> <h3>A step-by-step example</h3> <dl> 
<dt>1.</dt> 
<dd>Before a backup can be made a repository has to be initialized:</dd>
</dl> 
<pre>$ borg init --encryption=repokey /path/to/repo
</pre>
<dl> 
<dt>2.</dt> 
<dd>Backup the <b>~/src</b> and <b>~/Documents</b> directories into an archive called <i>Monday</i>:</dd>
</dl> 
<pre>$ borg create /path/to/repo::Monday ~/src ~/Documents
</pre>
<dl> 
<dt>3.</dt> 
<dd>The next day create a new archive called <i>Tuesday</i>:</dd>
</dl> 
<pre>$ borg create --stats /path/to/repo::Tuesday ~/src ~/Documents
</pre>
<p>This backup will be a lot quicker and a lot smaller since only new never before seen data is stored. The <b>--stats</b> option causes Borg to output statistics about the newly created archive such as the amount of unique data (not shared with other archives):</p> 
<pre>------------------------------------------------------------------------------
Archive name: Tuesday
Archive fingerprint: bd31004d58f51ea06ff735d2e5ac49376901b21d58035f8fb05dbf866566e3c2
Time (start): Tue, 2016-02-16 18:15:11
Time (end):   Tue, 2016-02-16 18:15:11
Duration: 0.19 seconds
Number of files: 127
------------------------------------------------------------------------------
                      Original size      Compressed size    Deduplicated size
This archive:                4.16 MB              4.17 MB             26.78 kB
All archives:                8.33 MB              8.34 MB              4.19 MB
                      Unique chunks         Total chunks
Chunk index:                     132                  261
------------------------------------------------------------------------------
</pre>
<dl> 
<dt>4.</dt> 
<dd>List all archives in the repository:</dd>
</dl> 
<pre>$ borg list /path/to/repo
Monday                               Mon, 2016-02-15 19:14:44
Tuesday                              Tue, 2016-02-16 19:15:11
</pre>
<dl> 
<dt>5.</dt> 
<dd>List the contents of the <i>Monday</i> archive:</dd>
</dl> 
<pre>$ borg list /path/to/repo::Monday
drwxr-xr-x user   group          0 Mon, 2016-02-15 18:22:30 home/user/Documents
-rw-r--r-- user   group       7961 Mon, 2016-02-15 18:22:30 home/user/Documents/Important.doc
...
</pre>
<dl> 
<dt>6.</dt> 
<dd>Restore the <i>Monday</i> archive by extracting the files relative to the current directory:</dd>
</dl> 
<pre>$ borg extract /path/to/repo::Monday
</pre>
<dl> 
<dt>7.</dt> 
<dd>Delete the <i>Monday</i> archive (please note that this does <b>not</b> free repo disk space):</dd>
</dl> 
<pre>$ borg delete /path/to/repo::Monday
</pre>
<dl> 
<dt>8.</dt> 
<dd>Recover disk space by compacting the segment files in the repo:</dd>
</dl> 
<pre>$ borg compact /path/to/repo
</pre>
<p><b>Note:</b></p> <p>Borg is quiet by default (it works on WARNING log level). You can use options like <b>--progress</b> or <b>--list</b> to get specific reports during command execution. You can also add the <b>-v</b> (or <b>--verbose</b> or <b>--info</b>) option to adjust the log level to INFO to get other informational messages.</p><h2>NOTES</h2> <h3>Positional Arguments and Options: Order matters</h3>
<p>Borg only supports taking options (<b>-s</b> and <b>--progress</b> in the example) to the left or right of all positional arguments (<b>repo::archive</b> and <b>path</b> in the example), but not in between them:</p> 
<pre>borg create -s --progress repo::archive path  # good and preferred
borg create repo::archive path -s --progress  # also works
borg create -s repo::archive path --progress  # works, but ugly
borg create repo::archive -s --progress path  # BAD
</pre>
<p>This is due to a problem in the argparse module: &lt;https://bugs.python.org/issue15112&gt;</p> <h3>Repository URLs</h3>
<p><b>Local filesystem</b> (or locally mounted network filesystem):</p>
<p><b>/path/to/repo</b> - filesystem path to repo directory, absolute path</p>
<p><b>path/to/repo</b> - filesystem path to repo directory, relative path</p>
<p>Also, stuff like <b>~/path/to/repo</b> or <b>~other/path/to/repo</b> works (this is expanded by your shell).</p>
<p>Note: you may also prepend a <b>file://</b> to a filesystem path to get URL style.</p>
<p><b>Remote repositories</b> accessed via ssh &lt;user@host&gt;:</p>
<p><b>ssh://user@host:port/path/to/repo</b> - remote repo, absolute path, port can be given</p>
<p><b>user@host:/path/to/repo</b> - remote repo, absolute path, deprecated syntax</p>
<p><b>Remote repositories with relative paths, URL style syntax with port</b>:</p>
<p><b>ssh://user@host:port/./path/to/repo</b> - path relative to current directory</p>
<p><b>ssh://user@host:port/~/path/to/repo</b> - path relative to user's home directory</p>
<p><b>ssh://user@host:port/~other/path/to/repo</b> - path relative to other's home directory (deprecated)</p>
<p><b>Remote repositories with relative paths, deprecated SCP style syntax</b>:</p>
<p><b>user@host:path/to/repo</b> - path relative to current directory</p>
<p><b>user@host:~/path/to/repo</b> - path relative to user's home directory</p>
<p><b>user@host:~other/path/to/repo</b> - path relative to other's home directory</p>
<p>Note: giving <b>user@host:/./path/to/repo</b> or <b>user@host:/~/path/to/repo</b> or <b>user@host:/~other/path/to/repo</b> is also supported, but not required here.</p>
<p>If you frequently need the same repo URL, it is a good idea to set the <b>BORG_REPO</b> environment variable to set a default for the repo URL:</p> 
<pre>export BORG_REPO='ssh://user@host:port/path/to/repo'
</pre>
<p>Then just leave away the repo URL if only a repo URL is needed and you want to use the default - it will be read from BORG_REPO then.</p>
<p>Use <b>::</b> syntax to give the repo URL when syntax requires giving a positional argument for the repo (e.g. <b>borg mount :: /mnt</b>).</p> <h3>Repository / Archive Locations</h3>
<p>Many commands want either a repository (just give the repo URL, see above) or an archive location, which is a repo URL followed by <b>::archive_name</b>.</p>
<p>Archive names must not contain the <b>/</b> (slash) character. For simplicity, maybe also avoid blanks or other characters that have special meaning on the shell or in a filesystem (borg mount will use the archive name as directory name).</p>
<p>If you have set BORG_REPO (see above) and an archive location is needed, use <b>::archive_name</b> - the repo URL part is then read from BORG_REPO.</p> <h3>Logging</h3>
<p>Borg writes all log output to stderr by default. But please note that something showing up on stderr does <i>not</i> indicate an error condition just because it is on stderr. Please check the log levels of the messages and the return code of borg for determining error, warning or success conditions.</p>
<p>If you want to capture the log output to a file, just redirect it:</p> 
<pre>borg create repo::archive myfiles 2&gt;&gt; logfile
</pre>
<p>Custom logging configurations can be implemented via BORG_LOGGING_CONF.</p>
<p>The log level of the builtin logging configuration defaults to WARNING. This is because we want Borg to be mostly silent and only output warnings, errors and critical messages, unless output has been requested by supplying an option that implies output (e.g. <b>--list</b> or <b>--progress</b>).</p>
<p>Log levels: DEBUG &lt; INFO &lt; WARNING &lt; ERROR &lt; CRITICAL</p>
<p>Use <b>--debug</b> to set DEBUG log level - to get debug, info, warning, error and critical level output.</p>
<p>Use <b>--info</b> (or <b>-v</b> or <b>--verbose</b>) to set INFO log level - to get info, warning, error and critical level output.</p>
<p>Use <b>--warning</b> (default) to set WARNING log level - to get warning, error and critical level output.</p>
<p>Use <b>--error</b> to set ERROR log level - to get error and critical level output.</p>
<p>Use <b>--critical</b> to set CRITICAL log level - to get critical level output.</p>
<p>While you can set misc. log levels, do not expect that every command will give different output on different log levels - it's just a possibility.</p>
<p><b>Warning:</b></p> <p>Options <b>--critical</b> and <b>--error</b> are provided for completeness, their usage is not recommended as you might miss important information.</p><h3>Return codes</h3>
<p>Borg can exit with the following return codes (rc):</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Return code</td> <td>Meaning</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0</td> <td>success (logged as INFO)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1</td> <td>generic warning (operation reached its normal end, but there were warnings -- you should check the log, logged as WARNING)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">2</td> <td>generic error (like a fatal error, a local or remote exception, the operation did not reach its normal end, logged as ERROR)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">3..99</td> <td>specific error (enabled by BORG_EXIT_CODES=modern)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">100..127</td> <td>specific warning (enabled by BORG_EXIT_CODES=modern)</td> </tr> <tr> <td style="border-right-style: solid;">128+N</td> <td>killed by signal N (e.g. 137 == kill -9)</td> </tr>
</table>
<p>If you use <b>--show-rc</b>, the return code is also logged at the indicated level as the last log entry.</p>
<p>The modern exit codes (return codes, &quot;rc&quot;) are documented there: <i>msgid</i></p> <h3>Environment Variables</h3>
<p>Borg uses some environment variables for automation:</p> <dl> 
<dt><b>General:</b></dt> 

</dl> <dl> 
<dt><b>BORG_REPO</b></dt> 
<dd>When set, use the value to give the default repository location. If a command needs an archive parameter, you can abbreviate as <b>::archive</b>. If a command needs a repository parameter, you can either leave it away or abbreviate as <b>::</b>, if a positional parameter is required.</dd> 
<dt><b>BORG_PASSPHRASE</b></dt> 
<dd>When set, use the value to answer the passphrase question for encrypted repositories. It is used when a passphrase is needed to access an encrypted repo as well as when a new passphrase should be initially set when initializing an encrypted repo. See also BORG_NEW_PASSPHRASE.</dd> 
<dt><b>BORG_PASSCOMMAND</b></dt> 
<dd>When set, use the standard output of the command (trailing newlines are stripped) to answer the passphrase question for encrypted repositories. It is used when a passphrase is needed to access an encrypted repo as well as when a new passphrase should be initially set when initializing an encrypted repo. Note that the command is executed without a shell. So variables, like <b>$HOME</b> will work, but <b>~</b> won't. If BORG_PASSPHRASE is also set, it takes precedence. See also BORG_NEW_PASSPHRASE.</dd> 
<dt><b>BORG_PASSPHRASE_FD</b></dt> 
<dd>When set, specifies a file descriptor to read a passphrase from. Programs starting borg may choose to open an anonymous pipe and use it to pass a passphrase. This is safer than passing via BORG_PASSPHRASE, because on some systems (e.g. Linux) environment can be examined by other processes. If BORG_PASSPHRASE or BORG_PASSCOMMAND are also set, they take precedence.</dd> 
<dt><b>BORG_NEW_PASSPHRASE</b></dt> 
<dd>When set, use the value to answer the passphrase question when a <b>new</b> passphrase is asked for. This variable is checked first. If it is not set, BORG_PASSPHRASE and BORG_PASSCOMMAND will also be checked. Main usecase for this is to fully automate <b>borg key change-passphrase</b>.</dd> 
<dt><b>BORG_DISPLAY_PASSPHRASE</b></dt> 
<dd>When set, use the value to answer the &quot;display the passphrase for verification&quot; question when defining a new passphrase for encrypted repositories.</dd> 
<dt><b>BORG_EXIT_CODES</b></dt> 
<dd>When set to &quot;modern&quot;, the borg process will return more specific exit codes (rc). Default is &quot;legacy&quot; and returns rc 2 for all errors, 1 for all warnings, 0 for success.</dd> 
<dt><b>BORG_HOST_ID</b></dt> 
<dd>Borg usually computes a host id from the FQDN plus the results of <b>uuid.getnode()</b> (which usually returns a unique id based on the MAC address of the network interface. Except if that MAC happens to be all-zero - in that case it returns a random value, which is not what we want (because it kills automatic stale lock removal). So, if you have a all-zero MAC address or other reasons to better externally control the host id, just set this environment variable to a unique value. If all your FQDNs are unique, you can just use the FQDN. If not, use &lt;fqdn@uniqueid&gt;.</dd> 
<dt><b>BORG_HOSTNAME</b></dt> 
<dd>When set, use this value as the hostname (instead of the auto-detected one), e.g. to run borg on one host, but impersonate another host (see #9651). This affects the hostname stored in newly created archives as well as the <b>{hostname}</b> placeholder.</dd> 
<dt><b>BORG_USERNAME</b></dt> 
<dd>When set, use this value as the username (instead of the auto-detected one), e.g. to run borg as one user, but impersonate another user. This affects the username stored in newly created archives as well as the <b>{user}</b> placeholder.</dd> 
<dt><b>BORG_LOGGING_CONF</b></dt> 
<dd>When set, use the given filename as INI &lt;https://docs.python.org/3/library/logging.config.html#configuration-file-format&gt;-style logging configuration. A basic example conf can be found at <b>docs/misc/logging.conf</b>.</dd> 
<dt><b>BORG_RSH</b></dt> 
<dd>When set, use this command instead of <b>ssh</b>. This can be used to specify ssh options, such as a custom identity file <b>ssh -i /path/to/private/key</b>. See <b>man ssh</b> for other options. Using the <b>--rsh CMD</b> commandline option overrides the environment variable.</dd> 
<dt><b>BORG_REMOTE_PATH</b></dt> 
<dd>When set, use the given path as borg executable on the remote (defaults to &quot;borg&quot; if unset). Using <b>--remote-path PATH</b> commandline option overrides the environment variable.</dd> 
<dt><b>BORG_FILES_CACHE_SUFFIX</b></dt> 
<dd>When set to a value at least one character long, instructs borg to use a specifically named (based on the suffix) alternative files cache. This can be used to avoid loading and saving cache entries for backup sources other than the current sources.</dd> 
<dt><b>BORG_FILES_CACHE_TTL</b></dt> 
<dd>When set to a numeric value, this determines the maximum &quot;time to live&quot; for the files cache entries (default: 20). The files cache is used to quickly determine whether a file is unchanged. The FAQ explains this more detailed in: <i>always_chunking</i></dd> 
<dt><b>BORG_USE_CHUNKS_ARCHIVE</b></dt> 
<dd>When set to no (default: yes), the <b>chunks.archive.d</b> folder will not be used. This reduces disk space usage but slows down cache resyncs.</dd> 
<dt><b>BORG_SHOW_SYSINFO</b></dt> 
<dd>When set to no (default: yes), system information (like OS, Python version, ...) in exceptions is not shown. Please only use for good reasons as it makes issues harder to analyze.</dd> 
<dt><b>BORG_MSGPACK_VERSION_CHECK</b></dt> 
<dd>Controls whether Borg checks the <b>msgpack</b> version. The default is <b>yes</b> (strict check). Set to <b>no</b> to disable the version check and allow any installed <b>msgpack</b> version. Use this at your own risk; malfunctioning or incompatible <b>msgpack</b> versions may cause subtle bugs or repository data corruption.</dd> 
<dt><b>BORG_FUSE_IMPL</b></dt> 
<dd>Choose the lowlevel FUSE implementation borg shall use for <b>borg mount</b>. This is a comma-separated list of implementation names, they are tried in the given order, e.g.:</dd>
</dl> <ul> <li><b>pyfuse3,llfuse</b>: default, first try to load pyfuse3, then try to load llfuse.</li> <li><b>llfuse,pyfuse3</b>: first try to load llfuse, then try to load pyfuse3.</li> <li><b>pyfuse3</b>: only try to load pyfuse3</li> <li><b>llfuse</b>: only try to load llfuse</li> <li><b>none</b>: do not try to load an implementation</li>
</ul>
<dl> 
<dt><b>BORG_SELFTEST</b></dt> 
<dd>This can be used to influence borg's builtin self-tests. The default is to execute the tests at the beginning of each borg command invocation. <p>BORG_SELFTEST=disabled can be used to switch off the tests and rather save some time. Disabling is not recommended for normal borg users, but large scale borg storage providers can use this to optimize production servers after at least doing a one-time test borg (with selftests not disabled) when installing or upgrading machines / OS / borg.</p> </dd> 
<dt><b>BORG_WORKAROUNDS</b></dt> 
<dd>A list of comma separated strings that trigger workarounds in borg, e.g. to work around bugs in other software. <p>Currently known strings are:</p> </dd>
</dl> <dl> 
<dt><b>basesyncfile</b></dt> 
<dd>Use the more simple BaseSyncFile code to avoid issues with sync_file_range. You might need this to run borg on WSL (Windows Subsystem for Linux) or in systemd.nspawn containers on some architectures (e.g. ARM). Using this does not affect data safety, but might result in a more bursty write to disk behaviour (not continuously streaming to disk).</dd> 
<dt><b>retry_erofs</b></dt> 
<dd>Retry opening a file without O_NOATIME if opening a file with O_NOATIME caused EROFS. You will need this to make archives from volume shadow copies in WSL1 (Windows Subsystem for Linux 1).</dd> 
<dt><b>authenticated_no_key</b></dt> 
<dd>Work around a lost passphrase or key for an <b>authenticated</b> mode repository (these are only authenticated, but not encrypted). If the key is missing in the repository config, add <b>key = anything</b> there. <p>This workaround is <b>only</b> for emergencies and <b>only</b> to extract data from an affected repository (read-only access):</p> </dd>
</dl> 
<pre>BORG_WORKAROUNDS=authenticated_no_key borg extract repo::archive
</pre>
<p>After you have extracted all data you need, you MUST delete the repository:</p> 
<pre>BORG_WORKAROUNDS=authenticated_no_key borg delete repo
</pre>
<p>Now you can init a fresh repo. Make sure you do not use the workaround any more.</p>
<dl> 
<dt><b>ignore_invalid_archive_tam</b></dt> 
<dd>Work around invalid archive TAMs created by borg &lt; 1.2.5, see #7791. <p>This workaround likely needs to get used only once when following the upgrade instructions for CVE-2023-36811, see <i>archives_tam_vuln</i>.</p> <p>In normal production operations, this workaround should never be used.</p> </dd>
</dl>
<dl> 
<dt><b>Some automatic &quot;answerers&quot; (if set, they automatically answer confirmation questions):</b></dt> 

</dl> <dl> 
<dt><b>BORG_UNKNOWN_UNENCRYPTED_REPO_ACCESS_IS_OK=no (or =yes)</b></dt> 
<dd>For &quot;Warning: Attempting to access a previously unknown unencrypted repository&quot;</dd> 
<dt><b>BORG_RELOCATED_REPO_ACCESS_IS_OK=no (or =yes)</b></dt> 
<dd>For &quot;Warning: The repository at location ... was previously located at ...&quot;</dd> 
<dt><b>BORG_CHECK_I_KNOW_WHAT_I_AM_DOING=NO (or =YES)</b></dt> 
<dd>For &quot;This is a potentially dangerous function...&quot; (check --repair)</dd> 
<dt><b>BORG_DELETE_I_KNOW_WHAT_I_AM_DOING=NO (or =YES)</b></dt> 
<dd>For &quot;You requested to completely DELETE the repository <i>including</i> all archives it contains:&quot;</dd>
</dl>
<p>Note: answers are case sensitive. setting an invalid answer value might either give the default answer or ask you interactively, depending on whether retries are allowed (they by default are allowed). So please test your scripts interactively before making them a non-interactive script.</p><dl> 
<dt><b>Directories and files:</b></dt> 

</dl> <dl> 
<dt><b>BORG_BASE_DIR</b></dt> 
<dd>Defaults to <b>$HOME</b> or <b>~$USER</b> or <b>~</b> (in that order). If you want to move all borg-specific folders to a custom path at once, all you need to do is to modify <b>BORG_BASE_DIR</b>: the other paths for cache, config etc. will adapt accordingly (assuming you didn't set them to a different custom value).</dd> 
<dt><b>BORG_CACHE_DIR</b></dt> 
<dd>Defaults to <b>$BORG_BASE_DIR/.cache/borg</b>. If <b>BORG_BASE_DIR</b> is not explicitly set while XDG env var &lt;https://specifications.freedesktop.org/basedir-spec/0.6/ar01s03.html&gt; <b>XDG_CACHE_HOME</b> is set, then <b>$XDG_CACHE_HOME/borg</b> is being used instead. This directory contains the local cache and might need a lot of space for dealing with big repositories. Make sure you're aware of the associated security aspects of the cache location: <i>cache_security</i></dd> 
<dt><b>BORG_CONFIG_DIR</b></dt> 
<dd>Defaults to <b>$BORG_BASE_DIR/.config/borg</b>. If <b>BORG_BASE_DIR</b> is not explicitly set while XDG env var &lt;https://specifications.freedesktop.org/basedir-spec/0.6/ar01s03.html&gt; <b>XDG_CONFIG_HOME</b> is set, then <b>$XDG_CONFIG_HOME/borg</b> is being used instead. This directory contains all borg configuration directories, see the FAQ for a security advisory about the data in this directory: <i>home_config_borg</i></dd> 
<dt><b>BORG_SECURITY_DIR</b></dt> 
<dd>Defaults to <b>$BORG_CONFIG_DIR/security</b>. This directory contains information borg uses to track its usage of NONCES (&quot;numbers used once&quot; - usually in encryption context) and other security relevant data.</dd> 
<dt><b>BORG_KEYS_DIR</b></dt> 
<dd>Defaults to <b>$BORG_CONFIG_DIR/keys</b>. This directory contains keys for encrypted repositories.</dd> 
<dt><b>BORG_KEY_FILE</b></dt> 
<dd>When set, use the given path as repository key file. Please note that this is only for rather special applications that externally fully manage the key files:</dd>
</dl> <ul> <li>this setting only applies to the keyfile modes (not to the repokey modes).</li> <li>using a full, absolute path to the key file is recommended.</li> <li>all directories in the given path must exist.</li> <li>this setting forces borg to use the key file at the given location.</li> <li>the key file must either exist (for most commands) or will be created (<b>borg init</b>).</li> <li>you need to give a different path for different repositories.</li> <li>you need to point to the correct key file matching the repository the command will operate on.</li>
</ul>
<dl> 
<dt><b>TMPDIR</b></dt> 
<dd>This is where temporary files are stored (might need a lot of temporary space for some operations), see tempfile &lt;https://docs.python.org/3/library/tempfile.html#tempfile.gettempdir&gt; for details.</dd>
</dl>
<dl> 
<dt><b>Building:</b></dt> 

</dl> <dl> 
<dt><b>BORG_OPENSSL_PREFIX</b></dt> 
<dd>Adds given OpenSSL header file directory to the default locations (setup.py).</dd> 
<dt><b>BORG_LIBLZ4_PREFIX</b></dt> 
<dd>Adds given prefix directory to the default locations. If a 'include/lz4.h' is found Borg will be linked against the system liblz4 instead of a bundled implementation. (setup.py)</dd> 
<dt><b>BORG_LIBZSTD_PREFIX</b></dt> 
<dd>Adds given prefix directory to the default locations. If a 'include/zstd.h' is found Borg will be linked against the system libzstd instead of a bundled implementation. (setup.py)</dd>
</dl>
<p>Please note:</p> <ul> <li>Be very careful when using the &quot;yes&quot; sayers, the warnings with prompt exist for your / your data's security/safety.</li> <li>Also be very careful when putting your passphrase into a script, make sure it has appropriate file permissions (e.g. mode 600, root:root).</li>
</ul><h3>File systems</h3>
<p>We strongly recommend against using Borg (or any other database-like software) on non-journaling file systems like FAT, since it is not possible to assume any consistency in case of power failures (or a sudden disconnect of an external drive or similar failures).</p>
<p>While Borg uses a data store that is resilient against these failures when used on journaling file systems, it is not possible to guarantee this with some hardware -- independent of the software used. We don't know a list of affected hardware.</p>
<p>If you are suspicious whether your Borg repository is still consistent and readable after one of the failures mentioned above occurred, run <b>borg check --verify-data</b> to make sure it is consistent. Requirements for Borg repository file systems</p> <ul> <li>Long file names</li> <li>At least three directory levels with short names</li> <li>Typically, file sizes up to a few hundred MB. Large repositories may require large files (&gt;2 GB).</li> <li>Up to 1000 files per directory.</li> <li><a href="/docs/linux/man/2-rename/">rename</a>(2) / MoveFile(Ex) should work as specified, i.e. on the same file system it should be a move (not a copy) operation, and in case of a directory it should fail if the destination exists and is not an empty directory, since this is used for locking.</li> <li>Hardlinks are needed for <i>borg_upgrade</i> (if <b>--inplace</b> option is not used). Also hardlinks are used for more safe and secure file updating (e.g. of the repo config file), but the code tries to work also if hardlinks are not supported.</li>
</ul><h3>Units</h3>
<p>To display quantities, Borg takes care of respecting the usual conventions of scale. Disk sizes are displayed in decimal &lt;https://en.wikipedia.org/wiki/Decimal&gt;, using powers of ten (so <b>kB</b> means 1000 bytes). For memory usage, binary prefixes &lt;https://en.wikipedia.org/wiki/Binary_prefix&gt; are used, and are indicated using the IEC binary prefixes &lt;https://en.wikipedia.org/wiki/IEC_80000-13#Prefixes_for_binary_multiples&gt;, using powers of two (so <b>KiB</b> means 1024 bytes).</p> <h3>Date and Time</h3>
<p>We format date and time conforming to ISO-8601, that is: YYYY-MM-DD and HH:MM:SS (24h clock).</p>
<p>For more information about that, see: &lt;https://xkcd.com/1179/&gt;</p>
<p>Unless otherwise noted, we display local date and time. Internally, we store and process date and time as UTC.</p> <h3>Resource Usage</h3>
<p>Borg might use a lot of resources depending on the size of the data set it is dealing with.</p>
<p>If one uses Borg in a client/server way (with a ssh: repository), the resource usage occurs in part on the client and in another part on the server.</p>
<p>If one uses Borg as a single process (with a filesystem repo), all the resource usage occurs in that one process, so just add up client + server to get the approximate resource usage.</p> <dl> 
<dt><b>CPU client:</b></dt> 

</dl> <ul> <li><b>borg create:</b> does chunking, hashing, compression, crypto (high CPU usage)</li> <li><b>chunks cache sync:</b> quite heavy on CPU, doing lots of hashtable operations.</li> <li><b>borg extract:</b> crypto, decompression (medium to high CPU usage)</li> <li><b>borg check:</b> similar to extract, but depends on options given.</li> <li><b>borg prune / borg delete archive:</b> low to medium CPU usage</li> <li><b>borg delete repo:</b> done on the server</li>
</ul>
<p>It won't go beyond 100% of 1 core as the code is currently single-threaded. Especially higher zlib and lzma compression levels use significant amounts of CPU cycles. Crypto might be cheap on the CPU (if hardware accelerated) or expensive (if not).</p>
<dl> 
<dt><b>CPU server:</b></dt> 
<dd>It usually doesn't need much CPU, it just deals with the key/value store (repository) and uses the repository index for that. <p>borg check: the repository check computes the checksums of all chunks (medium CPU usage) borg delete repo: low CPU usage</p> </dd> 
<dt><b>CPU (only for client/server operation):</b></dt> 
<dd>When using borg in a client/server way with a &lt;ssh:-type&gt; repo, the ssh processes used for the transport layer will need some CPU on the client and on the server due to the crypto they are doing - esp. if you are pumping big amounts of data.</dd> 
<dt><b>Memory (RAM) client:</b></dt> 
<dd>The chunks index and the files index are read into memory for performance reasons. Might need big amounts of memory (see below). Compression, esp. lzma compression with high levels might need substantial amounts of memory.</dd> 
<dt><b>Memory (RAM) server:</b></dt> 
<dd>The server process will load the repository index into memory. Might need considerable amounts of memory, but less than on the client (see below).</dd> 
<dt><b>Chunks index (client only):</b></dt> 
<dd>Proportional to the amount of data chunks in your repo. Lots of chunks in your repo imply a big chunks index. It is possible to tweak the chunker params (see create options).</dd> 
<dt><b>Files index (client only):</b></dt> 
<dd>Proportional to the amount of files in your last backups. Can be switched off (see create options), but next backup might be much slower if you do. The speed benefit of using the files cache is proportional to file size.</dd> 
<dt><b>Repository index (server only):</b></dt> 
<dd>Proportional to the amount of data chunks in your repo. Lots of chunks in your repo imply a big repository index. It is possible to tweak the chunker params (see create options) to influence the amount of chunks being created.</dd> 
<dt><b>Temporary files (client):</b></dt> 
<dd>Reading data and metadata from a FUSE mounted repository will consume up to the size of all deduplicated, small chunks in the repository. Big chunks won't be locally cached.</dd> 
<dt><b>Temporary files (server):</b></dt> 
<dd>A non-trivial amount of data will be stored on the remote temp directory for each client that connects to it. For some remotes, this can fill the default temporary directory at /tmp. This can be remediated by ensuring the $TMPDIR, $TEMP, or $TMP environment variable is properly set for the sshd process. For some OSes, this can be done just by setting the correct value in the .bashrc (or equivalent login config file for other shells), however in other cases it may be necessary to first enable <b>PermitUserEnvironment yes</b> in your <b>sshd_config</b> file, then add <b>environment=&quot;TMPDIR=/my/big/tmpdir&quot;</b> at the start of the public key to be used in the <b>authorized_hosts</b> file.</dd> 
<dt><b>Cache files (client only):</b></dt> 
<dd>Contains the chunks index and files index (plus a collection of single- archive chunk indexes which might need huge amounts of disk space, depending on archive count and size - see FAQ about how to reduce).</dd> 
<dt><b>Network (only for client/server operation):</b></dt> 
<dd>If your repository is remote, all deduplicated (and optionally compressed/ encrypted) data of course has to go over the connection (<b>ssh://</b> repo url). If you use a locally mounted network filesystem, additionally some copy operations used for transaction support also go over the connection. If you backup multiple sources to one target repository, additional traffic happens for cache resynchronization.</dd>
</dl><h3>Support for file metadata</h3>
<p>Besides regular file and directory structures, Borg can preserve</p> <ul> <li>symlinks (stored as symlink, the symlink is not followed)</li> <li>special files:</li>
</ul> <ul> <li>character and block device files (restored via mknod)</li> <li>FIFOs (&quot;named pipes&quot;)</li> <li>special file <i>contents</i> can be backed up in <b>--read-special</b> mode. By default the metadata to create them with <a href="/docs/linux/man/2-mknod/">mknod</a>(2), mkfifo(2) etc. is stored.</li>
</ul>
<ul> <li>hardlinked regular files, devices, FIFOs (considering all items in the same archive)</li> <li>timestamps in nanosecond precision: mtime, atime, ctime</li> <li>other timestamps: birthtime (on platforms supporting it)</li> <li>permissions:</li>
</ul> <ul> <li>IDs of owning user and owning group</li> <li>names of owning user and owning group (if the IDs can be resolved)</li> <li>Unix Mode/Permissions (u/g/o permissions, suid, sgid, sticky)</li>
</ul>
<p>On some platforms additional features are supported:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Platform</td> <td style="border-right-style: solid;">ACLs [5]</td> <td style="border-right-style: solid;">xattr [6]</td> <td>Flags [7]</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Linux</td> <td style="border-right-style: solid;">Yes</td> <td style="border-right-style: solid;">Yes</td> <td>Yes [1]</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">macOS</td> <td style="border-right-style: solid;">Yes</td> <td style="border-right-style: solid;">Yes</td> <td>Yes (all)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">FreeBSD</td> <td style="border-right-style: solid;">Yes</td> <td style="border-right-style: solid;">Yes</td> <td>Yes (all)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">OpenBSD</td> <td style="border-right-style: solid;">n/a</td> <td style="border-right-style: solid;">n/a</td> <td>Yes (all)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">NetBSD</td> <td style="border-right-style: solid;">n/a</td> <td style="border-right-style: solid;">No [2]</td> <td>Yes (all)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Solaris and derivatives</td> <td style="border-right-style: solid;">No [3]</td> <td style="border-right-style: solid;">No [3]</td> <td>n/a</td> </tr> <tr> <td style="border-right-style: solid;">Windows (cygwin)</td> <td style="border-right-style: solid;">No [4]</td> <td style="border-right-style: solid;">No</td> <td>No</td> </tr>
</table>
<p>Other Unix-like operating systems may work as well, but have not been tested at all.</p>
<p>Note that most of the platform-dependent features also depend on the file system. For example, ntfs-3g on Linux isn't able to convey NTFS ACLs.</p>
<dl> 
<dt>[1]</dt> 
<dd>Only &quot;nodump&quot;, &quot;immutable&quot;, &quot;compressed&quot; and &quot;append&quot; are supported. Feature request #618 for more flags.</dd> 
<dt>[2]</dt> 
<dd>Feature request #1332</dd> 
<dt>[3]</dt> 
<dd>Feature request #1337</dd> 
<dt>[4]</dt> 
<dd>Cygwin tries to map NTFS ACLs to permissions with varying degrees of success.</dd> 
<dt>[5]</dt> 
<dd>The native access control list mechanism of the OS. This normally limits access to non-native ACLs. For example, NTFS ACLs aren't completely accessible on Linux with ntfs-3g.</dd> 
<dt>[6]</dt> 
<dd>extended attributes; key-value pairs attached to a file, mainly used by the OS. This includes resource forks on Mac OS X.</dd> 
<dt>[7]</dt> 
<dd>aka <i>BSD flags</i>. The Linux set of flags [1] is portable across platforms. The BSDs define additional flags.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i>borg-common(1)</i> for common command-line options</p>
<p><i>borg-init(1)</i>, <i>borg-create(1)</i>, <i>borg-mount(1)</i>, <i>borg-extract(1)</i>, <i>borg-list(1)</i>, <i>borg-info(1)</i>, <i>borg-delete(1)</i>, <i>borg-prune(1)</i>, <i>borg-recreate(1)</i></p>
<p><i>borg-compression(1)</i>, <i>borg-patterns(1)</i>, <i>borg-placeholders(1)</i></p> <ul> <li>Main web site &lt;https://www.borgbackup.org/&gt;</li> <li>Releases &lt;https://github.com/borgbackup/borg/releases&gt;</li> <li>Changelog &lt;https://github.com/borgbackup/borg/blob/master/docs/changes.rst&gt;</li> <li>GitHub &lt;https://github.com/borgbackup/borg&gt;</li> <li>Security contact &lt;https://borgbackup.readthedocs.io/en/latest/support.html#security-contact&gt;</li>
</ul><h2>Author</h2>
<p>The Borg Collective</p>
<p>orphan:</p>

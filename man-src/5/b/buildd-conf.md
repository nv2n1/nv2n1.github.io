---
title: "buildd.conf(5)"
name: "buildd-conf"
section: "5"
letter: "b"
url: "/docs/linux/man/5-buildd-conf/"
description: "buildd.conf – configuration file for buildd"
---

<p>buildd.conf – configuration file for buildd</p> <h2>DESCRIPTION</h2>
<p><b>buildd.conf</b> is a Perl script which is sourced by buildd to permit configuration. It is run in a sandbox and restricted to setting a small number of variables, detailed below, which may be set to configure the behaviour of buildd. Each variable has an internal name, shown in all caps, and a perl variable showing the default setting. Note that the internal name is not accessible within buildd.conf; only the variable may be assigned. Also note that some of the defaults are set to be unique for each build, and so some of the defaults shown here are unique to the user and system used to build sbuild, and will be different for your system.</p>
<p>While buildd permits many aspects of its behaviour to be configured, this should not normally be required. The defaults should be adequate for most uses, and should only be changed if you are doing something more advanced, or have specialist requirements.</p> <h2>CONFIGURATION</h2> <h3>Build environment</h3>
<dl> 
<dt><b>PATH</b></dt> 
<dd>STRING type. PATH to set when running dpkg-buildpackage.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--use-snapshot
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$path = '/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:/usr/games';
</p> <h3>Build options</h3>
<dl> 
<dt><b>DISTRIBUTION</b></dt> 
<dd>STRING type. Default distribution. By default, no distribution is defined, and the user must specify it with the -d option. However, a default may be configured here if desired. Users must take care not to upload to the wrong distribution when this option is set, for example experimental packages will be built for upload to unstable when this is not what is required. In unshare mode, this setting controls how the chroot tarball is created as rules like $unshare_mmdebstrap_extra_args and $unshare_mmdebstrap_distro_mangle use the value of the distribution and not the chroot name.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>-d
<br/>
--dist
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$distribution = undef;
</p>
<dl> 
<dt><b>HOST_ARCH</b></dt> 
<dd>STRING type. Host architecture (Arch we are building for)</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--arch
<br/>
--host
</p>

<p>host_arch = ...;
</p>
<dl> 
<dt><b>BUILD_ARCH</b></dt> 
<dd>STRING type. Build architecture (Arch we are building on).</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--arch
<br/>
--build
</p>

<p>build_arch = ...;
</p>
<dl> 
<dt><b>NICE_LEVEL</b></dt> 
<dd>NUMERIC type. Nice level to run sbuild. Dedicated build daemons should not be niced.</dd>
<dd>Default:</dd></dl>

<p>$nice_level = 10;
</p>
<dl> 
<dt><b>DISTRIBUTIONS</b></dt> 
<dd>ARRAY:HASH:SCALAR type. List of distributions that buildd should take packages from</dd>
<dd>Example:</dd></dl>

<p>$distributions = [
<br/> {
<br/> # name of the suite to build (also used to query wanna-build)
<br/> dist_name =&gt; [&quot;unstable&quot;, &quot;testing&quot;],
<br/> <br/> # architecture to be built (will be passed to sbuild and can be
<br/> # used to compute wanna_build_db_name)
<br/> built_architecture =&gt; undef,
<br/> <br/> # host on which wanna-build is run
<br/> wanna_build_ssh_host =&gt; &quot;buildd.debian.org&quot;,
<br/> <br/> # user as who we are going to connect to the host running wanna-build
<br/> wanna_build_ssh_user =&gt; &quot;buildd_arch&quot;,
<br/> <br/> # SSH control socket path for ssh -S option
<br/> wanna_build_ssh_socket =&gt; &quot;&quot;,
<br/> <br/> # Additional SSH options used when connecting
<br/> wanna_build_ssh_options =&gt; [],
<br/> <br/> # database used for wanna-build
<br/> wanna_build_db_name =&gt; &quot;arch/build-db&quot;,
<br/> <br/> # Username to use for wanna-build.
<br/> wanna_build_db_user =&gt; $Buildd::username,
<br/> <br/> # Local queue directory where binaries are stored before uploaded
<br/> # by dupload. You need to configure this directory in
<br/> # @upload_queues to get packages uploaded from there.
<br/> dupload_local_queue_dir =&gt; &quot;upload&quot;,
<br/> <br/> # list of packages which shouldn't be picked up by buildd
<br/> no_auto_build =&gt; [],
<br/> <br/> # list of packages which should only be taken if there absolutely
<br/> # nothing else to do (probably packages included in no_auto_build
<br/> # because they take too long)
<br/> weak_no_auto_build =&gt; [],
<br/> <br/> # regex used to filter out unwanted packages:
<br/> #no_build_regex =&gt; &quot;^(contrib/|non-free/)?non-US/&quot;,
<br/> <br/> # regex used to filter packages to build:
<br/> #build_regex =&gt; &quot;&quot;,
<br/> <br/> # mail addr of buildd admin handling packages from this distribution
<br/> logs_mailed_to =&gt; $admin_mail,
<br/> <br/> # schroot name (or alias) of the chrooted environment to use for
<br/> # building (will be passed to sbuild). sbuild's default is
<br/> # the first of $distribution-$arch-sbuild, $distribution-sbuild,
<br/> # $distribution-$arch and $distribution.
<br/> sbuild_chroot =&gt; undef,
<br/> <br/> }
<br/>
];
</p>

<p>distributions = ...;
</p> <h3>Core options</h3>
<dl> 
<dt><b>BUILD_USER</b></dt> 
<dd>STRING type. Username used for running dpkg-buildpackage. By default the user running sbuild and `sbuild` for the unshare mode is used within the chroot as well but that might allow a process from within the chroot to break out of the chroot by attaching to a process running outside the chroot with eg. gdb and then becoming root inside the chroot through schroot and thus be able to leave the chroot.</dd>
</dl>

<p>build_user = ...;
</p> <h3>Daemon</h3>
<dl> 
<dt><b>DAEMON_LOG_FILE</b></dt> 
<dd>STRING type. Main buildd daemon log file</dd>
</dl>

<p>daemon_log_file = ...;
</p>
<dl> 
<dt><b>DELAY_AFTER_GIVE_BACK</b></dt> 
<dd>NUMERIC type. Time to avoid packages that have automatically been given back by sbuild (in minutes)</dd>
<dd>Default:</dd></dl>

<p>$delay_after_give_back = 480;
</p>
<dl> 
<dt><b>IDLE_SLEEP_TIME</b></dt> 
<dd>NUMERIC type. Time to sleep when idle (in seconds) between wanna-build --list=needs-build calls)</dd>
<dd>Default:</dd></dl>

<p>$idle_sleep_time = 300;
</p>
<dl> 
<dt><b>MAX_SBUILD_FAILS</b></dt> 
<dd>NUMERIC type. Maximum number of times sbuild can fail before sleeping</dd>
<dd>Default:</dd></dl>

<p>$max_sbuild_fails = 2;
</p>
<dl> 
<dt><b>MIN_FREE_SPACE</b></dt> 
<dd>NUMERIC type. Minimum free space (in KiB) on build filesystem</dd>
<dd>Default:</dd></dl>

<p>$min_free_space = 51200;
</p>
<dl> 
<dt><b>NO_DETACH</b></dt> 
<dd>BOOL type. Disable becoming a daemon, for debugging purposes. Set to 1 to stop daemonising, otherwise set to 0 to become a daemon.</dd>
<dd>Default:</dd></dl>

<p>$no_detach = 0;
</p>
<dl> 
<dt><b>PIDFILE</b></dt> 
<dd>STRING type. PID file to identify running daemon.</dd>
</dl>

<p>pidfile = ...;
</p>
<dl> 
<dt><b>SHOULD_BUILD_MSGS</b></dt> 
<dd>BOOL type. Should buildd send &quot;Should I build&quot; messages?</dd>
<dd>Default:</dd></dl>

<p>$should_build_msgs = 1;
</p> <h3>Logging options</h3>
<dl> 
<dt><b>VERBOSE</b></dt> 
<dd>NUMERIC type. Verbose logging level</dd>
<dd>Default:</dd></dl>

<p>$verbose = 0;
</p>
<dl> 
<dt><b>DEBUG</b></dt> 
<dd>NUMERIC type. Debug logging level</dd>
<dd>Default:</dd></dl>

<p>$debug = 0;
</p> <h3>Mail</h3>
<dl> 
<dt><b>ADMIN_MAIL</b></dt> 
<dd>STRING type. email address for admin</dd>
<dd>Default:</dd></dl>

<p>$admin_mail = 'root';
</p>
<dl> 
<dt><b>ERROR_MAIL_WINDOW</b></dt> 
<dd>NUMERIC type. If more than five error mails are received within the specified time (in seconds), do not forward (to avoid possible mail loops)</dd>
<dd>Default:</dd></dl>

<p>$error_mail_window = 28800;
</p>
<dl> 
<dt><b>LOG_QUEUED_MESSAGES</b></dt> 
<dd>BOOL type. Log success messages from upload queue daemon?</dd>
<dd>Default:</dd></dl>

<p>$log_queued_messages = 0;
</p> <h3>Programs</h3>
<dl> 
<dt><b>MAILPROG</b></dt> 
<dd>STRING type. Program to use to send mail</dd>
<dd>Default:</dd></dl>

<p>$mailprog = '/usr/sbin/sendmail';
</p>
<dl> 
<dt><b>APT_GET</b></dt> 
<dd>STRING type. Path to apt-get binary</dd>
<dd>Default:</dd></dl>

<p>$apt_get = 'apt-get';
</p>
<dl> 
<dt><b>DPKG_FILE_SUFFIX</b></dt> 
<dd>STRING type. Value for the sbuild dpkg-file-suffix option, to be passed on to sbuild</dd>
<dd>Default:</dd></dl>

<p>$dpkg_file_suffix = '';
</p>
<dl> 
<dt><b>SUDO</b></dt> 
<dd>STRING type. Path to sudo binary</dd>
<dd>Default:</dd></dl>

<p>$sudo = 'sudo';
</p>
<dl> 
<dt><b>SSH</b></dt> 
<dd>STRING type. Path to ssh binary</dd>
<dd>Default:</dd></dl>

<p>$ssh = 'ssh';
</p> <h3>Uploader</h3>
<dl> 
<dt><b>UPLOAD_QUEUES</b></dt> 
<dd>ARRAY:HASH:SCALAR type. Package upload queues</dd>
<dd>Example:</dd></dl>

<p>$upload_queues = [
<br/> {
<br/> # Local queue directory where binaries are stored before uploaded
<br/> # by dupload.
<br/> dupload_local_queue_dir =&gt; &quot;upload&quot;,
<br/> <br/> # Upload site for buildd-upload to pass to dupload(1); see
<br/> # /etc/dupload.conf for possible values.
<br/> dupload_archive_name =&gt; &quot;debian-ftp&quot;,
<br/> },
<br/> <br/> {
<br/> # Local queue directory where binaries are stored before uploaded
<br/> # by dupload.
<br/> dupload_local_queue_dir =&gt; &quot;upload-security&quot;,
<br/> <br/> # Upload site for buildd-upload to pass to dupload(1); see
<br/> # /etc/dupload.conf for possible values.
<br/> dupload_archive_name =&gt; &quot;debian-ssh-security&quot;,
<br/> }
<br/>
];
</p>

<p>upload_queues = ...;
</p> <h3>Watcher</h3>
<dl> 
<dt><b>BUILD_LOG_KEEP</b></dt> 
<dd>NUMERIC type. Number of days until build logs are archived</dd>
<dd>Default:</dd></dl>

<p>$build_log_keep = 2;
</p>
<dl> 
<dt><b>DAEMON_LOG_KEEP</b></dt> 
<dd>NUMERIC type. Number of days until old daemon logs are archived in a .tar.gz file</dd>
<dd>Default:</dd></dl>

<p>$daemon_log_keep = 7;
</p>
<dl> 
<dt><b>DAEMON_LOG_ROTATE</b></dt> 
<dd>NUMERIC type. Number how many days until daemon logs are rotated (one is kept as daemon.log.old, others are moved to old-logs and gzipped)</dd>
<dd>Default:</dd></dl>

<p>$daemon_log_rotate = 1;
</p>
<dl> 
<dt><b>DAEMON_LOG_SEND</b></dt> 
<dd>BOOL type. email rotated daemon logs to the admin?</dd>
<dd>Default:</dd></dl>

<p>$daemon_log_send = 1;
</p>
<dl> 
<dt><b>NO_WARN_PATTERN</b></dt> 
<dd>STRING type. Don't complain about old files if they match the regexp.</dd>
<dd>Default:</dd></dl>

<p>$no_warn_pattern = '^build/(SKIP|REDO|SBUILD-GIVEN-BACK|buildd\.pid|[^/]*.ssh|chroot-[^/]*|current-[^/]*)$';
</p>
<dl> 
<dt><b>PKG_LOG_KEEP</b></dt> 
<dd>NUMERIC type. Number of days until to package logs are archived</dd>
<dd>Default:</dd></dl>

<p>$pkg_log_keep = 7;
</p>
<dl> 
<dt><b>STATISTICS_MAIL</b></dt> 
<dd>STRING type. email address for statistics summaries</dd>
<dd>Default:</dd></dl>

<p>$statistics_mail = 'root';
</p>
<dl> 
<dt><b>STATISTICS_PERIOD</b></dt> 
<dd>NUMERIC type. Period for statistic summaries (days)</dd>
<dd>Default:</dd></dl>

<p>$statistics_period = 7;
</p>
<dl> 
<dt><b>WARNING_AGE</b></dt> 
<dd>NUMERIC type. Age (in days) after which a warning is issued for files in upload and dirs in build</dd>
<dd>Default:</dd></dl>

<p>$warning_age = 7;
</p> <h3>wanna-build client</h3>
<dl> 
<dt><b>WANNA_BUILD_SSH_USER</b></dt> 
<dd>STRING type. Username for SSH connection</dd>
<dd>Default:</dd></dl>

<p>$wanna_build_ssh_user = '';
</p>
<dl> 
<dt><b>WANNA_BUILD_SSH_HOST</b></dt> 
<dd>STRING type. Host for SSH connection</dd>
<dd>Default:</dd></dl>

<p>$wanna_build_ssh_host = '';
</p>
<dl> 
<dt><b>WANNA_BUILD_SSH_SOCKET</b></dt> 
<dd>STRING type. Socket for SSH connection</dd>
<dd>Default:</dd></dl>

<p>$wanna_build_ssh_socket = '';
</p>
<dl> 
<dt><b>WANNA_BUILD_SSH_OPTIONS</b></dt> 
<dd>ARRAY:STRING type. SSH options. Note this is an array reference.</dd>
<dd>Default:</dd></dl>

<p>$wanna_build_ssh_options = [];
</p>
<dl> 
<dt><b>WANNA_BUILD_DB_NAME</b></dt> 
<dd>STRING type. Database name</dd>
<dd>Default:</dd></dl>

<p>$wanna_build_db_name = undef;
</p>
<dl> 
<dt><b>WANNA_BUILD_DB_USER</b></dt> 
<dd>STRING type. Database user</dd>
</dl>

<p>wanna_build_db_user = ...;
</p>
<dl> 
<dt><b>BUILT_ARCHITECTURE</b></dt> 
<dd>STRING type. Architecture for database</dd>
</dl>

<p>wanna_build_built_architecture = ...;
</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/buildd/buildd.conf</i></dt> 
<dd>Configuration, maintained by the system administrator. This may be used to override the defaults.</dd> 
<dt><i>~/.builddrc</i></dt> 
<dd>User-specific configuration.</dd>
</dl> <h2>AUTHORS</h2>
<p>Roman Hodek &lt;Roman.Hodek@informatik.uni-erlangen.de&gt;.</p>
<p><b>sbuild</b> is based on debbuild, written by James Troup &lt;james@nocrew.org&gt; and has been modified by</p>
<pre>Ben Collins &lt;bcollins@debian.org&gt;,
Ryan Murray &lt;rmurray@debian.org&gt;,
Francesco Paolo Lovergine &lt;frankie@debian.org&gt;,
Michael Banck &lt;mbanck@debian.org&gt;, and
Roger Leigh &lt;rleigh@debian.org&gt;</pre> <h2>COPYRIGHT</h2>
<pre>Copyright © 1998-2000 Roman Hodek &lt;roman@hodek.net&gt;
Copyright © 1998-1999 James Troup &lt;troup@debian.org&gt;
Copyright © 2003-2006 Ryan Murray &lt;rmurray@debian.org&gt;
Copyright © 2001-2003 Rick Younie &lt;younie@debian.org&gt;
Copyright © 2003-2004 Francesco Paolo Lovergine &lt;frankie@debian.org&gt;
Copyright © 2005      Michael Banck &lt;mbanck@debian.org&gt;
Copyright © 2005-2009 Roger Leigh &lt;rleigh@debian.org&gt;</pre> <h2>SEE ALSO</h2>
<p><b>buildd</b>(1), <b>sbuild</b>(1),</p>

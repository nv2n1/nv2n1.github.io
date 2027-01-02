---
title: "autosuspend.conf(5)"
name: "autosuspend-conf"
section: "5"
letter: "a"
url: "/docs/linux/man/5-autosuspend-conf/"
description: "autosuspend.conf – autosuspend config file Documentation"
---

<p>autosuspend.conf – autosuspend config file Documentation</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/autosuspend.conf</code></pre><h2>GENERAL CONFIGURATION</h2>
<p>Configures the <b>autosuspend</b> daemon.</p> <h3>Configuration file</h3> <h3>Syntax</h3>
<p>The <b>autosuspend</b> configuration file uses INI syntax and needs to be processable by the Python configparser &lt;https://docs.python.org/3/library/configparser.html&gt; module.</p>
<p>A simple configuration file could look like:</p> 
<pre>[general]
interval = 30
idle_time = 900
suspend_cmd = /usr/bin/systemctl suspend
wakeup_cmd = echo {timestamp:.0f} &gt; /sys/class/rtc/rtc0/wakealarm
notify_cmd_wakeup = su myuser -c notify-send -a autosuspend 'Suspending the system. Wake up at {iso}'
notify_cmd_no_wakeup = su myuser -c notify-send -a autosuspend 'Suspending the system.'
[check.Ping]
enabled = false
hosts = 192.168.0.7
[check.RemoteUsers]
class = Users
enabled = true
name = .*
terminal = .*
host = [0-9].*
[wakeup.File]
enabled = True
path = /var/run/autosuspend/wakeup
</pre>
<p>The configuration file consists of a <b>[general]</b> section, which specifies general processing options, and multiple sections of the format <b>[check.*]</b> and <b>[wakeup.*]</b>. These sections describe the activity and wake up checks to execute.</p> <h3>General configuration</h3>
<p>The <b>[general]</b> section contains options controlling the overall behavior of the <b>autosuspend</b> daemon. These are:</p> <dl> 
<dt><b>interval</b></dt> 
<dd>The time to wait after executing all checks in seconds.</dd>
</dl><dl> 
<dt><b>idle_time</b></dt> 
<dd>The required amount of time in seconds with no detected activity before the host will be suspended. Default: 300 seconds</dd>
</dl><dl> 
<dt><b>min_sleep_time</b></dt> 
<dd>The minimal amount of time in seconds the system has to sleep for actually triggering suspension. If a scheduled wake up results in an effective time below this value, the system will not sleep. Default: 1200 seconds</dd>
</dl><dl> 
<dt><b>wakeup_delta</b></dt> 
<dd>Wake up the system this amount of seconds earlier than the time that was determined for an event that requires the system to be up. This value adds a safety margin for the time a the wake up effectively takes. Default: 30 seconds</dd>
</dl><dl> 
<dt><b>suspend_cmd</b></dt> 
<dd>The command to execute in case the host shall be suspended. This line can contain additional command line arguments to the command to execute.</dd>
</dl><dl> 
<dt><b>wakeup_cmd</b></dt> 
<dd>The command to execute for scheduling a wake up of the system. The given string is processed using Python's <b>str.format()</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#str.format&gt; and a format argument called <b>timestamp</b> encodes the UTC timestamp of the planned wake up time (float). Additionally <b>iso</b> can be used to acquire the timestamp in ISO 8601 format.</dd>
</dl><dl> 
<dt><b>notify_cmd_wakeup</b></dt> 
<dd>A command to execute before the system is going to suspend for the purpose of notifying interested clients. This command is only called in case a wake up is scheduled. The given string is processed using Python's <b>str.format()</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#str.format&gt; and a format argument called <b>timestamp</b> encodes the UTC timestamp of the planned wake up time (float). Additionally <b>iso</b> can be used to acquire the timestamp in ISO 8601 format. If empty or not specified, no command will be called.</dd>
</dl><dl> 
<dt><b>notify_cmd_no_wakeup</b></dt> 
<dd>A command to execute before the system is going to suspend for the purpose of notifying interested clients. This command is only called in case NO wake up is scheduled. Hence, no string formatting options are available. If empty or not specified, no command will be called.</dd>
</dl><h3>Activity check configuration</h3>
<p>For each activity check to execute, a section with the name format <b>[check.*]</b> needs to be created. Each check has a name and an executing class which implements the behavior. The fraction of the section name <b>check.</b> determines the name, and in case no class option is given inside the section, also the class which implements the check. In case the <b>class</b> option is specified, the name is completely user-defined and the same check can even be instantiated multiple times with differing names.</p>
<p>For each check, these generic options can be specified:</p> <dl> 
<dt><b>class</b></dt> 
<dd>Name of the class implementing the check. If the name does not contain a dot (<b>.</b>), this is assumed to be one of the checks provided by autosuspend internally. Otherwise, this can be used to pull in third-party checks. If this option is not specified, the section name must represent a valid internal check class.</dd>
</dl><dl> 
<dt><b>enabled</b></dt> 
<dd>Needs to be <b>true</b> for a check to actually execute. <b>false</b> is assumed if not specified.</dd>
</dl><p>Furthermore, each check might have custom options.</p> <h3>Wake up check configuration</h3>
<p>Wake up checks uses the same configuration logic as the previously described activity checks. However, the configuration file sections start with <b>wakeup.</b> instead of <b>check.</b>.</p>
<p>For options of individual checks, please refer to Available activity checks and Available wake up checks.</p> <h2>AVAILABLE ACTIVITY CHECK</h2> <h3>Available activity checks</h3>
<p>The following checks for activity are currently implemented. Each of the is described with its available configuration options and required optional dependencies.</p> <h3>ActiveCalendarEvent</h3>
<p>Checks an online iCalendar &lt;https://tools.ietf.org/html/rfc5545&gt; file for events that are currently running. If so, this indicates activity and prevents suspending the system. Thus, a calendar can be provided with times at which the system should not go to sleep. If this calendar resides on an online service like a groupware it might even be possible to invite the system.</p> <h3>Options</h3> <dl> 
<dt><b>url</b></dt> 
<dd>The URL to query for the iCalendar file</dd>
</dl><dl> 
<dt><b>timeout</b></dt> 
<dd>Timeout for executed requests in seconds. Default: 5.</dd>
</dl><dl> 
<dt><b>username</b></dt> 
<dd>Optional user name to use for authenticating at a server requiring authentication. If used, also a password must be provided.</dd>
</dl><dl> 
<dt><b>password</b></dt> 
<dd>Optional password to use for authenticating at a server requiring authentication. If used, also a user name must be provided.</dd>
</dl><h3>Requirements</h3> <ul> <li>requests &lt;https://pypi.python.org/pypi/requests&gt;</li> <li>icalendar &lt;https://icalendar.readthedocs.io&gt;</li> <li>dateutil &lt;https://dateutil.readthedocs.io&gt;</li> <li>tzlocal &lt;https://pypi.org/project/tzlocal/&gt;</li>
</ul><h3>ActiveConnection</h3>
<p>Checks whether there is currently a client connected to a TCP server at certain ports. Can be used to e.g. block suspending the system in case SSH users are connected or a web server is used by clients.</p> <h3>Options</h3> <dl> 
<dt><b>ports</b></dt> 
<dd>list of comma-separated port numbers</dd>
</dl><h3>Requirements</h3> <h3>ExternalCommand</h3>
<p>Executes an arbitrary command. In case this command returns 0, the system is assumed to be active.</p>
<p>The command is executed as is using shell execution. Beware of malicious commands in obtained configuration files.</p>
<p><b>See also:</b></p> <dl> 
<dt>•</dt> 
<dd>External command scripts for activity detection for a collection of user-provided scripts for some common use cases.</dd>
</dl>
<h3>Options</h3> <dl> 
<dt><b>command</b></dt> 
<dd>The command to execute including all arguments</dd>
</dl><h3>Requirements</h3> <h3>JsonPath</h3>
<p>A generic check which queries a configured URL and expects the reply to contain JSON data. The returned JSON document is checked against a configured JSONPath &lt;https://goessner.net/articles/JsonPath/&gt; expression and in case the expression matches, the system is assumed to be active.</p> <h3>Options</h3> <dl> 
<dt><b>url</b></dt> 
<dd>The URL to query for the XML reply.</dd>
</dl><dl> 
<dt><b>jsonpath</b></dt> 
<dd>The JSONPath &lt;https://goessner.net/articles/JsonPath/&gt; query to execute. In case it returns a result, the system is assumed to be active.</dd>
</dl><dl> 
<dt><b>timeout</b></dt> 
<dd>Timeout for executed requests in seconds. Default: 5.</dd>
</dl><dl> 
<dt><b>username</b></dt> 
<dd>Optional user name to use for authenticating at a server requiring authentication. If used, also a password must be provided.</dd>
</dl><dl> 
<dt><b>password</b></dt> 
<dd>Optional password to use for authenticating at a server requiring authentication. If used, also a user name must be provided.</dd>
</dl><h3>Requirements</h3> <ul> <li>requests &lt;https://pypi.python.org/pypi/requests&gt;</li> <li>jsonpath-ng &lt;https://github.com/h2non/jsonpath-ng&gt;</li>
</ul><h3>Kodi</h3>
<p>Checks whether an instance of Kodi &lt;https://kodi.tv/&gt; is currently playing.</p> <h3>Options</h3> <dl> 
<dt><b>url</b></dt> 
<dd>Base URL of the JSON RPC API of the Kodi instance, default: <b>http://localhost:8080/jsonrpc</b></dd>
</dl><dl> 
<dt><b>timeout</b></dt> 
<dd>Request timeout in seconds, default: <b>5</b></dd>
</dl><dl> 
<dt><b>username</b></dt> 
<dd>Optional user name to use for authenticating at a server requiring authentication. If used, also a password must be provided.</dd>
</dl><dl> 
<dt><b>password</b></dt> 
<dd>Optional password to use for authenticating at a server requiring authentication. If used, also a user name must be provided.</dd>
</dl><dl> 
<dt><b>suspend_while_paused</b></dt> 
<dd>Also suspend the system when media playback is paused instead of only suspending when playback is stopped. Default: <b>false</b></dd>
</dl><h3>Requirements</h3> <dl> 
<dt>•</dt> 
<dd>requests &lt;https://pypi.python.org/pypi/requests&gt;</dd>
</dl><h3>KodiIdleTime</h3>
<p>Checks whether there has been interaction with the Kodi user interface recently. This prevents suspending the system in case someone is currently browsing collections etc. This check is redundant to XIdleTime on systems using an X server, but might be necessary in case Kodi is used standalone. It does not replace the Kodi check, as the idle time is not updated when media is playing.</p> <h3>Options</h3> <dl> 
<dt><b>idle_time</b></dt> 
<dd>Marks the system active in case a user interaction has appeared within the this amount of seconds until now. Default: <b>120</b></dd>
</dl><dl> 
<dt><b>url</b></dt> 
<dd>Base URL of the JSON RPC API of the Kodi instance, default: <b>http://localhost:8080/jsonrpc</b></dd>
</dl><dl> 
<dt><b>timeout</b></dt> 
<dd>Request timeout in seconds, default: <b>5</b></dd>
</dl><dl> 
<dt><b>username</b></dt> 
<dd>Optional user name to use for authenticating at a server requiring authentication. If used, also a password must be provided.</dd>
</dl><dl> 
<dt><b>password</b></dt> 
<dd>Optional password to use for authenticating at a server requiring authentication. If used, also a user name must be provided.</dd>
</dl><h3>Requirements</h3> <dl> 
<dt>•</dt> 
<dd>requests &lt;https://pypi.python.org/pypi/requests&gt;</dd>
</dl><h3>LastLogActivity</h3>
<p>Parses a log file and uses the most recent time contained in the file to determine activity. For this purpose, the log file lines are iterated from the back until a line matching a configurable regular expression is found. This expression is used to extract the contained timestamp in that log line, which is then compared to the current time with an allowed delta. The check only looks at the first line from the back that contains a timestamp. Further lines are ignored. A typical use case for this check would be a web server access log file.</p>
<p>This check supports all date formats that are supported by the dateutil parser &lt;https://dateutil.readthedocs.io/en/stable/parser.html#dateutil.parser.parse&gt;.</p> <h3>Options</h3> <dl> 
<dt><b>log_file</b></dt> 
<dd>path to the log file that should be analyzed</dd>
</dl><dl> 
<dt><b>pattern</b></dt> 
<dd>A regular expression used to determine whether a line of the log file contains a timestamp to look at. The expression must contain exactly one matching group. For instance, <b>^\[(.*)\] .*$</b> might be used to find dates in square brackets at line beginnings.</dd>
</dl><dl> 
<dt><b>minutes</b></dt> 
<dd>The number of minutes to allow log file timestamps to be in the past for detecting activity. If a timestamp is older than <b>&lt;now&gt; - &lt;minutes&gt;</b> no activity is detected. default: 10</dd>
</dl><dl> 
<dt><b>encoding</b></dt> 
<dd>The encoding with which to parse the log file. default: ascii</dd>
</dl><dl> 
<dt><b>timezone</b></dt> 
<dd>The timezone to assume in case a timestamp extracted from the log file has not associated timezone information. Timezones are expressed using the names from the Olson timezone database (e.g. <b>Europe/Berlin</b>). default: <b>UTC</b></dd>
</dl><h3>Requirements</h3> <ul> <li>dateutil &lt;https://dateutil.readthedocs.io&gt;</li> <li>tzdata &lt;https://pypi.org/project/tzdata/:w&gt;</li>
</ul><h3>Load</h3>
<p>Checks whether the system load 5 &lt;https://en.wikipedia.org/wiki/Load_(computing)&gt; is below a certain value.</p> <h3>Options</h3> <dl> 
<dt><b>threshold</b></dt> 
<dd>a float for the maximum allowed load value, default: 2.5</dd>
</dl><h3>Requirements</h3> <h3>LogindSessionsIdle</h3>
<p>Prevents suspending in case <b>IdleHint</b> for one of the running sessions logind &lt;https://www.freedesktop.org/wiki/Software/systemd/logind/&gt; sessions is set to <b>no</b>. Support for setting this hint currently varies greatly across display managers, screen lockers etc. Thus, check exactly whether the hint is set on your system via <b>loginctl show-session</b>.</p> <h3>Options</h3> <dl> 
<dt><b>types</b></dt> 
<dd>A comma-separated list of sessions types to inspect for activity. The check ignores sessions of other types. Default: <b>tty</b>, <b>x11</b>, <b>wayland</b></dd>
</dl><dl> 
<dt><b>states</b></dt> 
<dd>A comma-separated list of session states to inspect. For instance, <b>lingering</b> sessions used for background programs might not be of interest. Default: <b>active</b>, <b>online</b></dd>
</dl><dl> 
<dt><b>classes</b></dt> 
<dd>A comma-separated list of session classes to inspect. For instance, <b>greeter</b> sessions used by greeters such as lightdm might not be of interest. Default: <b>user</b></dd>
</dl><h3>Mpd</h3>
<p>Checks whether an instance of MPD &lt;http://www.musicpd.org/&gt; is currently playing music.</p> <h3>Options</h3> <dl> 
<dt><b>host</b></dt> 
<dd>Host containing the MPD daemon, default: <b>localhost</b></dd>
</dl><dl> 
<dt><b>port</b></dt> 
<dd>Port to connect to the MPD daemon, default: <b>6600</b></dd>
</dl><dl> 
<dt><b>timeout</b></dt> 
<dd>Request timeout in seconds, default: <b>5</b></dd>
</dl><h3>Requirements</h3> <dl> 
<dt>•</dt> 
<dd>python-mpd2 &lt;https://pypi.python.org/pypi/python-mpd2&gt;</dd>
</dl><h3>NetworkBandwidth</h3>
<p>Checks whether more network bandwidth is currently being used than specified. A set of specified interfaces is checked in this regard, each of the individually, based on the average bandwidth on that interface. This average is based on the global checking interval specified in the configuration file via the <b>interval</b> option.</p>
<p><b>Note:</b></p> <p>This check assumes stable network interface names. If this is not the case for your system, consider adding the required udev rules to ensure persistent device names. The Archlinux Wiki page on network configuration &lt;https://wiki.archlinux.org/title/Network_configuration#Change_interface_name&gt; explains the necessary configuration steps.</p><h3>Options</h3> <dl> 
<dt><b>interfaces</b></dt> 
<dd>Comma-separated list of network interfaces to check</dd>
</dl><dl> 
<dt><b>threshold_send &lt;byte/s&gt;</b></dt> 
<dd>If the average sending bandwidth of one of the specified interfaces is above this threshold, then activity is detected. Specified in bytes/s, default: <b>100</b></dd>
</dl><dl> 
<dt><b>threshold_receive &lt;byte/s&gt;</b></dt> 
<dd>If the average receive bandwidth of one of the specified interfaces is above this threshold, then activity is detected. Specified in bytes/s, default: <b>100</b></dd>
</dl><h3>Requirements</h3> <h3>Ping</h3>
<p>Checks whether one or more hosts answer to ICMP requests.</p> <h3>Options</h3> <dl> 
<dt><b>hosts</b></dt> 
<dd>Comma-separated list of host names or IPs.</dd>
</dl><h3>Requirements</h3> <h3>Processes</h3>
<p>If currently running processes match an expression, the suspend will be blocked. You might use this to hinder the system from suspending when for example your rsync runs.</p> <h3>Options</h3> <dl> 
<dt><b>processes</b></dt> 
<dd>list of comma-separated process names to check for</dd>
</dl><h3>Requirements</h3> <h3>Smb</h3>
<p>Any active Samba connection will block suspend.</p> <h3>Options</h3> <dl> 
<dt><b>smbstatus</b></dt> 
<dd>executable needs to be present.</dd>
</dl><h3>Requirements</h3> <h3>Users</h3>
<p>Checks whether a user currently logged in at the system matches several criteria. All provided criteria must match to indicate activity on the host.</p>
<p>To find the applicable values for a given scenario on a system, use the following command:</p> 
<pre>$ python3 -c &quot;import psutil; print(psutil.users())&quot;
[suser(name='someone', terminal='tty7', host='', started=1670269568.0, pid=77179)]
</pre>
<h3>Options</h3>
<p>All regular expressions are applied against the full string. Capturing substrings needs to be explicitly enabled using wildcard matching.</p> <dl> 
<dt><b>name</b></dt> 
<dd>A regular expression specifying which users to capture, default: <b>.*</b>.</dd>
</dl><dl> 
<dt><b>terminal</b></dt> 
<dd>A regular expression specifying the terminal on which the user needs to be logged in, default: <b>.*</b>.</dd>
</dl><dl> 
<dt><b>host</b></dt> 
<dd>A regular expression specifying the host from which a user needs to be logged in. Users logged in locally on the machine are usually reported with an empty string as the host value. In case this check should only match local users, use <b>^$</b> as the value for this option. default: <b>.*</b> (i.e. accept users from any host).</dd>
</dl><h3>Requirements</h3> <h3>XIdleTime</h3>
<p>Checks whether all active local X displays have been idle for a sufficiently long time. Determining which X11 sessions currently exist on a running system is a harder problem than one might expect. Sometimes, the server runs as root, sometimes under the real user, and many other configuration variants exist. Thus, multiple sources for active X serer instances are implemented for this check, each of them having different requirements and limitations. They can be changed using the provided configuration option.</p> <h3>Options</h3> <dl> 
<dt><b>timeout</b></dt> 
<dd>required idle time in seconds</dd>
</dl><dl> 
<dt><b>method</b></dt> 
<dd>The method to use for acquiring running X sessions. Valid options are <b>sockets</b> and <b>logind</b>. The default is <b>sockets</b>.</dd>
</dl> <dl> 
<dt><b><b>sockets</b></b></dt> 
<dd>Uses the X server sockets files found in <b>/tmp/.X11-unix</b>. This method requires that all X server instances run with user permissions and not as root.</dd> 
<dt><b><b>logind</b></b></dt> 
<dd>Uses logind &lt;https://www.freedesktop.org/wiki/Software/systemd/logind/&gt; to obtain the running X server instances. This does not support manually started servers.</dd>
</dl>
<dl> 
<dt><b>ignore_if_process</b></dt> 
<dd>A regular expression to match against the process names executed by each X session owner. In case the use has a running process that matches this expression, the X idle time is ignored and the check continues as if there was no activity. This can be useful in case of processes which inevitably tinker with the idle time.</dd>
</dl><dl> 
<dt><b>ignore_users</b></dt> 
<dd>Do not check sessions of users matching this regular expressions.</dd>
</dl><h3>XPath</h3>
<p>A generic check which queries a configured URL and expects the reply to contain XML data. The returned XML document is checked against a configured XPath &lt;https://www.w3.org/TR/xpath/&gt; expression and in case the expression matches, the system is assumed to be active.</p>
<p>Some common applications and their respective configuration are:</p> <dl> 
<dt><b>tvheadend &lt;https://tvheadend.org/&gt;</b></dt> 
<dd>The required URL for tvheadend &lt;https://tvheadend.org/&gt; is (if running on the same host):</dd>
</dl> 
<pre>http://127.0.0.1:9981/status.xml
</pre>
<p>In case you want to prevent suspending in case there are active subscriptions or recordings, use the following XPath:</p> 
<pre>/currentload/subscriptions[number(.) &gt; 0] | /currentload/recordings/recording/start
</pre>
<p>If you have a permantently running subscriber like Kodi &lt;https://kodi.tv/&gt;, increase the <b>0</b> to <b>1</b>.</p>
<dl> 
<dt><b>Plex &lt;https://www.plex.tv/&gt;</b></dt> 
<dd>For Plex &lt;https://www.plex.tv/&gt;, use the following URL (if running on the same host):</dd>
</dl> 
<pre>http://127.0.0.1:32400/status/sessions/?X-Plex-Token={TOKEN}
</pre>
<p>Where acquiring the token is documented here &lt;https://support.plex.tv/articles/204059436-finding-an-authentication-token-x-plex-token/&gt;.</p>
<p>If suspending should be prevented in case of any activity, this simple XPath &lt;https://www.w3.org/TR/xpath/&gt; expression will suffice:</p> 
<pre>/MediaContainer[@size &gt; 2]
</pre>
<h3>Options</h3> <dl> 
<dt><b>url</b></dt> 
<dd>The URL to query for the XML reply.</dd>
</dl><dl> 
<dt><b>xpath</b></dt> 
<dd>The XPath query to execute. In case it returns a result, the system is assumed to be active.</dd>
</dl><dl> 
<dt><b>timeout</b></dt> 
<dd>Timeout for executed requests in seconds. Default: 5.</dd>
</dl><dl> 
<dt><b>username</b></dt> 
<dd>Optional user name to use for authenticating at a server requiring authentication. If used, also a password must be provided.</dd>
</dl><dl> 
<dt><b>password</b></dt> 
<dd>Optional password to use for authenticating at a server requiring authentication. If used, also a user name must be provided.</dd>
</dl><h3>Requirements</h3> <ul> <li>requests &lt;https://pypi.python.org/pypi/requests&gt;</li> <li>lxml &lt;http://lxml.de/&gt;</li>
</ul><h2>AVAILABLE WAKEUP CHECK</h2> <h3>Available wake up checks</h3>
<p>The following checks for wake up times are currently implemented. Each of the checks is described with its available configuration options and required optional dependencies.</p> <h3>Calendar</h3>
<p>Determines next wake up time from an iCalendar &lt;https://tools.ietf.org/html/rfc5545&gt; file. The next event that starts after the current time is chosen as the next wake up time.</p>
<p>Remember that updates to the calendar can only be reflected in case the system currently running. Changes to the calendar made while the system is sleeping will obviously not trigger an earlier wake up.</p> <h3>Options</h3> <dl> 
<dt><b>url</b></dt> 
<dd>The URL to query for the XML reply.</dd>
</dl><dl> 
<dt><b>username</b></dt> 
<dd>Optional user name to use for authenticating at a server requiring authentication. If used, also a password must be provided.</dd>
</dl><dl> 
<dt><b>password</b></dt> 
<dd>Optional password to use for authenticating at a server requiring authentication. If used, also a user name must be provided.</dd>
</dl><dl> 
<dt><b>xpath</b></dt> 
<dd>The XPath query to execute. Must always return number strings or nothing.</dd>
</dl><dl> 
<dt><b>timeout</b></dt> 
<dd>Timeout for executed requests in seconds. Default: 5.</dd>
</dl><h3>Requirements</h3> <ul> <li>requests &lt;https://pypi.python.org/pypi/requests&gt;</li> <li>icalendar &lt;https://icalendar.readthedocs.io&gt;</li> <li>dateutil &lt;https://dateutil.readthedocs.io&gt;</li> <li>tzlocal &lt;https://pypi.org/project/tzlocal/&gt;</li>
</ul><h3>Command</h3>
<p>Determines the wake up time by calling an external command The command always has to succeed. If something is printed on stdout by the command, this has to be the next wake up time in UTC seconds.</p>
<p>The command is executed as is using shell execution. Beware of malicious commands in obtained configuration files.</p> <h3>Options</h3> <dl> 
<dt><b>command</b></dt> 
<dd>The command to execute including all arguments</dd>
</dl><h3>File</h3>
<p>Determines the wake up time by reading a file from a configured location. The file has to contains the planned wake up time as an int or float in seconds UTC.</p> <h3>Options</h3> <dl> 
<dt><b>path</b></dt> 
<dd>path of the file to read in case it is present</dd>
</dl><h3>Periodic</h3>
<p>Always schedules a wake up at a specified delta from now on. Can be used to let the system wake up every once in a while, for instance, to refresh the calendar used in the Calendar check.</p> <h3>Options</h3> <dl> 
<dt><b>unit</b></dt> 
<dd>A string indicating in which unit the delta is specified. Valid options are: <b>microseconds</b>, <b>milliseconds</b>, <b>seconds</b>, <b>minutes</b>, <b>hours</b>, <b>days</b>, <b>weeks</b>.</dd>
</dl><dl> 
<dt><b>value</b></dt> 
<dd>The value of the delta as an int.</dd>
</dl><h3>SystemdTimer</h3>
<p>Ensures that the system is active when a systemd &lt;https://www.freedesktop.org/wiki/Software/systemd/&gt; timer is scheduled to run next.</p> <h3>Options</h3> <dl> 
<dt><b>match</b></dt> 
<dd>A regular expression selecting the systemd &lt;https://www.freedesktop.org/wiki/Software/systemd/&gt; timers to check. This expression matches against the names of the timer units, for instance <b>logrotate.timer</b>. Use <b>systemctl list-timers</b> to find out which timers exists.</dd>
</dl><h3>XPath</h3>
<p>A generic check which queries a configured URL and expects the reply to contain XML data. The returned XML document is parsed using a configured XPath &lt;https://www.w3.org/TR/xpath/&gt; expression that has to return timestamps UTC (as strings, not elements). These are interpreted as the wake up times. In case multiple entries exist, the soonest one is used.</p> <h3>Options</h3> <dl> 
<dt><b>url</b></dt> 
<dd>The URL to query for the XML reply.</dd>
</dl><dl> 
<dt><b>xpath</b></dt> 
<dd>The XPath query to execute. Must always return number strings or nothing.</dd>
</dl><dl> 
<dt><b>timeout</b></dt> 
<dd>Timeout for executed requests in seconds. Default: 5.</dd>
</dl><dl> 
<dt><b>username</b></dt> 
<dd>Optional user name to use for authenticating at a server requiring authentication. If used, also a password must be provided.</dd>
</dl><dl> 
<dt><b>password</b></dt> 
<dd>Optional password to use for authenticating at a server requiring authentication. If used, also a user name must be provided.</dd>
</dl><h3>XPathDelta</h3>
<p>Comparable to XPath, but expects that the returned results represent the wake up time as a delta to the current time in a configurable unit.</p>
<p>This check can for instance be used for tvheadend &lt;https://tvheadend.org/&gt; with the following expression:</p> 
<pre>//recording/next/text()
</pre>
<h3>Options</h3> <dl> 
<dt><b>url</b></dt> 
<dd>The URL to query for the XML reply.</dd>
</dl><dl> 
<dt><b>username</b></dt> 
<dd>Optional user name to use for authenticating at a server requiring authentication. If used, also a password must be provided.</dd>
</dl><dl> 
<dt><b>password</b></dt> 
<dd>Optional password to use for authenticating at a server requiring authentication. If used, also a user name must be provided.</dd>
</dl><dl> 
<dt><b>xpath</b></dt> 
<dd>The XPath query to execute. Must always return number strings or nothing.</dd>
</dl><dl> 
<dt><b>timeout</b></dt> 
<dd>Timeout for executed requests in seconds. Default: 5.</dd>
</dl><dl> 
<dt><b>unit</b></dt> 
<dd>A string indicating in which unit the delta is specified. Valid options are: <b>microseconds</b>, <b>milliseconds</b>, <b>seconds</b>, <b>minutes</b>, <b>hours</b>, <b>days</b>, <b>weeks</b>. Default: minutes</dd>
</dl><h2>Author</h2>
<p>Johannes Wienke</p> <h2>Copyright</h2>
<p>2017, Johannes Wienke</p>

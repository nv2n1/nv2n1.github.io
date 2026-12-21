---

title: "timedatectl(1)"
name: "timedatectl"
section: "1"
letter: "t"
url: "/docs/linux/man/1-timedatectl/"
description: "timedatectl – Control the system time and date"
---

<p>timedatectl – Control the system time and date</p> <h2>SYNOPSIS</h2>
<pre><code>timedatectl [OPTIONS...] {COMMAND}</code></pre><h2>DESCRIPTION</h2>
<p><b>timedatectl</b> may be used to query and change the system clock and its settings, and enable or disable time synchronization services.</p>
<p>Use <b><a href="/docs/linux/man/1-systemd-firstboot/">systemd-firstboot</a></b>(1) to initialize the system time zone for mounted (but not booted) system images.</p>
<p><b>timedatectl</b> may be used to show the current status of time synchronization services, for example <b>systemd-timesyncd.service</b>(8).</p> <h2>COMMANDS</h2>
<p>The following commands are understood:</p>
<p><b>status</b></p>
<p>Show current settings of the system clock and RTC, including whether network time synchronization is active. If no command is specified, this is the implied default.</p><p>Added in version 195.</p> <p><b>show</b></p>
<p>Show the same information as <b>status</b>, but in machine readable form. This command is intended to be used whenever computer-parsable output is required. Use <b>status</b> if you are looking for formatted human-readable output.</p><p>By default, empty properties are suppressed. Use <b>--all</b> to show those too. To select specific properties to show, use <b>--property=</b>.</p>
<p>Added in version 239.</p> <p><b>set-time [TIME]</b></p>
<p>Set the system clock to the specified timestamp. This will also update the RTC time accordingly. The timestamp may be specified in the format &quot;2012-10-30 18:17:16&quot;. See <b>systemd.time</b>(7) for more details about acceptable timestamp format.</p><p>Added in version 195.</p> <p><b>set-timezone [TIMEZONE]</b></p>
<p>Set the system time zone to the specified value. Available timezones can be listed with <b>list-timezones</b>. If the RTC is configured to be in the local time, this will also update the RTC time. This call will alter the /etc/localtime symlink. See <b><a href="/docs/linux/man/5-localtime/">localtime</a></b>(5) for more information.</p><p>Added in version 195.</p> <p><b>list-timezones</b></p>
<p>List available time zones, one per line. Entries from the list can be set as the system timezone with <b>set-timezone</b>.</p><p>Added in version 195.</p> <p><b>set-local-rtc [BOOL]</b></p>
<p>Takes a boolean argument. If &quot;0&quot;, the system is configured to maintain the RTC in universal time. If &quot;1&quot;, it will maintain the RTC in local time instead. Note that maintaining the RTC in the local timezone is not fully supported and will create various problems with time zone changes and daylight saving adjustments. If at all possible, keep the RTC in UTC mode. Note that invoking this will also synchronize the RTC from the system clock, unless <b>--adjust-system-clock</b> is passed (see above). This command will change the 3rd line of /etc/adjtime, as documented in <b><a href="/docs/linux/man/8-hwclock/">hwclock</a></b>(8).</p><p>Added in version 195.</p> <p><b>set-ntp [BOOL]</b></p>
<p>Takes a boolean argument. Controls whether network time synchronization is active and enabled (if available). If the argument is true, this enables and starts the first existing network synchronization service. If the argument is false, then this disables and stops the known network synchronization services. The way that the list of services is built is described in <b>systemd-timedated.service</b>(8).</p><p>Added in version 195.</p> <h3>systemd-timesyncd Commands</h3>
<p>The following commands are specific to <b>systemd-timesyncd.service</b>(8).</p>
<p><b>timesync-status</b></p>
<p>Show current status of <b>systemd-timesyncd.service</b>(8). If <b>--monitor</b> is specified, then this will monitor the status updates.</p><p>Added in version 239.</p> <p><b>show-timesync</b></p>
<p>Show the same information as <b>timesync-status</b>, but in machine readable form. This command is intended to be used whenever computer-parsable output is required. Use <b>timesync-status</b> if you are looking for formatted human-readable output.</p><p>By default, empty properties are suppressed. Use <b>--all</b> to show those too. To select specific properties to show, use <b>--property=</b>.</p>
<p>Added in version 239.</p> <p><b>ntp-servers </b><b></b><i>INTERFACE</i><b> </b><b></b><i>SERVER</i><b>...</b></p>
<p>Set the interface specific NTP servers. This command can be used only when the interface is managed by <b>systemd-networkd</b>.</p><p>Added in version 243.</p> <p><b>revert </b><b></b><i>INTERFACE</i></p>
<p>Revert the interface specific NTP servers. This command can be used only when the interface is managed by <b>systemd-networkd</b>.</p><p>Added in version 243.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>--adjust-system-clock</b></p>
<p>If <b>set-local-rtc</b> is invoked and this option is passed, the system clock is synchronized from the RTC again, taking the new setting into account. Otherwise, the RTC is synchronized from the system clock.</p><p>Added in version 195.</p> <p><b>--monitor</b></p>
<p>If <b>timesync-status</b> is invoked and this option is passed, then <b>timedatectl</b> monitors the status of <b>systemd-timesyncd.service</b>(8) and updates the outputs. Use Ctrl+C to terminate the monitoring.</p><p>Added in version 239.</p> <p><b>-a</b>, <b>--all</b></p>
<p>When showing properties of <b>systemd-timesyncd.service</b>(8), show all properties regardless of whether they are set or not.</p><p>Added in version 239.</p> <p><b>-p</b>, <b>--property=</b></p>
<p>When showing properties of <b>systemd-timesyncd.service</b>(8), limit display to certain properties as specified as argument. If not specified, all set properties are shown. The argument should be a property name, such as &quot;ServerName&quot;. If specified more than once, all properties with the specified names are shown.</p><p>Added in version 239.</p> <p><b>--value</b></p>
<p>When printing properties with <b>show-timesync</b>, only print the value, and skip the property name and &quot;=&quot;.</p><p>Added in version 239.</p> <p><b>-P</b></p>
<p>Equivalent to <b>--value</b> <b>--property=</b>, i.e. shows the value of the property without the property name or &quot;=&quot;. Note that using <b>-P</b> once will also affect all properties listed with <b>-p</b>/<b>--property=</b>.</p><p>Added in version 256.</p> <p><b>-H</b>, <b>--host=</b></p>
<p>Execute the operation remotely. Specify a hostname, or a username and hostname separated by &quot;@&quot;, to connect to. The hostname may optionally be suffixed by a port ssh is listening on, separated by &quot;:&quot;, and then a container name, separated by &quot;/&quot;, which connects directly to a specific container on the specified host. This will use SSH to talk to the remote machine manager instance. Container names may be enumerated with <b>machinectl -H </b><b></b><i>HOST</i>. Put IPv6 addresses in brackets.</p>
<p><b>-M</b>, <b>--machine=</b></p>
<p>Execute operation on a local container. Specify a container name to connect to, optionally prefixed by a user name to connect as and a separating &quot;@&quot; character. If the special string &quot;.host&quot; is used in place of the container name, a connection to the local system is made (which is useful to connect to a specific user's user bus: &quot;--user --machine=lennart@.host&quot;). If the &quot;@&quot; syntax is not used, the connection is made as root user. If the &quot;@&quot; syntax is used either the left hand side or the right hand side may be omitted (but not both) in which case the local user name and &quot;.host&quot; are implied.</p>
<p><b>--no-ask-password</b></p>
<p>Do not query the user for authentication for privileged operations.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p>
<p><b>--no-pager</b></p>
<p>Do not pipe output into a pager.</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a non-zero failure code otherwise.</p> <h2>ENVIRONMENT</h2>
<p><i>$SYSTEMD_LOG_LEVEL</i></p>
<p>The maximum log level of emitted messages (messages with a higher log level, i.e. less important ones, will be suppressed). Takes a comma-separated list of values. A value may be either one of (in order of decreasing importance) <b>emerg</b>, <b>alert</b>, <b>crit</b>, <b>err</b>, <b>warning</b>, <b>notice</b>, <b>info</b>, <b>debug</b>, or an integer in the range 0...7. See <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) for more information. Each value may optionally be prefixed with one of <b>console</b>, <b>syslog</b>, <b>kmsg</b> or <b>journal</b> followed by a colon to set the maximum log level for that specific log target (e.g. <b>SYSTEMD_LOG_LEVEL=debug,console:info</b> specifies to log at debug level except when logging to the console which should be at info level). Note that the global maximum log level takes priority over any per target maximum log levels.</p>
<p><i>$SYSTEMD_LOG_COLOR</i></p>
<p>A boolean. If true, messages written to the tty will be colored according to priority.</p><p>This setting is only useful when messages are written directly to the terminal, because <b><a href="/docs/linux/man/1-journalctl/">journalctl</a></b>(1) and other tools that display logs will color messages based on the log level on their own.</p> <p><i>$SYSTEMD_LOG_TIME</i></p>
<p>A boolean. If true, console log messages will be prefixed with a timestamp.</p><p>This setting is only useful when messages are written directly to the terminal or a file, because <b><a href="/docs/linux/man/1-journalctl/">journalctl</a></b>(1) and other tools that display logs will attach timestamps based on the entry metadata on their own.</p> <p><i>$SYSTEMD_LOG_LOCATION</i></p>
<p>A boolean. If true, messages will be prefixed with a filename and line number in the source code where the message originates.</p><p>Note that the log location is often attached as metadata to journal entries anyway. Including it directly in the message text can nevertheless be convenient when debugging programs.</p> <p><i>$SYSTEMD_LOG_TID</i></p>
<p>A boolean. If true, messages will be prefixed with the current numerical thread ID (TID).</p><p>Note that the this information is attached as metadata to journal entries anyway. Including it directly in the message text can nevertheless be convenient when debugging programs.</p> <p><i>$SYSTEMD_LOG_TARGET</i></p>
<p>The destination for log messages. One of <b>console</b> (log to the attached tty), <b>console-prefixed</b> (log to the attached tty but with prefixes encoding the log level and &quot;facility&quot;, see <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3), <b>kmsg</b> (log to the kernel circular log buffer), <b>journal</b> (log to the journal), <b>journal-or-kmsg</b> (log to the journal if available, and to kmsg otherwise), <b>auto</b> (determine the appropriate log target automatically, the default), <b>null</b> (disable log output).</p>
<p><i>$SYSTEMD_LOG_RATELIMIT_KMSG</i></p>
<p>Whether to ratelimit kmsg or not. Takes a boolean. Defaults to &quot;true&quot;. If disabled, systemd will not ratelimit messages written to kmsg.</p>
<p><i>$SYSTEMD_PAGER</i>, <i>$PAGER</i></p>
<p>Pager to use when <b>--no-pager</b> is not given. <i>$SYSTEMD_PAGER</i> is used if set; otherwise <i>$PAGER</i> is used. If neither <i>$SYSTEMD_PAGER</i> nor <i>$PAGER</i> are set, a set of well-known pager implementations is tried in turn, including <b><a href="/docs/linux/man/1-less/">less</a></b>(1) and <b><a href="/docs/linux/man/1-more/">more</a></b>(1), until one is found. If no pager implementation is discovered, no pager is invoked. Setting those environment variables to an empty string or the value &quot;cat&quot; is equivalent to passing <b>--no-pager</b>.</p><p>Note: if <i>$SYSTEMD_PAGERSECURE</i> is not set, <i>$SYSTEMD_PAGER</i> and <i>$PAGER</i> can only be used to disable the pager (with &quot;cat&quot; or &quot;&quot;), and are otherwise ignored.</p> <p><i>$SYSTEMD_LESS</i></p>
<p>Override the options passed to <b>less</b> (by default &quot;FRSXMK&quot;).</p><p>Users might want to change two options in particular:</p>
<p><b>K</b></p>
<p>This option instructs the pager to exit immediately when Ctrl+C is pressed. To allow <b>less</b> to handle Ctrl+C itself to switch back to the pager command prompt, unset this option.</p><p>If the value of <i>$SYSTEMD_LESS</i> does not include &quot;K&quot;, and the pager that is invoked is <b>less</b>, Ctrl+C will be ignored by the executable, and needs to be handled by the pager.</p> <p><b>X</b></p>
<p>This option instructs the pager to not send termcap initialization and deinitialization strings to the terminal. It is set by default to allow command output to remain visible in the terminal even after the pager exits. Nevertheless, this prevents some pager functionality from working, in particular paged output cannot be scrolled with the mouse.</p>
<p>Note that setting the regular <i>$LESS</i> environment variable has no effect for <b>less</b> invocations by systemd tools.</p>
<p>See <b><a href="/docs/linux/man/1-less/">less</a></b>(1) for more discussion.</p> <p><i>$SYSTEMD_LESSCHARSET</i></p>
<p>Override the charset passed to <b>less</b> (by default &quot;utf-8&quot;, if the invoking terminal is determined to be UTF-8 compatible).</p><p>Note that setting the regular <i>$LESSCHARSET</i> environment variable has no effect for <b>less</b> invocations by systemd tools.</p> <p><i>$SYSTEMD_PAGERSECURE</i></p>
<p>Common pager commands like <b><a href="/docs/linux/man/1-less/">less</a></b>(1), in addition to &quot;paging&quot;, i.e. scrolling through the output, support opening of or writing to other files and running arbitrary shell commands. When commands are invoked with elevated privileges, for example under <b><a href="/docs/linux/man/8-sudo/">sudo</a></b>(8) or <b><a href="/docs/linux/man/1-pkexec/">pkexec</a></b>(1), the pager becomes a security boundary. Care must be taken that only programs with strictly limited functionality are used as pagers, and unintended interactive features like opening or creation of new files or starting of subprocesses are not allowed. &quot;Secure mode&quot; for the pager may be enabled as described below, <i>if the pager supports that</i> (most pagers are not written in a way that takes this into consideration). It is recommended to either explicitly enable &quot;secure mode&quot; or to completely disable the pager using <b>--no-pager</b> or <i>PAGER=cat</i> when allowing untrusted users to execute commands with elevated privileges.</p><p>This option takes a boolean argument. When set to true, the &quot;secure mode&quot; of the pager is enabled. In &quot;secure mode&quot;, <b>LESSSECURE=1</b> will be set when invoking the pager, which instructs the pager to disable commands that open or create new files or start new subprocesses. Currently only <b><a href="/docs/linux/man/1-less/">less</a></b>(1) is known to understand this variable and implement &quot;secure mode&quot;.</p>
<p>When set to false, no limitation is placed on the pager. Setting <i>SYSTEMD_PAGERSECURE=0</i> or not removing it from the inherited environment may allow the user to invoke arbitrary commands.</p>
<p>When <i>$SYSTEMD_PAGERSECURE</i> is not set, systemd tools attempt to automatically figure out if &quot;secure mode&quot; should be enabled and whether the pager supports it. &quot;Secure mode&quot; is enabled if the effective UID is not the same as the owner of the login session, see <b><a href="/docs/linux/man/2-geteuid/">geteuid</a></b>(2) and <b><a href="/docs/linux/man/3-sd_pid_get_owner_uid/">sd_pid_get_owner_uid</a></b>(3), or when running under <b><a href="/docs/linux/man/8-sudo/">sudo</a></b>(8) or similar tools (<i>$SUDO_UID</i> is set [1]). In those cases, <i>SYSTEMD_PAGERSECURE=1</i> will be set and pagers which are not known to implement &quot;secure mode&quot; will not be used at all. Note that this autodetection only covers the most common mechanisms to elevate privileges and is intended as convenience. It is recommended to explicitly set <i>$SYSTEMD_PAGERSECURE</i> or disable the pager.</p>
<p>Note that if the <i>$SYSTEMD_PAGER</i> or <i>$PAGER</i> variables are to be honoured, other than to disable the pager, <i>$SYSTEMD_PAGERSECURE</i> must be set too.</p> <p><i>$SYSTEMD_COLORS</i></p>
<p>Takes a boolean argument, or a special value. By default (unset), <b>systemd</b> and related utilities will use colors in their output if possible. If <i>$COLORTERM</i> is set to &quot;truecolor&quot; or &quot;24bit&quot;, 24-bit colors will be enabled, 256 colors otherwise, unless <i>$NO_COLOR</i> or <i>$TERM</i> indicates colors are disabled.</p><p><b>true</b></p>
<p>Same as unset, except that <i>$NO_COLOR</i> is ignored.</p>
<p><b>false</b></p>
<p>The output will be monochrome.</p>
<p>&quot;16&quot;, &quot;256&quot;, &quot;24bit&quot;</p>
<p>Always use the base 16 ANSI colors, 256 colors, or 24 bit color, respectively.</p>
<p>&quot;auto-16&quot;, &quot;auto-256&quot;, &quot;auto-24bit&quot;</p>
<p>Use the given quantity of colours, subject to <i>$TERM</i>, and what the console is connected to.</p> <p><i>$SYSTEMD_URLIFY</i></p>
<p>The value must be a boolean. Controls whether clickable links should be generated in the output for terminal emulators supporting this. This can be specified to override the decision that <b>systemd</b> makes based on <i>$TERM</i> and other conditions.</p> <h2>EXAMPLES</h2>
<p>Show current settings:</p>
 <pre>$ timedatectl
               Local time: Thu 2017-09-21 16:08:56 CEST
           Universal time: Thu 2017-09-21 14:08:56 UTC
                 RTC time: Thu 2017-09-21 14:08:56
                Time zone: Europe/Warsaw (CEST, +0200)
System clock synchronized: yes
              NTP service: active
          RTC in local TZ: no</pre> <p>Enable network time synchronization:</p>
 <pre>$ timedatectl set-ntp true
==== AUTHENTICATING FOR org.freedesktop.timedate1.set-ntp ===
Authentication is required to control whether network time synchronization shall be enabled.
Authenticating as: user
Password: ********
==== AUTHENTICATION COMPLETE ===</pre> 

 <pre>$ systemctl status systemd-timesyncd.service
● systemd-timesyncd.service - Network Time Synchronization
   Loaded: loaded (/usr/lib/systemd/system/systemd-timesyncd.service; enabled)
   Active: active (running) since Mo 2015-03-30 14:20:38 CEST; 5s ago
     Docs: man:systemd-timesyncd.service(8)
 Main PID: 595 (systemd-timesyn)
   Status: &quot;Using Time Server 216.239.38.15:123 (time4.google.com).&quot;
   CGroup: /system.slice/systemd-timesyncd.service
           └─595 /usr/lib/systemd/systemd-timesyncd
...</pre> <p>Show current status of <b>systemd-timesyncd.service</b>(8):</p>
 <pre>$ timedatectl timesync-status
       Server: 216.239.38.15 (time4.google.com)
Poll interval: 1min 4s (min: 32s; max 34min 8s)
         Leap: normal
      Version: 4
      Stratum: 1
    Reference: GPS
    Precision: 1us (-20)
Root distance: 335us (max: 5s)
       Offset: +316us
        Delay: 349us
       Jitter: 0
 Packet count: 1
    Frequency: -8.802ppm</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/8-hwclock/">hwclock</a></b>(8), <b><a href="/docs/linux/man/1-date/">date</a></b>(1), <b><a href="/docs/linux/man/5-localtime/">localtime</a></b>(5), <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1), <b>systemd-timedated.service</b>(8), <b>systemd-timesyncd.service</b>(8), <b><a href="/docs/linux/man/1-systemd-firstboot/">systemd-firstboot</a></b>(1)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>It is recommended for other tools to set and check <i>$SUDO_UID</i> as appropriate, treating it is a common interface.  </dd>
</dl>

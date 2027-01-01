---
title: "inadyn(8)"
name: "inadyn"
section: "8"
letter: "i"
url: "/docs/linux/man/8-inadyn/"
description: "inadyn – Internet Automated Dynamic DNS Client"
---

<p><code>inadyn</code> – Internet Automated Dynamic DNS Client</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>inadyn</code></td> <td>[<code>-1,</code> <code>--once</code>] [<code>--force</code>] [<code>--cache-dir</code> <var>PATH</var>] [<code>-c,</code> <code>--cmd</code> <var>/path/to/cmd</var>] [<code>-C,</code> <code>--continue-on-error</code>] [<code>-e,</code> <code>--exec</code> <var>/path/to/cmd</var>] [<code>--exec-mode</code> <var>MODE</var>] [<code>-f,</code> <code>--config</code> <var>FILE</var>] [<code>-h,</code> <code>--help</code>] [<code>-i,</code> <code>--iface</code> <var>IFNAME</var>] [<code>-I,</code> <code>--ident</code> <var>NAME</var>] [<code>-l,</code> <code>--loglevel</code> <var>LEVEL</var>] [<code>-L,</code> <code>--list-providers</code>] [<code>-n,</code> <code>--foreground</code>] [<code>--no-pidfile</code>] [<code>-P,</code> <code>--pidfile</code> <var>FILE</var>] [<code>-p,</code> <code>--drop-privs</code> <var>USER</var>[:<var>GROUP</var>]] [<code>-s,</code> <code>--syslog</code>] [<code>-S,</code> <code>--show-provider</code> <code>-NAME</code>] [<code>-t,</code> <code>--startup-delay</code> <var>SEC</var>] [<code>-v,</code> <code>--version</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>inadyn</code>, or In-a-Dyn, periodically checks your actual Internet accessible IP for changes. When it changes <code>inadyn</code> updates your name server record(s) automatically.</p>
<p>Common DDNS service providers supported by <code>inadyn</code> are listed below. Some of these services are free of charge for non-commercial use, others take a small fee, but also provide more domain names to choose from.</p>
<p><code>inadyn</code> defaults to HTTPS for all providers, some may however not support this so try disabling SSL for your provider in case of problems. Providers known to support SSL updates are listed below with <b>https</b>. The list is ordered by the plugin that support the service:</p>

<ul> <li>⟨https://freedns.afraid.org⟩</li> <li>⟨https://nsupdate.info⟩</li> <li>⟨https://duckdns.org⟩</li> <li>⟨https://freemyip.com⟩</li> <li>⟨http://www.dyndns.org⟩, ⟨http://dyn.com⟩ <ul> <li>⟨http://dns.he.net⟩</li> <li>⟨https://www.dnsomatic.com⟩</li> <li>⟨https://domains.google⟩</li> <li>⟨https://www.dynu.com⟩</li> <li>⟨https://www.loopia.com⟩</li> <li>⟨http://www.noip.com⟩</li> <li>⟨https://www.pubyun.com⟩, formerly ⟨http://www.3322.org⟩</li> <li>⟨https://www.selfhost.de⟩</li> <li>⟨https://spdyn.de⟩</li> </ul> </li> <li>⟨http://www.easydns.com⟩</li> <li>⟨http://www.tunnelbroker.net⟩</li> <li>⟨http://www.sitelutions.com⟩</li> <li>⟨http://www.dnsexit.com⟩, parent of ⟨https://zoneedit.com⟩</li> <li>⟨http://www.changeip.com⟩ <ul> <li>⟨https://www.ovh.com⟩</li> <li>⟨https://www.strato.com⟩</li> </ul> </li> <li>⟨http://www.dhis.org⟩</li> <li>⟨http://giradns.com⟩, ⟨https://gira.de⟩</li> <li>⟨https://www.duiadns.net⟩</li> <li>⟨https://ddnss.de⟩</li> <li>⟨http://dynv6.com⟩</li> <li>⟨http://ipv4.dynv6.com⟩</li> <li>⟨https://www.cloudxns.net⟩</li> <li>⟨https://www.dnspod.cn⟩</li> <li>⟨https://connect.yandex.ru⟩</li> <li>⟨https://www.cloudflare.com⟩</li> <li>⟨https://www.goip.de⟩</li>
</ul>
<p>DDNS providers not listed here, e.g. ⟨https://www.namecheap.com⟩, can often be configured using the custom DDNS provider plugin. See inadyn.conf(5) for examples.</p> <h2>OPTIONS</h2>
<p>Earlier versions of <code>inadyn</code> supported more command line options, from v2.0 <code>inadyn</code> has been greatly simplified. See inadyn.conf(5) for details of the /etc/inadyn.conf configuration file format.</p>
<dl> 
<dt><code>-1,</code> <code>--once</code></dt> 
<dd>Run only once and quit, updates only if too old or unknown. Use <code>--force</code> to for an update before exiting.</dd> 
<dt><code>--force</code></dt> 
<dd>Force one update. Only works with <code>-1,</code> <code>--once</code> flag, ignored for all other use-cases.</dd> 
<dt><code>--cache-dir</code> <var>PATH</var></dt> 
<dd>Set directory for persistent cache files, defaults to /var/cache/inadyn <p>The cache files are used to keep track of which addresses have been successfully sent to their respective DDNS provider and when. The latter 'when' is important to prevent <code>inadyn</code> from banning you for excessive updates.</p> <p>When restarting <code>inadyn</code> or rebooting your server, or embedded device, <code>inadyn</code> reads the cache files to seed its internal data structures with the last sent IP address and when the update was performed. It is therefore very important to both have a cache file and for it to have the correct time stamp. The absence of a cache file will currently cause a forced update.</p> <p>On an embedded device with no RTC, or no battery backed RTC, it is strongly recommended to pair this setting with the <code>--startup-delay</code> <var>SEC</var> command line option.</p> </dd> 
<dt><code>-c,</code> <code>--cmd</code> <var>/path/to/cmd</var> [optional args]</dt> 
<dd>Full path to command, or script, to run to check for IP address change. This is the same as the configuration file option <var>checkip-command</var> but will apply to <b>all</b> providers. This command line option is only provided for convenience, it is recommended to instead use the configuration file. For more details, see the inadyn.conf(5) man page. You will need to quote the complete command if any arguments, or pipe, is given.</dd> 
<dt><code>--continue-on-error</code></dt> 
<dd>Ignore errors from DDNS provider and try again later. This command line option tells <code>inadyn</code> to not exit on errors from a DDNS provider and instead try again later. Please do not use this, it usually indicates that we are sending a malformed request, e.g. wrong username, password or DNS alias for the given account. Continuing could possibly lock you out of your account!</dd> 
<dt><code>-e,</code> <code>--exec=/path/to/cmd</code> [optional args]</dt> 
<dd>Full path to command, or script, to run. The following environment variables are set: INADYN_IP, INADYN_HOSTNAME. The first environment variable contains the new IP address, the second the host name alias. The <code>cmd</code> is called for each listed host name. If <code>inadyn</code> is started with the <code>-i</code> <var>IFNAME</var> command line option, the INADYN_IFACE environment variable is also set. You will need to quote the complete command if any arguments, or pipe, is given.</dd> 
<dt><code>--exec-mode</code> <var>MODE</var></dt> 
<dd>Use <var>MODE</var> to set the exec script run mode: compat, event: - compat: run exec handler on successful DDNS update only, default - event: run exec handler on any update status The following environment variables are set: INADYN_EVENT, INADYN_ERROR, INADYN_ERROR_MESSAGE. INADYN_EVENT contains the event, one of: nochg, update, error. The event nochg indicates that no update had to be sent, the event update indicates that an update was sent successully, the event error indicates that the update was sent and an error occurred. INADYN_ERROR contains the error code, INADYN_ERROR_MESSAGE contains the error message for the error code.</dd> 
<dt><code>-f,</code> <code>--config</code> <var>FILE</var></dt> 
<dd>Use <var>FILE</var> for configuration. By default /etc/inadyn.conf, is used. See inadyn.conf(5) for examples.</dd> 
<dt><code>-h,</code> <code>--help</code></dt> 
<dd>Show summary of command line options and exit</dd> 
<dt><code>-i,</code> <code>--iface</code> <var>IFNAME</var></dt> 
<dd>Check IP of IFNAME instead of querying an external server. With this command line option the external IP check is disabled and <code>inadyn</code> will report the IP address of <var>IFNAME</var> to all DDNS providers listed in the configuration file. This can be useful to register LAN IP addresses, or, when connected directly to a public IP address, to speed up the IP check if the DDNS provider's check-ip servers are slow to respond. <p>This option can also be given as a configuration option in inadyn.conf(5), both serve a purpose, use whichever one works for you.</p> </dd> 
<dt><code>-I,</code> <code>--ident</code> <var>NAME</var></dt> 
<dd>Specify program identity (name) to be used for PID file and syslog messages. Useful with multiple instances of <code>inadyn</code>, or to simply replace the <code>inadyn</code> name with something more generic, e.g. &quot;DDNS&quot;, without renaming the binary. Note, this option only changes the base name of the PID file, not the location, which is system specific. Usually /var/run/inadyn.pid or /run/inadyn.pid.</dd> 
<dt><code>-l,</code> <code>--loglevel</code> <var>LEVEL</var></dt> 
<dd>Set log level: none, err, info, <var>notice</var>, debug. The default is <var>notice</var>, but you might want to set this to <code>-l</code> <var>warning</var>.</dd> 
<dt><code>-l,</code> <code>--list-providers</code></dt> 
<dd>List available DDNS providers.</dd> 
<dt><code>-n,</code> <code>--foreground</code></dt> 
<dd>Run in foreground, default is to daemonize and continue in the background. This option is usually required when running under process supervisors like systemd and Finit, but is also useful when running from the terminal, when debugging a config or at initial set up. Remember to also give the <code>-s</code> option if you still want to redirect log messages to the syslog.</dd> 
<dt><code>-p,</code> <code>--drop-privs</code> <var>USER</var>[:<var>GROUP</var>]</dt> 
<dd>Drop root privileges after initial setup to the given user and group.</dd> 
<dt><code>--no-pidfile</code></dt> 
<dd>When running as a daemon, even when running in the foreground with <code>-n</code>, <code>inadyn</code> creates a PID file so users can easily find the PID of the process to send signals to. See SIGNALS for more information on this. This option tells <code>inadyn</code> to <b>not</b> create a PID file. Some users prefer this when running under systemd.</dd> 
<dt><code>-P,</code> <code>--pidfile</code> <var>FILE</var></dt> 
<dd>Set PID file name and location, defaults to /run/inadyn.pid, derived from <code>--ident</code> <var>NAME</var>, which is strongly recommended to change over this option. However, some users want to keep application runtime files in separate directories, usually in combination with <code>--drop-privs</code>, for such cases this is the option to use.</dd> 
<dt><code>-s,</code> <code>--syslog</code></dt> 
<dd>Use <a href="/docs/linux/man/3-syslog/">syslog</a>(3) for log messages, warnings and error conditions. This is the default when running in the background. When running in the foreground, see <code>-n</code>, log messages are printed to stdout.</dd> 
<dt><code>-S,</code> <code>--show-provider</code> <var>NAME</var></dt> 
<dd>Show information about DDNS provider <var>NAME</var>, substring search supported.</dd> 
<dt><code>-t,</code> <code>--startup-delay</code> <var>SEC</var></dt> 
<dd>Initial startup delay. Default is 0 seconds. Any signal can be used to abort the startup delay early, but SIGUSR2 is the recommended to use. See SIGNALS below for full details of how <code>inadyn</code> responds to signals. <p>Intended to allow time for embedded devices without a battery backed real time clock to set their clock via NTP at bootup. This is so that the time since the last update can be calculated correctly from the <code>inadyn</code> cache file and the <code>forced-update</code> <var>SEC</var> setting honored across reboots, avoiding unnecessary IP address updates.</p> </dd> 
<dt><code>-v,</code> <code>--version</code></dt> 
<dd>Show program version and exit.</dd>
</dl> <h2>OUTPUT</h2>
<p><code>inadyn</code> prints a message when the IP is updated. If no update is needed then by default it prints a single “.” character, unless <code>--loglevel</code> is set to <var>none</var>. Therefore, unless <code>--loglevel</code> is set to <var>none</var>, the log will contain lots of dots. When the connection goes down <code>inadyn</code> may print some harmless error messages which should be followed by “OK” messages after the Internet connection is restored.</p> <h2>SIGNALS</h2>
<p><code>inadyn</code> responds to the following signals:</p>

<dl> 
<dt>HUP</dt> 
<dd>Reload the <code>.conf</code> file, standard UNIX behavior</dd> 
<dt>TERM</dt> 
<dd>Tell <code>inadyn</code> to exit gracefully</dd> 
<dt>INT</dt> 
<dd>Same as TERM</dd> 
<dt>USR1</dt> 
<dd>Force update now, even if the IP address has not changed</dd> 
<dt>USR2</dt> 
<dd>Check IP address change now. Useful when a new DHCP/PPPoE lease or new gateway is received. Please note that <code>inadyn</code> does not track such events by itself. You need an external monitor for that</dd>
</dl>
<p>For convenience in sending signals, <code>inadyn</code> writes its process ID to /var/run/inadyn.pid, unless the <code>--ident</code> <var>NAME</var> option is used.</p> <h2>FILES</h2>
<dl> 
<dt>/etc/inadyn.conf</dt> <dd style="width: auto;"> </dd> 
<dt>/run/inadyn.pid</dt> <dd style="width: auto;"> </dd> 
<dt>/var/cache/inadyn/dyndns.org.cache</dt> <dd style="width: auto;"> </dd> 
<dt>/var/cache/inadyn/freedns.afraid.org.cache</dt> <dd style="width: auto;"> </dd> 
<dt>... one .cache file per DDNS provider</dt> <dd style="width: auto;"> </dd>
</dl> <h2>SEE ALSO</h2>
<p>inadyn.conf(5)</p>
<p>The <code>inadyn</code> home page is at GitHub: ⟨https://github.com/troglobit/inadyn⟩</p> <h2>AUTHORS</h2>
<p><code>inadyn</code> was originally written by Narcis Ilisei ⟨mailto:inarcis2002@hotpop.com⟩ and Steve Horbachuk. Current patch monkey is Joachim Wiberg ⟨mailto:troglobit@gmail.com⟩ with a lot of help from Andrey Tikhomirov and Mike Fleetwood.</p>
<p>This manual page was originally written for the <i>Debian GNU/Linux</i> project by Shaul Karl ⟨mailto:shaul@debian.org⟩, and is currently maintained by Joachim Wiberg.</p>

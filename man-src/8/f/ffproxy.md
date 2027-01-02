---
title: "ffproxy(8)"
name: "ffproxy"
section: "8"
letter: "f"
url: "/docs/linux/man/8-ffproxy/"
description: "ffproxy – filtering HTTP/HTTPS proxy server"
---

<p><code>ffproxy</code> – filtering HTTP/HTTPS proxy server</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ffproxy</code></td> <td>[<code>-p</code> <var>port</var>] [<code>-c</code> <var>ip|hostname</var>] [<code>-C</code> <var>ip|hostname</var>] [<code>-l</code> <var>children</var>] [<code>-u</code> <var>uid|user</var> <code>-g</code> <var>gid|group</var>] [<code>-r</code> <var>dir</var>] [<code>-D</code> <var>datadir</var>] [<code>-x</code> <var>proxyip|proxyhost</var> <code>-X</code> <var>proxyport</var>] [<code>-a</code> <var>ip|hostname</var>] [<code>-A</code> <var>port</var>] [<code>-n</code> <var>piddir</var>] [<code>-f</code> <var>configfile</var>] [<code>-ds4bBhv</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>ffproxy</code> is a filtering HTTP/HTTPS proxy server. It is able to filter by host, URL, and header. Custom header entries can be filtered and added. It can even drop its privileges and optionally <a href="/docs/linux/man/2-chroot/">chroot</a>(2) to some directory. Logging to <a href="/docs/linux/man/3-syslog/">syslog</a>(3) is supported, as is using another auxiliary proxy server. An HTTP accelerator feature (acting as a front-end to an HTTP server) is included. Contacting IPv6 servers as well as binding to IPv6 is supported and allows transparent IPv6 over IPv4 browsing (and vice versa).</p>
<p>Remind that there is an alternative to command line options by using configuration files. See ffproxy.conf(5) and sample.config for details. It allows options that are not available on command line.</p>
<p>The following command line options are recognized. They specify general settings like IP to bind to or place of the db/ and html/ directories. Note that arguments to options must be separated from the option by spaces, as are such options from each other.</p>
<dl> 
<dt><code>-p</code> <var>port</var></dt> 
<dd>Bind to port. Default is 8080.</dd> 
<dt><code>-c</code> <var>ip|hostname</var></dt> 
<dd>Bind to IPv4. Default is any IPv4.</dd> 
<dt><code>-C</code> <var>ip|hostname</var></dt> 
<dd>Bind to IPv6. Default is any IPv6.</dd> 
<dt><code>-l</code> <var>children</var></dt> 
<dd>Maximum number of child processes to be forked. That is, the maximum number of concurrent requests allowed. Default is 10.</dd> 
<dt><code>-u</code> <var>uid|user</var> <code>-g</code> <var>gid|group</var></dt> 
<dd>Change UID and GID. Both options must be used. Default is not changing UID and GID.</dd> 
<dt><code>-r</code> <var>dir</var></dt> 
<dd>Change root chroot(7) to dir. Used in conjunction with -u and -g. Because ffproxy drops its privileges and chroots after reading the configuration files, -D should be set to . (the current dir). It might need /etc/resolv.conf copied as etc/resolv.conf in its working directory. Example: ``# cd /var/ffproxy ; /usr/local/bin/ffproxy -r /var/ffproxy -D . -d -u proxy -g proxy -f &quot;&quot;''</dd> 
<dt><code>-x</code> <var>ip|hostname</var></dt> 
<dd>Specify IP (or hostname) of an auxiliary proxy server that the program will forward requests to. Used together with -X.</dd> 
<dt><code>-X</code> <var>port</var></dt> 
<dd>Port number of auxiliary proxy.</dd> 
<dt><code>-D</code> <var>dir</var></dt> 
<dd>Location of the db/ and html/ directories. For example, specifying -D /var/ffproxy tells the proxy to search for db/ files in /var/ffproxy/db/ and html/ files in /var/ffproxy/html/.</dd> 
<dt><code>-a</code> <var>ip|hostname</var></dt> 
<dd>Auxiliary forward HTTP server to use (see section HTTP ACCELERATOR).</dd> 
<dt><code>-A</code> <var>port</var></dt> 
<dd>Port to use for above. Defaults to 80.</dd> 
<dt><code>-n</code> <var>piddir</var></dt> 
<dd>directory to store file ffproxy.pid with ffproxy pid inside. Default is /var/run</dd> 
<dt><code>-f</code> <var>configfile</var></dt> 
<dd>User configuration file to load. Please note that command line options get overwritten by set configuration file options. Default location is /etc/ffproxy/ffproxy.conf. Read ffproxy.conf(5) for details. Use -f &quot;&quot; to disable configuration files.</dd> 
<dt><code>-d</code></dt> 
<dd>Run as daemon.</dd> 
<dt><code>-s</code></dt> 
<dd>Be silent. Don't log to syslog.</dd> 
<dt><code>-4</code></dt> 
<dd>Use IPv4 only. Do not try contacting servers via IPv6.</dd> 
<dt><code>-b</code></dt> 
<dd>Don't bind to IPv4. Might be needed under Linux 2.4, due to a ``Feature'' IPv6 binds to IPv4, too. Try using this option or bind to specific IPv6 address via -C.</dd> 
<dt><code>-B</code></dt> 
<dd>Don't bind to IPv6.</dd> 
<dt><code>-h</code></dt> 
<dd>Show usage information.</dd> 
<dt><code>-v</code></dt> 
<dd>Display version number.</dd>
</dl> <h2>THE DB/ DIRECTORY</h2>
<p>The db/ directory contains files that control the behaviour of ffproxy. The files for filtering are prefixed by `filter'. Access to the proxy server is controlled by files with prefix `host'.</p> <h3>Filtering</h3>
<p>Requests or header entries to be filtered are matched by extended regular expressions or case insensitive by strings.</p>
<p>ffproxy is able to filter requests by host, header, remote header, and URL. The specific files are</p>
 <dl> 
<dt><var>filter.host.match</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>filter.header.drop</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>filter.header.entry</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>filter.header.match</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>filter.rheader.drop</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>filter.rheader.entry</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>filter.rheader.match</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>filter.url.match</var></dt> <dd style="width: auto;"> </dd>
</dl> <p>Files ending in `drop' specify requests to be completely filtered (dropped). Files ending in `entry' specify header entries to be removed from the header. They are matched case insensitive without extended regular expressions. Files ending in `match' specify extended regular expressions to be matched against header entries, host, or URL.</p>
<p>Adding custom header entries is also supported. The entries of file filter.header.add will be added to every outgoing request.</p> <h3>Access Control</h3>
<p>Access to the proxy is controlled through the files prefixed `host'.</p>
<p>host.dyndns contains host names with dynamic IPv4 addresses. The host names are resolved to IPv4 addresses and compared to the client's IP. If it matches, access is granted.</p>
<p>host.ip contains static IPv4 and IPv6 address.</p>
<p>host.name contains official hostnames (reverse lookup).</p>
<p>Except for host.dyndns, the files contain extended regular expressions. If any of the entries matches, access is granted.</p> <h3>Layout of db/ Files</h3>
<p>Every mentioned file above must exist, although it may be empty. Every entry is exactly one line. Empty lines are ignored, as are lines beginning with a # (comments).</p>
<p>The location of the db/ directory may be specified by an argument to the command line option -D. If this option and configuration file option db_files_path are not used, ffproxy will search for db/ and html/ in /usr/share/ffproxy.</p>
<p>ffproxy comes with sample db/ files. They also contain needed and suggested entries, as described next.</p> <h3>Suggested db/ file entries</h3>
<p>The file filter.header.entry should contain following entries for the program's proper operation</p> <pre>Accept-Encoding:
Accept:
Connection:
Proxy-Connection:
Host:</pre> <p>First two lines are needed for browsers that send out Accept*: Headers but don't understand encoded data coming back from the proxy. Host: has to be removed, since proxies require absolute URIs (Host: is redundant).</p>
<p>filter.header.add should contain</p> <pre>Connection: close
Proxy-Connection: close</pre> <p>We removed the two entries through filter.header.entry and now implant our own to force disconnection after each request.</p>
<p>filter.rheader.entry should contain</p> <pre>Connection:
Proxy-Connection:</pre> <p>Whatever the server answered, we remove it.</p> <h2>THE HTML/ DIRECTORY</h2>
<p>This directory contains files with HTTP header and HTML that are sent to the user's browser if either an error occurred or a request was filtered. In the files, the variable <var>$u</var> will be replaced by the URL, <var>$h</var> by the host to connect to, and <var>$c</var> by the hostname of the client.</p>
<p>Since the files are loaded into memory for faster execution, the size of each file is limited to about 8 kB (what is more than enough, the default files are under 1 kB).</p>
<p>The specific files are (every file must exist)</p>
 <dl> 
<dt><var>connect</var></dt> 
<dd>Connection failed (503)</dd> 
<dt><var>filtered</var></dt> 
<dd>Request filtered (200)</dd> 
<dt><var>invalid</var></dt> 
<dd>Invalid request (400)</dd> 
<dt><var>post</var></dt> 
<dd>Unable to post data (400)</dd> 
<dt><var>resolve</var></dt> 
<dd>Resolve error (503)</dd>
</dl> <h2>HTTP ACCELERATOR</h2>
<p>ffproxy may also be used as a HTTP accelerator, that is, connecting to just one HTTP server and being a front-end to that. Use accel_host and accel_port in configuration file or command line options -a and -A to use this feature.</p>
<p>Default behaviour is *not* sending Host: header to allow insertion of a custom one via filter.header.add (see section THE DB/ DIRECTORY) or keeping the original one used by connecting client (`Host:' hast to be removed from default filter.header.entry, of course). To change this, use `accel_user_host no' in the configuration file. ``Host: accel_host:accel_port'' will be used then.</p> <h2>TRANSPARENT OPERATION</h2>
<p>It is possible to redirect all HTTP traffic, that is, traffic to port 80, to the proxy's listening port. It will then transparently act as a HTTP proxy, the client not even knowing it is connecting to a proxy.</p>
<p>On OpenBSD one could enable this by adding a line like</p> <pre>rdr on rl0 proto tcp from any to any port 80 -&gt; 127.0.0.1 port 8080</pre> <p>to /etc/pf.conf. In this example, rl0 is the local interface. All traffic coming from rl0 directed to port 80 (HTTP standard port) is sent to 127.0.0.1:8080 where ffproxy is supposed to be listening.</p> <h2>KEEP ALIVE</h2>
<p>The program supports keep alive on client to proxy connections. This is used automatically by default and may be disabled by setting `use_keep_alive no' in the configuration file.</p> <h2>HTTPS OPERATION</h2>
<p>The proxy allows HTTPS proxying via implementation of the CONNECT request method. By default, only port 443 is allowed for CONNECT. This may be changed by using `unrestricted_connect yes' in the configuration file. Timeout may also be tuned by `timeout_connect seconds'.</p> <h2>RELOADING CONFIGURATION</h2>
<p>Send a SIGHUP to the pid of the ffproxy master process to let it reload db/ files, html/ files, *and* configuration file. If no configuration file was specified, /etc/ffproxy/ffproxy.conf is tried. Of course, only some changes to the program can be done at runtime. See ffproxy.conf(5) for details on options that may be changed at runtime.</p>
<p>ffproxy write its pid file ffproxy.pid in the directory specified by the command line parameter -n or the pid_dir setting in config file. Default is /var/run.</p> <h2>LOGGING</h2>
<p>By default, the proxy logs incorrect and filtered requests. To log all requests, use the configuration file keyword `log_all_requests yes'. Please make sure that you separate the programs log output from that of other programs by modifying syslog.conf(5), since the output is very noisy.</p> <h2>FILES</h2>
<p>Behaviour of ffproxy is determined by</p>
<ul> <li>startup options given either on the command line or read from configuration files -- /etc/ffproxy/ffproxy.conf is loaded by default.</li> <li>the files in db/ which specify filtering options and who is allowed to connect and use ffproxy</li>
</ul> <h2>SEE ALSO</h2>
<p>sample.config for a sample configuration file</p>
<p>/etc/ffproxy/ffproxy.conf for default configuration file</p>
<p>ffproxy.conf(5) for details on config file</p>
<p>ffproxy.quick(7) for a short description of how to set up the proxy</p>
<p>http://faith.eu.org/programs.html for latest version and patches</p>
<p><a href="/docs/linux/man/7-regex/">regex</a>(7), <a href="/docs/linux/man/7-re_format/">re_format</a>(7), syslogd(8), <a href="/docs/linux/man/2-chroot/">chroot</a>(2), <a href="/docs/linux/man/1-kill/">kill</a>(1)</p> <h2>CONTRIBUTORS</h2>
<p>Dobrica Pavlinusic &lt;dpavlin@rot13.org&gt; provided patches for http accelerator feature</p> <h2>VERSION</h2>
<p>This manual documents ffproxy 1.6 (2005-01-05).</p>
<p>Send bug reports, comments, suggestions to &lt;niklas@noxa.de&gt;</p> <h2>AUTHOR</h2>
<p>Niklas Olmes &lt;niklas@noxa.de&gt;</p>

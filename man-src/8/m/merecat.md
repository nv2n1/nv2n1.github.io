---
title: "merecat(8)"
name: "merecat"
section: "8"
letter: "m"
url: "/docs/linux/man/8-merecat/"
description: "merecat – Simple, small and fast HTTP server"
---

<p><code>merecat</code> – Simple, small and fast HTTP server</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>merecat</code></td> <td>[<code>-ghnrsSvV</code>] [<code>-c</code> <var>CGI</var>] [<code>-d</code> <var>PATH</var>] [<code>-f</code> <var>FILE</var>] [<code>-I</code> <var>IDENT</var>] [<code>-l</code> <var>LEVEL</var>] [<code>-p</code> <var>PORT</var>] [<code>-P</code> <var>PIDFN</var>] [<code>-t</code> <var>FILE</var>] [<code>-u</code> <var>USER</var>] [<var>WEBDIR</var>] [<var>HOSTNAME</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>merecat</code> started out as a pun at Mongoose, which is another great web server, but is now useful for actual web serving purposes. It is however not a real Meerkat, merely yet another copycat, forked from the great <code>thttpd</code> created by Jef Poskanzer.</p>
<p>The limited feature set makes Merecat very quick:</p>

<ul> <li>Virtual hosts</li> <li>URL-traffic-based throttling</li> <li>CGI/1.1</li> <li>HTTP/1.1 Keep-alive</li> <li>Built-in gzip deflate using zlib</li> <li>HTTPS support using OpenSSL/LibreSSL</li> <li>Dual server support, both HTTP/HTTPS from one process</li> <li>HTTP redirect support, per server. E.g., possible to redirect from HTTP to HTTPS. Limited set of Nginx style environment variables supported.</li> <li>Reverse proxy support (<code>proxy-pass</code>), to front local application servers (Node.js, Python, Go, etc.) while letting Merecat handle TLS termination.</li> <li>Native PHP support, using php-cgi, if enabled in merecat.conf(5)</li>
</ul>
<p>The resulting footprint (~140 kiB) makes Merecat suitable for small and embedded systems.</p> <h2>OPTIONS</h2>
<p>This program follows the usual UNIX command line syntax. Some options are, however, not available when <code>merecat</code> is built with support for /etc/merecat.conf. The distributed archive comes with an example configuration file, which should be fairly straightforward to comprehend. For details on the available configuration directives, see merecat.conf(5).</p>
<p>The options, in their entirety, are as follows:</p>
<dl> 
<dt><code>-c</code> <var>CGI</var></dt> 
<dd>Wildcard pattern for CGI programs. The config file setting for this flag is <code>cgi-pattern =</code> <var>PATTERN</var>. The default is &quot;<var>**.cgi|/cgi-bin/*</var>&quot;. <p>For more details, see below.</p> </dd> 
<dt><code>-d</code> <var>PATH</var></dt> 
<dd>Directory to chdir() to after chrooting. If you are not chrooting use the <var>WEBDIR</var> to do a single chdir(). If you are chrooting, this lets you put the web files in a subdirectory of the chroot tree, instead of in the top level mixed in with the chroot files. The config file setting for this flag is <code>data-directory =</code> <var>DIR</var>.</dd> 
<dt><code>-f</code> <var>FILE</var></dt> 
<dd>The config file to read. By default <code>merecat</code> looks for /etc/merecat.conf, unless the software has been configured to use a different prefix. <p>If the default system coonfiguration file is missing, or if <code>merecat</code> is started with <code>-f</code> <var>none</var>, <code>merecat</code> will run in stand-alone mode using only command line options like listening port and server root directory.</p> </dd> 
<dt><code>-g</code></dt> 
<dd>Use global .htpasswd and .htaccess files. This means that every file in the entire document tree is protected by a single .htpasswd or .htaccess file at the top of the tree. Otherwise the semantics of the .htpasswd and .htaccess files are the same. If this option is set but there is no .htpasswd or .htaccess files in the top-level directory, then <code>merecat</code> proceeds as if the option was not set — first looking for local .htpasswd and .htaccess files, and if they do not exist either then serving the requested file without any password or access restriction. <p>The config file setting for this flag is <code>global-passwd =</code> <var>&lt;true</var> | <var>false&gt;</var>.</p> </dd> 
<dt><code>-h</code></dt> 
<dd>Show summary of command line options and exit.</dd> 
<dt><code>-I</code> <var>IDENT</var></dt> 
<dd>The <a href="/docs/linux/man/3-syslog/">syslog</a>(3) identity to use for all log messages. Useful when running multiple servers. Defaults to use the program name, i.e. &quot;<code>merecat</code>&quot;.</dd> 
<dt><code>-l</code> <var>LEVEL</var></dt> 
<dd>Set log level: none, err, info, <var>notice</var>, debug</dd> 
<dt><code>-n</code></dt> 
<dd>Runs <code>merecat</code> in the foreground like a regular program. Required when when running in a process monitor like Finit or systemd. This also enables logging of errors and warnings to stderr, which can be disabled with <code>-s</code>.</dd> 
<dt><code>-p</code> <var>PORT</var></dt> 
<dd>Alternate TCP port number to listen on. The default is 80. The config file setting for this flag is <code>port =</code> <var>PORT</var>.</dd> 
<dt><code>-P</code> <var>PIDFN</var></dt> 
<dd>Optional PID file name. By default the <var>IDENT</var> option, or its default value, is used to construct the PID file name. Usually this results in /var/run/merecat.pid. If the argument to this option is an absolute path it will be used as-is. Otherwise the argument will be used as the basename for the PID file.</dd> 
<dt><code>-r</code></dt> 
<dd>Do a chroot() at initialization time, restricting file access to the program's current directory. The config file setting for this flag is <code>chroot =</code> <var>&lt;true</var> | <var>false&gt;</var>.</dd> 
<dt><code>-s</code></dt> 
<dd>Use syslog, even though running in foreground, <code>-n</code>. <code>merecat</code> uses syslog by default, this option is only relevant when running in the foreground to prevent warning and error messages to be printed to stderr.</dd> 
<dt><code>-S</code></dt> 
<dd>Do explicit symbolic link checking. Normally, merecat does not expand any symbolic links in filenames. For increased security this option can be enabled to check that the resulting path stays within the original document tree. Note, that if you are using the chroot option, the symlink checking is unnecessary and is turned off, so the safe way to save those CPU cycles is to use chroot. The config file setting for this is <code>check-symlinks =</code> <var>&lt;true</var> | <var>false&gt;</var>.</dd> 
<dt><code>-t</code> <var>FILE</var></dt> 
<dd>Enable throttling using this file with throttle settings. See below for details.</dd> 
<dt><code>-u</code> <var>USERNAME</var></dt> 
<dd>User to drop privileges to to after initialization when started as root. The default is <var>nobody</var>, on some systems <var>www-data</var> is preferred. The config file setting for this flag is <code>username =</code> <var>USER</var>.</dd> 
<dt><code>-v</code></dt> 
<dd>Do el-cheapo virtual hosting. The config file setting for this flag is <code>virtual-host =</code> <var>&lt;true</var> | <var>false&gt;</var>.</dd> 
<dt><code>-V</code></dt> 
<dd>Shows the current version info.</dd> 
<dt><var>WEBDIR</var></dt> 
<dd>This optional argument is provided as a convenience — by default <code>merecat</code> serves files from the current directory. The config file setting for this is <code>directory =</code> <var>DIR</var>.</dd> 
<dt><var>HOSTNAME</var></dt> 
<dd>A second optional command line argument can be given to specify the hostname to bind to, for multihoming. The default is to bind to all hostnames supported on the local machine. See below for details. The config file setting for this flag is <code>hostname =</code> <var>HOSTNAME</var>.</dd>
</dl> <h2>CHROOT</h2>
<p>chroot() is a system call that restricts the program's view of the filesystem to the current directory and directories below it. It becomes impossible for remote users to access any file outside of the initial directory. The restriction is inherited by child processes, so CGI programs get it too. This is a very strong security measure, and is recommended. The only downside is that only root can call chroot(), so this means the program must be started as root. However, the last thing it does during initialization is to give up root access by becoming another user, so this is safe.</p>
<p>The program can also be compile-time configured to always do a chroot(), without needing the -r flag.</p>
<p>Note that with some other web servers, such as NCSA httpd, setting up a directory tree for use with chroot() is complicated, involving creating a bunch of special directories and copying in various files. With merecat it's a lot easier, all you have to do is make sure any shells, utilities, and config files used by your CGI programs and scripts are available. If you have CGI disabled, or if you make a policy that all CGI programs must be written in a compiled language such as C and statically linked, then you probably don't have to do any setup at all.</p>
<p>However, one thing you should do is tell syslogd about the chroot tree, so that merecat can still generate syslog messages. Check your system's syslogd man page for how to do this. In FreeBSD you would put something like this in /etc/rc.conf:</p> <pre>    syslogd_flags=&quot;-l /usr/local/www/data/dev/log&quot;

</pre><p>Substitute in your own chroot tree's pathname, of course. Don't worry about creating the log socket, syslogd wants to do that itself. (You may need to create the dev directory.) In Linux the flag is -a instead of -l, and there may be other differences.</p><h2>CGI</h2>
<p>Merecat httpd supports the CGI 1.1 spec., <a href="https://tools.ietf.org/html/rfc3875">https://tools.ietf.org/html/rfc3875</a>.</p>
<p>In order for a CGI program to be allowed to run, its name must match the pattern specified either at compile time, on the command line, or in the config file. This is a simple shell-style filename pattern. Use * to match any string not including a slash, or ** to match any string including slashes, or ? to match any single character. Multiple patterns separated by | can also be used. The patterns get checked against the filename part of the incoming URL. Remember to quote any wildcard characters so that the shell doesn't mess with them.</p>
<p>Restricting CGI programs to a single directory lets the site admin review them for security holes, and is strongly recommended. If there are individual users that you trust, you can enable their directories too using the pipe syntax, e.g. &quot;|/jef/**&quot;.</p>
<p>To disable CGI as a security measure, either disable the default <code>CGI_PATTERN</code> in merecat.h, or set the configuration file option to the empty string, like this: <code>cgi-pattern =</code> &quot;&quot;</p>
<p>Note: the current working directory when a CGI program gets run is the directory that the CGI program lives in. This isn't in the CGI 1.1 spec, but it's what most other HTTP servers do.</p>
<p>Relevant merecat.h defines: <code>CGI_PATTERN, CGI_TIMELIMIT, CGI_NICE, CGI_PATH, CGI_LD_LIBRARY_PATH, CGIBINDIR</code>.</p> <h2>BASIC AUTHENTICATION</h2>
<p>Basic authentication is available as an option at compile time. See the included configure script for details. When enabled, it uses a password file in the directory to be protected, called .htpasswd by default. This file is formatted as the familiar colon-separated username/encrypted-password pair, records delimited by newlines. The utility program <a href="/docs/linux/man/1-htpasswd/">htpasswd</a>(1) is included to help create and modify .htpasswd files.</p>
<p><code>merecat</code> can use a global .htpasswd file if started with the <code>-g</code> switch, or you can rely on a per directory file which also protects subdirectories.</p>
<p>Relevant merecat.h define: <code>AUTH_FILE</code></p> <h2>ACCESS RESTRICTION</h2>
<p>Access restriction is available as an option at compile time. If enabled, it uses an access file in the directory to be protected, called .htaccess by default. This file consists of a rule and a host address or a network range per line. Valid rules are:</p>
<dl> 
<dt><code>allow from</code></dt> 
<dd>The following host address or network range is allowed to access the requested directory and its files.</dd> 
<dt><code>deny from</code></dt> 
<dd>The following host address or network range is not allowed to access the requested directory and its files.</dd>
</dl>
<p>There are three ways to specify a valid host address or network range:</p>
<dl> 
<dt><code>IPv4 host address</code>,</dt> 
<dd>e.g. 10.2.3.4</dd> 
<dt><code>IPv4 network with subnet mask</code>,</dt> 
<dd>e.g. 10.0.0.0/255.255.0.0</dd> 
<dt><code>IPv4 network using CIDR notation</code>,</dt> 
<dd>e.g. 10.0.0.0/16</dd>
</dl>
<p><code>merecat</code> can use a global .htaccess file if started with the <code>-g</code> switch, or you can rely on a per directory file which also protects subdirectories.</p>
<p>Note that rules are processed in the same order as they are listed in the access file and that the first rule which matches the client's address is applied (there is no order clause).</p>
<p>So if there is no allow from 0.0.0.0/0 at the end of the file the default action is to deny access.</p>
<p>Relevant merecat.h define: <code>ACCESS_FILE</code></p> <h2>THROTTLING</h2>
<p>The throttle file lets you set maximum byte rates on URLs or URL groups. You can optionally set a minimum rate too. The format of the throttle file is very simple. A # starts a comment, and the rest of the line is ignored. Blank lines are ignored. The rest of the lines should consist of a pattern, whitespace, and a number. The pattern is a simple shell-style filename pattern, using ?/**/*, or multiple such patterns separated by |.</p>
<p>The numbers in the file are byte rates, specified in units of bytes per second. For comparison, a v.90 modem gives about 5000 B/s depending on compression, a double-B-channel ISDN line about 12800 B/s, and a T1 line is about 150000 B/s. If you want to set a minimum rate as well, use number-number.</p>
<p>Example:</p> <pre>  # throttle file for www.acme.com

  **              2000-100000  # limit total web usage to 2/3 of our T1,
                               # but never go below 2000 B/s
  **.jpg|**.gif   50000   # limit images to 1/3 of our T1
  **.mpg          20000   # and movies to even less
  jef/**          20000   # jef's pages are too popular</pre> <p>Throttling is implemented by checking each incoming URL filename against all of the patterns in the throttle file. The server accumulates statistics on how much bandwidth each pattern has accounted for recently (via a rolling average). If a URL matches a pattern that has been exceeding its specified limit, then the data returned is actually slowed down, with pauses between each block. If that's not possible (e.g. for CGI programs) or if the bandwidth has gotten way larger than the limit, then the server returns a special code saying &quot;try again later&quot;.</p>
<p>The minimum rates are implemented similarly. If too many people are trying to fetch something at the same time, throttling may slow down each connection so much that it's not really useable. Furthermore, all those slow connections clog up the server, using up file handles and connection slots. Setting a minimum rate says that past a certain point you should not even bother — the server returns the &quot;try again later&quot; code and the connection is not even started.</p>
<p>There is no provision for setting a maximum connections/second throttle, because throttling a request uses as much CPU as handling it, so there would be no point. There is also no provision for throttling the number of simultaneous connections on a per-URL basis. However you can control the overall number of connections for the whole server very simply, by setting the operating system's per-process file descriptor limit before starting merecat. Be sure to set the hard limit, not the soft limit.</p> <h2>MULTIHOMING</h2>
<p>Multihoming means using one machine to serve multiple hostnames. For instance, if you're an internet provider and you want to let all of your customers have customized web addresses, you might have www.joe.acme.com, www.jane.acme.com, and your own www.acme.com, all running on the same physical hardware. This feature is also known as virtual hosts. There are three steps to setting this up.</p>
<p>One, make DNS entries for all of the hostnames. The current way to do this, allowed by HTTP/1.1, is to use CNAME aliases, like so:</p> <pre>  www.acme.com IN A 192.100.66.1
  www.joe.acme.com IN CNAME www.acme.com
  www.jane.acme.com IN CNAME www.acme.com</pre> <p>However, this is incompatible with older HTTP/1.0 browsers. If you want to stay compatible, there is a different way - use A records instead, each with a different IP address, like so:</p> <pre>  www.acme.com IN A 192.100.66.1
  www.joe.acme.com IN A 192.100.66.200
  www.jane.acme.com IN A 192.100.66.201</pre> <p>This is bad because it uses extra IP addresses, a somewhat scarce resource. But if you want people with older browsers to be able to visit your sites, you still have to do it this way.</p>
<p>Step two. If you're using the modern CNAME method of multihoming, then you can skip this step. Otherwise, using the older multiple-IP-address method you must set up IP aliases or multiple interfaces for the extra addresses. You can use <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)'s alias command to tell the machine to answer to all of the different IP addresses. Example:</p> <pre>  ifconfig le0 www.acme.com
  ifconfig le0 www.joe.acme.com alias
  ifconfig le0 www.jane.acme.com alias</pre> <p>If your OS's version of ifconfig doesn't have an alias command, you're probably out of luck (but see <a href="http://www.acme.com/software/thttpd/notes.html">http://www.acme.com/software/thttpd/notes.html</a> for more info).</p>
<p>Third and last, you must set up merecat to handle the multiple hosts. The easiest way is with the <code>-v</code> flag. This works with either CNAME multihosting or multiple-IP multihosting. What it does is send each incoming request to a subdirectory based on the hostname it's intended for. All you have to do in order to set things up is to create those subdirectories in the directory where merecat will run. With the example above, you'd do like so:</p> <pre>  mkdir www.acme.com www.joe.acme.com www.jane.acme.com</pre> <p>If you're using old-style multiple-IP multihosting, you should also create symbolic links from the numeric addresses to the names, like so:</p> <pre>  ln -s www.acme.com 192.100.66.1
  ln -s www.joe.acme.com 192.100.66.200
  ln -s www.jane.acme.com 192.100.66.201</pre> <p>This lets the older HTTP/1.0 browsers find the right subdirectory.</p>
<p>There is an optional alternate step three if you're using multiple-IP multihosting: run a separate merecat process for each hostname This gives you more flexibility, since you can run each of these processes in separate directories, with different throttle files, etc. Example:</p> <pre>  merecat -r         /usr/www      www.acme.com
  merecat -r -u joe  /usr/www/joe  www.joe.acme.com
  merecat -r -u jane /usr/www/jane www.jane.acme.com</pre> <p>Remember, this multiple-process method does not work with CNAME multihosting — for that, you must use a single merecat process with the <code>-v</code> flag.</p> <h2>CUSTOM ERRORS</h2>
<p>merecat lets you define your own custom error pages for the various HTTP errors. There is a separate file for each error number, all stored in one special directory. The directory name is errors/, at the top of the web directory tree. The error files should be named errNNN.html, where NNN is the error number. So for example, to make a custom error page for the authentication failure error, which is number 401, you would put your HTML into the file errors/err401.html. If no custom error file is found for a given error number, then the usual built-in error page is generated.</p>
<p>In a virtual hosts setup you can also have different custom error pages for each host. In this case you put another errors/ directory in the top of that virtual host's web tree. <code>merecat</code> will look first in the virtual host errors directory, and then in the server-wide errors directory, and if neither of those has an appropriate error file then it will generate the built-in error.</p> <h2>NON-LOCAL REFERERS</h2>
<p>Sometimes another site on the net will embed your image files in their HTML files, which basically means they're stealing your bandwidth. You can prevent them from doing this by using non-local referer filtering. With this option, certain files can only be fetched via a local referer. The files have to be referenced by a local web page. If a web page on some other site references the files, that fetch will be blocked. There are three config file variables for this feature:</p>
<dl> 
<dt><code>url-pattern =</code> &quot;<var>**.jpg|**.gif|**.au|**.wav</var>&quot;</dt> 
<dd>A wildcard pattern for the URLs that should require a local referer. This is typically just image files, sound files, and so on. For example: <pre>  urlpat = &quot;**.jpg|**.gif|**.au|**.wav&quot;</pre> <p>For most sites, that one setting is all you need to enable referer filtering.</p> </dd> 
<dt><code>check-referer =</code> <var>&lt;true</var> | <var>false&gt;</var></dt> 
<dd>By default, requests with no referer at all, or a null referer, or a referer with no apparent hostname, are allowed. With this variable set, such requests are disallowed.</dd> 
<dt><code>local-pattern =</code> &quot;<var>PATTERN</var>&quot;</dt> 
<dd>A wildcard pattern that specifies the local host or hosts. This is used to determine if the host in the referer is local or not. If not specified it defaults to the actual local hostname.</dd>
</dl> <h2>SYMLINKS</h2>
<p><code>merecat</code> is very picky about symbolic links. Before delivering any file, it first checks each element in the path to see if it is a symbolic link, and expands them all out to get the final actual filename.</p>
<p>Along the way it checks for things like links with &quot;..&quot; that go above the server's directory, and absolute symlinks (ones that start with a /). These are prohibited as security holes, so the server returns an error page for them.</p>
<p>This means you cannot set up your web directory with a bunch of symlinks pointing to individual users' home web directories. Instead you do it the other way around — the user web directories are real subdirectories of the main web directory, and in each user's home directory there is a symlink pointing to their actual web directory.</p>
<p>The CGI pattern is also affected — it gets matched against the fully-expanded filename. So, if you have a single CGI directory but then put a symbolic link in it pointing somewhere else, that will not work. The CGI program will be treated as a regular file and returned to the client, instead of getting run. This could be confusing.</p> <h2>PERMISSIONS</h2>
<p><code>merecat</code> is also picky about file permissions. It wants data files (HTML, images) to be world readable. Readable by the group that the merecat process runs as is not enough — <code>merecat</code> checks explicitly for the world-readable bit. This is so that no one ever gets surprised by a file that's not set world-readable and yet somehow is readable by the HTTP server and therefore the *whole* world.</p>
<p>The same logic applies to directories. As with the standard UNIX <code>ls</code> program, <code>merecat</code> will only let you look at the contents of a directory if its read bit is on; but as with data files, this must be the world-read bit, not just the group-read bit.</p>
<p><code>merecat</code> also wants the execute bit to be *off* for data files. A file that is marked executable but doesn't match the CGI pattern might be a script or program that got accidentally left in the wrong directory. Allowing people to fetch the contents of the file might be a security breach, so this is prohibited. Of course if an executable file *does* match the CGI pattern, then it just gets run as a CGI.</p>
<p>In summary, data files should be mode 644 (rw-r--r--), directories should be 755 (rwxr-xr-x) if you want to allow indexing and 711 (rwx--x--x) to disallow it, and CGI programs should be mode 755 (rwxr-xr-x) or 711 (rwx--x--x).</p> <h2>LOGS</h2>
<p><code>merecat</code> does all of its logging via <a href="/docs/linux/man/3-syslog/">syslog</a>(3). All log messages are prepended with the program name, unless the command line option <code>-I</code> <var>IDENT</var> is used. The facility defaults to <var>LOG_DAEMON</var>. Aside from error messages, there are only a few log entry types of interest, all fairly similar to CERN Common Log Format:</p> <pre>  Aug  6 15:40:34 acme merecat[583]: 165.113.207.103 - - &quot;GET /file&quot; 200 357
  Aug  6 15:40:43 acme merecat[583]: 165.113.207.103 - - &quot;HEAD /file&quot; 200 0
  Aug  6 15:41:16 acme merecat[583]: referer http://www.acme.com/ -&gt; /dir
  Aug  6 15:41:16 acme merecat[583]: user-agent Mozilla/1.1N</pre> <p>Note that <code>merecat</code> does not translate numeric IP addresses into domain names. This is both to save time and as a minor security measure (the numeric address is harder to spoof).</p>
<p>If started in the foreground, <code>-n</code>, and with debug log level, <code>-l</code> <var>debug</var>, logs will also be printed on stderr, unless the user also requested <code>-s</code>. However, not all systems support the <var>LOG_PERROR</var> option to <code>openlog</code>().</p>
<p>Relevant merecat.h define: <code>LOG_FACILITY.</code></p> <h2>SIGNALS</h2>
<p><code>merecat</code> handles a couple of signals, which you can send via the standard UNIX <a href="/docs/linux/man/1-kill/">kill</a>(1) command:</p>
<dl> 
<dt><code>INT,TERM</code></dt> 
<dd>These signals tell <code>merecat</code> to shut down immediately.</dd> 
<dt><code>USR1</code></dt> 
<dd>This signal tells <code>merecat</code> to toggle log level, between current log level and LOG_DEBUG. If <code>merecat</code> was started with LOG_DEBUG the toggle will be to LOG_NOTICE, which is the default log level.</dd> 
<dt><code>USR2</code></dt> 
<dd>This signal tells <code>merecat</code> to generate the statistics syslog messages immediately, instead of waiting for the regular hourly update.</dd>
</dl> <h2>SEE ALSO</h2>
<p>merecat.conf(5), ssi(8), <a href="/docs/linux/man/1-htpasswd/">htpasswd</a>(1)</p> <h2>AUTHORS</h2><p>Jef Poskanzer ⟨jef@mail.acme.com⟩ wrote the famous <code>thttpd</code> which <code>merecat</code> is based on. <br/> Joachim Wiberg ⟨troglobit@gmail.com⟩ introduced all new shiny bugs.</p> <h2>THANKS</h2>
<p><code>merecat</code> is a fork of <code>sthttpd</code>, which in turn is a fork of <code>thttpd</code>. So first and foremost, a huge thanks to Jef Poskanzer for creating <code>thttpd</code> and making it open source under the simplified 2-clause BSD license! Anthony G. Basile deserves another thank you, for merging Gentoo patches and refactoring the build system in <code>sthttpd</code>.</p>
<p>Also, many thanks to contributors, reviewers, testers: John LoVerso, Jordan Hayes, Chris Torek, Jim Thompson, Barton Schaffer, Geoff Adams, Dan Kegel, John Hascall, Bennett Todd, KIKUCHI Takahiro, Catalin Ionescu, Anders Bornäs, and Martin Olsson. Special thanks to Craig Leres for substantial debugging and development during the early days of <code>thttpd</code>.</p>

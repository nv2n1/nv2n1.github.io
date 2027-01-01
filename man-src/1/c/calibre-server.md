---
title: "calibre-server(1)"
name: "calibre-server"
section: "1"
letter: "c"
url: "/docs/linux/man/1-calibre-server/"
description: "calibre-server – calibre-server"
---

<p>calibre-server – calibre-server</p> 
<pre>calibre-server [options] [path to library folder...]
</pre>
<p>Start the calibre Content server. The calibre Content server exposes your calibre libraries over the internet. You can specify the path to the library folders as arguments to <b>calibre-server</b>. If you do not specify any paths, all the libraries that the main calibre program knows about will be used.</p>
<p>Whenever you pass arguments to <b>calibre-server</b> that have spaces in them, enclose the arguments in quotation marks. For example: &quot;/some path/with spaces&quot;</p> <h2>[OPTIONS]</h2> <dl> 
<dt><b>--access-log</b></dt> 
<dd>Path to the access log file. This log contains information about clients connecting to the server and making requests. By default no access logging is done.</dd>
</dl><dl> 
<dt><b>--ajax-timeout</b></dt> 
<dd>Time (in seconds) to wait for a response from the server when making queries.</dd>
</dl><dl> 
<dt><b>--auth-mode</b></dt> 
<dd>Choose the type of authentication used. Set the HTTP authentication mode used by the server. Set to <b>&quot;</b>basic<b>&quot;</b> if you are putting this server behind an SSL proxy. Otherwise, leave it as <b>&quot;</b>auto<b>&quot;</b>, which will use <b>&quot;</b>basic<b>&quot;</b> if SSL is configured otherwise it will use <b>&quot;</b>digest<b>&quot;</b>.</dd>
</dl><dl> 
<dt><b>--auto-reload</b></dt> 
<dd>Automatically reload server when source code changes. Useful for development. You should also specify a small value for the shutdown timeout.</dd>
</dl><dl> 
<dt><b>--ban-after</b></dt> 
<dd>Number of login failures for ban. The number of login failures after which an IP address is banned</dd>
</dl><dl> 
<dt><b>--ban-for</b></dt> 
<dd>Ban IP addresses that have repeated login failures. Temporarily bans access for IP addresses that have repeated login failures for the specified number of minutes. Useful to prevent attempts at guessing passwords. If set to zero, no banning is done.</dd>
</dl><dl> 
<dt><b>--book-list-mode</b></dt> 
<dd>Choose the default book list mode. Set the default book list mode that will be used for new users. Individual users can override the default in their own settings. The default is to use a cover grid.</dd>
</dl><dl> 
<dt><b>--compress-min-size</b></dt> 
<dd>Minimum size for which responses use data compression (in bytes).</dd>
</dl><dl> 
<dt><b>--custom-list-template</b></dt> 
<dd>Path to a JSON file containing a template for the custom book list mode. The easiest way to create such a template file is to go to Preferences-&gt; Sharing over the net-&gt; Book list template in calibre, create the template and export it.</dd>
</dl><dl> 
<dt><b>--daemonize</b></dt> 
<dd>Run process in background as a daemon (Linux only).</dd>
</dl><dl> 
<dt><b>--displayed-fields</b></dt> 
<dd>Restrict displayed user-defined fields. Comma separated list of user-defined metadata fields that will be displayed by the Content server in the /opds and /mobile views. If you specify this option, any fields not in this list will not be displayed. For example: my_rating,my_tags</dd>
</dl><dl> 
<dt><b>--enable-allow-socket-preallocation, --disable-allow-socket-preallocation</b></dt> 
<dd>Socket pre-allocation, for example, with systemd socket activation. By default, this option is enabled.</dd>
</dl><dl> 
<dt><b>--enable-auth, --disable-auth</b></dt> 
<dd>Password based authentication to access the server. Normally, the server is unrestricted, allowing anyone to access it. You can restrict access to predefined users with this option. By default, this option is disabled.</dd>
</dl><dl> 
<dt><b>--enable-fallback-to-detected-interface, --disable-fallback-to-detected-interface</b></dt> 
<dd>Fallback to auto-detected interface. If for some reason the server is unable to bind to the interface specified in the listen_on option, then it will try to detect an interface that connects to the outside world and bind to that. By default, this option is enabled.</dd>
</dl><dl> 
<dt><b>--enable-local-write, --disable-local-write</b></dt> 
<dd>Allow un-authenticated local connections to make changes. Normally, if you do not turn on authentication, the server operates in read-only mode, so as to not allow anonymous users to make changes to your calibre libraries. This option allows anybody connecting from the same computer as the server is running on to make changes. This is useful if you want to run the server without authentication but still use calibredb to make changes to your calibre libraries. Note that turning on this option means any program running on the computer can make changes to your calibre libraries. In particular, the Firefox web browser allows arbitrary websites to do so as well. By default, this option is disabled.</dd>
</dl><dl> 
<dt><b>--enable-log-not-found, --disable-log-not-found</b></dt> 
<dd>Log HTTP 404 (Not Found) requests. Normally, the server logs all HTTP requests for resources that are not found. This can generate a lot of log spam, if your server is targeted by bots. Use this option to turn it off. By default, this option is enabled.</dd>
</dl><dl> 
<dt><b>--enable-use-bonjour, --disable-use-bonjour</b></dt> 
<dd>Advertise OPDS feeds via BonJour. Advertise the OPDS feeds via the BonJour service, so that OPDS based reading apps can detect and connect to the server automatically. By default, this option is enabled.</dd>
</dl><dl> 
<dt><b>--enable-use-sendfile, --disable-use-sendfile</b></dt> 
<dd>Zero copy file transfers for increased performance. This will use zero-copy in-kernel transfers when sending files over the network, increasing performance. However, it can cause corrupted file transfers on some broken filesystems. If you experience corrupted file transfers, turn it off. By default, this option is enabled.</dd>
</dl><dl> 
<dt><b>--help, -h</b></dt> 
<dd>show this help message and exit</dd>
</dl><dl> 
<dt><b>--ignored-fields</b></dt> 
<dd>Ignored user-defined metadata fields. Comma separated list of user-defined metadata fields that will not be displayed by the Content server in the /opds and /mobile views. For example: my_rating,my_tags</dd>
</dl><dl> 
<dt><b>--listen-on</b></dt> 
<dd>The interface on which to listen for connections. The default is to listen on all available IPv6 and IPv4 interfaces. You can change this to, for example, <b>&quot;</b>127.0.0.1<b>&quot;</b> to only listen for IPv4 connections from the local machine, or to <b>&quot;</b>0.0.0.0<b>&quot;</b> to listen to all incoming IPv4 connections.</dd>
</dl><dl> 
<dt><b>--log</b></dt> 
<dd>Path to log file for server log. This log contains server information and errors, not access logs. By default it is written to stdout.</dd>
</dl><dl> 
<dt><b>--manage-users</b></dt> 
<dd>Manage the database of users allowed to connect to this server. You can use it in automated mode by adding a --. See calibre-server <b>--manage-users</b> <b>--</b> help for details. See also the <b>--userdb</b> option.</dd>
</dl><dl> 
<dt><b>--max-header-line-size</b></dt> 
<dd>Max. size of single HTTP header (in KB).</dd>
</dl><dl> 
<dt><b>--max-job-time</b></dt> 
<dd>Maximum time for worker processes. Maximum amount of time worker processes are allowed to run (in minutes). Set to zero for no limit.</dd>
</dl><dl> 
<dt><b>--max-jobs</b></dt> 
<dd>Maximum number of worker processes. Worker processes are launched as needed and used for large jobs such as preparing a book for viewing, adding books, converting, etc. Normally, the max. number of such processes is based on the number of CPU cores. You can control it by this setting.</dd>
</dl><dl> 
<dt><b>--max-log-size</b></dt> 
<dd>Max. log file size (in MB). The maximum size of log files, generated by the server. When the log becomes larger than this size, it is automatically rotated. Set to zero to disable log rotation.</dd>
</dl><dl> 
<dt><b>--max-opds-items</b></dt> 
<dd>Maximum number of books in OPDS feeds. The maximum number of books that the server will return in a single OPDS acquisition feed.</dd>
</dl><dl> 
<dt><b>--max-opds-ungrouped-items</b></dt> 
<dd>Maximum number of ungrouped items in OPDS feeds. Group items in categories such as author/tags by first letter when there are more than this number of items. Set to zero to disable.</dd>
</dl><dl> 
<dt><b>--max-request-body-size</b></dt> 
<dd>Max. allowed size for files uploaded to the server (in MB).</dd>
</dl><dl> 
<dt><b>--num-per-page</b></dt> 
<dd>Number of books to show in a single page. The number of books to show in a single page in the browser.</dd>
</dl><dl> 
<dt><b>--pidfile</b></dt> 
<dd>Write process PID to the specified file</dd>
</dl><dl> 
<dt><b>--port</b></dt> 
<dd>The port on which to listen for connections.</dd>
</dl><dl> 
<dt><b>--search-the-net-urls</b></dt> 
<dd>Path to a JSON file containing URLs for the <b>&quot;</b>Search the internet<b>&quot;</b> feature. The easiest way to create such a file is to go to Preferences-&gt; Sharing over the net-&gt;Search the internet in calibre, create the URLs and export them.</dd>
</dl><dl> 
<dt><b>--shutdown-timeout</b></dt> 
<dd>Total time in seconds to wait for clean shutdown.</dd>
</dl><dl> 
<dt><b>--ssl-certfile</b></dt> 
<dd>Path to the SSL certificate file.</dd>
</dl><dl> 
<dt><b>--ssl-keyfile</b></dt> 
<dd>Path to the SSL private key file.</dd>
</dl><dl> 
<dt><b>--timeout</b></dt> 
<dd>Time (in seconds) after which an idle connection is closed.</dd>
</dl><dl> 
<dt><b>--trusted-ips</b></dt> 
<dd>Allow un-authenticated connections from specific IP addresses to make changes. Normally, if you do not turn on authentication, the server operates in read-only mode, so as to not allow anonymous users to make changes to your calibre libraries. This option allows anybody connecting from the specified IP addresses to make changes. Must be a comma separated list of address or network specifications. This is useful if you want to run the server without authentication but still use calibredb to make changes to your calibre libraries. Note that turning on this option means anyone connecting from the specified IP addresses can make changes to your calibre libraries.</dd>
</dl><dl> 
<dt><b>--url-prefix</b></dt> 
<dd>A prefix to prepend to all URLs. Useful if you wish to run this server behind a reverse proxy. For example use, /calibre as the URL prefix.</dd>
</dl><dl> 
<dt><b>--userdb</b></dt> 
<dd>Path to the user database to use for authentication. The database is a SQLite file. To create it use <b>--manage-users</b>. You can read more about managing users at: &lt;https://manual.calibre-ebook.com/server.html#managing-user-accounts-from-the-command-line-only&gt;</dd>
</dl><dl> 
<dt><b>--version</b></dt> 
<dd>show program<b>'</b>s version number and exit</dd>
</dl><dl> 
<dt><b>--worker-count</b></dt> 
<dd>Number of worker threads used to process requests.</dd>
</dl><h2>Author</h2>
<p>Kovid Goyal</p> <h2>Copyright</h2>
<p>Kovid Goyal</p>

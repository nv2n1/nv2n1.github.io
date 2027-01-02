---
title: "gunicorn3(1)"
name: "gunicorn3"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gunicorn3/"
description: "gunicorn – HTTP/WSGI/ASGI server"
---

<p>gunicorn – HTTP/WSGI/ASGI server</p> <h2>DESCRIPTION</h2>
<p>usage: gunicorn [OPTIONS] [APP_MODULE]</p> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-c</b>, <b>--config</b> CONFIG</dt> 
<dd>:ref:`The Gunicorn config file&lt;configuration_file&gt;`.</dd> 
<dt><b>-b</b>, <b>--bind</b> ADDRESS</dt> 
<dd>The socket to bind.</dd> 
<dt><b>--backlog</b> INT</dt> 
<dd>The maximum number of pending connections.</dd> 
<dt><b>-w</b>, <b>--workers</b> INT</dt> 
<dd>The number of worker processes for handling requests.</dd> 
<dt><b>-k</b>, <b>--worker-class</b> STRING</dt> 
<dd>The type of workers to use.</dd> 
<dt><b>--threads</b> INT</dt> 
<dd>The number of worker threads for handling requests.</dd> 
<dt><b>--worker-connections</b> INT</dt> 
<dd>The maximum number of simultaneous clients.</dd> 
<dt><b>--max-requests</b> INT</dt> 
<dd>The maximum number of requests a worker will process before restarting.</dd> 
<dt><b>--max-requests-jitter</b> INT</dt> 
<dd>The maximum jitter to add to the *max_requests* setting.</dd> 
<dt><b>-t</b>, <b>--timeout</b> INT</dt> 
<dd>Workers silent for more than this many seconds are killed and restarted.</dd> 
<dt><b>--graceful-timeout</b> INT</dt> 
<dd>Timeout for graceful workers restart in seconds.</dd> 
<dt><b>--keep-alive</b> INT</dt> 
<dd>The number of seconds to wait for requests on a KeepAlive connection.</dd> 
<dt><b>--limit-request-line</b> INT</dt> 
<dd>The maximum size of HTTP request line in bytes.</dd> 
<dt><b>--limit-request-fields</b> INT</dt> 
<dd>Limit the number of HTTP headers fields in a request.</dd> 
<dt><b>--limit-request-field_size</b> INT</dt> 
<dd>Limit the allowed size of an HTTP request header field.</dd> 
<dt><b>--reload</b></dt> 
<dd>Restart workers when code changes.</dd> 
<dt><b>--reload-engine</b> STRING</dt> 
<dd>The implementation that should be used to power :ref:`reload`.</dd> 
<dt><b>--reload-extra-file</b> FILES</dt> 
<dd>Extends :ref:`reload` option to also watch and reload on additional files</dd> 
<dt><b>--spew</b></dt> 
<dd>Install a trace function that spews every line executed by the server.</dd> 
<dt><b>--check-config</b></dt> 
<dd>Check the configuration and exit. The exit status is 0 if the</dd> 
<dt><b>--print-config</b></dt> 
<dd>Print the configuration settings as fully resolved. Implies :ref:`check-config`.</dd> 
<dt><b>--preload</b></dt> 
<dd>Load application code before the worker processes are forked.</dd> 
<dt><b>--no-sendfile</b></dt> 
<dd>Disables the use of ``sendfile()``.</dd> 
<dt><b>--reuse-port</b></dt> 
<dd>Set the ``SO_REUSEPORT`` flag on the listening socket.</dd> 
<dt><b>--chdir</b> CHDIR</dt> 
<dd>Change directory to specified directory before loading apps.</dd> 
<dt><b>-D</b>, <b>--daemon</b></dt> 
<dd>Daemonize the Gunicorn process.</dd> 
<dt><b>-e</b>, <b>--env</b> ENV</dt> 
<dd>Set environment variables in the execution environment.</dd> 
<dt><b>-p</b>, <b>--pid</b> FILE</dt> 
<dd>A filename to use for the PID file.</dd> 
<dt><b>--worker-tmp-dir</b> DIR</dt> 
<dd>A directory to use for the worker heartbeat temporary file.</dd> 
<dt><b>-u</b>, <b>--user</b> USER</dt> 
<dd>Switch worker processes to run as this user.</dd> 
<dt><b>-g</b>, <b>--group</b> GROUP</dt> 
<dd>Switch worker process to run as this group.</dd> 
<dt><b>-m</b>, <b>--umask</b> INT</dt> 
<dd>A bit mask for the file mode on files written by Gunicorn.</dd> 
<dt><b>--initgroups</b></dt> 
<dd>If true, set the worker process's group access list with all of the</dd> 
<dt><b>--forwarded-allow-ips</b> STRING</dt> 
<dd>Front-end's IP addresses or networks from which allowed to handle</dd> 
<dt><b>--access-logfile</b> FILE</dt> 
<dd>The Access log file to write to.</dd> 
<dt><b>--disable-redirect-access-to-syslog</b></dt> 
<dd>Disable redirect access logs to syslog.</dd> 
<dt><b>--access-logformat</b> STRING</dt> 
<dd>The access log format.</dd> 
<dt><b>--error-logfile</b>, <b>--log-file</b> FILE</dt> 
<dd>The Error log file to write to.</dd> 
<dt><b>--log-level</b> LEVEL</dt> 
<dd>The granularity of Error log outputs.</dd> 
<dt><b>--capture-output</b></dt> 
<dd>Redirect stdout/stderr to specified file in :ref:`errorlog`.</dd> 
<dt><b>--logger-class</b> STRING</dt> 
<dd>The logger you want to use to log events in Gunicorn.</dd> 
<dt><b>--log-config</b> FILE</dt> 
<dd>The log config file to use.</dd> 
<dt><b>--log-config-json</b> FILE</dt> 
<dd>The log config to read config from a JSON file</dd> 
<dt><b>--log-syslog-to</b> SYSLOG_ADDR</dt> 
<dd>Address to send syslog messages.</dd> 
<dt><b>--log-syslog</b></dt> 
<dd>Send *Gunicorn* logs to syslog.</dd> 
<dt><b>--log-syslog-prefix</b> SYSLOG_PREFIX</dt> 
<dd>Makes Gunicorn use the parameter as program-name in the syslog entries.</dd> 
<dt><b>--log-syslog-facility</b> SYSLOG_FACILITY</dt> 
<dd>Syslog facility name</dd> 
<dt><b>-R</b>, <b>--enable-stdio-inheritance</b></dt> 
<dd>Enable stdio inheritance.</dd> 
<dt><b>--statsd-host</b> STATSD_ADDR</dt> 
<dd>The address of the StatsD server to log to.</dd> 
<dt><b>--dogstatsd-tags</b> DOGSTATSD_TAGS</dt> 
<dd>A comma-delimited list of datadog statsd (dogstatsd) tags to append to</dd> 
<dt><b>--statsd-prefix</b> STATSD_PREFIX</dt> 
<dd>Prefix to use when emitting statsd metrics (a trailing ``.`` is added,</dd> 
<dt><b>--enable-backlog-metric</b></dt> 
<dd>Enable socket backlog metric (only supported on Linux).</dd> 
<dt><b>-n</b>, <b>--name</b> STRING</dt> 
<dd>A base to use with setproctitle for process naming.</dd> 
<dt><b>--pythonpath</b> STRING</dt> 
<dd>A comma-separated list of directories to add to the Python path.</dd> 
<dt><b>--paste</b>, <b>--paster</b> STRING</dt> 
<dd>Load a PasteDeploy config file. The argument may contain a ``#``</dd> 
<dt><b>--proxy-protocol</b> [MODE]</dt> 
<dd>Enable PROXY protocol support.</dd> 
<dt><b>--proxy-allow-from</b> PROXY_ALLOW_IPS</dt> 
<dd>Front-end's IP addresses or networks from which allowed accept</dd> 
<dt><b>--protocol</b> STRING</dt> 
<dd>The protocol for incoming connections.</dd> 
<dt><b>--uwsgi-allow-from</b> UWSGI_ALLOW_IPS</dt> 
<dd>IPs allowed to send uWSGI protocol requests (comma separated).</dd> 
<dt><b>--keyfile</b> FILE</dt> 
<dd>SSL key file</dd> 
<dt><b>--certfile</b> FILE</dt> 
<dd>SSL certificate file</dd> 
<dt><b>--ssl-version</b> SSL_VERSION</dt> 
<dd>SSL version to use (see stdlib ssl module's).</dd> 
<dt><b>--cert-reqs</b> CERT_REQS</dt> 
<dd>Whether client certificate is required (see stdlib ssl module's)</dd> 
<dt><b>--ca-certs</b> FILE</dt> 
<dd>CA certificates file</dd> 
<dt><b>--suppress-ragged-eofs</b></dt> 
<dd>Suppress ragged EOFs (see stdlib ssl module's)</dd> 
<dt><b>--do-handshake-on-connect</b></dt> 
<dd>Whether to perform SSL handshake on socket connect (see stdlib ssl module's)</dd> 
<dt><b>--ciphers</b> CIPHERS</dt> 
<dd>SSL Cipher suite to use, in the format of an OpenSSL cipher list.</dd> 
<dt><b>--http-protocols</b> STRING</dt> 
<dd>HTTP protocol versions to support (comma-separated, order = preference).</dd> 
<dt><b>--http2-max-concurrent-streams</b> INT</dt> 
<dd>Maximum number of concurrent HTTP/2 streams per connection.</dd> 
<dt><b>--http2-initial-window-size</b> INT</dt> 
<dd>Initial HTTP/2 flow control window size in bytes.</dd> 
<dt><b>--http2-max-frame-size</b> INT</dt> 
<dd>Maximum HTTP/2 frame payload size in bytes.</dd> 
<dt><b>--http2-max-header-list-size</b> INT</dt> 
<dd>Maximum size of HTTP/2 header list in bytes (HPACK protection).</dd> 
<dt><b>--paste-global</b> CONF</dt> 
<dd>Set a PasteDeploy global config variable in ``key=value`` form.</dd> 
<dt><b>--permit-obsolete-folding</b></dt> 
<dd>Permit requests employing obsolete HTTP line folding mechanism</dd> 
<dt><b>--strip-header-spaces</b></dt> 
<dd>Strip spaces present between the header name and the the ``:``.</dd> 
<dt><b>--permit-unconventional-http-method</b></dt> 
<dd>Permit HTTP methods not matching conventions, such as IANA registration guidelines</dd> 
<dt><b>--permit-unconventional-http-version</b></dt> 
<dd>Permit HTTP version not matching conventions of 2023</dd> 
<dt><b>--casefold-http-method</b></dt> 
<dd>Transform received HTTP methods to uppercase</dd> 
<dt><b>--forwarder-headers</b> FORWARDER_HEADERS</dt> 
<dd>A list containing upper-case header field names that the front-end proxy</dd> 
<dt><b>--header-map</b> HEADER_MAP</dt> 
<dd>Configure how header field names are mapped into environ</dd> 
<dt><b>--asgi-loop</b> STRING</dt> 
<dd>Event loop implementation for ASGI workers.</dd> 
<dt><b>--asgi-lifespan</b> STRING</dt> 
<dd>Control ASGI lifespan protocol handling.</dd> 
<dt><b>--asgi-disconnect-grace-period</b> INT</dt> 
<dd>Grace period (seconds) for ASGI apps to handle client disconnects.</dd> 
<dt><b>--http-parser</b> STRING</dt> 
<dd>HTTP parser implementation for ASGI workers.</dd> 
<dt><b>--root-path</b> STRING</dt> 
<dd>The root path for ASGI applications.</dd> 
<dt><b>--dirty-app</b> STRING</dt> 
<dd>Dirty applications to load in the dirty worker pool.</dd> 
<dt><b>--dirty-workers</b> INT</dt> 
<dd>The number of dirty worker processes.</dd> 
<dt><b>--dirty-timeout</b> INT</dt> 
<dd>Timeout for dirty task execution in seconds.</dd> 
<dt><b>--dirty-threads</b> INT</dt> 
<dd>The number of threads per dirty worker.</dd> 
<dt><b>--dirty-graceful-timeout</b> INT</dt> 
<dd>Timeout for graceful dirty worker shutdown in seconds.</dd> 
<dt><b>--control-socket</b> PATH</dt> 
<dd>Unix socket path for control interface.</dd> 
<dt><b>--control-socket-mode</b> INT</dt> 
<dd>Permission mode for control socket.</dd> 
<dt><b>--no-control-socket</b></dt> 
<dd>Disable control socket.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gunicorn</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gunicorn</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gunicorn</b></dd>
</dl>
<p>should give you access to the complete manual.</p>

---
title: "mpd-sima(1)"
name: "mpd-sima"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mpd-sima/"
description: "mpd-sima – mpd-sima will try to maintain some titles ahead in the queue following different policies."
---

<p>mpd-sima – mpd-sima will try to maintain some titles ahead in the queue following different policies.</p> <h2>SYNOPSYS</h2>
<p><b>mpd-sima [--daemon] [--config=conf_file] [--var-dir=var_directory] [--pid=pid_file] [--log=log_file] [--log-level=log_level] [--host=mpd_host] [--mpd_port=mpd_port]</b></p>
<p><b>mpd-sima {{-h | --help} --version}</b></p>
<p><b>mpd-sima [--config=conf_file] config-test</b></p>
<p><b>mpd-sima [--var-dir=var_directory] create-db</b></p>
<p><b>mpd-sima […] generate-config</b></p>
<p><b>mpd-sima [--var-dir=var_directory] purge-history</b></p>
<p><b>mpd-sima bl-view</b></p>
<p><b>mpd-sima bl-add-artist [artist]</b></p>
<p><b>mpd-sima bl-add-album [album]</b></p>
<p><b>mpd-sima bl-add-track [track]</b></p>
<p><b>mpd-sima bl-delete id</b></p>
<p><b>mpd-sima random [nbtracks]</b></p> <h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>mpd-sima</b> commands.</p>
<p>At start up default configuration is first overridden by user configuration in mpd_sima.cfg (see FILES) and finally command lines options are honored. For instance you can override default MPD host (localhost) in your configuration file or with <b>-S my_mpd_server.local</b> option. For default configuration see CONFIGURATION. See also environment variables special case for MPD host and port in ENVIRONMENT.</p> <h2>OPTIONS</h2>
<p>The program follows the usual GNU command line syntax, with long options starting with two dashes ('-'). A summary of options is included below.</p> <dl> 
<dt><b><b>-h</b>; <b>--help</b></b></dt> 
<dd>Print help and exit.</dd> 
<dt><b><b>--version</b></b></dt> 
<dd>Print version and exit.</dd> 
<dt><b><b>--daemon</b></b></dt> 
<dd>Start as a daemon. Log redirected to <b>/dev/null</b>, usually setting <b>--log</b> and <b>--pid</b> options in daemon mode are a good idea to monitor/stop the process.</dd> 
<dt><b><b>-p pid_file</b>; <b>--pid=pid_file</b></b></dt> 
<dd>Use the specific file pid_file to store pid to. <p>Default is not to store pid info.</p> </dd> 
<dt><b><b>-l log_file</b>; <b>--log=log_file</b></b></dt> 
<dd>Use the specific file log_file to log messages to. <p>Default is to log to stdout/stderr.</p> </dd> 
<dt><b><b>-v log_level</b>; <b>--log-level=log_level</b></b></dt> 
<dd>Verbosity in [debug,info,warning,error]. <p>Default is to log info messages.</p> </dd> 
<dt><b><b>-c conf_file</b>; <b>--config=conf_file</b></b></dt> 
<dd>Use the specific file conf_file to set up configuration instead of looking for the default user configuration file. <p>Default is to look for <b>$</b><i>{XDG_CONFIG_HOME</i><b>}/mpd_sima/mpd_sima.cfg</b>. CLI option overrides any equivalent mentioned in configuration file, ie. launching mpd-sima with <b>--port</b> CLI option will ignore port setting in configuration file.</p> <p>For more details on configuration file see also FILES and CONFIGURATION sections.</p> </dd> 
<dt><b><b>--var-dir=var_directory</b></b></dt> 
<dd>Use the specific path var_directory to look for (or create) var files (ie. database) instead of looking at the default user data location. <p>Default is to look in <b>$</b><i>{XDG_DATA_HOME</i><b>}/mpd_sima/</b>. Concerning <b>XDG_DATA_HOME</b> see also FILES section.</p> </dd> 
<dt><b><b>-S mpd_host</b>; <b>--host=mpd_host</b></b></dt> 
<dd>Use the specific host mpd_host as MPD server.mpd_host can be an IP or a fully qualified domain name as long as your system can resolve it. This overrides MPD_HOST environment variable. Default is <i>localhost</i>. <p>See also ENVIRONMENT section.</p> </dd> 
<dt><b><b>-P mpd_port</b>; <b>--port=mpd_port</b></b></dt> 
<dd>Use the specific port number mpd_port on MPD server. This overrides MPD_PORT environment variable.Default is <i>6600</i>. <p>See also ENVIRONMENT section</p> </dd>
</dl><h2>COMMAND ARGUMENTS</h2> <dl> 
<dt><b><b>config-test</b></b></dt> 
<dd>Test configuration file and exit. Uses the configuration file specified with <b>--config</b> or default location. Default is to use $XDG_CONFIG_HOME/mpd_sima/mpd_sima.cfg. <p>config-test tests MPD connection and Tags plugin configuration.</p> </dd> 
<dt><b><b>create-db</b></b></dt> 
<dd>Create the database and exit. Uses folder specified with <b>--var-dir</b> or default directory. <p>Default is to use <b>$</b><i>{XDG_DATA_HOME</i><b>}/mpd_sima/</b> (see CONFIGURATION section for more).</p> </dd> 
<dt><b><b>generate-config</b></b></dt> 
<dd>Generate a sample configuration file according to the current CLI options and environment variables. The configuration is written on stdout.</dd> 
<dt><b><b>purge-history</b></b></dt> 
<dd>Purge play history in the database and exit. Uses folder specified with <b>--var-dir</b> or default directory. <p>Default is to use <b>$</b><i>{XDG_DATA_HOME</i><b>}/mpd_sima/</b> (see FILES section for more).</p> </dd> 
<dt><b><b>bl-view</b></b></dt> 
<dd>View blocklist, useful to get entry IDs to remove with delete command.</dd> 
<dt><b><b>bl-add-artist artist</b></b></dt> 
<dd>Add artist to the blocklist. If artist is not provided, try to get the currently playing artist.</dd> 
<dt><b><b>bl-add-album album</b></b></dt> 
<dd>Add album to the blocklist. If album is not provided, try to get the currently playing album.</dd> 
<dt><b><b>bl-add-track track</b></b></dt> 
<dd>Add track to the blocklist. If track is not provided, try to get the currently playing track.</dd> 
<dt><b><b>bl-delete id</b></b></dt> 
<dd>Remove blocklist entry referenced by its id. Use bloclist view command to get the id.</dd> 
<dt><b><b>random [nbtracks]</b></b></dt> 
<dd>Starts in random mode overriding internal plugin configuration. If <i>nbtracks</i> is provided, as many tracks will be queued (defaults to one).</dd>
</dl><h2>ENVIRONMENT</h2> <dl> 
<dt><b><b>MPD_HOST</b>, <b>MPD_PORT</b></b></dt> 
<dd>mpd-sima will look for MPD_HOST and MPD_PORT to override built-in configuration (set to &quot;localhost:6600&quot;). <p>mpd-sima expects MPD_HOST syntax as documented in mpc manual, cf. <b><a href="/docs/linux/man/1-mpc/">mpc</a>(1)</b>. To use a password, provide a value of the form <b>password@host</b>.</p> </dd> 
<dt><b><b>HTTP_PROXY</b>, <b>HTTPS_PROXY</b></b></dt> 
<dd>mpd-sima honors HTTP_PROXY environment variables.</dd>
</dl><h2>CONFIGURATION</h2> <dl> 
<dt><b><b>mpd_sima.cfg</b></b></dt> 
<dd><b>mpd_sima.cfg</b> is read if present. Otherwise built-in defaults are used. An example should be provided in the tarball within <b>doc/examples/</b>. On Debian system please look in <b>/usr/share/doc/mpd-sima</b>.</dd>
</dl><p><b>DEFAULTS</b></p> <p>Default is to look for MPD server at localhost:6600 (or <b>MPD_HOST</b>/<b>MPD_PORT</b> env. var. if set).</p><p>The default plugins will use Last.fm to find similar tracks to queue and fallback to random if nothing if found.</p>
<p>The get the defaults as detected by mpd-sima on your system you can run mpd-sima to print the config:</p>
<p><b>mpd-sima generate-config</b></p>
<p>For details about mpd_sima.cfg refer to the manual <b>mpd_sima.cfg(5)</b></p> <h2>FILES</h2> <dl> 
<dt><b><b>$</b><i>{XDG_CONFIG_HOME</i><b>}/mpd_sima/mpd_sima.cfg</b></b></dt> 
<dd>Configuration file.</dd> 
<dt><b><b>$</b><i>{XDG_DATA_HOME</i><b>}/mpd_sima/sima.db</b></b></dt> 
<dd>SQLite internal DB file. Stores play history and blocklists.</dd> 
<dt><b><b>$</b><i>{XDG_DATA_HOME</i><b>}/mpd_sima/WEB_SERVICE/</b></b></dt> 
<dd>HTTP cache.</dd>
</dl><p>Usually <b>XDG_DATA_HOME</b> is set to <b>$</b><i>{HOME</i><b>}/.local/share</b> and <b>XDG_CONFIG_HOME</b> to <b>$</b><i>{HOME</i><b>}/.config</b> (for regular users). You may override them using command line option <b>--var-dir</b> and <b>--config</b> (cf. <b>mpd-sima(1)</b>)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mpc/">mpc</a>(1)</b>, <b><a href="/docs/linux/man/1-mpd/">mpd</a>(1)</b></p> <h2>FEEDBACK/BUGS</h2>
<p>The maintainer would be more than happy to ear from you, don't hesitate to send feedback, &lt;https://kaliko.me/contact/&gt;</p>
<p>XMPP users are welcome to join the dedicated chat room at &lt;kaliko.me@conf.azylum.org&gt;</p> <h2>Author</h2>
<p>kaliko</p> <h2>Copyright</h2>
<p>2009-2026, kaliko</p>

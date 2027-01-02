---
title: "sbws.ini(5)"
name: "sbws-ini"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sbws-ini/"
description: "sbws.ini – Simple Bandwidth Scanner configuration"
---

<p>sbws.ini – Simple Bandwidth Scanner configuration</p> <h2>DESCRIPTION</h2>
<p>Tor bandwidth scanner configuration file.</p>
<p><b>sbws</b> (1) <b>scanner</b> command requires a configuration file with the &quot;[scanner]&quot;, &quot;[destinations]&quot; &quot;[destinations.&lt;name&gt;]&quot; sections.</p>
<p>There must be at least one &quot;[destinations.&lt;name&gt;]&quot;.</p>
<p>See an <b>EXAMPLES</b> below for a minimal configuration.</p> <h2>SECTIONS</h2> <dl> 
<dt><b>general</b></dt> 

</dl> <dl> 
<dt><b>data_period = INT</b></dt> 
<dd>Days into the past that measurements are considered valid. (Default: 5)</dd> 
<dt><b>http_timeout = INT</b></dt> 
<dd>Timeout in seconds to give to the python Requests library. (Default: 10)</dd> 
<dt><b>circuit_timeout = INT</b></dt> 
<dd>Timeout in seconds to create circuits. (Default: 60)</dd> 
<dt><b>reset_bw_ipv4_changes = {on, off}</b></dt> 
<dd>Whether or not to reset the bandwidth measurements when the relay's IP address changes. If it changes, we only consider results for the relay that we obtained while the relay was located at its most recent IP address. (Default: off)</dd> 
<dt><b>reset_bw_ipv6_changes = off</b></dt> 
<dd>NOT implemented for IPv6.</dd>
</dl>
<p>paths</p> <p>When <b>sbws</b> is run as a system service, <i>~/.sbws</i> is changed to <i>/var/lib/sbws</i>.</p>
<dl> 
<dt><b>sbws_home = STR</b></dt> 
<dd>sbws home directory. (Default: ~/.sbws)</dd> 
<dt><b>datadir = STR</b></dt> 
<dd>Directory where sbws stores temporal bandwidth results files. (Default: ~/.sbws/datadir)</dd> 
<dt><b>v3bw_dname = STR</b></dt> 
<dd>Directory where sbws stores the bandwidth list files. These are the files to be read by the Tor Directory Authorities. (Default: ~/.sbws/v3bw)</dd> 
<dt><b>v3bw_fname = STR</b></dt> 
<dd>File names of the bandwidth list files. The latest bandwidth file is symlinked by <b>latest.v3bw</b></dd> 
<dt><b>state_fname = STR</b></dt> 
<dd>File path to store the timestamp when the scanner was last started. (Default: ~/.sbws/state.dat)</dd> 
<dt><b>log_dname = STR</b></dt> 
<dd>Directory where to store log files when logging to files is enabled. (Default: ~/.sbws/log)</dd>
</dl>
<p>destinations</p> <p>It is required to set at least one destination for the scanner to run. It is recommended to set several destinations so that the scanner can continue if one fails.</p>
<dl> 
<dt><b>STR = {on, off}</b></dt> 
<dd>Name of destination. It is a name for the Web server from where to download or upload data in order to measure bandwidths.</dd> 
<dt><b>usability_test_interval = INT</b></dt> 
<dd>How often to check if a destination is usable (Default: 300)</dd>
</dl>
<dl> 
<dt><b>destinations.STR</b></dt> 

</dl> <dl> 
<dt><b>url = STR</b></dt> 
<dd>The URL to the destination. It must include a file path and use <b>https</b>, except for <b>127.0.0.1</b> that accepts <b>http</b> to run the integration tests.</dd> 
<dt><b>verify = BOOL</b></dt> 
<dd>Whether or not to verify the destination certificate. (Default: True)</dd> 
<dt><b>country = STR</b></dt> 
<dd>ISO 3166-1 alpha-2 country code. Use ZZ if the destination URL is a domain name and it is in a CDN.</dd>
</dl>
<p>tor</p> <p>When <b>sbws</b> is run as a system service <i>~/.sbws/tor</i> is replaced by <i>/run/sbws/tor</i>.</p>
<dl> 
<dt><b>datadir = STR</b></dt> 
<dd>sbws' owned tor directory. (Default: ~/.sbws/tor)</dd> 
<dt><b>control_socket = STR</b></dt> 
<dd>sbws's owned tor control socket file. (Default: ~/.sbws/tor/sbws/control)</dd> 
<dt><b>pid = STR</b></dt> 
<dd>sbws's owned tor pid file. (Default: ~/.sbws/tor/sbws/tor.pid)</dd> 
<dt><b>log = STR</b></dt> 
<dd>sbws's owned tor directory log files. (Default: ~/.sbws/tor/log)</dd> 
<dt><b>external_control_port = INT</b></dt> 
<dd>tor control port to connect to. Useful to run integration tests with chutney. (Default: not set. If set, it takes preference over the control socket)</dd> 
<dt><b>extra_lines =</b></dt> 
<dd>sbws's tor extra configuration. (Default: None)</dd>
</dl>
<dl> 
<dt><b>scanner</b></dt> 

</dl> <dl> 
<dt><b>nickname = STR</b></dt> 
<dd>A human-readable string with chars in a-zA-Z0-9 to identify the scanner. (Default: IDidntEditTheSBWSConfig)</dd> 
<dt><b>country = STR</b></dt> 
<dd>ISO 3166-1 alpha-2 country code. (Default: AA, a non existing country to detect it was not edited)</dd> 
<dt><b>download_toofast = INT</b></dt> 
<dd>Limits on what download times are too fast/slow/etc. (Default: 1)</dd> 
<dt><b>download_min = INT</b></dt> 
<dd>Limits on what download times are too fast/slow/etc. (Default: 5)</dd> 
<dt><b>download_target = INT</b></dt> 
<dd>Limits on what download times are too fast/slow/etc. (Default: 6)</dd> 
<dt><b>download_max = INT</b></dt> 
<dd>Limits on what download times are too fast/slow/etc. (Default: 10)</dd> 
<dt><b>num_rtts = INT</b></dt> 
<dd>How many RTT measurements to make. (Default: 0)</dd> 
<dt><b>num_downloads = INT</b></dt> 
<dd>Number of downloads with acceptable times we must have for a relay before moving on. (Default: 5)</dd> 
<dt><b>initial_read_request = INT</b></dt> 
<dd>The number of bytes to initially request from the server. (Default: 16384)</dd> 
<dt><b>measurement_threads = INT</b></dt> 
<dd>How many measurements to make in parallel. (Default: 3)</dd> 
<dt><b>min_download_size = INT</b></dt> 
<dd>Minimum number of bytes we should ever try to download in a measurement. (Default: 1)</dd> 
<dt><b>max_download_size = INT</b></dt> 
<dd>Maximum number of bytes we should ever try to download in a measurement. (Default: 1073741824) 1073741824 == 1 GiB</dd> 
<dt><b>upload = BOOL</b></dt> 
<dd>Force upload instead of download even when consensus parameter <i>bwscanner_cc</i> isn't 2. (Default: False)</dd> 
<dt><b>http_post_initial_bytes = INT</b></dt> 
<dd>The number of bytes to initially POST to the server. (Default: 16384)</dd>
</dl>
<dl> 
<dt><b>relayprioritizer</b></dt> 

</dl> <dl> 
<dt><b>measure_authorities = {on, off}</b></dt> 
<dd>Whether or not to measure authorities. (Default: off)</dd> 
<dt><b>fraction_relays = FLOAT</b></dt> 
<dd>The target fraction of best priority relays we would like to return. 0.05 is 5%. In a 7000 relay network, 5% is 350 relays. (Default: 0.05)</dd> 
<dt><b>min_relays = INT</b></dt> 
<dd>The minimum number of best priority relays we are willing to return. (Default: 50)</dd>
</dl>
<dl> 
<dt><b>cleanup</b></dt> 

</dl> <dl> 
<dt><b>data_files_compress_after_days = INT</b></dt> 
<dd>After this many days, compress data files. (Default: 29)</dd> 
<dt><b>data_files_delete_after_days = INT</b></dt> 
<dd>After this many days, delete data files. (Default: 57)</dd> 
<dt><b>v3bw_files_compress_after_days = INT</b></dt> 
<dd>After this many days, compress v3bw files. (Default: 1)</dd> 
<dt><b>v3bw_files_delete_after_days = INT</b></dt> 
<dd>After this many days, delete v3bw files. (Default: 7)</dd>
</dl>
<dl> 
<dt><b>logging</b></dt> 

</dl> <dl> 
<dt><b>to_file = {yes, no}</b></dt> 
<dd>Whether or not to log to a rotating file the directory paths.log_dname. (Default: yes)</dd> 
<dt><b>to_stdout = {yes, no}</b></dt> 
<dd>Whether or not to log to stdout. (Default: yes)</dd> 
<dt><b>to_syslog = {yes, no}</b></dt> 
<dd>Whether or not to log to syslog. (Default: no) NOTE that when sbws is launched by systemd, stdout goes to journal and syslog.</dd> 
<dt><b>to_file_num_backups = INT</b></dt> 
<dd>If logging to file, how many backups to keep. If zero or max bytes is zero, never rotate the log file. (Default: 50)</dd> 
<dt><b>level = {debug, info, warning, error, critical}</b></dt> 
<dd>Level to log at. (Default: debug)</dd> 
<dt><b>to_file_level = {debug, info, warning, error, critical}</b></dt> 
<dd>Level to log at when using files. (Default: debug)</dd> 
<dt><b>to_stdout_level = {debug, info, warning, error, critical}</b></dt> 
<dd>Level to log at when using stdout. (Default: info)</dd> 
<dt><b>to_syslog_level = {debug, info, warning, error, critical}</b></dt> 
<dd>Level to log at when using syslog. (Default: info)</dd> 
<dt><b>format = STR</b></dt> 
<dd>Format string to use when logging. (Default: %(asctime)s %(module)s[%(process)s]: &lt;%(levelname)s&gt; %(message)s)</dd> 
<dt><b>to_stdout_format = STR</b></dt> 
<dd>Format string to use when logging to stdout. (Default: ${format})</dd> 
<dt><b>to_syslog_format = STR</b></dt> 
<dd>Format string to use when logging to syslog. (Default: %(module)s[%(process)s]: &lt;%(levelname)s&gt; %(message)s)</dd> 
<dt><b>to_file_format = STR</b></dt> 
<dd>Format string to use when logging to files. (Default: %(asctime)s %(levelname)s %(threadName)s %(filename)s:%(lineno)s - %(funcName)s - %(message)s)</dd>
</dl>
<h2>EXAMPLES</h2>
<p>Example <b>destinations</b> section:</p> 
<pre>[scanner]
nickname = Manual
country = US
[destinations]
foo = on
bar = on
baz = off
[destinations.foo]
# using HTTP
url = http://example.org/sbws.bin
country = ZZ
verify = False
[destinations.bar]
# using HTTPS
url = https://example.com/data
country = SN
[destinations.baz]
# this will be ignored
url = https://example.net/ask/stan/where/the/file/is.exe
country = TH
</pre>
<h2>FILES</h2> <dl> 
<dt><b>$HOME/.sbws.ini</b></dt> 
<dd>Default <b>sbws</b> user configuration path.</dd>
</dl><p>Any other path to the configuration file can be specified using the <b>sbws</b> argument <b>-c</b></p> <h2>SEE ALSO</h2>
<p><b>sbws</b> (1), &lt;https://tpo.pages.torproject.net/network-health/sbws&gt;.</p> <h2>BUGS</h2>
<p>Please report bugs at &lt;https://gitlab.torproject.org/tpo/network-health/sbws/-/issues/&gt;.</p> <h2>Author</h2>
<p>Matt Traudt [sirmatt at ksu dot edu], juga [juga at riseup dot net]</p> <h2>Copyright</h2>
<p>CC0</p>

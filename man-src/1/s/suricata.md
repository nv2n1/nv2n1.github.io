---

title: "suricata(1)"
name: "suricata"
section: "1"
letter: "s"
url: "/docs/linux/man/1-suricata/"
description: "suricata – Suricata"
---

<p>suricata – Suricata</p> <h2>SYNOPSIS</h2>
<pre><code>suricata [OPTIONS] [BPF FILTER]</code></pre><h2>DESCRIPTION</h2>
<p><b>suricata</b> is a high performance Network IDS, IPS and Network Security Monitoring engine. Open Source and owned by a community run non-profit foundation, the Open Information Security Foundation (OISF).</p>
<p><b>suricata</b> can be used to analyze live traffic and pcap files. It can generate alerts based on rules. <b>suricata</b> will generate traffic logs.</p>
<p>When used with live traffic <b>suricata</b> can be passive or active. Active modes are: inline in a L2 bridge setup, inline with L3 integration with host firewall (NFQ, IPFW, WinDivert), or out of band using active responses.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h</b></dt> 
<dd>Display a brief usage overview.</dd>
</dl><dl> 
<dt><b>-V</b></dt> 
<dd>Displays the version of Suricata.</dd>
</dl><dl> 
<dt><b>-c &lt;path&gt;</b></dt> 
<dd>Path to configuration file.</dd>
</dl><dl> 
<dt><b>--include &lt;path&gt;</b></dt> 
<dd>Additional configuration files to include. Multiple additional configuration files can be provided and will be included in the order specified on the command line. These additional configuration files are loaded as if they existed at the end of the main configuration file. <p>Example including one additional file:</p> </dd>
</dl> 
<pre>--include /etc/suricata/other.yaml
</pre>
<p>Example including more than one additional file:</p> 
<pre>--include /etc/suricata/other.yaml --include /etc/suricata/extra.yaml
</pre>
<dl> 
<dt><b>-T</b></dt> 
<dd>Test configuration.</dd>
</dl><dl> 
<dt><b>-v</b></dt> 
<dd>Increase the verbosity of the Suricata application logging by increasing the log level from the default. This option can be passed multiple times to further increase the verbosity.</dd>
</dl> <ul> <li>-v: INFO</li> <li>-vv: PERF</li> <li>-vvv: CONFIG</li> <li>-vvvv: DEBUG</li>
</ul>
<p>This option will not decrease the log level set in the configuration file if it is already more verbose than the level requested with this option.</p><dl> 
<dt><b>-r &lt;path&gt;</b></dt> 
<dd>Run in pcap offline mode (replay mode) reading files from pcap file. If &lt;path&gt; specifies a directory, all files in that directory will be processed in order of modified time maintaining flow state between files.</dd>
</dl><dl> 
<dt><b>--pcap-file-continuous</b></dt> 
<dd>Used with the -r option to indicate that the mode should stay alive until interrupted. This is useful with directories to add new files and not reset flow state between files.</dd>
</dl><dl> 
<dt><b>--pcap-file-recursive</b></dt> 
<dd>Used with the -r option when the path provided is a directory. This option enables recursive traversal into subdirectories to a maximum depth of 255. This option cannot be combined with --pcap-file-continuous. Symlinks are ignored.</dd>
</dl><dl> 
<dt><b>--pcap-file-delete</b></dt> 
<dd>Used with the -r option to indicate that the mode should delete pcap files after they have been processed. This is useful with pcap-file-continuous to continuously feed files to a directory and have them cleaned up when done. If this option is not set, pcap files will not be deleted after processing.</dd>
</dl><dl> 
<dt><b>--pcap-file-buffer-size &lt;value&gt;</b></dt> 
<dd>Set read buffer size using <b>setvbuf</b> to speed up pcap reading. Valid values are 0, which disables <b>setvbuf</b> buffering, or 4 KiB to 64 MiB. Default value is 128 KiB. Supported on Linux only.</dd>
</dl><dl> 
<dt><b>-i &lt;interface&gt;</b></dt> 
<dd>After the -i option you can enter the interface card you would like to use to sniff packets from. This option will try to use the best capture method available. Can be used several times to sniff packets from several interfaces.</dd>
</dl><dl> 
<dt><b>--pcap[=&lt;device&gt;]</b></dt> 
<dd>Run in PCAP mode. If no device is provided the interfaces provided in the <i>pcap</i> section of the configuration file will be used.</dd>
</dl><dl> 
<dt><b>--af-packet[=&lt;device&gt;]</b></dt> 
<dd>Enable capture of packet using AF_PACKET on Linux. If no device is supplied, the list of devices from the af-packet section in the yaml is used.</dd>
</dl><dl> 
<dt><b>--af-xdp[=&lt;device&gt;]</b></dt> 
<dd>Enable capture of packet using AF_XDP on Linux. If no device is supplied, the list of devices from the af-xdp section in the yaml is used.</dd>
</dl><dl> 
<dt><b>-q &lt;queue id&gt;</b></dt> 
<dd>Run inline of the NFQUEUE queue ID provided. May be provided multiple times.</dd>
</dl><dl> 
<dt><b>-s &lt;filename.rules&gt;</b></dt> 
<dd>With the -s option you can set a file with signatures, which will be loaded together with the rules set in the yaml. <p>It is possible to use globbing when specifying rules files. For example, <b>-s '/path/to/rules/*.rules'</b></p> </dd>
</dl><dl> 
<dt><b>-S &lt;filename.rules&gt;</b></dt> 
<dd>With the -S option you can set a file with signatures, which will be loaded exclusively, regardless of the rules set in the yaml. <p>It is possible to use globbing when specifying rules files. For example, <b>-S '/path/to/rules/*.rules'</b></p> </dd>
</dl><dl> 
<dt><b>-l &lt;directory&gt;</b></dt> 
<dd>With the -l option you can set the default log directory. If you already have the default-log-dir set in yaml, it will not be used by Suricata if you use the -l option. It will use the log dir that is set with the -l option. If you do not set a directory with the -l option, Suricata will use the directory that is set in yaml.</dd>
</dl><dl> 
<dt><b>-D</b></dt> 
<dd>Normally if you run Suricata on your console, it keeps your console occupied. You can not use it for other purposes, and when you close the window, Suricata stops running. If you run Suricata as daemon (using the -D option), it runs at the background and you will be able to use the console for other tasks without disturbing the engine running.</dd>
</dl><dl> 
<dt><b>--runmode &lt;runmode&gt;</b></dt> 
<dd>With the <i>--runmode</i> option you can set the runmode that you would like to use. This command line option can override the yaml runmode option. <p>Runmodes are: <i>workers</i>, <i>autofp</i> and <i>single</i>.</p> <p>For more information about runmodes see <i>Runmodes</i> in the user guide.</p> </dd>
</dl><dl> 
<dt><b>-F &lt;bpf filter file&gt;</b></dt> 
<dd>Use BPF filter from file.</dd>
</dl><dl> 
<dt><b>-k [all|none]</b></dt> 
<dd>Force (all) the checksum check or disable (none) all checksum checks.</dd>
</dl><dl> 
<dt><b>--user=&lt;user&gt;</b></dt> 
<dd>Set the process user after initialization. Overrides the user provided in the <i>run-as</i> section of the configuration file.</dd>
</dl><dl> 
<dt><b>--group=&lt;group&gt;</b></dt> 
<dd>Set the process group to group after initialization. Overrides the group provided in the <i>run-as</i> section of the configuration file.</dd>
</dl><dl> 
<dt><b>--pidfile &lt;file&gt;</b></dt> 
<dd>Write the process ID to file. Overrides the <i>pid-file</i> option in the configuration file and forces the file to be written when not running as a daemon.</dd>
</dl><dl> 
<dt><b>--init-errors-fatal</b></dt> 
<dd>Exit with a failure when errors are encountered loading signatures.</dd>
</dl><dl> 
<dt><b>--strict-rule-keywords[=all|&lt;keyword&gt;|&lt;keywords(csv)]</b></dt> 
<dd>Applies to: classtype, reference and app-layer-event. <p>By default missing reference or classtype values are warnings and not errors. Additionally, loading outdated app-layer-event events are also not treated as errors, but as warnings instead.</p> <p>If this option is enabled these warnings are considered errors.</p> <p>If no value, or the value 'all', is specified, the option applies to all of the keywords above. Alternatively, a comma separated list can be supplied with the keyword names it should apply to.</p> </dd>
</dl><dl> 
<dt><b>--disable-detection</b></dt> 
<dd>Disable the detection engine.</dd>
</dl><dl> 
<dt><b>--disable-hashing</b></dt> 
<dd>Disable support for hash algorithms such as md5, sha1 and sha256. <p>By default hashing is enabled. Disabling hashing will also disable some Suricata features such as the filestore, ja3, and rule keywords that use hash algorithms.</p> </dd>
</dl><dl> 
<dt><b>--dump-config</b></dt> 
<dd>Dump the configuration loaded from the configuration file to the terminal and exit.</dd>
</dl><dl> 
<dt><b>--dump-features</b></dt> 
<dd>Dump the features provided by Suricata modules and exit. Features list (a subset of) the configuration values and are intended to assist with comparing provided features with those required by one or more rules.</dd>
</dl><dl> 
<dt><b>--build-info</b></dt> 
<dd>Display the build information the Suricata was built with.</dd>
</dl><dl> 
<dt><b>--list-app-layer-protos</b></dt> 
<dd>List all supported application layer protocols.</dd>
</dl><dl> 
<dt><b>--list-keywords=[all|csv|&lt;kword&gt;]</b></dt> 
<dd>List all supported rule keywords.</dd>
</dl><dl> 
<dt><b>--list-runmodes</b></dt> 
<dd>List all supported run modes.</dd>
</dl><dl> 
<dt><b>--set &lt;key&gt;=&lt;value&gt;</b></dt> 
<dd>Set a configuration value. Useful for overriding basic configuration parameters. For example, to change the default log directory:</dd>
</dl> 
<pre>--set default-log-dir=/var/tmp
</pre>
<p>This option cannot be used to add new entries to a list in the configuration file, such as a new output. It can only be used to modify a value in a list that already exists.</p>
<p>For example, to disable the <b>eve-log</b> in the default configuration file:</p> 
<pre>--set outputs.1.eve-log.enabled=no
</pre>
<p>Also note that the index values may change as the <b>suricata.yaml</b> is updated.</p>
<p>See the output of <b>--dump-config</b> for existing values that could be modified with their index.</p><dl> 
<dt><b>--engine-analysis</b></dt> 
<dd>Print reports on analysis of different sections in the engine and exit. Please have a look at the conf parameter engine-analysis on what reports can be printed</dd>
</dl><dl> 
<dt><b>--unix-socket=&lt;file&gt;</b></dt> 
<dd>Use file as the Suricata unix control socket. Overrides the <i>filename</i> provided in the <i>unix-command</i> section of the configuration file.</dd>
</dl><dl> 
<dt><b>--reject-dev=&lt;device&gt;</b></dt> 
<dd>Use <i>device</i> to send out RST / ICMP error packets with the <i>reject</i> keyword.</dd>
</dl><dl> 
<dt><b>--pcap-buffer-size=&lt;size&gt;</b></dt> 
<dd>Set the size of the PCAP buffer (0 - 2147483647).</dd>
</dl><dl> 
<dt><b>--netmap[=&lt;device&gt;]</b></dt> 
<dd>Enable capture of packet using NETMAP on FreeBSD or Linux. If no device is supplied, the list of devices from the netmap section in the yaml is used.</dd>
</dl><dl> 
<dt><b>--pfring[=&lt;device&gt;]</b></dt> 
<dd>Enable PF_RING packet capture. If no device provided, the devices in the Suricata configuration will be used.</dd>
</dl><dl> 
<dt><b>--pfring-cluster-id &lt;id&gt;</b></dt> 
<dd>Set the PF_RING cluster ID.</dd>
</dl><dl> 
<dt><b>--pfring-cluster-type &lt;type&gt;</b></dt> 
<dd>Set the PF_RING cluster type (cluster_round_robin, cluster_flow).</dd>
</dl><dl> 
<dt><b>-d &lt;divert-port&gt;</b></dt> 
<dd>Run inline using IPFW divert mode.</dd>
</dl><dl> 
<dt><b>--dag &lt;device&gt;</b></dt> 
<dd>Enable packet capture off a DAG card. If capturing off a specific stream the stream can be select using a device name like &quot;dag0:4&quot;. This option may be provided multiple times read off multiple devices and/or streams.</dd>
</dl><dl> 
<dt><b>--napatech</b></dt> 
<dd>Enable packet capture using the Napatech Streams API.</dd>
</dl><dl> 
<dt><b>--erf-in=&lt;file&gt;</b></dt> 
<dd>Run in offline mode reading the specific ERF file (Endace extensible record format).</dd>
</dl><dl> 
<dt><b>--simulate-ips</b></dt> 
<dd>Simulate IPS mode when running in a non-IPS mode.</dd>
</dl><h2>OPTIONS FOR DEVELOPERS</h2> <dl> 
<dt><b>-u</b></dt> 
<dd>Run the unit tests and exit. Requires that Suricata be configured with <i>--enable-unittests</i>.</dd>
</dl><dl> 
<dt><b>-U, --unittest-filter=REGEX</b></dt> 
<dd>With the -U option you can select which of the unit tests you want to run. This option uses REGEX. Example of use: suricata -u -U http</dd>
</dl><dl> 
<dt><b>--list-unittests</b></dt> 
<dd>Lists available unit tests.</dd>
</dl><dl> 
<dt><b>--fatal-unittests</b></dt> 
<dd>Enables fatal failure on a unit test error. Suricata will exit instead of continuing more tests.</dd>
</dl><dl> 
<dt><b>--unittests-coverage</b></dt> 
<dd>Display unit test coverage report.</dd>
</dl><h2>SIGNALS</h2>
<p>Suricata will respond to the following signals:</p>
<p>SIGUSR2</p> <p>Causes Suricata to perform a live rule reload.</p><p>SIGHUP</p> <p>Causes Suricata to close and re-open all log files. This can be used to re-open log files after they may have been moved away by log rotation utilities.</p><h2>FILES AND DIRECTORIES</h2> <dl> 
<dt><b>/usr/local/etc/suricata/suricata.yaml</b></dt> 
<dd>Default location of the Suricata configuration file.</dd> 
<dt><b>/usr/local/var/log/suricata</b></dt> 
<dd>Default Suricata log directory.</dd>
</dl><h2>EXAMPLES</h2>
<p>To capture live traffic from interface <i>eno1</i>:</p> 
<pre>suricata -i eno1
</pre>
<p>To analyze a pcap file and output logs to the CWD:</p> 
<pre>suricata -r /path/to/capture.pcap
</pre>
<p>To capture using <i>AF_PACKET</i> and override the flow memcap setting from the <i>suricata.yaml</i>:</p> 
<pre>suricata --af-packet --set flow.memcap=1gb
</pre>
<p>To analyze a pcap file with a custom rule file:</p> 
<pre>suricata -r /pcap/to/capture.pcap -S /path/to/custom.rules
</pre>
<h2>BUGS</h2>
<p>Please visit Suricata's support page for information about submitting bugs or feature requests.</p> <h2>NOTES</h2> <dl> 
<dt>•</dt> 
<dd>Suricata Home Page</dd>
</dl> <p><i>https://suricata.io/</i></p><dl> 
<dt>•</dt> 
<dd>Suricata Support Page</dd>
</dl> <p><i>https://suricata.io/support/</i></p><h2>COPYRIGHT</h2>
<p>2016-2026, OISF</p>

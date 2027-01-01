---

title: "zmap(1)"
name: "zmap"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zmap/"
description: "zmap – The Fast Internet Scanner"
---

<p><b>zmap</b> - The Fast Internet Scanner</p> <h2>SYNOPSIS</h2>
<pre><code>zmap [ -p &lt;port(s)&gt; ] [ -o &lt;outfile&gt; ] [ OPTIONS... ] [ ip/hostname/range ]</code></pre><h2>DESCRIPTION</h2>
<p><i>ZMap</i> is a network tool for scanning the entire IPv4 address space (or large samples). ZMap is capable of scanning the entire Internet in around 45 minutes on a gigabit network connection, reaching ~98% theoretical line speed.</p> <h2>OPTIONS</h2> <h3>BASIC OPTIONS</h3>
<dl> 
<dt><b>ip</b>/<b>hostname</b>/<b>range</b></dt> 
<dd>IP addresses or DNS hostnames to scan. Accepts IP ranges in CIDR block notation. Defaults to 0.0.0/8</dd> 
<dt><b>-p</b>, <b>--target-ports=port(s)</b></dt> 
<dd>List of TCP/UDP ports and/or port ranges to scan (e.g., 80,443,100-105). Use ´*´ to scan all ports, including port 0.</dd> 
<dt><b>-o</b>, <b>--output-file=name</b></dt> 
<dd>When using an output module that uses a file, write results to this file. Use - for stdout.</dd> 
<dt><b>-b</b>, <b>--blocklist-file=path</b></dt> 
<dd>File of subnets to exclude, in CIDR notation, one-per line. It is recommended you use this to exclude RFC 1918 addresses, multicast, IANA reserved space, and other IANA special-purpose addresses. An example blocklist file <b>blocklist.conf</b> for this purpose.</dd> 
<dt><b>-w</b>, <b>--allowlist-file=path</b></dt> 
<dd>File of subnets to scan, in CIDR notation, one-per line. Specifying a allowlist file is equivalent to specifying to ranges directly on the command line interface, but allows specifying a large number of subnets. Note: if you are specifying a large number of individual IP addresses (more than 10 million), you should instead use <b>--list-of-ips-file</b>.</dd> 
<dt><b>-I</b>, <b>--list-of-ips-file=path</b></dt> 
<dd>File of individual IP addresses to scan, one-per line. This feature allows you to scan a large number of unrelated addresses. If you have a small number of IPs, it is faster to specify these on the command line or by using <b>--allowlist-file</b>. This should only be used when scanning more than 10 million addresses. When used in with --allowlist-path, only hosts in the intersection of both sets will be scanned. Hosts specified here, but included in the blocklist will be excluded.</dd>
</dl> <h3>SCAN OPTIONS</h3>
<dl> 
<dt><b>-r</b>, <b>--rate=pps</b></dt> 
<dd>Set the send rate in packets/sec. Note: when combined with --probes, this is total packets per second, not IPs per second. Setting the rate to 0 will scan at full line rate. Default: 10000 pps.</dd> 
<dt><b>-B</b>, <b>--bandwidth=bps</b></dt> 
<dd>Set the send rate in bits/second (supports suffixes G, M, and K (e.g. -B 10M for 10 mbps). This overrides the --rate flag.</dd> 
<dt><b>-n</b>, <b>--max-targets=n</b></dt> 
<dd>Cap the number of targets to probe. This can either be a number (e.g. -n 1000) or a percentage (e.g. -n 0.1%) of the scannable address space (after excluding blocklist). A target is an IP/port pair, if scanning multiple ports, and an IP otherwise. In the case of percents and multiple ports, the percent is of the total number of IP/port pair combinations.</dd> 
<dt><b>-N</b>, <b>--max-results=n</b></dt> 
<dd>Exit after receiving this many results</dd> 
<dt><b>-t</b>, <b>--max-runtime=secs</b></dt> 
<dd>Cap the length of time for sending packets</dd> 
<dt><b>-c</b>, <b>--cooldown-time=secs</b></dt> 
<dd>How long to continue receiving after sending has completed (default=8)</dd> 
<dt><b>-e</b>, <b>--seed=n</b></dt> 
<dd>Seed used to select address permutation. Use this if you want to scan addresses in the same order for multiple ZMap runs.</dd> 
<dt><b>-P</b>, <b>--probes=n</b></dt> 
<dd>Number of probes to send to each IP/Port pair (default=1). Since ZMap composes Ethernet frames directly, probes can be lost en-route to destination. Increasing the --probes increases the chance that an online host will receive a probe in an unreliable network. This is contrasted with <b>--retries</b> which just gives the number of attempts to send a single probe on the source NIC.</dd> 
<dt><b>--retries=n</b></dt> 
<dd>Number of times to try resending a packet if the sendto call fails (default=10)</dd> 
<dt><b>--batch=n</b></dt> 
<dd>Number of packets to batch before calling the appropriate syscall to send. Used to take advantage of Linux´s <b>sendmmsg</b> syscall to send the entire batch at once. Only available on Linux, other OS´s will send each packet individually. (default=64)</dd>
</dl> <h3>SCAN SHARDING</h3>
<dl> 
<dt><b>--shards=N</b></dt> 
<dd>Split the scan up into N shards/partitions among different instances of zmap (default=1). When sharding, <b>--seed</b> is required.</dd> 
<dt><b>--shard=n</b></dt> 
<dd>Set which shard to scan (default=0). Shards are 0-indexed in the range [0, N), where N is the total number of shards. When sharding <b>--seed</b> is required.</dd>
</dl> <h3>NETWORK OPTIONS</h3>
<dl> 
<dt><b>-s</b>, <b>--source-port=port|range</b></dt> 
<dd>Source port(s) to send packets from</dd> 
<dt><b>--validate-source-port=enable|disable</b></dt> 
<dd>Used as an override to enable/disable source port validation. Source port validation will check that a received probe response´s src port matches the dst port of the probe sent to that IP/port pair. This ensures that multiple ZMap scans to the same hosts but to different ports will not interfere with each other. This overrides each modules default behavior on whether or not to validate source ports with probe responses.</dd> 
<dt><b>-S</b>, <b>--source-ip=ip|range</b></dt> 
<dd>Source address(es) to send packets from. Either single IP or range (e.g. 10.0.0.1-10.0.0.9)</dd> 
<dt><b>-G</b>, <b>--gateway-mac=addr</b></dt> 
<dd>Gateway MAC address to send packets to (in case auto-detection fails)</dd> 
<dt><b>--source-mac=addr</b></dt> 
<dd>Source MAC address to send packets from (in case auto-detection fails)</dd> 
<dt><b>-i</b>, <b>--interface=name</b></dt> 
<dd>Network interface to use</dd> 
<dt><b>-X</b>, <b>--iplayer</b></dt> 
<dd>Send IP layer packets instead of ethernet packets (for non-Ethernet interface)</dd> 
<dt><b>--netmap-wait-ping=ip</b></dt> 
<dd>(Netmap only) Wait for ip to respond to ICMP Echo request before commencing scan. Useful if connected to a switch with STP enabled, where the PHY reset that is needed for entering and leaving Netmap mode will cause the switch to mute the port until the spanning tree protocol has determined that the link should be set into forward state.</dd>
</dl> <h3>PROBE OPTIONS</h3>
<p>ZMap allows users to specify and write their own probe modules. Probe modules are responsible for generating probe packets to send, and processing responses from hosts.</p>
<dl> 
<dt><b>--list-probe-modules</b></dt> 
<dd>List available probe modules (e.g. tcp_synscan)</dd> 
<dt><b>-M</b>, <b>--probe-module=name</b></dt> 
<dd>Select probe module (default=tcp_synscan)</dd> 
<dt><b>--probe-args=args</b></dt> 
<dd>Arguments to pass to probe module</dd> 
<dt><b>--probe-ttl=hops</b></dt> 
<dd>Set TTL value for probe IP packets</dd> 
<dt><b>--list-output-fields</b></dt> 
<dd>List the fields the selected probe module can send to the output module</dd>
</dl> <h3>OUTPUT OPTIONS</h3>
<p>ZMap allows users to specify and write their own output modules for use with ZMap. Output modules are responsible for processing the fieldsets returned by the probe module, and outputting them to the user. Users can specify output fields, and write filters over the output fields.</p>
<dl> 
<dt><b>--list-output-modules</b></dt> 
<dd>List available output modules (e.g. csv)</dd> 
<dt><b>-O</b>, <b>--output-module=name</b></dt> 
<dd>Select output module (default=csv)</dd> 
<dt><b>--output-args=args</b></dt> 
<dd>Arguments to pass to output module</dd> 
<dt><b>-f</b>, <b>--output-fields=fields</b></dt> 
<dd>Comma-separated list of fields to output</dd> 
<dt><b>--output-filter</b></dt> 
<dd>Specify an output filter over the fields defined by the probe module. See the output filter section for more details.</dd> 
<dt><b>--no-header-row</b></dt> 
<dd>Excludes any header rows (e.g., CSV header fields) from ZMap output. This is useful if you´re piping results into another application that expects only data.</dd>
</dl> <h3>RESPONSE DEDUPLICATION</h3>
<p>Hosts will oftentimes send multiple responses to a probe (either because the scanner doesn´t send back a RST packet or because the host has a misimplemented TCP stack. To address this, ZMap will attempt to deduplicate responsive (ip,port) targets.</p>
<dl> 
<dt><b>--dedup-method</b></dt> 
<dd>Specifies the method ZMap will use to deduplicate responses. Options are: full, window, and none. Full deduplication uses a 32-bit bitmap and guarantees that no duplicates will be emitted. However, full-deduplication requires around 500MB of memory for a single port. We do not support full deduplication for multiple ports. Window uses a sliding window of the last (user-defined) number of responses as set by --dedup-window-size. None will prevent any deduplication.</dd> 
<dt><b>--dedup-window-size=targets</b></dt> 
<dd>Specifies the size of the sliding window as the last n target responses to be used for deduplication. Only applicable if using window deduplication.</dd>
</dl> <h3>LOGGING AND METADATA OPTIONS</h3>
<dl> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Do not print status updates once per second</dd> 
<dt><b>-v</b>, <b>--verbosity=n</b></dt> 
<dd>Level of log detail (0-5, default=3)</dd> 
<dt><b>-l</b>, <b>--log-file=filename</b></dt> 
<dd>Output file for log messages. By default, stderr.</dd> 
<dt><b>-m</b>, <b>--metadata-file=filename</b></dt> 
<dd>Output file for scan metadata (JSON)</dd> 
<dt><b>-L</b>, <b>--log-directory</b></dt> 
<dd>Write log entries to a timestamped file in this directory</dd> 
<dt><b>-u</b>, <b>--status-updates-file</b></dt> 
<dd>Write scan progress updates to CSV file&quot;</dd> 
<dt><b>--disable-syslog</b></dt> 
<dd>Disables logging messages to syslog</dd> 
<dt><b>--notes</b></dt> 
<dd>Inject user-specified notes into scan metadata</dd> 
<dt><b>--user-metadata</b></dt> 
<dd>Inject user-specified JSON metadata into scan metadata</dd>
</dl> <h3>ADDITIONAL OPTIONS</h3>
<dl> 
<dt><b>-T</b>, <b>--sender-threads=n</b></dt> 
<dd>Threads used to send packets. ZMap will attempt to detect the optimal number of send threads based on the number of processor cores. Defaults to min(4, number of processor cores on host - 1).</dd> 
<dt><b>-C</b>, <b>--config=filename</b></dt> 
<dd>Read a configuration file, which can specify any other options.</dd> 
<dt><b>-d</b>, <b>--dryrun</b></dt> 
<dd>Print out each packet to stdout instead of sending it (useful for debugging)</dd> 
<dt><b>--fast-dryrun</b></dt> 
<dd>Don´t actually send packets, print out a binary representation probe dst IP and dst Port. Used for faster integration tests, not for general use.</dd> 
<dt><b>--max-sendto-failures</b></dt> 
<dd>Maximum NIC sendto failures before scan is aborted</dd> 
<dt><b>--min-hitrate</b></dt> 
<dd>Minimum hitrate that scan can hit before scan is aborted</dd> 
<dt><b>--cores</b></dt> 
<dd>Comma-separated list of cores to pin to</dd> 
<dt><b>--ignore-blocklist-errors</b></dt> 
<dd>Ignore invalid, malformed, or unresolvable entries in allowlist/blocklist file. Replaces the pre-v3.x <b>--ignore-invalid-hosts</b> option.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version and exit</dd>
</dl> <h3>OUTPUT FILTERS</h3>
<p>Results generated by a probe module can be filtered before being passed to the output module. Filters are defined over the output fields of a probe module. Filters are written in a simple filtering language, similar to SQL, and are passed to ZMap using the <b>--output-filter</b> option. Output filters are commonly used to filter out duplicate results, or to only pass only successful responses to the output module.</p>
<p>Filter expressions are of the form <b>&lt;fieldname&gt; &lt;operation&gt; &lt;value&gt;</b>. The type of <b>&lt;value&gt;</b> must be either a string or unsigned integer literal, and match the type of <b>&lt;fieldname&gt;</b>. The valid operations for integer comparisons are = !=, <i>,</i>, <i>=,</i>=. The operations for string comparisons are =, !=. The <b>--list-output-fields</b> flag will print what fields and types are available for the selected probe module, and then exit.</p>
<p>Compound filter expressions may be constructed by combining filter expressions using parenthesis to specify order of operations, the &amp;&amp; (logical AND) and || (logical OR) operators.</p>
<p>For example, a filter for only successful, non-duplicate responses would be written as: <b>--output-filter=&quot;success = 1 &amp;&amp; repeat = 0&quot;</b></p> <h3>UDP PROBE MODULE OPTIONS</h3>
<p>These arguments are all passed using the <b>--probe-args=args</b> option. Only one argument may be passed at a time.</p>
<dl> 
<dt><b>file:/path/to/file</b></dt> 
<dd>Path to payload file to send to each host over UDP.</dd> 
<dt><b>template:/path/to/template</b></dt> 
<dd>Path to template file. For each destination host, the template file is populated, set as the UDP payload, and sent.</dd> 
<dt><b>text:&lt;text&gt;</b></dt> 
<dd>ASCII text to send to each destination host</dd> 
<dt><b>hex:&lt;hex&gt;</b></dt> 
<dd>Hex-encoded binary to send to each destination host</dd> 
<dt><b>template-fields</b></dt> 
<dd>Print information about the allowed template fields and exit.</dd>
</dl> <h3>MID-SCAN CHANGES</h3>
<p>You can change the rate at which ZMap is scanning mid-scan by sending SIGUSR1 (increase) and SIGUSR2 (decrease) signals to ZMap. These will result in the scan rate increasing or decreasing by 5%.</p>

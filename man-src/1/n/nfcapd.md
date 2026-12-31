---

title: "nfcapd(1)"
name: "nfcapd"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nfcapd/"
description: "nfcapd – flow collector for netflow version v1, v5/v7 v9 and ipfix"
---

<p><code>nfcapd</code> – flow collector for netflow version v1, v5/v7 v9 and ipfix</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>nfcapd</code></td> <td><code>-w</code> <var>flowdir</var> [<code>-C</code> <var>config</var>] [<code>-z=&lt;compress&gt;</code>] [<code>-D</code>] [<code>-u</code> <var>userid</var>] [<code>-g</code> <var>groupid</var>] [<code>-S</code> <var>num</var>] [<code>-t</code> <var>interval</var>] [<code>-P</code> <var>pidfile</var>] [<code>-p</code> <var>port</var>] [<code>-d</code> <var>device</var>] [<code>-I</code> <var>ident</var>] [<code>-b</code> <var>bindhost</var>] [<code>-f</code> <var>flowfile</var>] [<code>-4</code>] [<code>-6</code>] [<code>-J</code> <var>mcastgroup</var>] [<code>-R</code> <var>repeater</var>] [<code>-A</code>] [<code>-B</code> <var>buffsize</var>] [<code>-n</code> <var>sourceparam</var>] [<code>-M</code> <var>multiflowdir</var>] [<code>-s</code> <var>rate</var>] [<code>-i</code> <var>metricrate</var>] [<code>-m</code> <var>metricpath</var>] [<code>-e</code>] [<code>-x</code> <var>command</var>] [<code>-X</code> <var>extensionList</var>] [<code>-W</code> <var>workers</var>] [<code>-E</code>] [<code>-v</code>] [<code>-V</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>nfcapd</code> reads netflow data from the network and stores the records into binary formatted files. It accepts netflow v1, v5/v7, v9 and ipfix transparently. It is mostly compatible with a lot of other flow implementations such as cflow, jflow, pflow and accepts a wide range of exporters including CISCO Flexible Netflow (FNF), ASA firewalls and NAT devices for event logging. It has also support for a wide range of different vendors and their implementation of netflow, such as Juniper, VMware, PaloAlto devices and yaf. Sflow is a different technology. <code>nfcapd</code> supports a large number of netflow v9 and ipfix elements according to the IANA assignments.</p>
<p>If you want to collect sflow data, please have a look at <var>sfcapd</var> which is also part of the nfdump tools.</p>
<p><code>nfcapd</code> also accepts pre-processed records from its companion collector nfpcapd. <code>nfcapd</code> safes the flows in an output file, which is automatically rotated at a given interval - typically every 5min. These rotated output files are stored in the <var>flowdir</var> directory and are organized by timestamps. The output files are named according to the time interval in the following format: nfcapd.YYYYMMddhhmm e.g. nfcapd.202207110845 which contains flow data from July 11th 2022 08:45 onwards. If the rotation interval is set to a time, smaller then 60s, the naming extends to seconds e.g. nfcapd.20220711084510.</p>
<p><code>nfcapd</code> can run in auto-expire mode <code>-e</code> , which automatically expires old flow files, at the end of every rotation interval. <var><a href="/docs/linux/man/1-nfexpire/">nfexpire</a>(1)</var> explains in more details how to setup flow expiration.</p>
<p><code>nfcapd</code> can run any given command <code>-x</code> or shell script at the end of each rotation interval.</p>
<p><code>nfcapd</code> can send universal flow metric information about the collected flow data (flow summary) to a UNIX socket. Programs, such as <var>nfinflux</var> or <var>nfexporter</var> may be used to send the metric information to an InfluxDB or to a Prometheus monitoring system.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-w</code> <var>flowdir</var></dt> 
<dd>Set the flow directory to store the output files. If a sub hierarchy is specified with <code>-S</code> the final directory is concatenated to flowdir/subdir.</dd> 
<dt><code>-C</code> <var>config</var></dt> 
<dd>Reads additional configuration parameters from <var>config</var> file. <code>nfcapd</code> tries to read the config file from the install default path <var>$prefix/etc/</var> which may be overwritten by the environment variable <var>NFCONF</var> , which again is overwritten by this option <code>-C.</code> If <code>-C</code> <var>none</var> is specified, then no config file is read, even if found in the search path.</dd> 
<dt><code>-p</code> <var>portnum</var></dt> 
<dd>Set the port number to listen. Default port is 9995</dd> 
<dt><code>-d</code> <var>interface</var></dt> 
<dd>Reads flow data from an erspan encoded datalink. All traffic sent to this <var>interface</var> is interpreted as flow data stream.</dd> 
<dt><code>-b</code> <var>bindhost</var></dt> 
<dd>Specifies the hostname/IPv4/IPv6 address to bind for listening. This can be an IP address or a hostname, resolving to a local IP address.</dd> 
<dt><code>-4</code></dt> 
<dd>Forces <code>nfcapd</code> to listen on IPv4 addresses only. Can be used together with -b if a hostname has IPv4 and IPv6 addresses.</dd> 
<dt><code>-6</code></dt> 
<dd>Forces <code>nfcapd</code> to listen on IPv6 addresses only. Can be used together with -b if a hostname has IPv4 and IPv6 addresses.</dd> 
<dt><code>-J</code> <var>mcastgroup</var></dt> 
<dd>Join the specified IPv4 or IPv6 multicast group for listening.</dd> 
<dt><code>-R</code> <var>host[/port]</var></dt> 
<dd>Enables the packet repeater. All incoming packets are sent additionally to another <var>host</var> and <var>port</var>. <var>host</var> is either a valid IPv4/IPv6 address, or a symbolic hostname, which resolves to a valid IP address. <var>port</var> may be omitted and defaults to 9995. Note: As IPv4/IPv6 are accepted the host/port separator is '/'. Up to 8 additional repeaters my be defined. Use this method to daisy chain collectors.</dd> 
<dt><code>-A</code></dt> 
<dd>Sets source address spoofing mode for the repeater. The source address of the repeated packages is set to the original IP address. This needs <code>nfcapd</code> to be started with root privileges. Please note, that source spoofing may be blocked by firewalls or routers in your network.</dd> 
<dt><code>-I</code> <var>ident</var></dt> 
<dd>Sets <var>ident</var> as identification string for the current source. This string is written into the output file to identify the source. Default is 'none'. If you have multiple sources, see option <code>-n</code> below.</dd> 
<dt><code>-n</code> <var>ident,IP,flowdir</var></dt> 
<dd>Configures a netflow source identified by the string <var>ident, IP flowdir</var> If you have multiple sources per collector, add multiple <code>-n</code> options. All exporters send the flows to the same port <code>-p</code>. Do not mix single source configuration <code>-I</code> with multiple <code>-n</code> options.</dd> 
<dt><code>-M</code> <var>flowdir</var></dt> 
<dd>Set the flow directory for dynamic allocated exporters. New exporters are dynamically added when sending data. All exporters send netflow data to the same port and IP. For each dynamically added source, a new sub directory is created under <var>flowdir</var> with the name of the IP address of the exporter. All '.' and ':&quot; in IP addresses are replaced be '-'.</dd> 
<dt><code>-D</code></dt> 
<dd>Set daemon mode: fork to background and detach from terminal. <code>nfcapd</code> terminates on signal TERM, INT or HUP.</dd> 
<dt><code>-P</code> <var>pidfile</var></dt> 
<dd>Writes the running process ID into <var>pidfilw</var>. Use this option to integrate <code>nfcapd</code> in start/stop files.</dd> 
<dt><code>-u</code> <var>userid</var></dt> 
<dd>Drop privileges of running process to user <var>userid</var>. <code>nfcapd</code> needs to be started as user root.</dd> 
<dt><code>-g</code> <var>groupid</var></dt> 
<dd>Drop privileges of running process to group <var>groupid</var>. <code>nfcapd</code> needs to be started as user root.</dd> 
<dt><code>-B</code> <var>bufflen</var></dt> 
<dd>Sets the network socket input buffer to <var>bufflen</var> bytes. For high volume traffic it is recommended to raise this value to typically &gt; 100k, otherwise you risk to lose packets. The default is OS (and kernel) dependent.</dd> 
<dt><code>-S</code> <var>num</var></dt> 
<dd>Adds an additional directory sub hierarchy to store the data files. The default is 0, no sub hierarchy, which means all files go directly into <var>flowdir</var>. The <var>flowdir</var> is concatenated with the specified sub hierarchy format to create the final data directory. The following hierarchies are defined: <ul> <li>0 default no hierarchy levels</li> <li>1 %Y/%m/%d year/month/day</li> <li>2 %Y/%m/%d/%H year/month/day/hour</li> <li>3 %Y/%W/%u year/week_of_year/day_of_week</li> <li>4 %Y/%W/%u/%H year/week_of_year/day_of_week/hour</li> <li>5 %Y/%j year/day-of-year</li> <li>6 %Y/%j/%H year/day-of-year/hour</li> <li>7 %Y-%m-%d year-month-day</li> <li>8 %Y-%m-%d/%H year-month-day/hour</li> </ul> </dd> 
<dt><code>-t</code> <var>interval</var></dt> 
<dd>Sets the time interval in seconds to rotate files. The default value is 300s ( 5min ). The smallest available interval is 2s.</dd> 
<dt><code>-s</code> <var>rate</var></dt> 
<dd>Apply sampling rate <var>rate</var> to all netflow records, unless the sampling rate is announced by the exporting device. In that case the announced sampling rate is applied. If <var>rate</var> is negative, this will hard overwrite any device specific announced sampling rates. The sampling rate is used to multiply the number of packets and bytes in a record. Please note, this may vary from other volume counters such as SNMP etc.</dd> 
<dt><code>-z=lzo</code></dt> 
<dd>Compress flow files with LZO1X-1 compression. Fastest compression.</dd> 
<dt><code>-z=bz2</code></dt> 
<dd>Compress flow files with bz2 compression. Slow but most efficient. It is not recommended to use bz2 in a real time capturing.</dd> 
<dt><code>-z=lz4[:level]</code></dt> 
<dd>Compress flow files with LZ4 compression. Fast and efficient. Optional level should be between 1..10 Changing the level results in smaller files but uses up more time to compress. Levels &gt; 5 may need more workers. See -W.</dd> 
<dt><code>-z=zstd[:level]</code></dt> 
<dd>Compress flow files with ZSTD compression. Fast and efficient. Optional level should be between 1..10 Changing the level results in smaller files but uses up more time to compress. Levels &gt; 5 may need more workers. See -W.</dd> 
<dt><code>-W</code> <var>num</var></dt> 
<dd>Sets the number of workers to compress flows. Defaults to 4. Must not be greater than the number of cores online. Useful for higher levels of compression for lz4 or zstd and large amount of flows per second.</dd> 
<dt><code>-e</code></dt> 
<dd>Sets auto-expire mode. At the end of every rotate interval <code>-t</code> <code>nfcapd</code> runs an expire cycle to delete files according to max lifetime and max filesize as defined by <a href="/docs/linux/man/1-nfexpire/">nfexpire</a>(1)</dd> 
<dt><code>-x</code> <var>command</var></dt> 
<dd>At the end of every <code>-t</code> interval and after the file rotate has completed, <code>nfcapd</code> runs the command <var>command</var>. The string for <var>command</var> may contain the following place holders, which are expanded before running: <ul> <li>%f File name of new data file including any sub hierarchy.</li> <li>%d Top <var>flowdir</var>. The full path of the new file is: %d/%f</li> <li>%t Time slot string in ISO format e.g. 201107110845.</li> <li>%u Time slot string in UNIX time format.</li> <li>%i Identification string <var>ident</var> string supplied by <code>-I</code></li> </ul> </dd> 
<dt><code>-X</code> <var>extensionList</var></dt> 
<dd><var>extensionList</var> is a ',' separated list of extensions to be stored by <code>nfcapd</code>. The numbers correspond to the extension list in nfxV3.h. By default extensions are added dynamically to store all data sent by the exporter. If <var>extensionList</var> is given, only those elements matching the extension are processed and stored. Usually this option is not needed, unless for specific requirements.</dd> 
<dt><code>-m</code> <var>metricpath</var></dt> 
<dd>Enables the flow metric exporter. Flow metric information is sent to the UNIX socket <var>metricpath</var> at the rate specified by <code>-i</code> This option may by used to export flow metric information to other systems such as InfluxDB or Prometheus. Please note: The flow metric does not include the full record. Only the flow statistics is sent.</dd> 
<dt><code>-i</code> <var>metricrate</var></dt> 
<dd>Sets the interval for the flow metric exporter. This interval may be different from the file rotation interval <var>t</var> and is therefore independent from file rotation.</dd> 
<dt><code>-v</code></dt> 
<dd>Increase verbose level by 1. The verbose level may be increased for debugging purpose up to 3.</dd> 
<dt><code>-E</code></dt> 
<dd>Equal to -v -v -v. Print netflow records in block format to stdout. Please note, that not all elements are printed, which are available in the flow record. To inspect all elements, use <var>nfdump</var> <code>-o</code> <var>raw</var> This option is for debugging purpose only, to verify if incoming netflow data is processed correctly.</dd> 
<dt><code>-V</code></dt> 
<dd>Print <code>nfcapd</code> version and exit.</dd> 
<dt><code>-h</code></dt> 
<dd>Print help text on stdout with all options and exit.</dd>
</dl> <h2>RETURN VALUES</h2>
<p><code>nfcapd</code> returns 0 on success and 255 if initialization failed.</p> <h2>SEE ALSO</h2>
<p>https://www.iana.org/assignments/ipfix/ipfix.xhtml</p>
<p>https://www.cisco.com/en/US/technologies/tk648/tk362/technologies_white_paper09186a00800a3db9.html</p>
<p><a href="/docs/linux/man/1-nfdump/">nfdump</a>(1) nfpcapd(1) <a href="/docs/linux/man/1-sfcapd/">sfcapd</a>(1)</p> <h2>BUGS</h2>
<p>No software without bugs! Please report any bugs back to me.</p>

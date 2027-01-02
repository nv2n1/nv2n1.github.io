---
title: "readsb(1)"
name: "readsb"
section: "1"
letter: "r"
url: "/docs/linux/man/1-readsb/"
description: "readsb – manual page for readsb version: 3.16 compiled on 260209"
---

<p>readsb – manual page for readsb version: 3.16 compiled on 260209</p> <h2>SYNOPSIS</h2>
<pre><code>readsb [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p>readsb Mode-S/ADSB/TIS Receiver Build options: ENABLE_RTLSDR ENABLE_BLADERF ENABLE_PLUTOSDR ENABLE_SOAPYSDR SC16Q11_TABLE_BITS=8</p> <h3>General options:</h3>
<dl> 
<dt><b>--lat=</b>&lt;lat&gt;</dt> 
<dd>Reference/receiver surface latitude</dd> 
<dt><b>--lon=</b>&lt;lon&gt;</dt> 
<dd>Reference/receiver surface longitude</dd> 
<dt><b>--no-interactive</b></dt> 
<dd>Disable interactive mode, print to stdout</dd> 
<dt><b>--interactive-ttl=</b>&lt;sec&gt;</dt> 
<dd>Remove from list if idle for &lt;sec&gt; (default: 60)</dd> 
<dt><b>--modeac</b></dt> 
<dd>Enable decoding of SSR Modes 3/A &amp; 3/C</dd> 
<dt><b>--modeac-auto</b></dt> 
<dd>Enable Mode A/C if requested by a Beast connection</dd> 
<dt><b>--max-range=</b>&lt;dist&gt;</dt> 
<dd>Absolute maximum range for position decoding (in nm, default: 300)</dd> 
<dt><b>--fix</b></dt> 
<dd>Enable CRC single-bit error correction (default)</dd> 
<dt><b>--no-fix</b></dt> 
<dd>Disable CRC single-bit error correction</dd> 
<dt><b>--no-fix-df</b></dt> 
<dd>Disable CRC single-bit error correction on the DF type to produce more DF17 messages (disabling reduces CPU usage)</dd> 
<dt><b>--metric</b></dt> 
<dd>Use metric units</dd> 
<dt><b>--show-only=</b>&lt;addr&gt;</dt> 
<dd>Show only messages by given ICAO on stdout</dd> 
<dt><b>--process-only=</b>&lt;addr&gt;</dt> 
<dd>Process only messages by given ICAO</dd> 
<dt><b>--filter-DF=</b>&lt;type&gt;</dt> 
<dd>When displaying decoded ModeS messages on stdout only show this DF type</dd> 
<dt><b>--device-type=</b>&lt;type&gt;</dt> 
<dd>Select SDR type (this needs to be placed on the command line before any SDR type specific options)</dd> 
<dt><b>--gain=</b>&lt;db&gt;</dt> 
<dd>Set gain (default: auto gain, possible values for rtl-sdr devices: auto auto-verbose 0.0 0.9 1.4 2.7 3.7 7.7 8.7 12.5 14.4 15.7 16.6 19.7 20.7 22.9 25.4 28.0 29.7 32.8 33.8 36.4 37.2 38.6 40.2 42.1 43.4 43.9 44.5 48.0 49.6 58)</dd> 
<dt><b>--freq=</b>&lt;hz&gt;</dt> 
<dd>Set frequency (default: 1090 MHz)</dd> 
<dt><b>--interactive</b></dt> 
<dd>Interactive mode refreshing data on screen. Implies <b>--throttle</b></dd> 
<dt><b>--raw</b></dt> 
<dd>Show only messages hex values</dd> 
<dt><b>--preamble-threshold=</b>&lt;40-400&gt;</dt> 
<dd>lower threshold <b>--</b>&gt; more CPU usage (default: 58, pi zero / pi 1: 75, hot CPU 42)</dd> 
<dt><b>--forward-mlat</b></dt> 
<dd>Forward received beast mlat results to beast output ports</dd> 
<dt><b>--forward-mlat-sbs</b></dt> 
<dd>Forward received mlat results to sbs output ports</dd> 
<dt><b>--stats</b></dt> 
<dd>Print stats at exit. No other output</dd> 
<dt><b>--stats-range</b></dt> 
<dd>Collect/show range histogram</dd> 
<dt><b>--stats-every=</b>&lt;sec&gt;</dt> 
<dd>Show and reset stats every &lt;sec&gt; seconds (rounded to the nearest 10 seconds due to implementation, first inteval can be up to 5 seconds shorter)</dd> 
<dt><b>--auto-exit=</b>&lt;sec&gt;</dt> 
<dd>Run for X seconds, then exit (default: run indefinitely)</dd> 
<dt><b>--range-outline-hours=</b>&lt;hours&gt;</dt> 
<dd>Make the range outline retain data for the last X hours (float, default: 24.0)</dd> 
<dt><b>--onlyaddr</b></dt> 
<dd>Show only ICAO addresses</dd> 
<dt><b>--gnss</b></dt> 
<dd>Show altitudes as GNSS when available</dd> 
<dt><b>--snip=</b>&lt;level&gt;</dt> 
<dd>Strip IQ file removing samples &lt; level</dd> 
<dt><b>--debug=</b>&lt;flags&gt;</dt> 
<dd>Debug mode (verbose), n: network, P: CPR, S: speed check</dd> 
<dt><b>--devel=</b>&lt;mode&gt;</dt> 
<dd>Development debugging mode, see source for options, can be specified more than once</dd> 
<dt><b>--receiver-focus=</b>&lt;receiverId&gt;</dt> 
<dd>only process messages from receiverId</dd> 
<dt><b>--cpr-focus=</b>&lt;hex&gt;</dt> 
<dd>show CPR details for this hex</dd> 
<dt><b>--leg-focus=</b>&lt;hex&gt;</dt> 
<dd>show leg marking details for this hex</dd> 
<dt><b>--trace-focus=</b>&lt;hex&gt;</dt> 
<dd>show traceAdd details for this hex</dd> 
<dt><b>--quiet</b></dt> 
<dd>Disable output (default)</dd> 
<dt><b>--write-json=</b>&lt;dir&gt;</dt> 
<dd>Periodically write json output to &lt;dir&gt;</dd> 
<dt><b>--write-prom=</b>&lt;file&gt;</dt> 
<dd>Periodically write prometheus output to &lt;file&gt;</dd> 
<dt><b>--write-globe-history=</b>&lt;dir&gt;</dt> 
<dd>Write traces to this directory, 1 gz compressed json per day and airframe</dd> 
<dt><b>--write-state=</b>&lt;dir&gt;</dt> 
<dd>Write state to disk to have traces after a restart</dd> 
<dt><b>--write-state-every=</b>&lt;seconds&gt;</dt> 
<dd>Continuously write state to disk every X seconds (default: 3600)</dd> 
<dt><b>--write-state-only-on-exit</b></dt> 
<dd>Don't continuously update state.</dd> 
<dt><b>--heatmap-dir=</b>&lt;dir&gt;</dt> 
<dd>Change the directory where heatmaps are saved (default is in globe history dir)</dd> 
<dt><b>--heatmap=</b>&lt;interval in seconds&gt;</dt> 
<dd>Make Heatmap, each aircraft at most every interval seconds (creates historydir/heatmap.bin and exit after that)</dd> 
<dt><b>--dump-beast=</b>&lt;dir&gt;,&lt;interval&gt;,&lt;compressionLevel&gt;</dt> 
<dd>Dump compressed beast files to this directory, start a new file evey interval seconds</dd> 
<dt><b>--write-json-every=</b>&lt;sec&gt;</dt> 
<dd>Write json output and update API json every sec seconds (default 1)</dd> 
<dt><b>--json-location-accuracy=</b>&lt;n&gt;</dt> 
<dd>Accuracy of receiver location: 0: no location / internal use only, 1: 2 decimals, 2: exact (default), 3: 1 decimals, 4: 0 decimals</dd> 
<dt><b>--ac-hash-bits=</b>&lt;n&gt;</dt> 
<dd>Main hash map size: 2^n entries (default: AIRCRAFT_HASH_BITS)</dd> 
<dt><b>--write-json-globe-index</b></dt> 
<dd>Write specially indexed globe_xxxx.json files (for tar1090)</dd> 
<dt><b>--write-receiver-id-json</b></dt> 
<dd>Write receivers.json</dd> 
<dt><b>--json-trace-interval=</b>&lt;seconds&gt;</dt> 
<dd>Interval after which a new position will guaranteed to be written to the trace and the json position output (default: 30)</dd> 
<dt><b>--json-trace-hist-only</b>=<i>1</i>,2,3,8</dt> 
<dd>Don't write recent(1), full(2), <a href="/docs/linux/man/3-either/">either</a>(3) traces to <i>/run</i>, only archive via write-globe-history (8: irregularly write limited traces to run, subject to change)</dd> 
<dt><b>--full-trace-dir=</b>&lt;dir&gt;</dt> 
<dd>when using globe-index, write full traces to this directory instead of <b>--write-json</b> dir (typically <i>/run/readsb</i>), this can be used to reduce memory usage at the cost of roughly 100 IOPS for global traffic</dd> 
<dt><b>--write-json-gzip</b></dt> 
<dd>Write aircraft.json also as aircraft.json.gz</dd> 
<dt><b>--write-json-binCraft-only=</b>&lt;n&gt;</dt> 
<dd>Use only binary binCraft format for globe files (1), for aircraft.json as well (2)</dd> 
<dt><b>--write-binCraft-old</b></dt> 
<dd>write old gzipped binCraft files</dd> 
<dt><b>--json-reliable=</b>&lt;n&gt;</dt> 
<dd>Minimum position reliability to put it into json (default: 1, globe options will default set this to 2, disable speed filter: <b>-1</b>, max: 4)</dd> 
<dt><b>--position-persistence=</b>&lt;n&gt;</dt> 
<dd>Position persistence against outliers (default: 4), incremented by json-reliable minus 1</dd> 
<dt><b>--jaero-timeout=</b>&lt;n&gt;</dt> 
<dd>How long in minutes JAERO positions remain valid and on the map in tar1090 (default:33)</dd> 
<dt><b>--db-file=</b>&lt;file.csv.gz&gt;</dt> 
<dd>Default: &quot;none&quot; (as of writing a compatible file is available here: https://github.com/wiedehopf/tar1090-db/tree/csv)</dd> 
<dt><b>--db-file-lt</b></dt> 
<dd>aircraft.json: add long type as field desc, add field ownOp for the owner, add field year</dd>
</dl> <h3>Network options:</h3>
<dl> 
<dt><b>--net-connector=</b>&lt;ip,port,protocol&gt;</dt> 
<dd>Establish connection, can be specified multiple times (e.g. 127.0.0.1,23004,beast_out) Protocols: beast_out, beast_in, raw_out, raw_in, sbs_in, sbs_in_jaero, sbs_out, sbs_out_jaero, vrs_out, json_out, gpsd_in, uat_in, uat_replay_out, planefinder_in, asterix_in, asterix_out (one failover ip/address,port can be specified: primary-address,primary-port,protocol,failover-address,failover-port) (any position in the comma separated list can also be either silent_fail or uuid=&lt;uuid&gt;)</dd> 
<dt><b>--net</b></dt> 
<dd>Enable networking</dd> 
<dt><b>--net-only</b></dt> 
<dd>Legacy Option, Enable networking, use <b>--net</b> instead</dd> 
<dt><b>--net-bind-address=</b>&lt;ip&gt;</dt> 
<dd>IP address to bind to (default: Any; Use 127.0.0.1 for private)</dd> 
<dt><b>--net-bo-port=</b>&lt;ports&gt;</dt> 
<dd>TCP Beast output listen ports (default: 0)</dd> 
<dt><b>--net-bi-port=</b>&lt;ports&gt;</dt> 
<dd>TCP Beast input listen ports (default: 0)</dd> 
<dt><b>--net-ro-port=</b>&lt;ports&gt;</dt> 
<dd>TCP raw output listen ports (default: 0)</dd> 
<dt><b>--net-ri-port=</b>&lt;ports&gt;</dt> 
<dd>TCP raw input listen ports (default: 0)</dd> 
<dt><b>--net-uat-replay-port=</b>&lt;ports&gt;</dt> 
<dd>UAT replay output listen ports (default: 0)</dd> 
<dt><b>--net-uat-in-port=</b>&lt;ports&gt;</dt> 
<dd>UAT input listen ports (default: 0)</dd> 
<dt><b>--net-sbs-port=</b>&lt;ports&gt;</dt> 
<dd>TCP BaseStation output listen ports (default: 0)</dd> 
<dt><b>--net-sbs-in-port=</b>&lt;ports&gt;</dt> 
<dd>TCP BaseStation input listen ports (default: 0)</dd> 
<dt><b>--net-sbs-jaero-port=</b>&lt;ports&gt;</dt> 
<dd>TCP SBS Jaero output listen ports (default: 0)</dd> 
<dt><b>--net-sbs-jaero-in-port=</b>&lt;ports&gt;</dt> 
<dd>TCP SBS Jaero input listen ports (default: 0)</dd> 
<dt><b>--net-asterix-out-port=</b>&lt;ports&gt;</dt> 
<dd>TCP Asterix output listen ports (default: 0)</dd> 
<dt><b>--net-asterix-in-port=</b>&lt;ports&gt;</dt> 
<dd>TCP Asterix input listen ports (default: 0)</dd> 
<dt><b>--net-asterix-reduce</b></dt> 
<dd>Apply beast reduce logic and interval to ASTERIX outputs</dd> 
<dt><b>--net-vrs-port=</b>&lt;ports&gt;</dt> 
<dd>TCP VRS json output listen ports (default: 0)</dd> 
<dt><b>--net-vrs-interval=</b>&lt;seconds&gt;</dt> 
<dd>TCP VRS json output interval (default: 5.0)</dd> 
<dt><b>--net-json-port=</b>&lt;ports&gt;</dt> 
<dd>TCP json position output listen ports, sends one line with a json object containing aircraft details for every position received (default: 0) (consider raising <b>--net-ro-size</b> to 8192 for less fragmentation if this is a concern)</dd> 
<dt><b>--net-json-port-interval=</b>&lt;seconds&gt;</dt> 
<dd>Set minimum interval between outputs per aircraft for TCP json output, default: 0.0 (every position)</dd> 
<dt><b>--net-json-port-include-noposition</b></dt> 
<dd>TCP json position output: include aircraft without position (state is sent for aircraft for every DF11 with CRC if the aircraft hasn't sent a position in the last 10 seconds and interval allowing)</dd> 
<dt><b>--net-api-port=</b>&lt;port&gt;</dt> 
<dd>TCP API listen port (in contrast to other listeners, only a single port is allowed) (update frequency controlled by write-json-every parameter) (default: 0)</dd> 
<dt><b>--api-shutdown-delay=</b>&lt;seconds&gt;</dt> 
<dd>Shutdown delay to server remaining API queries, new queries get a 503 response (default: 0)</dd> 
<dt><b>--tar1090-use-api</b></dt> 
<dd>when running with globe-index, signal tar1090 use the readsb API to get data, requires webserver mapping of <i>/tar1090/re-api</i> to proxy_pass the requests to the <b>--net-api-port</b>, see nginx-readsb-api.conf in the tar1090 repository for details</dd> 
<dt><b>--net-beast-reduce-out-port=</b>&lt;ports&gt;</dt> 
<dd>TCP BeastReduce output listen ports (default: 0)</dd> 
<dt><b>--net-beast-reduce-interval=</b>&lt;seconds&gt;</dt> 
<dd>BeastReduce data update interval, longer means less data (default: 0.250, valid range: 0.000 - 14.999)</dd> 
<dt><b>--net-beast-reduce-optimize-for-mlat</b></dt> 
<dd>BeastReduce output: keep all messages relevant to mlat-client</dd> 
<dt><b>--net-beast-reduce-filter-dist=</b>&lt;distance in nmi&gt;</dt> 
<dd>beast-reduce: remove aircraft which are further than distance from the receiver</dd> 
<dt><b>--net-beast-reduce-filter-alt=</b>&lt;pressure altitude in ft&gt;</dt> 
<dd>beast-reduce: remove aircraft which are above altitude</dd> 
<dt><b>--net-sbs-reduce</b></dt> 
<dd>Apply beast reduce logic and interval to SBS outputs</dd> 
<dt><b>--net-receiver-id</b></dt> 
<dd>forward receiver ID</dd> 
<dt><b>--net-ingest</b></dt> 
<dd>primary ingest node</dd> 
<dt><b>--net-garbage=</b>&lt;ports&gt;</dt> 
<dd>timeout receivers, output messages from timed out receivers as beast on &lt;ports&gt;</dd> 
<dt><b>--decode-threads=</b>&lt;n&gt;</dt> 
<dd>Number of decode threads, either 1 or 2 (default: 1). Only use 2 when you have beast traffic &gt; 200 MBit/s, expect 1.4x speedup for 2x CPU</dd> 
<dt><b>--uuid-file=</b>&lt;path&gt;</dt> 
<dd>path to UUID file</dd> 
<dt><b>--net-ro-size=</b>&lt;size&gt;</dt> 
<dd>TCP output flush size (maximum amount of internally buffered data before writing to network) (default: 1280)</dd> 
<dt><b>--net-ro-interval=</b>&lt;seconds&gt;</dt> 
<dd>TCP output flush interval in seconds (maximum delay between placing data in the output buffer and sending)(default: 0.05, valid values 0.0 - 1.0)</dd> 
<dt><b>--net-ro-interval-beast-reduce=</b>&lt;seconds&gt;</dt> 
<dd>TCP output flush interval in seconds for beast-reduce outputs (default: value from <b>--net-ro-interval</b>, valid values 0.0 - 1.0)</dd> 
<dt><b>--net-connector-delay=</b>&lt;seconds&gt;</dt> 
<dd>Outbound re-connection delay (default: 15)</dd> 
<dt><b>--net-heartbeat=</b>&lt;rate&gt;</dt> 
<dd>TCP heartbeat rate in seconds (default: 60 sec; 0 to disable)</dd> 
<dt><b>--net-buffer=</b>&lt;n&gt;</dt> 
<dd>control some buffer sizes: 8KB * (2^n) (default: n=1, 16KB)</dd> 
<dt><b>--net-verbatim</b></dt> 
<dd>Forward messages unchanged</dd> 
<dt><b>--sdr-buffer-size=</b>&lt;KiB&gt;</dt> 
<dd>SDR buffer / USB transfer size in kibibytes (default: 256 which is equivalent to around 54 ms using rtl-sdr, option might be ignored in future versions)</dd>
</dl>
<p>RTL-SDR options:</p>
<p>use with <b>--device-type</b> rtlsdr</p>
<dl> 
<dt><b>--device=</b>&lt;index|serial&gt;</dt> 
<dd>Select device by index or serial number</dd> 
<dt><b>--enable-agc</b></dt> 
<dd>Enable digital AGC (not tuner AGC!)</dd> 
<dt><b>--ppm=</b>&lt;correction&gt;</dt> 
<dd>Set oscillator frequency correction in PPM</dd>
</dl>
<p>BladeRF options:</p>
<p>use with <b>--device-type</b> bladerf</p>
<dl> 
<dt><b>--device=</b>&lt;ident&gt;</dt> 
<dd>Select device by bladeRF 'device identifier'</dd> 
<dt><b>--bladerf-fpga=</b>&lt;path&gt;</dt> 
<dd>Use alternative FPGA bitstream ('' to disable FPGA load)</dd> 
<dt><b>--bladerf-decimation=</b>&lt;N&gt;</dt> 
<dd>Assume FPGA decimates by a factor of N</dd> 
<dt><b>--bladerf-bandwidth=</b>&lt;hz&gt;</dt> 
<dd>Set LPF bandwidth ('bypass' to bypass the LPF)</dd>
</dl>
<p>HackRF options:</p>
<p>use with <b>--device-type</b> hackrf</p>
<dl> 
<dt><b>--device=</b>&lt;ident&gt;</dt> 
<dd>Select device by serial number</dd> 
<dt><b>--hackrf-enable-ampgain</b></dt> 
<dd>Enable amp gain (RF stage) (~11 dB) (default: disabled)</dd> 
<dt><b>--hackrf-vgagain=</b>&lt;db&gt;</dt> 
<dd>Set gain (baseband stage) (default: 48, valid: 0-62, 2 dB steps)</dd>
</dl> <h3>Modes-S Beast options, use with --device-type modesbeast:</h3>
<dl> 
<dt><b>--beast-serial=</b>&lt;path&gt;</dt> 
<dd>Path to Beast serial device (default <i>/dev/ttyUSB0</i>)</dd> 
<dt><b>--beast-df1117-on</b></dt> 
<dd>Turn ON DF11/17-only filter</dd> 
<dt><b>--beast-mlat-off</b></dt> 
<dd>Turn OFF MLAT time stamps</dd> 
<dt><b>--beast-crc-off</b></dt> 
<dd>Turn OFF CRC checking</dd> 
<dt><b>--beast-df045-on</b></dt> 
<dd>Turn ON DF0/4/5 filter</dd> 
<dt><b>--beast-fec-off</b></dt> 
<dd>Turn OFF forward error correction</dd> 
<dt><b>--beast-modeac</b></dt> 
<dd>Turn ON mode A/C</dd> 
<dt><b>--beast-baudrate=</b>&lt;baud&gt;</dt> 
<dd>Override Baudrate (default rate 3000000 baud, try 1000000 / 921600 as alternatives)</dd>
</dl>
<p>GNS HULC options, use with <b>--device-type</b> gnshulc:</p>
<p>Beast binary and HULC protocol input with hardware handshake enabled.</p>
<dl> 
<dt><b>--beast-serial=</b>&lt;path&gt;</dt> 
<dd>Path to GNS HULC serial device (default <i>/dev/ttyUSB0</i>)</dd>
</dl> <h3>ifile-specific options, use with --device-type ifile:</h3>
<dl> 
<dt><b>--ifile=</b>&lt;path&gt;</dt> 
<dd>Read samples from given file ('-' for stdin)</dd> 
<dt><b>--iformat=</b>&lt;type&gt;</dt> 
<dd>Set sample format (UC8, SC16, SC16Q11)</dd> 
<dt><b>--throttle</b></dt> 
<dd>Process samples at the original capture speed</dd>
</dl>
<p>ADALM-Pluto SDR options:</p>
<p>use with <b>--device-type</b> plutosdr</p>
<dl> 
<dt><b>--pluto-uri=</b>&lt;USB uri&gt;</dt> 
<dd>Create USB context from this URI.(eg. usb:1.2.5)</dd> 
<dt><b>--pluto-network=</b>&lt;hostname or IP&gt;</dt> 
<dd>Hostname or IP to create networks context. (default pluto.local)</dd>
</dl>
<p>SoapySDR options:</p>
<p>use with <b>--device-type</b> soapysdr</p>
<dl> 
<dt><b>--soapy-device=</b>&lt;ident&gt;</dt> 
<dd>Select device by SoapySDR key pair (ex. driver=lime)</dd> 
<dt><b>--soapy-antenna=</b>&lt;channel&gt;</dt> 
<dd>Select an antenna</dd> 
<dt><b>--soapy-bandwidth=</b>&lt;bandwith&gt;</dt> 
<dd>Select bandwidth</dd> 
<dt><b>--soapy-enable-agc</b></dt> 
<dd>enable AGC</dd> 
<dt><b>--soapy-gain-element=</b>&lt;gain&gt;</dt> 
<dd>set SoapySDR gain element</dd>
</dl> <h3>Help options:</h3>
<dl> 
<dt><b>--help</b></dt> 
<dd>Give this help list</dd> 
<dt><b>--usage</b></dt> 
<dd>Give a short usage message</dd>
</dl>
<p>Credits: antirez (original dump1090) Malcom Robb (work on his dump1090 fork) mutability (forked to dump1090-mutability and further to dump1090-fa) Mictronics (readsb as a fork of dump1090-fa) wiedehopf (this fork of Mictronics readsb)</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to Matthias Wirth &lt;matthias.wirth@gmail.com&gt;</p>

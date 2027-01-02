---
title: "irtt-client(1)"
name: "irtt-client"
section: "1"
letter: "i"
url: "/docs/linux/man/1-irtt-client/"
description: "irtt-client – Isochronous Round-Trip Time Client"
---

<p>irtt-client – Isochronous Round-Trip Time Client</p> <h2>SYNOPSIS</h2>
<pre><code>irtt client [args]</code></pre><h2>DESCRIPTION</h2>
<p><i>irtt client</i> is the client for irtt(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt>-d <i>duration</i></dt> 
<dd>Total time to send (default 1m0s, see Duration units below)</dd> 
<dt>-i <i>interval</i></dt> 
<dd>Send interval (default 1s, see Duration units below)</dd> 
<dt>-l <i>length</i></dt> 
<dd>Length of packet (default 0, increased as necessary for required headers), common values:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>1472 (max unfragmented size of IPv4 datagram for 1500 byte MTU)</dd> 
<dt>•</dt> 
<dd>1452 (max unfragmented size of IPv6 datagram for 1500 byte MTU)</dd>
</dl> <dl> 
<dt>-o <i>file</i></dt> 
<dd>Write JSON output to file (use `-' for stdout). The extension used for <i>file</i> controls the gzip behavior as follows (output to stdout is not gzipped):</dd>
</dl> 
<table> <tr style="border-bottom-style: solid;"> <td>Extension</td> <td>Behavior</td> </tr> <tr> <td>none</td> <td>extension .json.gz is added, output is gzipped</td> </tr> <tr> <td>.json.gz</td> <td>output is gzipped</td> </tr> <tr> <td>.gz</td> <td>output is gzipped, extension changed to .json.gz</td> </tr> <tr> <td>.json</td> <td>output is not gzipped</td> </tr>
</table> <dl> 
<dt>-q</dt> 
<dd>Quiet, suppress per-packet output</dd> 
<dt>-Q</dt> 
<dd>Really quiet, suppress all output except errors to stderr</dd> 
<dt>-n</dt> 
<dd>No test, connect to the server and validate test parameters but don’t run the test</dd> 
<dt>--stats=<i>stats</i></dt> 
<dd>Server stats on received packets (default <i>both</i>). Possible values:</dd>
</dl> 
<table> <tr style="border-bottom-style: solid;"> <td>Value</td> <td>Meaning</td> </tr> <tr> <td><i>none</i></td> <td>no server stats on received packets</td> </tr> <tr> <td><i>count</i></td> <td>total count of received packets</td> </tr> <tr> <td><i>window</i></td> <td>receipt status of last 64 packets with each reply</td> </tr> <tr> <td><i>both</i></td> <td>both count and window</td> </tr>
</table> <dl> 
<dt>--tstamp=<i>mode</i></dt> 
<dd>Server timestamp mode (default <i>both</i>). Possible values:</dd>
</dl> 
<table> <tr style="border-bottom-style: solid;"> <td>Value</td> <td>Meaning</td> </tr> <tr> <td><i>none</i></td> <td>request no timestamps</td> </tr> <tr> <td><i>send</i></td> <td>request timestamp at server send</td> </tr> <tr> <td><i>receive</i></td> <td>request timestamp at server receive</td> </tr> <tr> <td><i>both</i></td> <td>request both send and receive timestamps</td> </tr> <tr> <td><i>midpoint</i></td> <td>request midpoint timestamp (send/receive avg)</td> </tr>
</table> <dl> 
<dt>--clock=<i>clock</i></dt> 
<dd>Clock/s used for server timestamps (default <i>both</i>). Possible values:</dd>
</dl> 
<table> <tr style="border-bottom-style: solid;"> <td>Value</td> <td>Meaning</td> </tr> <tr> <td><i>wall</i></td> <td>wall clock only</td> </tr> <tr> <td><i>monotonic</i></td> <td>monotonic clock only</td> </tr> <tr> <td><i>both</i></td> <td>both clocks</td> </tr>
</table> <dl> 
<dt>--dscp=<i>dscp</i></dt> 
<dd>DSCP (ToS) value (default 0, 0x prefix for hex). Common values:</dd>
</dl> 
<table> <tr style="border-bottom-style: solid;"> <td>Value</td> <td>Meaning</td> </tr> <tr> <td>0</td> <td>Best effort</td> </tr> <tr> <td>8</td> <td>CS1- Bulk</td> </tr> <tr> <td>40</td> <td>CS5- Video</td> </tr> <tr> <td>46</td> <td>EF- Expedited forwarding</td> </tr>
</table>
<p>DSCP &amp; ToS (https://www.tucny.com/Home/dscp-tos)</p> <dl> 
<dt>--df=<i>DF</i></dt> 
<dd>Setting for do not fragment (DF) bit in all packets. Possible values:</dd>
</dl> 
<table> <tr style="border-bottom-style: solid;"> <td>Value</td> <td>Meaning</td> </tr> <tr> <td><i>default</i></td> <td>OS default</td> </tr> <tr> <td><i>false</i></td> <td>DF bit not set</td> </tr> <tr> <td><i>true</i></td> <td>DF bit set</td> </tr>
</table> <dl> 
<dt>--wait=<i>wait</i></dt> 
<dd>Wait time at end of test for unreceived replies (default 3x4s). Possible values:</dd>
</dl> 
<table> <tr style="border-bottom-style: solid;"> <td>Format</td> <td>Meaning</td> </tr> <tr> <td>#<i>x</i>duration</td> <td># times max RTT, or duration if no response</td> </tr> <tr> <td>#<i>r</i>duration</td> <td># times RTT, or duration if no response</td> </tr> <tr> <td>duration</td> <td>fixed duration (see Duration units below)</td> </tr>
</table>
<p>Examples:</p>

<table> <tr style="border-bottom-style: solid;"> <td>Example</td> <td>Meaning</td> </tr> <tr> <td>3x4s</td> <td>3 times max RTT, or 4 seconds if no response</td> </tr> <tr> <td>1500ms</td> <td>fixed 1500 milliseconds</td> </tr>
</table> <dl> 
<dt>--timer=<i>timer</i></dt> 
<dd>Timer for waiting to send packets (default comp). Possible values:</dd>
</dl> 
<table> <tr style="border-bottom-style: solid;"> <td>Value</td> <td>Meaning</td> </tr> <tr> <td><i>simple</i></td> <td>Go’s standard time.Timer</td> </tr> <tr> <td><i>comp</i></td> <td>Simple timer with error compensation (see -tcomp)</td> </tr> <tr> <td><i>hybrid:</i>#</td> <td>Hybrid comp/busy timer with sleep factor (default 0.95)</td> </tr> <tr> <td><i>busy</i></td> <td>busy wait loop (high precision and CPU, blasphemy)</td> </tr>
</table> <dl> 
<dt>--tcomp=<i>alg</i></dt> 
<dd>Comp timer averaging algorithm (default exp:0.10). Possible values:</dd>
</dl> 
<table> <tr style="border-bottom-style: solid;"> <td>Value</td> <td>Meaning</td> </tr> <tr> <td><i>avg</i></td> <td>Cumulative average error</td> </tr> <tr> <td><i>win:</i>#</td> <td>Moving average error with window # (default 5)</td> </tr> <tr> <td><i>exp:</i>#</td> <td>Exponential average with alpha # (default 0.10)</td> </tr>
</table> <dl> 
<dt>--fill=<i>fill</i></dt> 
<dd>Fill payload with given data (default none). Possible values:</dd>
</dl> 
<table> <tr style="border-bottom-style: solid;"> <td>Value</td> <td>Meaning</td> </tr> <tr> <td><i>none</i></td> <td>Leave payload as all zeroes</td> </tr> <tr> <td><i>rand</i></td> <td>Use random bytes from Go’s math.rand</td> </tr> <tr> <td><i>pattern:</i>XX</td> <td>Use repeating pattern of hex (default 69727474)</td> </tr>
</table> <dl> 
<dt>--fill-one</dt> 
<dd>Fill only once and repeat for all packets</dd> 
<dt>--sfill=fill</dt> 
<dd>Request server fill (default not specified). See values for –fill. Server must support and allow this fill with –allow-fills.</dd> 
<dt>--local=addr</dt> 
<dd>Local address (default from OS). Possible values:</dd>
</dl> 
<table> <tr style="border-bottom-style: solid;"> <td>Value</td> <td>Meaning</td> </tr> <tr> <td><i>:port</i></td> <td>Unspecified address (all IPv4/IPv6 addresses) with port</td> </tr> <tr> <td><i>host</i></td> <td>Host with dynamic port, see Host formats below</td> </tr> <tr> <td><i>host:port</i></td> <td>Host with specified port, see Host formats below</td> </tr>
</table> <dl> 
<dt>--hmac=key</dt> 
<dd>Add HMAC with key (0x for hex) to all packets, provides:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Dropping of all packets without a correct HMAC</dd> 
<dt>•</dt> 
<dd>Protection for server against unauthorized discovery and use</dd>
</dl> <dl> 
<dt>-4</dt> 
<dd>IPv4 only</dd> 
<dt>-6</dt> 
<dd>IPv6 only</dd> 
<dt>--timeouts=<i>durations</i></dt> 
<dd>Timeouts used when connecting to server (default 1s,2s,4s,8s). Comma separated list of durations (see Duration units below). Total wait time will be up to the sum of these Durations. Max packets sent is up to the number of Durations. Minimum timeout duration is 200ms.</dd> 
<dt>--ttl=<i>ttl</i></dt> 
<dd>Time to live (default 0, meaning use OS default)</dd> 
<dt>--loose</dt> 
<dd>Accept and use any server restricted test parameters instead of exiting with nonzero status.</dd> 
<dt>--thread</dt> 
<dd>Lock sending and receiving goroutines to OS threads</dd> 
<dt>-h</dt> 
<dd>Show help</dd> 
<dt>-v</dt> 
<dd>Show version</dd>
</dl> <h3>Host formats</h3>
<p>Hosts may be either hostnames (for IPv4 or IPv6) or IP addresses. IPv6 addresses must be surrounded by brackets and may include a zone after the % character. Examples:</p>

<table> <tr style="border-bottom-style: solid;"> <td>Type</td> <td>Example</td> </tr> <tr> <td>IPv4 IP</td> <td>192.168.1.10</td> </tr> <tr> <td>IPv6 IP</td> <td>[2001:db8:8f::2/32]</td> </tr> <tr> <td>IPv4/6 hostname</td> <td>localhost</td> </tr>
</table>
<p><b>Note:</b> IPv6 addresses must be quoted in most shells.</p> <h3>Duration units</h3>
<p>Durations are a sequence of decimal numbers, each with optional fraction, and unit suffix, such as: “300ms”, “1m30s” or “2.5m”. Sanity not enforced.</p>

<table> <tr style="border-bottom-style: solid;"> <td>Suffix</td> <td>Unit</td> </tr> <tr> <td>h</td> <td>hours</td> </tr> <tr> <td>m</td> <td>minutes</td> </tr> <tr> <td>s</td> <td>seconds</td> </tr> <tr> <td>ms</td> <td>milliseconds</td> </tr> <tr> <td>ns</td> <td>nanoseconds</td> </tr>
</table> <h2>OUTPUT</h2>
<p>IRTT’s JSON output format consists of five top-level objects:</p>
<dl> 
<dt>1.</dt> 
<dd>version</dd> 
<dt>2.</dt> 
<dd>system_info</dd> 
<dt>3.</dt> 
<dd>config</dd> 
<dt>4.</dt> 
<dd>stats</dd> 
<dt>5.</dt> 
<dd>round_trips</dd>
</dl>
<p>These are documented through the examples below. All attributes are present unless otherwise <b>noted</b>.</p> <h3>version</h3>
<p>version information</p>
<dl> 
 
<dd> <pre>&quot;version&quot;: {
    &quot;irtt&quot;: &quot;0.9.0&quot;,
    &quot;protocol&quot;: 1,
    &quot;json_format&quot;: 1
},
    </pre> </dd> 
<dt>•</dt> 
<dd><i>irtt</i> the IRTT version number</dd> 
<dt>•</dt> 
<dd><i>protocol</i> the protocol version number (increments mean incompatible changes)</dd> 
<dt>•</dt> 
<dd><i>json_format</i> the JSON format number (increments mean incompatible changes)</dd>
</dl> <h3>system_info</h3>
<p>a few basic pieces of system information</p>
<dl> 
 
<dd> <pre>&quot;system_info&quot;: {
    &quot;os&quot;: &quot;darwin&quot;,
    &quot;cpus&quot;: 8,
    &quot;go_version&quot;: &quot;go1.9.2&quot;,
    &quot;hostname&quot;: &quot;tron.local&quot;
},
    </pre> </dd> 
<dt>•</dt> 
<dd><i>os</i> the Operating System from Go’s <i>runtime.GOOS</i></dd> 
<dt>•</dt> 
<dd><i>cpus</i> the number of CPUs reported by Go’s <i>runtime.NumCPU()</i>, which reflects the number of logical rather than physical CPUs. In the example below, the number 8 is reported for a Core i7 (quad core) with hyperthreading (2 threads per core).</dd> 
<dt>•</dt> 
<dd><i>go_version</i> the version of Go the executable was built with</dd> 
<dt>•</dt> 
<dd><i>hostname</i> the local hostname</dd>
</dl> <h3>config</h3>
<p>the configuration used for the test</p>
<dl> 
 
<dd> <pre>&quot;config&quot;: {
    &quot;local_address&quot;: &quot;127.0.0.1:51203&quot;,
    &quot;remote_address&quot;: &quot;127.0.0.1:2112&quot;,
    &quot;open_timeouts&quot;: &quot;1s,2s,4s,8s&quot;,
    &quot;params&quot;: {
        &quot;proto_version&quot;: 1,
        &quot;duration&quot;: 600000000,
        &quot;interval&quot;: 200000000,
        &quot;length&quot;: 48,
        &quot;received_stats&quot;: &quot;both&quot;,
        &quot;stamp_at&quot;: &quot;both&quot;,
        &quot;clock&quot;: &quot;both&quot;,
        &quot;dscp&quot;: 0,
        &quot;server_fill&quot;: &quot;&quot;
    },
    &quot;loose&quot;: false,
    &quot;ip_version&quot;: &quot;IPv4&quot;,
    &quot;df&quot;: 0,
    &quot;ttl&quot;: 0,
    &quot;timer&quot;: &quot;comp&quot;,
    &quot;waiter&quot;: &quot;3x4s&quot;,
    &quot;filler&quot;: &quot;none&quot;,
    &quot;fill_one&quot;: false,
    &quot;thread_lock&quot;: false,
    &quot;supplied&quot;: {
        &quot;local_address&quot;: &quot;:0&quot;,
        &quot;remote_address&quot;: &quot;localhost&quot;,
        &quot;open_timeouts&quot;: &quot;1s,2s,4s,8s&quot;,
        &quot;params&quot;: {
            &quot;proto_version&quot;: 1,
            &quot;duration&quot;: 600000000,
            &quot;interval&quot;: 200000000,
            &quot;length&quot;: 0,
            &quot;received_stats&quot;: &quot;both&quot;,
            &quot;stamp_at&quot;: &quot;both&quot;,
            &quot;clock&quot;: &quot;both&quot;,
            &quot;dscp&quot;: 0,
            &quot;server_fill&quot;: &quot;&quot;
        },
        &quot;loose&quot;: false,
        &quot;ip_version&quot;: &quot;IPv4+6&quot;,
        &quot;df&quot;: 0,
        &quot;ttl&quot;: 0,
        &quot;timer&quot;: &quot;comp&quot;,
        &quot;waiter&quot;: &quot;3x4s&quot;,
        &quot;filler&quot;: &quot;none&quot;,
        &quot;fill_one&quot;: false,
        &quot;thread_lock&quot;: false
    }
},
    </pre> </dd> 
<dt>•</dt> 
<dd><i>local_address</i> the local address (IP:port) for the client</dd> 
<dt>•</dt> 
<dd><i>remote_address</i> the remote address (IP:port) for the server</dd> 
<dt>•</dt> 
<dd><i>open_timeouts</i> a list of timeout durations used after an open packet is sent</dd> 
<dt>•</dt> 
<dd><i>params</i> are the parameters that were negotiated with the server, including:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>proto_version</i> protocol version number</dd> 
<dt>•</dt> 
<dd><i>duration</i> duration of the test, in nanoseconds</dd> 
<dt>•</dt> 
<dd><i>interval</i> send interval, in nanoseconds</dd> 
<dt>•</dt> 
<dd><i>length</i> packet length</dd> 
<dt>•</dt> 
<dd><i>received_stats</i> statistics for packets received by server (none, count, window or both, <i>--stats</i> flag for irtt client)</dd> 
<dt>•</dt> 
<dd><i>stamp_at</i> timestamp selection parameter (none, send, receive, both or midpoint, <i>--tstamp</i> flag for irtt client)</dd> 
<dt>•</dt> 
<dd><i>clock</i> clock selection parameter (wall or monotonic, <i>--clock</i> flag for irtt client)</dd> 
<dt>•</dt> 
<dd><i>dscp</i> the DSCP (https://en.wikipedia.org/wiki/Differentiated_services) value</dd> 
<dt>•</dt> 
<dd><i>server_fill</i> the requested server fill (<i>--sfill</i> flag for irtt client)</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>loose</i> if true, client accepts and uses restricted server parameters, with a warning</dd> 
<dt>•</dt> 
<dd><i>ip_version</i> the IP version used (IPv4 or IPv6)</dd> 
<dt>•</dt> 
<dd><i>df</i> the do-not-fragment setting (0 == OS default, 1 == false, 2 == true)</dd> 
<dt>•</dt> 
<dd><i>ttl</i> the IP time-to-live (https://en.wikipedia.org/wiki/Time_to_live) value</dd> 
<dt>•</dt> 
<dd><i>timer</i> the timer used: simple, comp, hybrid or busy (irtt client --timer flag)</dd> 
<dt>•</dt> 
<dd><i>time_source</i> the time source used: go or windows</dd> 
<dt>•</dt> 
<dd><i>waiter</i> the waiter used: fixed duration, multiple of RTT or multiple of max RTT (irtt client <i>--wait</i> flag)</dd> 
<dt>•</dt> 
<dd><i>filler</i> the packet filler used: none, rand or pattern (irtt client <i>--fill</i> flag)</dd> 
<dt>•</dt> 
<dd><i>fill_one</i> whether to fill only once and repeat for all packets (irtt client <i>--fill-one</i> flag)</dd> 
<dt>•</dt> 
<dd><i>thread_lock</i> whether to lock packet handling goroutines to OS threads</dd> 
<dt>•</dt> 
<dd><i>supplied</i> a nested <i>config</i> object with the configuration as originally supplied to the API or <i>irtt</i> command. The supplied configuration can differ from the final configuration in the following ways:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>local_address</i> and <i>remote_address</i> may have hostnames or named ports before being resolved to an IP and numbered port</dd> 
<dt>•</dt> 
<dd><i>ip_version</i> may be IPv4+6 before it is determined after address resolution</dd> 
<dt>•</dt> 
<dd><i>params</i> may be different before the server applies restrictions based on its configuration</dd>
</dl> <h3>stats</h3>
<p>statistics for the results</p>
<dl> 
 
<dd> <pre>&quot;stats&quot;: {
    &quot;start_time&quot;: {
        &quot;wall&quot;: 1528621979787034330,
        &quot;monotonic&quot;: 5136247
    },
    &quot;send_call&quot;: {
        &quot;total&quot;: 79547,
        &quot;n&quot;: 3,
        &quot;min&quot;: 17790,
        &quot;max&quot;: 33926,
        &quot;mean&quot;: 26515,
        &quot;stddev&quot;: 8148,
        &quot;variance&quot;: 66390200
    },
    &quot;timer_error&quot;: {
        &quot;total&quot;: 227261,
        &quot;n&quot;: 2,
        &quot;min&quot;: 59003,
        &quot;max&quot;: 168258,
        &quot;mean&quot;: 113630,
        &quot;stddev&quot;: 77254,
        &quot;variance&quot;: 5968327512
    },
    &quot;rtt&quot;: {
        &quot;total&quot;: 233915,
        &quot;n&quot;: 2,
        &quot;min&quot;: 99455,
        &quot;max&quot;: 134460,
        &quot;mean&quot;: 116957,
        &quot;median&quot;: 116957,
        &quot;stddev&quot;: 24752,
        &quot;variance&quot;: 612675012
    },
    &quot;send_delay&quot;: {
        &quot;total&quot;: 143470,
        &quot;n&quot;: 2,
        &quot;min&quot;: 54187,
        &quot;max&quot;: 89283,
        &quot;mean&quot;: 71735,
        &quot;median&quot;: 71735,
        &quot;stddev&quot;: 24816,
        &quot;variance&quot;: 615864608
    },
    &quot;receive_delay&quot;: {
        &quot;total&quot;: 90445,
        &quot;n&quot;: 2,
        &quot;min&quot;: 45177,
        &quot;max&quot;: 45268,
        &quot;mean&quot;: 45222,
        &quot;median&quot;: 45222,
        &quot;stddev&quot;: 64,
        &quot;variance&quot;: 4140
    },
    &quot;server_packets_received&quot;: 2,
    &quot;bytes_sent&quot;: 144,
    &quot;bytes_received&quot;: 96,
    &quot;duplicates&quot;: 0,
    &quot;late_packets&quot;: 0,
    &quot;wait&quot;: 403380,
    &quot;duration&quot;: 400964028,
    &quot;packets_sent&quot;: 3,
    &quot;packets_received&quot;: 2,
    &quot;packet_loss_percent&quot;: 33.333333333333336,
    &quot;upstream_loss_percent&quot;: 33.333333333333336,
    &quot;downstream_loss_percent&quot;: 0,
    &quot;duplicate_percent&quot;: 0,
    &quot;late_packets_percent&quot;: 0,
    &quot;ipdv_send&quot;: {
        &quot;total&quot;: 35096,
        &quot;n&quot;: 1,
        &quot;min&quot;: 35096,
        &quot;max&quot;: 35096,
        &quot;mean&quot;: 35096,
        &quot;median&quot;: 35096,
        &quot;stddev&quot;: 0,
        &quot;variance&quot;: 0
    },
    &quot;ipdv_receive&quot;: {
        &quot;total&quot;: 91,
        &quot;n&quot;: 1,
        &quot;min&quot;: 91,
        &quot;max&quot;: 91,
        &quot;mean&quot;: 91,
        &quot;median&quot;: 91,
        &quot;stddev&quot;: 0,
        &quot;variance&quot;: 0
    },
    &quot;ipdv_round_trip&quot;: {
        &quot;total&quot;: 35005,
        &quot;n&quot;: 1,
        &quot;min&quot;: 35005,
        &quot;max&quot;: 35005,
        &quot;mean&quot;: 35005,
        &quot;median&quot;: 35005,
        &quot;stddev&quot;: 0,
        &quot;variance&quot;: 0
    },
    &quot;server_processing_time&quot;: {
        &quot;total&quot;: 20931,
        &quot;n&quot;: 2,
        &quot;min&quot;: 9979,
        &quot;max&quot;: 10952,
        &quot;mean&quot;: 10465,
        &quot;stddev&quot;: 688,
        &quot;variance&quot;: 473364
    },
    &quot;timer_err_percent&quot;: 0.056815,
    &quot;timer_misses&quot;: 0,
    &quot;timer_miss_percent&quot;: 0,
    &quot;send_rate&quot;: {
        &quot;bps&quot;: 2878,
        &quot;string&quot;: &quot;2.9 Kbps&quot;
    },
    &quot;receive_rate&quot;: {
        &quot;bps&quot;: 3839,
        &quot;string&quot;: &quot;3.8 Kbps&quot;
    }
},
    </pre> </dd>
</dl>
<p><b>Note:</b> In the <i>stats</i> object, a <i>duration</i> <i>stats</i> class of object repeats and will not be repeated in the individual descriptions. It contains statistics about nanosecond duration values and has the following attributes:</p>
<dl> 
<dt>•</dt> 
<dd><i>total</i> the total of the duration values</dd> 
<dt>•</dt> 
<dd><i>n</i> the number of duration values</dd> 
<dt>•</dt> 
<dd><i>min</i> the minimum duration value</dd> 
<dt>•</dt> 
<dd><i>max</i> the maximum duration value</dd> 
<dt>•</dt> 
<dd><i>mean</i> the mean duration value</dd> 
<dt>•</dt> 
<dd><i>stddev</i> the standard deviation</dd> 
<dt>•</dt> 
<dd><i>variance</i> the variance</dd>
</dl>
<p>The regular attributes in <i>stats</i> are as follows:</p>
<dl> 
<dt>•</dt> 
<dd><i>start_time</i> the start time of the test (see <i>round_trips</i> Notes for descriptions of <i>wall</i> and <i>monotonic</i> values)</dd> 
<dt>•</dt> 
<dd><i>send_call</i> a duration stats object for the call time when sending packets</dd> 
<dt>•</dt> 
<dd><i>timer_error</i> a duration stats object for the observed sleep time error</dd> 
<dt>•</dt> 
<dd><i>rtt</i> a duration stats object for the round-trip time</dd> 
<dt>•</dt> 
<dd><i>send_delay</i> a duration stats object for the one-way send delay <b>(only available if server timestamps are enabled)</b></dd> 
<dt>•</dt> 
<dd><i>receive_delay</i> a duration stats object for the one-way receive delay <b>(only available if server timestamps are enabled)</b></dd> 
<dt>•</dt> 
<dd><i>server_packets_received</i> the number of packets received by the server, including duplicates (always present, but only valid if the <i>ReceivedStats</i> parameter includes <i>ReceivedStatsCount</i>, or the <i>--stats</i> flag to the irtt client is <i>count</i> or <i>both</i>)</dd> 
<dt>•</dt> 
<dd><i>bytes_sent</i> the number of UDP payload bytes sent during the test</dd> 
<dt>•</dt> 
<dd><i>bytes_received</i> the number of UDP payload bytes received during the test</dd> 
<dt>•</dt> 
<dd><i>duplicates</i> the number of packets received with the same sequence number</dd> 
<dt>•</dt> 
<dd><i>late_packets</i> the number of packets received with a sequence number lower than the previously received sequence number (one simple metric for out-of-order packets)</dd> 
<dt>•</dt> 
<dd><i>wait</i> the actual time spent waiting for final packets, in nanoseconds</dd> 
<dt>•</dt> 
<dd><i>duration</i> the actual duration of the test, in nanoseconds, from the time just before the first packet was sent to the time after the last packet was received and results are starting to be calculated</dd> 
<dt>•</dt> 
<dd><i>packets_sent</i> the number of packets sent to the server</dd> 
<dt>•</dt> 
<dd><i>packets_received</i> the number of packets received from the server</dd> 
<dt>•</dt> 
<dd><i>packet_loss_percent</i> 100 * (<i>packets_sent</i> - <i>packets_received</i>) / <i>packets_sent</i></dd> 
<dt>•</dt> 
<dd><i>upstream_loss_percent</i> 100 * (<i>packets_sent</i> - <i>server_packets_received</i> / <i>packets_sent</i>) (always present, but only valid if <i>server_packets_received</i> is valid)</dd> 
<dt>•</dt> 
<dd><i>downstream_loss_percent</i> 100 * (<i>server_packets_received</i> - <i>packets_received</i> / <i>server_packets_received</i>) (always present, but only valid if <i>server_packets_received</i> is valid)</dd> 
<dt>•</dt> 
<dd><i>duplicate_percent</i> 100 * <i>duplicates</i> / <i>packets_received</i></dd> 
<dt>•</dt> 
<dd><i>late_packets_percent</i> 100 * <i>late_packets</i> / <i>packets_received</i></dd> 
<dt>•</dt> 
<dd><i>ipdv_send</i> a duration stats object for the send IPDV (https://en.wikipedia.org/wiki/Packet_delay_variation) <b>(only</b> <b>available if server timestamps are enabled)</b></dd> 
<dt>•</dt> 
<dd><i>ipdv_receive</i> a duration stats object for the receive IPDV (https://en.wikipedia.org/wiki/Packet_delay_variation) <b>(only</b> <b>available if server timestamps are enabled)</b></dd> 
<dt>•</dt> 
<dd><i>ipdv_round_trip</i> a duration stats object for the round-trip IPDV (https://en.wikipedia.org/wiki/Packet_delay_variation) <b>(available regardless of whether server timestamps are enabled or</b> <b>not)</b></dd> 
<dt>•</dt> 
<dd><i>server_processing_time</i> a duration stats object for the time the server took after it received the packet to when it sent the response <b>(only available when both send and receive timestamps are</b> <b>enabled)</b></dd> 
<dt>•</dt> 
<dd><i>timer_err_percent</i> the mean of the absolute values of the timer error, as a percentage of the interval</dd> 
<dt>•</dt> 
<dd><i>timer_misses</i> the number of times the timer missed the interval (was at least 50% over the scheduled time)</dd> 
<dt>•</dt> 
<dd><i>timer_miss_percent</i> 100 * <i>timer_misses</i> / expected packets sent</dd> 
<dt>•</dt> 
<dd><i>send_rate</i> the send bitrate (bits-per-second and corresponding string), calculated using the number of UDP payload bytes sent between the time right before the first send call and the time right after the last send call</dd> 
<dt>•</dt> 
<dd><i>receive_rate</i> the receive bitrate (bits-per-second and corresponding string), calculated using the number of UDP payload bytes received between the time right after the first receive call and the time right after the last receive call</dd>
</dl> <h3>round_trips</h3>
<p>each round-trip is a single request to / reply from the server</p>
<dl> 
 
<dd> <pre>&quot;round_trips&quot;: [
    {
        &quot;seqno&quot;: 0,
        &quot;lost&quot;: false,
        &quot;timestamps&quot;: {
            &quot;client&quot;: {
                &quot;receive&quot;: {
                    &quot;wall&quot;: 1508180723502871779,
                    &quot;monotonic&quot;: 2921143
                },
                &quot;send&quot;: {
                    &quot;wall&quot;: 1508180723502727340,
                    &quot;monotonic&quot;: 2776704
                }
            },
            &quot;server&quot;: {
                &quot;receive&quot;: {
                    &quot;wall&quot;: 1508180723502816623,
                    &quot;monotonic&quot;: 32644353327
                },
                &quot;send&quot;: {
                    &quot;wall&quot;: 1508180723502826602,
                    &quot;monotonic&quot;: 32644363306
                }
            }
        },
        &quot;delay&quot;: {
            &quot;receive&quot;: 45177,
            &quot;rtt&quot;: 134460,
            &quot;send&quot;: 89283
        },
        &quot;ipdv&quot;: {}
    },
    {
        &quot;seqno&quot;: 1,
        &quot;lost&quot;: false,
        &quot;timestamps&quot;: {
            &quot;client&quot;: {
                &quot;receive&quot;: {
                    &quot;wall&quot;: 1508180723702917735,
                    &quot;monotonic&quot;: 202967099
                },
                &quot;send&quot;: {
                    &quot;wall&quot;: 1508180723702807328,
                    &quot;monotonic&quot;: 202856692
                }
            },
            &quot;server&quot;: {
                &quot;receive&quot;: {
                    &quot;wall&quot;: 1508180723702861515,
                    &quot;monotonic&quot;: 32844398219
                },
                &quot;send&quot;: {
                    &quot;wall&quot;: 1508180723702872467,
                    &quot;monotonic&quot;: 32844409171
                }
            }
        },
        &quot;delay&quot;: {
            &quot;receive&quot;: 45268,
            &quot;rtt&quot;: 99455,
            &quot;send&quot;: 54187
        },
        &quot;ipdv&quot;: {
            &quot;receive&quot;: 91,
            &quot;rtt&quot;: -35005,
            &quot;send&quot;: -35096
        }
    },
    {
        &quot;seqno&quot;: 2,
        &quot;lost&quot;: true,
        &quot;timestamps&quot;: {
            &quot;client&quot;: {
                &quot;receive&quot;: {},
                &quot;send&quot;: {
                    &quot;wall&quot;: 1508180723902925971,
                    &quot;monotonic&quot;: 402975335
                }
            },
            &quot;server&quot;: {
                &quot;receive&quot;: {},
                &quot;send&quot;: {}
            }
        },
        &quot;delay&quot;: {},
        &quot;ipdv&quot;: {}
    }
]
    </pre> </dd>
</dl>
<p><b>Note:</b> <i>wall</i> values are from Go’s <i>time.Time.UnixNano()</i>, the number of nanoseconds elapsed since January 1, 1970 UTC</p>
<p><b>Note:</b> <i>monotonic</i> values are the number of nanoseconds since some arbitrary point in time, so can only be relied on to measure duration</p>
<dl> 
<dt>•</dt> 
<dd><i>seqno</i> the sequence number</dd> 
<dt>•</dt> 
<dd><i>lost</i> the lost status of the packet, which can be one of <i>false</i>, <i>true</i>, <i>true_down</i> or <i>true_up</i>. The <i>true_down</i> and <i>true_up</i> values are only possible if the <i>ReceivedStats</i> parameter includes <i>ReceivedStatsWindow</i> (irtt client <i>--stats</i> flag). Even then, if it could not be determined whether the packet was lost upstream or downstream, the value <i>true</i> is used.</dd> 
<dt>•</dt> 
<dd><i>timestamps</i> the client and server timestamps</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>client</i> the client send and receive wall and monotonic timestamps <b>(</b><b><i>receive</i></b><b> values only present if</b> <b></b><b><i>lost</i></b><b> is false)</b></dd> 
<dt>•</dt> 
<dd><i>server</i> the server send and receive wall and monotonic timestamps <b>(both </b><b><i>send</i></b><b> and </b><b><i>receive</i></b><b> values not</b> <b>present if </b><b><i>lost</i></b><b> is true)</b>, and additionally:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>send</i> values are not present if the StampAt (irtt client <i>--tstamp</i> flag) does not include send timestamps</dd> 
<dt>•</dt> 
<dd><i>receive</i> values are not present if the StampAt (irtt client <i>--tstamp</i> flag) does not include receive timestamps</dd> 
<dt>•</dt> 
<dd><i>wall</i> values are not present if the Clock (irtt client <i>--clock</i> flag) does not include wall values or server timestamps are not enabled</dd> 
<dt>•</dt> 
<dd><i>monotonic</i> values are not present if the Clock (irtt client <i>--clock</i> flag) does not include monotonic values or server timestamps are not enabled</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>delay</i> an object containing the delay values</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>receive</i> the one-way receive delay, in nanoseconds <b>(present only if server timestamps are enabled and at least one</b> <b>wall clock value is available)</b></dd> 
<dt>•</dt> 
<dd><i>rtt</i> the round-trip time, in nanoseconds, always present</dd> 
<dt>•</dt> 
<dd><i>send</i> the one-way send delay, in nanoseconds <b>(present only</b> <b>if server timestamps are enabled and at least one wall clock value is</b> <b>available)</b></dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>ipdv</i> an object containing the IPDV (https://en.wikipedia.org/wiki/Packet_delay_variation) values <b>(attributes present only for </b><b><i>seqno</i></b><b> &gt; 0, and if</b> <b></b><b><i>lost</i></b><b> is </b><b><i>false</i></b><b> for both the current and previous</b> <b></b><b><i>round_trip</i></b><b>)</b></dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>receive</i> the difference in receive delay relative to the previous packet <b>(present only if at least one server timestamp is</b> <b>available)</b></dd> 
<dt>•</dt> 
<dd><i>rtt</i> the difference in round-trip time relative to the previous packet (always present for <i>seqno</i> &gt; 0)</dd> 
<dt>•</dt> 
<dd><i>send</i> the difference in send delay relative to the previous packet <b>(present only if at least one server timestamp is</b> <b>available)</b></dd>
</dl> <h2>EXIT STATUS</h2>
<p><i>irtt client</i> exits with one of the following status codes:</p>

<table> <tr style="border-bottom-style: solid;"> <td>Code</td> <td>Meaning</td> </tr> <tr> <td>0</td> <td>Success</td> </tr> <tr> <td>1</td> <td>Runtime error</td> </tr> <tr> <td>2</td> <td>Command line error</td> </tr> <tr> <td>3</td> <td>Two interrupt signals received</td> </tr>
</table> <h2>WARNINGS</h2>
<p>It is possible with the irtt client to dramatically harm network performance by using intervals that are too low, particularly in combination with large packet lengths. Careful consideration should be given before using sub-millisecond intervals, not only because of the impact on the network, but also because:</p>
<dl> 
<dt>•</dt> 
<dd>Timer accuracy at sub-millisecond intervals may begin to suffer without the use of a custom kernel or the busy timer (which pins the CPU)</dd> 
<dt>•</dt> 
<dd>Memory consumption for results storage and system CPU time both rise rapidly</dd> 
<dt>•</dt> 
<dd>The granularity of the results reported may very well not be required</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>$ irtt client localhost</dt> 
<dd>Sends requests once per second for one minute to localhost.</dd> 
<dt>$ irtt client -i 200ms -d 10s -o - localhost</dt> 
<dd>Sends requests every 0.2 sec for 10 seconds to localhost. Writes JSON output to stdout.</dd> 
<dt>$ irtt client -i 20ms -d 1m -l 172 --fill=rand --sfill=rand 192.168.100.10</dt> 
<dd>Sends requests every 20ms for one minute to 192.168.100.10. Fills both the client and server payload with random data. This simulates a G.711 VoIP conversation, one of the most commonly used codecs for VoIP as of this writing.</dd> 
<dt>$ irtt client -i 0.1s -d 5s -6 --dscp=46 irtt.example.org</dt> 
<dd>Sends requests with IPv6 every 100ms for 5 seconds to irtt.example.org. Sets the DSCP value (ToS field) of requests and responses to 46 (Expedited Forwarding).</dd> 
<dt>$ irtt client --hmac=secret -d 10s “[2001:db8:8f::2/32]:64381”</dt> 
<dd>Sends requests to the specified IPv6 IP on port 64381 every second for 10 seconds. Adds an HMAC to each packet with the key <i>secret</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>irtt(1), irtt-server(1)</p>
<p>IRTT GitHub repository (https://github.com/heistp/irtt/)</p>

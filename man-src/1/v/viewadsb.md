---
title: "viewadsb(1)"
name: "viewadsb"
section: "1"
letter: "v"
url: "/docs/linux/man/1-viewadsb/"
description: "readsb – manual page for readsb version: 3.16 compiled on 260209"
---

<p>readsb – manual page for readsb version: 3.16 compiled on 260209</p> <h2>SYNOPSIS</h2>
<pre><code>viewadsb [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p>vieadsb Mode-S/ADSB/TIS commandline viewer</p>
<p>By default, viewadsb will TCP connect to 127.0.0.1:30005 as a data source. Typical readsb / dump1090 installs will provide beast data on port 30005.</p> <h3>General options:</h3>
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
<dt><b>--max-range=</b>&lt;dist&gt;</dt> 
<dd>Absolute maximum range for position decoding (in nm, default: 300)</dd> 
<dt><b>--fix</b></dt> 
<dd>Enable CRC single-bit error correction (default)</dd> 
<dt><b>--no-fix</b></dt> 
<dd>Disable CRC single-bit error correction</dd> 
<dt><b>--metric</b></dt> 
<dd>Use metric units</dd> 
<dt><b>--show-only=</b>&lt;addr&gt;</dt> 
<dd>Show only messages by given ICAO on stdout</dd> 
<dt><b>--filter-DF=</b>&lt;type&gt;</dt> 
<dd>Only network forward and display decoded ModeS messages on stdout only show this DF type</dd> 
<dt><b>--receiver-focus=</b>&lt;receiverId&gt;</dt> 
<dd>only process messages from receiverId</dd> 
<dt><b>--cpr-focus=</b>&lt;hex&gt;</dt> 
<dd>show CPR details for this hex</dd> 
<dt><b>--quiet</b></dt> 
<dd>Disable output (default)</dd> 
<dt><b>--debug=</b>&lt;flags&gt;</dt> 
<dd>Debug mode (verbose), n: network, P: CPR, S: speed check</dd>
</dl> <h3>Network options:</h3>
<dl> 
<dt><b>--net-connector=</b>&lt;ip,port,protocol&gt;</dt> 
<dd>Establish connection, can be specified multiple times (viewadsb default: <b>--net-connector</b> 127.0.0.1,30005,beast_in viewadsb first usage overrides default, second usage adds another input/output) Protocols: beast_out, beast_reduce_out, beast_reduce_plus_out, beast_in, raw_out, raw_in, sbs_in, sbs_in_jaero, sbs_out, sbs_out_jaero, vrs_out, json_out, gpsd_in, uat_in, uat_replay_out, planefinder_in, asterix_in, asterix_out (one failover ip/address,port can be specified: primary-address,primary-port,protocol,failover-address,failover-port) (any position in the comma separated list can also be either silent_fail or uuid=&lt;uuid&gt;)</dd>
</dl> <h3>Help options:</h3>
<dl> 
<dt><b>--help</b></dt> 
<dd>Give this help list</dd> 
<dt><b>--usage</b></dt> 
<dd>Give a short usage message</dd>
</dl>
<p>Credits: antirez (original dump1090) Malcom Robb (work on his dump1090 fork) mutability (forked to dump1090-mutability and further to dump1090-fa) Mictronics (readsb as a fork of dump1090-fa) wiedehopf (this fork of Mictronics readsb)</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to Matthias Wirth &lt;matthias.wirth@gmail.com&gt;</p>

---
title: "str2str(1)"
name: "str2str"
section: "1"
letter: "s"
url: "/docs/linux/man/1-str2str/"
description: "str2str – console version of stream server"
---

<p>str2str – console version of stream server</p> <h2>SYNOPSIS</h2>
<pre><code>str2str [-in stream] [-out stream [-out stream...]] [options]</code></pre><h2>DESCRIPTION</h2>
<p>Input data from a stream and divide and output them to multiple streams The input stream can be serial, tcp client, tcp server, ntrip client, or file. The output stream can be serial, tcp client, tcp server, ntrip server, or file. str2str is a resident type application. To stop it, type ctr-c in console if run foreground or send signal SIGINT for background process. if run foreground or send signal SIGINT for background process. if both of the input stream and the output stream follow #format, the format of input messages are converted to output. To specify the output messages, use -msg option. If the option -in or -out omitted, stdin for input or stdout for output is used. Command options are as follows.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-in stream[#format] input stream path and format</dt> 
 
<dt>-out stream[#format] output stream path and format</dt> 
<dd>stream path <br/> serial : serial://port[:brate[:bsize[:parity[:stopb[:fctr]]]]] <br/> tcp server : tcpsvr://:port <br/> tcp client : tcpcli://addr[:port] <br/> ntrip client : ntrip://[user[:passwd]@]addr[:port][/mntpnt] <br/> ntrip server : ntrips://[:passwd@]addr[:port][/mntpnt[:str]] (only out) <br/> file : [file://]path[::T][::+start][::xseppd][::S=swap] <p>format <br/> rtcm2 : RTCM 2 (only in) <br/> rtcm3 : RTCM 3 <br/> nov : NovAtel OEMV/4/6,OEMStar (only in) <br/> oem3 : NovAtel OEM3 (only in) <br/> ubx : ublox LEA-4T/5T/6T (only in) <br/> ss2 : NovAtel Superstar II (only in) <br/> hemis : Hemisphere Eclipse/Crescent (only in) <br/> stq : SkyTraq S1315F (only in) <br/> gw10 : Furuno GW10 (only in) <br/> javad : Javad (only in) <br/> nvs : NVS BINR (only in) <br/> binex : BINEX (only in) <br/> rt17 : Trimble RT17 (only in) <br/> sbf : Septentrio SBF (only in)</p>  </dd> 
<dt>-msg type[(tint)][,type[(tint)]...]</dt> 
<dd>rtcm message types and output intervals (s)</dd> 
<dt>-sta sta</dt> 
<dd>station id</dd> 
<dt>-opt opt</dt> 
<dd>receiver dependent options</dd> 
<dt>-s msec</dt> 
<dd>timeout time (ms) [10000]</dd> 
<dt>-r msec</dt> 
<dd>reconnect interval (ms) [10000]</dd> 
<dt>-n msec</dt> 
<dd>nmea request cycle (m) [0]</dd> 
<dt>-f sec</dt> 
<dd>file swap margin (s) [30]</dd> 
<dt>-c file</dt> 
<dd>receiver commands file [no]</dd> 
<dt>-p lat lon hgt</dt> 
<dd>station position (latitude/longitude/height) (deg,m)</dd> 
<dt>-px x y z</dt> 
<dd>station position (x/y/z-ecef) (m)</dd> 
<dt>-a antinfo</dt> 
<dd>antenna info (separated by ,)</dd> 
<dt>-i rcvinfo</dt> 
<dd>receiver info (separated by ,)</dd> 
<dt>-o e n u</dt> 
<dd>antenna offset (e,n,u) (m)</dd> 
<dt>-l local_dir</dt> 
<dd>ftp/http local directory []</dd> 
<dt>-x proxy_addr</dt> 
<dd>http/ntrip proxy address [no]</dd> 
<dt>-t level</dt> 
<dd>trace level [0]</dd> 
<dt>-h</dt> 
<dd>print help</dd>
</dl>

---
title: "dnsping(1)"
name: "dnsping"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dnsping/"
description: "dnsping – DNS ping utility"
---

<p>dnsping – DNS ping utility</p> <h2>DESCRIPTION</h2>
<p>dnsping pings a DNS resolver by sending an arbitrary DNS query for given number of times. It calculates minimum, maximum and average response time as well as jitter (stddev).</p> <h2>USAGE</h2>
<p>usage: dnsping [-h] [-q] [-v] [-s server] [-p port] [-P port] [-S address] [-c count] [-t type] [-w wait] hostname</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>Show this help</dd> 
<dt><b>-q</b> <b>--quiet</b></dt> 
<dd>Quiet</dd> 
<dt><b>-v</b> <b>--verbose</b></dt> 
<dd>Print actual dns response</dd> 
<dt><b>-s</b> <b>--server</b></dt> 
<dd>DNS server to use (default: first entry from <i>/etc/resolv.conf</i>)</dd> 
<dt><b>-p</b> <b>--port</b></dt> 
<dd>DNS server port number (default: 53)</dd> 
<dt><b>-T</b> <b>--tcp</b></dt> 
<dd>Use TCP instead of UDP</dd> 
<dt><b>-4</b> <b>--ipv4</b></dt> 
<dd>Use IPv4 as default network protocol</dd> 
<dt><b>-6</b> <b>--ipv6</b></dt> 
<dd>Use IPv6 as default network protocol</dd> 
<dt><b>-P</b> <b>--srcport</b></dt> 
<dd>Query source port number (default: 0)</dd> 
<dt><b>-S</b> <b>--srcip</b></dt> 
<dd>Query source IP address (default: default interface address)</dd> 
<dt><b>-c</b> <b>--count</b></dt> 
<dd>Number of requests to send (default: 10)</dd> 
<dt><b>-w</b> <b>--wait</b></dt> 
<dd>Maximum wait time for a reply (default: 5)</dd> 
<dt><b>-t</b> <b>--type</b></dt> 
<dd>DNS request record type (default: A)</dd>
</dl> <h2>SEE ALSO</h2>
<p>For more documentation on dnsping see https://dnsdiag.org/.</p>

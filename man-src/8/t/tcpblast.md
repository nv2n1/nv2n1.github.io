---
title: "tcpblast(8)"
name: "tcpblast"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tcpblast/"
description: "tcpblast – tool for measuring network bandwidth"
---

<p>tcpblast – tool for measuring network bandwidth</p> <h2>SYNOPSIS</h2>
<pre><code>tcpblast [options] destination[:port]</code></pre><h2>DESCRIPTION</h2>
<p>tcpblast/udpblast is a simple tool for probing network and estimating its throughput. By default it sends 300 blocks (1024 bytes each) of data to specified destination host.</p>
<p>Destination can be name or address, IPv4 or IPv6. When IPv6 address is specified with port it should look like: '[3ffe:8010::1]:9' (with single quotes to prevent shell expansion of []). <br/>
</p>
<p><b>Options</b></p>
<dl> 
<dt><b>-4, --ipv4</b> use only ipv4 address</dt> 
<dd></dd> 
<dt><b>-6, --ipv6</b> use only ipv6 address</dt> 
<dd></dd> 
<dt><b>-a</b> send random data</dt> 
<dd></dd> 
<dt><b>-b</b> <i>BUF_SIZE</i> socket buf size (default: -1, don't change), with `-' to be substracted from results</dt> 
<dd></dd> 
<dt><b>-c, --count</b> <i>BLOCKS</i> change default (300) number of blocks, range: 1..10000000</dt> 
<dd></dd> 
<dt><b>-d</b> <i>DOTFREQ</i> print dot every DOTFREQ blocks, disables cont. speed disp.</dt> 
<dd></dd> 
<dt><b>-h, --help</b> this help</dt> 
<dd></dd> 
<dt><b>-i, --delay</b> <i>DELAY</i> write delay in microseconds (EXPERIMENTAL)</dt> 
<dd></dd> 
<dt><b>-l, --last</b> <i>BLKS</i> show also speed for last BLKS blocks</dt> 
<dd></dd> 
<dt><b>-m</b> results for every block in separate line</dt> 
<dd></dd> 
<dt><b>-n, --nwrite</b> do not write, use e.g. with chargen port</dt> 
<dd></dd> 
<dt><b>-o</b> switch from continuous speed displaying to dots printing</dt> 
<dd></dd> 
<dt><b>-p PORT</b> bind this local PORT</dt> 
<dd></dd> 
<dt><b>-q --quiet</b> show only final statistics</dt> 
<dd></dd> 
<dt><b>-r, --read</b> read data returned to us, switches default port to echo</dt> 
<dd></dd> 
<dt><b>-R, --rate</b> <i>RATESPEC</i> limit the speed according to the RATESPEC</dt> 
<dd></dd> 
<dt><b>-s</b> <i>BLOCK_SIZE</i> block size (default 1024 bytes)</dt> 
<dd></dd> 
<dt><b>-t</b> <i>MAXTIME</i> limit time to MAXTIME (up to 42950 h)</dt> 
<dd></dd> 
<dt><b> --tcp</b> use TCP (default)</dt> 
<dd></dd> 
<dt><b> --udp</b> use UDP (default if named udpblast)</dt> 
<dd></dd> 
<dt><b>-v, --verbosity</b> verbosity, default 0, maximum 3. -v adds time display, -vv also speed in B/s, -v - speed in b/s.</dt> 
<dd></dd> 
<dt><b>-V</b>, <b>--version</b> version</dt> 
<dd></dd> 
<dt><i>destination</i> host name or address</dt> 
<dd></dd> 
<dt><i>port</i> use port #/name xyz instead of default port 9</dt> 

</dl>
<p>RATESPEC RATE[,TIME][:RATE[,TIME]]... RATE generating data at RATE speed in B/s TIME for TIME seconds (can be floating point number), last can <br/> be omitted and that time will be infinite</p>
<p>Options -b, -c, -R, -s and -t can use case insensitive unit multipliers and specifiers: <br/> size (bytes): <br/> -b and -s argument without units is in bytes, can use [{k,m,g}]b (lower <br/> or upper case) for KB, MB or GB. {k,m,g} are powers of 1024. <br/> number: <br/> -c argument is just a number, can have k, m or g added (powers of 1024), <br/> no unit needed <br/> rate (bytes pes second): <br/> -R RATE is in B/s or Bps, the postfixes can be [{k,m,g}]{b/s,bps} <br/> time (seconds): <br/> -t and -R TIME argument is in seconds, can be postfixed with <br/> [{k,m,g}]{s,min,h,w,m,y}</p>
<p>Example: <br/> tcpblast -b 4KB -c 10k -R 10kbps,2:20kbps,3s target</p>
<p>tcpblast version: FreeBSD + rzm 20001030</p> <h2>BUGS</h2>
<p>Rafal says that he is a perfectly bad and careless maintainer :)</p>
<p>If You found any other bugs send it to him.</p> <h2>AUTHORS</h2>
<dl> 
<dt>Software: dfk@nic.eu.net (Daniel Karrenberg - acc. to FreeBSD version)</dt> 
<dd></dd> 
<dt>Maintained by: Rafal Maszkowski &lt;rzm@icm.edu.pl&gt;</dt> 
<dd></dd> 
<dt>Manual page: Artur R. Czechowski &lt;arturcz@bofh.org.pl&gt;, Oct 1999; rzm, Oct 2000</dt> 

</dl>

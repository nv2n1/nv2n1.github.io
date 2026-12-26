---
title: "hping3(8)"
name: "hping3"
section: "8"
letter: "h"
url: "/docs/linux/man/8-hping3/"
description: "hping3 – send (almost) arbitrary TCP/IP packets to network hosts"
---

<p>hping3 – send (almost) arbitrary TCP/IP packets to network hosts</p> <h2>SYNOPSIS</h2>
<pre><code>hping3 [ -hvnqVDzZ012WrfxykQbFSRPAUXYjJBuTG ] [
    -c count ] [ -i wait ] [ --fast ] [
    -I interface ] [ -9 signature ] [ -a
    host ] [ -t ttl ] [ -N ip id ] [
    -H ip protocol ] [ -g fragoff ] [ -m
    mtu ] [ -o tos ] [ -C icmp type ] [
    -K icmp code ] [ -s source port ] [
    -p[+][+] dest port ] [ -w tcp window ] [
    -O tcp offset ] [ -M tcp sequence number ] [
    -L tcp ack ] [ -d data size ] [ -E
    filename ] [ -e signature ] [ --icmp-ipver
    version ] [ --icmp-iphlen length ] [
    --icmp-iplen length ] [ --icmp-ipid id ] [
    --icmp-ipproto protocol ] [ --icmp-cksum
    checksum ] [ --icmp-ts ] [ --icmp-addr ] [
    --tcpexitcode ] [ --tcp-mss ] [ --tcp-timestamp ] [
    --tr-stop ] [ --tr-keep-ttl ] [ --tr-no-rtt ] [
    --rand-dest ] [ --rand-source ] [ --beep ] hostname</code></pre><h2>DESCRIPTION</h2>
<p>hping3 is a network tool able to send custom TCP/IP packets and to display target replies like ping program does with ICMP replies. hping3 handle fragmentation, arbitrary packets body and size and can be used in order to transfer files encapsulated under supported protocols. Using hping3 you are able to perform at least the following stuff:</p>
<p> <br/> - Test firewall rules <br/> - Advanced port scanning <br/> - Test net performance using different protocols, <br/> packet size, TOS (type of service) and fragmentation. <br/> - Path MTU discovery <br/> - Transferring files between even really fascist firewall <br/> rules. <br/> - Traceroute-like under different protocols. <br/> - Firewalk-like usage. <br/> - Remote OS fingerprinting. <br/> - TCP/IP stack auditing. <br/> - A lot of others.</p>
<p><i>It's also a good didactic tool to learn TCP/IP</i>. hping3 is developed and maintained by antirez@invece.org and is licensed under GPL version 2. Development is open so you can send me patches, suggestion and affronts without inhibitions.</p> <h2>HPING SITE</h2>
<p>primary site at <b>http://www.hping.org</b>. You can found both the stable release and the instruction to download the latest source code at http://www.hping.org/download.html</p> <h2>BASE OPTIONS</h2>
<dl> 
<dt><i>-h --help</i></dt> 
<dd>Show an help screen on standard output, so you can pipe to less.</dd> 
<dt><i>-v --version</i></dt> 
<dd>Show version information and API used to access to data link layer, <i>linux sock packet</i> or <i>libpcap.</i></dd> 
<dt><i>-c --count count</i></dt> 
<dd>Stop after sending (and receiving) <i>count</i> response packets. After last packet was send hping3 wait COUNTREACHED_TIMEOUT seconds target host replies. You are able to tune COUNTREACHED_TIMEOUT editing hping2.h</dd> 
<dt><i>-i --interval</i></dt> 
<dd>Wait the specified number of seconds or micro seconds between sending each packet. --interval X set <i>wait</i> to X seconds, --interval uX set <i>wait</i> to X micro seconds. The default is to wait one second between each packet. Using hping3 to transfer files tune this option is really important in order to increase transfer rate. Even using hping3 to perform idle/spoofing scanning you should tune this option, see <b>HPING3-HOWTO</b> for more information.</dd> 
<dt><i>--fast</i></dt> 
<dd>Alias for -i u10000. Hping will send 10 packets for second.</dd> 
<dt><i>--faster</i></dt> 
<dd>Alias for -i u1. Faster then --fast ;) (but not as fast as your computer can send packets due to the signal-driven design).</dd> 
<dt><i>--flood</i></dt> 
<dd>Sent packets as fast as possible, without taking care to show incoming replies. This is ways faster than to specify the -i u0 option.</dd> 
<dt><i>-n --numeric</i></dt> 
<dd>Numeric output only, No attempt will be made to lookup symbolic names for host addresses.</dd> 
<dt><i>-q --quiet</i></dt> 
<dd>Quiet output. Nothing is displayed except the summary lines at startup time and when finished.</dd> 
<dt><i>-I --interface interface name</i></dt> 
<dd>By default on linux and BSD systems hping3 uses default routing interface. In other systems or when there is no default route hping3 uses the first non-loopback interface. However you are able to force hping3 to use the interface you need using this option. Note: you don't need to specify the whole name, for example -I et will match eth0 ethernet0 myet1 et cetera. If no interfaces match hping3 will try to use lo.</dd> 
<dt><i>-V --verbose</i></dt> 
<dd>Enable verbose output. TCP replies will be shown as follows: <p>len=46 ip=192.168.1.1 flags=RA DF seq=0 ttl=255 id=0 win=0 rtt=0.4 ms tos=0 iplen=40 seq=0 ack=1380893504 sum=2010 urp=0</p> </dd> 
<dt><i>-D --debug</i></dt> 
<dd>Enable debug mode, it's useful when you experience some problem with hping3. When debug mode is enabled you will get more information about <b>interface detection, data link layer access, interface settings, options</b> <b>parsing, fragmentation, HCMP protocol</b> and other stuff.</dd> 
<dt><i>-z --bind</i></dt> 
<dd>Bind CTRL+Z to <b>time to live (TTL)</b> so you will able to increment/decrement ttl of outgoing packets pressing CTRL+Z once or twice.</dd> 
<dt><i>-Z --unbind</i></dt> 
<dd>Unbind CTRL+Z so you will able to stop hping3.</dd> 
<dt><i>--beep</i></dt> 
<dd>Beep for every matching received packet (but not for ICMP errors).</dd>
</dl> <h2>PROTOCOL SELECTION</h2>
<p>Default protocol is TCP, by default hping3 will send tcp headers to target host's port 0 with a winsize of 64 without any tcp flag on. Often this is the best way to do an 'hide ping', useful when target is behind a firewall that drop ICMP. Moreover a tcp null-flag to port 0 has a good probability of not being logged.</p>
<dl> 
<dt><i>-0 --rawip</i></dt> 
<dd>RAW IP mode, in this mode hping3 will send IP header with data appended with --signature and/or --file, see also --ipproto that allows you to set the ip protocol field.</dd> 
<dt><i>-1 --icmp</i></dt> 
<dd>ICMP mode, by default hping3 will send ICMP echo-request, you can set other ICMP type/code using <b>--icmptype --icmpcode</b> options.</dd> 
<dt><i>-2 --udp</i></dt> 
<dd>UDP mode, by default hping3 will send udp to target host's port 0. UDP header tunable options are the following: <b>--baseport, --destport, --keep.</b></dd> 
<dt><i>-8 --scan</i></dt> 
<dd>Scan mode, the option expects an argument that describes groups of ports to scan. port groups are comma separated: a number describes just a single port, so 1,2,3 means port 1, 2 and 3. ranges are specified using a start-end notation, like 1-1000, that tell hping to scan ports between 1 and 1000 (included). the special word <b>all</b> is an alias for 0-65535, while the special word <b>known</b> includes all the ports listed in /etc/services. <br/> Groups can be combined, so the following command line will scan ports between 1 and 1000 AND port 8888 AND ports listed in /etc/services: <b>hping --scan 1-1000,8888,known -S target.host.com</b> <br/> Groups can be negated (subtracted) using a ! character as prefix, so the following command line will scan all the ports NOT listed in /etc/services in the range 1-1024: <b>hping --scan '1-1024,!known' -S target.host.com</b> <br/> Keep in mind that while hping seems much more like a port scanner in this mode, most of the hping switches are still honored, so for example to perform a SYN scan you need to specify the <b>-S</b> option, you can change the TCP windows size, TTL, control the IP fragmentation as usually, and so on. The only real difference is that the standard hping behaviors are encapsulated into a scanning algorithm. <br/> <b>Tech note</b>: The scan mode uses a two-processes design, with shared memory for synchronization. The scanning algorithm is still not optimal, but already quite fast. <br/> <b>Hint</b>: unlike most scanners, hping shows some interesting info about received packets, the IP ID, TCP win, TTL, and so on, don't forget to look at this additional information when you perform a scan! Sometimes they shows interesting details.</dd> 
<dt><i>-9 --listen signature</i></dt> 
<dd>HPING3 listen mode, using this option hping3 waits for packet that contain <i>signature</i> and dump from <i>signature</i> end to packet's end. For example if hping3 --listen TEST reads a packet that contain <b>234-09sdflkjs45-TESThello_world</b> it will display <b>hello_world</b>.</dd>
</dl> <h2>IP RELATED OPTIONS</h2>
<dl> 
<dt><i>-a --spoof hostname</i></dt> 
<dd>Use this option in order to set a fake IP source address, this option ensures that target will not gain your real address. However replies will be sent to spoofed address, so you will can't see them. In order to see how it's possible to perform spoofed/idle scanning see the <b>HPING3-HOWTO</b>.</dd> 
<dt><i>--rand-source</i></dt> 
<dd>This option enables the <b>random source mode</b>. hping will send packets with random source address. It is interesting to use this option to stress firewall state tables, and other per-ip basis dynamic tables inside the TCP/IP stacks and firewall software.</dd> 
<dt><i>--rand-dest</i></dt> 
<dd>This option enables the <b>random destination mode</b>. hping will send the packets to random addresses obtained following the rule you specify as the target host. You need to specify a numerical IP address as target host like <b>10.0.0.x</b>. All the occurrences of <b>x</b> will be replaced with a random number in the range 0-255. So to obtain Internet IP addresses in the whole IPv4 space use something like <b>hping x.x.x.x --rand-dest</b>. If you are not sure about what kind of addresses your rule is generating try to use the <b>--debug</b> switch to display every new destination address generated. When this option is turned on, matching packets will be accept from all the destinations. <br/> <b>Warning</b>: when this option is enabled hping can't detect the right outgoing interface for the packets, so you should use the <b>--interface</b> option to select the desired outgoing interface.</dd> 
<dt><i>-t --ttl time to live</i></dt> 
<dd>Using this option you can set <b>TTL (time to live)</b> of outgoing packets, it's likely that you will use this with <b>--traceroute</b> or <b>--bind</b> options. If in doubt try <b></b>`<b>hping3 some.host.com -t 1 --traceroute</b>'.</dd> 
<dt><i>-N --id</i></dt> 
<dd>Set ip-&gt;id field. Default id is random but if fragmentation is turned on and id isn't specified it will be <b>getpid() &amp; 0xFFFF</b>, to implement a better solution is in TODO list.</dd> 
<dt><i>-H --ipproto</i></dt> 
<dd>Set the ip protocol in RAW IP mode.</dd> 
<dt><i>-W --winid</i></dt> 
<dd>id from Windows* systems before Win2k has different byte ordering, if this option is enable hping3 will properly display id replies from those Windows.</dd> 
<dt><i>-r --rel</i></dt> 
<dd>Display id increments instead of id. See the <b>HPING3-HOWTO</b> for more information. Increments aren't computed as id[N]-id[N-1] but using packet loss compensation. See relid.c for more information.</dd> 
<dt><i>-f --frag</i></dt> 
<dd>Split packets in more fragments, this may be useful in order to test IP stacks fragmentation performance and to test if some packet filter is so weak that can be passed using tiny fragments (anachronistic). Default 'virtual mtu' is 16 bytes. see also <i>--mtu</i> option.</dd> 
<dt><i>-x --morefrag</i></dt> 
<dd>Set more fragments IP flag, use this option if you want that target host send an <b>ICMP time-exceeded during reassembly</b>.</dd> 
<dt><i>-y --dontfrag</i></dt> 
<dd>Set don't fragment IP flag, this can be used to perform <b>MTU path discovery</b>.</dd> 
<dt><i>-g --fragoff fragment offset value</i></dt> 
<dd>Set the fragment offset.</dd> 
<dt><i>-m --mtu mtu value</i></dt> 
<dd>Set different 'virtual mtu' than 16 when fragmentation is enabled. If packets size is greater that 'virtual mtu' fragmentation is automatically turned on.</dd> 
<dt><i>-o --tos hex_tos</i></dt> 
<dd>Set <b>Type Of Service (TOS)</b>, for more information try <b>--tos help</b>.</dd> 
<dt><i>-G --rroute</i></dt> 
<dd>Record route. Includes the RECORD_ROUTE option in each packet sent and displays the route buffer of returned packets. Note that the IP header is only large enough for nine such routes. Many hosts ignore or discard this option. Also note that using hping you are able to use record route even if target host filter ICMP. Record route is an IP option, not an ICMP option, so you can use record route option even in TCP and UDP mode.</dd>
</dl> <h2>ICMP RELATED OPTIONS</h2>
<dl> 
<dt><i>-C --icmptype type</i></dt> 
<dd>Set icmp type, default is <b>ICMP echo request</b> (implies --icmp).</dd> 
<dt><i>-K --icmpcode code</i></dt> 
<dd>Set icmp code, default is 0 (implies --icmp).</dd> 
<dt><i>--icmp-ipver</i></dt> 
<dd>Set IP version of IP header contained into ICMP data, default is 4.</dd> 
<dt><i>--icmp-iphlen</i></dt> 
<dd>Set IP header length of IP header contained into ICMP data, default is 5 (5 words of 32 bits).</dd> 
<dt><i>--icmp-iplen</i></dt> 
<dd>Set IP packet length of IP header contained into ICMP data, default is the real length.</dd> 
<dt><i>--icmp-ipid</i></dt> 
<dd>Set IP id of IP header contained into ICMP data, default is random.</dd> 
<dt><i>--icmp-ipproto</i></dt> 
<dd>Set IP protocol of IP header contained into ICMP data, default is TCP.</dd> 
<dt><i>--icmp-cksum</i></dt> 
<dd>Set ICMP checksum, for default is the valid checksum.</dd> 
<dt><i>--icmp-ts</i></dt> 
<dd>Alias for --icmptype 13 (to send ICMP timestamp requests).</dd> 
<dt><i>--icmp-addr</i></dt> 
<dd>Alias for --icmptype 17 (to send ICMP address mask requests).</dd>
</dl> <h2>TCP/UDP RELATED OPTIONS</h2>
<dl> 
<dt><i>-s --baseport source port</i></dt> 
<dd>hping3 uses source port in order to guess replies sequence number. It starts with a base source port number, and increase this number for each packet sent. When packet is received sequence number can be computed as <i>replies.dest.port - base.source.port</i>. Default base source port is random, using this option you are able to set different number. If you need that source port not be increased for each sent packet use the <i>-k --keep</i> option.</dd> 
<dt><i>-p --destport [+][+]dest port</i></dt> 
<dd>Set destination port, default is 0. If '+' character precedes dest port number (i.e. +1024) destination port will be increased for each reply received. If double '+' precedes dest port number (i.e. ++1024), destination port will be increased for each packet sent. By default destination port can be modified interactively using <b>CTRL+z</b>.</dd> 
<dt><i>--keep</i></dt> 
<dd>keep still source port, see <i>--baseport</i> for more information.</dd> 
<dt><i>-w --win</i></dt> 
<dd>Set TCP window size. Default is 64.</dd> 
<dt><i>-O --tcpoff</i></dt> 
<dd>Set fake tcp data offset. Normal data offset is tcphdrlen / 4.</dd> 
<dt><i>-M --tcpseq</i></dt> 
<dd>Set the TCP sequence number.</dd> 
<dt><i>-L --tcpack</i></dt> 
<dd>Set the TCP ack.</dd> 
<dt><i>-Q --seqnum</i></dt> 
<dd>This option can be used in order to collect sequence numbers generated by target host. This can be useful when you need to analyze whether TCP sequence number is predictable. Output example: <p><b>#hping3 win98 --seqnum -p 139 -S -i u1 -I eth0</b></p> <pre>HPING uaz (eth0 192.168.4.41): S set, 40 headers + 0 data bytes
2361294848 +2361294848
2411626496 +50331648
2545844224 +134217728
2713616384 +167772160
2881388544 +167772160
3049160704 +167772160
3216932864 +167772160
3384705024 +167772160
3552477184 +167772160
3720249344 +167772160
3888021504 +167772160
4055793664 +167772160
4223565824 +167772160</pre> <p>The first column reports the sequence number, the second difference between current and last sequence number. As you can see target host's sequence numbers are predictable.</p> </dd> 
<dt><i>-b --badcksum</i></dt> 
<dd>Send packets with a bad UDP/TCP checksum.</dd> 
<dt><i>--tcp-mss</i></dt> 
<dd>Enable the TCP MSS option and set it to the given value.</dd> 
<dt><i>--tcp-timestamp</i></dt> 
<dd>Enable the TCP timestamp option, and try to guess the timestamp update frequency and the remote system uptime.</dd> 
<dt><i>-F --fin</i></dt> 
<dd>Set FIN tcp flag.</dd> 
<dt><i>-S --syn</i></dt> 
<dd>Set SYN tcp flag.</dd> 
<dt><i>-R --rst</i></dt> 
<dd>Set RST tcp flag.</dd> 
<dt><i>-P --push</i></dt> 
<dd>Set PUSH tcp flag.</dd> 
<dt><i>-A --ack</i></dt> 
<dd>Set ACK tcp flag.</dd> 
<dt><i>-U --urg</i></dt> 
<dd>Set URG tcp flag.</dd> 
<dt><i>-X --xmas</i></dt> 
<dd>Set Xmas tcp flag.</dd> 
<dt><i>-Y --ymas</i></dt> 
<dd>Set Ymas tcp flag.</dd>
</dl> <h2>COMMON OPTIONS</h2>
<dl> 
<dt><i>-d --data data size</i></dt> 
<dd>Set packet body size. Warning, using --data 40 hping3 will not generate 0 byte packets but protocol_header+40 bytes. hping3 will display packet size information as first line output, like this: <b>HPING www.yahoo.com (ppp0 204.71.200.67): NO FLAGS are set, 40 headers + 40 data bytes</b></dd> 
<dt><i>-E --file filename</i></dt> 
<dd>Use <b>filename</b> contents to fill packet's data.</dd> 
<dt><i>-e --sign signature</i></dt> 
<dd>Fill first <i>signature length</i> bytes of data with <i>signature</i>. If the <i>signature length</i> is bigger than data size an error message will be displayed. If you don't specify the data size hping will use the signature size as data size. This option can be used safely with <i>--file filename</i> option, remainder data space will be filled using <i>filename</i>.</dd> 
<dt><i>-j --dump</i></dt> 
<dd>Dump received packets in hex.</dd> 
<dt><i>-J --print</i></dt> 
<dd>Dump received packets' printable characters.</dd> 
<dt><i>-B --safe</i></dt> 
<dd>Enable safe protocol, using this option lost packets in file transfers will be resent. For example in order to send file /etc/passwd from host A to host B you may use the following: <pre><i>[host_a]</i>
<b># hping3 host_b --udp -p 53 -d 100 --sign signature --safe --file /etc/passwd</b>
<i>[host_b]</i>
<b># hping3 host_a --listen signature --safe --icmp</b></pre> </dd> 
<dt><i>-u --end</i></dt> 
<dd>If you are using <i>--file filename</i> option, tell you when EOF has been reached. Moreover prevent that other end accept more packets. Please, for more information see the <b>HPING3-HOWTO</b>.</dd> 
<dt><i>-T --traceroute</i></dt> 
<dd>Traceroute mode. Using this option hping3 will increase ttl for each <b>ICMP time to live 0 during transit</b> received. Try <b>hping3 host --traceroute</b>. This option implies --bind and --ttl 1. You can override the ttl of 1 using the --ttl option. Since 2.0.0 stable it prints RTT information.</dd> 
<dt><i>--tr-keep-ttl</i></dt> 
<dd>Keep the TTL fixed in traceroute mode, so you can monitor just one hop in the route. For example, to monitor how the 5th hop changes or how its RTT changes you can try <b>hping3 host --traceroute --ttl 5 --tr-keep-ttl</b>.</dd> 
<dt><i>--tr-stop</i></dt> 
<dd>If this option is specified hping will exit once the first packet that isn't an ICMP time exceeded is received. This better emulates the traceroute behavior.</dd> 
<dt><i>--tr-no-rtt</i></dt> 
<dd>Don't show RTT information in traceroute mode. The ICMP time exceeded RTT information aren't even calculated if this option is set.</dd> 
<dt><i>--tcpexitcode</i></dt> 
<dd>Exit with last received packet tcp-&gt;th_flag as exit code. Useful for scripts that need, for example, to known if the port 999 of some host reply with SYN/ACK or with RST in response to SYN, i.e. the service is up or down.</dd>
</dl> <h2>TCP OUTPUT FORMAT</h2>
<p>The standard TCP output format is the following:</p>
<p>len=46 ip=192.168.1.1 flags=RA DF seq=0 ttl=255 id=0 win=0 rtt=0.4 ms</p>
<p><b>len</b> is the size, in bytes, of the data captured from the data link layer excluding the data link header size. This may not match the IP datagram size due to low level transport layer padding.</p>
<p><b>ip</b> is the source ip address.</p>
<p><b>flags</b> are the TCP flags, R for RESET, S for SYN, A for ACK, F for FIN, P for PUSH, U for URGENT, X for not standard 0x40, Y for not standard 0x80.</p>
<p>If the reply contains <b>DF</b> the IP header has the don't fragment bit set.</p>
<p><b>seq</b> is the sequence number of the packet, obtained using the source port for TCP/UDP packets, the sequence field for ICMP packets.</p>
<p><b>id</b> is the IP ID field.</p>
<p><b>win</b> is the TCP window size.</p>
<p><b>rtt</b> is the round trip time in milliseconds.</p>
<p>If you run hping using the <b>-V</b> command line switch it will display additional information about the packet, example:</p>
<p>len=46 ip=192.168.1.1 flags=RA DF seq=0 ttl=255 id=0 win=0 rtt=0.4 ms tos=0 iplen=40 seq=0 ack=1223672061 sum=e61d urp=0</p>
<p><b>tos</b> is the type of service field of the IP header.</p>
<p><b>iplen</b> is the IP total len field.</p>
<p><b>seq and ack</b> are the sequence and acknowledge 32bit numbers in the TCP header.</p>
<p><b>sum</b> is the TCP header checksum value.</p>
<p><b>urp</b> is the TCP urgent pointer value.</p>
 <h2>UDP OUTPUT FORMAT</h2>
<p>The standard output format is:</p>
<p>len=46 ip=192.168.1.1 seq=0 ttl=64 id=0 rtt=6.0 ms</p>
<p>The field meaning is just the same as the TCP output meaning of the same fields.</p>
 <h2>ICMP OUTPUT FORMAT</h2>
<p>An example of ICMP output is:</p>
<p>ICMP Port Unreachable from ip=192.168.1.1 name=nano.marmoc.net</p>
<p>It is very simple to understand. It starts with the string &quot;ICMP&quot; followed by the description of the ICMP error, Port Unreachable in the example. The ip field is the IP source address of the IP datagram containing the ICMP error, the name field is just the numerical address resolved to a name (a dns PTR request) or UNKNOWN if the resolution failed.</p>
<p>The ICMP Time exceeded during transit or reassembly format is a bit different:</p>
<p>TTL 0 during transit from ip=192.168.1.1 name=nano.marmoc.net</p>
<p>TTL 0 during reassembly from ip=192.70.106.25 name=UNKNOWN</p>
<p>The only difference is the description of the error, it starts with TTL 0.</p>
 <h2>AUTHOR</h2>
<p>Salvatore Sanfilippo &lt;antirez@invece.org&gt;, with the help of the people mentioned in AUTHORS file and at http://www.hping.org/authors.html</p> <h2>BUGS</h2>
<p>Even using the --end and --safe options to transfer files the final packet will be padded with 0x00 bytes.</p>
<p>Data is read without care about alignment, but alignment is enforced in the data structures. This will not be a problem under i386 but, while usually the TCP/IP headers are naturally aligned, may create problems with different processors and bogus packets if there is some unaligned access around the code (hopefully none).</p>
<p>On solaris hping does not work on the loopback interface. This seems a solaris problem, as stated in the tcpdump-workers mailing list, so the libpcap can't do nothing to handle it properly.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-ping/">ping</a>(8), <a href="/docs/linux/man/8-traceroute/">traceroute</a>(8), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), <a href="/docs/linux/man/1-nmap/">nmap</a>(1)</p>

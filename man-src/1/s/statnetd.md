---
title: "statnetd(1)"
name: "statnetd"
section: "1"
letter: "s"
url: "/docs/linux/man/1-statnetd/"
description: "statnet,statnetd – views the statistics of Ethernet and PLIP/PPP/SLIP for TCP, IP, IPX, Appletalk, etc"
---

<p>statnet,statnetd – views the statistics of Ethernet and PLIP/PPP/SLIP for TCP, IP, IPX, Appletalk, etc</p> <h2>SYNOPSIS</h2>
<p>statnet [ -agipstuh ] [-k key]</p><p>statnetd [ -adgipstuh ] [-k key] [-n name] [-w interface]</p><h2>DESCRIPTION</h2>
<p><b>statnetd</b> is the privileged daemon which collects network data.</p>
<p><b>statnet</b> views the current usage statistics of your Ethernet and PLIP/PPP/SLIP for TCP, IP, IPX, Appletalk, and more. It is terminated by typing &quot;q&quot;.</p>
<p>It shows:</p>
<p>- kilobytes per second on ethernet, PPP, and other interfaces.</p>
<p>- the percentage load of ethernet capacity.</p>
<p>- frames per second.</p>
<p>- how many frames of each type (like IP, 802.2, and some Appletalk or TCP frames) were seen.</p>
<p>The purpose is to give some idea of the quantity and type of network activity (flashing lights on the hub are minimally informative). Other tools such as tcpdump are needed for detailed analysis.</p>
<p>Only certain frames/packets were shown in the first versions. Now the data for many more packets encountered on your net are shown. Only certain TCP/UDP ports are known (under port 1024 by default), and TCP/UDP traffic to unknown port numbers is not shown, although the presence of the frames are shown in protocol counts.</p>
<p>Note that <b>statnetd</b> uses IPC shared memory so there can be many clients such as <b>statnet</b> running. Other clients, such as an SNMP agent, may also be using the data. The <b>statnetd</b> IPC shared memory is enabled for DIPC, so the data from one copy of <b>statnetd</b> is available to all machines on a DIPC cluster.</p> <h2>OPTIONS</h2>
<p>For <b>statnetd</b>, most options select the type of data to be collected. For <b>statnet</b>, most options select the type of data to be displayed. Defaults collect and display most data.</p>
<dl> 
<dt><b>-a</b></dt> 
<dd>Appletalk protocol</dd> 
<dt><b>-d</b></dt> 
<dd>Daemonize ( <b>statnetd</b> only). Run as a background process. Probably should be entered as &quot;/usr/local/bin/statnetd -d&quot; in /etc/rc.d/rc.local.</dd> 
<dt><b>-g</b></dt> 
<dd>General statistics</dd> 
<dt><b>-i</b></dt> 
<dd>IP Protocols</dd> 
<dt><b>-k key</b></dt> 
<dd>Use <i>key</i> as the shared memory key. Base 16 recognized with '0x' prefix, base 8 with '0' prefix, otherwise <i>key</i> is in base 10.</dd> 
<dt><b>-n name</b></dt> 
<dd>Server or network name ( <b>statnetd</b> only). The label other than <a href="/docs/linux/man/2-uname/">uname</a>(2) nodename to label the data with. Often a computer or network name is used.</dd> 
<dt><b>-p</b></dt> 
<dd>PLIP/PPP/SLIP statistics</dd> 
<dt><b>-s</b></dt> 
<dd>IEEE 802.2 SAP protocol</dd> 
<dt><b>-t</b></dt> 
<dd>TCP/IP protocol</dd> 
<dt><b>-u</b></dt> 
<dd>UDP/IP protocol</dd> 
<dt><b>-w interface</b></dt> 
<dd>Specify an interface to monitor other than the default &quot;eth0&quot; ( <b>statnetd</b> only). See <i>/proc/net/dev</i> for a list of interfaces.</dd> 
<dt><b>-h</b></dt> 
<dd>print a short help message</dd>
</dl> <h2>DISPLAY</h2>
<p>The <b>statnet</b> display client appearance will vary depending upon options and display type. It can operate under &quot;curses&quot; or &quot;ncurses&quot; libraries (compile time option). Another popular trick on X-Windows is to open an xterm window which is tall and as narrow as the &quot;General&quot; display, so the subwindows appear below each other.</p>
<p>Totals may vary slightly due to the data being captured as it is being collected, as more packets may arrive while the totals are being prepared for display (fortunately packets arrive slowly compared to the speed of copying the totals).</p>
<p>The percentage numbers are the percent of the total number of frames during the display period.</p>
<p>If the network interface reports errors, a summary is reported near the bottom of the &quot;General&quot; display. Error behavior depends upon your interface and device driver. (Error reporting not working in 3.2) <br/>
</p> <h3>SAMPLE TEXT DISPLAY</h3>
<pre>                           STATISTICS OF NETWORKS
GENERAL  Frame:  341/6  sec  ===== 802.2 SAP =====  ==== TCP/IP PORTS ===
         KB/s Frame/s AvLen                         fragment    18   5.3%
all      5.98      56   107   NetBIOS:  216  63.3%       www:    0   0.0%
eth      5.98      56   107      0xB4:   11   3.2%      echo:    0   0.0%
                                 SNAP:    9   2.6%   NetBIOS:    0   0.0%
                                  RPL:    1   0.3%       ftp:    0   0.0%
                                  SNA:    4   1.2%
                              NetWare:    2   0.6%
                             SpanTree:    3   0.9%
802.2 pkt/sec:     41
 Ethernet Load   0.49%
 490 err/Hr( 0%) 490 drop/Hr ===== PROTOCOLS =====  ==== UDP/IP PORTS ===
                                                     NetB Dg:   56  16.4%
==== IP PROTOCOLS ====       IEEE802.3  246  72.1%      snmp:    0   0.0%
                              Ethernet   77  22.6%  fragment     0   0.0%
    UDP:    58  17.0%              ARP   13   3.8%   NetB NS:    0   0.0%
    TCP:    18   5.3%         HP Probe    3   0.9%    domain:    2   0.6%
   ICMP:     1   0.3%          DEC LAT    2   0.6%       ntp:    0   0.0%
                                Novell    0   0.0%   loc-srv:    0   0.0%
                                                       timed:    0   0.0%
                                                      syslog:    0   0.0%
                             Other:       0   0.0%</pre> <h2>FILES</h2>
<p>The files <i>/etc/services</i>, <i>/etc/opt/statnet/services</i>, and <i>services</i> in the current directory are read in that order for port number definitions. Later definitions override previous ones. A few names are replaced with shorter or more recognizable names (ie, <i>nameserver</i> is replaced with <i>DNS</i>).</p>
<p>File format:</p>
<pre>      telnet           23/tcp    # Telnet</pre><p>The above line specifies that TCP port 23 is used for the <b>telnet</b> service.</p><p>The file <i>/etc/protocols</i> is also read with the <b><a href="/docs/linux/man/3-getprotoent/">getprotoent</a>(3)</b> routine for IP protocol definitions.</p> <h2>PROBLEMS</h2>
<p>By default the eth0 ethernet device is monitored. Monitoring SLIP or PPP devices may not work. Data from devices other than the one specified may be shown, depending upon operating system characteristics of a promiscuous socket.</p>
<p>Many networking numbers are compiled within the program and cannot be updated without altering a source file. But this is still more informative than a flashing light on the hub.</p> <h2>AUTHOR</h2>
<p><i>Jeroen Baekelandt</i> is the original author.</p> <pre>jeroenb@igwe.vub.ac.be
we47143@vub.ac.be</pre> <p><i>Scot E. Wilcoxon</i> is present maintainer of Statnet. Made numerous alterations to the original. Generalized to tally arbitrary packet types rather than specific ones, changed to use daemon and shared memory instead of coroutines. Modified for glibc2(libc6) under 2.1.1* kernels.</p> <pre>sewilco@fieldday.mn.org</pre> <p><i>Philip Hands</i> maintains Debian netdiag packaging, and added glibc2(libc6) alterations.</p> <pre>phil@hands.com</pre> <p><i>Christoph Lameter</i> wrote the first version of this man page, and did Debian netdiag packaging.</p> <pre>chris@waterf.org</pre> <h2>COPYRIGHT GPL</h2>
<p><i>Copyright 21DEC2002 Scot E. Wilcoxon All Rights Reserved</i></p>

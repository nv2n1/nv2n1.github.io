---
title: "ipfilter(4)"
name: "ipfilter"
section: "4"
letter: "i"
url: "/docs/linux/man/4-ipfilter/"
description: "ipfilter – Introduction to IP packet filtering"
---

<p>ipfilter – Introduction to IP packet filtering</p> <h2>DESCRIPTION</h2>
<p>IP Filter is a TCP/IP packet filter, suitable for use in a firewall environment. To use, it can either be used as a loadable kernel module or incorporated into your UNIX kernel; use as a loadable kernel module where possible is highly recommended. Scripts are provided to install and patch system files, as required.</p> <h2>FEATURES</h2>
<p>The IP packet filter can:</p>
<dl> 
 
<dd>explicitly deny/permit any packet from passing through</dd> 
 
<dd>distinguish between various interfaces</dd> 
 
<dd>filter by IP networks or hosts</dd> 
 
<dd>selectively filter any IP protocol</dd> 
 
<dd>selectively filter fragmented IP packets</dd> 
 
<dd>selectively filter packets with IP options</dd> 
 
<dd>send back an ICMP error/TCP reset for blocked packets</dd> 
 
<dd>keep packet state information for TCP, UDP and ICMP packet flows</dd> 
 
<dd>keep fragment state information for any IP packet, applying the same rule to all fragments.</dd> 
 
<dd>act as a Network Address Translator (NAT)</dd> 
 
<dd>use redirection to setup true transparent proxy connections</dd> 
 
<dd>provide packet header details to a user program for authentication</dd> 
 
<dd>in addition, supports temporary storage of pre-authenticated rules for passing packets through</dd>
</dl>
<p>Special provision is made for the three most common Internet protocols, TCP, UDP and ICMP. The IP Packet filter allows filtering of:</p>
<dl> 
 
<dd>Inverted host/net matchingTCP/UDP packets by port number or a port number range</dd> 
 
<dd>ICMP packets by type/code</dd> 
 
<dd>&quot;established&quot; TCP packets</dd> 
 
<dd>On any arbitrary combination of TCP flags</dd> 
 
<dd>&quot;short&quot; (fragmented) IP packets with incomplete headers can be filtered</dd> 
 
<dd>any of the 19 IP options or 8 registered IP security classes TOS (Type of Service) field in packets</dd>
</dl>
<p>To keep track of the performance of the IP packet filter, a logging device is used which supports logging of:</p>
<dl> 
 
<dd>the TCP/UDP/ICMP and IP packet headers</dd> 
 
<dd>the first 128 bytes of the packet (including headers)</dd>
</dl>
<p>A packet can be logged when:</p>
<dl> 
 
<dd>it is successfully passed through</dd> 
 
<dd>it is blocked from passing through</dd> 
 
<dd>it matches a rule setup to look for suspicious packets</dd>
</dl>
<p>IP Filter keeps its own set of statistics on:</p>
<dl> 
 
<dd>packets blocked</dd> 
 
<dd>packets (and bytes!) used for accounting</dd> 
 
<dd>packets passed</dd> 
 
<dd>packets logged</dd> 
 
<dd>attempts to log which failed (buffer full)</dd> 
 
<dd>and much more, for packets going both in and out.  </dd>
</dl> <h2>Tools</h2>
<p>The current implementation provides a small set of tools, which can easily be used and integrated with regular unix shells and tools. A brief description of the tools provided:</p>
<p>ipf(8) reads in a set of rules, from either stdin or a file, and adds them to the kernels current list (appending them). It can also be used to flush the current filter set or delete individual filter rules. The file format is described in ipf(5).</p>
<p>ipfs(8) is a utility to temporarily lock the IP Filter kernel tables (state tables and NAT mappings) and write them to disk. After that the system can be rebooted, and ipfs can be used to read these tables from disk and restore them into the kernel. This way the system can be rebooted without the connections being terminated.</p>
<p>ipfstat(8) interrogates the kernel for statistics on packet filtering, so far, and retrieves the list of filters in operation for inbound and outbound packets.</p>
<p>ipftest(1) reads in a filter rule file and then applies sample IP packets to the rule file. This allows for testing of filter list and examination of how a packet is passed along through it.</p>
<p>ipmon(8) reads buffered data from the logging device (default is /dev/ipl) for output to either:</p>
<dl> 
 
<dd>screen (standard output)</dd> 
 
<dd>file</dd> 
 
<dd>syslog</dd>
</dl>
<p>ipsend(1) generates arbitary IP packets for ethernet connected machines.</p>
<p>ipresend(1) reads in a data file of saved IP packets (ie snoop/tcpdump/etherfind output) and sends it back across the network.</p>
<p>iptest(1) contains a set of test &quot;programs&quot; which send out a series of IP packets, aimed at testing the strength of the TCP/IP stack at which it is aimed at. WARNING: this may crash machine(s) targeted!</p>
<p>ipnat(8) reads in a set of rules, from either stdin or a file and adds them to the kernels current list of active NAT rules. NAT rules can also be deleted using ipnat. The format of the configuration file to be used with ipnat is described in ipnat(5).</p>
<p>For use in your own programs (e.g. for writing of transparent application proxies), the programming interface and the associated ioctl's are documented in ipf(4).</p>
<p>Documentation on ioctl's and the format of data saved to the logging character device is provided in ipl(4) so that you may develop your own applications to work with or in place of any of the above.</p>
<p>Similar, the interface to the NAT code is documented in ipnat(4).</p>
 <h2>PACKET PROCESSING FLOW</h2>
<p>The following diagram illustrates the flow of TCP/IP packets through the various stages introduced by IP Filter.</p>

<pre>                                   IN
                                    |
                                    V
          +-------------------------+--------------------------+
          |                         |                          |
          |                         V                          |
          |            Network Address Translation             |
          |                         |                          |
          |         authenticated   |                          |
          |       +-------&lt;---------+                          |
          |       |                 |                          |
          |       |                 V                          |
          |       V           IP Accounting                    |
          |       |                 |                          |
          |       |                 V                          |
          |       |        Fragment Cache Check--+             |
          |       |                 |            |             |
          |       V                 V            V             |
          |       |         Packet State Check--&gt;+             |
          |       |                 |            |             |
          |       |       +-&gt;--+    |            |             |
          |       |       |    |    V            |             |
          |       V   groups   IP Filtering      V             |
          |       |       |    |    |            |             |
          |       |       +--&lt;-+    |            |             |
          |       |                 |            |             |
          |       +----------------&gt;|&lt;-----------+             |
          |                         |                          |
          |                         V                          |
          |                +---&lt;----+                          |
          |                |        |                          |
          |            function     |                          |
          |                |        V                          |
          |                +---&gt;----+                          |
          |                         |                          |
          |                         V                          |
       +--|---&lt;--- fast-route ---&lt;--+                          |
       |  |                         |                          |
       |  |                         V                          |
       |  +-------------------------+--------------------------+
       |                            |
       |                        pass only
       |                            |
       |                            V
       V               [KERNEL TCP/IP Processing]
       |                            |
       |  +-------------------------+--------------------------+
       |  |                         |                          |
       |  |                         V                          |
       |  |                Fragment Cache Check--+             |
       |  |                         |            |             |
       |  |                         V            V             |
       |  |                 Packet State Check--&gt;+             |
       |  |                         |            |             |
       |  |                         V            |             |
       V  |                    IP Filtering      |             |
       |  |                         |            V             |
       |  |                         |&lt;-----------+             |
       |  |                         V                          |
       |  |                   IP Accounting                    |
       |  |                         |                          |
       |  |                         V                          |
       |  |            Network Address Translation             |
       |  |                         |                          |
       |  |                         V                          |
       |  +-------------------------+--------------------------+
       |                            |
       |                        pass only
       V                            |
       +---------------------------&gt;|
                                    V
                                   OUT</pre>
 <h2>MORE INFORMATION</h2>
<p>More information (including pointers to the FAQ and the mailing list) can be obtained from the sofware's official homepage: www.ipfilter.org</p>
 <h2>SEE ALSO</h2>
<p>ipf(4), ipf(5), ipf(8), ipfilter(5), ipfs(8), ipfstat(8), ipftest(1), ipl(4), ipmon(8), ipnat(8), ipnat(4),</p>

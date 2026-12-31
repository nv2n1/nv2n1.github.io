---
title: "gdomap(8)"
name: "gdomap"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gdomap/"
description: "gdomap – GNUstep Distributed Objects name server"
---

<p>gdomap – GNUstep Distributed Objects name server</p>
 <h2>SYNOPSIS</h2>
<pre><code>gdomap [-C|-H] [-I pidfile] [-L name] [-M name] [-N] [-P number] [-R name] [-S] [-T type] [-U name] [-a file] [-c file] [-d] [-f] [-i seconds] [-j path] [-p]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdomap</b> The gdomap daemon is used by GNUstep programs to look up distributed objects of processes running across the network (and between different user accounts on a single machine). The daemon is NOT used for lookup where two processes belonging to the same user are using a host-local connection. This manual page explains the usage of gdomap. For design and implementation information (and special notes for packagers), please see the HTML documentation installed in $GNUSTEP_SYSTEM_DOC, under Command-line Tools.</p>
<p>Usually the gdomap daemon is started at system boot time and binds itself to port 538. See the <i>GNUstep Build Guide</i> for a sample startup script.</p>

<p>By default gdomap probes every machine on the local network to see if there is a copy of gdomap running on it. This is done for class-C networks and subnets of class-C networks. If your host is on a class-B or class-A net then the default behaviour is to treat it as a class-C net and probe only the hosts that would be expected on a class-C network of the same number.</p>
<p>If you are running on a class-A or class-B network, or if your net has a large number of hosts which will not have gdomap on them - you may want to supply a configuration file listing the hosts to be probed explicitly, rather than getting gdomap to probe all hosts on the local net.</p>
<p>You may also want to supply the <i>configuration file</i> so that hosts which are not actually on your local network can still be found when your code tries to connect to a host using @&quot;*&quot; as the host name. NB. this functionality does not exist in OpenStep.</p>
<p>A <i>configuration file</i> consists of a list of IP addresses to be probed. The IP addresses should be in standard 'dot' notation, one per line. Empty lines are permitted in the configuration file. Anything on a line after a hash ('#') is ignored. You tell gdomap about the config file with the '-c' command line option.</p>
<p>gdomap uses the SIOCGIFCONF ioctl to build a list of IP addresses and netmasks for the network interface cards on your machine. On some operating systems, this facility is not available (or is broken), so you must tell gdomap the addresses and masks of the interfaces using the '-a' command line option. The file named with '-a' should contain a series of lines with space separated pairs of addresses and masks in 'dot' notation. You must NOT include loopback interfaces in this list. If you want to support broadcasting of probe information on a network, you may supply the broadcast address as a third item on the line. If your operating system has some other method of giving you a list of network interfaces and masks, please send me example code so that I can implement it in gdomap.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-C</b></dt> 
<dd>help about configuration</dd> 
<dt><b>-H</b></dt> 
<dd>general help</dd> 
<dt><b>-I</b></dt> 
<dd>pid file to write pid</dd> 
<dt><b>-L </b><i>name</i></dt> 
<dd>perform lookup for name then quit.</dd> 
<dt><b>-M </b><i>name</i></dt> 
<dd>machine name for <b>-L</b> and <b>-N</b></dd> 
<dt><b>-N</b></dt> 
<dd>list all names registered on host</dd> 
<dt><b>-P </b><i>number</i></dt> 
<dd>port number required for <b>-R</b> option.</dd> 
<dt><b>-R </b><i>name</i></dt> 
<dd>register name locally then quit. <b>-S</b></dd> 
<dt><b>-S</b></dt> 
<dd>list the addresses of all gdomap servers known to host</dd> 
<dt><b>-T </b><i>type</i></dt> 
<dd>port type for <b>-L</b> , <b>-R</b> and <b>-U</b> options - tcp_gdo, udp_gdo, tcp_foreign, udp_foreign.</dd> 
<dt><b>-U </b><i>name</i></dt> 
<dd>unregister name locally then quit.</dd> 
<dt><b>-a </b><i>file</i></dt> 
<dd>use config file for interface list.</dd> 
<dt><b>-c </b><i>file</i></dt> 
<dd>use config file for probe.</dd> 
<dt><b>-d</b></dt> 
<dd>extra debug logging (normally via syslog).</dd> 
<dt><b>-f</b></dt> 
<dd>avoid fork() to make debugging easy</dd> 
<dt><b>-i </b><i>seconds</i></dt> 
<dd>re-probe at this interval (roughly), min 60</dd> 
<dt><b>-j </b><i>path</i></dt> 
<dd>place the process in a chroot jail at this path rather than in /tmp</dd> 
<dt><b>-p</b></dt> 
<dd>disable probing for other servers</dd>
</dl> <h2>FILES</h2>
<p>Use the <b>-c</b> option to specify a configuration file for gdomap. See under <b>DESCRIPTION</b> for possible configurations.</p>
 <h2>DIAGNOSTICS</h2>
<p>Kill with SIGUSR1 to obtain a dump of all known peers in /tmp/gdomap.dump</p>
<p><b>gdomap -N</b> lists all registered names on the local host.</p>
 <h2>SEE ALSO</h2>
<p><b>gdomap -C</b> gives above instructions on how to set up gdomap.</p>
<p><a href="/docs/linux/man/1-gdnc/">gdnc</a>(1), <a href="/docs/linux/man/7-gnustep/">GNUstep</a>(7), gpbs(1)</p>
<p><i>The GNUstep Build Guide</i> example rc script: &lt;http://gnustep.made-it.com/BuildGuide/index.html#GNUSTEP.SERVICES&gt;</p> <h2>HISTORY</h2>
<p>Work on <b>gdomap</b> started in October 1996.</p>
<p>This manual page first appeared in gnustep-base 1.7.1 (June 2003).</p> <h2>AUTHORS</h2>
<p><b>gdomap</b> was written by Richard Frith-Macdonald &lt;rfm@gnu.org&gt;</p>
<p>This manual page was put together by Martin Brecher &lt;martin@mb-itconsulting.com&gt;.</p>

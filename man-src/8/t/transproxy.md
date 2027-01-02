---
title: "transproxy(8)"
name: "transproxy"
section: "8"
letter: "t"
url: "/docs/linux/man/8-transproxy/"
description: "transproxy – program to start transproxy mode in Linux kernel"
---

<p><b>transproxy </b>- program to start transproxy mode in Linux kernel <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>Usage: transproxy</code></pre><h2>DESCRIPTION</h2>
<p><i>transproxy</i> is a program to start transparent proxy mode in Linux kernel for use with hunt, and the program is a POSIX shell script file.</p>
<p>Make sure you have compiled the kernel with <i>transproxy</i> support (you have to enable IP_FIREWALL option and ALWAYS_DEFRAGMENT and IP_TRANSPARENT_PROXY options when you compile the kernel) and have iptables installed.</p>
<p>The script contains two variables that control on which port it listens and to which port the traffic will be redirected.</p>
<p>The default destination port is 7000 and the redirect port is 7044, to change these and other values, see below in the USAGE section for more information.</p>
<p>The DST_PORT is the port to which ordinary clients (source hosts) tries to connect.</p>
<p>The DST_PORT_PROXY is the port to which the data are redirected and on which listens <i>transproxy</i> user program that does all the black magic with data stream.</p> <h2>USAGE</h2>
<p>Before using the <i>transproxy</i> program, edit the file script at /usr/sbin/<i>transproxy</i>.</p>
<p>You need to set some parameters and we recommend that in Linux kernel you use the program 'iptables' to manipulate the 'netfilter' package filter which is supported and documented in Debian, while the programs placed by upstream ’ipchains' and 'ipfwadm' are no longer present in Debian since 2006, because ’ipfwadm' was the package filter of Linux kernel 2.0 and 'ipchains' was its total replacement in Linux kernel 2.2, and then 'iptables' over 'netfilter' came to replace 'ipchains' completely since kernel 2.4, so 'ipchains' and ’ipfwadm' don't exist in the current Linux kernel versions and don't serve any purpose anymore.</p> <h2>FILES</h2>
<p>/usr/sbin/<i>transproxy</i></p> <h2>EXAMPLES</h2>
<p>HOW IT WORKS TOGETHER - HUNT/TRANSPROXY/TPSERV</p>

<pre>  Here is small example how to use together hunt, transproxy and tpserv.
  1. At the beginning run tpsetup/transproxy program.
     The default destination port is 7000 and redirecting port is 7044.
  2. Run tpserv/tpserv -v (or -vv).
  3. Run hunt and enter arp spoof daemon menu. Do not start the daemon unless
     you modify the tpsetup/transproxy script &quot;i&quot; insert the single arp spoof
     in this order:
          - IP address (name) of your gateway or IP address (name) of destination
            host if the host is in the same IP subnet as source host.
          - as fake mac address enter 'my' or enter your interface MAC address.
          - enter IP address (name) of source host (client) from which you want
            to receive data - connections.
          - optionally enter refresh interval &quot;t&quot; test if the spoof was successful.
  4. from the source host try to run telnet 1.1.1.1 7000 (or telnet
     destination_name 7000) and type some chars. The chars should be echoed back
     by tpserv program.
  You can then play little bit with DST_PORT setting in setup/transproxy script
  and/or -c option of tpserv program or change tpserv to modify data going
  from/to source/destination.
</pre> <h2>SEE ALSO</h2>
<p><b>hunt</b>(8), <b>tpserv</b>(8)</p> <h2>AUTHOR</h2>
<p><i>transproxy</i> was written by Pavel Krauz &lt;kra@gncz.cz&gt;.</p>
<p>This manual page was written by Braulio Henrique Marques Souto &lt;braulio@disroot.org&gt; for the Debian project (but may be used by others).</p>

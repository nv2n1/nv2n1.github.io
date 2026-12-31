---
title: "nss-mymachines(8)"
name: "nss-mymachines"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nss-mymachines/"
description: "nss-mymachines, libnss_mymachines.so.2 – Hostname resolution for local container instances"
---

<p>nss-mymachines, libnss_mymachines.so.2 – Hostname resolution for local container instances</p> <h2>SYNOPSIS</h2>
<pre><code>libnss_mymachines.so.2</code></pre><h2>DESCRIPTION</h2>
<p><b>nss-mymachines</b> is a plug-in module for the GNU Name Service Switch (NSS) functionality of the GNU C Library (<b>glibc</b>), providing hostname resolution for the names of containers running locally that are registered with <b><a href="/docs/linux/man/8-systemd-machined-service/">systemd-machined.service</a></b>(8). The container names are resolved to the IP addresses of the specific container, ordered by their scope. This functionality only applies to containers using network namespacing (see the description of <b>--private-network</b> in <b><a href="/docs/linux/man/1-systemd-nspawn/">systemd-nspawn</a></b>(1)). Note that the name that is resolved is the one registered with <b>systemd-machined</b>, which may be different than the hostname configured inside of the container.</p>
<p>Note that this NSS module only makes available names of the containers running immediately below the current system context. It does not provide host name resolution for containers running side-by-side with the invoking system context, or containers further up or down the container hierarchy. Or in other words, on the host system it provides host name resolution for the containers running immediately below the host environment. When used inside a container environment however, it will not be able to provide name resolution for containers running on the host (as those are siblings and not children of the current container environment), but instead only for nested containers running immediately below its own container environment.</p>
<p>To activate the NSS module, add &quot;mymachines&quot; to the line starting with &quot;hosts:&quot; in /etc/nsswitch.conf.</p>
<p>It is recommended to place &quot;mymachines&quot; before the &quot;resolve&quot; or &quot;dns&quot; entry of the &quot;hosts:&quot; line of /etc/nsswitch.conf in order to make sure that its mappings are preferred over other resolvers such as DNS.</p> <h2>CONFIGURATION IN /ETC/NSSWITCH.CONF</h2>
<p>Here is an example /etc/nsswitch.conf file that enables <b>nss-mymachines</b> correctly:</p>
 <pre>passwd:         files systemd
group:          files [SUCCESS=merge] systemd
shadow:         files systemd
gshadow:        files systemd
hosts:          <b>mymachines</b> resolve [!UNAVAIL=return] files myhostname dns
networks:       files
protocols:      db files
services:       db files
ethers:         db files
rpc:            db files
netgroup:       nis</pre> <h2>EXAMPLE: MAPPINGS PROVIDED BY NSS-MYMACHINES</h2>
<p>The container &quot;rawhide&quot; is spawned using <b><a href="/docs/linux/man/1-systemd-nspawn/">systemd-nspawn</a></b>(1):</p>
 <pre># systemd-nspawn -M rawhide --boot --network-veth --private-users=pick
Spawning container rawhide on /var/lib/machines/rawhide.
Selected user namespace base 20119552 and range 65536.
...
$ machinectl --max-addresses=3
MACHINE CLASS     SERVICE        OS     VERSION ADDRESSES
rawhide container systemd-nspawn fedora 30      169.254.40.164 fe80::94aa:3aff:fe7b:d4b9
$ ping -c1 rawhide
PING rawhide(fe80::94aa:3aff:fe7b:d4b9%ve-rawhide (fe80::94aa:3aff:fe7b:d4b9%ve-rawhide)) 56 data bytes
64 bytes from fe80::94aa:3aff:fe7b:d4b9%ve-rawhide (fe80::94aa:3aff:fe7b:d4b9%ve-rawhide): icmp_seq=1 ttl=64 time=0.045 ms
...
$ ping -c1 -4 rawhide
PING rawhide (169.254.40.164) 56(84) bytes of data.
64 bytes from 169.254.40.164 (169.254.40.164): icmp_seq=1 ttl=64 time=0.064 ms
...
# machinectl shell rawhide /sbin/ip a
Connected to machine rawhide. Press ^] three times within 1s to exit session.
1: lo: &lt;LOOPBACK,UP,LOWER_UP&gt; mtu 65536 qdisc noqueue state UNKNOWN group default qlen 1000
    ...
2: host0@if21: &lt;BROADCAST,MULTICAST,UP,LOWER_UP&gt; mtu 1500 qdisc noqueue state UP group default qlen 1000
    link/ether 96:aa:3a:7b:d4:b9 brd ff:ff:ff:ff:ff:ff link-netnsid 0
    inet 169.254.40.164/16 brd 169.254.255.255 scope link host0
       valid_lft forever preferred_lft forever
    inet6 fe80::94aa:3aff:fe7b:d4b9/64 scope link
       valid_lft forever preferred_lft forever
Connection to machine rawhide terminated.</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/8-systemd-machined-service/">systemd-machined.service</a></b>(8), <b><a href="/docs/linux/man/1-machinectl/">machinectl</a></b>(1), <b><a href="/docs/linux/man/8-nss-systemd/">nss-systemd</a></b>(8), <b>nss-resolve</b>(8), <b><a href="/docs/linux/man/8-nss-myhostname/">nss-myhostname</a></b>(8), <b><a href="/docs/linux/man/5-nsswitch-conf/">nsswitch.conf</a></b>(5), <b><a href="/docs/linux/man/1-getent/">getent</a></b>(1)</p>

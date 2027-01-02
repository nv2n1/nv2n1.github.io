---
title: "firehol-ipset(5)"
name: "firehol-ipset"
section: "5"
letter: "f"
url: "/docs/linux/man/5-firehol-ipset/"
description: "firehol-ipset – configure ipsets"
---

<p>firehol-ipset – configure ipsets</p> <h2>SYNOPSIS</h2>
<pre><code>ipset command name options</code></pre><h2>DESCRIPTION</h2>
<p>FireHOL has an ipset helper. It is a wrapper around the real ipset command and is handled internally within FireHOL in such a way so that the ipset collections defined in the configuration will be activated before activating the firewall.</p>
<p>FireHOL is also smart enough to restore the ipsets after a reboot, before it restores the firewall, so that everything will work as seamlessly as possible.</p>
<p>The ipset helper has the same syntax with the real ipset command. So in FireHOL you just add the ipset statements you need, and FireHOL will do the rest.</p>
<p>Keep in mind that each ipset collection is either IPv4 or IPv6. In FireHOL prefix ipset with either ipv4 or ipv6 and FireHOL will choose the right IP version (there is also ipset4 and ipset6).</p>
<p>Also, do not add -! to ipset statements given in firehol.conf. FireHOL will batch import all ipsets and this option is not needed.</p> <h2>FireHOL ipset extensions</h2>
<p>The features below are extensions of ipset that can only be used from within firehol.conf. They will not work on a terminal.</p>
<p>The FireHOL helper allows mass import of ipset collections from files. This is done with ipset addfile command.</p>
<p>The ipset addfile command will get a filename, remove all comments (anything after a # on the same line), trim any empty lines and spaces, and add all the remaining lines to ipset, as if each line of the file was run with ipset add COLLECTION_NAME IP_FROM_FILE [other options].</p>
<p>The syntax of the ipset addfile command is:</p>
<dl> 
 
<dd> <pre> ipset addfile *name* [ip|net] *filename* [*other ipset add options*]
    </pre> </dd>
</dl>
<p>name is the collection to add the IPs.</p>
<p>ip is optional and will select all the lines of the file that do not contain a /.</p>
<p>net is optional and will select all the lines of the file that contain a /.</p>
<p>filename is the filename to read. You can give absolute filenames and relative filenames (to /etc/firehol).</p>
<p>other ipset add options is whatever else ipset add supports, that you are willing to give for each line.</p>
<p>The ipset add command implemented in FireHOL also allows you to give multiple IPs separated by comma or enclosed in quotes and separated by space.</p> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre> ipv4 ipset create badguys hash:ip
 ipv4 ipset add badguys 1.2.3.4
 ipv4 ipset addfile badguys file-with-the-bad-guys-ips.txt
 ...
 ipv4 blacklist full ipset:badguys
 # example with multiple IPs
 ipv4 ipset create badguys hash:ip
 ipv4 ipset add badguys 1.2.3.4,5.6.7.8,9.10.11.12 # &lt;&lt; comma separated
 ipv4 ipset add badguys &quot;11.22.33.44 55.66.77.88&quot;  # &lt;&lt; space separated in quotes
    </pre> </dd>
</dl>
<p>ipsets with IP Lists for abuse, malware, attacks, proxies, anonymizers, etc can be downloaded with the contrib/update-ipsets.sh script. Information about the supported ipsets can be found at <a href="http://iplists.firehol.org/">FireHOL IP Lists</a></p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd><a href="/docs/linux/man/1-firehol/">firehol</a>(1) - FireHOL program</dd> 
<dt>•</dt> 
<dd>firehol.conf(5) - FireHOL configuration</dd> 
<dt>•</dt> 
<dd>firehol-interface(5) - interface definition</dd> 
<dt>•</dt> 
<dd>firehol-router(5) - router definition</dd> 
<dt>•</dt> 
<dd>firehol-params(5) - optional rule parameters</dd> 
<dt>•</dt> 
<dd>firehol-masquerade(5) - masquerade helper</dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/">FireHOL Website</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/firehol-manual.pdf">FireHOL Online PDF Manual</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/documentation/">FireHOL Online Documentation</a></dd> 
<dt>•</dt> 
<dd><a href="http://iplists.firehol.org/">FireHOL IP Lists</a></dd> 
<dt>•</dt> 
<dd><a href="http://www.netfilter.org/documentation/HOWTO/NAT-HOWTO-6.html">NAT HOWTO</a></dd> 
<dt>•</dt> 
<dd>http://upload.wikimedia.org/wikipedia/commons/3/37/Netfilter-packet-flow.svg netfilter flow diagram</dd>
</dl> <h2>AUTHORS</h2>
<p>FireHOL Team.</p>

---
title: "firehol-ipuntrap6(5)"
name: "firehol-ipuntrap6"
section: "5"
letter: "f"
url: "/docs/linux/man/5-firehol-ipuntrap6/"
description: "firehol-iptrap – dynamically put IP addresses in an ipset"
---

<p>firehol-iptrap – dynamically put IP addresses in an ipset</p> <h2>SYNOPSIS</h2>
<p>{ iptrap | iptrap4 | iptrap6 } ipset type seconds [ timeout | counters ] [ method method ] [rule-params] [ except [rule-params] ]...</p><p>{ ipuntrap | ipuntrap4 | ipuntrap6 } ipset type [ timeout | counters ] [ method method ] [rule-params] [ except [rule-params] ]...</p><h2>DESCRIPTION</h2>
<p>iptrap adds the IP addresses of the matching packets to ipset.</p>
<p>ipuntrap deletes the IP addresses of the matching packets from ipset.</p>
<p>Both helpers do not affect the flow of traffic. They do not ACCEPT, REJECT, DROP packets or affect the firewall in any way.</p>
<p>ipset is the name of the ipset to use.</p>
<p>type selects which of the IP addresses of the matching packets will be used (added or removed from the ipset). type can be src, dst, src,dst, dst,src, etc. If type is a pair, then the ipset must be an ipset of pairs too.</p>
<p>seconds is required by iptrap and gives the duration in seconds of the lifetime of each IP address that is added to ipset. Every matching packet will refresh this duration for the IP address in the ipset. The Linux kernel will automatically remove the IP from the ipset when this time expires. The user may monitor the remaining time for each IP, by running ipset list NAME (where NAME is the ipset parameter given in the iptrap command).</p>
<p>The seconds value default will not set any seconds. The ipset default will be used.</p>
<p>A seconds of 0 (zero), writes to the ipset permanently (this is a feature of the ipset command, not the ipset FireHOL helper).</p>
<p>The keywords timeout and counters are mutually exclusive. timeout is the default and means that each IP address every time is matched its timeout will be refreshed, while counters means that its packets and bytes counters will be refreshed. Unfortunately the kernel either re-add the IP in the ipset with the new timeout - but its counters will be lost, or just the counters will be updated, but the timeout will not be refreshed.</p>
<p>method is defines the storage method of the underlying ipset. It accepts all the types the ipset commands accepts.</p>
<p>method and type should match. For example if method is hash:ip then method should be either src or dst. If method is hash:ip,ip then method should be either src,dst or dst,src. If method is hash:ip,port,ip method should be src,src,dst or src,dst,dst or dst,src,src or dst,dst,src. For more information check the manual page of the ipset command.</p>
<p>The <i>rule-params</i> define a set of rule parameters to restrict the traffic that is matched to this helper. See firehol-params(5) for more details.</p>
<p>except <i>rule-params</i> are used to exclude traffic, i.e. traffic that normally is matched by the first set of <i>rule-params</i>, will be excluded if matched by the second.</p>
<p>iptrap and ipuntrap are hooked on PREROUTING so it is only useful for incoming traffic.</p>
<p>iptrap and ipuntrap cannot setup both IPv4 and IPv6 traps with one call. The reason is that the ipset can either be IPv4 or IPv6.</p>
<p>Both helpers will create the ipset specified, if that ipset is not already created by other statements. When the ipset is created by the iptrap helper, the ipset will not be reset (emptied) when the firewall is restarted.</p>
<p>The ipset options used when these helpers create ipsets can be controlled with the variable IPTRAP_DEFAULT_IPSET_OPTIONS.</p> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre> # Example: mini-IDS
 # add to the ipset `trap` for an hour (3600 seconds) all IPs from all packets
 # coming from eth0 and going to tcp/3306 (mysql).
 iptrap4 src trap 3600 inface eth0 proto tcp dport 3306 log &quot;TRAPPED HTTP&quot;
 # block them
 blacklist4 full inface eth0 log &quot;BLOCKED&quot; src ipset:trap except src ipset:whitelist
 # Example: ipuntrap
 ipuntrap4 src trap inface eth0 src ipset:trap proto tcp dport 80 log &quot;UNTRAPPED HTTP&quot;
 # Example: a knock
 # The user will be able to knock at tcp/12345
 iptrap4 src knock1 30 inface eth0 proto tcp dport 12345 log &quot;KNOCK STEP 1&quot;
 # in 30 seconds knock at tcp/23456
 iptrap4 src knock2 60 inface eth0 proto tcp dport 23456 src ipset:knock1 log &quot;KNOCK STEP 2&quot;
 # in 60 seconds knock at tcp/34566
 iptrap4 src knock3 90 inface eth0 proto tcp dport 34567 src ipset:knock2 log &quot;KNOCK STEP 3&quot;
 #
 # and in 90 seconds ssh
 interface ...
     server ssh accept src ipset:knock3
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd><a href="/docs/linux/man/1-firehol/">firehol</a>(1) - FireHOL program</dd> 
<dt>•</dt> 
<dd>firehol.conf(5) - FireHOL configuration</dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/">FireHOL Website</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/firehol-manual.pdf">FireHOL Online PDF Manual</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/documentation/">FireHOL Online Documentation</a></dd>
</dl> <h2>AUTHORS</h2>
<p>FireHOL Team.</p>

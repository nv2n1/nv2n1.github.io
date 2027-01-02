---
title: "ssmpingd(1)"
name: "ssmpingd"
section: "1"
letter: "s"
url: "/docs/linux/man/1-ssmpingd/"
description: "ssmping – check if you can receive IPv4/IPv6 multicast data from an internet host"
---

<p>ssmping – check if you can receive IPv4/IPv6 multicast data from an internet host</p> <h2>SYNOPSIS</h2>
<p>ssmping [ -46v ] [ -I interface ] [ -c count ] [ -s size ] host</p><p>ssmpingd</p><h2>DESCRIPTION</h2>
<p><b>ssmping</b> and <b>ssmpingd</b> are network level multicast management tools that can be used to check whether one can receive multicast packets via SSM from a host. The host target given to <b>ssmping</b> must run the <b>ssmpingd</b> daemon, which listens on UDP port <b>4321</b> for IPv4 and IPv6 unicast requests. When it receives one, it responds to a well known SSM multicast group which <b>ssmping</b> just have joined. Depending on whether the request was made with IPv4 or IPv6, the group is <b>232.43.211.234</b> or <b>ff3e::4321:1234</b> respectively.</p> <h2>OPTIONS</h2>
<p>For <b>ssmpingd</b> there are no options. For <b>ssmping</b> the options are as follows.</p>
<dl> 
<dt><b>-4</b></dt> 
<dd>Force IPv4</dd> 
<dt><b>-6</b></dt> 
<dd>Force IPv6</dd> 
<dt><b>-v</b></dt> 
<dd>Print client and server version information.</dd> 
<dt><b>-I</b> <i>interface</i></dt> 
<dd>Interface to join on</dd> 
<dt><b>-c</b> <i>count</i></dt> 
<dd>Stop after sending (and receiving) <i>count</i> requests (and replies)</dd> 
<dt><b>-s</b> <i>size</i></dt> 
<dd>Request replies to have a size of <i>size</i> bytes</dd>
</dl> <h2>SEE ALSO</h2>
<p>asmping(1) a tool for checking whether can receive ASM.</p>
<dl> 
<dt>dbeacon(1) a distributed beacon multicast implementation.</dt> 

</dl> <h2>BUGS</h2>
<p>Please report them to Stig Venaas &lt;venaas@uninett.no&gt;, the author of this tool.</p> <h2>HISTORY</h2>
<p><b>ssmping</b> and <b>ssmpingd</b> were developed by Stig Venaas during the early days of the m6bone, the IPv6 multicast backbone.</p>

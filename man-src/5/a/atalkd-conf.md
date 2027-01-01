---
title: "atalkd.conf(5)"
name: "atalkd-conf"
section: "5"
letter: "a"
url: "/docs/linux/man/5-atalkd-conf/"
description: "atalkd.conf – Configuration file used by atalkd to configure the interfaces used by AppleTalk"
---

<p>atalkd.conf – Configuration file used by atalkd to configure the interfaces used by AppleTalk</p> <h2>Description</h2>
<p><b>atalkd.conf</b> is the configuration file used by atalkd to configure the Appletalk interfaces and their behavior</p>
<p>Any line not prefixed with <i>#</i> is interpreted. Each interface has be configured on an uninterrupted line, with no support for split lines. The configuration line format is:</p>
<dl> 
 
<dd> <pre>interface [ -seed ] [ -phase &lt;number&gt; ] [ -net &lt;net-range&gt; ] [ -addr &lt;address&gt; ] [ -zone &lt;zonename&gt; ] ...
</pre> </dd>
</dl>
<p>The simplest case is to have either no atalkd.conf, or to have one that has no active lines. In this case, atalkd will auto-discover the local interfaces on the machine and write to the atalkd.conf file, creating it if one does not exist.</p>
<p>The interface is the network interface that this to work over, such as <i>eth0</i> for Linux, or <i>le0</i> for Solaris.</p>
<p>Note that all fields except the interface are optional. The loopback interface is configured automatically. If <b>-seed</b> is specified, all other fields must be present. Also, <b>atalkd</b> will exit during startup if a router disagrees with its seed information. If <b>-seed</b> is not given, all other information may be overridden during auto-configuration. If no <b>-phase</b> option is given, the default phase as given on the command line is used (the default is 2). If <b>-addr</b> is given and <b>-net</b> is not, a net-range of one is assumed.</p>
<p>The first -zone directive for each interface is the “default” zone. Under Phase 1, there is only one zone. Under Phase 2, all routers on the network are configured with the default zone and must agree. <b>atalkd</b> maps “*” to the default zone of the first interface. Note: The default zone for a machine is determined by the configuration of the local routers; to appear in a non-default zone, each service, e.g. <b>afpd</b>, must individually specify the desired zone. See also <b><a href="/docs/linux/man/3-nbp_name/">nbp_name</a></b>(3).</p>
<p>The possible options and their meanings are:</p>
<p><b>-addr</b> net.node</p> <p>Allows specification of the net and node numbers for this interface, specified in AppleTalk numbering format (example: <b>-addr 66.6</b>).</p> <p><b>-dontroute</b></p> <p>Disables AppleTalk routing. It is the inverse of <b>-router</b>.</p> <p><b>-net</b> first[-last]</p> <p>Allows the available net to be set, optionally as a range.</p> <p><b>-phase</b> ( 1 | 2 )</p> <p>Specifies the AppleTalk phase that this interface is to use (either Phase 1 or Phase 2).</p> <p><b>-router</b></p> <p>Seed an AppleTalk router on a single interface. The inverse option is <b>-dontroute</b>. Akin to <b>-seed</b>, but allows single interface routing.</p> <p><b>-seed</b></p> <p>Seed an AppleTalk router. This requires two or more interfaces to be configured. If you have a single network interface, use <b>-router</b> instead. It also causes all missing arguments to be automatically configured from the network.</p> <p><b>-zone</b> zonename</p> <p>Specifies a specific zone that this interface should appear on (example: <b>-zone “Parking Lot”</b>). Please note that zones with spaces and other special characters should be enclosed in quotation marks.</p> <h2>Examples</h2>
<p>Single interface on Solaris with auto-detected parameters.</p>
<dl> 
 
<dd> <pre>  le0
</pre> </dd>
</dl>
<p>The same on Linux.</p>
<dl> 
 
<dd> <pre>  eth0
</pre> </dd>
</dl>
<p>Below is an example configuration file from a Sun 4/40. The machine has two interfaces, “le0” and “le1”. The “le0” interface is configured automatically from other routers on the network. The machine is the only router for the “le1” interface.</p>
<dl> 
 
<dd> <pre>  le0
  le1 -seed -net 9461-9471 -zone netatalk -zone Argus
</pre> </dd>
</dl> <h2>See Also</h2>
<p><a href="/docs/linux/man/8-atalkd/">atalkd</a>(8)</p> <h2>Author</h2>
<p>Contributors to the Netatalk Project (https://netatalk.io/contributors)</p>

---
title: "detect.conf(5)"
name: "detect-conf"
section: "5"
letter: "d"
url: "/docs/linux/man/5-detect-conf/"
description: "detect.conf – provides the configuration for detection of locations for whereami."
---

<p>detect.conf – provides the configuration for detection of locations for <b>whereami</b>.</p>
 <h2>DESCRIPTION</h2> <h3>Syntax</h3>
<p>The <b>detect.conf</b> file specifies the tests that allow <b>whereami</b> to figure out where it is. The environment of such tests can be manipulated using the 'set' command. Tests can be performed conditionally upon the results of other tests using &quot;if ... fi&quot; constructs.</p>
<p>Comments are lines starting with the `#' character. Leading whitespace is ignored on all lines, including comment lines.</p> <h3>Internal Commands</h3>
<p>The syntax of this file is fairly straightforward. Tests are specified thus:</p>
<dl> 
<dt><b>testname </b><i>parameter</i> <i>locations</i><i></i></dt> 
<dd>The command <b>testname</b> is run with the single <i>parameter</i> (which may be split internally). If the return value is 0, the test is considered `successful' and the <i>locations</i> are considered `discovered'.  </dd> 
 
<dd><i>locations</i> is a list of comma separated identifiers, each one matching the regexp ``<i>[[:alnum:]._-]+</i>''.</dd> 
 
<dd>On success, processing will skip all non-`always' statements up to the next `if' or `fi' keyword, whichever is earlier.</dd> 
<dt><b>if </b><i>location</i> <i>statements ...</i> [elif <i>location</i> <i>statements ...</i>]... [else <i>statements ...</i>] fi<i></i></dt> 
<dd>If the <i>location</i> is in the list of locations discovered so far, then the statements in the `if' branch will be processed. Otherwise, if present, the statements in either the `elif' or the `else' (as appropriate) branch will be processed.</dd> 
 
<dd>Note that nesting of `if' blocks is not supported at this time.</dd> 
<dt><b>always testname </b><i>parameter</i> <i>locations</i><i></i></dt> 
<dd>A test preceded by the word `always' is not skipped unless it is within the inactive branch of an `if' clause.</dd> 
<dt><b>set </b><i>variable</i> <i>value</i><i></i></dt> 
<dd>The environment <i>variable</i> is defined as <i>value</i> for all subsequent test scripts and in the shell script eventually constructed by <b>whereami</b>.</dd> 
<dt><b>at </b><i>locations</i><i></i></dt> 
<dd>The <i>locations</i> will be added to the &quot;discovered&quot; list.</dd> 
<dt><b>notat </b><i>locations</i><i></i></dt> 
<dd>The <i>locations</i> will be removed from the &quot;discovered&quot; list.</dd> 
<dt><b>echo </b><i></i></dt> 
<dd>The <i>&quot;quoted text string&quot;</i> will be displayed to the user on stdout.</dd>
</dl>
<p>The <i>parameter</i> and <i>locations</i> may be lists, with a comma (&quot;,&quot;) used to separate multiple values.</p> <h3>Tests</h3>
<p>Any program may be used as a test so long as it accepts a single parameter and returns zero on success and non-zero on failure.</p>
<p>If a parameter of the test script must contain a space, it parameter will need to be quoted.</p>
<p>A number of tests are included in the whereami package.</p>
<dl> 
<dt>testdhcp <i>[interface,]pattern</i></dt> 
<dd>Tests for the assignment by DHCP of an IP address matching the specified address <i>pattern</i>. If not specified, the <i>interface</i> defaults to `eth0'.</dd> 
 
<dd>Note that the first execution of this test during a particular run of <b>whereami</b> induces a DHCP request on the specified interface.</dd> 
<dt>testmii <i>interface</i></dt> 
<dd>Checks for the presence of a link on <i>interface</i> using the <b>mii-tool</b> utility. If a link is not found then the interface will be 'down'ed to limit side-effects on other detection later.</dd> 
<dt>testpppoe <i>interface</i></dt> 
<dd>Tries to start a PPPoE connection on the specified interface. Success is returned if the connection starts.</dd> 
<dt>testarp <i>interface</i>,<i>mac_address</i>,<i>ip_address</i></dt> 
<dd>Performs an <b>arping</b> (Debian package: iputils-arping) to look for the specified <i>mac_address</i> and <i>ip_address</i> combination on the network connected to <i>interface</i>.</dd> 
<dt>testping [<i>interface</i>,]<i>ip_to_ping</i>,<i>ip_to_use</i></dt> 
<dd>Uses the <b>fping</b> program to perform a fast ping to look for the presence of a particular host on the local network.</dd> 
<dt>testpci <i>pattern</i></dt> 
<dd>Searches for the <i>pattern</i> in the output of <b>lspci -v</b>.</dd> 
 
<dd>This enables checking for specific hardware, such as a particular type of docking station.</dd> 
<dt>testmodule <i>pattern</i></dt> 
<dd>Searches for the <i>pattern</i> in the output of <b>lsmod</b>.</dd> 
 
<dd>This is useful for checking for the presence of a particular PCMCIA card, or possibly a particular kernel configuration.</dd> 
<dt>testap [<i>interface</i>,]scan</dt> 
 
<dt>testap <i>pattern</i>[,<i>WEP Key</i>]</dt> 
 
<dt>testap [<i>interface</i>,]<i>pattern</i>,<i>WEP Key</i></dt> 
<dd>The <i>pattern</i> is a regexp (egrep regexp) used to match AP essids: when this regexp matches a detected essid the test is considered successful.</dd> 
 
<dd>This check does not require encryption to be set up to work, although it may not find stealthier equipment - use testssid in that case.</dd> 
 
<dd>The 'scan' option will cause a new scan, and the first call should have this option set. Subsequent calls will use the results of that first scan, reducing the overhead for those busy people who connect to many WLANs!</dd> 
 
<dd>If a WEP key is supplied, and a pattern match is found, the key will be assigned to that interface so that subsequent tests should work correctly.</dd> 
 
<dd>When using the <i>WEP key</i> you may in some cases desire to pass additional parameters to iwconfig. These parameters may be passed preceding the WEP key and separated with an underscore. For example &quot;restricted_0123-4567-89&quot; will force the card to be configured to insist on 'restricted' mode at the same time as the key was set.</dd> 
<dt>testappassive [<i>interface</i>,]scan</dt> 
 
<dt>testappassive <i>pattern</i></dt> 
 
<dt>testap [<i>interface</i>,]<i>pattern</i></dt> 
<dd>Checks whether the specified AP is present, passively. This check does not alter the essid on the interface, or set the WEP key like the testap test. It just uses iwlist <i>interface</i> scan. This is useful where you have another external script that sets up all the wifi settings, and running whereami a second time destroys the running wifi connection, as can happen on boot where networking is initialised before whereami starting in run level 2.</dd> 
 
<dd>The 'scan' option will cause a new scan, and the first call should have this option set. Subsequent calls will use the results of that first scan, reducing the overhead for those busy people who connect to many WLANs!</dd> 
<dt>testprocsys <i>proc-or-sys-path</i>,<i>egrep-pattern</i></dt> 
<dd>Checks the specified /sys or /proc file to see if it contains the given egrep expression. Non-existent file results in failure, as well as a failed match. Useful for those interfaces that require to hotplug to be configured so that firmware can be loaded. On machine shutdown, hotplug can be disabled before networking interfaces, and this enables whereami to function correctly in those circumstances.</dd> 
<dt>testssid <i>ssid</i>[,<i>key</i>]</dt> 
<dd>Checks whether the wireless interface is in range of the specified <i>ssid</i>, using the key if supplied. The key should be formatted as for iwconfig. What works for me looks like da18babe100ea4beadb74324bc (&quot;128&quot; bits) or fe3d1b3ed7 (40 bits).</dd> 
 
<dd>This script will also respond to a TIMEOUT variable which is set before it is called, but waiting for $TIMEOUT seconds for the network to settle (default 2).</dd> 
 
<dd>This is useful for checking which wireless LAN is in range.</dd> 
<dt>testreceived [<i>interface</i>]</dt> 
<dd>Checks whether the <i>interface</i> in question has received any bytes.</dd> 
 
<dd>This is useful for checking which network interface is actually connected to a network.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following examples show simple setups, firstly for a wired only configuration, and secondly for a mixed wireless and wired setup.</p>

<p><b>A Simple Wired DHCP Configuration</b></p>

<pre># Simple wired DHCP with two networks 
default undocked 
testmii eth0 lan 
if lan 
set INTERFACE eth0 
testdhcp    restart    dhcp 
fi 
if dhcp 
testdhcp    '192.168.1.1'    home 
testdhcp    '152.81.*.*'    univ 
fi 
 </pre>
<p><b>A Wired and Wireless Configuration</b></p>

<pre># Configuration including both wired and wireless networks 
default undocked 
testmii eth0 lan 
 
# We prefer a wired network, but if we aren't wired 
# we will look for a WLAN. 
if lan 
set INTERFACE eth0 
testdhcp    restart    dhcp 
else 
set INTERFACE wlan0 
testap scan wlan 
fi 
 
# Try WLANs until it we find one that works 
if wlan 
testap  homessid,dead-beef-dead-beef-dead-beef-be wlhome_enc 
testap  homessid wlhome_open 
fi 
 
# If we are at a WLAN we should have the AP setup now 
if wlan 
# WLAN almost always will be DHCP 
testdhcp    restart    dhcp 
fi 
 
# Now identify the actual network 
if dhcp 
testdhcp    '192.168.1.1'    home 
testdhcp    '192.168.1.2'    wlhomeip 
testdhcp    '152.81.*.*'    work 
fi 
 </pre> <h2>SEE ALSO</h2>
<p><b>whereami</b>(8), <b>whereami.conf</b>(5)</p>
<p>Further documentation is available in the /usr/share/doc/whereami directory.</p> <h2>FILES</h2>
<dl> 
<dt><b>/etc/whereami/detect.conf</b></dt> 
<dd>The file we are talking about in this here manpage.</dd> 
<dt><b>/etc/whereami/whereami.conf</b></dt> 
<dd>Defines the actions performed as a result of entering, leaving, or remaining at a particular location.</dd>
</dl> <h2>LIMITATIONS</h2>
<p>The `if' syntax does not support nesting.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Andrew McMillan &lt;awm@debian.org&gt; for the <b>Debian GNU/Linux</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GPL version 2.</p>

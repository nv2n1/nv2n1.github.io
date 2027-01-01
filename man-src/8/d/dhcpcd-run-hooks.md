---
title: "dhcpcd-run-hooks(8)"
name: "dhcpcd-run-hooks"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dhcpcd-run-hooks/"
description: "dhcpcd-run-hooks – DHCP client configuration script"
---

<p><code>dhcpcd-run-hooks</code> – DHCP client configuration script</p> <h2>DESCRIPTION</h2>
<p><code>dhcpcd-run-hooks</code> is used by dhcpcd(8) to run any system and user defined hook scripts. System hook scripts are found in /usr/libexec/dhcpcd-hooks and the user defined hooks are /etc/dhcpcd.enter-hook. and /etc/dhcpcd.exit-hook. The default install supplies hook scripts for configuring /etc/resolv.conf and the hostname. Your distribution may have included other hook scripts to say configure ntp or ypbind. A test hook is also supplied that simply echos the dhcp variables to the console from DISCOVER message.</p>
<p>The hooks scripts are loaded into the current shell rather than executed in their own process. This allows each hook script, such as /etc/dhcpcd.enter-hook to customise environment variables or provide alternative functions to hooks further down the chain. As such, using the shell builtins <code>exit</code>, <code>exec</code> or similar will cause <code>dhcpcd-run-hooks</code> to exit at that point.</p>
<p>Each time <code>dhcpcd-run-hooks</code> is invoked, <code>$interface</code> is set to the interface that <code>dhcpcd</code> is run on and <code>$reason</code> is set to the reason why <code>dhcpcd-run-hooks</code> was invoked. DHCP information to be configured is held in variables starting with the word new_ and old DHCP information to be removed is held in variables starting with the word old_. <code>dhcpcd</code> can display the full list of variables it knows about by using the <code>-V</code>, <code>--variables</code> argument.</p>
<p>Here's a list of reasons why <code>dhcpcd-run-hooks</code> could be invoked:</p>
<dl> 
<dt><code>PREINIT</code></dt> 
<dd>dhcpcd is starting up and any pre-initialisation required should be performed now.</dd> 
<dt><code>CARRIER</code></dt> 
<dd>dhcpcd has detected the carrier is up. This is generally just a notification and no action need be taken.</dd> 
<dt><code>NOCARRIER</code></dt> 
<dd>dhcpcd lost the carrier. The cable may have been unplugged or association to the wireless point lost.</dd> 
<dt><code>NOCARRIER_ROAMING</code></dt> 
<dd>dhcpcd lost the carrier but the interface configuration is persisted. The OS has to support wireless roaming or IP Persistence for this to happen.</dd> 
<dt><code>INFORM</code> | <code>INFORM6</code></dt> 
<dd>dhcpcd informed a DHCP server about its address and obtained other configuration details.</dd> 
<dt><code>BOUND</code> | <code>BOUND6</code></dt> 
<dd>dhcpcd obtained a new lease from a DHCP server.</dd> 
<dt><code>RENEW</code> | <code>RENEW6</code></dt> 
<dd>dhcpcd renewed its lease.</dd> 
<dt><code>REBIND</code> | <code>REBIND6</code></dt> 
<dd>dhcpcd has rebound to a new DHCP server.</dd> 
<dt><code>REBOOT</code> | <code>REBOOT6</code></dt> 
<dd>dhcpcd successfully requested a lease from a DHCP server.</dd> 
<dt><code>RELEASE</code> | <code>RELEASE6</code></dt> 
<dd>dhcpcd has released the lease.</dd> 
<dt><code>DELEGATED6</code></dt> 
<dd>dhcpcd assigned a delegated prefix to the interface.</dd> 
<dt><code>IPV4LL</code></dt> 
<dd>dhcpcd obtained an IPV4LL address, or one was removed.</dd> 
<dt><code>STATIC</code></dt> 
<dd>dhcpcd has been configured with a static configuration which has not been obtained from a DHCP server.</dd> 
<dt><code>3RDPARTY</code></dt> 
<dd>dhcpcd is monitoring the interface for a 3rd party to give it an IP address.</dd> 
<dt><code>TIMEOUT</code> | <code>TIMEOUT6</code></dt> 
<dd>dhcpcd failed to contact any DHCP servers but was able to use an old lease.</dd> 
<dt><code>EXPIRE</code> | <code>EXPIRE6</code></dt> 
<dd>dhcpcd's lease or state expired and it failed to obtain a new one.</dd> 
<dt><code>NAK</code></dt> 
<dd>dhcpcd received a NAK from the DHCP server. This should be treated as EXPIRE.</dd> 
<dt><code>RECONFIGURE</code></dt> 
<dd>dhcpcd has been instructed to reconfigure an interface.</dd> 
<dt><code>ROUTERADVERT</code></dt> 
<dd>dhcpcd has received an IPv6 Router Advertisement, or one has expired.</dd> 
<dt><code>STOP</code> | <code>STOP6</code></dt> 
<dd>dhcpcd stopped running on the interface.</dd> 
<dt><code>STOPPED</code></dt> 
<dd>dhcpcd has stopped entirely.</dd> 
<dt><code>DEPARTED</code></dt> 
<dd>The interface has been removed.</dd> 
<dt><code>FAIL</code></dt> 
<dd>dhcpcd failed to operate on the interface. This normally happens when dhcpcd does not support the raw interface, which means it cannot work as a DHCP or ZeroConf client. Static configuration and DHCP INFORM is still allowed.</dd> 
<dt><code>TEST</code></dt> 
<dd>dhcpcd received an OFFER from a DHCP server but will not configure the interface. This is primarily used to test the variables are filled correctly for the script to process them.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p><code>dhcpcd</code> will clear the environment variables aside from <code>$PATH</code>. The following variables will then be set, along with any protocol supplied ones.</p>
<dl> 
<dt><code>$interface</code></dt> 
<dd>the name of the interface.</dd> 
<dt><code>$protocol</code></dt> 
<dd>the protocol that triggered the event.</dd> 
<dt><code>$reason</code></dt> 
<dd>as described above.</dd> 
<dt><code>$pid</code></dt> 
<dd>the pid of <code>dhcpcd</code>.</dd> 
<dt><code>$ifcarrier</code></dt> 
<dd>the link status of <code>$interface</code>: <code>unknown</code>, <code>up</code> or <code>down</code>.</dd> 
<dt><code>$ifmetric</code></dt> 
<dd><code>$interface</code> preference, lower is better.</dd> 
<dt><code>$ifwireless</code></dt> 
<dd><code>1 if</code> <code>$interface</code> is wireless, otherwise <code>0</code>.</dd> 
<dt><code>$ifflags</code></dt> 
<dd><code>$interface</code> flags.</dd> 
<dt><code>$ifmtu</code></dt> 
<dd><code>$interface</code> MTU.</dd> 
<dt><code>$ifssid</code></dt> 
<dd>the SSID the <code>interface</code> is connected to.</dd> 
<dt><code>$interface_order</code></dt> 
<dd>A list of interfaces, in order of preference.</dd> 
<dt><code>$if_configured</code></dt> 
<dd><code>true</code> if dhcpcd has configured the <code>interface</code> otherwise <code>false</code>.</dd> 
<dt><code>$if_up</code></dt> 
<dd><code>true</code> if the <code>interface</code> is up, otherwise <code>false</code>. This is more than IFF_UP and may not be equal.</dd> 
<dt><code>$if_down</code></dt> 
<dd><code>true</code> if the <code>interface</code> is down, otherwise <code>false</code>. This is more than IFF_UP and may not be equal.</dd> 
<dt><code>$af_waiting</code></dt> 
<dd>Address family waiting for, as defined in dhcpcd.conf(5).</dd> 
<dt><code>$profile</code></dt> 
<dd>the name of the profile selected from dhcpcd.conf(5).</dd> 
<dt><code>$new_delegated_dhcp6_prefix</code></dt> 
<dd>space-separated list of addresses assigned from delegated prefixes.</dd>
</dl> <h2>FILES</h2>
<p>When <code>dhcpcd-run-hooks</code> runs, it loads /etc/dhcpcd.enter-hook, any scripts found in /usr/libexec/dhcpcd-hooks in lexical order, then finally /etc/dhcpcd.exit-hook.</p> <h2>SEE ALSO</h2>
<p>dhcpcd(8)</p> <h2>AUTHORS</h2>
<p>Roy Marples &lt;<a href="mailto:roy@marples.name">roy@marples.name</a>&gt;</p> <h2>BUGS</h2>
<p>Please report them to <a href="https://roy.marples.name/projects/dhcpcd">https://roy.marples.name/projects/dhcpcd</a></p> <h2>SECURITY CONSIDERATIONS</h2>
<p><code>dhcpcd</code> will validate the content of each option against its encoding. For string, ascii, raw or binhex encoding it's up to the user to validate it for the intended purpose.</p>
<p>When used in a shell script, each variable must be quoted correctly.</p>

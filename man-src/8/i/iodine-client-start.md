---
title: "iodine-client-start(8)"
name: "iodine-client-start"
section: "8"
letter: "i"
url: "/docs/linux/man/8-iodine-client-start/"
description: "iodine-client-start – start an iodine IPv4-over-DNS tunnel"
---

<p>iodine-client-start – start an iodine IPv4-over-DNS tunnel</p> <h2>SYNOPSIS</h2>
<pre><code>iodine-client-start [option]</code></pre><h2>DESCRIPTION</h2>
<p>'iodine-client-start' starts an iodine IP-over-DNS tunnel.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help and exit</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print version info and exit</dd>
</dl>
<p>Invoking the program without options attempts to set up and configure an iodine IP-over-DNS tunnel using the configuration in the file <i>/etc/default/iodine-client</i> or by querying the user. It tries to figure out the right way to set things up by observing the network, and if all else fails by guessing.</p>
<p>QUICK CONFIGURATION</p>
<p>Put two lines in the file <i>/etc/default/iodine-client</i></p>
<dl> 
 
<dd>subdomain=your.tunnel.sub.domain</dd> 
 
<dd>passwd=password_for_that_tunnel</dd>
</dl>
<p>or invoke the script with those environment variables set:</p>
<dl> 
 
<dd>env subdomain=xxx passwd=xxx iodine-client-start</dd>
</dl>
<p>If these are not set, the script will query the user for them.</p>
<p>DETAILS</p>
<p>The configuration file consists of lines which are either comments starting with '#', or settings of the form VAR=&quot;val&quot;. Valid VARs are:</p>
<p>subdomain</p>
<dl> 
 
<dd>Sample value: your.tunnel.sub.domain (no default, must be set)</dd>
</dl>
<p>passwd</p>
<dl> 
 
<dd>Sample value: password_for_that_tunnel (no default, must be set)</dd>
</dl>
<p>testhost</p>
<dl> 
 
<dd>Hostname to ping when testing if network is working (default: slashdot.org)</dd>
</dl>
<p>bounce_localnet</p>
<dl> 
 
<dd>Take the local network down and then up again before starting tunnel (default: false)</dd>
</dl>
<p>test_ping_localnet</p>
<dl> 
 
<dd>Test if the local network is working by pinging the gateway (default: true)</dd>
</dl>
<p>test_ping_tunnel</p>
<dl> 
 
<dd>Test if the iodine tunnel is working after it has been set up by pinging the host at the other end (default: true)</dd>
</dl>
<p>test_ping_final</p>
<dl> 
 
<dd>Test if the tunnel is working after everything is ostensibly set up by trying to ping an external host (default: true)</dd>
</dl>
<p>default_router</p>
<dl> 
 
<dd>IP address of router on the local network---should be found automatically, set this if that fails and the program guesses wrong.</dd>
</dl>
<p>interface</p>
<dl> 
 
<dd>Interface to use (e.g., eth1, eth0, etc) for connection to DNS server used for the iodine tunnel---should be found automatically, set this if that fails and the program guesses wrong.</dd>
</dl>
<p>mtu</p>
<dl> 
 
<dd>Set if tunnel MTU needs to be manually changed (lowered). Should not be necessary anymore, as recent versions of iodine negotiate an appropriate MTU during tunnel setup. But if that negotiation does not happen, or if you are using an older version of iodine, the default tunnel MTU is 1024, and if the local DNS server restricts to 512 byte packets you might need to use an MTU of 220.</dd>
</dl>
<p>skip_raw_udp_mode</p>
<dl> 
 
<dd>Set &quot;-r&quot; option in iodine command line. With this option, iodine does not try to establish a direct UDP socket to the iodine server on port 53. (default: true).</dd>
</dl>
<p>continue_on_error</p>
<dl> 
 
<dd>Set if the script should continue even if a command fails. Use to test script when running as non-root. Defaults to false if running as root, true otherwise.</dd>
</dl>

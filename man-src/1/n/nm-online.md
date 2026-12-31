---

title: "nm-online(1)"
name: "nm-online"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nm-online/"
description: "nm-online – ask NetworkManager whether the network is connected"
---

<p>nm-online – ask NetworkManager whether the network is connected</p> <h2>SYNOPSIS</h2>
<pre><code>nm-online [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p><b>nm-online</b> is a utility to find out whether we are online. It is done by asking NetworkManager about its status. When run, <b>nm-online</b> waits until NetworkManager reports an active connection, or specified timeout expires. On exit, the returned status code should be checked (see the return codes below).</p>
<p>This tool is not very useful to call directly. It is however used by NetworkManager-wait-online.service with --wait-for-startup argument (see <b>NetworkManager-wait-online.service</b>(8)).</p>
<p>By default, connections have the ipv4.may-fail and ipv6.may-fail properties set to yes; this means that NetworkManager waits for one of the two address families to complete configuration before considering the connection activated. If you need a specific address family configured before network-online.target is reached, set the corresponding may-fail property to no.</p> <h2>OPTIONS</h2>
<p><b>-h</b> | <b>--help</b></p>
<p>Print help information.</p>
<p><b>-q</b> | <b>--quiet</b></p>
<p>Don't print anything.</p>
<p><b>-s</b> | <b>--wait-for-startup</b></p>
<p>Wait for NetworkManager startup to complete, rather than waiting for network connectivity specifically. Startup is considered complete once NetworkManager has activated (or attempted to activate) every auto-activate connection which is available given the current network state. This corresponds to the moment when NetworkManager logs &quot;startup complete&quot;. This mode is generally only useful at boot time. After startup has completed, <b>nm-online -s</b> will just return immediately, regardless of the current network state.</p><p>There are various ways to affect when startup complete is reached. For details see <b>NetworkManager-wait-online.service</b>(8).</p> <p><b>-t</b> | <b>--timeout</b> <i>seconds</i></p>
<p>Time to wait for a connection, in seconds. If the option is not provided, the environment variable NM_ONLINE_TIMEOUT is honored. The default timeout is 30 seconds.</p>
<p><b>-x</b> | <b>--exit</b></p>
<p>Exit immediately if NetworkManager is not running or connecting.</p> <h2>EXIT STATUS</h2>
<p><b>nm-online</b> exits with status 0 if it succeeds, a value greater than 0 is returned if an error occurs.</p>
<p><b>0</b></p>
<p>Success – already online or connection established within given timeout.</p>
<p><b>1</b></p>
<p>Offline or not online within given timeout.</p>
<p><b>2</b></p>
<p>Unknown or unspecified error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nmcli/">nmcli</a></b>(1), <b><a href="/docs/linux/man/8-networkmanager/">NetworkManager</a></b>(8), <b>NetworkManager-wait-online.service</b>(8).</p>

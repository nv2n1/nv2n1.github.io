---
title: "netload(1)"
name: "netload"
section: "1"
letter: "n"
url: "/docs/linux/man/1-netload/"
description: "netload – Network device load monitor"
---

<p>netload – Network device load monitor</p> <h2>SYNOPSIS</h2>
<pre><code>netload device [-t &lt;secs&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>netload displays the load on an interface without using the interface. netload simply accesses kernel statistics.</p>
<p>netload uses ncurses to display the information, and the use of a gauge to show the network load. It shows the absolute load, relative load, and other statistics, as well as the maximum load on the system so far.</p>
<p>Interface is the name of your NIC, ppp, etc.. as shown in ifconfig. Typical names are &quot;ppp0&quot; &quot;eth0&quot; or &quot;lo&quot; (the latter is for localhost).</p>
<p><b>CONFIGURATION</b></p>
<p>Netload file $HOME/.netloadrc allows you to add any number of network interfaces, modify the alarm settings and your email preferences.</p>
<p>The first time that netload is run it generates <b>$HOME/.netloadrc</b> , which should be changed to fit your preferences.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-t refresh-interval</b></dt> 
<dd>The -t flag reprensents the refresh rate of the application. The default is 1 second  </dd>
</dl> <h2>EXAMPLES</h2>
<p><b>netload eth0</b></p>
 <h2>FILES</h2>
<p>~/.netloadrc Per user configuration file</p>
 <h2>LICENSE</h2>
<p>You may redistribute copies of it under the terms of the GNU General Public License &lt;http://www.gnu.org/licenses/gpl.html&gt;</p>
 <h2>AUTHOR</h2>
<p>Luis Falcon (lfalcon@thymbra.com)</p>

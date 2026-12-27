---
title: "proxychains4(1)"
name: "proxychains4"
section: "1"
letter: "p"
url: "/docs/linux/man/1-proxychains4/"
description: "proxychains4 – redirect connections through proxy servers"
---

<p>proxychains4 – redirect connections through proxy servers</p>
 <h2>SYNOPSIS</h2>
<pre><code>proxychains4 --help
proxychains4 [ -f configfile.conf ] &lt;program&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This program forces any tcp connection made by any given tcp client to follow through proxy (or proxy chain). It is a kind of proxifier.</p>
<p>It acts like sockscap / premeo / eborder driver (intercepts TCP calls).</p>
<p>This version (v4) supports SOCKS4, SOCKS5 and HTTP CONNECT proxy servers. Auth-types: socks - &quot;user/pass&quot; , http - &quot;basic&quot;.</p>
 <h3>When to use it?</h3>
<dl> 
<dt>1)</dt> 
<dd>When the only way to get &quot;outside&quot; from your LAN is through proxy server.</dd> 
<dt>2)</dt> 
<dd>When you are behind restrictive firewall which filters outgoing connections to some ports.</dd> 
<dt>3)</dt> 
<dd>When you want to use two (or more) proxies in chain: <br/> like: your_host &lt;--&gt; proxy1 &lt;--&gt; proxy2 &lt;--&gt; target_host</dd> 
<dt>4)</dt> 
<dd>When you want to &quot;proxify&quot; some programs with no proxy support built-in (like telnet).</dd> 
<dt>5)</dt> 
<dd>When you don't want to pay for eBorder / premeo socks driver :)  </dd>
</dl> <h3>Some cool features:</h3>
<dl> 
<dt>•</dt> 
<dd>This program can mix different proxy types in the same chain. For instance:  </dd>
</dl>
<p>your_host &lt;--&gt;socks5 &lt;--&gt; http &lt;--&gt; socks4 &lt;--&gt; http &lt;--&gt; target_host</p>

<dl> 
<dt>•</dt> 
<dd>Different chaining options are supported. For instance:  </dd>
</dl> <ul> <li>take random proxy from the list</li> <li>chain proxies in exact order</li> <li>chain proxies in dynamic order (smart exclude dead proxies from chain)</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>You can use it with any TCP client application, even network scanners. Yes, yes - you can make portscan via proxy (or chained proxies) for example with Nmap scanner by fyodor (www.insecure.org/nmap). <p>proxychains nmap -sT -PO -p 80 -iR (find some webservers through proxy)</p>  </dd>
</dl>
<p>NOTE: to run suid/sgid programs(like ssh) through proxychains you have to be root</p> <h2>FILES</h2>
<p>proxychains looks for config file in following order:</p> <dl> 
<dt>file listed in environment variable <b>PROXYCHAINS_CONF_FILE</b> or provided as a <i>-f</i> argument to proxychains script or binary.</dt> 
 
<dt><i>./proxychains.conf</i></dt> 
 
<dt><i>$(HOME)/.proxychains/proxychains.conf</i></dt> 
 
<dt><i>/etc/proxychains.conf</i></dt> 
 
<dt><i>/etc/proxychains4.conf</i></dt> 

</dl> <p>More information is provided in <i>/etc/proxychains4.conf</i> file.</p>
 <h2>EXAMPLES</h2>
<dl> 
<dt>To run this program the standard way type:</dt> 
<dd> <pre>proxychains telnet targethost.com
    </pre> </dd>
</dl>
<p>In this example, it will run telnet through proxy(or chained proxies) specified by proxychains.conf.</p>
<dl> 
<dt>To run this program with custom configuration file:</dt> 
<dd> <pre>proxychains -f /etc/proxychains-other.conf telnet targethost2.com
    </pre> </dd>
</dl>
<p>In this example, it will use a different configuration file as specified to connect to targethost2.com host.</p> <h2>COPYING</h2>
<p>proxychains is distributed under the GNU General Public License. (GPL 2.0 or greater).</p> <h2>SEE ALSO</h2>
<p><b>https://github.com/rofl0r/proxychains-ng</b></p> <h2>AUTHORS</h2>
<p>The original author is:</p>
<p>Net Creature, Proxy Labs <br/> &lt;http://proxychains.sourceforge.net&gt;</p>
<p>This manual page was updated by <a href="mailto:073plan@gmail.com">Boyuan Yang</a> for the Debian Project (and may be used by others).</p>

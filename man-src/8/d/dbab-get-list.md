---
title: "dbab-get-list(8)"
name: "dbab-get-list"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dbab-get-list/"
description: "dbab – dnsmasq based ad blocking"
---

<p><b>dbab</b> - dnsmasq based ad blocking</p> <h2>NOTICE</h2>
<ul> <li>If you like <b>dbab</b>, check out its sister project <b>dbab-packer</b> <i>https://github.com/suntong/dbab-packer/</i>.</li> <li>It has been my default way of using <b>dbab</b> for quite a while now, thus I'm officially recommending it over the host-package-installing approach.</li> <li>I will update the Debian package for the last time and stop packaging it after 2021.</li>
</ul>
<dl> 
 

</dl> <h2>SYNOPSIS</h2>
<pre><code># start dbab-svr server
/etc/init.d/dbab start
# stop dbab-svr server
/etc/init.d/dbab stop
# get/update ad blocking list
/usr/sbin/dbab-get-list
# add your own to the ad blocking list
/usr/sbin/dbab-add-list</code></pre><h2>DESCRIPTION</h2>
<p><b>dbab</b> provides a total solution for SOHO service environment, smoothly integrates <b>DHCP</b>, <b>DNS</b>, local caching and Ad blocking into harmony operation. Ad blocking is done by <b>DNSmasq</b> and <b>dbab-svr</b> the pixel server, i.e., done at the DNS level -- all requests to ads-sites are blocked right there at DNS level. No more user space extensive pattern matching necessary at all. Work for your mobile devices as well. You don't need to install anything to your mobile devices to enjoy the ad-free and speed-up browsing.</p> <h2>ALTERNATIVES</h2>
<p>People may also use browsers' <b>adblock-plus</b> extension to block ads, but fewer think over how it works internally. Here is an overview of Adblock Plus from a thousand mile high [1] -- whenever the browser needs to load something, the extension kicks in and do a thorough pattern matching of all known ad urls using regular expressions, then hectically replace all found ad urls with something else. This is done on every page, every load, and every component of the web page, using JavaScript. Thus it is by nature slow and CPU intensive, at least inefficient. There are other alternatives to this, e.g., <b>privoxy</b>, but the concepts are the same.</p>
<p>[1] http://adblockplus.org/en/faq_internal</p> <h2>ADVANTAGES</h2>
<p>Comparing to other ad-blocking efforts, <b>dbab</b> will be super light. Only a few operations are enough to determine and stop the ads. No heavy-lifting (using CPU intensive URL pattern matching) necessary. Thus it will be super light and lightning fast.</p>
<p>The advantages of using <b>dbab</b> are:</p>
<ul> <li><b>Work at the DNS level</b>. Leave the web pages intact, without any pattern matching, string substitution, and/or html elements replacing.</li> <li><b>Work for your mobile devices as well</b>. Were you previously in the dilemma of choosing ads free or slow response for your mobile devices (iphone, ipad, etc)? Now you don't. You don't need to install any thing to your mobile devices for them to enjoy the ad-free browsing experience. Moreover, their browsing speed will increase dramatically on revisited pages/images.</li> <li><b>Serve instantly</b>. All ads will be replaced by a <b>1x1</b> pixel gif image served locally by the <b>dbab-svr</b> pixel server.</li> <li><b>Maintenance free</b>. You don't need to maintain the list of ad sites yourself. The block list can be downloaded from pgl.yoyo.org periodically. If you don't like some of the entries there, you can add-to or remove-from that list easily.</li>
</ul>
<dl> 
 

</dl> <h2>DBAB-SVR</h2>
<p>The <b>dbab-svr</b> is a super minimal web / pixel server, it has one purpose -- serving a <b>1x1</b> pixel transparent gif file. It can optionally provide the automatic WPAD service as well if so configured. By default it listens on <b>localhost</b>, configurable from the file <b>/etc/dbab/dbab.addr</b>.</p> <h2>DBAB-GET-LIST</h2>
<p>The <b>dbab-get-list</b> is used to get <b>dnsmasq</b> blocking list from pgl.yoyo.org to be used by <b>DNSmasq</b>. The result is stored as <b>/etc/dnsmasq.d/dbab-map.adblock.conf</b>.</p>
<p>You can run it once, or put it in a <b>cron</b> job so as to update the block list periodically. E.g., to update on a weekly basis:</p>
<dl> 
 
<dd> <pre>ln -s /usr/sbin/dbab-get-list /etc/cron.weekly/</pre> </dd> 
 

</dl>
<p>It is safe to do so, even if the machine might be offline when the <b>cron</b> job is triggered. The existing file will be intact if download failed.</p> <h2>DBAB-ADD-LIST</h2>
<p>You can use <b>dbab-add-list</b> to add your own entries to <b>dnsmasq</b> blocking list, if the list from pgl.yoyo.org is not sufficient for you. The result is stored as <b>/etc/dnsmasq.d/dbab-map.trashsites.conf</b>.</p> <h2>DBAB-CHK-LIST</h2>
<p>The <b>dbab-chk-list</b> can help you to check if your own list is already covered by pgl.yoyo.org.</p> <h2>DHCP-ADD-WPAD</h2>
<p>The <b>dhcp-add-wpad</b> will take the content in <b>/etc/dbab/dbab.addr</b> as the IPs (one per line) of the host of the <b>dhcp</b> server, the squid caching server, then enable the automatic WPAD service within the system, with the help of the <b>DNS</b> and <b>DHCP</b> server.</p>
<p>NB: Since dnsmasq will only serve one IPv4 and IPv6 address for a host-record, only the last entry of each type will be resolved.</p> <h2>FILES</h2>
<ul> <li><b>/etc/dbab/dbab.addr</b> <br/> The IP addresses that <b>dbab-svr</b> listens on. Defaults to <b>127.0.0.1</b> and <b>::1</b>.</li> <li><b>/etc/dbab/dbab.list-</b> <br/> The entries you want to filter out from the pgl.yoyo.org lists. List sites you still wish to visit there.</li> <li><b>/etc/dbab/dbab.list+</b> <br/> The entries you want to add to blocking list on top of the pgl.yoyo.org list, used by <b>dbab-add-list</b>.</li> <li><b>/etc/dnsmasq.d/dbab-map.adblock.conf</b> <br/> The file which <b>dbab-get-list</b> updates.</li> <li><b>/etc/dnsmasq.d/dbab-map.trashsites.conf</b> <br/> The file which <b>dbab-add-list</b> updates.</li> <li><b>/usr/share/doc/dbab/dbab.md</b> <br/> The more detailed introduction and installation guild.</li>
</ul>
<dl> 
 

</dl> <h2>AUTHOR(S)</h2>
<p>Copyright: 2013~2023 Tong SUN <br/>
</p>
<p>The credits go to</p>
<ul> <li>the original pixelserv, downloaded from <br/> http://proxytunnel.sourceforge.net/files/pixelserv.pl.txt <br/> Wrote by Piet Wintjens, with BSD (no advertising clause) license.</li> <li>and Tim Spriggs <i>https://github.com/imoverclocked</i> who single-handily almost rewrote the pixel server code while bringing the IPv6 support to it.</li>
</ul>
<dl> 
 

</dl>

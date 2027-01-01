---
title: "iptstate(8)"
name: "iptstate"
section: "8"
letter: "i"
url: "/docs/linux/man/8-iptstate/"
description: "iptstate – A top-like display of IP Tables state table entries"
---

<p><b>iptstate</b> - A top-like display of IP Tables state table entries</p>
 <h2>SYNOPSIS</h2>
<pre><code>iptstate [&lt;options&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>iptstate</b> displays information held in the IP Tables state table in real-time in a top-like format. Output can be sorted by any field, or any field reversed. Users can choose to have the output only print once and exit, rather than the top-like system. Refresh rate is configurable, IPs can be resolved to names, output can be formatted, the display can be filtered, and color coding are among some of the many features.</p>
 <h2>COMMAND-LINE OPTIONS</h2>
<dl> 
<dt><b>-c, --no-color</b></dt> 
<dd>Toggle color-code by protocol</dd> 
<dt><b>-C, --counters</b></dt> 
<dd>Toggle display of bytes/packets counters</dd> 
<dt><b>-d, --dst-filter <i>IP[/NETMASK]</i></b></dt> 
<dd>Only show states with a destination of <i>IP</i> and with optional <i>NETMASK</i>. <br/> Note, that this must be an IP, hostname matching is not yet supported.</dd> 
<dt><b>-D --dstpt-filter <i>port</i></b></dt> 
<dd>Only show states with a destination port of <i>port</i></dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show help message</dd> 
<dt><b>-i, --invert-filters</b></dt> 
<dd>Invert filters to display non-matching results</dd> 
<dt><b>-l, --lookup</b></dt> 
<dd>Show hostnames instead of IP addresses. Enabling this will also enable <b>-L</b> to prevent an ever-growing number of DNS requests.</dd> 
<dt><b>-m, --mark-truncated</b></dt> 
<dd>Mark truncated hostnames with a '+'</dd> 
<dt><b>-o, --no-dynamic</b></dt> 
<dd>Toggle dynamic formatting</dd> 
<dt><b>-L, --no-dns</b></dt> 
<dd>Skip outgoing DNS lookup states</dd> 
<dt><b>-f, --no-loopback</b></dt> 
<dd>Filter states on loopback</dd> 
<dt><b>-p, --no-scroll</b></dt> 
<dd>No scrolling (don't use a &quot;pad&quot;). See <b>SCROLLING AND PADS</b> for more information.</dd> 
<dt><b>-r, --reverse</b></dt> 
<dd>Reverse sort order</dd> 
<dt><b>-R, --rate <i>seconds</i></b></dt> 
<dd>Refresh rate, followed by rate in <i>seconds</i>. Note that this is for statetop mode, and not applicable for single-run mode (--single).</dd> 
<dt><b>-1, --single</b></dt> 
<dd>Single run (no curses)</dd> 
<dt><b>-b, --sort <i>column</i></b></dt> 
<dd>This determines what column to sort by. Options: <br/> <b>	S</b> Source Port <br/> <b>	d</b> Destination IP (or Name) <br/> <b>	D</b> Destination Port <br/> <b>	p</b> Protocol <br/> <b>	s</b> State <br/> <b>	t</b> TTL <br/> <b>	b</b> Bytes <br/> <b>	P</b> Packets <br/> To sort by Source IP (or Name), don't use -b. Sorting by bytes/packets is only available for kernels that support it, and only when compiled against libnetfilter_conntrack (the default).</dd> 
<dt><b>-s, --src-filter <i>IP[/NETMASK]</i></b></dt> 
<dd>Only show states with a source of <i>IP</i> and with optional <i>NETMASK</i>. <br/> Note, that this must be an IP, hostname matching is not yet supported.</dd> 
<dt><b>-S, --srcpt-filter <i>port</i></b></dt> 
<dd>Only show states with a source port of <i>port</i></dd> 
<dt><b>-t, --totals</b></dt> 
<dd>Toggle display of totals  </dd>
</dl> <h2>INTERACTIVE OPTIONS</h2>
<p>As of version 2.0, all command-line options are now available interactively using the same key as the short-option. For example, <b>--sort</b> is also <b>-b</b>, so while <b>iptstate</b> is running, hitting <b>b</b> will change the sorting to the next column. Similarly, <b>t</b> toggles the display of totals, and so on.</p>
<p>There are also extra interactive options: <b>B</b> - change sorting to previous column (opposite of <b>b</b>); <b>q</b> - quit; and <b>x</b> - delete the currently highlighted state from the netfilter conntrack table.</p>
<p>Additionally, the following keys are used to navigate within <b>iptstate</b>:</p>
<dl> 
<dt><b>Up</b> or <b>j</b> - Move up one line</dt> 
 
<dt><b>Down</b> or <b>k</b> - Move down one line</dt> 
 
<dt><b>Left</b> or <b>h</b> - Move left one column</dt> 
 
<dt><b>Right</b> or <b>l</b> - Move right one column</dt> 
 
<dt><b>PageUp</b> or <b>^u</b> - Move up one page</dt> 
 
<dt><b>PageDown</b> or <b>^d</b> - Move down one page</dt> 
 
<dt><b>Home</b> - Go to the top</dt> 
 
<dt><b>End</b> - Go to the end</dt> 

</dl>
<p>In many cases, <b>iptstate</b> needs to prompt you in order to change something. For example, if you want to set or change the source-ip filter, when you hit <b>s</b>, <b>iptstate</b> will pop up a prompt at the top of the window to ask you what you want to set it to.</p>
<p>Note that like many UNIX applications, ctrl-G will tell <b>iptstate</b> &quot;nevermind&quot; - it'll remove the prompt and forget you ever hit <b>s</b>.</p>
<p>In most cases, a blank response means &quot;clear&quot; - clear the source IP filter, for example.</p>
<p>At anytime while <b>iptstate</b> is running, you can hit <b>h</b> to get to the <b>interactive help</b> which will display all the current settings to you as well give you a list of all interactive commands available.</p>
<p>While running, <b>space</b> will immediately update the display. <b>Iptstate</b> should gracefully handle all window resizes, but if it doesn't, you can force it to re-calculate and re-draw the screen with a <b>ctrl-L</b>.</p>
<p>Note that hitting <b>l</b> to enable hostname resolution while in interactive mode will also enable <b>L</b> to skip all DNS entries (to prevent an ever-growing number of DNS requests).</p>
 <h2>SCROLLING AND PADS</h2>
<p>For almost any user, there is no reason to turn off scrolling. The ability to turn this off - and especially the ability to toggle this interactively - is done more for theoretical completeness than anything else.</p>
<dl> 
<dt>But, nonetheless, here are the details. Typically in a curses application you create a &quot;window.&quot; Windows don't scroll, however. They are, at most, the size of your terminal. Windows provide double-buffering to make refreshing as fast and seemless as possible. However, to enable scrolling, one has to use &quot;pads&quot; instead of windows. Pads can be bigger than the current terminal. Then all necessary data is written to the pad, and &quot;scrolling&quot; becomes a function of just showing the right part of that pad on the screen.</dt> 
 
<dt>However, pads do not have the double-buffering feature that windows have. Thus, there _might_ be some case where for some user using some very strange machine, having scrolling enabled could cause poor refreshing. Given the nature of the way <b>iptstate</b> uses the screen though, I find this highly unlikely. In addition, the scrolling method uses a little more memory. However, <b>iptstate</b> is not a memory intensive application, so this shouldn't be a problem even on low-memory systems.</dt> 
 
<dt>Nonetheless, if this does negatively affect you, the option to turn it off is there.</dt> 

</dl> <h2>EXIT STATUS</h2>
<p>Anything other than 0 indicates and error. A list of current exit statuses are below:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>Success</dd> 
<dt><b>1</b></dt> 
<dd>Bad command-line arguments</dd> 
<dt><b>2</b></dt> 
<dd>Error communicating with the netfilter subsystem.</dd> 
<dt><b>3</b></dt> 
<dd>Terminal too narrow  </dd>
</dl> <h2>BUGS</h2>
<p>We don't support filtering on resolved names. IPv6 support is new and the dynamic formatting doesn't yet always handle IPv6 addresses as well as it should.</p>
 <h2>BUG REPORTS</h2>
<p>All bugs should be reported to Phil Dibowitz &lt;phil AT ipom DOT com&gt;. Please see the <b>README</b> and <b>BUGS</b> for more information on bug reports. Please read the <b>WISHLIST</b> before sending in features you hope to see.</p>
 <h2>NOTES</h2>
<p><b>iptstate</b> does a lot of work to try to fit everything on the screen in an easy-to-read way. However, in some cases, hostnames may need to be truncated (in lookup mode). Similarly, IPv6 addresses may need to be truncated. The truncation of names happens from the right for source because you most likely know your own domain name, and from the left for destination because knowing your users are connection to &quot;mail.a.&quot; doesn't help much. However, for addresses, this is reversed.</p>
<p><b>iptstate</b> does not automatically handle window-resizes while in the <b>interactive help</b> screen. If you do resize while in this window, you should return to the main window, hit <b>ctrl-L</b> to re-calculate and re-draw the screen, and then, if you choose, return to the <b>interactive help</b>.</p>
<p><b>iptstate</b> currently uses libnetfilter_conntrack to access the netfilter connection state table. However, older versions read out of /proc/net/ip_conntrack, and the current version can still be compiled to do this. This deprecated method can be racy on SMP systems, and can hurt performance on very heavily loaded firewalls. This deprecated method should be avoided - support will be removed in future versions.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8)</p> <h2>AUTHOR</h2>
<p><b>iptstate</b> was written by Phil Dibowitz &lt;phil AT ipom DOT com&gt; <br/> http://www.phildev.net/iptstate/</p>

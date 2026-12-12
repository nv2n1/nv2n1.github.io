---

title: "etherape(1)"
name: "etherape"
section: "1"
letter: "e"
url: "/docs/linux/man/1-etherape/"
description: "etherape – graphical network traffic browser"
---

<p> etherape &#8211; graphical network traffic browser</p>
<h2>SYNOPSIS</h2>
<p> <code>etherape</code> [ <code>-m</code> operating mode ] [ <code>-i</code> interface ] [ <code>-f</code> filter ] [ <code>-r</code> inputfile ] [ <code>-n</code> ] [ <code>-d</code> ] [ <code>-F</code> ] [ <code>-N</code> color ] [ <code>-L</code> color ] [ <code>-T</code> color ] <code>-z ]</code> </p>
<h2>DESCRIPTION</h2>
<p> <code>etherape</code> is a network traffic browser. It displays network activity graphically. It uses GNOME libraries as its user interface, and libpcap, a packet capture and filtering library.</p>
<h2>OPTIONS</h2>
<p> These options can be supplied to the command:</p>
<dl>
<dt><code>-m, --mode </code>&lt;ethernet|fddi|ip|tcp&gt;</dt>
<dd> set mode of operation (default is lowest level for current device)</dd>
<dt><code>-i, --interface </code>&lt;interface name&gt;</dt>
<dd> set interface to listen to</dd>
<dt><code>-f, --filter </code>&lt;capture filter&gt;</dt>
<dd> set capture filter</dd>
<dt><code>-r, --infile </code>&lt;file name&gt;</dt>
<dd> set input file</dd>
<dt><code>-n, --numeric</code></dt>
<dd> don&#8217;t convert addresses to names</dd>
<dt><code>-d, --diagram-only</code></dt>
<dd> don&#8217;t display any node text identification</dd>
<dt><code>-F, --no-fade</code></dt>
<dd> do not fade old links</dd>
<dt><code>-N, --node-color </code>&lt;color&gt;</dt>
<dd> set the node color</dd>
<dt><code>-L, --link-color </code>&lt;color&gt;</dt>
<dd> set the link color</dd>
<dt><code>-T, --text-color </code>&lt;color&gt;</dt>
<dd> set the text color</dd>
<dt><code>-z, --zero-delay </code></dt>
<dd> ignores timestamps when replaying a capture file.</dd>
<dt><code>-?, --help</code></dt>
<dd> show a brief help message</dd></dl>
<h2>FILES</h2>
<p> Etherape will use <i>/etc/ethers</i> if there is one. If not, it will try to reverse lookup the ip address. </p>
<p> <code>IMPORTANT!</code> It is particularly important when running in ethernet mode to have the ethernet address of your router in /etc/ethers. If not, your router will have as name whatever IP address it was forwarding traffic from when it was first heard. </p>
<h2>SEE ALSO</h2>
<p> The etherape webpage is at <a rel="nofollow" href="http://etherape.sourceforge.net/">http://etherape.sourceforge.net/</a> </p>
<h2>AUTHOR</h2>
<p> Juan Toledo &lt;toledo [at] users.sourceforge.net&gt; </p>

---

title: "bwm-ng(1)"
name: "bwm-ng"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bwm-ng/"
description: "bwm-ng – Bandwidth Monitor NG (Next Generation), a live bandwidth monitor for network and disk io."
---

<p>bwm-ng – Bandwidth Monitor NG (Next Generation), a live bandwidth monitor for network and disk io.</p> <h2>SYNOPSIS</h2>
<pre><code>bwm-ng [options] ... [configfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>bwm-ng</b> can be used to monitor the current bandwidth of all or some specific network interfaces or disks (or partitions). It shows total of in and out as well as total of all interfaces/devices. Several different output methods are supported (curses, curses2, plain, csv and html).</p>
<p><b>bwm-ng</b> is not limited in the number of interfaces or disks and can handle new ones dynamically while its running or hide those which are not up.</p>

 <h2>INPUT METHODS</h2>
<p>The input methods used pretty much depends on your OS and system. You can choose the preferred method either at start or in curses during run-time. Each method can only be used if <b>bwm-ng</b> was compiled with support for it.</p>
<p>Currently supported <b>network input methods:</b></p> <dl> 
<dt><b>proc</b>:</dt> 
<dd>This is the default for <i>Linux</i> based systems. It parses the special procfs file <b>/proc/net/dev</b>. This should be used if in doubt in <i>Linux</i>.</dd> 
<dt><b>getifaddrs</b>:</dt> 
<dd>This is the default on <i>BSD</i> systems like <i>FreeBSD</i>, <i>NetBSD</i>, <i>OpenBSD</i> and recent <i>Mac OS X</i> (&gt;=10.3). This should be used if in doubt on those systems. It uses the getifaddrs systemcall.</dd> 
<dt><b>kstat</b>:</dt> 
<dd>This is the default for <i>Solaris</i>. It uses the kstat systemcall.</dd> 
<dt><b>sysctl</b>:</dt> 
<dd>This is the default on Systems like <i>IRIX</i> and other <i>UNIX</i>. It can be used on many other systems like early <i>Mac OS X</i> as well. It uses the sysctl systemcall.</dd> 
<dt><b>netstat</b>:</dt> 
<dd>This is a Backup for systems without the above, or other problems.</dd> 
<dt><b>libstatgrab</b>:</dt> 
<dd><b>bwm-ng</b> can use the external library libstatgrab to gather the data. please refer to <i>http://www.i-scream.org/libstatgrab</i> for more info about this.</dd>
</dl> <p>Currently supported <b>disk input methods:</b></p> <dl> 
<dt><b>disk</b>:</dt> 
<dd>Shows the diskio on Linux 2.6+ systems using /proc/diskstats. Instead of packets the number of read/writes will be shown.</dd> 
<dt><b>kstatdisk</b>:</dt> 
<dd>same as <b>kstat</b> network input but for disk io. It uses the kstat systemcall from Solaris.</dd> 
<dt><b>sysctl</b>:</dt> 
<dd>Written for <i>NetBSD</i> and <i>OpenBSD</i>, but maybe working on other Platforms aswell.</dd> 
<dt><b>devstat</b>:</dt> 
<dd>devstat library based input. You can find this on FreeBSD based systems.</dd> 
<dt><b>ioservice</b>:</dt> 
<dd>framework IOKit based input. You can find this on Darwin systems like MacOSX.</dd> 
<dt><b>libstatdisk</b>:</dt> 
<dd>same as <b>libstatgrab</b> but for disk io (<i>http://www.i-scream.org/libstatgrab/</i>).  </dd>
</dl>  <h2>OUTPUT METHODS</h2>
<p>You can select several different ways to output the data gathered by <b>bwm-ng</b>.</p>
<p>You can use one of:</p>
 <dl> 
<dt><b>curses</b>:</dt> 
<dd>This is the default output method. Usually this fits you the most. In <i>curses</i> mode you can control <b>bwm-ng</b> with several keys. Press 'h' for a online help. To quit using this mode either press 'q' or ctrl-c.</dd> 
<dt><b>curses2</b>:</dt> 
<dd>Shows bar charts of the current IO, using curses output.</dd> 
<dt><b>plain</b>:</dt> 
<dd><i>Plain</i> or <i>ASCII</i> is mostly a backup if curses is not available. You cannot control <b>bwm-ng</b> at all in this mode. To quit press ctrl-c. But for one single single output using this is the mode that fits the best.</dd> 
<dt><b>csv</b>:</dt> 
<dd><i>CSV</i> is designed to use with scripts for easy parsing. <p><b>Type rate</b>:</p> <pre>unix timestamp;iface_name;bytes_out/s;bytes_in/s;bytes_total/s;bytes_in;bytes_out;packets_out/s;packets_in/s;packets_total/s;packets_in;packets_out;errors_out/s;errors_in/s;errors_in;errors_out\n</pre> <p><b>Type svg, sum, max</b>:</p> <pre>unix timestamp;iface_name;bytes_out;bytes_in;bytes_total;packets_out;packets_in;packets_total;errors_out;errors_in\n</pre> <p>To skip the first output with only zeros use:</p> <pre>bwm-ng -o csv -c 0</pre> </dd> 
<dt><b>html</b>:</dt> 
<dd>This is designed for use in the WWW. It uses the CSS file bwm-ng.css in current working dir. &quot;--htmlrefresh&quot; only affects the refresh of the page by the browser. For best results use the same value for --timeout and --htmlrefresh.</dd>
</dl>  <h2>OPTIONS</h2>
<p>The options that are recognized by <b>bwm-ng</b> can be divided into 3 different groups. The long versions can only be used if bwm-ng was compiled with getopt_long.</p>
 <h3>INPUT</h3>
<p>These options specify the method to gather the data as well as different options for them.</p>
<dl> 
<dt><b>-i, --input </b><i>method</i></dt> 
<dd>selects which method to use. It can be one of the above (see <b>INPUT METHODS</b>) if support for it was compiled in.</dd> 
<dt><b>-f, --procfile </b><i>filename</i></dt> 
<dd>selects the file to parse in <b>proc input method</b>. This is usually <i>/proc/net/dev</i>.</dd> 
<dt><b> --diskstatsfile </b><i>filename</i></dt> 
<dd>selects the file to parse in <b>disk input method</b>. This is usually <i>/proc/diskstats</i>.</dd> 
<dt><b> --partitionsfile </b><i>filename</i></dt> 
<dd>selects the file to parse in <b>disk input method</b> on older Kernel. This is usually <i>/proc/partitions</i>.</dd> 
<dt><b>-n, --netstat </b><i>path</i></dt> 
<dd>specifies the binary to execute for <b>netstat input method</b>. Because this may be a security flaw support for this option is <i>not</i> compiled in <b>bwm-ng</b> by default.  </dd>
</dl> <h3>OUTPUT</h3>
<p>These options select the way to output the data and several options for the output.</p>
<dl> 
<dt><b>-o, --output </b><i>method</i></dt> 
<dd>selects which method to use for output. It can be one of the above (see <b>OUTPUT METHODS</b>) if support for it was compiled in.</dd> 
<dt><b>-u, --unit </b><i>value</i></dt> 
<dd>selects which unit to show. It can be one of <i>bytes</i>, <i>bits</i>, <i>packets</i> or <i>errors</i>.</dd> 
<dt><b>-T, --type </b><i>value</i></dt> 
<dd>specifies the type of stats to show. Use one of <i>rate</i> for the current rate/s, <i>max</i> for the maximal value achieved since startup of <b>bwm-ng</b>, <i>sum</i> for the total sum counted since startup of <b>bwm-ng</b> or <i>avg</i> for the average over the last 30 seconds.</dd> 
<dt><b>-c, --count </b><i>number</i></dt> 
<dd>number of outputs for <i>Plain</i> and <i>CSV</i> output mode. Use '1' for once single output. Using '0' in <i>CSV</i> mode will skip first output that always consists of zero values.</dd> 
<dt><b>-C, --csvchar </b><i>char</i></dt> 
<dd>specifies the delimiter char for <i>CSV</i> mode. The default is ';'.</dd> 
<dt><b>-F, --outfile </b><i>filename</i></dt> 
<dd>specifies the use of a <i>outfile</i> instead of <i>stdout</i>. This option only affects <i>CSV</i> and <i>HTML</i> mode.</dd> 
<dt><b>-R, --htmlrefresh </b><i>seconds</i></dt> 
<dd>sets the <i>HTML</i> Meta refresh field to seconds in <i>HTML</i> mode. This will result in a reload of the page every <i>n</i> seconds by the browser. If this is set you want to use <i>--htmlheader</i> as well.</dd> 
<dt><b>-H, --htmlheader </b><i>[value]</i></dt> 
<dd>if this option is used, <b>bwm-ng</b> will print the correct <i>HTML</i> header (&lt;html&gt;&lt;/html&gt;) including Meta fields before and after data. This is only useful in <i>HTML</i> mode. <i>value</i> can be 0 (off) or 1 (on), if the value is not given '1' is used.</dd> 
<dt><b>-N, --ansiout </b></dt> 
<dd>disable ANSI Codes for Plain output.</dd> 
<dt><b> --longdisknames </b></dt> 
<dd>show long realnames of disks in Darwin (ioservice input)  </dd>
</dl> <h3>OTHER</h3>
<p>These options specify the general behavior of <b>bwm-ng</b>.</p>
<dl> 
<dt><b>-t, --timeout </b><i>msec</i></dt> 
<dd>displays and gathers stats every <i>n</i> msec (1msec = 1/1000sec). The default is 500msec.</dd> 
<dt><b>-d, --dynamic </b><i>[value]</i></dt> 
<dd>shows bytes and bits with dynamic unit like K, M or G (Kilo, Mega, Giga). <i>value</i> can be 0 (off) or 1 (on), without a value '1' is used.</dd> 
<dt><b>-a, --allif </b><i>[mode]</i></dt> 
<dd>specifies whether only up and selected interfaces (<i>mode</i>=0), all which are up but maybe not selected (<i>mode</i>=1) or all, even down and not selected interfaces (<i>mode</i>=2). If no interface list given (<i>--interfaces</i>) <i>mode</i>=1 and <i>mode</i>=2 are the same.</dd> 
<dt><b>-I, --interfaces </b><i>list</i></dt> 
<dd>show only interfaces which are in this comma separated list (<b>whitelist</b>). If the list is prefixed by a '%' its meaning is negated and interfaces in this list are hidden from output (<b>blacklist</b>). (Example: %eth0,tun0)</dd> 
<dt><b>-S, --sumhidden </b><i>[value]</i></dt> 
<dd>if given and the optional value is not 0, count also hidden and not shown interfaces for total value.</dd> 
<dt><b>-A, --avglength </b><i>seconds</i></dt> 
<dd>sets the span in which the stats for average mode are collected. Default is 30 seconds or 2*<i>timeout</i>.</dd> 
<dt><b>-D, --daemon </b><i>[value]</i></dt> 
<dd>fork into background and daemonize if given and the optional value is not 0. This only affects <i>HTML</i> and <i>CSV</i> mode and <i>--outfile</i> is required.</dd> 
<dt><b>-h, --help </b><i></i></dt> 
<dd>show a help of command line options.</dd> 
<dt><b>-V, --version </b><i></i></dt> 
<dd>print version info  </dd>
</dl> <h2>CONFIGFILE</h2>
<p>The behavior of <b>bwm-ng</b> can be also controlled by a <i>configfile</i>. By default <b>bwm-ng</b> first reads /etc/bwm-ng.conf and then ~/.bwm-ng.conf. If specified on command line <b>bwm-ng</b> skips those. It consists of the same long-options as used for command line as keys followed by a '=' and the value. Lines starting with a # or unknown key will be ignored.</p>
<p>For example:</p>
<pre>DYNAMIC=1
UNIT=bits
PROCFILE=/proc/net/dev
OUTPUT=plain</pre>
 <h2>OTHER FILES</h2>
<p><b>bwm-ng.css</b> the CSS file used for html output.</p>
 <h2>SEE ALSO</h2>
<p>bwm-ng.conf-example for an example of the configfile, README for other comments and hints about bwm-ng. <br/> <i>http://www.gropp.org/</i> for new version or further help and links.</p> <h2>AUTHORS</h2>
<p>Volker Gropp &lt;bwmng@gropp.org&gt; wrote bwm-ng and is current maintainer. <br/> For further Authors please refer to AUTHORS file which should come with <b>bwm-ng</b>.</p>

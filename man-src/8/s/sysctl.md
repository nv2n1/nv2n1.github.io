---
title: "sysctl(8)"
name: "sysctl"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sysctl/"
description: "sysctl – configure kernel parameters at runtime"
---

<p>sysctl – configure kernel parameters at runtime</p> <h2>SYNOPSIS</h2>
<p>sysctl [option ...] variable[=value] ...</p><p>sysctl -p file-or-regexp ...</p><h2>DESCRIPTION</h2>
<p><b>sysctl</b> is used to modify kernel parameters at runtime. The parameters available are those listed under <i>/proc/sys/</i>. Procfs is required for <b>sysctl</b> support in Linux. You can use <b>sysctl</b> to both read and write sysctl data.</p> <h2>PARAMETERS</h2>
<dl> 
<dt><i>variable</i></dt> 
<dd>The name of a key to read from. An example is kernel.ostype. The '/' separator is also accepted in place of a '.'.</dd> 
<dt><i>variable</i>=<i>value</i></dt> 
<dd>To set a key, use the form <i>variable</i>=<i>value</i> where <i>variable</i> is the key and <i>value</i> is the value to set it to. If the value contains quotes or characters which are parsed by the shell, you may need to enclose the value in double quotes.</dd> 
<dt><b>-n</b>, <b>--values</b></dt> 
<dd>Use this option to disable printing of the key name when printing values.</dd> 
<dt><b>-e</b>, <b>--ignore</b></dt> 
<dd>Use this option to ignore errors about unknown keys.</dd> 
<dt><b>-N</b>, <b>--names</b></dt> 
<dd>Use this option to only print the names. It may be useful with shells that have programmable completion.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Use this option to not display the values set to stdout.</dd> 
<dt><b>-w</b>, <b>--write</b></dt> 
<dd>Force all arguments to be write arguments and print an error if they cannot be parsed this way.</dd> 
<dt><b>-p</b>[<i>FILE</i>], <b>--load</b>[=<i>FILE</i>]</dt> 
<dd>Load in <b>sysctl</b> settings from the file specified or <i>/etc/sysctl.conf</i> if none given. Specifying - as filename means reading data from standard input. Using this option will mean arguments to <b>sysctl</b> are files, which are read in the order they are specified. The file argument may be specified as regular expression.</dd> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Display all values currently available except deprecated and verboten parameters.</dd> 
<dt><b>--deprecated</b></dt> 
<dd>Include deprecated parameters to <b>--all</b> values listing.</dd> 
<dt><b>-b</b>, <b>--binary</b></dt> 
<dd>Print value without new line.</dd> 
<dt><b>--system</b></dt> 
<dd>Load settings from all system configuration files. See the <b>SYSTEM FILE PRECEDENCE</b> section below.</dd> 
<dt><b>-r</b>, <b>--pattern</b> <i>pattern</i></dt> 
<dd>Only apply settings that match <i>pattern</i>. The <i>pattern</i> uses extended regular expression syntax.</dd> 
<dt><b>-A</b></dt> 
<dd>Alias of <b>-a</b></dd> 
<dt><b>-d</b></dt> 
<dd>Alias of <b>-h</b></dd> 
<dt><b>-f</b></dt> 
<dd>Alias of <b>-p</b></dd> 
<dt><b>-X</b></dt> 
<dd>Alias of <b>-a</b></dd> 
<dt><b>-o</b></dt> 
<dd>Does nothing, exists for BSD compatibility.</dd> 
<dt><b>-x</b></dt> 
<dd>Does nothing, exists for BSD compatibility.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help text and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version information and exit.</dd>
</dl> <h2>FILES</h2>
<table> <tr> <td><i>/proc/sys</i></td> </tr> <tr> <td><i>/etc/sysctl.d/</i>*<i>.conf</i></td> </tr> <tr> <td><i>/run/sysctl.d/</i>*<i>.conf</i></td> </tr> <tr> <td><i>/usr/local/lib/sysctl.d/</i>*<i>.conf</i></td> </tr> <tr> <td><i>/usr/lib/sysctl.d/</i>*<i>.conf</i></td> </tr> <tr> <td><i>/lib/sysctl.d/</i>*<i>.conf</i></td> </tr> <tr> <td><i>/etc/sysctl.conf</i></td> </tr>
</table> <h2>NOTES</h2> <h3>System file precedence</h3>
<p>When using the <b>--system</b> option, <b>sysctl</b> will read files from directories in the following list in given order from top to bottom. Once a file of a given filename is loaded, any file of the same name in subsequent directories is ignored.</p>

<table> <tr> <td><i>/etc/sysctl.d/</i>*<i>.conf</i></td> </tr> <tr> <td><i>/run/sysctl.d/</i>*<i>.conf</i></td> </tr> <tr> <td><i>/usr/local/lib/sysctl.d/</i>*<i>.conf</i></td> </tr> <tr> <td><i>/usr/lib/sysctl.d/</i>*<i>.conf</i></td> </tr> <tr> <td><i>/lib/sysctl.d/</i>*<i>.conf</i></td> </tr>
</table>
<p>All configuration files are sorted in lexicographic order, regardless of the directory they reside in. Configuration files can either be completely replaced (by having a new configuration file with the same name in a directory of higher priority) or partially replaced (by having a configuration file that is ordered later).</p>
<p>The file <i>/etc/sysctl.conf</i> is read last which means it can replace/override any parameters previously set in files in the listed directories.</p>
 <h3>Deprecated parameters</h3>
<p>The <b>base_reachable_time</b> and <b>retrans_time</b> are deprecated. The <b>sysctl</b> command does not allow changing values of these parameters. Users who insist to use deprecated kernel interfaces should push values to <b>/proc</b> file system by other means. For example:</p>
<p>echo 256 &gt; /proc/sys/net/ipv6/neigh/eth0/base_reachable_time</p>
 <h3>Verboten parameters</h3>
<p>Certain kernel parameters should not be read due to side-effects and will be skipped by <b>sysctl</b> using the <b>--all</b> option.</p>
<dl> 
<dt><b>stat_refresh</b></dt> 
<dd>This parameter returns no value but flushes per-cpu vm statistics.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>/sbin/sysctl -a <br/> /sbin/sysctl -n kernel.hostname <br/> /sbin/sysctl -w kernel.domainname=&quot;example.com&quot; <br/> /sbin/sysctl -p/etc/sysctl.conf <br/> /sbin/sysctl -a --pattern forward <br/> /sbin/sysctl -a --pattern forward$ <br/> /sbin/sysctl -a --pattern 'net.ipv4.conf.(eth|wlan)0.arp' <br/> /sbin/sysctl --pattern '^net.ipv6' --system</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5), <b>sysctl.conf</b>(5), <b><a href="/docs/linux/man/7-regex/">regex</a></b>(7)</p> <h2>REPORTING BUGS</h2>
<p>Please send bug reports to <a href="mailto:procps@freelists.org">procps@freelists.org</a>.</p>

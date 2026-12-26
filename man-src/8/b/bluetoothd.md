---
title: "bluetoothd(8)"
name: "bluetoothd"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bluetoothd/"
description: "bluetoothd – Bluetooth daemon"
---

<p>bluetoothd - Bluetooth daemon</p> <h2>SYNOPSIS</h2>
<p>bluetoothd [--version] | [--help]</p><p>bluetoothd [--nodetach] [--compat] [--experimental] [--debug=&lt;files&gt;] [--plugin=&lt;plugins&gt;] [--noplugin=&lt;plugins&gt;]</p><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>bluetoothd</b> daemon, which manages all the Bluetooth devices. <b>bluetoothd</b> can also provide a number of services via the D-Bus message bus system.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-v<b>,</b><b> --version</b></b></dt> 
<dd>Print bluetoothd version and exit.</dd> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Print bluetoothd options and exit.</dd> 
<dt><b>-n<b>,</b><b> --nodetach</b></b></dt> 
<dd>Enable logging in foreground. Directs log output to the controlling terminal in addition to syslog.</dd> 
<dt><b>-f<b>,</b><b> --configfile</b></b></dt> 
<dd>Specifies an explicit config file path instead of relying on the default path(<i>/etc/bluetooth/main.conf</i>) for the config file.</dd>
</dl><dl> 
<dt><b>-d, --debug=&lt;file1&gt;:&lt;file2&gt;:...</b></dt> 
<dd>Sets how much information bluetoothd sends to the log destination (usually syslog's &quot;daemon&quot; facility). If the file options are omitted, then debugging information from all the source files are printed. If file options are present, then only debug prints from that source file are printed. The option can be a pattern containing &quot;*&quot; and &quot;?&quot; characters. <p>Example: --debug=src/adapter.c:src/agent.c</p> </dd> 
<dt><b>-p, --plugin=&lt;plugin1&gt;,&lt;plugin2&gt;,..</b></dt> 
<dd>Load these plugins only. The option can be a pattern containing &quot;*&quot; and &quot;?&quot; characters.</dd> 
<dt><b>-P, --noplugin=&lt;plugin1&gt;,&lt;plugin2&gt;,..</b></dt> 
<dd>Never load these plugins. The option can be a pattern containing &quot;*&quot; and &quot;?&quot; characters.</dd>
</dl><dl> 
<dt><b>-C<i>,</i><b> --compat</b></b></dt> 
<dd>Provide deprecated command line interfaces.</dd> 
<dt><b>-E<b>,</b><b> --experimental</b></b></dt> 
<dd>Enable D-Bus experimental interfaces. These interfaces are not guaranteed to be compatible or present in future releases.</dd> 
<dt><b>-T<b>,</b><b> --testing</b></b></dt> 
<dd>Enable D-Bus testing interfaces. These interfaces are only meant for test validation of the internals of bluetoothd and shall not never be used by anything other than that.</dd>
</dl><dl> 
<dt><b>-K, --kernel=&lt;uuid1&gt;,&lt;uuid2&gt;,...</b></dt> 
<dd>Enable Kernel experimental features. Kernel experimental features are considered unstable and may be removed from future kernel releases.</dd>
</dl><h2>FILES</h2> <dl> 
<dt><b><i>/etc/bluetooth/main.conf</i></b></dt> 
<dd>Location of the global configuration file.</dd>
</dl><h2>RESOURCES</h2>
<p>&lt;http://www.bluez.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;linux-bluetooth@vger.kernel.org&gt;</p> <h2>Author</h2>
<p>Marcel Holtmann, Philipp Matthias Hahn, Fredrik Noring</p> <h2>Copyright</h2>
<p>Free use of this software is granted under the terms of the GNU Lesser General Public Licenses (LGPL).</p>

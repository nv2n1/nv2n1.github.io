---
title: "radvdump(8)"
name: "radvdump"
section: "8"
letter: "r"
url: "/docs/linux/man/8-radvdump/"
description: "radvdump – dump router advertisements"
---

<p>radvdump – dump router advertisements</p> <h2>SYNOPSIS</h2>
<pre><code>radvdump [ -vhfe ] [ -d debuglevel ]</code></pre><h2>DESCRIPTION</h2>
<p><b>radvdump</b> prints out the contents of incoming router advertisements sent by <b>radvd</b> or some other software implementing (parts of) &quot;Neighbor Discovery for IP Version 6 (IPv6)&quot; (RFC 4861).</p>
 <h2>OPTIONS</h2>
<p>For every one character option there is also a long option, which is listed right next to the &quot;short&quot; option name:</p>

<dl> 
<dt><b>-v</b>,<b> --version</b></dt> 
<dd>Displays the version of <i>radvdump</i> and then aborts.</dd> 
<dt><b>-h</b>,<b> --help</b></dt> 
<dd>Displays a short usage description and then aborts.</dd> 
<dt><b>-f</b>,<b> --file-format</b></dt> 
<dd>Output received router advertisements in the format of the <b>radvd</b> configuration file. Since radvd 0.9, this is the default and the switch is provided for backward compatibility only.</dd> 
<dt><b>-e</b>,<b> --exclude-defaults</b></dt> 
<dd>Exclude default valued options from configuration file format. This option is ignored if option <b>-f</b> is not set.</dd> 
<dt><b>-d </b>debuglevel,<b> --debug </b>debuglevel</dt> 
<dd>With this option you turn on debugging information. The debugging level is an integer in the range from 1 to 4, from quiet to very verbose. A debugging level of 0 completely turns off debugging. <p>The default debugging level is 0.</p>  </dd>
</dl> <h2>FILES</h2>
<pre>/usr/sbin/radvdump</pre> <h2>BUGS</h2>
<p>There certainly are some bugs. If you find them or have other suggestions please contact Reuben Hawkins &lt;reubenhwk@gmail.com&gt;.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-radvd/">radvd</a></b>(8), <b><a href="/docs/linux/man/5-radvd-conf/">radvd.conf</a></b>(5)</p>
 <h2>AUTHORS</h2>
<pre>See radvd.8 manpage for authors
</pre>

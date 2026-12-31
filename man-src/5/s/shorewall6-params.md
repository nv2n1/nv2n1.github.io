---
title: "shorewall6-params(5)"
name: "shorewall6-params"
section: "5"
letter: "s"
url: "/docs/linux/man/5-shorewall6-params/"
description: "params – Shorewall parameters file"
---

<p>params – Shorewall parameters file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/shorewall[6]/params</code></pre><h2>DESCRIPTION</h2>
<p>Assign any shell variables that you need in this file. The file is always processed by /bin/sh so the full range of shell capabilities may be used.</p>
<p>It is suggested that variable names begin with an upper case letter to distinguish them from variables used internally within the Shorewall programs</p>
<p>The following variable names must be avoided. Those in <b>bold font</b> must be avoided in all Shorewall versions; those in regular font must be avoided in versions prior to 4.4.8.</p>
<p><b>Any option from </b><b></b><b>shorewall.conf</b>[1]<b></b>
<br/>
<b> (5)</b></p>
<p><b>COMMAND</b></p>
<p><b>CONFDIR</b></p>
<p>DEBUG</p>
<p>ECHO_E</p>
<p>ECHO_N</p>
<p>EXPORT</p>
<p>FAST</p>
<p>FILEMODE</p>
<p>HOSTNAME</p>
<p>IPT_OPTIONS</p>
<p>NOROUTES</p>
<p>PREVIEW</p>
<p>PRODUCT</p>
<p>PROFILE</p>
<p>PURGE</p>
<p>RECOVERING</p>
<p>RESTOREPATH</p>
<p>RING_BELL</p>
<p><b>SHAREDIR</b></p>
<p><b>Any name beginning with SHOREWALL_ or</b>
<br/>
<b> SW_</b></p>
<p>STOPPING</p>
<p>TEST</p>
<p>TIMESTAMP</p>
<p>USE_VERBOSITY</p>
<p><b>VARDIR</b></p>
<p>VERBOSE</p>
<p>VERBOSE_OFFSET</p>
<p>VERSION</p>
<p>Example params file:</p>
 <pre>NET_IF=eth0
NET_BCAST=130.252.100.255
NET_OPTIONS=routefilter</pre> <p>Example <b>shorewall-interfaces</b>[2](5) file.</p>
 <pre>ZONE    INTERFACE       BROADCAST       OPTIONS
net     $NET_IF         $NET_BCAST      $NET_OPTIONS</pre> <p>This is the same as if the interfaces file had contained:</p>
 <pre>ZONE    INTERFACE       BROADCAST       OPTIONS
net     eth0            130.252.100.255 routefilter</pre> <h2>FILES</h2>
<p>/etc/shorewall/params</p>
<p>/etc/shorewall6/params</p> <h2>SEE ALSO</h2>
<p><b>https://shorewall.org/configuration_file_basics.htm#Variables</b>[3]</p>
<p><a href="/docs/linux/man/8-shorewall/">shorewall</a>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>shorewall.conf</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall.conf.html</p>
<dl> 
<dt> 2.</dt> 
<dd>shorewall-interfaces</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-interfaces.html</p>
<dl> 
<dt> 3.</dt> 
<dd>https://shorewall.org/configuration_file_basics.htm#Variables</dd>
</dl>
<p>https://shorewall.org/configuration_file_basics.htm#Variables</p>

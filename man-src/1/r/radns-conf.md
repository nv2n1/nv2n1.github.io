---
title: "radns.conf(1)"
name: "radns-conf"
section: "1"
letter: "r"
url: "/docs/linux/man/1-radns-conf/"
description: "radns.conf – radns resource file."
---

<p><b>radns.conf</b> - <b>radns</b> resource file.</p> <h2>SYNOPSIS</h2>
<pre><code>radns.conf</code></pre><h2>DESCRIPTION</h2>
<p>Radns will open this radns.conf if its installed as /etc/radns.conf. It will also search for this file as radns.conf in directories specified in $RADNSPATH, or $RADNSHOME, $RADNSHOME/lib, or $HOME, $HOME/lib, and parse it to set common configuration options. All values in this file can be overriden by command line options, or other files of this format that can be read in using the -F option.</p>
 <h2>Variable Syntax</h2>
<p>Variable assignments must be of the form:</p>
<pre>  VARIABLE=</pre>
<p>with no white space between the VARIABLE and the '=' sign. Quotes are optional for string arguments, but if you want to embed comments, then quotes are required.</p>
 <h2>RADNS_ROOT_DOMAINS</h2>
<p>This comma separated list of NLD DNS domain names represent root domain names that are local to this <b>radnsP instance.</b></p>
<p>There is no default value.</p>
<p>Commandline equivalent none</p>
<p><b>RADNS_ROOT_DOMAINS=</b>&quot;qosient.com&quot;</p>

 <h2>RADNS_ROOT_DEFAULT</h2>
<p>This variable assigns the default NLD DNS domain name for this region. DNS queries do not require the name to be fully qualified (FQDN). When the name in a query is not a FQDN, radns will use this <b>RADNS_ROOT_DEFAULT</b> to complete the name that is stored in its DNS cache.</p>
<p>There is no default value.</p>
<p>Commandline equivalent none</p>
<p><b>RADNS_ROOT_DEFAULT=</b>&quot;qosient.com&quot;</p>

 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2024 QoSient All rights reserved.</p>
 <h2>SEE ALSO</h2>
<p><b>radns</b>(1)</p>

---
title: "sss_rpcidmapd(5)"
name: "sss_rpcidmapd"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sss_rpcidmapd/"
description: "sss_rpcidmapd – sss plugin configuration directives for rpc.idmapd"
---

<p>sss_rpcidmapd – sss plugin configuration directives for rpc.idmapd</p> <h2>CONFIGURATION FILE</h2>
<p>rpc.idmapd configuration file is usually found at <i>/etc/idmapd.conf</i>. See <b><a href="/docs/linux/man/5-idmapd-conf/">idmapd.conf</a></b>(5) for more information.</p> <h2>SSS CONFIGURATION EXTENSION</h2> <h3>Enable SSS plugin</h3>
<p>In section “[Translation]”, modify/set “Method” attribute to contain <i>sss</i>.</p> <h3>[sss] config section</h3>
<p>In order to change the default of one of the configuration attributes of the <i>sss</i> plugin listed below you will need to create a config section for it, named “[sss]”.</p>
<p><b>Configuration attributes</b></p>
<p>memcache (bool)</p>
<p>Indicates whether or not to use memcache optimisation technique.</p><p>Default: True</p> <h2>SSSD INTEGRATION</h2>
<p>The sss plugin requires the <i>NSS Responder</i> to be enabled in sssd.</p>
<p>The attribute “use_fully_qualified_names” must be enabled on all domains (NFSv4 clients expect a fully qualified name to be sent on the wire).</p> <h2>EXAMPLE</h2>
<p>The following example shows a minimal idmapd.conf which makes use of the sss plugin.</p>
 <pre>[General]
Verbosity = 2
# domain must be synced between NFSv4 server and clients
# Solaris/Illumos/AIX use &quot;localdomain&quot; as default!
Domain = default
[Mapping]
Nobody-User = nfsnobody
Nobody-Group = nfsnobody
[Translation]
Method = sss</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-sssd/">sssd</a></b>(8), <b><a href="/docs/linux/man/5-idmapd-conf/">idmapd.conf</a></b>(5)</p> <h2>AUTHORS</h2>
<p><b>Noam Meltzer</b> <br/> Primary Data Inc.</p>
<p>Developer (2013-2014)</p>
<p><b>Noam Meltzer</b> &lt;tsnoam@gmail.com&gt;</p>
<p>Developer (2014-)</p>

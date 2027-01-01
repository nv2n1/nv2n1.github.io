---
title: "saslpluginviewer(8)"
name: "saslpluginviewer"
section: "8"
letter: "s"
url: "/docs/linux/man/8-saslpluginviewer/"
description: "saslpluginviewer – list loadable SASL plugins and their properties"
---

<p>saslpluginviewer – list loadable SASL plugins and their properties</p> <h2>SYNOPSIS</h2>
<pre><code>pluginviewer [-a] [-s] [-c] [-b min=N,max=N] [-e ssf=N,id=ID] [-m MECHS] [-x AUXPROP_MECH] [-f FLAGS] [-p PATH]</code></pre><h2>DESCRIPTION</h2>
<p><i>saslpluginviewer</i> can be used by a server administrator to troubleshoot SASL installations. The utility can list loadable (properly configured) client and server side plugins, as well as auxprop plugins.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>List auxprop plugins.</dd> 
<dt><b>-s</b></dt> 
<dd>List server authentication (SASL) plugins.</dd> 
<dt><b>-c</b></dt> 
<dd>List client authentication (SASL) plugins.</dd> 
<dt><b>-b min=N1,max=N2</b></dt> 
<dd>List client authentication (SASL) plugins. Strength of the SASL security layer in bits. min=N1 specifies the minimum strength to use (1 =&gt; integrity protection). max=N2 specifies the maximum strength to use. Only SASL mechanisms which support security layer with strength M such that N1 &lt;= M &lt;= N2 will be shown.</dd> 
<dt><b>-e ssf=N,id=ID</b></dt> 
<dd>Assume that an external security layer (e.g. TLS) with N-bit strength is installed. The ID is the authentication identity used by the external security layer.</dd> 
<dt><b>-m MECHS</b></dt> 
<dd>Limit listed SASL plugins to the ones included in the MECHS (space separated) list.</dd> 
<dt><b>-x AUXPROP_MECHS</b></dt> 
<dd>Limit listed auxprop plugins to the one listed in the AUXPROP_MECHS (space separated) list.</dd> 
<dt><b>-f FLAGS</b></dt> 
<dd>Set security flags. FLAGS is a comma separated list of one or more of the following security flags: noplain (SASL mechanism doesn´t send password in the clear during authentication), noactive (require protection from active attacks), nodict (require mechanisms which are secure against passive dictionary attacks), forwardsec (require forward secrecy), passcred (require mechanisms that can delegate client credentials), maximum (require all security flags).</dd> 
<dt><b>-p PATH</b></dt> 
<dd>Specifies a colon-separated search path for plugins.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>rfc4422 - Simple Authentication and Security Layer (SASL)</dt> 

</dl>

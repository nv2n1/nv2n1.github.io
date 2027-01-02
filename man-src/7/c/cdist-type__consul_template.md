---
title: "cdist-type__consul_template(7)"
name: "cdist-type__consul_template"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__consul_template/"
description: "cdist-type__consul_template – Manage the consul-template service"
---

<p>cdist-type__consul_template – Manage the consul-template service</p> <h2>DESCRIPTION</h2>
<p>Downloads and installs the consul-template binary from &lt;https://github.com/hashicorp/consul-template/releases/download/&gt;. Generates a global config file and creates directory for per template config files. Note that the consul-template binary is downloaded on the server (the machine running cdist) and then deployed to the target host using the __file type.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>auth-username</b></dt> 
<dd>specify a username for basic authentication.</dd> 
<dt><b>auth-password</b></dt> 
<dd>specify a password for basic authentication.</dd> 
<dt><b>batch-size</b></dt> 
<dd>the size of the batch when polling multiple dependencies.</dd> 
<dt><b>consul</b></dt> 
<dd>the location of the Consul instance to query (may be an IP address or FQDN) with port. Defaults to 'localhost:8500'.</dd> 
<dt><b>log-level</b></dt> 
<dd>The log level for output. This applies to the stdout/stderr logging as well as syslog logging (if enabled). Valid values are &quot;debug&quot;, &quot;info&quot;, &quot;warn&quot;, and &quot;err&quot;. The default value is &quot;warn&quot;.</dd> 
<dt><b>max-stale</b></dt> 
<dd>the maximum staleness of a query. If specified, Consul will distribute work among all servers instead of just the leader.</dd> 
<dt><b>retry</b></dt> 
<dd>the amount of time to wait if Consul returns an error when communicating with the API.</dd> 
<dt><b>state</b></dt> 
<dd>either 'present' or 'absent'. Defaults to 'present'</dd> 
<dt><b>ssl-cert</b></dt> 
<dd>Path to an SSL client certificate to use to authenticate to the consul server. Useful if the consul server &quot;verify_incoming&quot; option is set.</dd> 
<dt><b>ssl-ca-cert</b></dt> 
<dd>Path to a CA certificate file, containing one or more CA certificates to use to validate the certificate sent by the consul server to us. This is a handy alternative to setting --ssl-no-verify if you are using your own CA.</dd> 
<dt><b>syslog-facility</b></dt> 
<dd>The facility to use when sending to syslog. This requires the use of --syslog. The default value is LOCAL0.</dd> 
<dt><b>token</b></dt> 
<dd>the Consul API token.</dd> 
<dt><b>vault-address</b></dt> 
<dd>the location of the Vault instance to query (may be an IP address or FQDN) with port.</dd> 
<dt><b>vault-token</b></dt> 
<dd>the Vault API token.</dd> 
<dt><b>vault-ssl-cert</b></dt> 
<dd>Path to an SSL client certificate to use to authenticate to the vault server.</dd> 
<dt><b>vault-ssl-ca-cert</b></dt> 
<dd>Path to a CA certificate file, containing one or more CA certificates to use to validate the certificate sent by the vault server to us.</dd> 
<dt><b>version</b></dt> 
<dd>which version of consul-template to install. See ./files/versions for a list of supported versions. Defaults to the latest known version.</dd> 
<dt><b>wait</b></dt> 
<dd>the minimum(:maximum) to wait before rendering a new template to disk and triggering a command, separated by a colon (:). If the optional maximum value is omitted, it is assumed to be 4x the required minimum value.</dd>
</dl><h2>BOOLEAN PARAMETERS</h2> <dl> 
<dt><b>ssl</b></dt> 
<dd>use HTTPS while talking to Consul. Requires the Consul server to be configured to serve secure connections.</dd> 
<dt><b>ssl-no-verify</b></dt> 
<dd>ignore certificate warnings. Only used if ssl is enabled.</dd> 
<dt><b>syslog</b></dt> 
<dd>Send log output to syslog (in addition to stdout and stderr).</dd> 
<dt><b>vault-ssl</b></dt> 
<dd>use HTTPS while talking to Vault. Requires the Vault server to be configured to serve secure connections.</dd> 
<dt><b>vault-ssl-no-verify</b></dt> 
<dd>ignore certificate warnings. Only used if vault is enabled.</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__consul_template \
   --consul consul.service.consul:8500 \
   --retry 30s
# specific version
__consul_template \
   --version 0.6.5 \
   --retry 30s
</pre>
<h2>SEE ALSO</h2>
<p>consul documentation at: &lt;&lt;https://github.com/hashicorp/consul-template&gt;&gt;.</p> <h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2015 Steven Armstrong. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>

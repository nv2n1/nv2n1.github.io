---
title: "cdist-type__consul_agent(7)"
name: "cdist-type__consul_agent"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__consul_agent/"
description: "cdist-type__consul_agent – Manage the consul agent"
---

<p>cdist-type__consul_agent – Manage the consul agent</p> <h2>DESCRIPTION</h2>
<p>Configure and manage the consul agent.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>acl-datacenter</b></dt> 
<dd>only used by servers. This designates the datacenter which is authoritative for ACL information.</dd> 
<dt><b>acl-default-policy</b></dt> 
<dd>either &quot;allow&quot; or &quot;deny&quot;; defaults to &quot;allow&quot;. The default policy controls the behavior of a token when there is no matching rule.</dd> 
<dt><b>acl-down-policy</b></dt> 
<dd>either &quot;allow&quot;, &quot;deny&quot; or &quot;extend-cache&quot;; &quot;extend-cache&quot; is the default.</dd> 
<dt><b>acl-master-token</b></dt> 
<dd>only used for servers in the acl_datacenter. This token will be created with management-level permissions if it does not exist. It allows operators to bootstrap the ACL system with a token ID that is well-known.</dd> 
<dt><b>acl-token</b></dt> 
<dd>when provided, the agent will use this token when making requests to the Consul servers.</dd> 
<dt><b>acl-ttl</b></dt> 
<dd>used to control Time-To-Live caching of ACLs.</dd> 
<dt><b>bind-addr</b></dt> 
<dd>sets the bind address for cluster communication</dd> 
<dt><b>bootstrap-expect</b></dt> 
<dd>sets server to expect bootstrap mode</dd> 
<dt><b>ca-file-source</b></dt> 
<dd>path to a PEM encoded certificate authority file which will be uploaded and configure using the ca_file config option.</dd> 
<dt><b>cert-file-source</b></dt> 
<dd>path to a PEM encoded certificate file which will be uploaded and configure using the cert_file config option.</dd> 
<dt><b>client-addr</b></dt> 
<dd>sets the address to bind for client access</dd> 
<dt><b>datacenter</b></dt> 
<dd>datacenter of the agent</dd> 
<dt><b>encrypt</b></dt> 
<dd>provides the gossip encryption key</dd> 
<dt><b>group</b></dt> 
<dd>the primary group for the agent</dd> 
<dt><b>json-config</b></dt> 
<dd>path to a partial json config file without leading { and trailing }. If json-config is '-' (dash), take what was written to stdin as the file content.</dd> 
<dt><b>key-file-source</b></dt> 
<dd>path to a PEM encoded private key file which will be uploaded and configure using the key_file config option.</dd> 
<dt><b>node-name</b></dt> 
<dd>name of this node. Must be unique in the cluster</dd> 
<dt><b>retry-join</b></dt> 
<dd>address to attempt joining every retry_interval until at least one join works. Can be specified multiple times.</dd> 
<dt><b>user</b></dt> 
<dd>the user to run the agent as</dd> 
<dt><b>state</b></dt> 
<dd>if the agent is 'present' or 'absent'. Defaults to 'present'. Currently state=absent is not working due to some dependency issues.</dd>
</dl><h2>BOOLEAN PARAMETERS</h2> <dl> 
<dt><b>disable-remote-exec</b></dt> 
<dd>disables support for remote execution. When set to true, the agent will ignore any incoming remote exec requests.</dd> 
<dt><b>disable-update-check</b></dt> 
<dd>disables automatic checking for security bulletins and new version releases</dd> 
<dt><b>leave-on-terminate</b></dt> 
<dd>gracefully leave cluster on SIGTERM</dd> 
<dt><b>rejoin-after-leave</b></dt> 
<dd>rejoin the cluster using the previous state after leaving</dd> 
<dt><b>server</b></dt> 
<dd>used to control if an agent is in server or client mode</dd> 
<dt><b>enable-syslog</b></dt> 
<dd>enables logging to syslog</dd> 
<dt><b>verify-incoming</b></dt> 
<dd>enforce the use of TLS and verify a client's authenticity on incoming connections</dd> 
<dt><b>verify-outgoing</b></dt> 
<dd>enforce the use of TLS and verify the peers authenticity on outgoing connections</dd> 
<dt><b>use-distribution-package</b></dt> 
<dd>uses distribution package instead of upstream binary</dd>
</dl><h2>EXAMPLES</h2> 
<pre># configure as server, bootstrap and rejoin
hostname=&quot;$(cat &quot;$__global/explorer/hostname&quot;)&quot;
__consul_agent \
   --datacenter dc1 \
   --node-name &quot;${hostname%%.*}&quot; \
   --disable-update-check \
   --server \
   --rejoin-after-leave \
   --bootstrap-expect 3 \
   --retry-join consul-01 \
   --retry-join consul-02 \
   --retry-join consul-03
# configure as server, bootstrap and rejoin with ssl support
hostname=&quot;$(cat &quot;$__global/explorer/hostname&quot;)&quot;
__consul_agent \
   --datacenter dc1 \
   --node-name &quot;${hostname%%.*}&quot; \
   --disable-update-check \
   --server \
   --rejoin-after-leave \
   --bootstrap-expect 3 \
   --retry-join consul-01 \
   --retry-join consul-02 \
   --retry-join consul-03 \
   --ca-file-source /path/to/ca.pem \
   --cert-file-source /path/to/cert.pem \
   --key-file-source /path/to/key.pem \
   --verify-incoming \
   --verify-outgoing
# configure as client and try joining existing cluster
__consul_agent \
   --datacenter dc1 \
   --node-name &quot;${hostname%%.*}&quot; \
   --disable-update-check \
   --retry-join consul-01 \
   --retry-join consul-02 \
   --retry-join consul-03
</pre>
<h2>SEE ALSO</h2>
<p>consul documentation at: &lt;&lt;http://www.consul.io/docs/agent/options.html&gt;&gt;.</p> <h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2015 Steven Armstrong. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>

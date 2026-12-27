---
title: "containers-certs.d(5)"
name: "containers-certs-d"
section: "5"
letter: "c"
url: "/docs/linux/man/5-containers-certs-d/"
description: "containers-certs.d – Directory for storing custom container-registry TLS configurations"
---

<p>containers-certs.d – Directory for storing custom container-registry TLS configurations</p>

 <h2>DESCRIPTION</h2>
<p>A custom TLS configuration for a container registry can be configured by creating a directory under <b>$HOME/.config/containers/certs.d</b> or <b>/etc/containers/certs.d</b>. The name of the directory must correspond to the <b>host</b>[<b>:port</b>] of the registry (e.g., <b>my-registry.com:5000</b>).</p>

<p>The port part presence / absence must precisely match the port usage in image references, e.g. to affect <b>podman pull registry.example/foo</b>, use a directory named <b>registry.example</b>, not <b>registry.example:443</b>. <b>registry.example:443</b> would affect <b>podman pull registry.example:443/foo</b>.</p>
 <h2>Directory Structure</h2>
<p>A certs directory can contain one or more files with the following extensions:</p>
<ul> <li><b>*.crt</b> files with this extensions will be interpreted as CA certificates</li> <li><b>*.cert</b> files with this extensions will be interpreted as client certificates</li> <li><b>*.key</b> files with this extensions will be interpreted as client keys  </li>
</ul>
<p>Note that the client certificate-key pair will be selected by the file name (e.g., <b>client.{cert,key}</b>). An exemplary setup for a registry running at <b>my-registry.com:5000</b> may look as follows:</p>

<pre>/etc/containers/certs.d/    &lt;- Certificate directory
└── my-registry.com:5000    &lt;- Hostname[:port]
   ├── client.cert          &lt;- Client certificate
   ├── client.key           &lt;- Client key
   └── ca.crt               &lt;- Certificate authority that signed the registry certificate
</pre>

 <h2>HISTORY</h2>
<p>Feb 2019, Originally compiled by Valentin Rothberg rothberg@redhat.com ⟨mailto:rothberg@redhat.com⟩</p>

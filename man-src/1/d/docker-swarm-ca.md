---

title: "docker-swarm-ca(1)"
name: "docker-swarm-ca"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-swarm-ca/"
description: "docker-swarm-ca – Display and rotate the root CA"
---

<p>docker-swarm-ca – Display and rotate the root CA</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker swarm ca [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Display and rotate the root CA</p>

 <h2>OPTIONS</h2>
<p><b>--ca-cert</b>= 	Path to the PEM-formatted root CA certificate to use for the new cluster</p>

<p><b>--ca-key</b>= 	Path to the PEM-formatted root CA key to use for the new cluster</p>

<p><b>--cert-expiry</b>=2160h0m0s 	Validity period for node certificates (ns|us|ms|s|m|h)</p>

<p><b>-d</b>, <b>--detach</b>[=false] 	Exit immediately instead of waiting for the root rotation to converge</p>

<p><b>--external-ca</b>= 	Specifications of one or more certificate signing endpoints</p>

<p><b>-q</b>, <b>--quiet</b>[=false] 	Suppress progress output</p>

<p><b>--rotate</b>[=false] 	Rotate the swarm CA - if no certificate or key are provided, new ones will be generated</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-swarm/">docker-swarm</a>(1)</b></p>

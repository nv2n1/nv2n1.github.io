---
title: "mini-buildd-self-signed-certificate(8)"
name: "mini-buildd-self-signed-certificate"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mini-buildd-self-signed-certificate/"
description: "mini-buildd-self-signed-certificate – Helper to manage a self-signed key pair to encrypt mini-buildd."
---

<p>mini-buildd-self-signed-certificate – Helper to manage a self-signed key pair to encrypt mini-buildd.</p> <h2>SYNOPSIS</h2>
<pre><code>mini-buildd-self-signed-certificate status|create|remove [&lt;cn&gt; [&lt;name&gt;]]</code></pre><h2>DESCRIPTION</h2>
<p>Helper to manage a self-signed key pair to encrypt mini-buildd.</p>
<p>- &lt;cn&gt; defaults to current fully qualified host name.</p>
<p>- &lt;name&gt; defaults to 'mini-buildd'.</p>
<p>Key/cert files we manage:</p>
<p>- <i>/etc/ssl/mini-buildd/private/mini-buildd.key</i></p>
<p>- <i>/etc/ssl/mini-buildd/certs/mini-buildd.crt</i></p>

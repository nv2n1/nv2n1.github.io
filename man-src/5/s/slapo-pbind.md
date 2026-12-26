---
title: "slapo-pbind(5)"
name: "slapo-pbind"
section: "5"
letter: "s"
url: "/docs/linux/man/5-slapo-pbind/"
description: "slapo-pbind – proxy bind overlay to slapd"
---

<p>slapo-pbind – proxy bind overlay to slapd</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/ldap/slapd.conf</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pbind</b> overlay to <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) forwards Simple Binds on a local database to a remote LDAP server instead of processing them locally. The remote connection is managed using an instance of the ldap backend.</p>

<p>The <b>pbind</b> overlay uses a subset of the <i>ldap</i> backend's config directives. They are described in more detail in <b><a href="/docs/linux/man/5-slapd-ldap/">slapd-ldap</a></b>(5).</p>
<p>Note: this overlay is built into the <i>ldap</i> backend; it is not a separate module.</p>

<dl> 
<dt><b>overlay pbind</b></dt> 
<dd>This directive adds the proxy bind overlay to the current backend. The proxy bind overlay may be used with any backend, but it is mainly intended for use with local storage backends.  </dd> 
<dt><b>uri &lt;ldapurl&gt;</b></dt> 
<dd>LDAP server to use.  </dd> 
<dt><b>tls &lt;TLS parameters&gt;</b></dt> 
<dd>Specify the use of TLS.  </dd> 
<dt><b>network-timeout &lt;time&gt;</b></dt> 
<dd>Set the network timeout.  </dd> 
<dt><b>quarantine &lt;quarantine parameters&gt;</b></dt> 
<dd>Turns on quarantine of URIs that returned <i>LDAP_UNAVAILABLE</i>.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/ldap/slapd.conf</dt> 
<dd>default slapd configuration file</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5), <b><a href="/docs/linux/man/5-slapd-config/">slapd-config</a></b>(5), <b><a href="/docs/linux/man/5-slapd-ldap/">slapd-ldap</a></b>(5), <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8).</p> <h2>AUTHOR</h2>
<p>Howard Chu</p>

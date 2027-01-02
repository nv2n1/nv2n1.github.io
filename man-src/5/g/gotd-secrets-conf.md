---
title: "gotd-secrets.conf(5)"
name: "gotd-secrets-conf"
section: "5"
letter: "g"
url: "/docs/linux/man/5-gotd-secrets-conf/"
description: "gotd-secrets.conf – gotd secrets file"
---

<p><code>gotd-secrets.conf</code> – gotd secrets file</p> <h2>DESCRIPTION</h2>
<p><code>gotd-secrets.conf</code> contains authentication credentials for use with gotd(8) notifications. This file must be owned by the root user and must not be readable by any other users.</p>
<p>The file format is line-based, with one entry per line. Comments can appear at the start of a line using a hash mark (‘#’), and extend to the end of the line. Empty lines are ignored.</p>
<p>Each entry consists of whitespace-separated tokens and defines a set of credentials. Any credential parameters containing whitespace should be surrounded by single or double quotes.</p>
<p>Each set of credentials must be given a <var>label</var> which can be used to refer to credentials in gotd.conf(5). This <var>label</var> must be unique among all credentials of the same type.</p>
<p>The supported credential types and their parameters are:</p>
<dl> 
<dt><code>auth</code> <var>label</var> <code>user</code> <var>user</var> <code>password</code> <var>password</var></dt> 
<dd>The <code>auth</code> type represents HTTP Basic Authentication credentials consisting of a <var>user</var> and a <var>password</var>.</dd> 
<dt><code>hmac</code> <var>label</var> <var>secret</var></dt> 
<dd>The <code>hmac</code> type represents shared secrets for use with HMAC signatures of HTTP request bodies. A suitable <var>secret</var> can be generated with openssl(1) as follows:  <p><code>$ openssl rand -base64 32</code></p> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/gotd-secrets.conf</dt> 
<dd>Location of the <code>gotd-secrets.conf</code> configuration file.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Define credentials for HTTP basic authentication and HMAC signatures:</p> <pre># /etc/gotd-secrets.conf
auth mochi user &quot;flan&quot; password &quot;super-strong-password!&quot;
hmac hacker q0tcl8QhjYs7U75MW/2rwB30CpdbAhONkfLGxFHm/+8=</pre> <p>These credentials can be referenced in gotd.conf(5) as follows:</p> <pre># /etc/gotd.conf
repository &quot;openbsd/src&quot; {
	path &quot;/var/git/src.git&quot;
	permit rw :hackers

	notify {
		url https://example.com/ci/ auth mochi hmac hacker
	}
}</pre> <h2>SEE ALSO</h2>
<p>got(1), gotsh(1), gotd.conf(5), gotd(8)</p>

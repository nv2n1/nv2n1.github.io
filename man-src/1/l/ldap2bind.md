---
title: "ldap2bind(1)"
name: "ldap2bind"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldap2bind/"
description: "ldap2bind – update bind's DNS zones from LDAP"
---

<p>ldap2bind – update bind's DNS zones from LDAP</p> <h2>SYNOPSIS</h2>
<pre><code>ldap2bind</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ldap2bind</b> program converts DNS zones from LDAP to bind zone configuration files and reloads these zones. It uses <b><a href="/docs/linux/man/1-ldap2zone/">ldap2zone</a></b>(1) to do the conversion.</p>
<p>The script takes no options, but some variables are defined and can be modified using <i>/etc/default/ldap2zone</i>. An example of this file is provided in <i>/usr/share/doc/ldap2zone/examples/</i>.</p>
<p>Usually <b>ldap2bind</b> is called from a cron job that updates the zones regularly from LDAP.</p> <h2>Notes</h2>
<p>The file <i>named.conf.ldap2zone</i> must exist in bind's configuration directory and has to be included in bind's configuration. This is usually done by including it in <i>named.conf.local</i>.</p> <h2>EXIT STATUS</h2>
<p><b>ldap2bind</b> returns 0 on success, 1 on failures.</p> <h2>FILES</h2>
<pre><i>/etc/default/ldap2zone</i>	configuration variables
<i>/etc/bind/named.conf.ldap2zone</i>	zones extracted from LDAP</pre> <h2>AUTHOR</h2>
<p>This manual page has been written by Andreas B. Mundt &lt;andi.mundt@web.de&gt; for the Debian Project (but may be used by others).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ldap2zone/">ldap2zone</a></b>(1).</p>

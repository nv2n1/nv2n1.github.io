---
title: "verify_krb5_conf(8)"
name: "verify_krb5_conf"
section: "8"
letter: "v"
url: "/docs/linux/man/8-verify_krb5_conf/"
description: "verify_krb5_conf – checks krb5.conf for obvious errors"
---

<p><code>verify_krb5_conf</code> – checks krb5.conf for obvious errors</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>verify_krb5_conf</code></td> <td><var>[config-file]</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>verify_krb5_conf</code> reads the configuration file krb5.conf, or the file given on the command line, parses it, checking verifying that the syntax is not correctly wrong.</p>
<p>If the file is syntactically correct, <code>verify_krb5_conf</code> tries to verify that the contents of the file is of relevant nature.</p> <h2>ENVIRONMENT</h2>
<p><code>KRB5_CONFIG</code> points to the configuration file to read.</p> <h2>FILES</h2>
<dl> 
<dt>/etc/krb5.conf</dt> 
<dd>Kerberos 5 configuration file</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>Possible output from <code>verify_krb5_conf</code> include:</p>
<dl> 
<dt>&lt;path&gt;: failed to parse &lt;something&gt; as size/time/number/boolean</dt> 
<dd>Usually means that &lt;something&gt; is misspelled, or that it contains weird characters. The parsing done by <code>verify_krb5_conf</code> is more strict than the one performed by libkrb5, so strings that work in real life might be reported as bad.</dd> 
<dt>&lt;path&gt;: host not found (&lt;hostname&gt;)</dt> 
<dd>Means that &lt;path&gt; is supposed to point to a host, but it can't be recognised as one.</dd> 
<dt>&lt;path&gt;: unknown or wrong type</dt> 
<dd>Means that &lt;path&gt; is either a string when it should be a list, vice versa, or just that <code>verify_krb5_conf</code> is confused.</dd> 
<dt>&lt;path&gt;: unknown entry</dt> 
<dd>Means that &lt;string&gt; is not known by <code>verify_krb5_conf</code>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-krb5-conf/">krb5.conf</a>(5)</p> <h2>BUGS</h2>
<p>Since each application can put almost anything in the config file, it's hard to come up with a watertight verification process. Most of the default settings are sanity checked, but this does not mean that every problem is discovered, or that everything that is reported as a possible problem actually is one. This tool should thus be used with some care.</p>
<p>It should warn about obsolete data, or bad practice, but currently doesn't.</p>

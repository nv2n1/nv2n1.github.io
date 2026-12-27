---
title: "slapo-lastbind(5)"
name: "slapo-lastbind"
section: "5"
letter: "s"
url: "/docs/linux/man/5-slapo-lastbind/"
description: "slapo-lastbind – lastbind overlay to slapd"
---

<p>slapo-lastbind – lastbind overlay to slapd</p> <h2>SYNOPSIS</h2>
<pre><code>ETCDIR/slapd.conf</code></pre><h2>DESCRIPTION</h2>
<p>The <b>lastbind</b> overlay to <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) allows recording the timestamp of the last successful bind to entries in the directory, in the <b>authTimestamp</b> attribute. The overlay can be configured to update this timestamp only if it is older than a given value, thus avoiding large numbers of write operations penalizing performance. One sample use for this overlay would be to detect unused accounts.</p>
<p>Now that OpenLDAP has native support for most of this functionality, you should consider storing the value in pwdLastSuccess to better interact with the Behera Password Policy draft 10.</p>
 <h2>CONFIGURATION</h2>
<p>The config directives that are specific to the <b>lastbind</b> overlay must be prefixed by <b>lastbind-</b>, to avoid potential conflicts with directives specific to the underlying database or to other stacked overlays.</p>

<dl> 
<dt><b>overlay lastbind</b></dt> 
<dd>This directive adds the <b>lastbind</b> overlay to the current database, see <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5) for details.  </dd>
</dl>
<p>This <b>slapd.conf</b> configuration option is defined for the lastbind overlay. It must appear after the <b>overlay</b> directive:</p>
<dl> 
<dt><b>lastbind-precision &lt;seconds&gt;</b></dt> 
<dd>The value <b>&lt;seconds&gt;</b> is the number of seconds after which to update the <b>authTimestamp</b> attribute in an entry. If the existing value of <b>authTimestamp</b> is less than <b>&lt;seconds&gt;</b> old, it will not be changed. If this configuration option is omitted, the <b>authTimestamp</b> attribute is updated on each successful bind operation.</dd> 
<dt><b>lastbind_forward_updates</b></dt> 
<dd>Specify that updates of the authTimestamp attribute on a consumer should be forwarded to a provider instead of being written directly into the consumer's local database. This setting is only useful on a replication consumer, and also requires the <b>updateref</b> setting and <b>chain</b> overlay to be appropriately configured.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>This example configures the <b>lastbind</b> overlay to store <b>authTimestamp</b> in all entries in a database, with a 1 week precision. Add the following to <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5):</p>

<pre>    database &lt;database&gt;
    # ...
    overlay lastbind
    lastbind-precision 604800</pre>
<p><b>slapd</b> must also load <b>lastbind.la,</b> if compiled as a run-time module;</p>
 <h2>FILES</h2>
<dl> 
<dt>ETCDIR/slapd.conf</dt> 
<dd>default slapd configuration file</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5), <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8).</p>
<p>IETF LDAP password policy proposal by P. Behera, L. Poitou and J. Sermersheim: documented in IETF document &quot;draft-behera-ldap-password-policy-10.txt&quot;.</p>
<p>The <b>slapo-lastbind</b>(5) overlay supports dynamic configuration via <b>back-config.</b></p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This module was written in 2009 by Jonathan Clarke. It is loosely derived from the password policy overlay.</p>

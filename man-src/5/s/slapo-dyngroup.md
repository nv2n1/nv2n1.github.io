---
title: "slapo-dyngroup(5)"
name: "slapo-dyngroup"
section: "5"
letter: "s"
url: "/docs/linux/man/5-slapo-dyngroup/"
description: "slapo-dyngroup – Dynamic Group overlay to slapd"
---

<p>slapo-dyngroup – Dynamic Group overlay to slapd</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/ldap/slapd.conf</code></pre><h2>DESCRIPTION</h2>
<p>The Dynamic Group overlay allows clients to use LDAP Compare operations to test the membership of a dynamic group the same way they would check against a static group. Compare operations targeting a group's static member attribute will be intercepted and tested against the configured dynamic group's URL attribute.</p>
<p>Note that this intercept only happens if the actual Compare operation does not return a LDAP_COMPARE_TRUE result. So if a group has both static and dynamic members, the static member list will be checked first.</p> <h2>CONFIGURATION</h2>
<p>This <b>slapd.conf</b> option applies to the Dynamic Group overlay. It should appear after the <b>overlay</b> directive.</p>
<dl> 
<dt><b>attrpair &lt;memberAttr&gt; &lt;URLattr&gt;</b></dt> 
<dd>Specify the attributes to be compared. A compare operation on the <i>memberAttr</i> will cause the <i>URLattr</i> to be evaluated for the result.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>  database mdb
  ...
  overlay dyngroup
  attrpair member memberURL</pre> <h2>FILES</h2>
<dl> 
<dt>/etc/ldap/slapd.conf</dt> 
<dd>default slapd configuration file</dd>
</dl> <h2>BACKWARD COMPATIBILITY</h2>
<p>The dyngroup overlay has been reworked with the 2.5 release to use a consistent namespace as with other overlays. As a side-effect the following cn=config parameters are deprecated and will be removed in a future release: <b>olcDGAttrPair</b> is replaced with olcDynGroupAttrPair <b>olcDGConfig</b> is replaced with olcDynGroupConfig</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5), <b><a href="/docs/linux/man/5-slapd-config/">slapd-config</a></b>(5).</p> <h2>AUTHOR</h2>
<p>Howard Chu</p>

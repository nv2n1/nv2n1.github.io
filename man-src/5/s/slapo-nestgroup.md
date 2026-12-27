---
title: "slapo-nestgroup(5)"
name: "slapo-nestgroup"
section: "5"
letter: "s"
url: "/docs/linux/man/5-slapo-nestgroup/"
description: "slapo-nestgroup – Nested Group overlay to slapd"
---

<p>slapo-nestgroup – Nested Group overlay to slapd</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/ldap/slapd.conf</code></pre><h2>DESCRIPTION</h2>
<p>The <b>nestgroup</b> overlay to <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) supports evaluation of nested groups in Search operations. Support consists of four possible features: inclusion of parent groups when searching with (member=) filters, inclusion of child groups when searching with (memberOf=) filters, expansion of child groups when returning member attributes, and expansion of parent groups when returning memberOf attributes. Each of these features may be enabled independently. By default, no features are enabled, so this overlay does nothing unless explicitly enabled.</p>
 <h2>CONFIGURATION</h2>
<p>The config directives that are specific to the <b>nestgroup</b> overlay must be prefixed by <b>nestgroup-</b>, to avoid potential conflicts with directives specific to the underlying database or to other stacked overlays.</p>

<dl> 
<dt><b>overlay nestgroup</b></dt> 
<dd>This directive adds the nestgroup overlay to the current database; see <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5) for details.  </dd>
</dl>
<p>The following <b>slapd.conf</b> configuration options are defined for the nestgroup overlay.</p>

<dl> 
<dt><b>nestgroup-member</b><i> &lt;member-ad&gt;</i></dt> 
<dd>The value <i>&lt;member-ad&gt;</i> is the name of the attribute that contains the names of the members in the group objects; it must be DN-valued. It defaults to <i>member</i>.  </dd> 
<dt><b>nestgroup-memberof</b><i> &lt;memberof-ad&gt;</i></dt> 
<dd>The value <i>&lt;memberof-ad&gt;</i> is the name of the attribute that contains the names of the groups an entry is member of; it must be DN-valued. It defaults to <i>memberOf</i>.  </dd> 
<dt><b>nestgroup-base</b><i> &lt;dn&gt;</i></dt> 
<dd>The value <i>&lt;dn&gt;</i> specifies a subtree that contains group entries in the DIT. This may be specified multiple times for multiple distinct subtrees. It has no default and the overlay does no processing unless it is explicitly configured.  </dd> 
<dt><b>nestgroup-flags {</b><i>member-filter</i><b>, </b><i>memberof-filter</i><b>, </b><i>member-values</i><b>, </b><i>memberof-values</i><b>}</b></dt> 
<dd>This option specifies which features to enable in the overlay. By default, nothing is enabled and the overlay is a no-op.  </dd>
</dl>
<p>The nestgroup overlay may be used with any backend that provides standard search functionality.</p>
 <h2>FILES</h2>
<dl> 
<dt>/etc/ldap/slapd.conf</dt> 
<dd>default slapd configuration file</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-slapo-dynlist/">slapo-dynlist</a></b>(5), <b><a href="/docs/linux/man/5-slapo-memberof/">slapo-memberof</a></b>(5), <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5), <b><a href="/docs/linux/man/5-slapd-config/">slapd-config</a></b>(5), <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8). The <b>slapo-nestgroup</b>(5) overlay supports dynamic configuration via <b>back-config</b>.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This module was written in 2024 by Howard Chu of Symas Corporation.</p>

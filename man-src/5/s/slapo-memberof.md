---
title: "slapo-memberof(5)"
name: "slapo-memberof"
section: "5"
letter: "s"
url: "/docs/linux/man/5-slapo-memberof/"
description: "slapo-memberof – Reverse Group Membership overlay to slapd"
---

<p>slapo-memberof – Reverse Group Membership overlay to slapd</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/ldap/slapd.conf</code></pre><h2>DESCRIPTION</h2>
<p>The <b>memberof</b> overlay to <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) allows automatic reverse group membership maintenance. Any time a group entry is modified, its members are modified as appropriate in order to keep a DN-valued &quot;is member of&quot; attribute updated with the DN of the group.</p>
<p>Note that the <b>dynlist</b> overlay can also provide this functionality and may be suitable for less demanding environments.</p>
 <h2>CONFIGURATION</h2>
<p>The config directives that are specific to the <b>memberof</b> overlay must be prefixed by <b>memberof-</b>, to avoid potential conflicts with directives specific to the underlying database or to other stacked overlays.</p>

<dl> 
<dt><b>overlay memberof</b></dt> 
<dd>This directive adds the memberof overlay to the current database; see <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5) for details.  </dd>
</dl>
<p>The following <b>slapd.conf</b> configuration options are defined for the memberof overlay.</p>

<dl> 
<dt><b>memberof-group-oc</b><i> &lt;group-oc&gt;</i></dt> 
<dd>The value <i>&lt;group-oc&gt;</i> is the name of the objectClass that triggers the reverse group membership update. It defaults to <i>groupOfNames</i>.  </dd> 
<dt><b>memberof-member-ad</b><i> &lt;member-ad&gt;</i></dt> 
<dd>The value <i>&lt;member-ad&gt;</i> is the name of the attribute that contains the names of the members in the group objects; it must be DN-valued. It defaults to <i>member</i>.  </dd> 
<dt><b>memberof-memberof-ad</b><i> &lt;memberof-ad&gt;</i></dt> 
<dd>The value <i>&lt;memberof-ad&gt;</i> is the name of the attribute that contains the names of the groups an entry is member of; it must be DN-valued. Its contents are automatically updated by the overlay. It defaults to <i>memberOf</i>.  </dd> 
<dt><b>memberof-dn</b><i> &lt;dn&gt;</i></dt> 
<dd>The value <i>&lt;dn&gt;</i> contains the DN that is used as <i>modifiersName</i> for internal modifications performed to update the reverse group membership. It defaults to the <i>rootdn</i> of the underlying database.  </dd> 
<dt><b>memberof-dangling {</b><i>ignore</i><b>, </b><i>drop</i><b>, </b><i>error</i><b>}</b></dt> 
<dd>This option determines the behavior of the overlay when, during a modification, it encounters dangling references. The default is <i>ignore</i>, which may leave dangling references. Other options are <i>drop</i>, which discards those modifications that would result in dangling references, and <i>error</i>, which causes modifications that would result in dangling references to fail.  </dd> 
<dt><b>memberof-dangling-error</b><i> &lt;error-code&gt;</i></dt> 
<dd>If <b>memberof-dangling</b> is set to <i>error</i>, this configuration parameter can be used to modify the response code returned in case of violation. It defaults to &quot;constraint violation&quot;, but other implementations are known to return &quot;no such object&quot; instead.  </dd> 
<dt><b>memberof-refint {</b><i>true</i><b>|</b><i>FALSE</i><b>}</b></dt> 
<dd>This option determines whether the overlay will try to preserve referential integrity or not. If set to <i>TRUE</i>, when an entry containing values of the &quot;is member of&quot; attribute is modified, the corresponding groups are modified as well. Note that while this overlay handles renames of individual groups and members, it doesn't handle changes due to subtree renames. For referential integrity on subtree renames the <b><a href="/docs/linux/man/5-slapo-refint/">slapo-refint</a></b>(5) overlay should also be used.  </dd> 
<dt><b>memberof-addcheck {</b><i>true</i><b>|</b><i>FALSE</i><b>}</b></dt> 
<dd>This option determines whether the overlay will check newly added entries for membership in any existing groups. This check is useful if populated groups are created in the directory before the entries they reference. The situation often occurs during replication, which may replicate entries in random order. If set to <i>TRUE</i>, every Add operation will search for groups referencing the added entry and populate its memberof attribute with the group DNs. Note that <b>memberof-dangling</b> must be left on its default setting of <i>ignore</i> for this option to work.  </dd>
</dl>
<p>The memberof overlay may be used with any backend that provides full read-write functionality, but it is mainly intended for use with local storage backends. The maintenance operations it performs are internal to the server on which the overlay is configured and are never replicated. Consumer servers should be configured with their own instances of the memberOf overlay if it is desired to maintain these memberOf attributes on the consumers. Consumers must also be configured to exclude the <i>memberof</i> attribute from replication. (See the <b>exattrs</b> option in the consumer configuration.)</p>
 <h2>FILES</h2>
<dl> 
<dt>/etc/ldap/slapd.conf</dt> 
<dd>default slapd configuration file</dd>
</dl> <h2>BACKWARD COMPATIBILITY</h2>
<p>The memberof overlay has been reworked with the 2.5 release to use a consistent namespace as with other overlays. As a side-effect the following cn=config parameters are deprecated and will be removed in a future release: <b>olcMemberOf</b> is replaced with olcMemberOfConfig</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-slapo-dynlist/">slapo-dynlist</a></b>(5), <b><a href="/docs/linux/man/5-slapo-refint/">slapo-refint</a></b>(5), <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5), <b><a href="/docs/linux/man/5-slapd-config/">slapd-config</a></b>(5), <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8). The <b><a href="/docs/linux/man/5-slapo-memberof/">slapo-memberof</a></b>(5) overlay supports dynamic configuration via <b>back-config</b>.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This module was written in 2005 by Pierangelo Masarati for SysNet s.n.c.</p>

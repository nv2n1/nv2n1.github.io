---
title: "slapo-autogroup(5)"
name: "slapo-autogroup"
section: "5"
letter: "s"
url: "/docs/linux/man/5-slapo-autogroup/"
description: "slapo-autogroup – automatic updates of group memberships which meet the requirements of any filter contained in the group definition."
---

<p>slapo-autogroup – automatic updates of group memberships which meet the requirements of any filter contained in the group definition.</p> <h2>SYNOPSIS</h2>
<pre><code>In slapd.conf:
...
include ETCDIR/schema/dyngroup.schema
...
moduleload autogroup.so
...
database ...
...
overlay autogroup
autogroup-attrset groupOfURLs memberURL member</code></pre><h2>DESCRIPTION</h2>
<p>The <b>autogroup</b> overlay to <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) allows automated updates of group memberships which meet the requirements of any filter contained in the group definition. The filters are built from LDAP URI-valued attributes. Any time an object is added/deleted/updated, it is tested for compliance with the filters, and its membership is accordingly updated. For searches and compares, it behaves like a static group. If the attribute part of the URI is filled, the group entry is populated by the values of this attribute in the entries resulting from the search.</p>
<p>Note that filters that use attributes that are themselves dynamically computed may not work consistently, and should be avoided.</p> <h2>CONFIGURATION</h2>
<p>Either <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5) or the cn=config methodology of <b><a href="/docs/linux/man/5-slapd-config/">slapd-config</a></b>(5) may be used for configuring autogroup. Both syntaxes are provided here for convenience:</p>
<dl> 
<dt><b>autogroup-attrset &lt;group-oc&gt; &lt;URL-ad&gt; &lt;member-ad&gt;</b></dt> 
 
<dt><b>olcAutoGroupAttrSet: &lt;group-oc&gt; &lt;URL-ad&gt; &lt;member-ad&gt;</b></dt> 
<dd>This defines the objectclass-attribute-URI mappings defining the automatically managed groups, and may appear multiple times. <p>The value &lt;group-oc&gt; is the name of the objectClass that represents the group.</p> <p>The value &lt;URL-ad&gt; is the name of the attributeDescription that contains the URI that is converted to the filters. If no URI is present, there will be no members in that group. It must be a subtype of labeledURI.</p> <p>The value &lt;member-ad&gt; is the name of the attributeDescription that specifies the member attribute. User modification of this attribute is disabled for consistency.</p> </dd> 
<dt><b>autogroup-memberof-ad &lt;memberof-ad&gt;</b></dt> 
 
<dt><b>olcAutoGroupMemberOfAd &lt;memberof-ad&gt;</b></dt> 
<dd>This defines the attribute that is used by the memberOf overlay to store the names of groups that an entry is member of; it must be DN-valued. It should be set to the same value as memberof-memberof-ad. It defaults to 'memberOf'.</dd>
</dl> <h2>EXAMPLES</h2>
<p>As above in SYNOPSIS, or with memberof:</p>
<p> <br/> ... <br/> include ETCDIR/schema/dyngroup.schema <br/> include ETCDIR/schema/memberof.schema <br/> ... <br/> moduleload autogroup.so <br/> moduleload memberof.so <br/> ... <br/> database ... <br/> ... <br/> overlay memberof <br/> memberof-memberof-ad foo <br/> ... <br/> overlay autogroup <br/> autogroup-attrset groupOfURLs memberURL member <br/> autogroup-memberof-ad foo</p> <h2>CAVEATS</h2>
<p>As with static groups, update operations on groups with a large number of members may be slow. If the attribute part of the URI is specified, modify and delete operations are more difficult to handle. In these cases the overlay will try to detect if groups have been modified and then simply refresh them. This can cause performance hits if the search specified by the URI deals with a significant number of entries.</p> <h2>BACKWARD COMPATIBILITY</h2>
<p>The autogroup overlay has been reworked with the 2.5 release to use a consistent namespace as with other overlays. As a side-effect the following cn=config parameters are deprecated and will be removed in a future release:</p>
<dl> 
<dt>•</dt> 
<dd><b>olcAGattrSet</b> is replaced with olcAutoGroupAttrSet</dd> 
<dt>•</dt> 
<dd><b>olcAGmemberOfAd</b> is replaced with olcAutoGroupMemberOfAd</dd> 
<dt>•</dt> 
<dd><b>olcAutomaticGroups</b> is replaced with olcAutoGroupConfig</dd>
</dl> <h2>ACKNOWLEDGEMENTS</h2>
<p>This module was originally written in 2007 by Michał Szulczyński. Further enhancements were contributed by Howard Chu, Raphael Ouazana, Norbert Pueschel, and Christian Manal. Manpage updates provided by Emily Backes.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5), <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8).</p> <h2>Copyrights</h2>
<p>Copyright 1998-2026 The OpenLDAP Foundation. Portions Copyright © 2007 Michał Szulczyński. All rights reserved.</p>

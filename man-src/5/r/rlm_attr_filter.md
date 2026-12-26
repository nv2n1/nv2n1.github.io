---
title: "rlm_attr_filter(5)"
name: "rlm_attr_filter"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rlm_attr_filter/"
description: "rlm_attr_filter – FreeRADIUS Module"
---

<p>rlm_attr_filter – FreeRADIUS Module</p> <h2>DESCRIPTION</h2>
<p>The <i>rlm_attr_filter</i> module exists for filtering certain attributes and values in received ( or transmitted ) radius packets. It gives the server a flexible framework to filter the attributes we send to or receive from home servers or NASes. This makes sense, for example, in an out-sourced dialup situation to various policy decisions, such as restricting a client to certain ranges of Idle-Timeout or Session-Timeout.</p>
<p>Filter rules are normally defined and applied on a per-realm basis, where the realm is anything that is defined and matched based on the configuration of the <i>rlm_realm</i> module. Filter rules can optionally be applied using another attribute, by editing the <i>key</i> configuration for this module.</p>
<p>In 2.0.1 and earlier versions, the &quot;accounting&quot; section filtered the Accounting-Request, even though it was documented as filtering the response. This issue has been fixed in version 2.0.2 and later versions. The &quot;preacct&quot; section may now be used to filter Accounting-Request packets. The &quot;accounting&quot; section now filters Accounting-Response packets. Administrators using &quot;attr_filter&quot; in the &quot;accounting&quot; section SHOULD move the reference to &quot;attr_filter&quot; from &quot;accounting&quot; to &quot;preacct&quot;.</p>
<p>The file that defines the attribute filtering rules follows a similar syntax to the <i>users</i> file. There are a few differences however:</p>
 <pre>    There are no check-items allowed other than the name of the key.</pre>
<pre>    There can only be a single DEFAULT entry.</pre>
<pre>The rules for each entry are parsed to top to bottom, and an
attribute must pass *all* the rules which affect it in order to
make it past the filter.  Order of the rules is important.
The operators and their purpose in defining the rules are as
follows:</pre>
<dl> 
<dt><b>=</b></dt> 
<dd> <pre>THIS OPERATOR IS NOT ALLOWED.  If used, and warning message is
printed and it is treated as ==</pre> </dd> 
<dt><b>:=</b></dt> 
<dd> <pre>Set, this attribute and value will always be placed in the
output A/V Pairs.  If the attribute exists, it is overwritten.</pre> </dd> 
<dt><b>==</b></dt> 
<dd> <pre>Equal, value must match exactly.</pre> </dd> 
<dt><b>=*</b></dt> 
<dd> <pre>Always Equal, allow all values for the specified attribute.</pre> </dd> 
<dt><b>!*</b></dt> 
<dd> <pre>Never Equal, disallow all values for the specified attribute.
( This is redundant, as any A/V Pair not explicitly permitted
will be dropped ).</pre> </dd> 
<dt><b>!=</b></dt> 
<dd> <pre>Not Equal, value must not match.</pre> </dd> 
<dt><b>&gt;=</b></dt> 
<dd> <pre>Greater Than or Equal</pre> </dd> 
<dt><b>&lt;=</b></dt> 
<dd> <pre>Less Than or Equal</pre> </dd> 
<dt><b>&gt;</b></dt> 
<dd> <pre>Greater Than</pre> </dd> 
<dt><b>&lt;</b></dt> 
<dd> <pre>Less Than</pre> </dd>
</dl>
<pre>If regular expressions are enabled the following operators are
also possible.  ( Regular Expressions are included by default
unless your system doesn't support them, which should be rare ).
The value field uses standard regular expression syntax.</pre>
<dl> 
<dt><b>=~</b></dt> 
<dd> <pre>Regular Expression Equal</pre> </dd> 
<dt><b>!~</b></dt> 
<dd> <pre>Regular Expression Not Equal</pre> </dd>
</dl>
<pre>See the default <i>/etc/freeradius/3.0/mods-config/attr_filter/</i> for working examples of
sample rule ordering and how to use the different operators.</pre> 
<p>The configuration items are:</p>
<dl> 
<dt>file</dt> 
<dd>This specifies the location of the file used to load the filter rules. This file is used to filter the accounting response, packet before it is proxied, proxy response from the home server, or our response to the NAS.</dd> 
<dt>key</dt> 
<dd>Usually %{Realm} (the default). Can also be %{User-Name}, or other attribute that exists in the request. Note that the module always keys off of attributes in the request, and NOT in any other packet.</dd> 
<dt>relaxed</dt> 
<dd>If set to 'yes', then attributes which do not match any filter rules explicitly, will also be allowed. This behaviour may be overridden for an individual filter block using the Relax-Filter check item. The default for this configuration item is 'no'.</dd>
</dl> <h2>SECTIONS</h2>
<dl> 
<dt>preacct</dt> 
<dd>Filters Accounting-Request packets.</dd> 
<dt>accounting</dt> 
<dd>Filters Accounting-Response packets.</dd> 
<dt>pre-proxy</dt> 
<dd>Filters Accounting-Request or Access-Request packets prior to proxying them.</dd> 
<dt>post-proxy</dt> 
<dd>Filters Accounting-Response, Access-Accept, Access-Reject, or Access-Challenge responses from a home server.</dd> 
<dt>authorize</dt> 
<dd>Filters Access-Request packets.</dd> 
<dt>post-auth</dt> 
<dd>Filters Access-Accept or Access-Reject packets.</dd>
</dl> <h2>FILES</h2>
<p><i>/etc/freeradius/3.0/radiusd.conf</i> <i>/etc/freeradius/3.0/mods-config/attr_filter/*</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-radiusd/">radiusd</a></b>(8), <b><a href="/docs/linux/man/5-radiusd-conf/">radiusd.conf</a></b>(5)</p> <h2>AUTHOR</h2>
<p>Chris Parker, cparker@segv.org</p>

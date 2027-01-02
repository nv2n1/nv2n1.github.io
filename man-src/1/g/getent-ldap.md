---
title: "getent.ldap(1)"
name: "getent-ldap"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getent-ldap/"
description: "getent.ldap – query information from LDAP"
---

<p>getent.ldap – query information from LDAP</p> <h2>SYNOPSIS</h2>
<pre><code>getent.ldap
[options] [DATABASE] [KEY...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>getent.ldap</b> command can be used to lookup or enumerate information from LDAP. Unlike the <b><a href="/docs/linux/man/1-getent/">getent</a></b>(1) command, this command completely bypasses the lookups configured in <i>/etc/nsswitch.conf</i> and queries the <b><a href="/docs/linux/man/8-nslcd/">nslcd</a></b>(8) daemon directly.</p>
<p><b>getent.ldap</b> tries to match the behaviour and output of <b>getent</b> and the format in the corresponding flat files as much as possible, however there are a number of differences. If multiple entries are found in LDAP that match a specific query, multiple values are printed (e.g. ethernet addresses that have multiple names, services that support multiple protocols, etc.). Also, some databases have extra options as described below.</p> <h2>OPTIONS</h2>
<p>The options that may be specified to the <b>getent.ldap</b> command are:</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display short help and exit.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Output version information and exit.</dd>
</dl> <h2>DATABASES</h2>
<p>The <i>DATABASE</i> argument may be any of the supported databases below:</p>
<dl> 
<dt><b>aliases</b></dt> 
<dd>Lists or queries email aliases. If <i>KEY</i> is given it searches for the alias by name, otherwise it returns all aliases from LDAP.</dd> 
<dt><b>ethers</b></dt> 
<dd>Lists or queries ethernet addresses. If <i>KEY</i> matches the format of an ethernet address a search by address is performed, otherwise a search by name is performed or all entries are returned if <i>KEY</i> is omitted. Unlike <b>getent</b>, <b>getent.ldapd</b> does support enumerating all ethernet addresses.</dd> 
<dt><b>group</b></dt> 
<dd>Lists or queries groups. If <i>KEY</i> is numeric, it searches for the group by group id.</dd> 
<dt><b>group.bymember</b></dt> 
<dd>The <i>KEY</i> is a user name and groups are returned for which this user is a member. The format is similar to the <b>group</b> output but the group members are left out for performance reasons.</dd> 
<dt><b>hosts</b></dt> 
<dd>List or search host names and addresses by either host name, IPv4 or IPv6 address. This returns both IPv4 and IPv6 addresses (if available).</dd> 
<dt><b>hostsv4</b></dt> 
<dd>Similar to <b>hosts</b> but any supplied IPv6 addresses are treated as host names and only IPv4 addresses are returned.</dd> 
<dt><b>hostsv6</b></dt> 
<dd>Similar to <b>hosts</b> but <i>KEY</i> is treated as an IPv6 address or a host name and only IPv6 addresses are returned.</dd> 
<dt><b>netgroup</b></dt> 
<dd>List or query netgroups and netgroup triples (host, user, domain) that are a member of the netgroup. Unlike <b>getent</b>, <b>getent.ldapd</b> does support enumerating all ethernet addresses.</dd> 
<dt><b>netgroup.norec</b></dt> 
<dd>Similar to <b>netgroup</b> except that no subsequent lookups are done to expand netgroups which are member of the supplied netgroup and the output may contain both other netgroup names and netgroup triples.</dd> 
<dt><b>networks</b></dt> 
<dd>List or query network names and addresses. <i>KEY</i> may be a network name or address. This map can return both IPv4 and IPv6 network addresses.</dd> 
<dt><b>networksv4</b></dt> 
<dd>Only return IPv4 network addresses.</dd> 
<dt><b>networksv6</b></dt> 
<dd>Only return IPv6 network addresses.</dd> 
<dt><b>passwd</b></dt> 
<dd>Enumerate or search the user account database. <i>KEY</i> may be a user name or numeric user id or be omitted to list all users.</dd> 
<dt><b>protocols</b></dt> 
<dd>Enumerate the internet protocols database.</dd> 
<dt><b>rpc</b></dt> 
<dd>List or search user readable names that map to RPC program numbers. Searching by <i>KEY</i> can be done on name or rpc program number.</dd> 
<dt><b>services</b></dt> 
<dd>List or search the mapping between names for internet services and their corresponding port numbers and protocol types. The <i>KEY</i> can be either a service name or number, followed by an optional slash and protocol name to restrict the search to only entries for the specified protocol.</dd> 
<dt><b>shadow</b></dt> 
<dd>Enumerate or search extended user account information. Note that shadow information is likely only exposed to the root user and by default <b>nslcd</b> does not expose password hashes, even to root.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-getent/">getent</a></b>(1), <b><a href="/docs/linux/man/8-nslcd/">nslcd</a></b>(8)</p> <h2>AUTHOR</h2>
<p>This manual was written by Arthur de Jong &lt;arthur@arthurdejong.org&gt;.</p> <h2>BUGS</h2>
<p>Currently, <b>getent.ldapd</b> does not correctly set an exit code. It should return the same kind of exit codes as <b>getent</b> does (e.g. for missing entries).</p>

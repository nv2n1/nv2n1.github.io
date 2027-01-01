---
title: "ktutil.heimdal(1)"
name: "ktutil-heimdal"
section: "1"
letter: "k"
url: "/docs/linux/man/1-ktutil-heimdal/"
description: "ktutil – manage Kerberos keytabs"
---

<p><code>ktutil</code> – manage Kerberos keytabs</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ktutil</code></td> <td>[<code>-k</code> <var>keytab</var> | <code>--keytab=</code><var>keytab</var>] [<code>-v</code> | <code>--verbose</code>] [<code>--version</code>] [<code>-h</code> | <code>--help</code>] <var>command</var> [<var>args</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>ktutil</code> is a program for managing keytabs. Supported options:</p>
<dl> 
<dt><code>-v</code>, <code>--verbose</code></dt> 
<dd>Verbose output.</dd>
</dl>
<p><var>command</var> can be one of the following:</p>
<dl> 
<dt>add [<code>-p</code> <var>principal</var>] [<code>--principal=</code><var>principal</var>] [<code>-V</code> <var>kvno</var>] [<code>--kvno=</code><var>kvno</var>] [<code>-e</code> <var>enctype</var>] [<code>--enctype=</code><var>enctype</var>] [<code>-w</code> <var>password</var>] [<code>--password=</code><var>password</var>] [<code>-r</code>] [<code>--random</code>] [<code>-s</code>] [<code>--no-salt</code>] [<code>-H</code>] [<code>--hex</code>]</dt> 
<dd>Adds a key to the keytab. Options that are not specified will be prompted for. This requires that you know the password or the hex key of the principal to add; if what you really want is to add a new principal to the keytab, you should consider the <var>get</var> command, which talks to the kadmin server.</dd> 
<dt>change [<code>-r</code> <var>realm</var>] [<code>--realm=</code><var>realm</var>] [<code>--a</code> <var>host</var>] [<code>--admin-server=</code><var>host</var>] [<code>--s</code> <var>port</var>] [<code>--server-port=</code><var>port</var>]</dt> 
<dd>Update one or several keys to new versions. By default, use the admin server for the realm of a keytab entry. Otherwise it will use the values specified by the options. <p>If no principals are given, all the ones in the keytab are updated.</p> </dd> 
<dt>copy <var>keytab-src</var> <var>keytab-dest</var></dt> 
<dd>Copies all the entries from <var>keytab-src</var> to <var>keytab-dest</var>.</dd> 
<dt>get [<code>-p</code> <var>admin principal</var>] [<code>--principal=</code><var>admin principal</var>] [<code>-e</code> <var>enctype</var>] [<code>--enctypes=</code><var>enctype</var>] [<code>-r</code> <var>realm</var>] [<code>--realm=</code><var>realm</var>] [<code>-a</code> <var>admin server</var>] [<code>--admin-server=</code><var>admin server</var>] [<code>-s</code> <var>server port</var>] [<code>--server-port=</code><var>server port</var>] <var>principal ...</var></dt> 
<dd>For each <var>principal</var>, generate a new key for it (creating it if it doesn't already exist), and put that key in the keytab. <p>If no <var>realm</var> is specified, the realm to operate on is taken from the first principal.</p> </dd> 
<dt>list [<code>--keys</code>] [<code>--timestamp</code>]</dt> 
<dd>List the keys stored in the keytab.</dd> 
<dt>remove [<code>-p</code> <var>principal</var>] [<code>--principal=</code><var>principal</var>] [<code>-V</code> <code>-kvno</code>] [<code>--kvno=</code><var>kvno</var>] [<code>-e</code> <code>-enctype</code>] [<code>--enctype=</code><var>enctype</var>]</dt> 
<dd>Removes the specified key or keys. Not specifying a <var>kvno</var> removes keys with any version number. Not specifying an <var>enctype</var> removes keys of any type.</dd> 
<dt>rename <var>from-principal</var> <var>to-principal</var></dt> 
<dd>Renames all entries in the keytab that match the <var>from-principal</var> to <var>to-principal</var>.</dd> 
<dt>purge [<code>--age=</code><var>age</var>]</dt> 
<dd>Removes all old versions of a key for which there is a newer version that is at least <var>age</var> (default one week) old.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-kadmin/">kadmin</a>(1)</p>

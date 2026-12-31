---
title: "kimpersonate(8)"
name: "kimpersonate"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kimpersonate/"
description: "kimpersonate – impersonate a user when there exist a keyfile or KeyFile"
---

<p><code>kimpersonate</code> – impersonate a user when there exist a keyfile or KeyFile</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>kimpersonate</code></td> <td>[<code>-s</code> <var>string</var> | <code>--ccache=</code><var>string</var>] [<code>-s</code> <var>string</var> | <code>--server=</code><var>string</var>] [<code>-c</code> <var>string</var> | <code>--client=</code><var>string</var>] [<code>-k</code> <var>string</var> | <code>--keytab=</code><var>string</var>] [<code>-5</code> | <code>--krb5</code>] [<code>-A</code> | <code>--add</code>] [<code>-R</code> | <code>--referral</code>] [<code>-e</code> <var>integer</var> | <code>--expire-time=</code><var>integer</var>] [<code>-a</code> <var>string</var> | <code>--client-address=</code><var>string</var>] [<code>-t</code> <var>string</var> | <code>--enc-type=</code><var>string</var>] [<code>--session-enc-type=</code><var>string</var>] [<code>-f</code> <var>string</var> | <code>--ticket-flags=</code><var>string</var>] [<code>--verbose</code>] [<code>--version</code>] [<code>--help</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>kimpersonate</code> program creates a &quot;fake&quot; ticket using the service-key of the service and stores it in the given (or default) ccache. This is useful for testing. The service key can be read from a Kerberos 5 keytab or AFS KeyFile. Supported options:</p>
<dl> 
<dt><code>--ccache=</code><var>string</var></dt> 
<dd>ccache into which to store the ticket</dd> 
<dt><code>-s</code> <var>string</var>, <code>--server=</code><var>string</var></dt> 
<dd>name of server principal</dd> 
<dt><code>-c</code> <var>string</var>, <code>--client=</code><var>string</var></dt> 
<dd>name of client principal</dd> 
<dt><code>-k</code> <var>string</var>, <code>--keytab=</code><var>string</var></dt> 
<dd>name of keytab file</dd> 
<dt><code>-5</code>, <code>--krb5</code></dt> 
<dd>create a Kerberos 5 ticket</dd> 
<dt><code>-A</code>, <code>--add</code></dt> 
<dd>don't re-initialize the ccache, instead add the ticket to an existing ccache.</dd> 
<dt><code>-R</code>, <code>--referral</code></dt> 
<dd>simulate a referrals-based KDC client by storing two entries, one with the empty realm for the service principal name.</dd> 
<dt><code>-e</code> <var>integer</var>, <code>--expire-time=</code><var>integer</var></dt> 
<dd>lifetime of ticket in seconds</dd> 
<dt><code>-a</code> <var>string</var>, <code>--client-address=</code><var>string</var></dt> 
<dd>address of client</dd> 
<dt><code>-t</code> <var>string</var>, <code>--enc-type=</code><var>string</var></dt> 
<dd>encryption type (defaults to &quot;aes256-cts-hmac-sha1-96&quot;)</dd> 
<dt><code>--session-enc-type=</code><var>string</var></dt> 
<dd>session encryption type (defaults to enc-type or &quot;des-cbc-crc&quot; for afs service tickets)</dd> 
<dt><code>-f</code> <var>string</var>, <code>--ticket-flags=</code><var>string</var></dt> 
<dd>ticket flags for krb5 ticket</dd> 
<dt><code>--verbose</code></dt> 
<dd>Verbose output</dd> 
<dt><code>--version</code></dt> 
<dd>Print version</dd> 
<dt><code>--help</code></dt> <dd style="width: auto;"> </dd>
</dl> <h2>FILES</h2>
<p>Uses /etc/krb5.keytab, and /usr/afs/etc/KeyFile when available and the <code>-k</code> option is used with an appropriate prefix.</p> <h2>EXAMPLES</h2>
<p><code>kimpersonate</code> can be used in <code>samba</code> root preexec option or for debugging. <code>kimpersonate</code> -s host/hummel.e.kth.se@E.KTH.SE -c lha@E.KTH.SE -5 will create a Kerberos 5 ticket for lha@E.KTH.SE for the host hummel.e.kth.se if there exists a keytab entry for it in /etc/krb5.keytab.</p>
<p>In combination with the <code>ktutil</code> command, this is useful for testing. For example,</p>
<p><code>ktutil</code> -k tkt add -p host/foo.test@TEST -V2 -e aes256-cts-hmac-sha1-96 -r</p>
<p><code>kimpersonate</code> --cache=tcc -s host/foo.test@TEST -c jdoe@TEST -k tkt --referral</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-kinit/">kinit</a>(1), <a href="/docs/linux/man/1-klist/">klist</a>(1)</p> <h2>AUTHORS</h2>
<p>Love Hornquist Astrand &lt;lha@kth.se&gt;</p>

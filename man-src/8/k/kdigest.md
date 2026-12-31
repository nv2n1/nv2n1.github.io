---
title: "kdigest(8)"
name: "kdigest"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kdigest/"
description: "kdigest – userland tool to access digest interface in the KDC"
---

<p><code>kdigest</code> – userland tool to access digest interface in the KDC</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>kdigest</code></td> <td>[<code>--ccache=</code><var>string</var>] [<code>--version</code>] [<code>--help</code>] command [arguments]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Supported options:</p>
<dl> 
<dt><code>--ccache=</code><var>string</var></dt> 
<dd>credential cache</dd> 
<dt><code>--version</code></dt> 
<dd>print version</dd> 
<dt><code>--help</code></dt> <dd style="width: auto;"> </dd>
</dl>
<p>Available commands are:</p>
<dl> 
<dt>digest-probe [<code>--realm=</code><var>string</var>] [<code>-h</code> | <code>--help</code>]</dt> 
<dd> <dl> 
<dt><code>--realm=</code><var>string</var></dt> 
<dd>Kerberos realm to communicate with</dd> </dl> </dd> 
<dt>digest-server-init [<code>--type=</code><var>string</var>] [<code>--kerberos-realm=</code><var>realm</var>] [<code>--digest=</code><var>digest-type</var>] [<code>--cb-type=</code><var>type</var>] [<code>--cb-value=</code><var>value</var>] [<code>--hostname=</code><var>hostname</var>] [<code>--realm=</code><var>string</var>]</dt> 
<dd> <dl> 
<dt><code>--type=</code><var>string</var></dt> 
<dd>digest type</dd> 
<dt><code>--kerberos-realm=</code><var>realm</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>--digest=</code><var>digest-type</var></dt> 
<dd>digest type to use in the algorithm</dd> 
<dt><code>--cb-type=</code><var>type</var></dt> 
<dd>type of channel bindings</dd> 
<dt><code>--cb-value=</code><var>value</var></dt> 
<dd>value of channel bindings</dd> 
<dt><code>--hostname=</code><var>hostname</var></dt> 
<dd>hostname of the server</dd> 
<dt><code>--realm=</code><var>string</var></dt> 
<dd>Kerberos realm to communicate with</dd> </dl> </dd> 
<dt>digest-server-request [<code>--type=</code><var>string</var>] [<code>--kerberos-realm=</code><var>realm</var>] [<code>--username=</code><var>name</var>] [<code>--server-nonce=</code><var>nonce</var>] [<code>--server-identifier=</code><var>nonce</var>] [<code>--client-nonce=</code><var>nonce</var>] [<code>--client-response=</code><var>response</var>] [<code>--opaque=</code><var>string</var>] [<code>--authentication-name=</code><var>name</var>] [<code>--realm=</code><var>realm</var>] [<code>--method=</code><var>method</var>] [<code>--uri=</code><var>uri</var>] [<code>--nounce-count=</code><var>count</var>] [<code>--qop=</code><var>qop</var>] [<code>--ccache=</code><var>ccache</var>]</dt> 
<dd> <dl> 
<dt><code>--type=</code><var>string</var></dt> 
<dd>digest type</dd> 
<dt><code>--kerberos-realm=</code><var>realm</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>--username=</code><var>name</var></dt> 
<dd>digest type</dd> 
<dt><code>--server-nonce=</code><var>nonce</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>--server-identifier=</code><var>nonce</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>--client-nonce=</code><var>nonce</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>--client-response=</code><var>response</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>--opaque=</code><var>string</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>--authentication-name=</code><var>name</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>--realm=</code><var>realm</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>--method=</code><var>method</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>--uri=</code><var>uri</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>--nounce-count=</code><var>count</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>--qop=</code><var>qop</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>--ccache=</code><var>ccache</var></dt> 
<dd>Where the the credential cache is created when the KDC returns tickets</dd> </dl> </dd> 
<dt>digest-client-request [<code>--type=</code><var>string</var>] [<code>--username=</code><var>name</var>] [<code>--password=</code><var>password</var>] [<code>--server-nonce=</code><var>nonce</var>] [<code>--server-identifier=</code><var>nonce</var>] [<code>--client-nonce=</code><var>nonce</var>] [<code>--opaque=</code><var>string</var>] [<code>--realm=</code><var>realm</var>] [<code>--method=</code><var>method</var>] [<code>--uri=</code><var>uri</var>] [<code>--nounce-count=</code><var>count</var>] [<code>--qop=</code><var>qop</var>]</dt> 
<dd> <dl> 
<dt><code>--type=</code><var>string</var></dt> 
<dd>digest type</dd> 
<dt><code>--username=</code><var>name</var></dt> 
<dd>digest type</dd> 
<dt><code>--password=</code><var>password</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>--server-nonce=</code><var>nonce</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>--server-identifier=</code><var>nonce</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>--client-nonce=</code><var>nonce</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>--opaque=</code><var>string</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>--realm=</code><var>realm</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>--method=</code><var>method</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>--uri=</code><var>uri</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>--nounce-count=</code><var>count</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>--qop=</code><var>qop</var></dt> <dd style="width: auto;"> </dd> </dl> </dd> 
<dt>ntlm-server-init [<code>--version=</code><var>integer</var>] [<code>--kerberos-realm=</code><var>string</var>]</dt> 
<dd> <dl> 
<dt><code>--version=</code><var>integer</var></dt> 
<dd>ntlm version</dd> 
<dt><code>--kerberos-realm=</code><var>string</var></dt> 
<dd>Kerberos realm to communicate with</dd> </dl> </dd>
</dl>

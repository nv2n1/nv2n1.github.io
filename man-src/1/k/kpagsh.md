---
title: "kpagsh(1)"
name: "kpagsh"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kpagsh/"
description: "pagsh – creates a new credential cache sandbox"
---

<p><code>pagsh</code> – creates a new credential cache sandbox</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>pagsh</code></td> <td>[<code>-c</code> <var>command-string</var>] [<code>-h</code> | <code>--help</code>] [<code>--version</code>] [<code>--cache-type=</code><var>string</var>] <var>command [args...]</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Supported options:</p>
<dl> 
<dt><code>-c</code> <var>command-string</var> Executes command(s) contained in <var>command-string</var>.</dt> <dd style="width: auto;"> </dd> 
<dt><code>--cache-type=</code><var>string</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>-h</code>, <code>--help</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>--version</code></dt> <dd style="width: auto;"> </dd>
</dl>
<p><code>pagsh</code> creates a new credential cache sandbox for the user to live in. If AFS is installed on the computer, the user is put in a newly created Process Authentication Group (PAG).</p>
<p>For Kerberos 5, the credential cache type that is used is the same as the credential cache type that was used at the time of <code>pagsh</code> invocation. The credential cache type can be controlled by the option <code>--cache-type</code>.</p> <h2>EXAMPLES</h2>
<p>Create a new sandbox where new credentials can be used, while the old credentials can be used by other processes.</p> <pre>$ klist
Credentials cache: FILE:/tmp/krb5cc_913
        Principal: lha@E.KTH.SE

  Issued           Expires          Principal
Feb 12 10:08:31  Feb 12 20:06:36  krbtgt/E.KTH.SE@E.KTH.SE
$ pagsh
$ klist
klist: No ticket file: /tmp/krb5cc_03014a</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-afslog/">afslog</a>(1), <a href="/docs/linux/man/1-kinit/">kinit</a>(1)</p>

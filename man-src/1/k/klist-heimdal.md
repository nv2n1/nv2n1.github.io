---
title: "klist.heimdal(1)"
name: "klist-heimdal"
section: "1"
letter: "k"
url: "/docs/linux/man/1-klist-heimdal/"
description: "klist – list Kerberos credentials"
---

<p><code>klist</code> – list Kerberos credentials</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>klist</code></td> <td>[<code>-c</code> <var>cache</var> | <code>--cache=</code><var>cache</var>] [<code>-s</code> | <code>-t</code> | <code>--test</code>] [<code>-T</code> | <code>--tokens</code>] [<code>-5</code> | <code>--v5</code>] [<code>-v</code> | <code>--verbose</code>] [<code>-l</code> | <code>--list-caches</code>] [<code>-f</code>] [<code>--version</code>] [<code>--help</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>klist</code> reads and displays the current tickets in the credential cache (also known as the ticket file).</p>
<p>Options supported:</p>
<dl> 
<dt><code>-c</code> <var>cache</var>, <code>--cache=</code><var>cache</var></dt> 
<dd>credential cache to list</dd> 
<dt><code>-s</code>, <code>-t</code>, <code>--test</code></dt> 
<dd>Test for there being an active and valid TGT for the local realm of the user in the credential cache.</dd> 
<dt><code>-T</code>, <code>--tokens</code></dt> 
<dd>display AFS tokens</dd> 
<dt><code>-5</code>, <code>--v5</code></dt> 
<dd>display v5 cred cache (this is the default)</dd> 
<dt><code>-f</code></dt> 
<dd>Include ticket flags in short form, each character stands for a specific flag, as follows: <dl> 
<dt>F</dt> 
<dd>forwardable</dd> 
<dt>f</dt> 
<dd>forwarded</dd> 
<dt>P</dt> 
<dd>proxiable</dd> 
<dt>p</dt> 
<dd>proxied</dd> 
<dt>D</dt> 
<dd>postdate-able</dd> 
<dt>d</dt> 
<dd>postdated</dd> 
<dt>R</dt> 
<dd>renewable</dd> 
<dt>I</dt> 
<dd>initial</dd> 
<dt>i</dt> 
<dd>invalid</dd> 
<dt>A</dt> 
<dd>pre-authenticated</dd> 
<dt>H</dt> 
<dd>hardware authenticated</dd> </dl> <p>This information is also output with the <code>--verbose</code> option, but in a more verbose way.</p> </dd> 
<dt><code>-v</code>, <code>--verbose</code></dt> 
<dd>Verbose output. Include all possible information: <dl> 
<dt>Server</dt> 
<dd>the principal the ticket is for</dd> 
<dt>Ticket etype</dt> 
<dd>the encryption type used in the ticket, followed by the key version of the ticket, if it is available</dd> 
<dt>Session key</dt> 
<dd>the encryption type of the session key, if it's different from the encryption type of the ticket</dd> 
<dt>Auth time</dt> 
<dd>the time the authentication exchange took place</dd> 
<dt>Start time</dt> 
<dd>the time that this ticket is valid from (only printed if it's different from the auth time)</dd> 
<dt>End time</dt> 
<dd>when the ticket expires, if it has already expired this is also noted</dd> 
<dt>Renew till</dt> 
<dd>the maximum possible end time of any ticket derived from this one</dd> 
<dt>Ticket flags</dt> 
<dd>the flags set on the ticket</dd> 
<dt>Addresses</dt> 
<dd>the set of addresses from which this ticket is valid</dd> </dl> </dd> 
<dt><code>-l</code>, <code>--list-caches</code></dt> 
<dd>List the credential caches for the current users, not all cache types supports listing multiple caches.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-kdestroy/">kdestroy</a>(1), <a href="/docs/linux/man/1-kinit/">kinit</a>(1)</p>

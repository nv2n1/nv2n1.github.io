---
title: "tokens(1)"
name: "tokens"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tokens/"
description: "tokens, tokens.krb – Displays the issuer's tokens"
---

<p>tokens, tokens.krb – Displays the issuer's tokens</p> <h2>SYNOPSIS</h2>
<p>tokens [-help]</p><p>tokens [-h]</p><p>tokens.krb [-help]</p><p>tokens.krb [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>tokens</b> command displays all tokens (tickets) cached on the local machine for the issuer. AFS server processes require that their clients present a token as evidence that they have authenticated in the server's local cell.</p>
<p>The (mostly obsolete) <b>tokens.krb</b> command is the same as <b>tokens</b> except that it also displays the user's Kerberos v4 ticket cache.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>The output lists one token for each cell in which the user is authenticated. The output indicates the</p>
<ul> <li>User's AFS UID, if it is available for display.</li> <li>Server for which the token is valid (normally, afs). This includes a cell specification.</li> <li>Day and time the token expires.</li>
</ul>
<p>The output of the Kerberos version of this command, <b>tokens.krb</b>, also reports the following about the Kerberos ticket-granting ticket: the ticket owner, which Kerberos ticket-granting service that issued the ticket (for example, &quot;krbtgt.EXAMPLE.COM&quot;), and ticket's expiration date.</p>
<p>The string &quot;--End of list--&quot; appears at the end of the output. If the user is not authenticated in any cell, this line is all that appears.</p> <h2>EXAMPLES</h2>
<p>The following example shows the output when the issuer is not authenticated in any cell.</p>

<pre>   % tokens
   Tokens held by the Cache Manager:
      --End of list--
</pre>
<p>The following example shows the output when the issuer is authenticated in Example Corporation cell, where he or she has AFS UID 1000.</p>

<pre>   % tokens
   Tokens held by the Cache Manager:
   User's (AFS ID 1000) tokens for afs@example.com [Expires Jan 2 10:00]
      --End of list--
</pre>
<p>The following example shows the output when the issuer is authenticated in the Example Corporation cell, the Example Organization cell, and the Example Network cell. The user has different AFS UIDs in the three cells. Tokens for last cell are expired:</p>

<pre>   % tokens
   Tokens held by the Cache Manager:
   User's (AFS ID 1000) tokens for afs@example.com [Expires Jan 3 10:00]
   User's (AFS ID 4286) tokens for afs@example.org [Expires Jan 3 1:34]
   User's (AFS ID 22) tokens for afs@example.net [&gt;&gt;Expired&lt;]
      --End of list--
</pre>
<p>The following example shows the output when the issuer uses the <b>tokens.krb</b> version of the command after authenticating in the Example Corporation cell using the <b>klog.krb</b> command.</p>

<pre>   % tokens.krb
   Tokens held by the Cache Manager:
   User's (AFS ID 1000) tokens for afs@example.com [Expires Jan 31 00:09]
   User smiths tokens for krbtgt.EXAMPLE.COM@example.com [Expires Jan 31 00:09]
      --End of list--
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>klog</b>(1), <b>unlog</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>

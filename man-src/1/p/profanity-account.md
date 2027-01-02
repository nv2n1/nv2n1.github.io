---
title: "profanity-account(1)"
name: "profanity-account"
section: "1"
letter: "p"
url: "/docs/linux/man/1-profanity-account/"
description: "/account – the Profanity /account command."
---

<p>/account – the Profanity /account command.</p>
 <h2>DESCRIPTION</h2>
<p>Commands for creating and managing accounts. Calling with no arguments will display information for the current account.</p>
 <h2>SYNOPSIS</h2>
<p>/account</p><p>/account list</p><p>/account show &lt;account&gt;</p><p>/account enable|disable &lt;account&gt;</p><p>/account default set &lt;account&gt;</p><p>/account default off</p><p>/account add &lt;account&gt;</p><p>/account remove &lt;account&gt;</p><p>/account rename &lt;account&gt; &lt;newaccount&gt;</p><p>/account set &lt;account&gt; jid &lt;jid&gt;</p><p>/account set &lt;account&gt; server &lt;server&gt;</p><p>/account set &lt;account&gt; port &lt;port&gt;</p><p>/account set &lt;account&gt; status &lt;presence&gt;</p><p>/account set &lt;account&gt; status last</p><p>/account set &lt;account&gt; &lt;presence&gt; &lt;priority&gt;</p><p>/account set &lt;account&gt; resource &lt;resource&gt;</p><p>/account set &lt;account&gt; password &lt;password&gt;</p><p>/account set &lt;account&gt; eval_password &lt;command&gt;</p><p>/account set &lt;account&gt; muc &lt;service&gt;</p><p>/account set &lt;account&gt; nick &lt;nick&gt;</p><p>/account set &lt;account&gt; otr &lt;policy&gt;</p><p>/account set &lt;account&gt; pgpkeyid &lt;pgpkeyid&gt;</p><p>/account set &lt;account&gt; startscript &lt;script&gt;</p><p>/account set &lt;account&gt; clientid "&lt;name&gt; &lt;version&gt;"</p><p>/account set &lt;account&gt; tls force|allow|trust|direct|disable|legacy</p><p>/account set &lt;account&gt; auth default|legacy</p><p>/account set &lt;account&gt; theme &lt;theme&gt;</p><p>/account set &lt;account&gt; session_alarm &lt;max_sessions&gt;</p><p>/account clear &lt;account&gt; password</p><p>/account clear &lt;account&gt; eval_password</p><p>/account clear &lt;account&gt; server</p><p>/account clear &lt;account&gt; port</p><p>/account clear &lt;account&gt; otr</p><p>/account clear &lt;account&gt; pgpkeyid</p><p>/account clear &lt;account&gt; startscript</p><p>/account clear &lt;account&gt; clientid</p><p>/account clear &lt;account&gt; muc</p><p>/account clear &lt;account&gt; resource</p><p>/account clear &lt;account&gt; session_alarm</p><h2>ARGUMENTS</h2>
<p><b>list</b></p>
<p>List all accounts.</p>
<p><b>enable &lt;account&gt;</b></p>
<p>Enable the account, it will be used for autocompletion.</p>
<p><b>show &lt;account&gt;</b></p>
<p>Show details for the specified account.</p>
<p><b>disable &lt;account&gt;</b></p>
<p>Disable the account.</p>
<p><b>default set &lt;account&gt;</b></p>
<p>Set the default account, used when no argument passed to the /connect command.</p>
<p><b>default off</b></p>
<p>Clear the default account setting.</p>
<p><b>add &lt;account&gt;</b></p>
<p>Create a new account.</p>
<p><b>remove &lt;account&gt;</b></p>
<p>Remove an account.</p>
<p><b>rename &lt;account&gt; &lt;newaccount&gt;</b></p>
<p>Rename 'account' to 'newaccount'.</p>
<p><b>set &lt;account&gt; jid &lt;jid&gt;</b></p>
<p>Set the Jabber ID for the account, account name will be used if not set.</p>
<p><b>set &lt;account&gt; server &lt;server&gt;</b></p>
<p>The chat server, if different to the domainpart of the JID.</p>
<p><b>set &lt;account&gt; port &lt;port&gt;</b></p>
<p>The port used for connecting if not the default (5222, or 5223 for SSL).</p>
<p><b>set &lt;account&gt; status &lt;presence&gt;</b></p>
<p>The presence status to use on login.</p>
<p><b>set &lt;account&gt; status last</b></p>
<p>Use your last status before logging out, when logging in.</p>
<p><b>set &lt;account&gt; &lt;presence&gt; &lt;priority&gt;</b></p>
<p>Set the priority (-128..127) to use for the specified presence.</p>
<p><b>set &lt;account&gt; resource &lt;resource&gt;</b></p>
<p>The resource to be used for this account, defaults to 'profanity'.</p>
<p><b>set &lt;account&gt; password &lt;password&gt;</b></p>
<p>Password for the account, note this is currently stored in plaintext if set.</p>
<p><b>set &lt;account&gt; eval_password &lt;command&gt;</b></p>
<p>Shell command evaluated to retrieve password for the account. Can be used to retrieve password from keyring.</p>
<p><b>set &lt;account&gt; muc &lt;service&gt;</b></p>
<p>The default MUC chat service to use, defaults to the servers disco info response.</p>
<p><b>set &lt;account&gt; nick &lt;nick&gt;</b></p>
<p>The default nickname to use when joining chat rooms.</p>
<p><b>set &lt;account&gt; otr &lt;policy&gt;</b></p>
<p>Override global OTR policy for this account, see /otr.</p>
<p><b>set &lt;account&gt; pgpkeyid &lt;pgpkeyid&gt;</b></p>
<p>Set the ID of the PGP key for this account, see /pgp.</p>
<p><b>set &lt;account&gt; startscript &lt;script&gt;</b></p>
<p>Set the script to execute after connecting.</p>
<p><b>set &lt;account&gt; clientid &quot;&lt;name&gt; &lt;version&gt;&quot;</b></p>
<p>Set XMPP client name for discovery according to XEP-0092. For privacy geeks. Recommendation to leave as is.</p>
<p><b>set &lt;account&gt; tls force</b></p>
<p>Force TLS connection, and fail if one cannot be established, this is default behaviour.</p>
<p><b>set &lt;account&gt; tls allow</b></p>
<p>Use TLS for the connection if it is available.</p>
<p><b>set &lt;account&gt; tls trust</b></p>
<p>Force TLS connection and trust server's certificate.</p>
<p><b>set &lt;account&gt; tls direct</b></p>
<p>Use direct TLS for the connection. It means TLS handshake is started right after TCP connection is established.</p>
<p><b>set &lt;account&gt; tls disable</b></p>
<p>Disable TLS for the connection.</p>
<p><b>set &lt;account&gt; tls legacy</b></p>
<p>Alternative keyword for 'direct', which was created when one still thought that 'STARTTLS' is the future.</p>
<p><b>set &lt;account&gt; auth default</b></p>
<p>Use default authentication process.</p>
<p><b>set &lt;account&gt; auth legacy</b></p>
<p>Allow legacy authentication.</p>
<p><b>set &lt;account&gt; theme &lt;theme&gt;</b></p>
<p>Set the UI theme for the account.</p>
<p><b>set &lt;account&gt; session_alarm &lt;max_sessions&gt;</b></p>
<p>Alarm about suspicious activity if sessions count exceeds max_sessions.</p>
<p><b>clear &lt;account&gt; server</b></p>
<p>Remove the server setting for this account.</p>
<p><b>clear &lt;account&gt; port</b></p>
<p>Remove the port setting for this account.</p>
<p><b>clear &lt;account&gt; password</b></p>
<p>Remove the password setting for this account.</p>
<p><b>clear &lt;account&gt; eval_password</b></p>
<p>Remove the eval_password setting for this account.</p>
<p><b>clear &lt;account&gt; otr</b></p>
<p>Remove the OTR policy setting for this account.</p>
<p><b>clear &lt;account&gt; pgpkeyid</b></p>
<p>Remove pgpkeyid associated with this account.</p>
<p><b>clear &lt;account&gt; startscript</b></p>
<p>Remove startscript associated with this account.</p>
<p><b>clear &lt;account&gt; clientid</b></p>
<p>Reset client's name to default.</p>
<p><b>clear &lt;account&gt; theme</b></p>
<p>Clear the theme setting for the account, the global theme will be used.</p>
<p><b>clear &lt;account&gt; resource</b></p>
<p>Remove the resource setting for this account.</p>
<p><b>clear &lt;account&gt; muc</b></p>
<p>Remove the default MUC service setting.</p>
<p><b>clear &lt;account&gt; session_alarm</b></p>
<p>Disable the session alarm.</p>
 <h2>EXAMPLES</h2>
<p>/account add me</p>

<p>/account set me jid ulfhednar@valhalla.edda</p>

<p>/account set me server talk.chat.com</p>

<p>/account set me port 5111</p>

<p>/account set me muc chatservice.mycompany.com</p>

<p>/account set me nick dennis</p>

<p>/account set me status dnd</p>

<p>/account set me dnd -1</p>

<p>/account set me clientid &quot;Profanity 0.42 (Dev)&quot;</p>

<p>/account set me eval_password &quot;pass</p>

<p>/account rename me chattyme</p>

<p>/account clear me pgpkeyid</p>

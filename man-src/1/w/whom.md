---

title: "whom(1)"
name: "whom"
section: "1"
letter: "w"
url: "/docs/linux/man/1-whom/"
description: "whom – show to whom an nmh message would be sent"
---

<p>whom – show to whom an nmh message would be sent</p> <h2>SYNOPSIS</h2>
<pre><code>whom [-help] [-version] [-alias aliasfile] [-check | -nocheck] [-draftfolder +folder] [-draftmessage msg] [-nodraftfolder] [-mts smtp | sendmail/smtp | sendmail/pipe] [-server servername] [-port port-name/number] [-sasl] [-saslmech mechanism] [-snoop] [-user username] [-tls] [-initialtls] [-notls] [file] [-draft]</code></pre><h2>DESCRIPTION</h2>
<p><b>whom</b> is used to expand the headers of a message into a set of addresses and optionally verify that those addresses are deliverable at that time (if <b>-check</b> is given).</p>
<p>The <b>-draftfolder</b> <i>+folder</i> and <b>-draftmessage</b> <i>msg</i> switches invoke the <b>nmh</b> draft folder facility. This is an advanced (and highly useful) feature. Consult <i><a href="/docs/linux/man/5-mh-draft/">mh-draft</a></i>(5) for more information.</p>
<p>The mail transport system default is provided in <i>/etc/nmh/mts.conf</i> but can be overridden here with the <b>-mts</b> switch.</p>
<p>If nmh is using the SMTP MTA, the <b>-server</b> and the <b>-port</b> switches can be used to override the default mail server (defined by the <i>/etc/nmh/mts.conf</i> <i>servers</i> entry). The <b>-snoop</b> switch can be used to view the SMTP transaction. (Beware that the SMTP transaction may contain authentication information either in plaintext or easily decoded base64.)</p>
<p>If <b>nmh</b> has been compiled with SASL support, the <b>-sasl</b> switch will enable the use of SASL authentication with the SMTP MTA. Depending on the SASL mechanism used, this may require an additional password prompt from the user (but the <i>netrc</i> file can be used to store this password, as described in <i><a href="/docs/linux/man/5-mh-profile/">mh-profile</a></i>(5)). The <b>-saslmech</b> switch can be used to select a particular SASL mechanism, and the <b>-user</b> switch can be used to select a authorization userid to provide to SASL other than the default. The credentials profile entry in <i><a href="/docs/linux/man/5-mh-profile/">mh-profile</a></i>(5) describes the ways to supply a username and password.</p>
<p>If SASL authentication is successful, nmh will attempt to negotiate a security layer for session encryption. Encrypted data is labelled with `(encrypted)' and `(decrypted)' when viewing the SMTP transaction with the <b>-snoop</b> switch; see <i><a href="/docs/linux/man/8-post/">post</a></i>(8)'s description of <b>-snoop</b> for its other features.</p>
<p>If <b>nmh</b> has been compiled with TLS support, the <b>-tls</b>, <b>-initialtls</b>, and <b>-notls</b> switches will require and disable the negotiation of TLS support when connecting to the SMTP MTA. Encrypted data is labelled with `(tls-encrypted)' and `(tls-decrypted)' when viewing the SMTP transaction with the <b>-snoop</b> switch; see <i><a href="/docs/linux/man/8-post/">post</a></i>(8)'s description of <b>-snoop</b> and the TLS flags for more details.</p>
<p>The files specified by the profile entry “Aliasfile:” and any additional alias files given by the <b>-alias</b> <i>aliasfile</i> switch will be read (more than one file, each preceded by <b>-alias</b>, can be named). See <i><a href="/docs/linux/man/5-mh-alias/">mh-alias</a></i>(5) for more information.</p> <h2>FILES</h2>
<pre>^$HOME/.mh_profile~^The user profile</pre> <h2>PROFILE COMPONENTS</h2>
<pre>^Path:~^To determine the user's nmh directory
^Draft-Folder:~^To specify the default draftfolder
^Aliasfile:~^For a default alias file
^postproc:~^Program to post the message</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-mh-alias/">mh-alias</a></i>(5), <i><a href="/docs/linux/man/5-mh-draft/">mh-draft</a></i>(5), <i><a href="/docs/linux/man/5-mh-profile/">mh-profile</a></i>(5), <i><a href="/docs/linux/man/8-post/">post</a></i>(8)</p> <h2>DEFAULTS</h2>
<pre>`<b>file</b>' defaults to &lt;mh-dir&gt;/draft
`<b>-nocheck</b>'
`<b>-alias</b>' defaults to  /etc/nmh/MailAliases</pre> <h2>CONTEXT</h2>
<p>None</p> <h2>BUGS</h2>
<p>With the <b>-check</b> option, <b>whom</b> makes no guarantees that the addresses listed as being ok are really deliverable, rather, an address being listed as ok means that at the time that <b>whom</b> was run the address was thought to be deliverable by the transport service. For local addresses, this is absolute; for network addresses, it means that the host is known; for uucp addresses, it (often) means that the <b>UUCP</b> network is available for use.</p>

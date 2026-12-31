---

title: "msgchk(1)"
name: "msgchk"
section: "1"
letter: "m"
url: "/docs/linux/man/1-msgchk/"
description: "msgchk – nmh's check for incoming email"
---

<p>msgchk – nmh's check for incoming email</p> <h2>SYNOPSIS</h2>
<pre><code>msgchk [-help] [-version] [-date | -nodate] [-notify all/mail/nomail ] [-nonotify all/mail/nomail ] [-host hostname] [-port portname/number] [-user username] [-sasl | -nosasl] [-saslmech mechanism] [-tls] [-initialtls] [-notls] [-certverify | -nocertverify] [-authservice service] [-snoop] [users ... ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>msgchk</b> program checks all known mail drops for mail waiting for you. For those drops which have mail for you, <b>msgchk</b> will indicate if it believes that you have seen the mail in question before.</p>
<p>The <b>-notify</b> <i>type</i> switch indicates under what circumstances <b>msgchk</b> should produce a message. The default is <b>-notify</b> <i>all</i> which says that <b>msgchk</b> should always report the status of the users mail drop. Other values for `type' include `mail' which says that <b>msgchk</b> should report the status of waiting mail; and, `nomail' which says that <b>msgchk</b> should report the status of empty mail drops. The <b>-nonotify</b> <i>type</i> switch has the inverted sense, so <b>-nonotify</b> <i>all</i> directs <b>msgchk</b> to never report the status of mail drops. This is useful if the user wishes to check <b>msgchk</b>'s exit status. A non-zero exit status indicates that mail was <i>not</i> waiting for at least one of the indicated users.</p>
<p>If <b>msgchk</b> produces output, then the <b>-date</b> switch directs <b>msgchk</b> to print out the last date mail was read, if this can be determined.</p> <h3>Using POP</h3>
<p><b>msgchk</b> will normally check all the local mail drops, but if the option “pophost:” is set in the mts configuration file “mts.conf”, or if the <b>-host</b> <i>hostname</i> switch is given, <b>msgchk</b> will query this POP service host as to the status of mail waiting. The <b>-port</b> switch specifies the port name or number used to connect to the POP server. If unspecified, the default is “pop3”.</p>
<p>To specify a username for authentication with the POP server, use the <b>-user</b> <i>username</i> switch. The credentials profile entry in <i><a href="/docs/linux/man/5-mh-profile/">mh-profile</a></i>(5) describes the ways to supply a username and password.</p>
<p>For debugging purposes, there is also a switch <b>-snoop</b>, which will allow you to watch the POP transaction take place between you and the POP server. If <b>-sasl -saslmech xoauth2</b> is used, the HTTP transaction is also shown.</p>
<p>If <b>nmh</b> has been compiled with SASL support, the <b>-sasl</b> switch will enable the use of SASL authentication. Depending on the SASL mechanism used, this may require an additional password prompt from the user (but the <i>netrc</i> file can be used to store this password, as described in <i><a href="/docs/linux/man/5-mh-profile/">mh-profile</a></i>(5). The <b>-saslmech</b> switch can be used to select a particular SASL mechanism.</p>
<p>If SASL authentication is successful, <b>msgchk</b> will attempt to negotiate a security layer for session encryption. Encrypted traffic is labelled with `(encrypted)' and `(decrypted)' when viewing the POP transaction with the <b>-snoop</b> switch; see <i><a href="/docs/linux/man/8-post/">post</a></i>(8)'s description of <b>-snoop</b> for its other features.</p>
<p>If <b>nmh</b> has been compiled with OAuth support, the <b>-sasl -saslmech xoauth2</b> switch will enable OAuth authentication. The <b>-user</b> switch must be used, and the <i>user-name</i> must be an email address the user has for the service, which must be specified with the <b>-authservice</b> <i>service</i> switch. Before using this, the user must authorize nmh by running <b>mhlogin</b> and grant authorization to that account. See <i>mhlogin</i>(1) for more details.</p>
<p>If <b>nmh</b> has been compiled with TLS support, the <b>-tls</b> and <b>-initialtls</b> switches will require the negotiation of TLS when connecting to the remote POP server. The <b>-tls</b> switch will negotiate TLS as part of the normal POP protocol using the STLS command. The <b>-initialtls</b> switch will negotiate TLS immediately after the connection has taken place, before any POP commands are sent or received. Data encrypted by TLS is labeled `(tls-encrypted)' and `(tls-decrypted)' with viewing the POP transaction with the <b>-snoop</b> switch. The <b>-notls</b> switch will disable all attempts to negotiate TLS.</p>
<p>When using TLS the default is to verify the remote certificate and SubjectName against the local trusted certificate store. This can be controlled by the <b>-certverify</b> and <b>-nocertverify</b> switches. See your OpenSSL documentation for more information on certificate verification.</p> <h2>FILES</h2>
<pre>^$HOME/.mh_profile~^The user profile
^/etc/nmh/mts.conf~^nmh mts configuration file
^/var/mail/$USER~^Location of mail drop</pre> <h2>PROFILE COMPONENTS</h2>
<pre>None</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-inc/">inc</a></i>(1), <i><a href="/docs/linux/man/5-mh-mail/">mh-mail</a></i>(5), <i><a href="/docs/linux/man/8-post/">post</a></i>(8)</p> <h2>DEFAULTS</h2>
<pre>`<b>user</b>' defaults to the current user
`<b>-date</b>'
`<b>-notify all</b>'</pre> <h2>CONTEXT</h2>
<p>None</p>

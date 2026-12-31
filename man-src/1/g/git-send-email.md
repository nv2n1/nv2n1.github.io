---

title: "git-send-email(1)"
name: "git-send-email"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-send-email/"
description: "git-send-email – Send a collection of patches as emails"
---

<p>git-send-email – Send a collection of patches as emails</p> <h2>SYNOPSIS</h2>
<pre><code>git send-email [&lt;options&gt;] (&lt;file&gt;|&lt;directory&gt;)...
git send-email [&lt;options&gt;] &lt;format-patch-options&gt;
git send-email --dump-aliases
git send-email --translate-aliases</code></pre><h2>DESCRIPTION</h2>
<p>Takes the patches given on the command line and emails them out. Patches can be specified as files, directories (which will send all files in the directory), or directly as a revision list. In the last case, any format accepted by <b><a href="/docs/linux/man/1-git-format-patch/">git-format-patch</a></b>(1) can be passed to <b>git</b> <b>send-email</b>, as well as options understood by <b><a href="/docs/linux/man/1-git-format-patch/">git-format-patch</a></b>(1).</p>
<p>The header of the email is configurable via command-line options. If not specified on the command line, the user will be prompted with a ReadLine enabled interface to provide the necessary information.</p>
<p>There are two formats accepted for patch files:</p>

<p>1.mbox format files</p><p>This is what <b><a href="/docs/linux/man/1-git-format-patch/">git-format-patch</a></b>(1) generates. Most headers and MIME formatting are ignored.</p> 
<p>2.The original format used by Greg Kroah-Hartman’s <b>send_lots_of_email.pl</b> script</p><p>This format expects the first line of the file to contain the <b>Cc:</b> value and the <b>Subject:</b> of the message as the second line.</p> <h2>OPTIONS</h2> <h3>Composing</h3>
<p>--annotate</p>
<p>Review and edit each patch you’re about to send. Default is the value of <b>sendemail.annotate</b>. See the CONFIGURATION section for <b>sendemail.multiEdit</b>.</p>
<p>--bcc=&lt;address&gt;,...</p>
<p>Specify a <b>Bcc:</b> value for each email. Default is the value of <b>sendemail.bcc</b>.</p><p>This option may be specified multiple times.</p> <p>--cc=&lt;address&gt;,...</p>
<p>Specify a starting <b>Cc:</b> value for each email. Default is the value of <b>sendemail.cc</b>.</p><p>This option may be specified multiple times.</p> <p>--compose</p>
<p>Invoke a text editor (see GIT_EDITOR in <b><a href="/docs/linux/man/1-git-var/">git-var</a></b>(1)) to edit an introductory message for the patch series.</p><p>When <b>--compose</b> is used, <b>git</b> <b>send-email</b> will use the <b>From</b>, <b>To</b>, <b>Cc</b>, <b>Bcc</b>, <b>Subject</b>, <b>Reply-To</b>, and <b>In-Reply-To</b> headers specified in the message. If the body of the message (what you type after the headers and a blank line) only contains blank (or <b>Git:</b> prefixed) lines, the summary won’t be sent, but the headers mentioned above will be used unless they are removed.</p>
<p>Missing <b>From</b> or <b>In-Reply-To</b> headers will be prompted for.</p>
<p>See the CONFIGURATION section for <b>sendemail.multiEdit</b>.</p> <p>--from=&lt;address&gt;</p>
<p>Specify the sender of the emails. If not specified on the command line, the value of the <b>sendemail.from</b> configuration option is used. If neither the command-line option nor <b>sendemail.from</b> are set, then the user will be prompted for the value. The default for the prompt will be the value of <b>GIT_AUTHOR_IDENT</b>, or <b>GIT_COMMITTER_IDENT</b> if that is not set, as returned by <b>git</b> <b>var</b> <b>-l</b>.</p>
<p>--reply-to=&lt;address&gt;</p>
<p>Specify the address where replies from recipients should go to. Use this if replies to messages should go to another address than what is specified with the <b>--from</b> parameter.</p>
<p>--in-reply-to=&lt;identifier&gt;</p>
<p>Make the first mail (or all the mails with <b>--no-thread</b>) appear as a reply to the given Message-ID, which avoids breaking threads to provide a new patch series. The second and subsequent emails will be sent as replies according to the <b>--</b>[<b>no-</b>]<b>chain-reply-to</b> setting.</p><p>So for example when <b>--thread</b> and <b>--no-chain-reply-to</b> are specified, the second and subsequent patches will be replies to the first one like in the illustration below where [<b>PATCH</b> <b>v2</b> <b>0/3</b>] is in reply to [<b>PATCH</b> <b>0/2</b>]:</p>
 <pre>[PATCH 0/2] Here is what I did...
  [PATCH 1/2] Clean up and tests
  [PATCH 2/2] Implementation
  [PATCH v2 0/3] Here is a reroll
    [PATCH v2 1/3] Clean up
    [PATCH v2 2/3] New tests
    [PATCH v2 3/3] Implementation</pre> <p>Only necessary if <b>--compose</b> is also set. If <b>--compose</b> is not set, this will be prompted for.</p> <p>--outlook-id-fix, --no-outlook-id-fix</p>
<p>Microsoft Outlook SMTP servers discard the Message-ID sent via email and assign a new random Message-ID, thus breaking threads.</p><p>With <b>--outlook-id-fix</b>, <b>git</b> <b>send-email</b> uses a mechanism specific to Outlook servers to learn the Message-ID the server assigned to fix the threading. Use it only when you know that the server reports the rewritten Message-ID the same way as Outlook servers do.</p>
<p>Without this option specified, the fix is done by default when talking to <i>smtp.office365.com</i> or <i>smtp-mail.outlook.com</i>. Use <b>--no-outlook-id-fix</b> to disable even when talking to these two servers.</p> <p>--subject=&lt;string&gt;</p>
<p>Specify the initial subject of the email thread. Only necessary if <b>--compose</b> is also set. If <b>--compose</b> is not set, this will be prompted for.</p>
<p>--to=&lt;address&gt;,...</p>
<p>Specify the primary recipient of the emails generated. Generally, this will be the upstream maintainer of the project involved. Default is the value of the <b>sendemail.to</b> configuration value; if that is unspecified, and <b>--to-cmd</b> is not specified, this will be prompted for.</p><p>This option may be specified multiple times.</p> <p>--8bit-encoding=&lt;encoding&gt;</p>
<p>When encountering a non-ASCII message or subject that does not declare its encoding, add headers/quoting to indicate it is encoded in &lt;encoding&gt;. Default is the value of the <b>sendemail.assume8bitEncoding</b>; if that is unspecified, this will be prompted for if any non-ASCII files are encountered.</p><p>Note that no attempts whatsoever are made to validate the encoding.</p> <p>--compose-encoding=&lt;encoding&gt;</p>
<p>Specify encoding of compose message. Default is the value of the <b>sendemail.composeEncoding</b>; if that is unspecified, UTF-8 is assumed.</p>
<p>--transfer-encoding=(7bit|8bit|quoted-printable|base64|auto)</p>
<p>Specify the transfer encoding to be used to send the message over SMTP. <b>7bit</b> will fail upon encountering a non-ASCII message. <b>quoted-printable</b> can be useful when the repository contains files that contain carriage returns, but makes the raw patch email file (as saved from an MUA) much harder to inspect manually. <b>base64</b> is even more fool proof, but also even more opaque. <b>auto</b> will use <b>8bit</b> when possible, and <b>quoted-printable</b> otherwise.</p><p>Default is the value of the <b>sendemail.transferEncoding</b> configuration value; if that is unspecified, default to <b>auto</b>.</p> <p>--xmailer, --no-xmailer</p>
<p>Add (or prevent adding) the <b>X-Mailer:</b> header. By default, the header is added, but it can be turned off by setting the <b>sendemail.xmailer</b> configuration variable to <b>false</b>.</p> <h3>Sending</h3>
<p>--envelope-sender=&lt;address&gt;</p>
<p>Specify the envelope sender used to send the emails. This is useful if your default address is not the address that is subscribed to a list. In order to use the <b>From</b> address, set the value to <b>auto</b>. If you use the <b>sendmail</b> binary, you must have suitable privileges for the <b>-f</b> parameter. Default is the value of the <b>sendemail.envelopeSender</b> configuration variable; if that is unspecified, choosing the envelope sender is left to your MTA.</p>
<p>--sendmail-cmd=&lt;command&gt;</p>
<p>Specify a command to run to send the email. The command should be sendmail-like; specifically, it must support the <b>-i</b> option. The command will be executed in the shell if necessary. Default is the value of <b>sendemail.sendmailCmd</b>. If unspecified, and if <b>--smtp-server</b> is also unspecified, <b>git</b> <b>send-email</b> will search for <b>sendmail</b> in <b>/usr/sbin</b>, <b>/usr/lib</b> and <b>$PATH</b>.</p>
<p>--smtp-encryption=&lt;encryption&gt;</p>
<p>Specify in what way encrypting begins for the SMTP connection. Valid values are <b>ssl</b> and <b>tls</b>. Any other value reverts to plain (unencrypted) SMTP, which defaults to port 25. Despite the names, both values will use the same newer version of TLS, but for historic reasons have these names. <b>ssl</b> refers to &quot;implicit&quot; encryption (sometimes called SMTPS), that uses port 465 by default. <b>tls</b> refers to &quot;explicit&quot; encryption (often known as STARTTLS), that uses port 25 by default. Other ports might be used by the SMTP server, which are not the default. Commonly found alternative port for <b>tls</b> and unencrypted is 587. You need to check your provider’s documentation or your server configuration to make sure for your own case. Default is the value of <b>sendemail.smtpEncryption</b>.</p>
<p>--smtp-domain=&lt;FQDN&gt;</p>
<p>Specify the Fully Qualified Domain Name (FQDN) used in the HELO/EHLO command to the SMTP server. Some servers require the FQDN to match your IP address. If not set, <b>git</b> <b>send-email</b> attempts to determine your FQDN automatically. Default is the value of <b>sendemail.smtpDomain</b>.</p>
<p>--smtp-auth=&lt;mechanisms&gt;</p>
<p>Whitespace-separated list of allowed SMTP-AUTH mechanisms. This setting forces using only the listed mechanisms. Example:</p> <pre>$ git send-email --smtp-auth=&quot;PLAIN LOGIN GSSAPI&quot; ...</pre> <p>If at least one of the specified mechanisms matches the ones advertised by the SMTP server and if it is supported by the utilized SASL library, the mechanism is used for authentication. If neither <b>sendemail.smtpAuth</b> nor <b>--smtp-auth</b> is specified, all mechanisms supported by the SASL library can be used. The special value <b>none</b> maybe specified to completely disable authentication independently of <b>--smtp-user</b>.</p> <p>--smtp-pass[=&lt;password&gt;]</p>
<p>Password for SMTP-AUTH. The argument is optional: If no argument is specified, then the empty string is used as the password. Default is the value of <b>sendemail.smtpPass</b>, however <b>--smtp-pass</b> always overrides this value.</p><p>Furthermore, passwords need not be specified in configuration files or on the command line. If a username has been specified (with <b>--smtp-user</b> or a <b>sendemail.smtpUser</b>), but no password has been specified (with <b>--smtp-pass</b> or <b>sendemail.smtpPass</b>), then a password is obtained using <b><a href="/docs/linux/man/1-git-credential/">git-credential</a></b>(1).</p> <p>--no-smtp-auth</p>
<p>Disable SMTP authentication. Short hand for <b>--smtp-auth=none</b>.</p>
<p>--smtp-server=&lt;host&gt;</p>
<p>Specify the outgoing SMTP server to use (e.g. <b>smtp.example.com</b> or a raw IP address). If unspecified, and if <b>--sendmail-cmd</b> is also unspecified, the default is to search for <b>sendmail</b> in <b>/usr/sbin</b>, <b>/usr/lib</b> and <b>$PATH</b> if such a program is available, falling back to <b>localhost</b> otherwise.</p><p>For backward compatibility, this option can also specify a full pathname of a sendmail-like program instead; the program must support the <b>-i</b> option. This method does not support passing arguments or using plain command names. For those use cases, consider using <b>--sendmail-cmd</b> instead.</p> <p>--smtp-server-port=&lt;port&gt;</p>
<p>Specify a port different from the default port (SMTP servers typically listen to smtp port 25, but may also listen to submission port 587, or the common SSL smtp port 465); symbolic port names (e.g. <b>submission</b> instead of 587) are also accepted. The port can also be set with the <b>sendemail.smtpServerPort</b> configuration variable.</p>
<p>--smtp-server-option=&lt;option&gt;</p>
<p>Specify the outgoing SMTP server option to use. Default value can be specified by the <b>sendemail.smtpServerOption</b> configuration option.</p><p>The <b>--smtp-server-option</b> option must be repeated for each option you want to pass to the server. Likewise, different lines in the configuration files must be used for each option.</p> <p>--smtp-ssl</p>
<p>Legacy alias for <b>--smtp-encryption</b> <b>ssl</b>.</p>
<p>--smtp-ssl-cert-path &lt;path&gt;</p>
<p>Path to a store of trusted CA certificates for SMTP SSL/TLS certificate validation (either a directory that has been processed by <b>c_rehash</b>, or a single file containing one or more PEM format certificates concatenated together: see the description of the <b>-CAfile</b> <i>&lt;file&gt;</i> and the <b>-CApath</b> <i>&lt;dir&gt;</i> options of <b>https://docs.openssl.org/master/man1/openssl-verify/</b> [OpenSSL’s verify(1) manual page] for more information on these). Set it to an empty string to disable certificate verification. Defaults to the value of the <b>sendemail.smtpSSLCertPath</b> configuration variable, if set, or the backing SSL library’s compiled-in default otherwise (which should be the best choice on most platforms).</p>
<p>--smtp-ssl-client-cert &lt;path&gt;</p>
<p>Path to the client certificate file to present if requested by the server. This option is required when the server is set up to verify client certificates. If the corresponding private key is not included in the file, it must be supplied using the <b>sendemail.smtpSSLClientKey</b> configuration variable or the <b>--smtp-ssl-client-key</b> option. Defaults to the value of the <b>sendemail.smtpSSLClientCert</b> configuration variable, if set.</p>
<p>--smtp-ssl-client-key &lt;path&gt;</p>
<p>Path to the client private key file that corresponds to the client certificate. To avoid misconfiguration, this option must be used in conjunction with the <b>sendemail.smtpSSLClientKey</b> configuration variable or the <b>--smtp-ssl-client-cert</b> option. If the client key is included in the client certificate, the choice of private key depends on the format of the certificate. Visit <b>https://metacpan.org/pod/IO::Socket::SSL</b> for more details. Defaults to the value of the <b>sendemail.smtpSSLClientKey</b> configuration variable, if set.</p>
<p>--smtp-user=&lt;user&gt;</p>
<p>Username for SMTP-AUTH. Default is the value of <b>sendemail.smtpUser</b>; if a username is not specified (with <b>--smtp-user</b> or <b>sendemail.smtpUser</b>), then authentication is not attempted.</p>
<p>--smtp-debug=(0|1)</p>
<p>Enable (1) or disable (0) debug output. If enabled, SMTP commands and replies will be printed. Useful to debug TLS connection and authentication problems.</p>
<p>--imap-sent-folder=&lt;folder&gt;</p>
<p>Some email providers (e.g. iCloud) do not send a copy of the emails sent using SMTP to the <b>Sent</b> folder or similar in your mailbox. Use this option to use <b>git</b> <b>imap-send</b> to send a copy of the emails to the folder specified using this option. You can run <b>git</b> <b>imap-send</b> <b>--list</b> to get a list of valid folder names, including the correct name of the <b>Sent</b> folder in your mailbox. You can also use this option to send emails to a dedicated IMAP folder of your choice.</p><p>This feature requires setting up <b>git</b> <b>imap-send</b>. See <b><a href="/docs/linux/man/1-git-imap-send/">git-imap-send</a></b>(1) for instructions.</p> <p>--use-imap-only, --no-use-imap-only</p>
<p>If this is set, all emails will only be copied to the IMAP folder specified with <b>--imap-sent-folder</b> or <b>sendemail.imapSentFolder</b> and will not be sent to the recipients. Useful if you just want to create a draft of the emails and use another email client to send them. If disabled with <b>--no-use-imap-only</b>, the emails will be sent like usual. Disabled by default, but the <b>sendemail.useImapOnly</b> configuration variable can be used to enable it.</p><p>This feature requires setting up <b>git</b> <b>imap-send</b>. See <b><a href="/docs/linux/man/1-git-imap-send/">git-imap-send</a></b>(1) for instructions.</p> <p>--batch-size=&lt;num&gt;</p>
<p>Some email servers (e.g. <i>smtp.163.com</i>) limit the number of emails to be sent per session (connection) and this will lead to a failure when sending many messages. With this option, send-email will disconnect after sending <i>&lt;num&gt;</i> messages and wait for a few seconds (see <b>--relogin-delay</b>) and reconnect, to work around such a limit. You may want to use some form of credential helper to avoid having to retype your password every time this happens. Defaults to the <b>sendemail.smtpBatchSize</b> configuration variable.</p>
<p>--relogin-delay=&lt;int&gt;</p>
<p>Waiting <i>&lt;int&gt;</i> seconds before reconnecting to SMTP server. Used together with <b>--batch-size</b> option. Defaults to the <b>sendemail.smtpReloginDelay</b> configuration variable.</p> <h3>Automating</h3>
<p>--no-to, --no-cc, --no-bcc</p>
<p>Clear any list of <b>To:</b>, <b>Cc:</b>, <b>Bcc:</b> addresses previously set via config.</p>
<p>--no-identity</p>
<p>Clear the previously read value of <b>sendemail.identity</b> set via config, if any.</p>
<p>--to-cmd=&lt;command&gt;</p>
<p>Specify a command to execute once per patch file which should generate patch file specific <b>To:</b> entries. Output of this command must be single email address per line. Default is the value of <b>sendemail.toCmd</b> configuration value.</p>
<p>--cc-cmd=&lt;command&gt;</p>
<p>Specify a command to execute once per patch file which should generate patch file specific <b>Cc:</b> entries. Output of this command must be single email address per line. Default is the value of <b>sendemail.ccCmd</b> configuration value.</p>
<p>--header-cmd=&lt;command&gt;</p>
<p>Specify a command that is executed once per outgoing message and output RFC 2822 style header lines to be inserted into them. When the <b>sendemail.headerCmd</b> configuration variable is set, its value is always used. When <b>--header-cmd</b> is provided at the command line, its value takes precedence over the <b>sendemail.headerCmd</b> configuration variable.</p>
<p>--no-header-cmd</p>
<p>Disable any header command in use.</p>
<p>--chain-reply-to, --no-chain-reply-to</p>
<p>If this is set, each email will be sent as a reply to the previous email sent. If disabled with <b>--no-chain-reply-to</b>, all emails after the first will be sent as replies to the first email sent. When using this, it is recommended that the first file given be an overview of the entire patch series. Disabled by default, but the <b>sendemail.chainReplyTo</b> configuration variable can be used to enable it.</p>
<p>--identity=&lt;identity&gt;</p>
<p>A configuration identity. When given, causes values in the <b>sendemail.</b><i>&lt;identity&gt;</i> subsection to take precedence over values in the <b>sendemail</b> section. The default identity is the value of <b>sendemail.identity</b>.</p>
<p>--signed-off-by-cc, --no-signed-off-by-cc</p>
<p>If this is set, add emails found in the <b>Signed-off-by</b> trailer or <b>Cc:</b> lines to the cc list. Default is the value of <b>sendemail.signedOffByCc</b> configuration value; if that is unspecified, default to <b>--signed-off-by-cc</b>.</p>
<p>--cc-cover, --no-cc-cover</p>
<p>If this is set, emails found in <b>Cc:</b> headers in the first patch of the series (typically the cover letter) are added to the cc list for each email set. Default is the value of <b>sendemail.ccCover</b> configuration value; if that is unspecified, default to <b>--no-cc-cover</b>.</p>
<p>--to-cover, --no-to-cover</p>
<p>If this is set, emails found in <b>To:</b> headers in the first patch of the series (typically the cover letter) are added to the to list for each email set. Default is the value of <b>sendemail.toCover</b> configuration value; if that is unspecified, default to <b>--no-to-cover</b>.</p>
<p>--suppress-cc=&lt;category&gt;</p>
<p>Specify an additional category of recipients to suppress the auto-cc of:</p>
<p>•<b>author</b> will avoid including the patch author.</p>

<p>•<b>self</b> will avoid including the sender.</p>

<p>•<b>cc</b> will avoid including anyone mentioned in Cc lines in the patch header except for self (use <b>self</b> for that).</p>

<p>•<b>bodycc</b> will avoid including anyone mentioned in Cc lines in the patch body (commit message) except for self (use <b>self</b> for that).</p>

<p>•<b>sob</b> will avoid including anyone mentioned in the Signed-off-by trailers except for self (use <b>self</b> for that).</p>

<p>•<b>misc-by</b> will avoid including anyone mentioned in Acked-by, Reviewed-by, Tested-by and other &quot;-by&quot; lines in the patch body, except Signed-off-by (use <b>sob</b> for that).</p>

<p>•<b>cccmd</b> will avoid running the --cc-cmd.</p>

<p>•<b>body</b> is equivalent to <b>sob</b> + <b>bodycc</b> + <b>misc-by</b>.</p>

<p>•<b>all</b> will suppress all auto cc values.</p>
<p>Default is the value of <b>sendemail.suppressCc</b> configuration value; if that is unspecified, default to <b>self</b> if <b>--suppress-from</b> is specified, as well as <b>body</b> if <b>--no-signed-off-by-cc</b> is specified.</p> <p>--suppress-from, --no-suppress-from</p>
<p>If this is set, do not add the <b>From:</b> address to the <b>Cc:</b> list. Default is the value of <b>sendemail.suppressFrom</b> configuration value; if that is unspecified, default to <b>--no-suppress-from</b>.</p>
<p>--thread, --no-thread</p>
<p>If this is set, the <b>In-Reply-To</b> and <b>References</b> headers will be added to each email sent. Whether each mail refers to the previous email (<b>deep</b> threading per <b>git</b> <b>format-patch</b> wording) or to the first email (<b>shallow</b> threading) is governed by <b>--</b>[<b>no-</b>]<b>chain-reply-to</b>.</p><p>If disabled with <b>--no-thread</b>, those headers will not be added (unless specified with <b>--in-reply-to</b>). Default is the value of the <b>sendemail.thread</b> configuration value; if that is unspecified, default to <b>--thread</b>.</p>
<p>It is up to the user to ensure that no In-Reply-To header already exists when <b>git</b> <b>send-email</b> is asked to add it (especially note that <b>git</b> <b>format-patch</b> can be configured to do the threading itself). Failure to do so may not produce the expected result in the recipient’s MUA.</p> <p>--mailmap, --no-mailmap</p>
<p>Use the mailmap file (see <b><a href="/docs/linux/man/5-gitmailmap/">gitmailmap</a></b>(5)) to map all addresses to their canonical real name and email address. Additional mailmap data specific to <b>git</b> <b>send-email</b> may be provided using the <b>sendemail.mailmap.file</b> or <b>sendemail.mailmap.blob</b> configuration values. Defaults to <b>sendemail.mailmap</b>.</p> <h3>Administering</h3>
<p>--confirm=&lt;mode&gt;</p>
<p>Confirm just before sending:</p>
<p>•<b>always</b> will always confirm before sending.</p>

<p>•<b>never</b> will never confirm before sending.</p>

<p>•<b>cc</b> will confirm before sending when send-email has automatically added addresses from the patch to the Cc list.</p>

<p>•<b>compose</b> will confirm before sending the first message when using --compose.</p>

<p>•<b>auto</b> is equivalent to <b>cc</b> + <b>compose</b>.</p>
<p>Default is the value of <b>sendemail.confirm</b> configuration value; if that is unspecified, default to <b>auto</b> unless any of the suppress options have been specified, in which case default to <b>compose</b>.</p> <p>--dry-run</p>
<p>Do everything except actually send the emails.</p>
<p>--format-patch, --no-format-patch</p>
<p>When an argument may be understood either as a reference or as a file name, choose to understand it as a format-patch argument (<b>--format-patch</b>) or as a file name (<b>--no-format-patch</b>). By default, when such a conflict occurs, <b>git</b> <b>send-email</b> will fail.</p>
<p>--quiet</p>
<p>Make <b>git</b> <b>send-email</b> less verbose. One line per email should be all that is output.</p>
<p>--validate, --no-validate</p>
<p>Perform sanity checks on patches. Currently, validation means the following:</p>
<p>•Invoke the sendemail-validate hook if present (see <b><a href="/docs/linux/man/5-githooks/">githooks</a></b>(5)).</p>

<p>•Warn of patches that contain lines longer than 998 characters unless a suitable transfer encoding (<b>auto</b>, <b>base64</b>, or <b>quoted-printable</b>) is used; this is due to SMTP limits as described by <b>https://www.ietf.org/rfc/rfc5322.txt</b>.</p>
<p>Default is the value of <b>sendemail.validate</b>; if this is not set, default to <b>--validate</b>.</p> <p>--force</p>
<p>Send emails even if safety checks would prevent it.</p> <h3>Information</h3>
<p>--dump-aliases</p>
<p>Instead of the normal operation, dump the shorthand alias names from the configured alias file(s), one per line in alphabetical order. Note that this only includes the alias name and not its expanded email addresses. See <b>sendemail.aliasesFile</b> for more information about aliases.</p>
<p>--translate-aliases</p>
<p>Instead of the normal operation, read from standard input and interpret each line as an email alias. Translate it according to the configured alias file(s). Output each translated name and email address to standard output, one per line. See <b>sendemail.aliasFile</b> for more information about aliases.</p> <h2>CONFIGURATION</h2>
<p>Everything below this line in this section is selectively included from the <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) documentation. The content is the same as what’s found there:</p>
<p>sendemail.identity</p>
<p>A configuration identity. When given, causes values in the <b>sendemail.</b><i>&lt;identity&gt;</i> subsection to take precedence over values in the <b>sendemail</b> section. The default identity is the value of <b>sendemail.identity</b>.</p>
<p>sendemail.smtpEncryption</p>
<p>See <b><a href="/docs/linux/man/1-git-send-email/">git-send-email</a></b>(1) for description. Note that this setting is not subject to the <b>identity</b> mechanism.</p>
<p>sendemail.smtpSSLCertPath</p>
<p>Path to ca-certificates (either a directory or a single file). Set it to an empty string to disable certificate verification.</p>
<p>sendemail.smtpSSLClientCert</p>
<p>Path to the client certificate file to present if requested by the server. This is required when the server is set up to verify client certificates. If the corresponding private key is not included in the file, it must be supplied using <b>sendemail.smtpSSLClientKey</b> or the <b>--smtp-ssl-client-key</b> option.</p>
<p>sendemail.smtpSSLClientKey</p>
<p>Path to the client private key file that corresponds to the client certificate. To avoid misconfiguration, this configuration must be used in conjunction with <b>sendemail.smtpSSLClientCert</b> or the <b>--smtp-ssl-client-cert</b> option. If the client key is included in the client certificate, the choice of private key depends on the format of the certificate. Visit <b>https://metacpan.org/pod/IO::Socket::SSL</b> for more details.</p>
<p>sendemail.&lt;identity&gt;.*</p>
<p>Identity-specific versions of the <b>sendemail.*</b> parameters found below, taking precedence over those when this identity is selected, through either the command-line or <b>sendemail.identity</b>.</p>
<p>sendemail.multiEdit</p>
<p>If <b>true</b> (default), a single editor instance will be spawned to edit files you have to edit (patches when <b>--annotate</b> is used, and the summary when <b>--compose</b> is used). If <b>false</b>, files will be edited one after the other, spawning a new editor each time.</p>
<p>sendemail.confirm</p>
<p>Sets the default for whether to confirm before sending. Must be one of <b>always</b>, <b>never</b>, <b>cc</b>, <b>compose</b>, or <b>auto</b>. See <b>--confirm</b> in the <b><a href="/docs/linux/man/1-git-send-email/">git-send-email</a></b>(1) documentation for the meaning of these values.</p>
<p>sendemail.mailmap</p>
<p>If <b>true</b>, makes <b><a href="/docs/linux/man/1-git-send-email/">git-send-email</a></b>(1) assume <b>--mailmap</b>, otherwise assume <b>--no-mailmap</b>. <b>False</b> by default.</p>
<p>sendemail.mailmap.file</p>
<p>The location of a <b><a href="/docs/linux/man/1-git-send-email/">git-send-email</a></b>(1) specific augmenting mailmap file. The default mailmap and <b>mailmap.file</b> are loaded first. Thus, entries in this file take precedence over entries in the default mailmap locations. See <b><a href="/docs/linux/man/5-gitmailmap/">gitmailmap</a></b>(5).</p>
<p>sendemail.mailmap.blob</p>
<p>Like <b>sendemail.mailmap.file</b>, but consider the value as a reference to a blob in the repository. Entries in <b>sendemail.mailmap.file</b> take precedence over entries here. See <b><a href="/docs/linux/man/5-gitmailmap/">gitmailmap</a></b>(5).</p>
<p>sendemail.aliasesFile</p>
<p>To avoid typing long email addresses, point this to one or more email aliases files. You must also supply <b>sendemail.aliasFileType</b>.</p>
<p>sendemail.aliasFileType</p>
<p>Format of the file(s) specified in sendemail.aliasesFile. Must be one of <b>mutt</b>, <b>mailrc</b>, <b>pine</b>, <b>elm</b>, <b>gnus</b>, or <b>sendmail</b>.</p><p>What an alias file in each format looks like can be found in the documentation of the email program of the same name. The differences and limitations from the standard formats are described below:</p>
<p>sendmail</p> 
<p>•Quoted aliases and quoted addresses are not supported: lines that contain a &quot; symbol are ignored.</p>

<p>•Redirection to a file (<b>/path/name</b>) or pipe (|<b>command</b>) is not supported.</p>

<p>•File inclusion (<b>:include:</b> <b>/path/name</b>) is not supported.</p>

<p>•Warnings are printed on the standard error output for any explicitly unsupported constructs, and any other lines that are not recognized by the parser.</p> <p>sendemail.annotate, sendemail.bcc, sendemail.cc, sendemail.ccCmd, sendemail.chainReplyTo, sendemail.envelopeSender, sendemail.from, sendemail.headerCmd, sendemail.signedOffByCc, sendemail.smtpPass, sendemail.suppressCc, sendemail.suppressFrom, sendemail.to, sendemail.toCmd, sendemail.smtpDomain, sendemail.smtpServer, sendemail.smtpServerPort, sendemail.smtpServerOption, sendemail.smtpUser, sendemail.imapSentFolder, sendemail.useImapOnly, sendemail.thread, sendemail.transferEncoding, sendemail.validate, sendemail.xmailer</p>
<p>These configuration variables all provide a default for <b><a href="/docs/linux/man/1-git-send-email/">git-send-email</a></b>(1) command-line options. See its documentation for details.</p>
<p>sendemail.outlookidfix</p>
<p>If <b>true</b>, makes <b><a href="/docs/linux/man/1-git-send-email/">git-send-email</a></b>(1) assume <b>--outlook-id-fix</b>, and if <b>false</b> assume <b>--no-outlook-id-fix</b>. If not specified, it will behave the same way as if <b>--outlook-id-fix</b> is not specified.</p>
<p>sendemail.signedOffCc (deprecated)</p>
<p>Deprecated alias for <b>sendemail.signedOffByCc</b>.</p>
<p>sendemail.smtpBatchSize</p>
<p>Number of messages to be sent per connection, after that a relogin will happen. If the value is <b>0</b> or undefined, send all messages in one connection. See also the <b>--batch-size</b> option of <b><a href="/docs/linux/man/1-git-send-email/">git-send-email</a></b>(1).</p>
<p>sendemail.smtpReloginDelay</p>
<p>Seconds to wait before reconnecting to the smtp server. See also the <b>--relogin-delay</b> option of <b><a href="/docs/linux/man/1-git-send-email/">git-send-email</a></b>(1).</p>
<p>sendemail.forbidSendmailVariables</p>
<p>To avoid common misconfiguration mistakes, <b><a href="/docs/linux/man/1-git-send-email/">git-send-email</a></b>(1) will abort with a warning if any configuration options for <b>sendmail</b> exist. Set this variable to bypass the check.</p> <h2>EXAMPLES OF SMTP SERVERS</h2> <h3>Use Gmail as the SMTP Server</h3>
<p>To use <b>git</b> <b>send-email</b> to send your patches through the Gmail SMTP server, edit <b>~/.gitconfig</b> to specify your account settings:</p>
 <pre>[sendemail]
        smtpEncryption = ssl
        smtpServer = smtp.gmail.com
        smtpUser = yourname@gmail.com
        smtpServerPort = 465</pre> 
<p>Gmail does not allow using your regular password for <b>git</b> <b>send-email</b>. If you have multi-factor authentication set up on your Gmail account, you can generate an app-specific password for use with <b>git</b> <b>send-email</b>. Visit <b>https://security.google.com/settings/security/apppasswords</b> to create it.</p>
<p>Alternatively, instead of using an app-specific password, you can use OAuth2.0 authentication with Gmail. OAuth2.0 is more secure than app-specific passwords, and works regardless of whether you have multi-factor authentication set up. <b>OAUTHBEARER</b> and <b>XOAUTH2</b> are common mechanisms used for this type of authentication. Gmail supports both of them. As an example, if you want to use <b>OAUTHBEARER</b>, edit your <b>~/.gitconfig</b> file and add <b>smtpAuth</b> <b>=</b> <b>OAUTHBEARER</b> to your account settings:</p>
 <pre>[sendemail]
        smtpEncryption = ssl
        smtpServer = smtp.gmail.com
        smtpUser = yourname@gmail.com
        smtpServerPort = 465
        smtpAuth = OAUTHBEARER</pre> 
<p>Another alternative is using a tool developed by Google known as <b>sendgmail</b>[1] to send emails using <b>git</b> <b>send-email</b>.</p> <h3>Use Microsoft Outlook as the SMTP Server</h3>
<p>Unlike Gmail, Microsoft Outlook no longer supports app-specific passwords. Therefore, OAuth2.0 authentication must be used for Outlook. Also, it only supports <b>XOAUTH2</b> authentication mechanism.</p>
<p>Edit <b>~/.gitconfig</b> to specify your account settings for Outlook and use its SMTP server with <b>git</b> <b>send-email</b>:</p>
 <pre>[sendemail]
        smtpEncryption = tls
        smtpServer = smtp.office365.com
        smtpUser = yourname@outlook.com
        smtpServerPort = 587
        smtpAuth = XOAUTH2</pre>  <h2>SENDING PATCHES</h2>
<p>Once your commits are ready to be sent to the mailing list, run the following commands:</p>
 <pre>$ git format-patch --cover-letter -M origin/master -o outgoing/
$ edit outgoing/0000-*
$ git send-email outgoing/*</pre> <p>The first time you run it, you will be prompted for your credentials. Enter the app-specific or your regular password as appropriate.</p>
<p>If you have a credential helper configured (see <b><a href="/docs/linux/man/1-git-credential/">git-credential</a></b>(1)), the password will be saved in the credential store so you won’t have to type it the next time.</p>
<p>If you are using OAuth2.0 authentication, you need to use an access token in place of a password when prompted. Various OAuth2.0 token generators are available online. Community maintained credential helpers are also available:</p>

<p>•<b>git-credential-gmail</b>[2] (cross platform, dedicated helper for authenticating Gmail accounts)</p>

<p>•<b>git-credential-outlook</b>[2] (cross platform, dedicated helper for authenticating Microsoft Outlook accounts)</p>

<p>•<b>git-credential-yahoo</b>[2] (cross platform, dedicated helper for authenticating Yahoo accounts)</p>

<p>•<b>git-credential-aol</b>[2] (cross platform, dedicated helper for authenticating AOL accounts)</p>
<p>You can also see <b><a href="/docs/linux/man/7-gitcredentials/">gitcredentials</a></b>(7) for more OAuth based authentication helpers.</p>
<p>Proton Mail does not provide an SMTP server to send emails. If you are a paid customer of Proton Mail, you can use <b>Proton Mail Bridge</b>[3] officially provided by Proton Mail to create a local SMTP server for sending emails. For both free and paid users, community maintained projects like <b>git-protonmail</b>[2] can be used.</p>
<p>Note: the following core Perl modules that may be installed with your distribution of Perl are required:</p>
<p><b>MIME::Base64</b>[4], <b>MIME::QuotedPrint</b>[5], <b>Net::Domain</b>[6] and <b>Net::SMTP</b>[7].</p>
<p>These additional Perl modules are also required:</p>
<p><b>Authen::SASL</b>[8] and <b>Mail::Address</b>[9].</p> <h3>Exploiting the <b>sendmailCmd</b> option of <b>git</b> <b>send-email</b></h3>
<p>Apart from sending emails via an SMTP server, <b>git</b> <b>send-email</b> can also send emails through any application that supports sendmail-like commands. You can read documentation of <b>--sendmail-cmd=</b><i>&lt;command&gt;</i> above for more information. This ability can be very useful if you want to use another application as an SMTP client for <b>git</b> <b>send-email</b>, or if your email provider uses proprietary APIs instead of SMTP to send emails.</p>
<p>As an example, lets see how to configure <b>msmtp</b>[10], a popular SMTP client found in many Linux distributions. Edit <b>~/.gitconfig</b> to instruct <b>git-send-email</b> to use it for sending emails.</p>
 <pre>[sendemail]
        sendmailCmd = /usr/bin/msmtp # Change this to the path where msmtp is installed</pre> 
<p>Links of a few such community maintained helpers are:</p>

<p>•<b>msmtp</b>[10] (popular SMTP client with many features, available for Linux and macOS)</p>

<p>•<b>git-protonmail</b>[2] (cross platform client that can send emails using the ProtonMail API)</p>

<p>•<b>git-msgraph</b>[2] (cross platform client that can send emails using the Microsoft Graph API)</p> <h2>CAVEATS</h2>
<p>The output from <b><a href="/docs/linux/man/1-git-format-patch/">git-format-patch</a></b>(1) can lead to a different commit message when applied with <b><a href="/docs/linux/man/1-git-am/">git-am</a></b>(1). The patch that is applied may also be different from the one that was generated, or patch application may fail outright.</p>
<p>Any line that is of the form:</p>

<p>•three-dashes and end-of-line, or</p>

<p>•a line that begins with <b>diff</b> <b>-</b>, or</p>

<p>•a line that begins with `Index: `</p>
<p>is taken as the beginning of a patch, and the commit log message is terminated before the first occurrence of such a line.</p>
<p>Note that this is especially problematic for unindented diffs that occur in the commit message; the diff in the commit message might get applied along with the patch section, or the patch application machinery might trip up because the patch target doesn’t apply. This could for example be caused by a diff in a Markdown code block.</p>
<p>The solution for this is to indent the diff or other text that could cause problems.</p>
<p>This loss of fidelity might be simple to notice if you are applying patches directly from a mailbox. However, changes originating from Git could be applied in bulk, in which case this would be much harder to notice. This could for example be a Linux distribution which uses patch files to apply changes on top of the commits from the upstream repositories. This goes to show that this behavior does not only impact email workflows.</p>
<p>Given these limitations, one might be tempted to use a general-purpose utility like <b><a href="/docs/linux/man/1-patch/">patch</a></b>(1) instead. However, <b><a href="/docs/linux/man/1-patch/">patch</a></b>(1) will not only look for unindented diffs (like <b><a href="/docs/linux/man/1-git-am/">git-am</a></b>(1)) but will try to apply indented diffs as well.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-format-patch/">git-format-patch</a></b>(1), <b><a href="/docs/linux/man/1-git-imap-send/">git-imap-send</a></b>(1), <a href="/docs/linux/man/5-mbox/">mbox</a>(5)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>sendgmail</dd>
</dl>
<p>https://github.com/google/gmail-oauth2-tools/tree/master/go/sendgmail</p>
<dl> 
<dt> 2.</dt> 
<dd>git-credential-gmail</dd>
</dl>
<p>https://github.com/AdityaGarg8/git-credential-email</p>
<dl> 
<dt> 3.</dt> 
<dd>Proton Mail Bridge</dd>
</dl>
<p>https://proton.me/mail/bridge</p>
<dl> 
<dt> 4.</dt> 
<dd>MIME::Base64</dd>
</dl>
<p>https://metacpan.org/pod/MIME::Base64</p>
<dl> 
<dt> 5.</dt> 
<dd>MIME::QuotedPrint</dd>
</dl>
<p>https://metacpan.org/pod/MIME::QuotedPrint</p>
<dl> 
<dt> 6.</dt> 
<dd>Net::Domain</dd>
</dl>
<p>https://metacpan.org/pod/Net::Domain</p>
<dl> 
<dt> 7.</dt> 
<dd>Net::SMTP</dd>
</dl>
<p>https://metacpan.org/pod/Net::SMTP</p>
<dl> 
<dt> 8.</dt> 
<dd>Authen::SASL</dd>
</dl>
<p>https://metacpan.org/pod/Authen::SASL</p>
<dl> 
<dt> 9.</dt> 
<dd>Mail::Address</dd>
</dl>
<p>https://metacpan.org/pod/Mail::Address</p>
<dl> 
<dt>10.</dt> 
<dd>msmtp</dd>
</dl>
<p>https://marlam.de/msmtp/</p>

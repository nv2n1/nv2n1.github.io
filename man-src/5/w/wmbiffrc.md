---
title: "wmbiffrc(5)"
name: "wmbiffrc"
section: "5"
letter: "w"
url: "/docs/linux/man/5-wmbiffrc/"
description: "wmbiffrc – configuration file for wmbiff(1)"
---

<p>wmbiffrc – configuration file for <b>wmbiff</b>(1)</p>
 <h2>DESCRIPTION</h2>
<p><b>WMbiff</b> is a mail notification tool for the WindowMaker and AfterStep window managers. It can handle up to 5 mailboxes, more when run using other window managers. You can define actions on mouse clicks for the different mailboxes. This manpage explains the different options which can be specified in a user's wmbiffrc.</p>
 <h2>OPTIONS</h2>
<p>Each option takes the form <i>option[.mbox]</i> = <i>value</i>. Comments must be preceded by pound signs (#).</p>
<p>The supported configuration options are:</p>

<dl> 
<dt><b>certfile</b></dt> 
<dd>File that holds TLS (SSL) certificates. If specified, wmbiff will check certificates and exit on a failure, so your password is secure. If not present, wmbiff will trust all certificates and may be vulnerable to a man-in-the-middle attack. WMbiff's will not prompt if you want to accept new certificates. Instead, wmbiff expects your mail client to keep certificates in a file. For example, if mutt is your mailreader, you may add:  </dd>
</dl>
<p>certfile=/home/&lt;me&gt;/.muttsslcerts</p>
<dl> 
<dt><b>tls</b></dt> 
<dd>Specify cipher suite preferences on a TLS session. Can be a predefined value from gnults or a custom value. Default value is: <i>NORMAL</i>. <p>gnutls predefined values:</p>  </dd>
</dl>
<p><i>PERFORMANCE</i> (gnutls &gt;= 2.2.0)</p>
<p><i>NORMAL</i> (gnutls &gt;= 2.2.0)</p>
<p><i>SECURE128</i> (gnutls &gt;= 2.2.0)</p>
<p><i>SECURE192</i> (gnutls &gt;= 3.0.0)</p>
<p><i>SECURE256</i> (gnutls &gt;= 2.2.0)</p>
<p><i>SUITEB128</i> (gnutls &gt;= 3.0.0)</p>
<p><i>SUITEB192</i> (gnutls &gt;= 3.0.0)</p>
<p><i>EXPORT</i> (gnutls &gt;= 2.2.0)</p>
<p><i>NONE</i> (gnutls &gt;= 2.2.0)</p> <dl> 
<dt>See <b>http://gnutls.org/manual/gnutls.html#Priority-Strings</b> for more details.</dt> 

</dl> <dl> 
<dt><b>interval</b></dt> 
<dd>Global interval between mailbox checking. Value is the number of seconds, 5 is the default.</dd> 
<dt><b>askpass</b></dt> 
<dd>Program run to ask for IMAP passwords, if left empty in the configuration file. The default is /usr/bin/ssh-askpass. Can be specified on a per-mailbox basis.</dd> 
<dt><b>skinfile</b></dt> 
<dd>XPM pixmap file to load for the background. If not a full path, wmbiff will search /usr/share/wmbiff/skins, /usr/share/wmbiff, /usr/local/share/wmbiff, and the current directory for the pixmap file.</dd> 
<dt><b>globalnotify</b></dt> 
<dd>Command to be executed when new mail is received in any mailbox. Set notify.n to override this option for mailbox n.</dd> 
<dt><b>label.n</b></dt> 
<dd>Specifies the displayed label for a mailbox. It can be up to five characters long.</dd> 
<dt><b>path.n</b></dt> 
<dd>Path to the mailbox, local or remote one. Path lines start with a prefix, which specifies the type of wmbiff box you're setting up. The following types are supported:</dd>
</dl> <dl> 
<dt><i>mbox</i></dt> 
<dd>This is a local mbox mailbox. After the prefix, you only need to put the path to the mailbox wmbiff needs to read. Local mboxes may be specified using shell commands enclosed in back-ticks. (`s.)</dd>
</dl>
<p>mbox:/path/to/mail/debian-devel</p>
<dl> 
<dt><i>maildir</i></dt> 
<dd>This works just like <i>mbox</i> above.</dd>
</dl>
<p>maildir:[:<i>flags</i>:]/path/to/mail/bugtraq/</p><dl> 
<dt><i>flags</i> can one or more of:</dt> 
 
<dt><i>F</i></dt> 
<dd>Flush directory caches by creating (then deleting) a temporary file in each maildir prior to checking. This hack speeds up checking network-mounted maildirs in cases where directory caching can cause unwanted delays (eg. SFS-mounted maildirs).</dd>
</dl> <dl> 
<dt><i>pop3</i></dt> 
<dd>Using this type, WMBiff will check for mail on a pop3 server using the specified username, password, host and an optional port number (defaulting to 110). If your password contains a special character, eg. '@' or ':', use the second path format. See Authentication below for a description of the auth field.</dd>
</dl>
<p>pop3:user:passwd@server[:port] [auth]</p>
<p>pop3:user passwd server[ port] [auth]</p>
<dl> 
<dt><i>pop3s</i></dt> 
<dd>Exactly like pop3, only uses TLS (SSL) when built with gnutls and defaults to port 995. This copy of WMBiff was compiled with GNUTLS.</dd> 
<dt><i>imap</i></dt> 
<dd>These are IMAP4 boxes. As with pop3, WMBiff will report the status of an IMAP4 mbox using the given values. This type accepts user, optional password, host and optional path to mailbox and port number. See Authentication below for a description of the auth field. The password may be left empty: see askpass above for information on password prompting. If your password includes a @, use the space delimited form. If it contains a space or #, use the askpass option instead. The mailbox field may be quoted, e.g., server/&quot;Mail/Eggs and Spam&quot;. Mailboxes in subfolders may be described as /INBOX.subfolder by some servers and /Mail/subfolder by others.</dd>
</dl>
<p>imap:user:passwd@server[/mailbox][:port] [auth]</p>
<p>imap:user:@server[/mailbox][:port] [auth]</p>
<p>imap:user passwd server[/mailbox][ port] [auth]</p>
<p>imap:user:passwd@server[/&quot;mail box&quot;][:port] [auth]</p>
<dl> 
<dt><i>imaps</i></dt> 
<dd>These are IMAP4 boxes wrapped in a TLS (SSL) connection. This copy of WMBiff was compiled with GNUTLS. Parameters are the same as those for ordinary IMAP4 boxes. Port defaults to 993. If 143 is specified, WMBiff will attempt to connect unencrypted but negotiate TLS using IMAP's STARTTLS command. TLS support uses GNUTLS, which is under development and may be insecure. See the imap format above for additional detail about specifying your password.</dd>
</dl>
<p>imaps:user:passwd@server[/mailbox][:port] [auth]</p>
<p>imaps:user:@server[/mailbox][:port] [auth]</p>
<p>imaps:user passwd server[/mailbox][ port] [auth]</p>
<dl> 
<dt><i>shell</i></dt> 
<dd>With this keyword, wmbiff will launch the specified shell command and read its output (STDOUT) expecting an integer message count or a three-character string. If &quot;new&quot; is in the first line, the string or number will be displayed in yellow. The behavior of this experimental keyword is likely to change in future revisions.</dd>
</dl>
<p>shell:::/path/to/command shell:::lpq | grep Queue | awk '{print $2}'</p> <dl> 
<dt><b>notify.n</b></dt> 
<dd>Command to be executed on new mail arrival in the given mailbox. Accepts the special keyword &quot;beep&quot; to use the pc speaker.</dd> 
<dt><b>action.n</b></dt> 
<dd>Command to be executed on left mouse click on a mailbox label. Accepts the special keyword &quot;msglst&quot; to pop up a window of recent message headers from IMAP or POP3 mailboxes when the left mouse button is held.</dd> 
<dt><b>buttontwo.n</b></dt> 
<dd>Command to be executed on middle mouse click on a mailbox level. Accepts the special keyword &quot;msglst&quot; to pop up a window of recent message headers from IMAP or POP3 mailboxes when the middle mouse button is held.</dd> 
<dt><b>interval.n</b></dt> 
<dd>Per mailbox check interval. Value is the amount of seconds between checkings, default is the global interval.</dd> 
<dt><b>fetchinterval.n</b></dt> 
<dd>Interval between mail auto-fetching. Values accept 0 to disable, -1 for autofetching on new mail arrival, and positive values for a given interval in seconds.</dd> 
<dt><b>fetchcmd.n</b></dt> 
<dd>Command to be executed to fetch mail. If not specified, fetching through wmbiff is disabled completely. Accepts the special keyword &quot;msglst&quot; to pop up a window of recent message headers from IMAP and POP3 mailboxes when the right mouse button is held down, though not when fetchinterval is nonzero.</dd> 
<dt><b>debug.n</b></dt> 
<dd>Show debugging messages from this mailbox. Currently supported values are &quot;all&quot; and &quot;none&quot;. The -debug option to wmbiff overrides this setting. Since IMAP uses a single connection per server, per-mailbox debugging may not  </dd>
</dl> <h2>SIZING</h2>
<p>WMBiff will automatically size its window to the number of configured mailboxes. While WindowMaker's Dock and AfterStep's Wharf expect square, 64x64 applets, other window managers, such as Blackbox or Openbox do not have this limitation. This uncharacteristic &quot;dockapp&quot; behavior is intended to help those users who don't have exactly five mailboxes to watch.</p>
<p>To preserve the old-style five-mailbox window even when you have only two, add <i>path.4=&lt;space&gt;&lt;space&gt;</i> to configure a blank 5th mailbox.</p>
<p>To use the new-style sizing, just configure as many mailboxes as you want.</p>
 <h2>AUTHENTICATION</h2>
<p>Authentication methods include &quot;cram-md5&quot;, &quot;apop&quot; (for Pop3), and &quot;plaintext&quot;. &quot;cram-md5&quot; and &quot;apop&quot; are only available when wmbiff is compiled with libgcrypt. This copy of WMBiff was compiled with gcrypt. Authentication methods are tried in the following order: cram-md5, apop, plaintext.</p>
<p>Each authentication method will be tried unless a list is included in the [auth] field. For example, append &quot;cram-md5 apop&quot; if you don't want your password to be sent in cleartext over the network. Conversely, append &quot;plaintext&quot; if you don't want wmbiff to bother with other authentication methods. Leaving authentication methods unspecified should be reasonably safe. The order of entries in the [auth] list is not currently considered.</p>
 <h2>TROUBLESHOOTING</h2>
<p>For problems authenticating to servers, try specifying the authentication method explicitly as described above: sometimes a failed attempt to authenticate can cause later failures. Some servers claim to support cram-md5 but fail: telling wmbiff not to try can help.</p>
<p>For other problems, run wmbiff with the -debug option. See wmbiff(1) for details.</p>
<p>While editing .wmbiffrc, you may find it useful to restart wmbiff using either control-shift mouse button 1, or killall -USR1 wmbiff.</p>

 <h2>FILES</h2>
<dl> 
<dt><i>~/.wmbiffrc</i></dt> 
<dd>per-user wmbiff configuration file.  </dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Jordi Mallach &lt;jordi@debian.org&gt;, originally for the Debian system (but may be used by others).</p>
 <h2>SEE ALSO</h2>
<dl> 
<dt><b>wmbiff</b>(1)</dt> 

</dl>
<p><i>/usr/share/doc/wmbiff/examples/sample.wmbiffrc</i> (or equivalent on your system)</p>

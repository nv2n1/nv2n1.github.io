---

title: "spamass-milter(1)"
name: "spamass-milter"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spamass-milter/"
description: "spamass-milter – sendmail milter for passing emails through SpamAssassin"
---

<p><code>spamass-milter</code> – sendmail milter for passing emails through SpamAssassin</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>spamass-milter</code></td> <td><code>-p</code> <var>socket</var> [<code>-b</code>|<code>-B</code> <var>spamaddress</var>] [<code>-C</code> <code>-rejectcode</code>] [<code>-d</code> <var>debugflags</var>] [<code>-D</code> <var>host</var>] [<code>-e</code> <var>defaultdomain</var>] [<code>-f</code>] [<code>-g</code> <var>group</var>] [<code>-i</code> <var>networks</var>] [<code>-I</code>] [<code>-m</code>] [<code>-M</code>] [<code>-P</code> <var>pidfile</var>] [<code>-r</code> <var>nn</var>] [<code>-r</code> <code>-rejectmsg</code>] [<code>-u</code> <var>defaultuser</var>] [<code>-x</code>] [<code>-S</code> <code>-/path/to/sendmail</code>] [<code>--</code> <var>spamc flags ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>spamass-milter</code> utility is a sendmail milter that checks and modifies incoming email messages with SpamAssassin.</p>
<p>The following options are available:</p>
<dl> 
<dt><code>-p</code> <var>socket</var></dt> 
<dd>Specifies the pathname of a socket to create for communication with <code>sendmail</code>. If it is removed, <code>sendmail</code> will not be able to access the milter. This may cause messages to bounce, queue, or be passed through unmiltered, depending on the parameters in <code>sendmail</code>'s .cf file.</dd> 
<dt><code>-b</code> <var>spamaddress</var></dt> 
<dd>Redirects tagged spam to the specified email address. All envelope recipients are removed, and inserted into the message as ‘<code>X-Spam-Orig-To:</code>’ headers.</dd> 
<dt><code>-B</code> <var>spamaddress</var></dt> 
<dd>Same as <code>-b</code>, except the original recipients are retained. Only one of <code>-b</code> and <code>-B</code> may be used.</dd> 
<dt><code>-C</code> <var>rejectcode</var></dt> 
<dd>Mail that is rejected is rejected by default with a 5.7.1 code. This option allows that to be overridden. See also, -R <code>-S</code> option.</dd> 
<dt><code>-d</code> <var>debugflags</var></dt> 
<dd>Enables logging. <var>debugflags</var> is a comma-separated list of tokens: <dl> 
<dt>func</dt> 
<dd>Entry and exit of internal functions.</dd> 
<dt>misc</dt> 
<dd>Other non-verbose logging.</dd> 
<dt>net</dt> 
<dd>Lookups of the ignored netblocks list.</dd> 
<dt>poll</dt> 
<dd>Low-level I/O to the child spamc process.</dd> 
<dt>rcpt</dt> 
<dd>Recipient processing.</dd> 
<dt>spamc</dt> 
<dd>High-level I/O to the child spamc process.</dd> 
<dt>str</dt> 
<dd>Calls to field lookup and string comparison functions.</dd> 
<dt>uori</dt> 
<dd>Calls to the update_or_insert function.</dd> 
<dt>1</dt> 
<dd>(historical) Same as <var>func,misc</var>.</dd> 
<dt>2</dt> 
<dd>(historical) Same as <var>func,misc,poll</var>.</dd> 
<dt>3</dt> 
<dd>(historical) Same as <var>func,misc,poll,str,uori</var>.</dd> </dl> </dd> 
<dt><code>-D</code> <var>host</var></dt> 
<dd>Connects to a remote spamd server on <var>host</var>, instead of using one on localhost. This option is deprecated; use <code>--</code> <code>-d</code> <var>host</var> instead.</dd> 
<dt><code>-e</code> <var>defaultdomain</var></dt> 
<dd>Pass the full user@domain address to spamc. The default is to pass only the username part on the assumption that all users are local. This flag is useful if you are using an SQL (or other username) backend with spamassassin and have listed the full address there. If the recipient name has no domain part (if the recipient is on the local machine for example), <var>defaultdomain</var> is added. Requires the <code>-u</code> flag.</dd> 
<dt><code>-f</code></dt> 
<dd>Causes <code>spamass-milter</code> to fork into the background.</dd> 
<dt><code>-g</code> <var>group</var></dt> 
<dd>Makes the socket for communication with the MTA group-writable (mode 0750) and sets the socket's group to <var>group</var>. This option is intended for use with MTA's like Postfix that do not run as root, and is incompatible with Sendmail usage.</dd> 
<dt><code>-i</code> <var>networks</var></dt> 
<dd>Ignores messages if the originating IP is in the network(s) listed. The message will be passed through without calling SpamAssassin at all. <var>networks</var> is a comma-separated list, where each element can be either an IP address (nnn.nnn.nnn.nnn), a CIDR network (nnn.nnn.nnn.nnn/nn), or a network/netmask pair (nnn.nnn.nnn.nnn/nnn.nnn.nnn.nnn). Multiple <code>-i</code> flags will append to the list. For example, if you list all your internal networks, no outgoing emails will be filtered.</dd> 
<dt><code>-I</code></dt> 
<dd>Ignores messages if the sender has authenticated via SMTP AUTH.</dd> 
<dt><code>-m</code></dt> 
<dd>Disables modification of the ‘<code>Subject:</code>’ and ‘<code>Content-Type:</code>’ headers and message body. This is useful when SpamAssassin is configured with ‘<code>defang_mime 0</code>’ and ‘<code>report_header 1</code>’, or when SA is simply used to add headers for postprocessing later. Updating the body through the milter interface can be slow for large messages.</dd> 
<dt><code>-M</code></dt> 
<dd>Like <code>-m</code>, but also disables creation of any SpamAssassin ‘<code>X-Spam-*</code>’ headers as well. Both tagged and untagged mail gets passed through unchanged. To be useful, this option should be used with the <code>-r</code>, <code>-b</code>, or <code>-B</code> flags. If <code>-b</code> is used, the ‘<code>X-Spam-Orig-To:</code>’ headers will still be added.</dd> 
<dt><code>-P</code> <var>pidfile</var></dt> 
<dd>Create the file <var>pidfile</var>, containing the processid of the milter.</dd> 
<dt><code>-r</code> <var>nn</var></dt> 
<dd>Reject scanned email if it greater than or equal to <var>nn</var>. If <var>-1</var>, reject scanned email if SpamAssassin tags it as spam (useful if you are also using the <code>-u</code> flag, and users have changed their required_hits value). <p>For example, if you usually use procmail to redirect tagged email into a separate folder just in case of false positives, you can use <code>-r</code> <var>15</var> and reject flagrant spam outright while still receiving low-scoring messages.</p> </dd> 
<dt><code>-R</code> <var>rejecttext</var></dt> 
<dd>Mail that is rejected is rejected with the message &quot;Blocked by SpamAssassin&quot;. This option allows the user to call with a different message, instead. See also, the <code>-C</code> option</dd> 
<dt><code>-S</code> <var>/path/to/sendmail</var></dt> 
<dd>This option is used in conjunction with the -x option to specify a path to sendmail if the default compiled in choice is not satisfactory.</dd> 
<dt><code>-u</code> <var>defaultuser</var></dt> 
<dd>Pass the username part of the first recipient to spamc with the <code>-u</code> flag. This allows user preferences files to be used. If the message is addressed to multiple recipients, the username <var>defaultuser</var> is passed instead. <p>Note that <code>spamass-milter</code> does not know whether an email is incoming or outgoing, so a message from ⟨user1@localdomain.com⟩ to ⟨user2@yahoo.com⟩ will make <code>spamass-milter</code> pass <code>-u</code> <var>user2</var> to spamc.</p> </dd> 
<dt><code>-x</code></dt> 
<dd>Pass the recipient address through <code>sendmail</code> <code>-bv</code>, which will perform virtusertable and alias expansion. The resulting username is then passed to spamc. Requires the <code>-u</code> flag. The spamass-milter configuration process does its best to find sendmail, but it is possible to override this compiled-in setting via the</dd> 
<dt><code>--</code> <var>spamc flags ...</var></dt> 
<dd>Pass all remaining options to spamc. This allows you to connect to a remote spamd with <code>-d</code> or <code>-p</code>.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/usr/bin/spamc</dt> 
<dd>client interface to SpamAssassin</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-spamassassin/">spamassassin</a>(1), <a href="/docs/linux/man/1-spamd/">spamd</a>(1)</p> <h2>AUTHORS</h2>
<p>Georg C. F. Greve ⟨greve@gnu.org⟩ <br/> Dan Nelson ⟨dnelson@allantgroup.com⟩ <br/> Todd Kover ⟨kovert@omniscient.com⟩</p>

---
title: "reportbug.conf(5)"
name: "reportbug-conf"
section: "5"
letter: "r"
url: "/docs/linux/man/5-reportbug-conf/"
description: "reportbug.conf – The configuration file for reportbug"
---

<p><b>reportbug.conf</b> - The configuration file for reportbug</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/reportbug.conf - The configuration file for reportbug, a program designed to report bugs in the Debian distribution</code></pre><h2>DESCRIPTION</h2>
<p>This manual page describes the layout of the <b>reportbug</b> and <b>querybts</b> configuration file and the available configuration options. The default location of the file is <b>/etc/reportbug.conf</b> and the options may be overriding in <b>$HOME/.reportbugrc</b> (which follows the same format as <b>reportbug.conf</b>).</p>
<p>Please note that any configuration file has to be a valid UTF-8 document, and not in a different locale; this is particularly important in situations where localized characters have to be used (like for realname).</p> <h2>FILE FORMAT</h2>
<p>Configuration options can be specified in the form</p>
<p><b>option-name</b> <i>option-value</i></p>
<p>True/False (boolean) options can be specified as</p>
<p><b>boolean-option</b></p>
<p>(if it's present, it's a <b>True</b>).</p>
<p>Usually, <b>no-option</b> will disable <b>option</b> if <b>option</b> is boolean.</p>
<p>Options can be specified in any order.</p> <h2>OPTIONS</h2>
<p>The summary of possible options (in alphabetical order) is as follows:</p>
<dl> 
<dt><b>bts</b></dt> 
<dd>The bug tracking system to use, see <b>reportbug --bts=help</b> for a list of currently supported BTSes.</dd> 
<dt><b>cc (<i>boolean</i>)</b></dt> 
<dd>Whether the reporter should be Cc:ed on the bug report.</dd> 
<dt><b>check-available (<i>boolean</i>)</b></dt> 
<dd>Whether Debian package lists should be queried for newer releases of the package. In <b>advanced</b> and <b>expert</b> mode, <b>https://ftp-master.debian.org/new.html</b> is also checked.</dd> 
<dt><b>compress (<i>boolean</i>)</b></dt> 
<dd>Whether modified configuration files included in the bug report should be stripped down.</dd> 
<dt><b>config-files (<i>boolean</i>)</b></dt> 
<dd>Whether modified configuration files should be included with the bug report.</dd> 
<dt><b>draftpath</b></dt> 
<dd>The directory where unsubmitted reports should be saved. The default is /tmp.</dd> 
<dt><b>editor</b></dt> 
<dd>The editor to use to edit the bug report. Example: <p><b>editor</b> <i>&quot;emacs -nw&quot;</i></p>  </dd> 
<dt><b>email</b></dt> 
<dd>Default <b>From</b> address of the bug email (override with environment variables, see <b>reportbug(1)</b>). Example: <p><b>email</b> <i>&quot;humberto@example.com&quot;</i></p>  </dd> 
<dt><b>envelopefrom</b></dt> 
<dd>Specify the Envelope From mail header (also known as Return-path); by default it's the From address but it can be selected a different one in case the MTA doesn't canonicalize local users to public addresses. This can be set to the empty string if the MTA does not allow setting the Envelope From.  </dd> 
<dt><b>list-cc-me (<i>boolean</i>)</b></dt> 
<dd>Send a carbon copy of the report to your automatically detected email address after a report number is assigned, like the <i>--list-cc-me</i> option.  </dd> 
<dt><b>mbox_reader_cmd</b></dt> 
<dd>Specify a command to open the bug reports mbox file. You can use <b>%s</b> to substitute the mbox file to be used, and <b>%%</b> to insert a literal percent sign. If no <b>%s</b> is specified, the mbox file name is supplied at the end of the argument list. Example: <p><b>mbox_reader_cmd</b> <i>&quot;mutt -f %s&quot;</i></p>  </dd> 
<dt><b>header</b></dt> 
<dd>Additional headers to add to the bug email. Like: <p><b>header</b> <i>&quot;X-Silly-Header: I haven't edited my /etc/reportbug.conf&quot;</i> <br/> <b>header</b> <i>&quot;X-Debbugs-No-Ack: please&quot; # to suppress acknowledgments</i></p> <p>Note that setting additional headers may not work reliably if the bug email is passed to an external MUA for submission.</p>  </dd> 
<dt><b>http_proxy</b></dt> 
<dd>Default HTTP proxy used to query the BTS (override with environment variables, see <b>reportbug(1)</b>). Example: <p><b>http_proxy</b> <i>http://proxy.example.com:3128/</i></p>  </dd> 
<dt><b>justification</b></dt> 
<dd>The justification in case of a Release Critical bug (severity either 'critical', 'serious' or 'grave'). Example: <p><b>justification</b> <i>&quot;text here&quot;</i></p>  </dd> 
<dt><b>keyid</b></dt> 
<dd>The GPG key to use, if different from the default one on the system. Example: <p><b>keyid</b> <i>12345678</i></p>  </dd> 
<dt><b>maintonly</b></dt> 
<dd>See the <b>--maintonly</b> entry in <b>reportbug(1)</b>.</dd> 
<dt><b>max_attachment_size</b></dt> 
<dd>The max size any attachment can have. Example: <p><b>max_attachment_size</b> <i>5000000</i></p>  </dd> 
<dt><b>mh</b></dt> 
<dd>Use the <b>mh</b> mailer.</dd> 
<dt><b>mirror</b></dt> 
<dd>The address of a BTS mirror. Example: <p><b>mirror</b> <i>http://mirror.address/</i></p>  </dd> 
<dt><b>mode [<i>novice</i>|<i>standard</i>|<i>advanced</i>|<i>expert</i>]</b></dt> 
<dd>The default operating mode for <b>reportbug(1)</b>.</dd> 
<dt><b>mta</b></dt> 
<dd>The path to the MTA used. Any SMTP server on Debian should be OK with the default: <p><b>mta</b> <i>/usr/sbin/sendmail</i></p>  </dd> 
<dt><b>mua</b></dt> 
<dd>The mail user agent to use (the default is empty, to use an internal mailer). Example: <p><b>mua</b> <i>'mutt -H'</i></p>  </dd> 
<dt><b>mutt</b></dt> 
<dd>Use the <b>mutt</b> mailer.</dd> 
<dt><b>nmh</b></dt> 
<dd>Use the <b>nmh</b> mailer.</dd> 
<dt><b>no-check-uid (<i>boolean</i>)</b></dt> 
<dd>Disables checking whether the UIDs are outside admin range (<i>root</i> is still checked).</dd> 
<dt><b>no-debconf (<i>boolean</i>)</b></dt> 
<dd>Disables adding the <b>debconf-show</b> output to the bug report.</dd> 
<dt><b>no-query-source (<i>boolean</i>)</b></dt> 
<dd>Disables querying the source packages for bugs.</dd> 
<dt><b>offline</b></dt> 
<dd>Disables all external queries.</dd> 
<dt><b>paranoid</b></dt> 
<dd>Paranoid mode: print the whole email envelope before sending it.</dd> 
<dt><b>printonly</b></dt> 
<dd>Print the report on screen, don't sent it.</dd> 
<dt><b>query-bts (<i>boolean</i>)</b></dt> 
<dd>Whether the BTS should be queried for existing bug reports.</dd> 
<dt><b>quiet</b></dt> 
<dd>See the <b>--report-quiet</b> entry in <b>reportbug(1)</b>.</dd> 
<dt><b>realname</b></dt> 
<dd>The default real-name in the <b>From</b> address of the bug email (override with environment variables, see <b>reportbug(1)</b>). Example: <p><b>realname</b> <i>&quot;Humberto Flores III&quot;</i></p>  </dd> 
<dt><b>replyto</b></dt> 
<dd>The default <b>Reply-To</b> in the bug email (override with environment variables, see <b>reportbug(1)</b>. Example: <p><b>replyto</b> <i>&quot;Humberto Flores &lt;humflores@example.org&gt;&quot;</i></p>  </dd> 
<dt><b>severity [<i>critical</i>|<i>grave</i>|<i>serious</i>|<i>important</i>|<i>normal</i>|<i>minor</i>|<i>wishlist</i>]</b></dt> 
<dd>The default severity level of the bug reported. Setting this in the configuration file will disable prompting while running <b>reportbug</b>.</dd> 
<dt><b>sign [<i>gpg</i>|<i>pgp</i>|<i>gnupg</i>|<i>none</i>]</b></dt> 
<dd>Program used to digitally sign bug reports automatically ('none' to disable it).</dd> 
<dt><b>smtphost</b></dt> 
<dd>Use an MTA different from <b>/usr/sbin/sendmail</b>. A port number other than 25 can also be specified. Example: <p><b>smtphost</b> <i>mail.example.com:2525</i></p> <p>Use &quot;<b>smtphost</b> <i>localhost</i>&quot; to enable the internal MTA.</p>  </dd> 
<dt><b>smtppasswd</b></dt> 
<dd>The password to use for SMTP. Example: <p><b>smtppasswd</b> <i>f10r35</i></p>  </dd> 
<dt><b>smtpuser</b></dt> 
<dd>The username to use for SMTP. Example: <p><b>smtpuser</b> <i>hflores</i></p>  </dd> 
<dt><b>smtptls</b></dt> 
<dd>Enables TLS encryption for the SMTP connection, using STARTTLS. This setting is ignored if you connect to port 465, in which case SSL/TLS will always be used.</dd> 
<dt><b>submit</b></dt> 
<dd>Use <i>submit</i> as the bug submission address.</dd> 
<dt><b>template</b></dt> 
<dd>Use the template mode, bypasses all prompts and the output it sent to stdout.</dd> 
<dt><b>timeout</b></dt> 
<dd>The number of seconds to wait for a network resource to respond. The default is 60 seconds. Example: <p><b>timeout</b> <i>30</i></p>  </dd> 
<dt><b>ui [<i>text</i>|<i>urwid</i>|<i>gtk</i>]</b></dt> 
<dd>The user interface that <b>querybts(1)</b> and <b>reportbug(1)</b> should use.</dd> 
<dt><b>verify</b></dt> 
<dd>Enables automatic verification of package installation before reporting using <b>debsums</b>, if available.</dd>
</dl> <h2>SEE ALSO</h2>
<p>reportbug(1), querybts(1)</p> <h2>AUTHOR</h2>
<p>reportbug was written by Chris Lawrence &lt;lawrencc@debian.org&gt; and it's now maintained by Sandro Tosi &lt;morph@debian.org&gt;.</p>
<p>This manual page was written by Y Giridhar Appaji Nag &lt;giridhar@appaji.net&gt; for the Debian project, but may be used by others.</p>

---

title: "bsmtp(1)"
name: "bsmtp"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bsmtp/"
description: "bsmtp – Bacula's SMTP client (mail submission program)"
---

<p> bsmtp – Bacula's SMTP client (mail submission program)</p>
 <h2>SYNOPSIS</h2>
<pre><code>bsmtp [options] &lt;recipient&gt; &lt;...&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>bsmtp</b> is a simple mail user agent designed to permit more flexibility than the standard mail programs typically found on Unix systems, and to ease portability. It can even run on Windows machines. It is used by the Director daemon to send notifications and requests to the operator.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-8</b></dt> 
<dd>Encode the mail in UTF-8.</dd> 
<dt><b>-c</b></dt> 
<dd>Set the <b>Cc:</b> header.</dd> 
<dt><b>-d </b><i>nn</i></dt> 
<dd>Set debug level to <i>nn</i>.</dd> 
<dt><b>-dt</b></dt> 
<dd>Print timestamp in debug output.</dd> 
<dt><b>-f</b></dt> 
<dd>Set the <b>From:</b> header. If not specified, <b>bsmtp</b> will try to use your username.</dd> 
<dt><b>-h </b><i>mailhost:port</i></dt> 
<dd>Use mailhost:port as the SMTP server. (default port: 25)</dd> 
<dt><b>-s</b></dt> 
<dd>Set the <b>Subject:</b> header.</dd> 
<dt><b>-r</b></dt> 
<dd>Set the <b>Reply-To:</b>: header.</dd> 
<dt><b>-l</b></dt> 
<dd>Set the maximum number of lines to be sent. (default: unlimited)</dd> 
<dt><b>-?</b></dt> 
<dd>Show version and usage of program.  </dd>
</dl> <h2>USAGE</h2>
<p><i>recipients</i> is a space separated list of email addresses.</p>
<p>The body of the email message is read from standard input. Message is ended by sending the EOF character (Ctrl-D on many systems) on the start of a new line, much like many 'mail' commands.</p>
<p>The actual, automated behavior of <b>bsmtp</b> will depend on the mail-related configuration of the Director in the <i>Messages</i> resource of <i>bacula-dir.conf</i>.</p>
<p>Interactive use of <b>bsmtp</b> is pertinent to manually test and ensure these configuration bits are valid. This is highly recommended.</p>
 <h2>CONFIGURATION</h2>
<p>These commands should each appear on a single line in the configuration file.</p>
<p>Messages { <br/> Name = Standard <br/> mailcommand = &quot;/home/bacula/bin/bsmtp -h mail.domain.com -f \&quot;\(Bacula\) \&lt;%r\&gt;\&quot; <br/> -s \&quot;Bacula: %t %e of %c %l\&quot; %r&quot; <br/> operatorcommand = &quot;/home/bacula/bin/bsmtp -h mail.domain.com -f \&quot;\(Bacula\) \&lt;%r\&gt;\&quot; <br/> -s \&quot;Bacula: Intervention needed for %j\&quot; %r&quot; <br/> mail = sysadmin@site.domain.com = all, !skipped <br/> operator = sysop@site.domain.com = mount <br/> console = all, !skipped, !saved <br/> }</p>
<p><i>home/bacula/bin</i> is replaced with the path to the Bacula binary directory, and mail.domain.com is replaced with the fully qualified name of an SMTP server, which usually listen on port 25.</p>
 <h2>ENVIRONMENT</h2>
<p>If the <b>-h</b> option is not specified, <b>bsmtp</b> will use environment variable <b>SMTPSERVER</b>, or 'localhost' if not set.</p>
 <h2>NOTES</h2>
<p>Since <b>bsmtp</b> always uses a TCP connection rather than writing to a spool file, you may find that your <b>From:</b> address is being rejected because it does not contain a valid domain, or because your message has gotten caught in spam filtering rules. Generally, you should specify a fully qualified domain name in the from field, and depending on whether your SMTP gateway is Exim or Sendmail, you may need to modify the syntax of the from part of the message.</p>
<p>If <b>bsmtp</b> cannot connect to the specified mail host, it will retry to connect to <b>localhost</b>.</p>
 <h2>BUGS</h2>
<p>If you are getting incorrect dates (e.g. 1970) and you are running with a non-English locale, you might try setting the <b>LANG=&quot;en_US&quot;</b> environment variable.</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Jose Luis Tallon &lt;jltallon@adv-solutions.net&gt;, revised and edited by Lucas B. Cohen &lt;lbc@members.fsf.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-bacula-dir/">bacula-dir</a></b>(8) </p> <h2>COPYRIGHT</h2>
<p>This man page document is released under the BSD 2-Clause license.</p>

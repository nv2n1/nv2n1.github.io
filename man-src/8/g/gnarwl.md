---
title: "gnarwl(8)"
name: "gnarwl"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gnarwl/"
description: "gnarwl – GNU Neat Autoreply With LDAP"
---

<p>gnarwl – GNU Neat Autoreply With LDAP</p>
 <h2>SYNOPSIS</h2>
<pre><code>gnarwl [-h] [-c &lt;cfgfile&gt;] [-a &lt;address&gt;] [-s &lt;address&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gnarwl</b> is an email autoresponder, intended to be a successor to the old vaction(1) program. Since a modern mailserver, usually serves hundreds (or even thousands) of mailaccounts, it is not sensible to give (untrusted) users shell access so they may create/maintain the .forward file, required by <b>vacation(1).</b></p>
<p>With <b>gnarwl</b> , all user-suplied data is stored within an LDAP database, so there are no per user &quot;.forward&quot; files (or even homedirs) needed. Configuration is conveniently done via one systemwide configfile.</p>
<p>Like the old <b>vacation(1)</b> program, gnarwl accepts incoming mail through stdin, and will send outgoing mail via an external MTA (it even maintains basic commandline compatibility, so it may be used as a drop in replacement).</p>
<p>Several gdbm databases are maintained, in order to make sure, a) mail does not bounce back and force between gnarwl and another automated MUA, b) mailing lists will not be bothered and c) specific local addresses may never produce automatic replies. All these database files may be managed using the <b>damnit(8)</b> program.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-c &lt;cfgfile&gt;</dt> 
<dd>Use a different configfile than the one, compiled in.  </dd> 
<dt>-a &lt;alias&gt;</dt> 
<dd>Force &lt;address&gt; as receiving address.  </dd> 
<dt>-s &lt;address&gt;</dt> 
<dd>Force &lt;address&gt; as sending address.  </dd> 
<dt>-h</dt> 
<dd>Print usage information.  </dd>
</dl> <h2>CONFIGURATION</h2>
<p><b>gnarwl</b> typically uses one global configurationfile, but a per user setup is also possible using the -c commandline switch. The following keywords are recognized in the configfile:</p>

<dl> 
<dt>map_sender &lt;macroname&gt;</dt> 
<dd>Binds a macroname (case insensitive), referring to the sender of an incoming email. Defaults to &quot;$sender&quot;.  </dd> 
<dt>map_receiver &lt;macroname&gt;</dt> 
<dd>Binds a macroname (case insensitive), referring to the receiver(s) of an incoming email. Defaults to &quot;$receiver&quot;.  </dd> 
<dt>map_subject &lt;macroname&gt;</dt> 
<dd>Binds a macroname (case insensitive), referring to the subject of an incoming email. Defaults to &quot;$subject&quot;.  </dd> 
<dt>map_field &lt;ldapattribute&gt; &lt;macroname&gt;</dt> 
<dd>Binds a macroname (case insensitive), referring to a field in the resultset, returned by the database. There are no defaults for this directive.  </dd> 
<dt>server_uri &lt;ldap_uri [ldap_uri ...]&gt;</dt> 
<dd>URI of the databaseserver to query. Multiple URIs can be specified. No default value.  </dd> 
<dt>starttls &lt;0|1&gt;</dt> 
<dd>Enforce StartTLS on connect. Defaults to 0.  </dd> 
<dt>ca_cert &lt;/path/to/certificate&gt;</dt> 
<dd>Use specified CA cert to validate ldap server certificate. No default value.  </dd> 
<dt>server &lt;address&gt;</dt> 
<dd>Address of the databaseserver to query. Defaults to localhost.  </dd> 
<dt>port &lt;portnumber&gt;</dt> 
<dd>Port, the LDAP server listens on. Defaults to 389.  </dd> 
<dt>scope &lt;base|one|sub&gt;</dt> 
<dd>The scope used for searching the database. Default is &quot;sub&quot;.  </dd> 
<dt>login &lt;string&gt;</dt> 
<dd>Destinguished name to bind with to the LDAP database. Default is to bind anonymously.  </dd> 
<dt>password &lt;string&gt;</dt> 
<dd>Password to use for binding to the LDAP database. If a password is required to access the server, then the configfile should belong to the gnarwl user and have file permission 0400.  </dd> 
<dt>base &lt;destinguished name&gt;</dt> 
<dd>Entrypoint of the search. There is no default for this directive, it must be supplied by the administrator.  </dd> 
<dt>protocol &lt;2|3&gt;</dt> 
<dd>Select protocol to bind to the ldapserver. The default is 3.  </dd> 
<dt>queryfilter &lt;ldap queryfilter&gt;</dt> 
<dd>Search pattern to match against the database. Defaults to: &quot;(&amp;(mail=$recepient)(vacationActive=TRUE)&quot;.  </dd> 
<dt>result &lt;ldap attribute&gt;</dt> 
<dd>The name of the attribute, that is to be taken as the emailbody. The content of this field will be pasted in between the data found via forceheader and forcefooter directives. Afterwards all remaining macros are expanded in the order of declaration, and the result will be piped through to the MTA.  </dd> 
<dt>blockfiles &lt;directory&gt;</dt> 
<dd>The directory, where gnarwl stores it's blockfiles. These files are required to keep track on who was sent an automatic reply. Default is: &quot;/var/lib/gnarwl/block/&quot;.  </dd> 
<dt>umask &lt;mode&gt;</dt> 
<dd>What permission to give newly generated database files. The default is 0600.  </dd> 
<dt>blockexpire &lt;number&gt;</dt> 
<dd>How long (in hours) to block a certain sender/recepient combo. Default is 48 hours. Setting &lt;number&gt; to 0 disables the feature (not recommended). No blockfiles are read/written in this case.  </dd> 
<dt>maxreceivers &lt;number&gt;</dt> 
<dd>Ignore incoming email, specifying too many receiving addresses. It does not matter, whether these are local or not, as <b>gnarwl</b> doesn't know domains. Default is 256.  </dd> 
<dt>maxheader &lt;number&gt;</dt> 
<dd>Ignore incoming email with more than this number of header lines. Lines are counted before unfolding them, so a folded line really counts as at least two lines. Default is 256.  </dd> 
<dt>badheaders &lt;filename&gt;</dt> 
<dd>Path to a database file, containing matching patterns for the mailheader. If an entry stored in this file matches a line in the header exactly, then this mail will be ignored by <b>gnarwl</b> . (useful to avoid sending automatic replies to mailing lists). This feature is deactivated by default.  </dd> 
<dt>blacklist &lt;filename&gt;</dt> 
<dd>Pointer to a database file, containing emailaddresses, <b>gnarwl</b> is not allowed to generate automatic replies for (useful to prevent automatic replies from addresses, which are shared by several people). This feature is deactivated by default.  </dd> 
<dt>forceheader &lt;filename&gt;</dt> 
<dd>Path to a text file, containing a standardized header, that is to be pasted in front of every outgoing mail. This file should end with a single empty line. Otherwise it is assumed, that the users are allowed to continue the header and will provide the separating empty line themselves. Default is not to force anything (that is: The user has to supply the header in the &quot;result&quot; attribute).  </dd> 
<dt>forcefooter &lt;filename&gt;</dt> 
<dd>Path to a text file, containing a standardized footer, that is to be appended at the end of every generated mail. Default is to not to force anything.  </dd> 
<dt>mta &lt;prog&gt; [&lt;args&gt;]</dt> 
<dd>Specify MTA for sending mail. It must be able to accept mail on STDIN. Default is &quot;/usr/sbin/sendmail&quot;.  </dd> 
<dt>charset &lt;encoding&gt;</dt> 
<dd>LDAP stores text in unicode, which is ok, as long as outgoing mail doesn't contain any non ASCII characters. However, locale specific characters (like german umlaute) end up as strange glyphs. With the &quot;charset&quot; directive, gnarwl tries to convert these to the correct symbols. The &lt;encoding&gt; argument must contain a string recognized by <a href="/docs/linux/man/3-iconv/">iconv</a>(3). Default is not to try to convert anything (assume US-ASCII charset / MIME encoded mail).  </dd> 
<dt>recvheader &lt;string&gt;</dt> 
<dd>A whitespace separated list of headers (case does not matter), which may contain receiving addresses. Defaults to: &quot;To Cc&quot;.  </dd> 
<dt>loglevel &lt;0|1|2|3&gt;</dt> 
<dd>Specifies what to send to the syslog. A higher loglevel automatically includes all lower loglevels (see section syslog for more information).  </dd> 
<dt>deref &lt;never|search|find|always&gt;</dt> 
<dd>Controls what LDAP alias dereferencing will be performed. Default is &quot;find&quot;.  </dd>
</dl> <h2>SYSLOG</h2>
<p>Since <b>gnarwl</b> is not meant to be invoked by anything but the mailsystem, it'll never print out messages to the systemconsole, but logs them via <a href="/docs/linux/man/3-syslog/">syslog</a>(3), using the facility &quot;mail&quot;. A log line is always of the following format:</p>
<p>&lt;level&gt;/&lt;origin&gt; &lt;message&gt;</p>
<p>The &lt;level&gt; field indicates the severity of the message, it corresponds to the &quot;loglevel&quot; config directive. Possible values are:</p>
<dl> 
<dt>CRIT (loglevel 0)</dt> 
<dd>Critical messages. <b>gnarwl cannot continue and will die with a non-zero exit</b> code. This usually causes the mailsystem to bounce mail.  </dd> 
<dt>WARN (loglevel 1)</dt> 
<dd>A warning. <b>gnarwl</b> can will continue, but not with the full/intended functionality.  </dd> 
<dt>INFO (loglevel 2)</dt> 
<dd>Status information. A message in the INFO loglevel indicates normal behaviour.  </dd> 
<dt>DEBUG (loglevel 3)</dt> 
<dd>Debugging information. <b>gnarwl will log a lot of information on how mail is processed.</b>  </dd>
</dl>
<p>The &lt;origin&gt; field gives a short hint about what caused the log entry in question, while &lt;message&gt; contains a short description of what actually happened.</p>

 <h2>AUTHOR</h2>
<p>Patrick Ahlbrecht &lt;p.ahlbrecht@billiton.de&gt;</p>
 <h2>SEE ALSO</h2>
<p><b>vacation</b>(1), <b><a href="/docs/linux/man/1-postfix/">postfix</a></b>(1), <b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1), <b>damnit</b>(8), <b>rfc822</b></p>
 <h2>FILES</h2>
<p><i>/etc/gnarwl.cfg</i></p>
<p>main configuration file.</p>
<p><i>/var/lib/gnarwl/.forward</i></p>
<p>forward file for the mailsystem.</p>
<p><i>/var/lib/gnarwl/blacklist.db</i></p>
<p><b>gnarwl</b> won't send an autoreply for anyone whose emailaddress is listed herin.</p>
<p><i>/var/lib/gnarwl/badheaders.db</i></p>
<p><b>gnarwl</b> will ignore mail, it is able to match a headerline with an entry in this file. Case is significant, no wildcards are expanded.</p>
<p><i>/var/lib/gnarwl/header.txt</i></p>
<p>Standard header to paste in front of every outgoing mail.</p>
<p><i>/var/lib/gnarwl/footer.txt</i></p>
<p>Standard footer to append to every outgoing mail.</p>
<p><i>/var/lib/gnarwl/block/*</i></p>
<p>block files.</p>

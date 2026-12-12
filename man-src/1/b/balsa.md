---

title: "balsa(1)"
name: "balsa"
section: "1"
letter: "b"
url: "/docs/linux/man/1-balsa/"
description: "Balsa – the GNOME email client."
---

<p>&nbsp;Balsa &#8211; the GNOME email client. </p>
<h2>DESCRIPTION</h2>
<p> You can use Balsa to fetch, read, write and send e-mails. </p>
<p> It supports<br/>
&nbsp;&nbsp;*&nbsp;local mailboxes in maildir, mbox and/or mh format,<br/>
&nbsp;&nbsp;*&nbsp;nested mailboxes,<br/>
&nbsp;&nbsp;*&nbsp;protocols POP3, IMAP and SMTP,<br/>
&nbsp;&nbsp;*&nbsp;multithreaded mail retrieval,<br/>
&nbsp;&nbsp;*&nbsp;GnuPG/GPG encryption, LDAP, Kerberos and SSL,<br/>
&nbsp;&nbsp;*&nbsp;MIME&nbsp;(view images, save parts),<br/>
&nbsp;&nbsp;*&nbsp;multiple character sets,<br/>
&nbsp;&nbsp;*&nbsp;GPE address book,<br/>
&nbsp;&nbsp;*&nbsp;printing and spell-checking.&nbsp;&nbsp;<br/>
&nbsp;&nbsp; Balsa is an integral part of the GNOME desktop environment, but it can<br/>
&nbsp;&nbsp;also be used standalone though it may print some error messages then. </p>
<p> For help on using Balsa, see the documentation in its help menu using<br/>
&nbsp;&nbsp;Yelp Gnome 2 help/documentation browser. </p>
<p> This man page tells about the options of the &#8216;<code>balsa</code>&#8216; command,<br/>
&nbsp;&nbsp;which is used to start Balsa.</p>
<dl>
</dl>
<p> Most of these options let you tell Balsa that when it starts<br/>
&nbsp;&nbsp;it should immediately open a mailbox, or the composer ,<br/>
&nbsp;&nbsp;and things like that.</p>
<dl>
</dl>
<p> There is also an option to debug POP connections. </p>
<p> When you start Balsa from the command line of an (x)terminal,<br/>
&nbsp;&nbsp;not only can you use the command line options described below,<br/>
&nbsp;&nbsp;any error messages are printed to that terminal too<br/>
&nbsp;&nbsp;(whether you execute that command in the background or not). </p>
<h2>SYNTAX</h2>
<p> <code>balsa </code>[ <code>&nbsp; </code> <code>--help </code>] [ <code>&nbsp; </code> <code>--version </code>] [ <code>-c </code>| <code>--check-mail </code>] [( <code>-m </code>| <code>--compose=</code>)<i>email-address </i>] [( <code>-a </code>| <code>--attach=</code>)<i>filename </i>] [( <code>-o </code>| <code>--open-mailbox=)</code><i>mailbox</i>[<i>:mailbox</i>]&#8230; ] [ <code>-u </code>| <code>--open-unread-mailbox </code>] [ <code>-d </code>| <code>--debug-pop </code>] [ <code>-D </code>| <code>--debug-imap </code>]</p>
<h2>OPTIONS</h2>
<p> <code>-? </code>, <code>--help</code></p>
<dl>
<dd> Displays a message describing command line syntax of Balsa,<br/>
&nbsp;&nbsp;giving many more options than are presented in this man page;<br/>
&nbsp;&nbsp;Balsa exits immediately after that.</dd>
<dl>
</dl>
<p> Some of these options work (and thus should be in this man page)<br/>
&nbsp;&nbsp;for example &#8211;display ,<br/>
&nbsp;&nbsp;others may not &#8211;<br/>
&nbsp;&nbsp;for example &#8211;disable-crash-dialog which is provided by GNOME GUI Library.</p>
<dl>
</dl>
<p> <code>--version</code></p>
<dl>
<dd> Balsa prints its version and exits.</dd></dl>
<p> <code>-c </code>, <code>--check-mail</code></p>
<dl>
<dd> Balsa starts and checks for new mail immediately.</dd></dl>
<p> <code>-i </code>, <code>--open-inbox</p>
<dl>
<dd> Balsa starts and opens the Inbox.</dd></dl>
<p> -m </code><i>email-address </i>, <code>--compose=</code><i>email-address</i></p>
<dl>
<dd> When invoked with this option,<br/>
&nbsp;&nbsp;Balsa will open its email-composer for a new message<br/>
&nbsp;&nbsp;with the specified address in the To: field.</dd>
<dl>
</dl>
<p> The email-address parameter can be specified<br/>
&nbsp;&nbsp;as user [at] host, e.g.&nbsp;<code>balsa-list [at] gnome.org&nbsp;</code>,<br/>
&nbsp;&nbsp;or in URL format, e.g.&nbsp;<code>&quot;Balsa List&nbsp;&lt;balsa-list [at] gnome.org&gt;&quot;&nbsp;</code>.</p>
<dl>
</dl>
<p> You can use Balsa as mailto protocol handler<br/>
&nbsp;&nbsp;by, in the URL handlers section of the GNOME control center,<br/>
&nbsp;&nbsp;setting the mailto protocol command to :&nbsp;<code>balsa -m&nbsp;&quot;%s&quot;</code></dl>
<p> <code>-a </code><i>FILENAME </i>, <code>--attach=</code><i>FILENAME</i></p>
<dl>
<dd> When invoked with this option,<br/>
&nbsp;&nbsp;Balsa will open its email-composer for a new message<br/>
&nbsp;&nbsp;with the specified file already attached to the message.</dd>
<dl>
</dl>
<p> Example : <code>balsa -a ~/balsa-new.1.gz</code></dl>
<p> <code>-o </code><i>MAILBOX</i>, <code>--open-mailbox=</code><i>MAILBOX</i>&#8230;</p>
<dl>
<dd> This makes FIBalsaFR start and open the specified mailbox. The mailbox should be specified by its full URL.</dd>
<dl>
</dl>
<p> Example : <code>balsa -o <a href="imap://user@mail.example.com/INBOX">imap://user@mail.example.com/INBOX</a></code> <code>balsa -o file:///var/mail/user</code></dl>
<p> <code>-u </code>, <code>--open-unread-mailbox</code></p>
<dl>
<dd> Open all mailboxes that may contain unread messages.</dd></dl>
<p> <code>-d </code>, <code>--debug-pop</code></p>
<dl>
<dd> Makes Balsa print the POP3 communication to stderr,<br/>
&nbsp;&nbsp;including the full text of every message.</dd>
<dl>
</dl>
<p> The former can be useful for debugging POP3 connections.</dl>
<p> <code>-D </code>, <code>--debug-imap</code></p>
<dl>
<dd> Makes Balsa print the IMAP communication to stderr.</dd>
<dl>
</dl>
<p> This feature is useful for debugging IMAP problems.</dl>
</dl>
<h2>WEBSITE</h2>
<p> Balsa&#8217;s website is <i> <a rel="nofollow" href="http://balsa.gnome.org">http://balsa.gnome.org</a></i> </p>
<h2>SUGGESTIONS AND BUG REPORTS</h2>
<p> Any bugs found in Balsa can be reported through<br/>
&nbsp;&nbsp;the Balsa Developer mailing list at&nbsp;<code>balsa-list [at] gnome.org&nbsp;</code>,<br/>
&nbsp;&nbsp;or the online bug-tracking system at&nbsp;<code><a rel="nofollow" href="http://bugzilla.gnome.org/">http://bugzilla.gnome.org/</a>&nbsp;</code>.</p>
<dl>
</dl>
<p> See <a rel="nofollow" href="http://balsa.gnome.org/bugs.html">http://balsa.gnome.org/bugs.html</a> for more information on reporting Balsa bugs. </p>
<p> Before reporting bugs, please check to see if the bug is mentioned in the FAQ&#8217;s or the mailing list archive <i> <a rel="nofollow" href="http://mail.gnome.org/mailman/listinfo/balsa-list">http://mail.gnome.org/mailman/listinfo/balsa-list</a></i> </p>
<p> When reporting Balsa bugs, it is important to include<br/>
&nbsp;&nbsp;*&nbsp;a reliable way to reproduce the bug,<br/>
&nbsp;&nbsp;*&nbsp;version number of Balsa&nbsp;(as well as GTK and GNOME),<br/>
&nbsp;&nbsp;*&nbsp;OS name and version,<br/>
&nbsp;&nbsp;*&nbsp;any relevant hardware specs. </p>
<p> If a bug is causing a crash, it is very useful if a stack trace can be provided.</p>
<dl>
</dl>
<p> And of course, patches to rectify the bug are even better. </p>
<h2>AUTHORS</h2>
<p> See the AUTHORS file included with Balsa, probably at <code>/usr/share/doc/balsa-2.4.1/AUTHORS </code>. </p>
<h2>FILES</h2>
<p> <code> ~/.gnome2/balsa </code>Balsa&#8217;s preferences file. <code> ~/.gnome2_private/balsa </code>Balsa&#8217;s POP and IMAP passwords file. <code> /etc/sound/events/balsa.soundlist </code>system-wide configuration file </p>
<h2>SEE ALSO</h2>
<p> Package names given in parenthesis are Debian package names. </p>
<p> <code>mailcap </code>(5) &#8211; metamail capabilities file (package: mime-support)</p>
<dl>
</dl>
<p> <code>metamail </code>(1) &#8211; infrastructure for mailcap-based multimedia mail<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(package: metamail)</p>
<dl>
</dl>
<p> <code>sendmail </code>(8) &#8211; a Mail Transfer Agent (package: exim4-daemon-light)</p>
<dl>
</dl>
<p> <code>yelp </code>(1) &#8211; browse Gnome documentation (package: yelp)</p>
<dl>
</dl>
<p> <code>GNOME </code>(1) &#8211; modern desktop environment (package: gnome-bin) </p>
<h2>COPYRIGHT</h2>
<p> (c) 1997-2003 Stuart Parmenter and others, see AUTHORS for a list of people. </p>
<p> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. </p>

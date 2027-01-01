---
title: "balsa-ab(1)"
name: "balsa-ab"
section: "1"
letter: "b"
url: "/docs/linux/man/1-balsa-ab/"
description: "Balsa – the GNOME e-mail client."
---

<p>Balsa – the GNOME e-mail client.</p> <h2>DESCRIPTION</h2>
<p>You can use Balsa to fetch, read, write and send e-mails.</p>
<p>It supports <br/> * local mailboxes in maildir, mbox and/or mh format, <br/> * nested mailboxes, <br/> * protocols POP3, IMAP and SMTP, <br/> * multithreaded mail retrieval, <br/> * GnuPG/GPG encryption, LDAP, Kerberos and SSL, <br/> * MIME (view images, save parts), <br/> * multiple character sets, <br/> * vCard, GPE, and other address book formats, <br/> * printing and spell-checking.</p>
<p>Balsa is an integral part of the GNOME desktop environment, but it can also be used standalone though it may print some error messages then.</p>
<p>For help on using Balsa, see the documentation in its help menu using the Yelp Gnome help/documentation browser.</p>
<p>This man page tells about the options of the '<b>balsa</b>' command, which is used to start Balsa.</p>
<p>Most of these options let you tell Balsa that when it starts it should immediately open a mailbox, or the composer, and things like that.</p>
<p>When you start Balsa from the command line, not only can you use the command line options described below, any error messages are printed to that terminal too (whether you execute that command in the background or not).</p> <h2>SYNTAX</h2>
<p><b>balsa </b>[ <b>-h </b>| <b>--help </b>] [ <b>-v </b>| <b>--version </b>] [ <b>-c </b>| <b>--check-mail </b>] [ <b>-i </b>| <b>--open-inbox </b>] [( <b>-m </b>| <b>--compose=</b>)<i>email-address </i>] [( <b>-a </b>| <b>--attach=</b>)<i>filename </i>] [( <b>-o </b>| <b>--open-mailbox=)</b><i>mailbox</i>[<i>:mailbox</i>]... ] [ <b>-u </b>| <b>--open-unread-mailbox </b>] [ <b>-s </b>| <b>--get-stats </b>]</p> <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b></p>
<p>Displays a message describing command line syntax of Balsa, giving many more options than are presented in this man page; Balsa exits immediately after that.</p>
<p><b>-v</b>, <b>--version</b></p>
<p>Balsa prints its version and exits.</p>
<p><b>-c</b>, <b>--check-mail</b></p>
<p>Balsa starts and checks for new mail immediately.</p>
<p><b>-i</b>, <b>--open-inbox</b></p>
<p>Balsa starts and opens the Inbox.</p>
<p><b>-m </b><i>email-address</i>, <b>--compose=</b><i>email-address</i></p>
<p>When invoked with this option, Balsa will open its email-composer for a new message with the specified address in the To: field.</p><p>The email-address parameter can be specified as user@host, e.g. <b>balsa-list@gnome.org</b>, or in URL format, e.g. <b>&quot;Balsa List &lt;balsa-list@gnome.org&gt;&quot;</b>.</p>
<p>Balsa also serves as the mailto protocol handler.</p> <p><b>-a </b><i>FILENAME</i>, <b>--attach=</b><i>FILENAME</i></p>
<p>When invoked with this option, Balsa will open its email-composer for a new message with the specified file already attached to the message.</p><p>Example : <b>balsa -a ~/balsa-new.1.gz</b></p> <p><b>-o </b><i>MAILBOX</i>, <b>--open-mailbox=</b><i>MAILBOX</i>...</p>
<p>This makes Balsa start and open the specified mailbox. The mailbox should be specified by its full URL.</p><p>Example : <b>balsa -o imap://user@mail.example.com/INBOX</b> <b>balsa -o file:///var/mail/user</b></p> <p><b>-u</b>, <b>--open-unread-mailbox</b></p>
<p>Open all mailboxes that may contain unread messages.</p>
<p><b>-s</b>, <b>--get-stats</b></p>
<p>Balsa prints the numbers of unread and unsent messages and exits.</p> <h2>WEBSITE</h2>
<p>Balsa's website is <i></i> <a href="https://pawsa.fedorapeople.org/balsa">https://pawsa.fedorapeople.org/balsa</a></p>
 <h2>SUGGESTIONS AND BUG REPORTS</h2>
<p>Any bugs found in Balsa can be reported through the Balsa Developer mailing list at <b>balsa-list@gnome.org</b>, or the online bug-tracking system at <i></i> <a href="https://gitlab.gnome.org/GNOME/balsa/issues">https://gitlab.gnome.org/GNOME/balsa/issues.</a></p>
<p>See <i></i> <a href="https://pawsa.fedorapeople.org/balsa/bugs.html">https://pawsa.fedorapeople.org/balsa/bugs.html for more information on reporting Balsa bugs.</a></p>
<p>Before reporting bugs, please check to see if the bug is mentioned in the FAQ's or the support forum <i></i> <a href="https://discourse.gnome.org/tag/balsa">https://discourse.gnome.org/tag/balsa.</a></p>
<p>When reporting Balsa bugs, it is important to include <br/> * a reliable way to reproduce the bug, <br/> * version number of Balsa (as well as GTK and GNOME), <br/> * OS name and version, <br/> * any relevant hardware specs.</p>
<p>If a bug is causing a crash, it is very useful if a stack trace can be provided.</p>
<p>And of course, patches to rectify the bug are even better.</p> <h2>AUTHORS</h2>
<p>See the AUTHORS file included with Balsa, probably at <b>/usr/share/doc/balsa-&quot;2.6.5&quot;/AUTHORS</b>.</p> <h2>FILES</h2>
<p><b> ~/.balsa/config </b>Balsa's preferences file. <b> ~/.balsa/config-private </b>Balsa's POP and IMAP passwords file. <b> /etc/sound/events/balsa.soundlist </b>system-wide configuration file</p> <h2>SEE ALSO</h2>
<p>Package names given in parenthesis are Debian package names.</p>
<p><b>mailcap </b>(5) - metamail capabilities file (package: mime-support)</p>
<p><b>metamail </b>(1) - infrastructure for mailcap-based multimedia mail <br/> (package: metamail)</p>
<p><b>sendmail </b>(8) - a Mail Transfer Agent (package: exim4-daemon-light)</p>
<p><b>yelp </b>(1) - browse Gnome documentation (package: yelp)</p>
<p><b>GNOME </b>(1) - modern desktop environment (package: gnome-bin)</p> <h2>COPYRIGHT</h2>
<p>(c) 1997-2020 Stuart Parmenter and others, see AUTHORS for a list of people.</p>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>

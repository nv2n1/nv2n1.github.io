---

title: "dovecot-lda(1)"
name: "dovecot-lda"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dovecot-lda/"
description: "dovecot-lda – Dovecot's local mail delivery agent dovecot-lda - Dovecot's local mail delivery agent"
---

<p><b>dovecot-lda</b> - Dovecot's local mail delivery agent dovecot-lda - Dovecot's local mail delivery agent</p> <h2>SYNOPSIS</h2>
<pre><code>dovecot-lda [-ek] [-a address]
    [-c config_file] [-d username] [-f
    envelope_sender] [-m mailbox] [-o
    setting=value] [-p path] [-r address]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>dovecot-lda</b> is a local mail delivery agent which takes mail from an MTA and delivers it to a user's mailbox, while keeping Dovecot index files up to date.</p>
<p>Main features of the <b>dovecot-lda</b> are:</p> <ul> <li>Mailbox indexing during mail delivery, providing faster mailbox access later</li> <li>Quota enforcing by the quota plugin</li> <li>Sieve language support by the Pigeonhole sieve plugin</li>
</ul>  <h2>OPTIONS</h2>
<p>Options accepted by <b>dovecot-lda</b>:</p>
<p><b>-a</b> <i>address</i></p> <p>Destination address (e.g. user+ext@domain). If not specified, default is based on the <b>lda_original_recipient_header</b> setting setting.</p> 

<p><b>-c</b> <i>config_file</i></p> <p>Alternative configuration file path.</p> 

<p><b>-d</b> <i>username</i></p> <p>Destination <i>username</i>. If given, the user information is looked up from userdb. Typically used with virtual users, but not necessarily with system users.</p> 

<p><b>-e</b></p> <p>If mail gets rejected, write the rejection reason to stderr and exit with status 77 (EX_NOPERM). The default is to send a rejection mail ourself.</p> 

<p><b>-f</b> <i>envelope_sender</i></p> <p>Envelope sender address. If not specified and message data begins with a valid mbox-style <b>&quot;From &quot;</b> line, the address is taken from it.</p> 

<p><b>-k</b></p> <p>Don't clear all environment at startup.</p> 

<p><b>-m</b> <i>mailbox</i></p> <p>Destination mailbox (default is <b>INBOX</b>). If the mailbox doesn't exist, it will not be created (unless <b>lda_mailbox_autocreate</b> setting). If a message couldn't be saved to the <i>mailbox</i> for any reason, it's delivered to <b>INBOX</b> instead.</p> <ul> <li>If Sieve plugin is used, this mailbox is used as the <b>keep</b> action's mailbox. It's also used if there is no Sieve script or if the script fails for some reason.</li> <li>Deliveries to namespace prefix will result in saving the mail to INBOX instead. For example if you have <b>Mail/</b> namespace, this allows you to specify <b>dovecot-lda -m Mail/$mailbox</b> where mail is stored to <b>Mail/$mailbox</b> or to INBOX if <b>$mailbox</b> is empty.</li> <li>The mailbox name is specified the same as it's visible in IMAP client. For example if you've a Maildir with <b>.box.sub/</b> directory, your namespace configuration is <b>namespace_prefix</b> setting and <b>namespace_separator</b> setting, the correct way to deliver mail there is to use <b>-m INBOX/box/sub</b></li>
</ul> 

<p><b>-o</b> <i>setting</i><b>=</b><i>value</i></p> <p>Overrides the configuration <i>setting</i> from <i>/etc/dovecot/dovecot.conf</i> and from the userdb with the given <i>value</i>. In order to override multiple settings, the <b>-o</b> option may be specified multiple times.</p> 

<p><b>-p</b> <i>path</i></p> <p>Path to the mail to be delivered instead of reading from stdin. If using maildir the file is hard linked to the destination if possible. This allows a single mail to be delivered to multiple users using hard links, but currently it also prevents deliver from updating cache file so it shouldn't be used unless really necessary.</p> 

<p><b>-r</b> <i>address</i></p> <p>Final envelope recipient address. Defaults to <b>-a</b> address, but may differ if, e.g., aliases are used or when dropping the <b>+detail</b> part.</p> 
 <h2>EXIT STATUS</h2>
<p><b>dovecot-lda</b> will exit with one of the following values:</p>
<p><b>0</b></p> <p>Delivery was successful. (EX_OK)</p> 

<p><b>64</b></p> <p>Invalid parameter given. (EX_USAGE)</p> 

<p><b>67</b></p> <p>Recipient user not known. (EX_NOUSER)</p> 

<p><b>77</b></p> <p><b>-e</b> option was used and mail was rejected. Typically this happens when user is over quota and <b>quota_full_tempfail = no</b> is configured. (EX_NOPERM)</p> 

<p><b>75</b></p> <p>A temporary failure. This is returned for almost all failures. See the log file for details. (EX_TEMPFAIL)</p> 
 <h2>FILES</h2>
<p><i>/etc/dovecot/dovecot.conf</i></p> <p>Dovecot's main configuration file.</p> 

<p><i>/etc/dovecot/conf.d/10-mail.conf</i></p> <p>Mailbox locations and namespaces.</p> 

<p><i>/etc/dovecot/conf.d/15-lda.conf</i></p> <p>LDA specific settings.</p> 

<p><i>/etc/dovecot/conf.d/90-plugin.conf</i></p> <p>Plugin specific settings.</p> 

<p><i>/etc/dovecot/conf.d/90-quota.conf</i></p> <p>Quota configuration.</p> 
 <h2>REPORTING BUGS</h2>
<p>Report bugs, including <i>doveconf -n</i> output, to the Dovecot Mailing List <i>⟨dovecot@dovecot.org⟩</i>. Information about reporting bugs is available at: <i>⟨https://dovecot.org/bugreport.html⟩</i></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-doveadm/">doveadm</a>(1)</p>
<p>Related MTA specific documentation:</p> <dl> 
<dt>•</dt> 
<dd>Postfix:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5), <b><a href="/docs/linux/man/5-transport/">transport</a></b>(5), <b><a href="/docs/linux/man/8-pipe/">pipe</a></b>(8)</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>Exim:</dd>
</dl> <ul> <li><i>⟨https://exim.org/exim-html-current/doc/html/spec_html/ch16.html⟩</i></li> <li><i>⟨https://exim.org/exim-html-current/doc/html/spec_html/ch24.html⟩</i></li> <li><i>⟨https://exim.org/exim-html-current/doc/html/spec_html/ch29.html⟩</i></li>
</ul>

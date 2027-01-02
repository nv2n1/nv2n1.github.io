---
title: "verifyfilter(8)"
name: "verifyfilter"
section: "8"
letter: "v"
url: "/docs/linux/man/8-verifyfilter/"
description: "verifyfilter, verifysmtp – Verify mail addresses"
---

<p>verifyfilter, verifysmtp – Verify mail addresses</p> <h2>SYNOPSIS</h2>
<pre><code>filterctl {[start] | [stop]} verifyfilter</code></pre><h2>DESCRIPTION</h2>
<p>This is a mail filter/tool combination that tries to determine the validity of E-mail addresses by attempting to contact the mail domain's mail server, and executing a <b>RCPT TO</b> command. There are three ways to use this tool.</p>

<p>•As a shell command, to test an E-mail address for deliverability.</p>

<p>•As a global mail filter.</p>

<p>•As a local recipient mail filter.</p>
<p><b>verifyfilter</b> is suitable for handling moderate amount of E-mail traffic. Address validation is expensive, requiring a DNS lookup and an outbound connection to a mail server for every validated address. <b>verifyfilter</b> goes through the same steps that the mail server does when sending mail, including enabling of encryption.</p>
<p><b>verifyfilter</b> uses logging and caching, to avoid repeatedly validating the same return address when receiving multiple E-mails from the same sender; but its caching is rudimentary (a simple log file), and increased logging due to high E-mail traffic mail delivery may create large log files, impacting performance.</p> <h3>The verifysmtp command</h3>
<p><b>verifysmtp</b> [-n] [-t <i>directory</i>] [-m {full|base}] {user@domain}</p>
<p>The <b>verifysmtp</b> command creates a network connection to <i>domain</i>'s mail server, and checks if it considers the given E-mail address as valid. Two or more E-mail addresses can be given, and each E-mail address gets checked individually.</p>
<p><b>verifysmtp</b> terminates with a zero exit code if all given E-mail addresses passed. A non-zero exit code indicates that one or more of the given addresses were rejected.</p>
<p>The <b>-m</b> option is analogous to the verifyfilter-logmode setting, described below, that specifies how E-mail addresses are compared against the cached verification results. The <b>-t</b> enables caching of verification results, and specifies the directory for storing the cached results.</p>
<p>The <b>-n</b> option suppresses internal error messages from getting logged to standard error. This is used in the <b>verifyfilter</b> global mail filter.</p> <h3>The verifyfilter global mail filter</h3>
<p><b>filterctl</b> {[start] | [stop]} verifyfilter</p>
<p>The <b>verifyfilter</b> global mail filter, if enabled, checks each message's return address. The E-mail message gets rejected if its return address's mail server rejects the return address. There's not much sense in accepting mail if its return address is undeliverable.</p>
<p><b>verifyfilter</b> ignores messages from authenticated senders, and does not check their return addresses.</p> <h3>Local recipient mail filter</h3> <pre>mkdir /etc/courier/maildroprcs
cp /usr/lib/courier/verifysender /etc/courier/maildroprcs
cp /usr/lib/courier/verifysenderfull /etc/courier/maildroprcs</pre> <p>In your <i>$HOME</i>:</p>
 <pre>mkdir $HOME/.trackdir</pre> <p>In $HOME/.mailfilters/rcptfilter:</p>
 <pre>include '/etc/courier/maildroprcs/verifysender'</pre> <p>Or:</p>
 <pre>include '/etc/courier/maildroprcs/verifysenderfull'</pre> <p>This alternative provides comparable functionality as the global mail filter, but exposed via the <b></b><b>localmailfilter</b>(7)[1] API.</p>
<p>With maildrop, a protected wrapper filtering recipe gets installed into /etc/courier/maildroprcs/verifysender, which invokes <b>verifysmtp</b> via <b>maildrop</b>'s <b>system</b> command. The wrapper must be included in this manner, since <b>maildrop</b> normally does not allow the <b>system</b> command in the embedded execution mode that's used by the local mail filtering API.</p>
<p>The wrapper executes <b>verifysmtp</b> with a special argument, a single “.”. This is a special parameter that indicates that <b>verifysmtp</b> should read the E-mail address from the <i>SENDER</i> environment variable (avoiding issues with shell expansion, and script kiddies).</p>
<p>The /etc/courier/maildroprcs/verifysender wrapper can be suitably, perhaps optionally, included from either the rcptfilter or the smtpfilter script.</p> <h3>Logging and caching</h3>
<p><b>verifyfilter</b> caches the return address it checks. Once <b>verifyfilter</b> verifies that the return address is accepted by the sending domain's mail server, this is logged and additional E-mail with the same return address gets immediately accepted without contacting the sending domain's mail server to re-check the same address.</p>
<p>Successfully verified return addresses get cached for approximately 2-3 hours. If no other E-mail with the same address get received before the cache expires that return address gets rechecked the next time it is seen. If another E-mail with the same return address gets received, it is immediately accepted and the email address gets recached. Most mailing lists' bounce addresses should not cause excessive re-verification, provided a regular trickle of mailing list traffic. This includes mailing list that use per-message bounce addresses that follow the common VERP convention (Variable Envelope Return Path), see “FILES” below.</p>
<p>As becomes obvious after perusing the contents of the stock verifysender local mail filter, <b>verifysmtp</b>'s <b>-t</b> gives the name of a scratch directory that <b>verifysmtp</b> uses for the cache. This directory should be set aside for <b>verifysmtp</b>, and not used for other purposes. The global mail filter shares the scratch directory together with other Courier functions that work the same way.</p> <h2>BUGS</h2>
<p>Just because a mail server accepted the <b>RCPT TO</b> it does not mean that the given E-mail address can ultimately receive E-mail. This is especially true if a smarthost is in the picture. <b>verifyfilter</b> and <b>verifysmtp</b> will attempt to read the esmtproutes configuration file (see <b></b><b>courier</b>(8)[2] for more information). If esmtproutes is configured to use a smarthost all mail, for all domains, then every email address will pass validation if the smarthost accept mail to any recipient without any further checking (as is usually the case).</p>
<p><b>verifysmtp</b> is a shell script wrapper that imports Courier's environment from /etc/courier/courierd then executes <b>verifyfilter</b>. Running as a non-daemon user, <b>verifysmtp</b> may not be able to read some Courier's configuration files, like the aforementioned esmtproutes and authclient. As such, <b>verifysmtp</b>'s behavior might differ from Courier's, when sending mail.</p> <h2>FILES</h2>
<p><b>verifyfilter</b> uses the following configuration files. Changes to the following files do not take effect until the filter has been stopped and restarted.</p>
<p>/etc/courier/filters/verifyfilter-mode</p>
<p>If this file exists and contains the word &quot;all&quot;, <b>verifyfilter</b> will create its socket in /var/lib/courier/allfilters, otherwise the socket will be created in /var/lib/courier/filters, see <b></b><b>courierfilter</b>(8)[3] for more information.</p>
<p>/etc/courier/filters/verifyfilter-logmode</p>
<p>This file contains a single line, “base” or “full”. “full” verifies each return address, exactly as given. The default “base” value strips off any VERP component of the sender's address, before comparing it. If the local mailbox portion of the return address contains a dash, the dash and the remaining portion of the return address gets removed.</p><p>With the default “base” logging mode, once the E-mail address &lt;list-12@example.com&gt; gets verified, all further addresses like &lt;list-13@example.com&gt; and &lt;list-foo-bar@example.com&gt; are considered as verified, but not &lt;anotherlist@example.com&gt;.</p> <p>/etc/courier/filters/verifyfilter-nthreads</p>
<p>This file contains a single numerical value that sets the number of threads created (one thread is used to check each email address). The default number of threads is 10.</p> <h2>SEE ALSO</h2>
<p><b></b><b>courierfilter</b>(8)[3], <b></b><b>localmailfilter</b>(7)[1].</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd> <p>	 <b>localmailfilter</b>(7) 	</p> </dd>
</dl>
<p>https://www.courier-mta.org/localmailfilter.html</p>
<dl> 
<dt> 2.</dt> 
<dd> <p>	<b>courier</b>(8)</p>  </dd>
</dl>
<p>https://www.courier-mta.org/courier.html</p>
<dl> 
<dt> 3.</dt> 
<dd><b>courierfilter</b>(8)</dd>
</dl>
<p>https://www.courier-mta.org/courierfilter.html</p>

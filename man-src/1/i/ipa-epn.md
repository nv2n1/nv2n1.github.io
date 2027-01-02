---
title: "ipa-epn(1)"
name: "ipa-epn"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ipa-epn/"
description: "ipa-epn – Send expiring password notifications"
---

<p>ipa-epn – Send expiring password notifications</p> <h2>SYNOPSIS</h2>
<pre><code>ipa-epn [options]</code></pre><h2>DESCRIPTION</h2>
<p>ipa-epn provides a method to warn users via email that their IPA account password is about to expire.</p>
<p>It can be used in dry-run mode which is recommended during setup. The output is always JSON in this case.</p>
<p>It can also be launched daily by its systemd timer. In this case it will parse its configuration file epn.conf(5) and send an email to users whose passwords are expiring within the defined future date ranges.</p>
<p>See the OPTIONS section below and the epn.conf(5) man page on how to configure the tool.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--to-nbdays</b> <i>&lt;number of days&gt;</i></dt> 
<dd>The --to-nbdays CLI option can be used to determine the number of notifications that would be sent in a given timeframe. <p>If <b>--from-nbdays</b> is not specified, ipa-epn will look within a 24-hour long time range in &lt;number of days&gt; days.</p> <p>if <b>--from-nbdays</b> is specified, the date range starts at <b>--from-nbdays</b> days in the future and ends at <b>--to-nbdays</b> in the future.</p> <p>Together, these two CLI options can be used to determine how many emails would be sent in a specific time in the future.</p> <p>The <b>--to-nbdays</b> CLI option implies <b>--dry-run</b>.</p> </dd> 
<dt><b>--from-nbdays</b> <i>&lt;number of days&gt;</i></dt> 
<dd>See <b>--to-nbdays</b> for an explanation. This option must be used in conjunction with <b>--to-nbdays</b>.</dd> 
<dt><b>--dry-run</b></dt> 
<dd>The <b>--dry-run</b> CLI option is intended to test ipa-epn's configuration. <p>For instance, if notify_ttls is set to 21, 14, 3, <b>--dry-run</b> would display the list of users whose passwords would expire in 21, 14, and 3 days in the future.</p> </dd> 
<dt><b>--mail-test</b></dt> 
<dd>The <b>--mail-test</b> CLI option will send an e-mail to the configured smtp_admin value in /etc/ipa/epn.conf. Generic values for the substitution variables are set so this is also useful for testing and configuring the mail template.  </dd>
</dl> <h2>TEMPLATE</h2>
<p>The template for the e-mail message is contained in /etc/ipa/epn/expire_msg.template. The following template variables are available.</p>
<dl> 
<dt>User ID: uid</dt> 
 
<dt>Full name: fullname</dt> 
 
<dt>First name: first</dt> 
 
<dt>Last name: Last</dt> 
 
<dt>Password expiration date: expiration</dt> 

</dl> <h2>EXAMPLES</h2>
<pre>   # date
   Sun 12 Apr 2020 06:23:08 AM CEST
   # ipa-epn --dry-run
   [
      {
         &quot;uid&quot;: &quot;user5&quot;,
         &quot;cn&quot;: &quot;user 5&quot;,
         &quot;krbpasswordexpiration&quot;: &quot;2020-04-17 15:51:53&quot;,
         &quot;mail&quot;: &quot;['user5@ipa.test']&quot;
      }
   ]
   The IPA-EPN command was successful
   # ipa-epn --to-nbdays 6 --dry-run 
   [
      {
         &quot;uid&quot;: &quot;user5&quot;,
         &quot;cn&quot;: &quot;user 5&quot;,
         &quot;krbpasswordexpiration&quot;: &quot;2020-04-17 15:51:53&quot;,
         &quot;mail&quot;: &quot;['user5@ipa.test']&quot;
      }
   ]
   The IPA-EPN command was successful
   # ipa-epn --from-nbdays 2 --to-nbdays 6 --dry-run
   [
      {
         &quot;uid&quot;: &quot;user5&quot;,
         &quot;cn&quot;: &quot;user 5&quot;,
         &quot;krbpasswordexpiration&quot;: &quot;2020-04-17 15:51:53&quot;,
         &quot;mail&quot;: &quot;['user5@ipa.test']&quot;
      }
   ]
   The IPA-EPN command was successful
   # ipa-epn --from-nbdays 8 --to-nbdays 12 --dry-run
   [
      {
         &quot;uid&quot;: &quot;user3&quot;,
         &quot;cn&quot;: &quot;user 5&quot;,
         &quot;krbpasswordexpiration&quot;: &quot;2020-04-21 00:00:08&quot;,
         &quot;mail&quot;: &quot;['user3@ipa.test']&quot;
      }
   ]
   The IPA-EPN command was successful
</pre> <h2>EXIT STATUS</h2>
<p>The exit status is 0 on success, nonzero on error.</p>
 <h2>SEE ALSO</h2><p> RFE: https://pagure.io/freeipa/issue/3687 <br/> Design document: https://github.com/freeipa/freeipa/blob/master/doc/designs/expiring-password-notification.md</p>

 <h2>KNOWN BUGS</h2><p> None yet.</p>
 <h2>REPORTING BUGS AND ENHANCEMENT IDEAS</h2>
<pre>   Please make sure first the issue is not already reported by searching at https://pagure.io/freeipa/issues. If it is not, file a new issue at https://pagure.io/freeipa/new_issue.
</pre>

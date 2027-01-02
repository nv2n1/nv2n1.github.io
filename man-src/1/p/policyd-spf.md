---
title: "policyd-spf(1)"
name: "policyd-spf"
section: "1"
letter: "p"
url: "/docs/linux/man/1-policyd-spf/"
description: "policyd-spf – pure-Python Postfix policy daemon for SPF checking"
---

<p>policyd-spf – pure-Python Postfix policy daemon for SPF checking</p> <h2>VERSION</h2>
<p>3.1.0</p>
 <h2>USAGE</h2>
<p>NOTE: Depending on the packaging and distribution, the exact path to the executable may vary.</p>
<p>$ policyd-spf (Start using installed config file)</p>
<p>$ policyd-spf -h (Display usage message)</p>
<p>$ policyd-spf /etc/postfix-policyd-spf-python/policyd-spf.conf <br/> (Config file name to use)</p>
<p>Configuration options are described in the sample configuration file installed in /usr/share/doc/postfix-policyd-spf-python (policyd-spf.conf.commented) and in policyd-spf.conf(5). The configuration file in installed in /etc/postfix-policyd-spf-python/.</p>
<p>Additionally, whitelisting certain IP addresses or IP addresses used by listed domains from SPF checks is supported. Skipping SPF checks for local submission or trusted relays is also provided. The sample configuration file and policyd-spf.conf(5) shows the format to use.</p>
 <h2>OTHER DOCUMENTATION</h2>
<p>This documentation assumes you have read Postfix's README_FILES/ SMTPD_POLICY_README and are generally familiar with Sender Policy Framework (SPF). See RFC 7208 for details.</p>
<p>See man 5 policyd-spf.conf for configuration file information.</p>
<p>man 5 policyd-spf.peruser provides documentation on setting up and using different configuration options on a per user (mail reciepient) basis.</p>
 <h2>SYNOPSIS</h2>
<p>python-policyd-spf is a Postfix SMTPd policy daemon for SPF checking. It is implemented in pure Python and uses the pyspf module. The SPF web site is http://www.openspf.org/. The Postfix configuration must be changed to check SPF.</p><h2>DESCRIPTION</h2>
<p>Logging is sent to syslogd.</p>
<p>Each time a Postfix SMTP server process is started it connects to the policy service socket and Postfix runs one instance of this Python script. By default, a Postfix SMTP server process terminates after 100 seconds of idle time, or after serving 100 clients. Thus, the cost of starting this Python script is smoothed over time</p>
<p>The default policy_time_limit is 1000 seconds. This may be too short for some SMTP transactions to complete. As recommended in SMTPD_POLICY_README, this should be extended to 3600 seconds. To do so, set &quot;policy_time_limit = 3600&quot; in /etc/postfix/main.cf.</p>
<p>Messages that get a Fail SPF result will be rejected. Messages that get a Permerror are, by default, treated as if they had no SPF record. Messages that get a Temperror result are, by default, treated as if they had no SPF record, but can (and probably should) be deferred if otherwise permitted. Messages that get other SPF results (Pass, None, Neutral, Softfail) will have the SPF Received header prepended. Note: Spamasassisn 3.2 and follow will use this header for spam scoring so there is no need to configure a separate SPF check in these Spamassassin versions. See Spamassassin documentation for details.</p>
<p>Default Mail From rejection/deferal criteria are, by design, conservative. Default HELO check actions are to reject mail with other than Pass/None. HELO records are much simpler than Mail From records and rejecting based on HELO checking does not present a false positive risk. These settings are a matter of local policy and should be adjusted to meet the requirements of site administrators. See policyd-spf.conf(5) for configuration file details.</p>
 <h2>LOGGING</h2>
<p>Policyd-spf will log messages to syslog about it's activities. The &quot;debugLevel&quot; value in &quot;policyd-spf.conf&quot; can be increased to get additional information to be logged. When set to a value of &quot;0&quot;, only test results (SPF hits/misses) are logged. Results will be returned to Postfix and logged as a warning by Postfix also. For logging by this policy server, look for &quot;policyd-spf&quot; in your mail log files.</p>
 <h2>TESTING THE POLICY DAEMON</h2>
<p>Testing the policy daemon</p>
<p>To test the policy daemon by hand, execute:</p>
<p> <br/> policyd-spf</p>
<p>Each query is a bunch of attributes. Order does not matter, and the daemon uses only a few of all the attributes shown below:</p>
<p> <br/> request=smtpd_access_policy <br/> protocol_state=RCPT <br/> protocol_name=SMTP <br/> helo_name=some.domain.tld <br/> queue_id=8045F2AB23 <br/> instance=12345.6789 <br/> sender=foo@bar.tld <br/> recipient=bar@foo.tld <br/> client_address=1.2.3.4 <br/> client_name=another.domain.tld <br/> [empty line]</p>
<p>The policy daemon will answer in the same style, with an attribute list followed by a empty line:</p>
<p> <br/> action=dunno <br/> [empty line]</p>
 <h2>POSTFIX INTEGRATION</h2><p> 1. Add the following to /etc/postfix/master.cf:</p>
<p> <br/> policyd-spf unix - n n - 0 spawn <br/> user=policyd-spf argv=/usr/bin/policyd-spf</p>
<p> <br/> NOTE: Check the path to both the installed Python 3 interpreter and <br/> policyd-spf. These vary from system to system. To use non-default <br/> settings, you must also add the config file (see above and <br/> policyd-spf.conf(5) for details). Python and Python 3 versions <br/> prior to 3.3 are not supported.</p>
<p> <br/> 2. Configure the Postfix policy service in /etc/postfix/main.cf:</p>
<p> <br/> smtpd_recipient_restrictions = <br/> ... <br/> reject_unauth_destination <br/> check_policy_service unix:private/policyd-spf <br/> ... <br/> policyd-spf_time_limit = 3600</p>
<p> <br/> policyd-spf_time_limit is an instance of transport_time_limit. See <br/> SMTPD_POLICY_README or postconf (5) transport_time_limit for details.</p>
<p> <br/> NOTE: Specify check_policy_service AFTER reject_unauth_destination or <br/> else your system can become an open relay.</p>

<p> <br/> 3. Reload Postfix.</p>
 <h2>PERFORMANCE CONSIDERATIONS</h2>
<p>The time to complete DNS lookups associated with SPF checks is the most significant factor in policy server performance. Use of a capable local caching resolver is highly recommended. Specifics of resolver setup are outside the scope of this document.</p>
<p>Long waits for DNS answers can cause performance bottlenecks. There are two primary controls, policyd-spf.conf(5) has details, provided to affect DNS timing. Lookup_Time controls the overall time, in seconds, allowed for an SPF check to complete. Whitelist_Lookup_Time controls the amount of time allowed for individual DNS lookups associated with name based whitelist options.</p>
<p>Lookup_Time defaults to the 20 second value recommended by RFC 7208. This is a conservative recommendation and often a lower limit works quite well. Delays associated with whitelisting related DNS lookups can be avoided by using IP based options instead.</p>
<p>A shorter time increases the likelihood that the result for some messages will be a temporary error rather then the actual correct result. To avoid some reported interoperability issues with some greylisting implementations, TempError_Defer defaults to False. With TempError_Defer set to True, such TempError messages will be deferred and when retried, the responses should be in the local DNS resolver's cache.</p>
<p>The combination of a low Lookup_Time setting, TempError_Defer = True, and no DNS name based whitelisting will maximize SPF checking throughput with only mimimal delays. Consider a value of Lookup_Time = 5 seconds and monitor the system mail logs. If TempError results are rare or non-existent, the value can be lowered. If such result are common (more than 1% of mail), then the value should be raised.</p>
 <h2>SEE ALSO</h2>
<p>policyd-spf.conf(5), policyd-spf.peruser(5), python-spf, &lt;http://www.openspf.org&gt;, RFC 7208</p>
 <h2>AUTHORS</h2>
<p>This version of <b>policyd-spf (python)</b> was written by Copyright © 2007-2016 Scott Kitterman &lt;scott@kitterman.com&gt;. It is derived from Tumgreyspf, written by Sean Reifschneider, tummy.com, ltd &lt;jafo@tummy.com&gt;. Portions of the documentation were written by Meng Weng Wong &lt;mengwong@pobox.com&gt;.</p>
<p>This man-page was created by Scott Kitterman &lt;scott@kitterman.com&gt;. It is licensed under the same terms as the program.</p>

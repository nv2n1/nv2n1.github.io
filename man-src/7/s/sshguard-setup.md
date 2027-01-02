---
title: "sshguard-setup(7)"
name: "sshguard-setup"
section: "7"
letter: "s"
url: "/docs/linux/man/7-sshguard-setup/"
description: "sshguard-setup – setting up SSHGuard on your system"
---

<p>sshguard-setup – setting up SSHGuard on your system</p> <h2>DESCRIPTION</h2>
<p>To set up SSHGuard, write <i>sshguard.conf</i> and set up the backend, if necessary. Configuration options are documented in the sample configuration file. A good starting point is to copy it and make the necessary changes:</p> <dl> 
<dt>1.</dt> 
<dd>Set <b>BACKEND</b>. You may also need to set it up to work with SSHGuard (see BACKENDS).</dd> 
<dt>2.</dt> 
<dd>Set <b>FILES</b>, <b>LOGREADER</b>, or both. Alternatively, give <b>sshguard</b> a list of files to monitor as positional arguments on the command-line.</dd>
</dl><p>Use <b>FILES</b> to specify a space-separated list of log files to monitor. Use <b>LOGREADER</b> to specify a shell command to run to obtain logs. Both settings are ignored if files are given on the command-line.</p>
<p>Sample <b>LOGREADER</b> commands for <b><a href="/docs/linux/man/1-journalctl/">journalctl</a>(1)</b> and macOS 10.12+ are available in the sample configuration.</p> <h2>OTHER LOGS</h2> <h3>syslog-ng</h3>
<p>For <b>syslog-ng 2.x</b>, add the following lines to <i>syslog-ng.conf</i>:</p> 
<pre># pass only entries with auth+authpriv facilities from programs other than sshguard
filter sshlogs { facility(auth, authpriv) and not match(&quot;sshguard&quot;); };
# pass to this process with this template (avoids &amp;lt;ID&amp;gt; prefixes)
destination sshguardproc {
program(&quot;/usr/local/sbin/sshguard&quot;
template(&quot;$DATE $FULLHOST $MESSAGE\n&quot;));
};
log { source(src); filter(sshlogs); destination(sshguardproc); };
</pre>
<p>For <b>syslog-ng 3.x</b>, add the following lines to <i>syslog-ng.conf</i>:</p> 
<pre># enable 3.x mode
@version:3.0
# pass only entries with auth+authpriv facilities from programs other than sshguard
filter f_sshguard { facility(auth, authpriv) and not program(&quot;sshguard&quot;); };
# pass entries built with this format
destination sshguard {
program(&quot;/usr/sbin/sshguard&quot;
template(&quot;$DATE $FULLHOST $MSGHDR$MESSAGE\n&quot;)
);
};
log { source(src); filter(f_sshguard); destination(sshguard); };
</pre>
<p>After restarting <b>syslog-ng</b>, SSHGuard should start as soon as a log entry with facility <b>auth</b> or <b>authpriv</b> arrives. If you are monitoring services other than <b>sshd</b>, add the appropriate log facilities to <i>syslog-ng.conf</i>.</p> <h3>metalog</h3>
<p>Add the following lines to <i>metalog.conf</i>:</p> 
<pre>Stuff to protect from brute force attacks :
    # for ssh
    facility = &quot;*&quot;
    program = &quot;sshd&quot;
    # other services ...
    # log to /var/log/sshguard directory
    logdir = &quot;/var/log/sshguard&quot;
</pre>
<p>After restarting <b>metalog</b>, log entries will appear in <i>/var/log/sshguard</i>. Use <i>log polling</i> to monitor the <i>current</i> log.</p> <h2>BACKENDS</h2>
<p>SSHGuard can block attackers using one of several firewall backends that is selected at compile-time.</p>
<p><b>WARNING:</b></p> <p>Read the documentation for your firewall. Make sure you fully understand each rule or command in the examples below before using them. They may need to be adjusted to suit your particular configuration.</p><h3>pf</h3>
<p>SSHGuard adds attackers to table <i>&lt;sshguard&gt;</i>. Create the table and block attackers by adding the following lines to the end of <i>pf.conf</i>:</p> 
<pre>table &lt;sshguard&gt; persist
block in proto tcp from &lt;sshguard&gt;
</pre>
<p>After reloading the <b>pf</b> configuration, you can inspect the contents of the table using:</p> 
<pre># pfctl -t sshguard -T show
</pre>
<h3>ipfw</h3>
<p>SSHGuard creates and adds attackers to table 22. The table can be used to block attackers in your ruleset. For example:</p> 
<pre># ipfw add 5000 reset ip from table\(22\) to me
</pre>
<p>You can inspect the contents of the table using:</p> 
<pre># ipfw table 22 list
</pre>
<h3>firewalld</h3>
<p>Blocked attackers are added to two ipsets named sshguard4 and sshguard6. The entries in the ipsets are blocked by default in the default firewall zone. Additional firewall zones can be configured using:</p> 
<pre># firewall-cmd --zone=zone-name --permanent \
    --add-rich-rule=&quot;rule source ipset=sshguard4 drop&quot;
# firewall-cmd --zone=zone-name --permanent \
    --add-rich-rule=&quot;rule source ipset=sshguard6 drop&quot;
</pre>
<p>You can inspect the entries in the two ipsets using:</p> 
<pre># firewall-cmd --permanent --info-ipset=sshguard4
# firewall-cmd --permanent --info-ipset=sshguard6
</pre>
<h3>ipset</h3>
<p>Blocked attackers are added to two ipsets named sshguard4 and sshguard6. Nothing is blocked by default, but can used as a source for iptables and other tools. E.g.:</p> 
<pre># iptables  -I INPUT -m set --match-set sshguard4 src -j DROP
# ip6tables -I INPUT -m set --match-set sshguard6 src -j DROP
</pre>
<h3>netfilter/iptables</h3>
<p>Create a chain for SSHGuard:</p> 
<pre># iptables -N sshguard      # for IPv4
# ip6tables -N sshguard     # for IPv6
</pre>
<p>Update the INPUT chain to also pass the traffic to the sshguard chain at the very end of its processing. Specify in --dport all the ports of services your sshguard protects. If you want to prevent attackers from doing any traffic to the host, remove the option completely:</p> 
<pre># block any traffic from abusers
iptables -A INPUT -j sshguard
ip6tables -A INPUT -j sshguard
</pre>
<p>Or:</p> 
<pre># block abusers only for SSH, FTP, POP, IMAP services (use &quot;multiport&quot; module)
iptables -A INPUT -m multiport -p tcp --destination-ports 21,22,110,143 -j sshguard
ip6tables -A INPUT -m multiport -p tcp --destination-ports 21,22,110,143 -j sshguard
</pre>
<p>Verify that you have NOT a default allow rule passing all ssh traffic higher in the chain. Verify that you have NOT a default deny rule blocking all ssh traffic in your firewall. In either case, you already have the skill to adjust your firewall setup.</p>
<p>Here is a sample ruleset that makes sense:</p> 
<pre>iptables -N sshguard
# block whatever SSHGuard says be bad ...
iptables -A INPUT -j sshguard
# enable ssh, dns, http, https
iptables -A INPUT -p tcp --dport 22 -j ACCEPT
iptables -A INPUT -p udp --dport 53 -j ACCEPT
iptables -A INPUT -p tcp --dport 80 -j ACCEPT
iptables -A INPUT -p tcp --dport 443 -j ACCEPT
# and block everything else (default deny)
iptables -P INPUT DROP
</pre>
<p>When rebooting, most systems reset the firewall configuration by default. To preserve your configuration, you usually use the iptables-save and iptables-restore utilities. However, each Linux variant has its own &quot;right way&quot;.</p> <h3>nftables</h3>
<p>SSHGuard creates tables with a high priority and adds attackers to a set automatically.</p>
<p>You can inspect the contents of the sets using:</p> 
<pre># nft list set ip sshguard attackers
# nft list set ip6 sshguard attackers
</pre>
<p>Moreover, you can display sshguard's tables with:</p> 
<pre># nft list table ip sshguard
# nft list table ip6 sshguard
</pre>
<h2>TROUBLESHOOTING</h2> <h3>Is SSHGuard configured correctly?</h3>
<p>Check that the correct <b>FILES</b> (or <b>LOGREADER</b>) and BACKEND are set in <i>sshguard.conf</i>.</p> <h3>Is SSHGuard running?</h3>
<p>SSHGuard spawns a pipeline of cooperating processes. You can verify that SSHGuard is started correctly by viewing your process list using <b>ps</b> or <b>top</b>. Shown here are the processes associated with an example configuration:</p> 
<pre>/bin/sh /opt/sshguard/sbin/sshguard
tail -F -n 0 /tmp/log.txt
/opt/sshguard/libexec/sshg-parser
/opt/sshguard/libexec/sshg-blocker -a 30 -p 120 -s 1800 -N 128 -n 32
/bin/sh /usr/local/libexec/sshg-fw-null
</pre>
<p>In order:</p> <ul> <li>SSHGuard, installed in <i>/opt/sshguard</i>, is being interpreted by <i>/bin/sh</i>.</li> <li>SSHGuard launched <b>tail -F -n 0</b>, which is monitoring <i>/tmp/log.txt</i>.</li> <li>The default parser <b>sshg-parser</b> is running.</li> <li>The blocker is running with options <b>-a 30 -p 120 -s 1800 -N 128 -n 32</b>.</li> <li>The firewall <b>sshg-fw-null</b> is running. The null backend doesn't actually block any attacks.</li>
</ul>
<h3>Is SSHGuard recognizing attacks?</h3>
<p>SSHGuard recognizes attacks by parsing log messages. The format of log messages can occasionally change. If you are using the default, built-in attack parser, you can check if SSHGuard recognizes your attacks by running:</p> 
<pre>$ cat /var/log/auth.log | %PREFIX%/libexec/sshg-parser -a
</pre>
<p>Log messages that are recognized as attacks are prefixed with a '*' at the beginning of each line. If a log message that should be recognized as an attack is not, consider reporting it.</p> <h2>EXAMPLES</h2>
<p>Ignore <b>FILES</b> and monitor these files instead:</p> 
<pre># sshguard /var/log/auth.log /var/log/maillog
</pre>
<h2>SEE ALSO</h2>
<p>sshguard(8)</p>

---
title: "xymongrep(1)"
name: "xymongrep"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xymongrep/"
description: "xymongrep – pick out lines in hosts.cfg"
---

<p>xymongrep – pick out lines in hosts.cfg</p> <h2>SYNOPSIS</h2>
<pre><code>xymongrep --help
xymongrep --version
xymongrep [--noextras] [--test-untagged] [--web] [--net] [--loadhostsfromxymond] TAG [TAG...]</code></pre><h2>DESCRIPTION</h2>
<p><i>xymongrep(1)</i> is for use by extension scripts that need to pick out the entries in a hosts.cfg file that are relevant to the script.</p>
<p>The utility accepts test names as parameters, and will then parse the hosts.cfg file and print out the host entries that have at least one of the wanted tests specified. Tags may be given with a trailing asterisk '*', e.g. &quot;xymongrep http*&quot; is needed to find all http and https tags.</p>
<p>The xymongrep utility supports the use of &quot;include&quot; directives inside the hosts.cfg file, and will find matching tags in all included files.</p>
<p>If the DOWNTIME or SLA tags are used in the <i>hosts.cfg(5)</i> file, these are interpreted relative to the current time. xymongrep then outputs a &quot;INSIDESLA&quot; or &quot;OUTSIDESLA&quot; tag for easier use by scripts that want to check if the current time is inside or outside the expected uptime window.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--noextras</dt> 
<dd>Remove the &quot;testip&quot;, &quot;dialup&quot;, &quot;INSIDESLA&quot; and &quot;OUTSIDESLA&quot; tags from the output.  </dd> 
<dt>--test-untagged</dt> 
<dd>When using the XYMONNETWORK environment variable to test only hosts on a particular network segment, xymonnet will ignore hosts that do not have any &quot;NET:x&quot; tag. So only hosts that have a NET:$XYMONNETWORK tag will be tested. <br/> With this option, hosts with no NET: tag are included in the test, so that all hosts that either have a matching NET: tag, or no NET: tag at all are tested.  </dd> 
<dt>--no-down[=TESTNAME]</dt> 
<dd>xymongrep will query the Xymon server for the current status of the &quot;conn&quot; test, and if TESTNAME is specified also for the current state of the specified test. If the status of the &quot;conn&quot; test for a host is non-green, or the status of the TESTNAME test is disabled, then this host is ignored and will not be included in the output. This can be used to ignore hosts that are down, or hosts where the custom test is disabled.  </dd> 
<dt>--web</dt> 
<dd>Search the hosts.cfg file following include statements as a Xymon web-server would.  </dd> 
<dt>--net</dt> 
<dd>Search the hosts.cfg file following include statements as when running xymonnet.  </dd> 
<dt>--loadhostsfromxymond</dt> 
<dd>xymongrep will normally attempt to load the HOSTSCFG file by itself when searching for lines to transmit. If the file is unreadable, it will exit out. With this option, it will query the xymond server (set via the XYMONSERVER environment) for the hosts file. This can be used if you're running this on a client or remote system and can't or don't want to have the hosts.cfg file synchronized across your servers.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>If your hosts.cfg file looks like this</p>
<p> <br/> 192.168.1.1 www.test.com # ftp telnet !oracle <br/> 192.168.1.2 db1.test.com # oracle <br/> 192.168.1.3 mail.test.com # smtp</p>
<p>and you have a custom Xymon extension script that performs the &quot;oracle&quot; test, then running &quot;xymongrep oracle&quot; would yield</p>
<p> <br/> 192.168.1.1 www.test.com # !oracle <br/> 192.168.1.2 db1.test.com # oracle</p>
<p>so the script can quickly find the hosts that are of interest.</p>
<p>Note that the reverse-test modifier - &quot;!oracle&quot; - is included in the output; this also applies to the other test modifiers defined by Xymon (the dial-up and always-true modifiers).</p>
<p>If your extension scripts use more than one tag, just list all of the interesting tags on the command line.</p>
<p>xymongrep also supports the &quot;NET:location&quot; tag used by xymonnet, so if your script performs network checks then it will see only the hosts that are relevant for the test location that the script currently executes on.</p>
 <h2>USE IN EXTENSION SCRIPTS</h2>
<p>To integrate xymongrep into an existing script, look for the line in the script that grep's in the $HOSTSCFG file. Typically it will look somewhat like this:</p>
<p> <br/> $GREP -i &quot;^[0-9].*#.*TESTNAME&quot; $HOSTSCFG | ... code to handle test</p>
<p>Instead of the grep, we will use xymongrep. It then becomes</p>
<p> <br/> $XYMONHOME/bin/xymongrep TESTNAME | ... code to handle test</p>
<p>which is simpler, less error-prone and more efficient.</p>
 <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>XYMONNETWORK</dt> 
<dd>If set, xymongrep outputs only lines from hosts.cfg that have a matching NET:$XYMONNETWORK setting.  </dd> 
<dt>HOSTSCFG</dt> 
<dd>Filename for the Xymon <i>hosts.cfg(5)</i> file.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>$HOSTSCFG</dt> 
<dd>The Xymon hosts.cfg file  </dd>
</dl> <h2>SEE ALSO</h2>
<p>hosts.cfg(5), xymonserver.cfg(5)</p>

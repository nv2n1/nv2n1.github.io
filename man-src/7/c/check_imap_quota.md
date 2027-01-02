---
title: "check_imap_quota(7)"
name: "check_imap_quota"
section: "7"
letter: "c"
url: "/docs/linux/man/7-check_imap_quota/"
description: "check_imap_quota – connects to an IMAP account and checks the quota"
---

<p>check_imap_quota – connects to an IMAP account and checks the quota</p> <h2>SYNOPSIS</h2>
<pre><code> check_imap_quota -vV
 check_imap_quota -?
 check_imap_quota --help</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>--warning &lt;seconds&gt;</dt> 
<dd>Warn if it takes longer than &lt;seconds&gt; to connect to the IMAP server. Default is 15 seconds. Also known as: -w &lt;seconds&gt;</dd> 
<dt>--critical &lt;seconds&gt;</dt> 
<dd>Return a critical status if it takes longer than &lt;seconds&gt; to connect to the IMAP server. Default is 30 seconds. See also: --capture-critical &lt;messages&gt; Also known as: -c &lt;seconds&gt;</dd> 
<dt>--timeout &lt;seconds&gt;</dt> 
<dd>Abort with critical status if it takes longer than &lt;seconds&gt; to connect to the IMAP server. Default is 60 seconds. The difference between timeout and critical is that, with the default settings, if it takes 45 seconds to connect to the server then the connection will succeed but the plugin will return CRITICAL because it took longer than 30 seconds. Also known as: -t &lt;seconds&gt;</dd> 
<dt>--hostname &lt;server&gt;</dt> 
<dd>Address or name of the IMAP server. Examples: mail.server.com, localhost, 192.168.1.100 Also known as: -H &lt;server&gt;</dd> 
<dt>--port &lt;number&gt;</dt> 
<dd>Service port on the IMAP server. Default is 143. If you use SSL, default is 993. Also known as: -p &lt;number&gt;</dd> 
<dt>--username &lt;username&gt;</dt> 
 
<dt>--password &lt;password&gt;</dt> 
<dd>Username and password to use when connecting to IMAP server. Also known as: -U &lt;username&gt; -P &lt;password&gt;</dd> 
<dt>--mailbox &lt;mailbox&gt;</dt> 
<dd>Use this option to specify the mailbox to search for messages. Default is INBOX. Also known as: -m &lt;mailbox&gt;</dd> 
<dt>--ssl</dt> 
 
<dt>--nossl</dt> 
<dd>Enable SSL protocol. Requires IO::Socket::SSL. <p>Using this option automatically changes the default port from 143 to 993. You can still override this from the command line using the --port option.</p> <p>Use the nossl option to turn off the ssl option.</p> </dd> 
<dt>--hires</dt> 
<dd>Use the Time::HiRes module to measure time, if available.</dd> 
<dt>--verbose</dt> 
<dd>Display additional information. Useful for troubleshooting. Use together with --version to see the default warning and critical timeout values. <p>If the selected mailbox was not found, you can use verbosity level 3 (-vvv) to display a list of all available mailboxes on the server.</p> <p>Also known as: -v</p> </dd> 
<dt>--version</dt> 
<dd>Display plugin version and exit. Also known as: -V</dd> 
<dt>--help</dt> 
<dd>Display this documentation and exit. Does not work in the ePN version. Also known as: -h</dd> 
<dt>--usage</dt> 
<dd>Display a short usage instruction and exit.</dd>
</dl> <h2>EXAMPLES</h2> <h3>Report how many emails are in the mailbox</h3>
<pre> $ check_imap_receive -H mail.server.net --username mailuser --password mailpass
 -s ALL --nodelete
 IMAP RECEIVE OK - 1 seconds, 7 found
</pre> <h3>Report the email with the highest value</h3>
<p>Suppose your mailbox has some emails from an automated script and that a message from this script typically looks like this (abbreviated):</p>

<pre> To: mailuser@server.net
 From: autoscript@server.net
 Subject: Results of Autoscript
 Date: Wed, 09 Nov 2005 08:30:40 -0800
 Message-ID: &lt;auto-000000992528@server.net&gt;
 Homeruns 5
</pre>
<p>And further suppose that you are interested in reporting the message that has the highest number of home runs, and also to leave this message in the mailbox for future checks, but remove the other matching messages with lesser values:</p>

<pre> $ check_imap_receive -H mail.server.net --username mailuser --password mailpass
 -s SUBJECT -s &quot;Results of Autoscript&quot; --capture-max &quot;Homeruns (\d+)&quot;  --nodelete-captured
 IMAP RECEIVE OK - 1 seconds, 3 found, 1 captured, 5 max, 2 deleted
</pre> <h3>Troubleshoot your search parameters</h3>
<p>Add the --nodelete and --imap-retries=1 parameters to your command line.</p> <h2>EXIT CODES</h2>
<p>Complies with the Nagios plug-in specification: <br/> 0		OK			The plugin was able to check the service and it appeared to be functioning properly <br/> 1		Warning		The plugin was able to check the service, but it appeared to be above some &quot;warning&quot; threshold or did not appear to be working properly <br/> 2		Critical	The plugin detected that either the service was not running or it was above some &quot;critical&quot; threshold <br/> 3		Unknown		Invalid command line arguments were supplied to the plugin or the plugin was unable to check the status of the given hosts/service</p> <h2>NAGIOS PLUGIN NOTES</h2>
<p>Nagios plugin reference: http://nagiosplug.sourceforge.net/developer-guidelines.html</p>
<p>This plugin does NOT use Nagios DEFAULT_SOCKET_TIMEOUT (provided by utils.pm as $TIMEOUT) because the path to utils.pm must be specified completely in this program and forces users to edit the source code if their install location is different (if they realize this is the problem). You can view the default timeout for this module by using the --verbose and --version options together. The short form is -vV.</p>
<p>Other than that, it attempts to follow published guidelines for Nagios plugins.</p> <h2>SEE ALSO</h2>
<p>http://nagios.org/ http://search.cpan.org/~djkernen/Mail-IMAPClient-2.2.9/IMAPClient.pod http://search.cpan.org/~markov/Mail-IMAPClient-3.00/lib/Mail/IMAPClient.pod</p> <h2>CHANGES</h2>
<pre> Fri Nov 11 04:53:09 AST 2011
 + version 0.1 created with quota code contributed by Johan Romme
 Tue Dec 20 17:38:04 PST 2011
 + fixed bug where a quota of 0 was reported as an incorrect response from the server, thanks to Eike Arndt
 + version 0.2
</pre> <h2>AUTHOR</h2>
<p>Jonathan Buhacoff &lt;jonathan@buhacoff.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<pre> Copyright (C) 2011 Jonathan Buhacoff
 This program is free software; you can redistribute it and/or modify
 it under the terms of the GNU General Public License as published by
 the Free Software Foundation; either version 3 of the License, or
 (at your option) any later version.
 This program is distributed in the hope that it will be useful,
 but WITHOUT ANY WARRANTY; without even the implied warranty of
 MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 GNU General Public License for more details.
 You should have received a copy of the GNU General Public License
 along with this program.  If not, see &lt;http://www.gnu.org/licenses/&gt;.
 http://www.gnu.org/licenses/gpl.txt
</pre>

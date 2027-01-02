---
title: "rabid(8)"
name: "rabid"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rabid/"
description: "rabid – program to test POP server throughput."
---

<p>rabid – program to test POP server throughput.</p>
 <h2>SYNOPSIS</h2>
<pre><code>rabid [-r max-connections-per-minute] [-p processes] [-l local-address] [-c messages-per-connection] [-a] [-s ssl-percentage] [-i imap-percentage] [-b qmail-pop] [-d download-percentage[:delete-percentage]] [-[z|Z] debug-file] [-u] pop-server user-list-filename</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>rabid</b>, program.</p>
<p>It is designed to test the performance of POP email servers by reading all messages from randomly selected accounts as fast as possible. A future version will support rate limiting to provide a constant load (for testing SMTP servers).</p>
<p>The <b>pop-server</b> parameter specifies the IP address or name of the mail server that the mail is to downloaded from. If you want to specify a port other than port 110 then enclose the host address in square brackets and have the port address immidiately following. If you want a DNS lookup for every connection (for testing round-robin DNS) then immediately preceed the host address with a '+' character.</p>
<p>The <b>user-list-filename</b> is the name of a file which contains a list of user's email addresses and passwords. It will have one address per line and the password follows the address with a space to seperate.</p>
<p>The <b>processes</b> parameter is the number of processes that should be forked off to attempt seperate connections. A well configured mail server won't accept an unlimited number of connections so make sure you don't specify a number larger than the number your mail server is configured to handle. Also for sensible results make sure that you don't use enough to make your server thrash as the results won't be representative of real-world use.</p>
<p>The <b>max-connections-per-minute</b> parameter is for limiting the number of connections that the program makes. This is designed to be used when you want to test the performance of other programs when the system is under load. The default is 24000 connections per minute.</p>
<p>The <b>messages-per-connection</b> parameter specifies the maximum number of messages to download in a single POP session. The default is -1 (unlimited).</p>
<p>The <b>local-address</b> parameter specifies which local IP address(es) are used to make the outbound connections. Specified in the same way as the remote address. This is good for testing LocalDirectors or other devices that perform differently depending on which source IP address was used.</p>
<p>The <b>-a</b> command turns on all logging. All message data received will be logged. This will make it slow and it may not be able to saturate a fast Ethernet link...</p>
<p>The <b>-s</b> switch specifies the percentage of connections which are to use <b>TLS</b> AKA <b>SSL.</b> Use 0 for no SSL, or 100 for always SSL, or any number in between. Default is 0.</p>
<p>The <b>-i</b> switch specifies the percentage of IMAP connections (default is POP).</p>
<p>The <b>-b</b> switch allows you to specify breakage strings. Currently the only option is for Qmail POP server which adds an extra blank line at the end of each message. <b>-b qmail-pop</b> means to not report this as an error.</p>
<p><b>-d download-percentage[:delete-percentage]</b> allows you to specify what percentage of the messages are downloaded and what percentage of the downloaded messages are deleted. Default is 100%.</p>
<p>The <b>-u</b> switch causes the domain of user-names to be ignored. This allows you to have a single file with user-names and passwords which can be used by postal and rabid when using a server which doesn't accept a domain. By default postal will ignore the password field, rabid may or may not need the domain depending on the configuration of the POP server. The default is to use the domain (which is required if the same user is present in multiple domains), this switch causes the domain part to be stripped from the user-name field.</p>
<p>The <b>-z</b> switch allows you to specify a debugging file base. From this base one file is created for each thread (with a ':' and the thread number appended), each file is used to log all IO performed by that thread for debugging purposes.</p>
<p>The <b>-Z</b> switch is the same but creates a separate file for each connection as well with an attitional ':' appended followed by the connection number.</p>
 <h2>BUGS</h2>
<p>Doesn't actually do SSL or IMAP yet.</p>
 <h2>RETURN CODES</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>No Error</dd> 
<dt><b>1</b></dt> 
<dd>Bad Parameters</dd> 
<dt><b>2</b></dt> 
<dd>System Error, lack of memory or some other resource  </dd>
</dl> <h2>AUTHOR</h2>
<p>This program, it's manual page, and the Debian package were written by Russell Coker &lt;russell@coker.com.au&gt;.</p>
 <h2>AVAILABILITY</h2>
<p>The source is available from http://doc.coker.com.au/projects/postal/ .</p>
<p>See http://etbe.coker.com.au/category/benchmark for further information.</p>
 <h2>SEE ALSO</h2>
<p><b>postal</b>(8),<b>bhm</b>(8)</p>

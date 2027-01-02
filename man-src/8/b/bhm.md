---
title: "bhm(8)"
name: "bhm"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bhm/"
description: "bhm – program to send SMTP mail to /dev/null"
---

<p>bhm – program to send SMTP mail to /dev/null</p>
 <h2>SYNOPSIS</h2>
<pre><code>bhm [-m maximum-message-size] [-t threads] [-b bind-address] [-p listen-port] [ -s ] [-a] [-[z|Z] debug-file] [-r reverse-dns] user-list-filename</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>bhm</b>, program.</p>
<p>It is designed to test the performance of SMTP relay servers by receiving mail to /dev/null at random speeds.</p>
<p>The <b>user-list-filename</b> is the name of a file which contains a list of valid user's email addresses. The file may have three fields separated by spaces, the email address, the password (used for rabid) and an optional third field to specify what is to be done with the mail. A 'd' character means that it is to be deferred (SMTP 45x), a 'r' means that it is to be rejected (SMTP 55x), a 'b' means that it is to be accepted and bounced, and a 'g' means that it is to be grey-listed.</p>
<p>The <b>reverse-dns</b> file is in the same format as /etc/hosts and gives the value that will be used in the 220 message. Otherwise it will be <b>bhm</b></p>
<p>The <b>maximum-message-size</b> indicates the size in Kilobytes that will be the maximum size of a message that will be accepted. The default is 10240k.</p>
<p>The <b>-s</b> parameter enables SSL.</p>
<p>The <b>listen-port</b> parameter specifies the TCP port to listen on (default 25).</p>
<p>The <b>bind-address</b> parameter specifies the IP address to bind to (default is INADDR_ANY - accept connections on all local addresses).</p>
<p>The <b>threads</b> parameter is the number of threads that may be created to receive mail. Note that your BHM machine may have hardware and OS limits that determine how many connections it may receive.</p>
<p>The <b>-a</b> command turns on all logging. All message data received will be logged. This will make it slow and it may not be able to saturate a fast Ethernet link...</p>
<p>The <b>-z</b> switch allows you to specify a debugging file base. From this base one file is created for each thread (with a ':' and the thread number appended), each file is used to log all IO performed by that thread for debugging purposes.</p>
<p>The <b>-Z</b> switch is the same but creates a separate file for each connection as well with an attitional ':' appended followed by the connection number.</p>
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
<p><b>postal</b>(8),<b>postal-list</b>(8),<b>rabid</b>(8)</p>

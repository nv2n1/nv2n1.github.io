---

title: "loggen(1)"
name: "loggen"
section: "1"
letter: "l"
url: "/docs/linux/man/1-loggen/"
description: "loggen – Generate syslog messages at a specified rate"
---

<p>loggen – Generate syslog messages at a specified rate</p> <h2>SYNOPSIS</h2>
<pre><code>loggen [options]target [port]</code></pre><h2>DESCRIPTION</h2>
<p>NOTE: The loggen application is distributed with the syslog-ng system logging application, and is usually part of the syslog-ng package. The latest version of the syslog-ng application is available at <b>the official syslog-ng website</b>[1].</p>
<p>This manual page is only an abstract, for the complete documentation of syslog-ng, see <b>The syslog-ng Administrator Guide</b>[2].</p>
<p>The <b>loggen</b> application is tool to test and stress-test your syslog server and the connection to the server. It can send syslog messages to the server at a specified rate, using a number of connection types and protocols, including TCP, UDP, and unix domain sockets. The messages can be generated automatically (repeating the <i>PADD</i>string over and over), or read from a file or the standard input.</p>
<p>When <b>loggen</b> finishes sending the messages, it displays the following statistics:</p>

<p>•<i>average rate</i>: Average rate the messages were sent in messages/second.</p>

<p>•<i>count</i>: The total number of messages sent.</p>

<p>•<i>time</i>: The time required to send the messages in seconds.</p>

<p>•<i>average message size</i>: The average size of the sent messages in bytes.</p>

<p>•<i>bandwidth</i>: The average bandwidth used for sending the messages in kilobytes/second.</p> <h2>OPTIONS</h2>
<p><b>--active-connections &lt;number-of-connections&gt;</b></p>
<p>Number of connections <b>loggen</b> will use to send messages to the destination. This option is usable only when using TCP or TLS connections to the destination. Default value: 1</p><p>The <b>loggen</b> utility waits until every connection is established before starting to send messages. See also the <i>--idle-connections</i> option.</p> <p><b>--csv</b> or <b>-C</b></p>
<p>Send the statistics of the sent messages to stdout as CSV. This can be used for plotting the message rate.</p>
<p><b>--dgram</b> or <b>-D</b></p>
<p>Use datagram socket (UDP or unix-dgram) to send the messages to the target. Requires the <i>--inet</i> option as well.</p>
<p><b>--dont-parse</b> or <b>-d</b></p>
<p>Do not parse the lines read from the input files, send them as received.</p>
<p><b>--help</b> or <b>-h</b></p>
<p>Display a brief help message.</p>
<p><b>--idle-connections &lt;number-of-connections&gt;</b></p>
<p>Number of idle connections <b>loggen</b> will establish to the destination. Note that <b>loggen</b> will not send any messages on idle connections, but the connection is kept open using keep-alive messages. This option is usable only when using TCP or TLS connections to the destination. See also the <i>--active-connections</i> option. Default value: 0</p>
<p><b>--inet</b> or <b>-i</b></p>
<p>Use the TCP (by default) or UDP (when used together with the <i>--dgram</i> option) protocol to send the messages to the target.</p>
<p><b>--interval &lt;seconds&gt;</b> or <b>-I &lt;seconds&gt;</b></p>
<p>The number of seconds <b>loggen</b> will run. Default value: 10</p>
<p><br/>
<b>Note</b>
<br/>
Note that when the <i>--interval</i> and <i>--number</i> are used together, <b>loggen</b> will send messages until the period set in <i>--interval</i> expires or the amount of messages set in <i>--number</i> is reached, whichever happens first.</p> <p><b>--ipv6</b> or <b>-6</b></p>
<p>Specify the destination using its IPv6 address. Note that the destination must have a real IPv6 address.</p>
<p><b>--loop-reading</b> or <b>-l</b></p>
<p>Read the file specified in <i>--read-file</i> option in loop: loggen will start reading from the beginning of the file when it reaches the end of the file.</p>
<p><b>--number &lt;number-of-messages&gt;</b> or <b>-n &lt;number-of-messages&gt;</b></p>
<p>Number of messages to generate.</p>
<p><br/>
<b>Note</b>
<br/>
Note that when the <i>--interval</i> and <i>--number</i> are used together, <b>loggen</b> will send messages until the period set in <i>--interval</i> expires or the amount of messages set in <i>--number</i> is reached, whichever happens first.</p> <p><b>--no-framing</b> or <b>-F</b></p>
<p>Do not use the framing of the IETF-syslog protocol style, even if the <i>syslog-proto</i> option is set.</p>
<p><b>--quiet</b> or <b>-Q</b></p>
<p>Output statistics only when the execution of <b>loggen</b> is finished. If not set, the statistics are displayed every second.</p>
<p><b>--permanent</b> or <b>-T</b></p>
<p>Keep sending logs indefinitely, without time limit.</p>
<p><b>--rate &lt;message/second&gt;</b> or <b>-r &lt;message/second&gt;</b></p>
<p>The number of messages generated per second for every active connection. Default value: 1000</p>
<p><b>--read-file &lt;filename&gt;</b> or <b>-R &lt;filename&gt;</b></p>
<p>Read the messages from a file and send them to the target. See also the <i>--skip-tokens</i> option.</p><p>Specify <i>-</i> as the input file to read messages from the standard input (stdio). Note that when reading messages from the standard input, <b>loggen</b> can only use a single thread. The <i>-R -</i> parameters must be placed at end of command, like: <b>loggen 127.0.0.1 1061 --read-file -</b></p> <p><b>--sdata &lt;data-to-send&gt;</b> or <b>-p &lt;data-to-send&gt;</b></p>
<p>Send the argument of the <i>--sdata</i> option as the SDATA part of IETF-syslog (RFC5424 formatted) messages. Use it together with the <i>--syslog-proto</i> option. For example: <i>--sdata &quot;[test name=\&quot;value\&quot;]</i></p>
<p><b>--size &lt;message-size&gt;</b> or <b>-s &lt;message-size&gt;</b></p>
<p>The size of a syslog message in bytes. Default value: 256. Minimum value: 127 bytes, maximum value: 8192 bytes.</p>
<p><b>--skip-tokens &lt;number&gt;</b></p>
<p>Skips the specified number of space-separated tokens (words) at the beginning of every line. For example, if the messages in the file look like <i>foo bar message</i>, <i>--skip-tokens 2</i> skips the <i>foo bar</i> part of the line, and sends only the <i>message</i> part. Works only when used together with the <i>--read-file</i> parameter. Default value: 0</p>
<p><b>--stream</b> or <b>-S</b></p>
<p>Use a stream socket (TCP or unix-stream) to send the messages to the target.</p>
<p><b>--syslog-proto</b> or <b>-P</b></p>
<p>Use the new IETF-syslog message format as specified in RFC5424. By default, loggen uses the legacy BSD-syslog message format (as described in RFC3164). See also the <i>--no-framing</i> option.</p>
<p><b>--unix &lt;/path/to/socket&gt;</b> or <b>-x &lt;/path/to/socket&gt;</b></p>
<p>Use a UNIX domain socket to send the messages to the target.</p>
<p><b>--use-ssl</b> or <b>-U</b></p>
<p>Use an SSL-encrypted channel to send the messages to the target. Note that it is not possible to check the certificate of the target, or to perform mutual authentication.</p>
<p><b>--version</b> or <b>-V</b></p>
<p>Display version number of syslog-ng.</p> <h2>EXAMPLES</h2>
<p>The following command generates 100 messages per second for ten minutes, and sends them to port 2010 of the localhost via TCP. Each message is 300 bytes long.</p>
 <pre>loggen --stream --size 300 --rate 100 --interval 600 127.0.0.1 2010</pre> <p>The following command is similar to the one above, but uses the UDP protocol.</p>
 <pre>loggen --inet --dgram --size 300 --rate 100 --interval 600 127.0.0.1 2010</pre> <p>Send a single message on TCP6 to the <i>::1</i> IPv6 address, port <i>1061</i>:</p>
 <pre>loggen --ipv6 --number 1 ::1 1061</pre> <p>Send a single message on UDP6 to the <i>::1</i> IPv6 address, port <i>1061</i>:</p>
 <pre>loggen --ipv6 --dgram --number 1 ::1 1061</pre> <p>Send a single message using a unix domain-socket:</p>
 <pre>loggen --unix --stream --number 1 &lt;/path/to/socket&gt;</pre> <p>Read messages from the standard input (stdio) and send them to the localhost:</p>
 <pre>loggen 127.0.0.1 1061 --read-file -</pre> <h2>FILES</h2>
<p>/usr/bin/loggen</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-syslog-ng-conf/">syslog-ng.conf</a></b>(5)</p>

<p><br/>
<b>Note</b>
</p><p>For the detailed documentation of see <b></b><b>The 4.8 Administrator Guide</b>[2]</p>
<p>If you experience any problems or need help with syslog-ng, visit the <b></b><b>syslog-ng mailing list</b>[3].</p>
<p>For news and notifications about of syslog-ng, visit the <b></b><b>syslog-ng blogs</b>[4].</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by the Balabit Documentation Team &lt;documentation@balabit.com&gt;.</p>  <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>the official syslog-ng website</dd>
</dl>
<p>https://www.balabit.com/log-management</p>
<dl> 
<dt> 2.</dt> 
<dd>The syslog-ng Administrator Guide</dd>
</dl>
<p>https://www.syslog-ng.com/technical-documents/doc/syslog-ng-open-source-edition/3.37/administration-guide</p>
<dl> 
<dt> 3.</dt> 
<dd><b>syslog-ng mailing list</b></dd>
</dl>
<p>https://lists.balabit.hu/mailman/listinfo/syslog-ng</p>
<dl> 
<dt> 4.</dt> 
<dd><b>syslog-ng blogs</b></dd>
</dl>
<p>https://syslog-ng.org/blogs/</p>

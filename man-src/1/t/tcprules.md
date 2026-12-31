---

title: "tcprules(1)"
name: "tcprules"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tcprules/"
description: "tcprules – compiles rules for tcpserver(1)."
---

<p>tcprules – compiles rules for <b>tcpserver</b>(1).</p> <h2>SYNOPSIS</h2>
<pre><code>tcprules cdb tmp</code></pre><h2>DESCRIPTION</h2>
<p><b>tcpserver</b>(1) optionally follows rules to decide whether a TCP connection is acceptable. For example, the rule</p>
<dl> 
 
<dd>18.23.0.32:deny</dd>
</dl>
<p>prohibits connections from IP address 18.23.0.32.</p>
<p><b>tcprules</b> reads rules from its standard input and writes them into <i>cdb</i> in a binary format suited for quick access by <b>tcpserver</b>(1).</p>
<p><b>tcprules</b> can be used while <b>tcpserver</b>(1) is running. It ensures that <i>cdb</i> is updated atomically. It does this by first writing the rules to <i>tmp</i> and then moving <i>tmp</i> on top of <i>cdb</i>. If <i>tmp</i> already exists, it is destroyed. The directories containing <i>cdb</i> and <i>tmp</i> must be writable to <b>tcprules</b>; they must also be on the same filesystem.</p>
<p>If there is a problem with the input or with <i>tmp</i>, <b>tcprules</b> complains and leaves <i>cdb</i> alone.</p>
<p>The binary <i>cdb</i> format is portable across machines.</p> <h2>RULE FORMAT</h2>
<p>A rule is one line. A file containing rules may also contain comments: lines beginning with # are ignored.</p>
<p>Each rule contains an address, a colon, and a list of instructions, with no extra spaces. When <b>tcpserver</b>(1) receives a connection from that address, it follows the instructions.</p> <h2>ADDRESSES</h2>
<p><b>tcpserver</b>(1) looks for rules with various addresses:</p>
<dl> 
<dt>1.</dt> 
<dd>$TCPREMOTEINFO@$TCPREMOTEIP, if $TCPREMOTEINFO is set;</dd> 
<dt>2.</dt> 
<dd>$TCPREMOTEINFO@=$TCPREMOTEHOST, if $TCPREMOTEINFO is set and $TCPREMOTEHOST is set;</dd> 
<dt>3.</dt> 
<dd>$TCPREMOTEIP;</dd> 
<dt>4.</dt> 
<dd>=$TCPREMOTEHOST, if $TCPREMOTEHOST is set;</dd> 
<dt>5.</dt> 
<dd>shorter and shorter prefixes of $TCPREMOTEIP ending with a dot;</dd> 
<dt>6.</dt> 
<dd>shorter and shorter suffixes of $TCPREMOTEHOST starting with a dot, preceded by =, if $TCPREMOTEHOST is set;</dd> 
<dt>7.</dt> 
<dd>=, if $TCPREMOTEHOST is set; and finally</dd> 
<dt>8.</dt> 
<dd>the empty string.</dd>
</dl>
<p><b>tcpserver</b>(1) uses the first rule it finds. You should use the <b>-p</b> option to <b>tcpserver</b>(1) if you rely on $TCPREMOTEHOST here.</p>
<p>For example, here are some rules:</p>
<p> <br/> joe@127.0.0.1:first <br/> 18.23.0.32:second <br/> :third <br/> 127.:fourth</p>
<p>If $TCPREMOTEIP is 10.119.75.38, <b>tcpserver</b>(1) will follow the third instructions.</p>
<p>If $TCPREMOTEIP is 18.23.0.32, <b>tcpserver</b>(1) will follow the second instructions.</p>
<p>If $TCPREMOTEIP is 127.0.0.1 and $TCPREMOTEINFO is bill, <b>tcpserver</b>(1) will follow the fourth instructions.</p>
<p>If $TCPREMOTEIP is 127.0.0.1 and $TCPREMOTEINFO is joe, <b>tcpserver</b>(1) will follow the first instructions.</p>
<p>You can use <b>tcprulescheck</b>(1) to see how tcpserver will interpret rules in <i>cdb</i>.</p> <h2>ADDRESS RANGES</h2>
<p><b>tcprules</b> treats 1.2.3.37-53:ins as an abbreviation for the rules 1.2.3.37:ins, 1.2.3.38:ins, and so on up through 1.2.3.53:ins. Similarly, 10.2-3.:ins is an abbreviation for 10.2.:ins and 10.3.:ins.</p> <h2>INSTRUCTIONS</h2>
<p>The instructions in a rule must begin with either allow or deny. deny tells <b>tcpserver</b>(1) to drop the connection without running anything. For example, the rule</p>
<dl> 
 
<dd>:deny</dd>
</dl>
<p>tells <b>tcpserver</b>(1) to drop all connections that aren't handled by more specific rules.</p>
<p>The instructions may continue with some environment variables, in the form var=&quot;x&quot;. <b>tcpserver</b>(1) adds an environment variable $var with value x. For example,</p>
<dl> 
 
<dd>10.0.:allow,RELAYCLIENT=&quot;@fix.me&quot;</dd>
</dl>
<p>adds an environment variable $RELAYCLIENT with value @fix.me. The quotes may be replaced by any repeated character:</p>
<dl> 
 
<dd>10.0.:allow,RELAYCLIENT=/@fix.me/</dd>
</dl>
<p>Any number of variables may be listed:</p>
<dl> 
 
<dd>127.0.0.1:allow,RELAYCLIENT=&quot;&quot;,TCPLOCALHOST=&quot;movie.edu&quot;</dd>
</dl> <h2>SEE ALSO</h2>
<p>tcpserver(1), tcprulescheck(1), argv0(1), fixcrio(1), recordio(1), rblsmtpd(1), tcpclient(1), <a href="/docs/linux/man/1-who/">who@</a>(1), <a href="/docs/linux/man/1-date/">date@</a>(1), <a href="/docs/linux/man/1-finger/">finger@</a>(1), <a href="/docs/linux/man/1-http/">http@</a>(1), tcpcat(1), mconnect(1), tcp-environ(5)</p>
<p>http://cr.yp.to/ucspi-tcp.html</p>

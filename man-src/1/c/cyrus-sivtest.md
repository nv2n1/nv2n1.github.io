---
title: "cyrus-sivtest(1)"
name: "cyrus-sivtest"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cyrus-sivtest/"
description: "sivtest – Cyrus IMAP documentation"
---

<p>sivtest – Cyrus IMAP documentation</p>
<p>Interactive MANAGESIEVE test program.</p>
<p>This is actually installed as a hard linked copy of <i><a href="/docs/linux/man/1-imtest/">imtest</a>(1)</i>.</p>
<p>It allows you to authenticate and send MANAGESIEVE commands to the server.</p> <h2>SYNOPSIS</h2>
<pre><code>imtest [ -t keyfile ] [ -p port ] [ -m mechanism ]
    [ -a userid ] [ -u userid ] [ -k num ] [ -l num ]
    [ -r realm ] [ -f file ] [ -n num ] [ -s ] [ -q ]
    [ -c ] [ -i ] [ -z ] [ -v ] [ -I file ] [ -x file ]
    [ -X file ] [ -w passwd ] [ -o option=value ]
    [ -H client-ip ] hostname</code></pre><h2>DESCRIPTION</h2>
<p><b>imtest</b> is a utility that allows you to authenticate to an IMAP server and interactively issue commands to it. Once authenticated you may issue any IMAP command by simply typing it in. It is capable of multiple SASL authentication mechanisms and handles encryption layers transparently. This utility is often used for testing the operation of an IMAP server. Also those developing IMAP clients find it useful.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-t keyfile, --keyfile=keyfile</b></dt> 
<dd>Enable TLS. <i>keyfile</i> contains the TLS public and private keys. Specify <b>&quot;&quot;</b> to negotiate a TLS encryption layer but not use TLS authentication.</dd>
</dl><dl> 
<dt><b>-p port, --port=port</b></dt> 
<dd>Port to connect to. If left off this defaults to <b>imap</b> as defined in <b>/etc/services</b>.</dd>
</dl><dl> 
<dt><b>-m mechanism, --mechanism=mechanism</b></dt> 
<dd>Force <b>imtest</b> to use <i>mechanism</i> for authentication. If not specified the strongest authentication mechanism supported by the server is chosen. Specify <i>login</i> to use the LOGIN command instead of AUTHENTICATE.</dd>
</dl><dl> 
<dt><b>-a userid, --authname=userid</b></dt> 
<dd>Userid to use for authentication; defaults to the current user. This is the userid whose password or credentials will be presented to the server for verification.</dd>
</dl><dl> 
<dt><b>-u userid, --username=userid</b></dt> 
<dd>Userid to use for authorization; defaults to the current user. This is the userid whose identity will be assumed after authentication. <p><b>NOTE:</b></p> </dd>
</dl> <p>This is only used with SASL mechanisms that allow proxying (e.g. PLAIN).</p><dl> 
<dt><b>-k num, --minssf=num</b></dt> 
<dd>Minimum protection layer required.</dd>
</dl><dl> 
<dt><b>-l num, --maxssf=num</b></dt> 
<dd>Maximum protection layer to use (<b>0</b>=none; <b>1</b>=integrity; etc). For example if you are using the GSSAPI authentication mechanism specifying <b>0</b> will force imtest to not use any layer and specifying <b>1</b> will force it to use the integrity layer. By default the maximum supported protection layer will be used.</dd>
</dl><dl> 
<dt><b>-r realm, --realm=realm</b></dt> 
<dd>Specify the <i>realm</i> to use. Certain authentication mechanisms may require one to specify the realm.</dd>
</dl><dl> 
<dt><b>-f file, --input-filename=file</b></dt> 
<dd>Pipe <i>file</i> into connection after authentication.</dd>
</dl><dl> 
<dt><b>-n num, --reauth-attempts=num</b></dt> 
<dd>Number of authentication attempts; default = 1. The client will attempt to do SSL/TLS session reuse and/or fast reauth if possible.</dd>
</dl><dl> 
<dt><b>-s, --require-tls</b></dt> 
<dd>Enable SSL over chosen protocol.</dd>
</dl><dl> 
<dt><b>-q, --require-compression</b></dt> 
<dd>Enable IMAP COMPRESSion (after authentication).</dd>
</dl><dl> 
<dt><b>-c, --do-challenge</b></dt> 
<dd>Enable challenge prompt callbacks. This will cause the OTP mechanism to ask for the one-time password instead of the secret pass-phrase (library generates the correct response).</dd>
</dl><dl> 
<dt><b>-i, --no-initial-response</b></dt> 
<dd>Don't send an initial client response for SASL mechanisms, even if the protocol supports it.</dd>
</dl><dl> 
<dt><b>-I file, --pidfile=file</b></dt> 
<dd>Echo the PID of the running process into <i>file</i> (This can be useful with -X).</dd>
</dl><dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>Verbose. Print out more information than usual.</dd>
</dl><dl> 
<dt><b>-z, --run-stress-test</b></dt> 
<dd>Timing test.</dd>
</dl><dl> 
<dt><b>-x file, --output-socket=file</b></dt> 
<dd>Open the named socket for the interactive portion.</dd>
</dl><dl> 
<dt><b>-X file</b></dt> 
<dd>Like -x, only close all file descriptors &amp; daemonize the process.</dd>
</dl><dl> 
<dt><b>-w password, --password=password</b></dt> 
<dd>Password to use (if not supplied, we will prompt).</dd>
</dl><dl> 
<dt><b>-o option=value, --sasl-option=option=value</b></dt> 
<dd>Set the SASL <i>option</i> to <i>value</i>.</dd>
</dl><dl> 
<dt><b>-H client-ip</b></dt> 
<dd>Enable the HAProxy protocol and send the specified client IP address in a v1 header. If the address is &quot;unknown&quot;, a v1 header with UNKNOWN protocol will be sent. If the address is &quot;local&quot;, a v2 header with LOCAL command will be sent.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i>imapd(8)</i></p>
<p><i><a href="/docs/linux/man/8-timsieved/">timsieved</a>(8)</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team, Nic Bernstein (Onlight)</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>

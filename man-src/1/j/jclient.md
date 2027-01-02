---
title: "jclient(1)"
name: "jclient"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jclient/"
description: "jclient – sample client for module mode (perl version)"
---

<p><br/> jclient</p> <h2>NAME</h2><p> jclient <br/> - sample client for module mode (perl version)</p> <h2>SYNOPSIS</h2>
<pre><code>jclient</code></pre><h2>DESCRIPTION</h2>
<p>This is yet another sample client written in perl. It will connect to Julius running in module mode, receive recognition results from Julius, and cna send commands to control Julius.</p>
<p>This is a tiny program with only 57 lines. You can use it for free.</p> <h2>EXAMPLES</h2>
<p>Invoke Julius with module mode by specifying &quot;<b>-module</b>&quot; option:</p>
<p>Then, at other terminal or other host, invoke <b>jclient</b> like below. The default hostname is &quot;localhost&quot;, and port number is 10500. You can change them by editing the top part of the script.</p>
<p>It will then receive the outputs of Julius and output the raw message to standard out. Also, by inputting a raw module command to the standard input of <b>jclient</b>, it will be sent to Julius. See manuals for the specification of module mode.</p> <h2>SEE ALSO</h2>
<p><b> julius </b>( 1 ) , <b> jcontrol </b>( 1 )</p> <h2>COPYRIGHT</h2>
<p>&quot;<b>jclient</b>&quot; has been developed by Dr. Ryuichi Nisimura (nisimura@sys.wakayama-u.ac.jp). Use at your own risk.</p>
<p>If you have any feedback, comment or request, please contact the E-mail address above, or look at the Web page below.</p>
<p>http://w3voice.jp/</p>

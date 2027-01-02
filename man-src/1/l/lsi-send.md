---
title: "lsi-send(1)"
name: "lsi-send"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lsi-send/"
description: "lsi-send – Send a file to a slack user or channel."
---

<p>lsi-send – Send a file to a slack user or channel.</p>
 <h2>SYNOPSIS</h2>
<pre><code>lsi-send [OPTIONS] DESTINATION &lt; file
lsi-send [OPTIONS] -F file DESTINATION</code></pre><h2>DESCRIPTION</h2>
<p>This command sends files to an instance of localslackirc that is running locally. <br/> DESTINATION indicates a channel or user to send the file to. <br/> When using the provided .service file and starting localslackirc with systemd, this command should be able to autodetect the location of the socket. <br/> In case the same user is running multiple instances, then it is possible that the path to the unix socket must be provides as a parameter. <br/> NOTE: the files are entirely loaded in RAM before sending.</p>
 <h3>Options:</h3>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show the help message and exit.  </dd> 
<dt><b>-f FILENAME, --filename FILENAME</b></dt> 
<dd>The name to give to the filename. <br/> It will appear on slack.  </dd> 
<dt><b>--control-socket CONTROL_SOCKET</b></dt> 
<dd>If the path to the socket cannot be auto-detected, this option must be used to indicate the path to connect to the control socket.  </dd> 
<dt><b>-F SOURCE, --file SOURCE</b></dt> 
<dd>When used, instead of reading from stdin, lsi-send will read from the specified file. <br/> The --filename option will be ignored in this case, and the real name of the file will be used.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>localslackirc</b>(1),<b>lsi-write</b>(1)</p>

 <h2>WEB</h2>
<p><b>https://codeberg.org/ltworf/localslackirc</b></p>
 <h2>AUTHOR</h2>
<pre>Salvo &quot;LtWorf&quot; Tomaselli &lt;tiposchi@tiscali.it&gt;</pre>

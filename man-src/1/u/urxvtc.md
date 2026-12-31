---

title: "urxvtc(1)"
name: "urxvtc"
section: "1"
letter: "u"
url: "/docs/linux/man/1-urxvtc/"
description: "urxvtc – control the urxvtd daemon"
---

<p>urxvtc – control the urxvtd daemon</p> <h2>SYNOPSIS</h2>
<pre><code>urxvtc [same options as for urxvt]</code></pre><h2>DESCRIPTION</h2>
<p>This manpage describes the <b>urxvtc</b> client program. It connects to the <b>urxvtd</b> daemon and requests a new terminal window. It takes the same arguments as the <b>urxvt</b> program. The environment will also be respected. Currently, it always returns immediately after contacting the daemon.</p> <h2>OPTIONS</h2>
<p>If the first option is <b>-k</b>, <b>urxvtc</b> tries to kill the daemon process and returns.</p>
<p>All options that are valid for <b>urxvt</b> are valid for <b>urxvtc</b>, too. Please note that options are interpreted in the context of the daemon process. However, as current working directory, process environment and any file descriptor (e.g. for &quot;-pty-fd&quot;) are preserved, this rarely makes a difference.</p> <h2>EXIT STATUS</h2>
<p>If everything went well, urxvtc returns with an exit status of 0. If contacting the daemon fails, it exits with the exit status 2. In all other error cases it returns with status 1.</p>
<p>This can be used to implement auto-starting behaviour, by checking for an exit status of 2, running &quot;urxvtd -f -q&quot; and retrying the call to urxvtc, like this:</p>

<pre>   #!/bin/sh
   urxvtc &quot;$@&quot;
   if [ $? -eq 2 ]; then
      urxvtd -q -o -f
      urxvtc &quot;$@&quot;
   fi
</pre> <h2>ENVIRONMENT</h2>
<p>All environment variables of the current process will be made available to the new instance, and will be interpreted as if <b>urxvt</b> were started directly.</p>
<dl> 
<dt><b>RXVT_SOCKET</b></dt> 
<dd>Both urxvtc and urxvtd use the environment variable <i>RXVT_SOCKET</i> to create a listening socket and to contact the urxvtd, respectively. If the variable is missing, <i></i><i>$HOME</i><i>/.urxvt/urxvtd-</i><i>&lt;nodename&gt;</i><i></i> is used. The variable must specify the absolute path of the socket to create.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-urxvt/">urxvt</a>(7), <a href="/docs/linux/man/1-urxvtd/">urxvtd</a>(1)</p>

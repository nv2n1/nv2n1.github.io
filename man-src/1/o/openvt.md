---

title: "openvt(1)"
name: "openvt"
section: "1"
letter: "o"
url: "/docs/linux/man/1-openvt/"
description: "openvt – start a program on a new virtual terminal (VT)."
---

<p>openvt – start a program on a new virtual terminal (VT).</p> <h2>SYNOPSIS</h2>
<pre><code>openvt [-c vtnumber] [OPTIONS] [--] command</code></pre><h2>DESCRIPTION</h2>
<p><b>openvt</b> will find the first available VT, and run on it the given <b>command</b> with the given <b>command options ,</b> standard input, output and error are directed to that terminal. The current search path ($PATH) is used to find the requested command. If no command is specified then the environment variable $SHELL is used.</p> <h3>OPTIONS</h3>
<dl> 
<dt><b>-c</b>, <b>--console</b>=<i>VTNUMBER</i></dt> 
<dd>Use the given VT number and not the first available. Note you must have write access to the supplied VT for this to work.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Force opening a VT without checking whether it is already in use.</dd> 
<dt><b>-e</b>, <b>--exec</b></dt> 
<dd>Directly execute the given command, without forking. This option is meant for use in <i>/etc/inittab</i>. If you want to use this feature in another context, be aware that <b>openvt</b> has to be a session leader in order for -e to work. See <b><a href="/docs/linux/man/2-setsid/">setsid</a></b>(2) or <b><a href="/docs/linux/man/1-setsid/">setsid</a></b>(1) on how to achieve this.</dd> 
<dt><b>-s</b>, <b>--switch</b></dt> 
<dd>Switch to the new VT when starting the command. The VT of the new command will be made the new current VT.</dd> 
<dt><b>-u</b>, <b>--user</b></dt> 
<dd>Figure out the owner of the current VT, and run login as that user. Suitable to be called by init. Shouldn't be used with <i>-c</i> or <i>-l</i>.</dd> 
<dt><b>-l</b>, <b>--login</b></dt> 
<dd>Make the command a login shell. A - is prepended to the name of the command to be executed.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Be a bit more verbose.</dd> 
<dt><b>-w</b>, <b>--wait</b></dt> 
<dd>wait for command to complete. If -w and -s are used together then <b>openvt</b> will switch back to the controlling terminal when the command completes.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print program version and exit.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this text and exit.</dd> 
<dt><b>--</b></dt> 
<dd>end of options to <b>openvt</b>.</dd>
</dl> <h2>NOTE</h2>
<p>If <b>openvt</b> is compiled with a getopt_long() and you wish to set options to the command to be run, then you must supply the end of options -- flag before the command.</p> <h2>EXAMPLES</h2>
<p><b>openvt</b> can be used to start a shell on the next free VT, by using the command:</p>
<dl> 
<dt><i>openvt bash</i></dt> 
 
<dt>To start the shell as a login shell, use:</dt> 
 
<dt><i>openvt -l bash</i></dt> 
 
<dt>To get a long listing you must supply the -- separator:</dt> 
 
<dt><i>openvt -- ls -l</i></dt> 

</dl> <h2>HISTORY</h2>
<p>Earlier, <b>openvt</b> was called <b>open</b>. It was written by Jon Tombs &lt;jon@gtex02.us.es&gt; or &lt;jon@robots.ox.ac.uk&gt;. The <i>-w</i> idea is from &quot;sam&quot;.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chvt/">chvt</a></b>(1), <b><a href="/docs/linux/man/1-deallocvt/">deallocvt</a></b>(1), <b><a href="/docs/linux/man/1-vlock/">vlock</a></b>(1), <b><a href="/docs/linux/man/1-login/">login</a></b>(1)</p>

---
title: "xrdp-sesrun(8)"
name: "xrdp-sesrun"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xrdp-sesrun/"
description: "xrdp-sesrun – xrdp-sesman(8) session launcher"
---

<p><b>xrdp-sesrun</b> - <b><a href="/docs/linux/man/8-xrdp-sesman/">xrdp-sesman</a></b>(8) session launcher</p>
 <h2>SYNTAX</h2>
<p><b>xrdp-sesrun</b> <i>--help</i></p>
<p><b>xrdp-sesrun</b> <i>[ options ] [ username ]</i></p>
 <h2>DESCRIPTION</h2>
<p><b>xrdp-sesrun</b> starts a session using <b><a href="/docs/linux/man/8-xrdp-sesman/">xrdp-sesman</a></b>(8). <br/> This is a tool useful for testing. It simply behaves like xrdp when some user logs in a new session and authenticates, thus starting a new session.</p>
<p>Default values for the options are set at compile-time. Run the utility with the '--help' option to see what the defaults are for your installation.</p>
<p>If no username is used, the current username is used, and no password needs to be provided. In this instance, it is important that any necessary authentication tokens for a GUI session (e.g. a Kerberos ticket) have already been acquired.</p>
<p>If a username is provided, a password must also be provided. In this instance the utility prompts for a password if neither <b>-p</b> or <b>-F</b> is used.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-g &lt;width&gt;x&lt;height&gt;</b></dt> 
<dd>Set session geometry. <br/> Note that most configurations will resize the session on connection, so this option may not do what you expect.</dd> 
<dt><b>-b &lt;bits-per-pixel&gt;</b></dt> 
<dd>Set session bits-per-pixel (colour depth). Some session types (i.e. Xorg) will ignore this setting.</dd> 
<dt><b>-t &lt;session-type&gt;</b></dt> 
<dd>Session type - one of Xorg or Xvnc. Alternatively, for testing only, use the numeric session code.</dd> 
<dt><b>-D &lt;directory&gt;</b></dt> 
<dd>Directory to run the new session in. Defaults to $HOME for the specified user.</dd> 
<dt><b>-S &lt;shell&gt;</b></dt> 
<dd>Specify an alternate shell to run, instead of the default window manager.</dd> 
<dt><b>-p &lt;password&gt;</b></dt> 
<dd>Password for user. USE FOR TESTING ONLY - the password will be visible in the output of the <b>ps</b> command.</dd> 
<dt><b>-F &lt;file-descriptor&gt;</b></dt> 
<dd>Specify a file descriptor (normally 0) to read the password in from. This is a secure way to pass the password in to the utility.</dd> 
<dt><b>-c &lt;sesman-ini&gt;</b></dt> 
<dd>Specify a different sesman.ini file. This file is used to find out how to connect to <b>xrdp-sesman</b>.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><i>SESRUN_LOG_LEVEL</i></dt> 
<dd>Override the default logging level. One of &quot;error&quot;, &quot;warn&quot;, &quot;info&quot;, &quot;debug&quot;, &quot;trace&quot; or a number 1-5.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>xrdp-sesrun</b></dt> 
<dd>Create a default session for the current user.</dd> 
<dt><b>xrdp-sesrun -F 0 user1 &lt;passwd.txt</b></dt> 
<dd>Create a default session for user <b>user1</b> with a password from a file</dd> 
<dt><b>xrdp-sesrun -t Xvnc -S /usr/bin/xterm user1</b></dt> 
<dd>Create an extremely minimal Xvnc session for user <b>user1</b>. This could be useful for debugging why the standard session is not starting properly. Note you would need to install the <b>xterm</b> utility first. The <b>gnome-terminal</b> utility probably won't work here.  </dd>
</dl> <h2>FILES</h2>
<p>/usr/sbin/xrdp-sesman <br/> /usr/bin/xrdp-sesrun <br/> /etc/xrdp/sesman.ini</p>
 <h2>AUTHORS</h2>
<p>Jay Sorg &lt;jsorg71@users.sourceforge.net&gt; <br/> Simone Fedele &lt;ilsimo@users.sourceforge.net&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-xrdp-sesman/">xrdp-sesman</a></b>(8), <b><a href="/docs/linux/man/5-sesman-ini/">sesman.ini</a></b>(5), <b><a href="/docs/linux/man/8-xrdp/">xrdp</a></b>(8), <b><a href="/docs/linux/man/5-xrdp-ini/">xrdp.ini</a></b>(5)</p>
<p>For more info on <b>xrdp</b> see <a href="http://www.xrdp.org/">http://www.xrdp.org/</a></p>

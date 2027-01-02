---
title: "gerealctl(1)"
name: "gerealctl"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gerealctl/"
description: "gerealctl – manage gereal serial console sessions"
---

<p>gerealctl – manage gereal serial console sessions</p> <h2>SYNOPSIS</h2>
<pre><code>gerealctl [options] command [session]</code></pre><h2>DESCRIPTION</h2>
<p><b>gerealctl</b> is the command-line control utility for <b>gereal</b>(8), an automated serial console management system based on GNU screen and systemd.</p>
<p>It allows users and administrators to list configured sessions, control their lifecycle via systemd, and attach to running screen sessions using a variety of authentication modes.</p>
 <h2>COMMANDS</h2>
<dl> 
<dt><b>list</b></dt> 
<dd>List all configured serial sessions.  </dd> 
<dt><b>start</b><i> session</i></dt> 
<dd>Start the given session via systemd.  </dd> 
<dt><b>stop</b><i> session</i></dt> 
<dd>Stop the given session via systemd.  </dd> 
<dt><b>restart</b><i> session</i></dt> 
<dd>Restart the given session via systemd.  </dd> 
<dt><b>status</b><i> session</i></dt> 
<dd>Show the systemd status of the given session.  </dd> 
<dt><b>attach</b><i> session</i></dt> 
<dd>Attach to the running screen session.  </dd>
</dl> <h2>ATTACHMENT MODES</h2>
<p>By default, <b>gerealctl</b> tries the available attachment modes in the following order:</p>

<dl> 
<dt><b>direct</b></dt> 
<dd>Attach directly to the screen session as the current user (using <b>screen -r gereal:&lt;session&gt;</b> as the user that has invoked gerealctl). This can also be used with a dedicated user whose shell is set to <b>gerealshell.</b>  </dd> 
<dt><b>multiuser</b></dt> 
<dd>Attach using GNU screen's multiuser feature. This requires screen to be setuid root and the session's <b>screenrc</b> file contain the <b>multiuser on</b> and <b>acladd &lt;user&gt;</b> directives.  </dd> 
<dt><b>sudo</b></dt> 
<dd>Attach by invoking screen as the session owner via sudo ( <b>sudo -u &lt;user&gt; screen -r gereal:&lt;session&gt;</b> ). To keep sudo from asking a password, enter <b>&lt;youruser&gt; ALL=(&lt;user&gt;) NOPASSWD: /usr/bin/screen -r gereal:*</b> in a sudo configuration file.</dd>
</dl>
<p>A specific mode can be forced using the <b>--mode</b> option.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-m</b>, <b>--mode</b> <b>{direct|multiuser|sudo}</b></dt> 
<dd>Force a specific attachment mode.  </dd> 
<dt><b>-c</b>, <b>--conf</b> <b>file</b></dt> 
<dd>Use an alternate configuration file. The default is <i>/etc/gereal/gereal.conf</i>.  </dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Enable verbose debug output.  </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help and exit.  </dd>
</dl> <h2>CONFIGURATION</h2>
<p>Session configuration is read from <b>gereal.conf</b>(5).</p>
<p>Changes to the configuration require a <b>systemctl daemon-reload</b> to regenerate systemd units.</p>
 <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Success.  </dd> 
<dt><b>1</b></dt> 
<dd>An error occurred.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gereal.conf</b>(5), <b><a href="/docs/linux/man/1-screen/">screen</a></b>(1), <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1), <b><a href="/docs/linux/man/8-sudo/">sudo</a></b>(8)</p>
 <h2>AUTHOR</h2>
<p>Marc Haber &lt;mh+debian-packages@zugschlus.de&gt;</p>

---

title: "xfce4-session-logout(1)"
name: "xfce4-session-logout"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xfce4-session-logout/"
description: "xfce4-session-logout – Logs out from Xfce"
---

<p>xfce4-session-logout – Logs out from Xfce</p> <h2>SYNOPSIS</h2>
<pre><code>xfce4-session-logout</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>xfce4-session-logout</b> command.</p>
<p>The <b>xfce4-session-logout</b> command allows you to programmatically logout from your Xfce session. It requests the session manager to display the logout confirmation screen, or, if given one of the command-line options below, causes the session manager to take the requested action immediately.</p>

 <h2>OPTIONS</h2>
<p><b>xfce4-session-logout</b> takes the following command line options:</p>
<dl> 
<dt><b>--logout</b></dt> 
<dd>Log out without displaying the logout dialog.</dd> 
<dt><b>--halt</b></dt> 
<dd>Halt without displaing the logout dialog.</dd> 
<dt><b>--reboot</b></dt> 
<dd>Reboot without displaying the logout dialog.</dd> 
<dt><b>--suspend</b></dt> 
<dd>Suspend without displaying the logout dialog.</dd> 
<dt><b>--hibernate</b></dt> 
<dd>Hibernate without displaying the logout dialog.</dd> 
<dt><b>--hybrid-sleep</b></dt> 
<dd>Hybrid Sleep without displaying the logout dialog.</dd> 
<dt><b>--fast</b></dt> 
<dd>Do a fast shutdown. This instructs the session manager not to save the session, but instead to quit everything quickly.</dd> 
<dt><b>--help</b></dt> 
<dd>Print a help screen and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Output version information and exit.  </dd>
</dl> <h2>AUTHOR</h2>
<p><b>xfce4-session-logout</b> and this manual page were written by Brian Tarricone &lt;kelnos@xfce.org&gt; and Benedikt Meurer &lt;benny@xfce.org&gt; as part of the Xfce project.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://gitlab.xfce.org/xfce/xfce4-session/.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2004 Benedikt Meurer. <br/> Copyright © 2008 Brian Tarricone.</p>

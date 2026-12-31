---

title: "xfce4-power-manager-settings(1)"
name: "xfce4-power-manager-settings"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xfce4-power-manager-settings/"
description: "xfce4-power-manager-settings – Settings dialog for the Xfce 4 Power manager"
---

<p>xfce4-power-manager-settings – Settings dialog for the Xfce 4 Power manager</p>
 <h2>SYNOPSIS</h2>
<pre><code>xfce4-power-manager-settings [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>xfce4-power-manager-settings</b> is a utility that comes with the Xfce4 power manager to access/change its configuration. It is a separate program that uses xfconf to load/save settings according to the user's choices. <b>xfce4-power-manager-settings</b> requires the Xfce4 power manager to be running because it connects to it via DBus and gets information about which settings should and should not be displayed; for example, the <b>xfce4-power-manager-settings</b> utility will not show the LCD brightness settings if no device was detected by the running instance of the Xfce4 power manager. <br/> You can run <b>xfce4-power-manager-settings</b> from the command line without specifying any extra arguments.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--debug</b></dt> 
<dd>Have the power manager print debug messages to the console; useful if you have to send in a bug report.</dd> 
<dt><b>--socket-id=SOCKET ID</b></dt> 
<dd>Settings manager socket, used when <b>xfce4-power-manager-settings</b> is embedded in the settings manager.</dd> 
<dt><b>--device-id=UpDevice object path</b></dt> 
<dd>Display a specific device by a specific UPower UpDevice object path.  </dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to <i>https://gitlab.xfce.org/xfce/xfce4-power-manager/</i>. Development discussion should be conducted on the <i>xfce4-dev@xfce.org</i> mailing list. Usage related questions should be directed to the <i>xfce@xfce.org</i> mailing list. See: <i>https://mail.xfce.org/mailman/listinfo/</i></p>
 <h2>HOMEPAGE</h2>
<p><i>https://docs.xfce.org/xfce/xfce4-power-manager/start</i></p>
 <h2>AUTHOR</h2>
<p>Ali Abdallah &lt;aliov@xfce.org&gt;, Eric Koegel &lt;eric@xfce.org&gt;, Simon Steinbeiss &lt;simon@xfce.org&gt;, Harald Judt &lt;h.judt@gmx.at&gt;</p>
 <h2>MANPAGE AUTHORS</h2>
<p>Ali Abdallah &lt;aliov@xfce.org&gt;, Robby Workman &lt;rworkman@slackware.com&gt;, Eric Koegel &lt;eric@xfce.org&gt;.</p>

---

title: "xfce4-power-manager(1)"
name: "xfce4-power-manager"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xfce4-power-manager/"
description: "xfce4-power-manager – The Xfce 4 Power manager"
---

<p>xfce4-power-manager – The Xfce 4 Power manager</p>
 <h2>SYNOPSIS</h2>
<pre><code>xfce4-power-manager [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>xfce4-power-manager</b> manages the power sources on the computer and the devices that can be controlled to reduce their power consumption (such as LCD brightness level, monitor sleep). In addition, <b>xfce4-power-manager</b> provides a set of freedesktop-compliant DBus interfaces to inform other applications about current power level so that they can adjust their power consumption, and it provides the inhibit interface which allows applications to prevent automatic sleep actions via the power manager; as an example, the operating system's package manager should make use of this interface while it is performing update operations. <br/> You can run <b>xfce4-power-manager</b> from the command line without specifying any extra arguments.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--daemon</b></dt> 
<dd>Starts the power manager in daemon mode.</dd> 
<dt><b>--debug</b></dt> 
<dd>Have the power manager print debug messages to the console; useful if you have to send in a bug report.</dd> 
<dt><b>--dump</b></dt> 
<dd>Have the power manager print the configuration information to the console.</dd> 
<dt><b>--restart</b></dt> 
<dd>Causes the running power manager to restart.</dd> 
<dt><b>--customize</b></dt> 
<dd>Shows the configuration dialog.</dd> 
<dt><b>--quit</b></dt> 
<dd>Causes any running instance of <b>xfce4-power-manager</b> to exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version information.  </dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to <i>https://gitlab.xfce.org/xfce/xfce4-power-manager/</i>. Development discussion should be conducted on the <i>xfce4-dev@xfce.org</i> mailing list. Usage related questions should be directed to the <i>xfce@xfce.org</i> mailing list. See: <i>https://mail.xfce.org/mailman/listinfo/</i></p>
 <h2>HOMEPAGE</h2>
<p><i>https://docs.xfce.org/xfce/xfce4-power-manager/start</i></p>
 <h2>AUTHOR</h2>
<p>Ali Abdallah &lt;aliov@xfce.org&gt;, Eric Koegel &lt;eric@xfce.org&gt;, Simon Steinbeiss &lt;simon@xfce.org&gt;, Harald Judt &lt;h.judt@gmx.at&gt;</p>
 <h2>MANPAGE AUTHORS</h2>
<p>Ali Abdallah &lt;aliov@xfce.org&gt;, Robby Workman &lt;rworkman@slackware.com&gt;, Eric Koegel &lt;eric@xfce.org&gt;.</p>

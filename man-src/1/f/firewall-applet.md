---

title: "firewall-applet(1)"
name: "firewall-applet"
section: "1"
letter: "f"
url: "/docs/linux/man/1-firewall-applet/"
description: "firewall-applet – firewalld applet"
---

<p>firewall-applet – firewalld applet</p> <h2>SYNOPSIS</h2>
<pre><code>firewall-applet [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p>firewall-applet is a tray applet for firewalld.</p> <h2>OPTIONS</h2>
<p><b>firewall-applet</b> does not support any special options.</p>
<p>The following options are supported:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Prints a short help text and exits.</p> <h2>QSETTINGS</h2>
<p><b>firewall-applet</b> has additional settings to adapt the look and feel. QSettings is used and stores them in <i>~/.config/firewall/applet.conf</i>. The file is automatically reloaded if it has been changed and the new settings will immediately be effective.</p>
<p>There is also the global config file <i>/etc/firewall/applet.conf</i>, which contains the default values. The settings in this file will be overloaded by settings in the user settings file.</p>
<p>Here is an example <i>applet.conf</i> file:</p>
 <pre>[General]
notifications=true
show-inactive=true
      </pre> <p>The following settings are supported:</p>
<p><b>notifications</b></p>
<p>The applet shows notifications if enabled. This setting can be enabled also in the applet with the &quot;Enable Notifications&quot; checkbox in the right mouse menu.</p><p>This setting defaults to <b>false</b>.</p>
<p>If notifications are shown for these actions if enabled:</p>

<p>•Connection to firewalld established</p>

<p>•Connection to firewalld lost</p>

<p>•Firewall has been reloaded</p>

<p>•Default zone has been changed</p>

<p>•Panic mode has been enabled or disabled</p>

<p>•Activation, deactivation or change of zones bound to interfaces</p>

<p>•Activation, deactivation or change of zones bound to sources addresses</p>
 <p><b>show-inactive</b></p>
<p>Show applet also if firewalld is not running. If firewalld has been stopped or is not running the applet will be hidden and not visible in the applet tray. Enable this setting to see the applet all the time for example to be sure that the firewall is active.</p><p>This setting defaults to <b>false</b>.</p> <p><b>shields-up</b></p>
<p>The shields-up zone name to be used if shields-up is enabled.</p><p>This setting defaults to '<b>block</b>'.</p> <p><b>shields-down</b></p>
<p>The shields-down zone name to be used if shields-up has been deactivated again.</p><p>This setting defaults to '<b>public</b>'.</p> <p><b>blink</b></p>
<p>If enabled, the applet icon blinks in these cases:</p>
<p>•Connection to firewalld lost</p>

<p>•Panic mode has been enabled or disabled</p>
<p>This setting defaults to <b>false</b>.</p> <p><b>blink-count</b></p>
<p>The number of blinks if <b>blink</b> is enabled.</p><p>This setting defaults to <b>5</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-firewall-applet/">firewall-applet</a></b>(1), <b><a href="/docs/linux/man/1-firewalld/">firewalld</a></b>(1), <b><a href="/docs/linux/man/1-firewall-cmd/">firewall-cmd</a></b>(1), <b><a href="/docs/linux/man/1-firewall-config/">firewall-config</a></b>(1), <b><a href="/docs/linux/man/5-firewalld-conf/">firewalld.conf</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-direct/">firewalld.direct</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-dbus/">firewalld.dbus</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-icmptype/">firewalld.icmptype</a></b>(5), <b><a href="/docs/linux/man/1-firewall-offline-cmd/">firewall-offline-cmd</a></b>(1), <b><a href="/docs/linux/man/5-firewalld-richlanguage/">firewalld.richlanguage</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-service/">firewalld.service</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-zone/">firewalld.zone</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-zones/">firewalld.zones</a></b>(5), <b>firewalld.policy</b>(5), <b>firewalld.policies</b>(5), <b><a href="/docs/linux/man/5-firewalld-ipset/">firewalld.ipset</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-helper/">firewalld.helper</a></b>(5)</p> <h2>NOTES</h2>
<p>firewalld home page:</p>
<p><b>http://firewalld.org</b></p> <h2>AUTHORS</h2>
<p><b>Thomas Woerner</b> &lt;twoerner@redhat.com&gt;</p>
<p>Developer</p>
<p><b>Jiri Popelka</b> &lt;jpopelka@redhat.com&gt;</p>
<p>Developer</p>
<p><b>Eric Garver</b> &lt;eric@garver.life&gt;</p>
<p>Developer</p>

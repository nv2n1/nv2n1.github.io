---
title: "rpm-plugins(8)"
name: "rpm-plugins"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rpm-plugins/"
description: "rpm-plugins – Plugins for the RPM Package Manager"
---

<p>rpm-plugins – Plugins for the RPM Package Manager</p> <h2>DESCRIPTION</h2>
<p>RPM plugins provide functionality that is not suited to be used everywhere. They may not be built or shipped on some platforms or may not be installed or be disabled on some systems.</p>
<p>This allows plugins to interface with systems that may not acceptable as a dependency for RPM and to provide functionality that may be unwanted under some circumstances.</p> <h2>CONFIGURATION</h2>
<p>Some plugins can be configured by specific macros or influenced by command line parameters. But most can only be turned on or off. See the plugin's man page for details.</p>
<p>Plugins are controlled by a macro <b>%__transaction_NAME</b> which is set to the location of the plugin file. Undefining the macro or setting it to <b>%{nil}</b> will prevent the plugin from being run.</p>
<p>This can be done on the RPM command line e.g. with <b>--undefine=__transaction_syslog</b>. To disable a plugin permanently, place a <i>macros.*</i> file in <i>/etc/rpm/</i> that contains</p>
 <pre>%__transaction_NAME %{nil}</pre> <p>Another option is to remove the plugin from the system if it is packaged in its own sub package.</p>
<p>For some operations it may be desirable to disable all plugins at once. This can be done by passing <b>--noplugins</b> to <b><a href="/docs/linux/man/8-rpm/">rpm</a></b>(8) at the command line.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-rpm/">rpm</a></b>(8), <b>rpm-plugin-audit</b>(8), <b>rpm-plugin-ima</b>(8), <b>rpm-plugin-prioreset</b>(8), <b>rpm-plugin-selinux</b>(8), <b>rpm-plugin-syslog</b>(8), <b><a href="/docs/linux/man/8-rpm-plugin-systemd-inhibit/">rpm-plugin-systemd-inhibit</a></b>(8)</p>

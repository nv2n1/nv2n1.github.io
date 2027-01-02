---
title: "ModulePropagationMonitor.conf(5)"
name: "modulepropagationmonitor-conf"
section: "5"
letter: "m"
url: "/docs/linux/man/5-modulepropagationmonitor-conf/"
description: "ModulePropagationMonitor.conf – Configuration file for the SvxLink server PropagationMonitor module"
---

<p>ModulePropagationMonitor.conf – Configuration file for the SvxLink server PropagationMonitor module</p> <h2>DESCRIPTION</h2>
<p><b>svxlink</b> is a general purpose voice service system for ham radio use. This man-page describe the SvxLink server configuration for the PropagationMonitor module.</p>
<p>The PropagationMonitor module is used to announce propagation alerts received from vhfdx.info or gooddx.net. The process of receiving the emails is outside of this module and have to be arranged separately. This module expect to find new emails under the spool directory. Messages from VHFDX should be put in a <i>vhfdx</i> subdirectory and messages from GoodDX should be put in a <i>dxrobot</i> subdirectory. This module must have write access to the subdirectories under the spool directory since it will move processed messages to an archive directory.</p> <h2>CONFIGURATION VARIABLES</h2>
<p>There are a couple of configuration variables that are common to all modules. The documentation for these can be found in the <b>svxlink.conf</b>(5) manual page.</p>
<p>Here is the description of all module specific configuration variables that the SvxLink PropagationMonitor module understands.</p> <h3>ModulePropagationMonitor</h3>
<dl> 
<dt><b>SPOOL_DIR</b></dt> 
<dd>Specify which directory to read incoming emails from. The default is <i>/var/spool/svxlink/propagation_monitor</i>.</dd>
</dl> <h2>RECEIVING THE ALERT EMAILS</h2>
<p>The first step in setting up the flow of alert emails is to actually getting them to the computer running SvxLink and, on that computer, to the user SvxLink run as. This can be done in two ways. One way is to forward emails directly via SMTP to the computer, if you have that possibility. A more common case propably is that you want to fetch alert emails using POP from some email account. The latter can be done using the <b><a href="/docs/linux/man/1-fetchmail/">fetchmail</a></b>(1) utility for example.</p>
<p>The next step is to store incoming emails in files under the propagation monitor spool directory. This is done using the <b><a href="/docs/linux/man/1-procmail/">procmail</a></b>(1) utility. When an incoming email is received, the mail server call procmail which look for a configuration file in the destination users home directory. For SvxLink, the home directory should be set to <i>/etc/svxlink</i>. In that directory a procmail configuration file, <b>.procmailrc</b>, is installed by default. The syntax is a bit cryptic but the file contains some helpful comments to help you understand it. Have a look at the <b>procmailrc</b> (5) and <b><a href="/docs/linux/man/5-procmailex/">procmailex</a></b>(5) manual pages for more details.</p>
<p>Finally, of course, you need to register with the vhfdx.info and/or gooddx.net site and set up for what geographic area and which bands you wish to receive alert emails for.</p> <h2>SELINUX</h2>
<p>Some Linux distributions have the SELinux security framework enabled. This is true for RedHat based distributions, like Fedora for example. SELinux will by default deny procmail to write the mail files in the propagation monitor spool directory. To fix this, run the following commands:</p>

<p>semanage fcontext -a -t user_home_t \</p><p><br/> &quot;/var/spool/svxlink/propagation_monitor(/.*)?&quot;</p><p>restorecon -r /var/spool/svxlink/propagation_monitor</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/svxlink/svxlink.conf</i> (or deprecated <i>/etc/svxlink.conf</i>)</dt> 
<dd>The system wide configuration file.</dd> 
<dt><i>~/.svxlink/svxlink.conf</i></dt> 
<dd>Per user configuration file.</dd> 
<dt><i>/etc/svxlink/svxlink.d/ModulePropagationMonitor.conf</i></dt> 
<dd>Global modularized configuration file. Depends on the CFG_DIR configuration variable setting.</dd> 
<dt><i>~/.svxlink/svxlink.d/ModulePropagationMonitor.conf</i></dt> 
<dd>Per user modularized configuration file. Depends on the CFG_DIR configuration variable setting.</dd> 
<dt><i>/var/spool/svxlink/propagation_monitor</i></dt> 
<dd>Spool directory for alert mails. This is the default path. What path is actually used is determined by the SPOOL_DIR configuration variable.</dd> 
<dt><i>/etc/svxlink/.procmailrc</i></dt> 
<dd>The configuration file for procmail. Procmail is used to write incoming alert emails into files in the spool directory.</dd>
</dl> <h2>AUTHOR</h2>
<p>Tobias Blomberg (SM0SVX) &lt;sm0svx at svxlink dot org&gt;</p> <h2>REPORTING BUGS</h2>
<p>Bugs should be reported using the issue tracker at https://github.com/sm0svx/svxlink.</p>
<p>Questions about SvxLink should not be asked using the issue tracker. Instead use the group set up for this purpose at groups.io: https://groups.io/g/svxlink</p> <h2>SEE ALSO</h2>
<p><b>svxlink.conf</b>(5), <b><a href="/docs/linux/man/1-procmail/">procmail</a></b>(1), <b><a href="/docs/linux/man/5-procmailrc/">procmailrc</a></b>(5), <b><a href="/docs/linux/man/5-procmailex/">procmailex</a></b>(5), <b><a href="/docs/linux/man/1-fetchmail/">fetchmail</a></b>(1)</p>

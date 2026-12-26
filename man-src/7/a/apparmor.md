---
title: "apparmor(7)"
name: "apparmor"
section: "7"
letter: "a"
url: "/docs/linux/man/7-apparmor/"
description: "AppArmor – kernel enhancement to confine programs to a limited set of resources."
---

<p>AppArmor – kernel enhancement to confine programs to a limited set of resources.</p> <h2>DESCRIPTION</h2>
<p>AppArmor is a kernel enhancement to confine programs to a limited set of resources. AppArmor's unique security model is to bind access control attributes to programs rather than to users.</p>
<p>AppArmor confinement is provided via <i>profiles</i> loaded into the kernel via <b><a href="/docs/linux/man/8-apparmor_parser/">apparmor_parser</a></b>(8), typically through the <i>apparmor.service</i> systemd unit, which is used like this:</p>

<pre>        # systemctl start apparmor
        # systemctl reload apparmor
</pre>
<p>AppArmor can operate in two modes: <i>enforcement</i>, and <i>complain or learning</i>:</p>
<ul> <li><i>enforcement</i> - Profiles loaded in enforcement mode will result in enforcement of the policy defined in the profile as well as reporting policy violation attempts to syslogd.</li> <li><i>complain</i> - Profiles loaded in &quot;complain&quot; mode will not enforce policy. Instead, it will report policy violation attempts. This mode is convenient for developing profiles. To manage complain mode for individual profiles the utilities <b>aa-complain</b>(8) and <b>aa-enforce</b>(8) can be used. These utilities take a program name as an argument.</li>
</ul>
<p>Profiles are traditionally stored in files in <i>/etc/apparmor.d/</i> under filenames with the convention of replacing the <b>/</b> in pathnames with <b>.</b> (except for the root <b>/</b>) so profiles are easier to manage (e.g. the <i>/usr/sbin/nscd</i> profile would be named <i>usr.sbin.nscd</i>).</p>
<p>Profiles are applied to a process at <b><a href="/docs/linux/man/3-exec/">exec</a></b>(3) time (as seen through the <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) system call): once a profile is loaded for a program, that program will be confined on the next <b><a href="/docs/linux/man/3-exec/">exec</a></b>(3). If a process is already running under a profile, when one replaces that profile in the kernel, the updated profile is applied immediately to that process. On the other hand, a process that is already running unconfined cannot be confined.</p>
<p>AppArmor supports the Linux kernel's securityfs filesystem, and makes available the list of the profiles currently loaded; to mount the filesystem:</p>

<pre>        # mount -tsecurityfs securityfs /sys/kernel/security
        $ cat /sys/kernel/security/apparmor/profiles
        /usr/bin/mutt
        /usr/bin/gpg
           ...
</pre>
<p>Normally, the initscript will mount securityfs if it has not already been done.</p>
<p>AppArmor also restricts what privileged operations a confined process may execute, even if the process is running as root. A confined process cannot call the following system calls:</p>

<pre>        create_module(2) delete_module(2) init_module(2) ioperm(2)
        iopl(2) ptrace(2) reboot(2) setdomainname(2)
        sethostname(2) swapoff(2) swapon(2) sysctl(2)
</pre> <h3>Complain mode</h3>
<p>Instead of denying access to resources the profile does not have a rule for AppArmor can &quot;allow&quot; the access and log a message for the operation that triggers it. This is called <i>complain mode</i>. It is important to note that rules that are present in the profile are still applied, so allow rules will still quiet or force audit messages, and deny rules will still result in denials and quieting of denial messages (see <i>Turn off deny audit quieting</i> if this is a problem).</p>
<p>Complain mode can be used to develop profiles incrementally as an application is exercised. The logged accesses can be added to the profile and then can the application further exercised to discover further additions that are needed. Because AppArmor allows the accesses the application will behave as it would if AppArmor was not confining it.</p>
<p><b>Warning</b> complain mode does not provide any security, only auditing, while it is enabled. It should not be used in a hostile environment or bad behaviors may be logged and added to the profile as if they are resource accesses that should be used by the application.</p>
<p><b>Note</b> complain mode can be very noisy with new or empty profiles, but with developed profiles might not log anything if the profile covers the application behavior well. See <i>Audit Rate Limiting</i> if complain mode is generating too many log messages.</p>
<p>To set a profile and any children or hat profiles the profile may contain into complain mode use</p>

<pre>        aa-complain /etc/apparmor.d/&lt;the-application&gt;
</pre>
<p>To manually set a specific profile in complain mode, add the &quot;complain&quot; flag, and then manually reload the profile:</p>

<pre>        profile foo flags=(complain) { ... }
</pre>
<p>Note that the &quot;complain&quot; flag must also be added manually to any hats or children profiles of the profile or they will continue to use the previous mode.</p>
<p>To enable complain mode globally, run:</p>

<pre>        echo -n complain &gt; /sys/module/apparmor/parameters/mode
</pre>
<p>or to set it on boot add:</p>

<pre>        apparmor.mode=complain
</pre>
<p>as a kernel boot parameter.</p>
<p><b>Warning</b> Setting complain mode globally disables all apparmor security protections. It can be useful during debugging or profile development, but setting it selectively on a per profile basis is safer.</p> <h2>ERRORS</h2>
<p>When a confined process tries to access a file it does not have permission to access, the kernel will report a message through audit, similar to:</p>

<pre>        audit(1386511672.612:238): apparmor=&quot;DENIED&quot; operation=&quot;exec&quot; 
          parent=7589 profile=&quot;/tmp/sh&quot; name=&quot;/bin/uname&quot; pid=7605 
          comm=&quot;sh&quot; requested_mask=&quot;x&quot; denied_mask=&quot;x&quot; fsuid=0 ouid=0
        audit(1386511672.613:239): apparmor=&quot;DENIED&quot; operation=&quot;open&quot; 
          parent=7589 profile=&quot;/tmp/sh&quot; name=&quot;/bin/uname&quot; pid=7605 
          comm=&quot;sh&quot; requested_mask=&quot;r&quot; denied_mask=&quot;r&quot; fsuid=0 ouid=0
        audit(1386511772.804:246): apparmor=&quot;DENIED&quot; operation=&quot;capable&quot;
          parent=7246 profile=&quot;/tmp/sh&quot; pid=7589 comm=&quot;sh&quot; pid=7589 
          comm=&quot;sh&quot; capability=2  capname=&quot;dac_override&quot;
</pre>
<p>The permissions requested by the process are described in the operation= and denied_mask= (for files - capabilities etc. use a slightly different log format). The &quot;name&quot; and process id of the running program are reported, as well as the profile name including any &quot;hat&quot; that may be active, separated by &quot;//&quot;. (&quot;Name&quot; is in quotes, because the process name is limited to 15 bytes; it is the same as reported through the Berkeley process accounting.)</p>
<p>For confined processes running under a profile that has been loaded in complain mode, enforcement will not take place and the log messages reported to audit will be of the form:</p>

<pre>        audit(1386512577.017:275): apparmor=&quot;ALLOWED&quot; operation=&quot;open&quot;
          parent=8012 profile=&quot;/usr/bin/du&quot; name=&quot;/etc/apparmor.d/tunables/&quot;
          pid=8049 comm=&quot;du&quot; requested_mask=&quot;r&quot; denied_mask=&quot;r&quot; fsuid=1000 ouid=0
        audit(1386512577.017:276): apparmor=&quot;ALLOWED&quot; operation=&quot;open&quot;
          parent=8012 profile=&quot;/usr/bin/du&quot; name=&quot;/etc/apparmor.d/tunables/&quot;
          pid=8049 comm=&quot;du&quot; requested_mask=&quot;r&quot; denied_mask=&quot;r&quot; fsuid=1000 ouid=0
</pre>
<p>If the userland auditd is not running, the kernel will send audit events to klogd; klogd will send the messages to syslog, which will log the messages with the KERN facility. Thus, DENIED and ALLOWED messages may go to either <i>/var/log/audit/audit.log</i> or <i>/var/log/messages</i>, depending upon local configuration.</p> <h2>DEBUGGING</h2>
<p>AppArmor provides a few facilities to log more information, which can help debugging profiles.</p> <h3>Enable debug mode</h3>
<p>When debug mode is enabled, AppArmor will log a few extra messages to dmesg (not via the audit subsystem). For example, the logs will state when <b><a href="/docs/linux/man/8-ld-so/">ld.so</a></b>(8) secure-execution mode has been applied in a profile transition.</p>
<p>To enable debug mode, run:</p>

<pre>        echo 1 &gt; /sys/module/apparmor/parameters/debug
</pre>
<p>or to set it on boot add:</p>

<pre>        apparmor.debug=1
</pre>
<p>as a kernel boot parameter.</p> <h3>Turn off deny audit quieting</h3>
<p>By default, operations that trigger &quot;deny&quot; rules are not logged. This is called <i>deny audit quieting</i>.</p>
<p>To turn off deny audit quieting, run:</p>

<pre>        echo -n noquiet &gt;/sys/module/apparmor/parameters/audit
</pre>
<p>or to set it on boot add:</p>

<pre>        apparmor.audit=noquiet
</pre>
<p>as a kernel boot parameter.</p> <h3>Force audit mode</h3>
<p>AppArmor can log a message for every operation that triggers a rule configured in the policy. This is called <i>force audit mode</i>.</p>
<p><b>Warning!</b> Force audit mode can be extremely noisy even for a single profile, let alone when enabled globally.</p>
<p>To set a specific profile in force audit mode, add the &quot;audit&quot; flag:</p>

<pre>        profile foo flags=(audit) { ... }
</pre>
<p>To enable force audit mode globally, run:</p>

<pre>        echo -n all &gt; /sys/module/apparmor/parameters/audit
</pre>
<p>or to set it on boot add:</p>

<pre>        apparmor.audit=all
</pre>
<p>as a kernel boot parameter.</p>
<p><b>Audit Rate Limiting</b></p>
<p>If auditd is not running, to avoid losing too many of the extra log messages, you will likely have to turn off rate limiting by doing:</p>

<pre>        echo 0 &gt; /proc/sys/kernel/printk_ratelimit
</pre>
<p>But even then the kernel ring buffer may overflow and you might lose messages.</p>
<p>Else, if auditd is running, see <b><a href="/docs/linux/man/8-auditd/">auditd</a></b>(8) and <b><a href="/docs/linux/man/5-auditd-conf/">auditd.conf</a></b>(5).</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/apparmor.d/</i></dt> 
 
<dt><i>/var/cache/apparmor/</i></dt> 
 
<dt><i>/var/log/audit/audit.log</i></dt> 
 
<dt><i>/var/log/messages</i></dt> 

</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-apparmor_parser/">apparmor_parser</a></b>(8), <b>aa_change_hat</b>(2), <b><a href="/docs/linux/man/5-apparmor-d/">apparmor.d</a></b>(5), <b>aa-autodep</b>(1), <b>clean</b>(1), <b><a href="/docs/linux/man/8-auditd/">auditd</a></b>(8), <b>aa-unconfined</b>(8), <b>aa-enforce</b>(1), <b>aa-complain</b>(1), and &lt;https://wiki.apparmor.net&gt;.</p>

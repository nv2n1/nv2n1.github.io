---
title: "laurel-audit-rules(7)"
name: "laurel-audit-rules"
section: "7"
letter: "l"
url: "/docs/linux/man/7-laurel-audit-rules/"
description: "laurel-audit-rules – Advice for writing Audit rulesets for use with laurel(8)"
---

<p>laurel-audit-rules – Advice for writing Audit rulesets for use with laurel(8)</p> <h2>SYNOPSIS</h2>
<pre><code>This page contains suggestions for Linux Audit rulesets that are useful to aid in detecting common attacker’s tactics.</code></pre><h2>Note about <a href="/docs/linux/man/8-auditctl/">auditctl</a>(8) error messages</h2>
<p>It is not possible for /auditctl(8)/ to load file watches for files or directories that are not present. Depending on the rule set, it will spam possibly lots of error messages to standard error. The specific file watches are not installed, but those error messages can be ignored otherwise.</p> <h2>File watches</h2> <h3>Authentication/authorization</h3>
<dl> 
 
<dd> <pre>-w /etc/group           -p wa -k wr_group
-w /etc/passwd          -p wa -k wr_passwd
-w /etc/shadow          -p wa -k wr_passwd
-w /etc/pam.conf        -p wa -k wr_pam
-w /etc/pam.d/          -p wa -k wr_pam
-w /etc/ssh/sshd_config -p wa -k wr_sshd
-w /etc/sudoers         -p wa -k wr_sudo
-w /etc/sudoers.d       -p wa -k wr_sudo
    </pre> </dd>
</dl> <h3>cron, at</h3>
<dl> 
 
<dd> <pre>-w /etc/crontab              -p wa -k wr_cron
-w /etc/cron.d/              -p wa -k wr_cron
-w /etc/cron.daily/          -p wa -k wr_cron
-w /etc/cron.hourly/         -p wa -k wr_cron
-w /etc/cron.monthly/        -p wa -k wr_cron
-w /etc/cron.weekly/         -p wa -k wr_cron
-w /etc/cron.yearly/         -p wa -k wr_cron
-w /etc/cron.allow           -p wa -k wr_cron
-w /etc/cron.deny            -p wa -k wr_cron
-w /var/spool/cron/crontabs/ -p wa -k wr_cron
-w /etc/at.allow             -p wa -k wr_cron
-w /etc/at.deny              -p wa -k wr_cron
-w /var/spool/cron/atjobs/   -p wa -k wr_cron
    </pre> </dd>
</dl> <h3>systemd</h3>
<p>Systemd also has cron-like timer mechanism. udev triggers have also been abused for persistence. Note that watching the files in /etc is not sufficient.</p>
<dl> 
 
<dd> <pre>-w /etc/systemd     -p wa -k wr_systemd
-w /lib/systemd     -p wa -k wr_systemd
-w /usr/lib/systemd -p wa -k wr_systemd
-w /etc/udev        -p wa -k wr_systemd
-w /lib/udev        -p wa -k wr_systemd
-w /usr/lib/udev    -p wa -k wr_systemd
    </pre> </dd>
</dl> <h3>Dynamic linkers</h3>
<dl> 
 
<dd> <pre>-w /lib/ld-linux.so.2          -p wa -k wr_ldso
-w /lib64/ld-linux-x86-64.so.2 -p wa -k wr_ldso
-w /lib/ld-musl-x86_64.so.1    -p wa -k wr_ldso
-w /lib/ld-musl-i386.so.1      -p wa -k wr_ldso
-w /etc/ld.so.conf             -p wa -k wr_ldso
-w /etc/ld.so.conf.d           -p wa -k wr_ldso
-w /etc/ld.so.preload          -p wa -k wr_ldso
    </pre> </dd>
</dl> <h3>Mandatory access control (SELinux, AppArmor) manipulation</h3>
<dl> 
 
<dd> <pre>-w /etc/selinux         -p wa -k wr_selinux
-w /usr/share/selinux   -p wa -k wr_selinux
-w /usr/libexec/selinux -p wa -k wr_selinux
-w /etc/apparmor.d              -p wa -k wr_apparmor
-w /usr/lib/apparmor            -p wa -k wr_apparmor
-w /usr/share/apparmor          -p wa -k wr_apparmor
-w /usr/share/apparmor-features -p wa -k wr_apparmor
    </pre> </dd>
</dl> <h3>Kernel modules</h3>
<dl> 
 
<dd> <pre>-w /etc/modprobe.conf -p wa -k wr_modules
-w /etc/modprobe.d/   -p wa -k wr_modules
-w /lib/modules/      -p wa -k wr_modules
    </pre> </dd>
</dl> <h3>Auditd + Laurel</h3>
<dl> 
 
<dd> <pre>-w /etc/audit/        -p wa -k wr_audit_config
-w /etc/libaudit.conf -p wa -k wr_audit_config
-w /etc/audisp/       -p wa -k wr_audit_config
-w /etc/laurel/       -p wa -k wr_laurel_config
    </pre> </dd>
</dl> <h2>Log specific program executions</h2> <h3>Possible tampering with auditd, laurel</h3>
<dl> 
 
<dd> <pre>-w /sbin/auditctl   -p x -k wr_audit_tools
-w /sbin/auditd     -p x -k wr_audit_tools
-w /usr/sbin/laurel -p x -k wr_audit_tools
    </pre> </dd>
</dl> <h2>Log specific “harmless” programs executions</h2>
<p>Adding context to system service activities is useful because together with Laurel’s process labels (label-process.label-keys, label-process.propagate-labels), it enables more accurate detection rules that can help recognize benign system management activity.</p>
<dl> 
 
<dd> <pre>-w /usr/sbin/sshd -p x -k sshd
-w /usr/bin/yum                -p x -k pkg_mgmt
-w /usr/bin/rpm                -p x -k pkg_mgmt
-w /usr/bin/dnf                -p x -k pkg_mgmt
-w /usr/bin/dpkg               -p x -k pkg_mgmt
-w /usr/bin/apt                -p x -k pkg_mgmt
-w /usr/bin/apt-get            -p x -k pkg_mgmt
-w /usr/bin/apt-key            -p x -k pkg_mgmt
-w /usr/bin/apt-add-repository -p x -k pkg_mgmt
-w /usr/bin/aptitude           -p x -k pkg_mgmt
-w /usr/bin/aptitude-curses    -p x -k pkg_mgmt
-w /usr/bin/wajig              -p x -k pkg_mgmt
-w /usr/bin/snap               -p x -k pkg_mgmt
-w /usr/sbin/yast2             -p x -k pkg_mgmt
-w /usr/bin/zypper             -p x -k pkg_mgmt
-w /usr/bin/containerd        -p x -k container
-w /usr/bin/podman            -p x -k container
-w /usr/bin/runc              -p x -k container
-w /usr/bin/dockerd           -p x -k container
-w /usr/bin/docker            -p x -k container
-w /usr/bin/docker-containerd -p x -k container
-w /usr/bin/docker-runc       -p x -k container
-w /usr/sbin/cron -p x -k sched_task
-w /usr/sbin/atd  -p x -k sched_task
-w /usr/sbin/httpd              -p x -k apache-httpd
-w /usr/local/apache2/bin/httpd -p x -k apache-httpd
-w /usr/sbin/nginx                         -p x -k nginx
-w /usr/local/nginx/sbin/nginx             -p x -k nginx
-w /usr/local/openresty/nginx/sbin/nginx   -p x -k nginx
    </pre> </dd>
</dl> <h2>Syscalls</h2> <h3>Log all fork and exec calls for reliable process tracking</h3>
<p>For reliable process tracking that is required for assigning and propagating process labels, it is useful to have the Linux Audit subsystem produce events for all fork/exec style syscalls.</p>
<dl> 
 
<dd> <pre>## Ignore clone( flags=CLONE_VM|... ), log other process-creating calls
-a never,exit  -F arch=b32 -S clone -F a2&amp;0x100
-a never,exit  -F arch=b64 -S clone -F a2&amp;0x100
-a always,exit -F arch=b32 -S fork,vfork,clone,clone3 -k fork
-a always,exit -F arch=b64 -S fork,vfork,clone,clone3 -k fork
-a always,exit -F arch=b32 -S execve,execveat
-a always,exit -F arch=b64 -S execve,execveat
    </pre> </dd>
</dl>
<p>It is only important that Laurel gets to observe these events. To reduce log volume, Laurel’s filtering settings should be used, e.g.:</p>
<dl> 
 
<dd> <pre><b>[filter]</b>
filter-keys = [&quot;fork&quot;]
filter-action = drop
keep-first-per-process = <b>true</b>
    </pre> </dd>
</dl> <h3>Log usage of ptrace</h3>
<p>We are interested in ptrace usage, but not in every transaction (PEEK, POKE, CONT)</p>
<dl> 
 
<dd> <pre>-a never,exit -F arch=b32 -S ptrace -F a0&gt;=1 -F a0&lt;=7
-a never,exit -F arch=b64 -S ptrace -F a0&gt;=1 -F a0&lt;=7
-a always,exit -F arch=b32 -S ptrace
-a always,exit -F arch=b64 -S ptrace
    </pre> </dd>
</dl> <h3>Log BPF usage</h3>
<p>Usage of BPF should be restricted to few processes; log everything except data transfer operations because they would put too much load on the system.</p>
<dl> 
 
<dd> <pre>-a never,exit -F arch=b32 -S bpf -F a0&gt;=1 -F a0&lt;=4
-a never,exit -F arch=b64 -S bpf -F a0&gt;=1 -F a0&lt;=4
-a never,exit -F arch=b32 -S bpf -F a0&gt;=0xb -F a0&lt;=0xf
-a never,exit -F arch=b64 -S bpf -F a0&gt;=0xb -F a0&lt;=0xf
-a never,exit -F arch=b32 -S bpf -F a0=0x13
-a never,exit -F arch=b64 -S bpf -F a0=0x13
-a always,exit -F arch=b32 -S bpf -F success=1
-a always,exit -F arch=b64 -S bpf -F success=1
    </pre> </dd>
</dl> <h3>Log kernel module loading, unloading</h3>
<dl> 
 
<dd> <pre>-a always,exit -F arch=b32 -S init_module,finit_module,delete_module -k module
-a always,exit -F arch=b64 -S init_module,finit_module,delete_module -k module
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-audit-rules/">audit.rules</a>(7), laurel(8)</p> <h2>AUTHOR</h2>
<dl> 
<dt>•</dt> 
<dd>Hilko Bengen &lt;<a href="mailto:bengen@hilluzination.de">bengen@hilluzination.de</a>&gt;</dd>
</dl>

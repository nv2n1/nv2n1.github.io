---

title: "setpriv(1)"
name: "setpriv"
section: "1"
letter: "s"
url: "/docs/linux/man/1-setpriv/"
description: "setpriv – run a program with different Linux privilege settings"
---

<p>setpriv – run a program with different Linux privilege settings</p> <h2>SYNOPSIS</h2>
<pre><code>setpriv [options] program [arguments]</code></pre><h2>DESCRIPTION</h2>
<p>Sets or queries various Linux privilege settings that are inherited across <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</p>
<p>In comparison to <b><a href="/docs/linux/man/1-su/">su</a></b>(1) and <b><a href="/docs/linux/man/1-runuser/">runuser</a></b>(1), <b>setpriv</b> neither uses PAM, nor does it prompt for a password. It is a simple, non-set-user-ID wrapper around <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), and can be used to drop privileges in the same way as <b>setuidgid</b>(8) from <b>daemontools</b>, <b>chpst</b>(8) from <b>runit</b>, or similar tools shipped by other service managers.</p> <h2>OPTIONS</h2>
<p><b>--clear-groups</b></p>
<p>Clear supplementary groups.</p>
<p><b>-d</b>, <b>--dump</b></p>
<p>Dump the current privilege state. This option can be specified more than once to show extra, mostly useless, information. Incompatible with all other options.</p>
<p><b>--groups</b> <i>group</i>...</p>
<p>Set supplementary groups. The argument is a comma-separated list of GIDs or names.</p>
<p><b>--inh-caps</b> (<b>+</b>|<b>-</b>)<i>cap</i>..., <b>--ambient-caps</b> (<b>+</b>|<b>-</b>)<i>cap</i>..., <b>--bounding-set</b> (<b>+</b>|<b>-</b>)<i>cap</i>...</p>
<p>Set the inheritable capabilities, ambient capabilities or the capability bounding set. See <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7). The argument is a comma-separated list of <b>+</b><i>cap</i> and <b>-</b><i>cap</i> entries, which add or remove an entry respectively. <i>cap</i> can either be a human-readable name as seen in <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7) without the <i>cap_</i> prefix or of the format <b>cap_N</b>, where <i>N</i> is the internal capability index used by Linux. <b>+all</b> and <b>-all</b> can be used to add or remove all caps.</p><p>The set of capabilities starts out as the current inheritable set for <b>--inh-caps</b>, the current ambient set for <b>--ambient-caps</b> and the current bounding set for <b>--bounding-set</b>.</p>
<p>Note the following restrictions (detailed in <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)) regarding modifications to these capability sets:</p>

<p>•A capability can be added to the inheritable set only if it is currently present in the bounding set.</p>

<p>•A capability can be added to the ambient set only if it is currently present in both the permitted and inheritable sets.</p>

<p>•Notwithstanding the syntax offered by <b>setpriv</b>, the kernel does not permit capabilities to be added to the bounding set.</p>
<p>If you drop a capability from the bounding set without also dropping it from the inheritable set, you are likely to become confused. Do not do that.</p> <p><b>--keep-groups</b></p>
<p>Preserve supplementary groups. Only useful in conjunction with <b>--rgid</b>, <b>--egid</b>, or <b>--regid</b>.</p>
<p><b>--init-groups</b></p>
<p>Initialize supplementary groups using initgroups3. Only useful in conjunction with <b>--ruid</b> or <b>--reuid</b>.</p>
<p><b>--list-caps</b></p>
<p>List all known capabilities. This option must be specified alone.</p>
<p><b>--nnp</b>, <b>--no-new-privs</b></p>
<p>Set the <i>no_new_privs</i> bit. With this bit set, <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) will not grant new privileges. For example, the set-user-ID and set-group-ID bits as well as file capabilities will be disabled. (Executing binaries with these bits set will still work, but they will not gain privileges. Certain LSMs, especially AppArmor, may result in failures to execute certain programs.) This bit is inherited by child processes and cannot be unset. See <b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2) and <i>Documentation/prctl/no_new_privs.txt</i> in the Linux kernel source.</p><p>The <i>no_new_privs</i> bit is supported since Linux 3.5.</p> <p><b>--rgid</b> <i>gid</i>, <b>--egid</b> <i>gid</i>, <b>--regid</b> <i>gid</i></p>
<p>Set the real, effective, or both GIDs. The <i>gid</i> argument can be given as a textual group name.</p><p>For safety, you must specify one of <b>--clear-groups</b>, <b>--groups</b>, <b>--keep-groups</b>, or <b>--init-groups</b> if you set any primary <i>gid</i>.</p> <p><b>--ruid</b> <i>uid</i>, <b>--euid</b> <i>uid</i>, <b>--reuid</b> <i>uid</i></p>
<p>Set the real, effective, or both UIDs. The <i>uid</i> argument can be given as a textual login name.</p><p>Setting a <i>uid</i> or <i>gid</i> does not change capabilities, although the exec call at the end might change capabilities. This means that, if you are root, you probably want to do something like:</p>
<p><b>setpriv --reuid=1000 --regid=1000 --inh-caps=-all</b></p> <p><b>--securebits</b> (<b>+</b>|<b>-</b>)<i>securebit</i>...</p>
<p>Set or clear securebits. The argument is a comma-separated list. The valid securebits are <i>noroot</i>, <i>noroot_locked</i>, <i>no_setuid_fixup</i>, <i>no_setuid_fixup_locked</i>, and <i>keep_caps_locked</i>. <i>keep_caps</i> is cleared by <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) and is therefore not allowed.</p>
<p><b>--pdeathsig keep</b>|<b>clear</b>|<b>&lt;signal&gt;</b></p>
<p>Keep, clear or set the parent death signal. Some LSMs, most notably SELinux and AppArmor, clear the signal when the process' credentials change. Using <b>--pdeathsig keep</b> will restore the parent death signal after changing credentials to remedy that situation.</p>
<p><b>--ptracer</b> <i>pid</i>|<b>any</b>|<b>none</b></p>
<p>When Yama’s restricted ptrace mode is in effect (that is, when <i>/proc/sys/kernel/yama/ptrace_scope</i> is set to 1), allow being traced via <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2) by the process with the specified PID, or any process, or no process. See <b><a href="/docs/linux/man/2-pr_set_ptracer/">PR_SET_PTRACER</a></b>(2const). (Note that this is not inherited by child processes, though it is preserved across <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).) This option has no effect when Yama is not enabled or is in a mode other than restricted ptrace.</p>
<p><b>--selinux-label</b> <i>label</i></p>
<p>Request a particular SELinux transition (using a transition on exec, not dyntrans). This will fail and cause <b>setpriv</b> to abort if SELinux is not in use, and the transition may be ignored or cause <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) to fail at SELinux’s whim. (In particular, this is unlikely to work in conjunction with <i>no_new_privs</i>.) This is similar to <b><a href="/docs/linux/man/1-runcon/">runcon</a></b>(1).</p>
<p><b>--apparmor-profile</b> <i>profile</i></p>
<p>Request a particular AppArmor profile (using a transition on exec). This will fail and cause <b>setpriv</b> to abort if AppArmor is not in use, and the transition may be ignored or cause <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) to fail at AppArmor’s whim.</p>
<p><b>--landlock-access</b> <i>access</i></p>
<p>Enable landlock restrictions for a specific set of system accesses. To allow specific subgroups of accesses use <b>--landlock-rule</b>.</p><p>Block all filesystem access:</p>
<p><b>setpriv --landlock-access fs</b></p>
<p>Block all file deletions and directory creations:</p>
<p><b>setpriv --landlock-access fs:remove-file,make-dir</b></p>
<p>For a complete set of supported access categories use <b>setpriv --help</b>.</p>
<p>The generic placeholder &quot;fs&quot; is subject to change and may be extended in future versions to support new access types.</p> <p><b>--landlock-rule</b> <i>rule</i></p>
<p>Allow one specific access from the categories blocked by <b>--landlock-access</b>.</p><p>The syntax is as follows:</p>
<p><b>--landlock-rule $ruletype:$access:$rulearg</b></p>
<p>For example grant file read access to everything under <b>/boot</b>:</p>
<p><b>--landlock-rule path-beneath:read-file:/boot</b></p> <p><b>--seccomp-filter</b> <i>file</i></p>
<p>Load raw BPF seccomp filter code from a file.</p><p>Filters can for example be created with <b>enosys</b>.</p> <p><b>--reset-env</b></p> 
<p>•clears all the environment variables except <b>TERM</b> environment variable</p>

<p>•initializes the environment variables <b>HOME</b>, <b>SHELL</b>, <b>USER</b>, <b>LOGNAME</b> according to the user’s passwd entry</p>

<p>•the environment variable <b>SHELL</b> defaults to <b>/bin/sh</b> if none is given in the user’s passwd entry.</p>

<p>•resets <b>PATH</b> environment variable according to setting in <i>/etc/login.defs</i> (<b>ENV_PATH</b>, <b>ENV_SUPATH</b> or <b>ENV_ROOTPATH</b> variables), or defaults to <i>/usr/local/bin:/bin:/usr/bin</i> for a regular user and to <i>/usr/local/sbin:/usr/local/bin:/sbin:/bin:/usr/sbin:/usr/bin</i> for root.</p><p>The environment variable <b>PATH</b> may be different on systems where <i>/bin</i> and <i>/sbin</i> are merged into <i>/usr</i>.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>NOTES</h2>
<p>If applying any specified option fails, <i>program</i> will not be run and <b>setpriv</b> will return with exit status 127.</p>
<p>Be careful with this tool — it may have unexpected security consequences. For example, setting <i>no_new_privs</i> and then execing a program that is SELinux-confined (as this tool would do) may prevent the SELinux restrictions from taking effect.</p> <h2>EXAMPLES</h2>
<p>Note that <b>setpriv</b> is not a 1:1 replacement for <b><a href="/docs/linux/man/1-su/">su</a></b>(1), <b><a href="/docs/linux/man/1-runuser/">runuser</a></b>(1), or <b><a href="/docs/linux/man/8-sudo/">sudo</a></b>(8). Unlike those tools, <b>setpriv</b> does not use PAM, does not prompt for a password, and does not perform session or accounting setup. The examples below provide a starting point for common privilege-dropping scenarios.</p>
<p>If you want to switch UIDs/GIDs similarly to <b><a href="/docs/linux/man/1-runuser/">runuser</a></b>(1) (without <b>--login</b>), try:</p>
<p><b>setpriv --reuid=1000 --regid=1000 --inh-caps=-all --init-groups</b></p>
<p>To also reset the environment (as <b><a href="/docs/linux/man/8-sudo/">sudo</a></b>(8) does by default), add <b>--reset-env</b>:</p>
<p><b>setpriv --reuid=1000 --regid=1000 --inh-caps=-all --init-groups --reset-env</b></p>
<p>For a more restrictive setup that also limits the bounding set and prevents gaining new privileges (more restrictive than <b>runuser</b> or <b>sudo</b>):</p>
<p><b>setpriv --reuid=1000 --regid=1000 --init-groups --inh-caps=-all --bounding-set=-all --no-new-privs --reset-env</b></p>
<p>If you want to mimic daemontools' <b>setuid</b>(8), try:</p>
<p><b>setpriv --reuid=1000 --regid=1000 --clear-groups</b></p> <h2>AUTHORS</h2>
<p><i>Andy Lutomirski</i> &lt;luto@amacapital.net&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-runuser/">runuser</a></b>(1), <b><a href="/docs/linux/man/1-su/">su</a></b>(1), <b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b>landlock</b>(7)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>setpriv</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>

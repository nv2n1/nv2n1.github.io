---

title: "newrole(1)"
name: "newrole"
section: "1"
letter: "n"
url: "/docs/linux/man/1-newrole/"
description: "newrole – run a shell with a new SELinux role"
---

<p>newrole – run a shell with a new SELinux role</p> <h2>SYNOPSIS</h2>
<pre><code>newrole [-r|--role] ROLE [-t|--type] TYPE [-l|--level] [-p|--preserve-environment] LEVEL [-- [ARGS]...]</code></pre><h2>DESCRIPTION</h2>
<p>Run a new shell in a new context. The new context is derived from the old context in which <b>newrole</b> is originally executed. If the <b>-r</b> or <b>--role</b> option is specified, then the new context will have the role specified by <i>ROLE</i>. If the <b>-t</b> or <b>--type</b> option is specified, then the new context will have the type (domain) specified by <i>TYPE</i>. If a role is specified, but no type is specified, the default type is derived from the specified role. If the <b>-l</b> or <b>--level</b> option is specified, then the new context will have the sensitivity level specified by <i>LEVEL</i>. If <i>LEVEL</i> is a range, the new context will have the sensitivity level and clearance specified by that range. If the <b>-p</b> or <b>--preserve-environment</b> option is specified, the shell with the new SELinux context will preserve environment variables, otherwise a new minimal environment is created.</p>
<p>Additional arguments <i>ARGS</i> may be provided after a -- option, in which case they are supplied to the new shell. In particular, an argument of -- -c will cause the next argument to be treated as a command by most command interpreters.</p>
<p>If a command argument is specified to newrole and the command name is found in /etc/selinux/newrole_pam.conf, then the pam service name listed in that file for the command will be used rather than the normal newrole pam configuration. This allows for per-command pam configuration when invoked via newrole, e.g. to skip the interactive re-authentication phase.</p>
<p>The new shell will be the shell specified in the user's entry in the <i>/etc/passwd</i> file.</p>
<p>The <b>-V</b> or <b>--version</b> shows the current version of newrole</p> <h2>EXAMPLE</h2>
<p>Changing role: <br/> # id -Z <br/> staff_u:staff_r:staff_t:SystemLow-SystemHigh <br/> # newrole -r sysadm_r <br/> # id -Z <br/> staff_u:sysadm_r:sysadm_t:SystemLow-SystemHigh</p>
<p>Changing sensitivity only: <br/> # id -Z <br/> staff_u:sysadm_r:sysadm_t:Unclassified-SystemHigh <br/> # newrole -l Secret <br/> # id -Z <br/> staff_u:sysadm_r:sysadm_t:Secret-SystemHigh</p>

<p>Changing sensitivity and clearance: <br/> # id -Z <br/> staff_u:sysadm_r:sysadm_t:Unclassified-SystemHigh <br/> # newrole -l Secret-Secret <br/> # id -Z <br/> staff_u:sysadm_r:sysadm_t:Secret</p>

<p>Running a program in a given role or level: <br/> # newrole -r sysadm_r -- -c &quot;/path/to/app arg1 arg2...&quot; <br/> # newrole -l Secret -- -c &quot;/path/to/app arg1 arg2...&quot;</p>
 <h2>FILES</h2>
<p>/etc/passwd - user account information <br/> /etc/shadow - encrypted passwords and age information <br/> /etc/selinux/&lt;policy&gt;/contexts/default_type - default types for roles <br/> /etc/selinux/&lt;policy&gt;/contexts/securetty_types - securetty types for level changes <br/> /etc/selinux/newrole_pam.conf - optional mapping of commands to separate pam service names</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-runcon/">runcon</a></b>(1)</p> <h2>AUTHORS</h2>
<pre>Anthony Colatrella
Tim Fraser
Steve Grubb &lt;sgrubb@redhat.com&gt;
Darrel Goeddel &lt;DGoeddel@trustedcs.com&gt;
Michael Thompson &lt;mcthomps@us.ibm.com&gt;
Dan Walsh &lt;dwalsh@redhat.com&gt;</pre>

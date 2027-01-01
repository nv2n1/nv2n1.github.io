---

title: "pkexec(1)"
name: "pkexec"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pkexec/"
description: "pkexec – Execute a command as another user"
---

<p>pkexec – Execute a command as another user</p> <h2>SYNOPSIS</h2>
<p>pkexec [--version] [--disable-internal-agent] [--help]</p><p>pkexec [--keep-cwd] [--user username] PROGRAM [ARGUMENTS...]</p><h2>DESCRIPTION</h2>
<p><b>pkexec</b> allows an authorized user to execute <i>PROGRAM</i> as another user. If <i>PROGRAM</i> is not specified, the default shell will be run. If <i>username</i> is not specified, then the program will be executed as the administrative super user, <i>root</i>.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, the return value is the return value of <i>PROGRAM</i>. If the calling process is not authorized or an authorization could not be obtained through authentication or an error occurred, <b>pkexec</b> exits with a return value of 127. If the authorization could not be obtained because the user dismissed the authentication dialog, <b>pkexec</b> exits with a return value of 126.</p> <h2>AUTHENTICATION AGENT</h2>
<p><b>pkexec</b>, like any other polkit application, will use the authentication agent registered for the calling process or session. However, if no authentication agent is available, then <b>pkexec</b> will register its own textual authentication agent. This behavior can be turned off by passing the <b>--disable-internal-agent</b> option.</p> <h2>SECURITY NOTES</h2>
<p>Executing a program as another user is a privileged operation. By default the action to check for (see the section called “ACTION AND AUTHORIZATIONS”) requires administrator authentication. In addition, the authentication dialog presented to the user will display the full path to the program to be executed so the user is aware of what will happen.</p>
<p>The environment that <i>PROGRAM</i> will run it, will be set to a minimal known and safe environment in order to avoid injecting code through LD_LIBRARY_PATH or similar mechanisms. In addition the PKEXEC_UID environment variable is set to the user id of the process invoking <b>pkexec</b>. As a result, <b>pkexec</b> will not by default allow you to run X11 applications as another user since the $DISPLAY and $XAUTHORITY environment variables are not set. These two variables will be retained if the <i>org.freedesktop.policykit.exec.allow_gui</i> annotation on an action is set to a nonempty value; this is discouraged, though, and should only be used for legacy programs.</p>
<p><b>pkexec</b> will run <i>PROGRAM</i> in <i>username</i>'s home directory, unless <b>--keep-cwd</b> is used to override this behavior</p>
<p>Note that <b>pkexec</b> does no validation of the <i>ARGUMENTS</i> passed to <i>PROGRAM</i>. In the normal case (where administrator authentication is required every time <b>pkexec</b> is used), this is not a problem since if the user is an administrator he might as well just run <b>pkexec bash</b> to get root.</p>
<p>However, if an action is used for which the user can retain authorization (or if the user is implicitly authorized) this could be a security hole. Therefore, as a rule of thumb, programs for which the default required authorization is changed, should <b>never</b> implicitly trust user input (e.g. like any other well-written <i>suid</i> program).</p> <h2>ACTION AND AUTHORIZATIONS</h2>
<p>By default, the <i>org.freedesktop.policykit.exec</i> action is used. To use another action, use the <i>org.freedesktop.policykit.exec.path</i> annotation on an action with the value set to the full path of the program. In addition to specifying the program, the authentication message, description, icon and defaults can be specified. If the <i>org.freedesktop.policykit.exec.argv1</i> annotation is present, the action will only be picked if the first argument to the program matches the value of the annotation.</p>
<p>Note that authentication messages may reference variables (see the section called “VARIABLES”), for example $(user) will be expanded to the value of the user variable.</p> <h2>WRAPPER USAGE</h2>
<p>To avoid modifying existing software to prefix their command-line invocations with <b>pkexec</b>, it's possible to use <b>pkexec</b> in a <b>she-bang wrapper</b>[1] like this:</p>
 <pre>#!/usr/bin/pkexec /usr/bin/python
import os
import sys
print &quot;Hello, I'm running as uid %d&quot;%(os.getuid())
for n in range(len(sys.argv)):
    print &quot;arg[%d]=`%s'&quot;%(n, sys.argv[n])</pre> <p>If this script is installed into /usr/bin/my-pk-test, then the following annotations</p>
 <pre>  [...]
  &lt;annotate key=&quot;org.freedesktop.policykit.exec.path&quot;&gt;/usr/bin/python&lt;/annotate&gt;
  &lt;annotate key=&quot;org.freedesktop.policykit.exec.argv1&quot;&gt;/usr/bin/my-pk-test&lt;/annotate&gt;
  [...]</pre> <p>can be used to select the appropriate polkit action. Be careful to get the latter annotation right, otherwise it will match any <b>pkexec</b> invocation of /usr/bin/python scripts.</p> <h2>VARIABLES</h2>
<p>The following variables are set by <b>pkexec</b>. They can be used in authorization rules and messages shown in authentication dialogs:</p>
<p><i>program</i></p>
<p>Fully qualified path to the program to be executed. Example: “/bin/cat”</p>
<p><i>command_line</i></p>
<p>The requested command-line (do not use this for any security checks, it is not secure). Example: “cat /srv/xyz/foobar”</p>
<p><i>user</i></p>
<p>The user name of the user to execute the program as. Example: “davidz”</p>
<p><i>user.gecos</i></p>
<p>The full name of the user to execute the program as. Example: “David Zeuthen”</p>
<p><i>user.display</i></p>
<p>A representation of the user to execute the program as that is suitable for display in an authentication dialog. Is typically set to a combination of the user name and the full name. Example: “David Zeuthen (davidz)”</p> <h2>AUTHOR</h2>
<p>Written by David Zeuthen &lt;davidz@redhat.com&gt; with a lot of help from many others.</p> <h2>BUGS</h2>
<p>Please send bug reports to either the distribution or the polkit-devel mailing list, see <b>https://github.com/polkit-org/polkit#bugs-and-development</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-polkit/">polkit</a></b>(8), <b><a href="/docs/linux/man/8-polkitd/">polkitd</a></b>(8), <b><a href="/docs/linux/man/1-pkaction/">pkaction</a></b>(1), <b><a href="/docs/linux/man/1-pkcheck/">pkcheck</a></b>(1), <b><a href="/docs/linux/man/1-pkttyagent/">pkttyagent</a></b>(1)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>she-bang wrapper</dd>
</dl>
<p>http://en.wikipedia.org/wiki/Shebang_(Unix)</p>

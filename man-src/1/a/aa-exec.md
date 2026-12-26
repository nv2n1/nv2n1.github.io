---

title: "aa-exec(1)"
name: "aa-exec"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aa-exec/"
description: "aa-exec – confine a program with the specified AppArmor profile"
---

<p>aa-exec – confine a program with the specified AppArmor profile</p> <h2>SYNOPSIS</h2>
<pre><code>aa-exec [options] [--] [&lt;command&gt; ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>aa-exec</b> is used to launch a program confined by the specified profile and or namespace. If both a profile and namespace are specified command will be confined by profile in the new policy namespace. If only a namespace is specified, the profile name of the current confinement will be used. If neither a profile or namespace is specified command will be run using standard profile attachment (ie. as if run without the aa-exec command).</p>
<p>If the arguments are to be pasted to the <i>&lt;command&gt;</i> being invoked by aa-exec then -- should be used to separate aa-exec arguments from the command. <br/> aa-exec -p profile1 -- ls -l</p> <h2>OPTIONS <b>aa-exec</b> accepts the following arguments:</h2>
<dl> 
<dt>-p PROFILE, --profile=PROFILE</dt> 
<dd>confine <i>&lt;command&gt;</i> with PROFILE. If the PROFILE is not specified use the current profile name (likely unconfined).</dd> 
<dt>-n NAMESPACE, --namespace=NAMESPACE</dt> 
<dd>use profiles in NAMESPACE. This will result in confinement transitioning to using the new profile namespace.</dd> 
<dt>-i, --immediate</dt> 
<dd>transition to PROFILE before doing executing <i>&lt;command&gt;</i>. This subjects the running of <i>&lt;command&gt;</i> to the exec transition rules of the current profile.</dd> 
<dt>-v, --verbose</dt> 
<dd>show commands being performed</dd> 
<dt>-d, --debug</dt> 
<dd>show commands and error codes</dd> 
<dt>--</dt> 
<dd>Signal the end of options and disables further option processing. Any arguments after the -- are treated as arguments of the command. This is useful when passing arguments to the <i>&lt;command&gt;</i> being invoked by aa-exec.</dd>
</dl> <h2>RESTRICTIONS</h2>
<p>aa-exec uses <b><i>aa_change_profile</i></b><i>(3)</i> to change application confinement. The use of <i></i><b><i>aa_change_profile</i></b><i>(3)</i> may be restricted by policy in ways that will cause failure or results different than expected.</p>
<p>Even when using <i>aa-exec</i> from unconfined restrictions in policy can causes failure or the confinement entered to be different than requested</p>
<p>See the unpriviled unconfined restriction documentation for more detail. https://gitlab.com/apparmor/apparmor/-/wikis/unprivileged_unconfined_restriction</p> <h2>STACKING</h2>
<p>aa-exec can be used to setup a stack of profiles as confinement. When an application is confined by a stack, all profiles in the stack are checked as if they were the profile confining the application. The resulting mediation is the intersection of what is allowed by each profile in the stack.</p>
<p>The profiles in a stack are treated independently. Each profile can have its own flags and profile transitions. During an exec each profile gets to specify its transition and the results brought together to form a new canonicalized stack.</p>
<p>The profile separator indicating a stack is the character sequence <i>//&amp;</i>. Thus a stack can be expressed using</p>

<pre>  $ aa-exec -p &quot;unconfined//&amp;firefox&quot; -- bash
  $ ps -Z
  LABEL                               PID TTY          TIME CMD
  unconfined                        30714 pts/12   00:00:00 bash
  firefox//&amp;unconfined (unconfined) 31160 pts/12   00:00:00 bash
  firefox//&amp;unconfined (unconfined) 31171 pts/12   00:00:00 ps
</pre> <h2>NAMESPACES</h2>
<p>aa-exec can be used to enter confinement in another policy namespace if the policy namespaces exists, is visible, and the profile exists in the namespace. Note applications launched within the namespace will not be able to exit the namespace, and may be restricted by additional confinement around namespacing. Files and resources visible to the parent that launches the application may not be visible in the policy namespace resulting in access denials.</p>
<p>To enter a policy namespace the profile is prefixed with the namespace's name, using a <i>:</i> prefix and suffix.</p>
<p>Eg.</p>

<pre>  $ aa-exec -p :ex1:unconfined -- bash
  $ ps -Z
  LABEL                               PID TTY          TIME CMD
  -                                 30714 pts/12   00:00:00 bash
  unconfined                        34372 pts/12   00:00:00 bash
  unconfined                        34379 pts/12   00:00:00 ps
</pre>
<p>Confinement of processes outside of the namespace may not be visible in which case the confinement will be represented with a -. If policy is stacked only part of the confinement might be visible. However confinement is usually fully visible from the parent policy namespace.</p>
<p>Eg. the confinement of the child can be queried in the parent to see</p>

<pre>  $ ps -Z 34372
  LABEL                               PID TTY      STAT   TIME COMMAND
  :ex1:unconfined                   34372 pts/12   S+     0:00 bash
</pre>
<p>And in the case of stacking with namespaces</p>

<pre>  $ aa-exec -p &quot;unconfined//&amp;:ex1:unconfined&quot; -- bash
  $ ps -Z
  LABEL                               PID TTY          TIME CMD
  -                                 30714 pts/12   00:00:00 bash
  unconfined                        36298 pts/12   00:00:00 bash
  unconfined                        36305 pts/12   00:00:00 ps
</pre>
<p>while from the parent namespace the full confinement can be seen</p>

<pre>  $ ps -Z 36298
  LABEL                               PID TTY      STAT   TIME COMMAND
  unconfined//&amp;:ex1:unconfined      36298 pts/12   S+     0:00 bash
</pre> <h2>BUGS</h2>
<p>If you find any bugs, please report them at &lt;https://gitlab.com/apparmor/apparmor/-/issues&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-apparmor/">apparmor</a></b>(7), <b><a href="/docs/linux/man/5-apparmor-d/">apparmor.d</a></b>(5), <b>aa_change_profile</b>(3), <b>aa_change_onexec</b>(3) and &lt;https://wiki.apparmor.net&gt;.</p>

---
title: "cloginrc(5)"
name: "cloginrc"
section: "5"
letter: "c"
url: "/docs/linux/man/5-cloginrc/"
description: ".cloginrc – clogin configuration file"
---

<p> .cloginrc – clogin configuration file</p> <h2>DESCRIPTION</h2>
<p><b>.cloginrc</b> contains configuration information for <b><a href="/docs/linux/man/1-alogin/">alogin</a></b>(1), <b><a href="/docs/linux/man/1-blogin/">blogin</a></b>(1), <b><a href="/docs/linux/man/1-clogin/">clogin</a></b>(1), <b>csblogin</b>(1), <b><a href="/docs/linux/man/1-elogin/">elogin</a></b>(1), <b><a href="/docs/linux/man/1-flogin/">flogin</a></b>(1), <b><a href="/docs/linux/man/1-fnlogin/">fnlogin</a></b>(1), <b><a href="/docs/linux/man/1-hlogin/">hlogin</a></b>(1), <b><a href="/docs/linux/man/1-htlogin/">htlogin</a></b>(1), <b><a href="/docs/linux/man/1-jlogin/">jlogin</a></b>(1), <b><a href="/docs/linux/man/1-nlogin/">nlogin</a></b>(1), <b><a href="/docs/linux/man/1-nslogin/">nslogin</a></b>(1), <b><a href="/docs/linux/man/1-rivlogin/">rivlogin</a></b>(1), and <b><a href="/docs/linux/man/1-wlogin/">wlogin</a></b>(1), such as usernames, passwords, ssh encryption type, etc., and is read at run-time.</p>
<p>Each line contains either white-space (blank line), a comment which begins with the comment character '#' and may be preceded by white-space, or one of the directives listed below.</p>
<p>Each line containing a directive is of the form:</p>

<pre>add &lt;directive&gt; &lt;hostname glob&gt; {&lt;value&gt;} [{&lt;value&gt;} ...]

or

include {&lt;file&gt;}</pre><p>Note: the braces ({}) surrounding the values is significant when the values include TCL meta-characters. Best common practice is to always enclose the values in braces. If a value includes a (left or right) brace, space character, ampersand or blackslash, those characters must be backslash-escaped, as in:</p>

<pre>add user &lt;hostname glob&gt; {foo\}bar}
add user &lt;hostname glob&gt; {foo\ bar}</pre><p>Other special characters may be escaped without error, if desired.</p>
<p>As <b>.cloginrc</b> is searched for a directive matching a hostname, it is always the first matching instance of a directive, one whose hostname glob expression matches the hostname, which is used. For example; looking up the &quot;password&quot; directive for hostname foo in a <b>.cloginrc</b> file containing</p>

<pre>add password *   {bar} {table}
add password foo {bar} {table}</pre><p>would return the first line, even though the second is an exact match.</p>
<p><b>.cloginrc</b> is expected to exist in the user's home directory and must not be readable, writable, or executable by &quot;others&quot;. <b>.cloginrc</b> should be mode 0600, or 0640 if it is to be shared with other users who are members of the same unix group. See <b><a href="/docs/linux/man/1-chgrp/">chgrp</a></b>(1) and <b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1) for more information on ownership and file modes.</p> <h2>DIRECTIVES</h2>
<p>The accepted directives are (alphabetically):</p>
<dl> 
<dt><b>add autoenable &lt;router name glob&gt; {[01]}</b></dt> 
<dd>When using locally defined usernames or AAA, it is possible to have a login which is automatically enabled. This is, that user has enable privileges without the need to execute the enable command. The router's prompt is different for enabled mode, ending with a # rather than a &gt;. <p>Example: add autoenable * {1}</p> <p>Default: 0</p> <p>zero, meaning that the user is not automatically enabled and <i>clogin</i> should execute the enable command to gain enable privileges, unless negated by the noenable directive or -noenable command-line option.</p> <p>Also see the <b>noenable</b> directive.</p> </dd> 
<dt><b>add cyphertype &lt;router name glob&gt; {&lt;ssh encryption type&gt;}</b></dt> 
<dd>cyphertype defines which encryption algorithm is used with ssh version 1. A device may not support the type ssh uses by default. See <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1)'s -c option for details. <p>Default: empty</p> </dd> 
<dt><b>add enableprompt &lt;router name glob&gt; {&quot;&lt;enable prompt&gt;&quot;}</b></dt> 
<dd>When using AAA with a Cisco router or switch, it is possible to redefine the prompt the device presents to the user for the enable password. enableprompt may be used to adjust the prompt that <i>clogin</i> should look for when trying to login. Note that enableprompt can be a Tcl style regular expression. <p>Example: add enableprompt rc*.example.net {&quot;\[Ee]nter\ the\ enable\ password:&quot;}</p> <p>Default: &quot;\[Pp]assword:&quot;</p> </dd> 
<dt><b>add enablecmd &lt;router name glob&gt; {&lt;enable command&gt;}</b></dt> 
<dd>This defines the command on the device used to enter enabled or super-user mode. For example, in Cisco IOS the command is &quot;enable&quot;.</dd> 
<dt><b>add enauser &lt;router name glob&gt; {&lt;username&gt;}</b></dt> 
<dd>This is only needed if a device prompts for a username when gaining enable privileges and where this username is different from that defined by or the default of the user directive.</dd> 
<dt><b>add identity &lt;router name glob&gt; {&lt;ssh identity file path&gt;}</b></dt> 
<dd>May be used to specify an alternate identity file for use with <a href="/docs/linux/man/1-ssh/">ssh</a>(1). See ssh's -i option for details. <p>Default: your default identity file. see <a href="/docs/linux/man/1-ssh/">ssh</a>(1).</p> </dd> 
<dt><b>add method &lt;router name glob&gt; {ssh} [{...}]</b></dt> 
<dd>Defines, in order, the connection methods to use for a device from the set {ssh, telnet, rsh}. Method ssh and telnet may have a suffix, indicating an alternate TCP port, of the form &quot;:port&quot;. <p>Note: Different versions of telnet treat the specification of a port differently. In particular, BSD derived telnets do not do option negotiation when a port is given. Some devices, Extreme switches for example, have undesirable telnet default options such as linemode. In the BSD case, to enable option negotiation when specifying a port the method should be &quot;{telnet:-23}&quot; or, better, add &quot;mode character&quot; to .telnetrc. See <b><a href="/docs/linux/man/1-telnet/">telnet</a></b>(1) for more information on telnet command-line syntax, telnet options, and .telnetrc.</p> <p>Example: add method * {ssh} {telnet:3000} {rsh}</p> <p>Which would cause <i>clogin</i> to first attempt an ssh connection to the device and if that were to fail with connection refused, a telnet connection to port 3000 would be tried, and then a rsh connection.</p> <p>Note that not all platforms support all of these connection methods.</p> <p>Default: {telnet} {ssh}</p> </dd> 
<dt><b>add noenable &lt;router name glob&gt; {1}</b></dt> 
<dd><i>clogin</i> will not try to gain enable privileges when noenable is matched for a device. This is equivalent to <i>clogin</i>'s -noenable command-line option. <p>Note that this directive is meaningless for <b><a href="/docs/linux/man/1-jlogin/">jlogin</a></b>(1), <b><a href="/docs/linux/man/1-nlogin/">nlogin</a></b>(1) and <b><a href="/docs/linux/man/1-clogin/">clogin</a></b>(1) [for Extreme] which do not have the concept of &quot;enabled&quot; and/or no way to elevate privleges once logged in; a user either has the necessary privleges or doesn't.</p> </dd> 
<dt><b>add passphrase &lt;router name glob&gt; {&quot;&lt;SSH passphrase&gt;&quot;}</b></dt> 
<dd>Specify the SSH passphrase. Note that this may be particular to an <b>identity</b> directive. The passphrase will default to the <b>password</b> for the given router. <p>Example: add passphrase rc*.example.net {the\ bird\ goes\ tweet}</p> </dd> 
<dt><b>add passprompt &lt;router name glob&gt; {&quot;&lt;password prompt&gt;&quot;}</b></dt> 
<dd>When using AAA with a Cisco router or switch, it is possible to redefine the prompt the device presents to the user for the password. passprompt may be used to adjust the prompt that <i>clogin</i> should look for when trying to login. Note that passprompt can be a Tcl style regular expression. <p>Example: add passprompt rc*.example.net {&quot;\[Ee]nter\ the\ password:&quot;}</p> <p>Default: &quot;(\[Pp]assword|passwd):&quot;</p> </dd> 
<dt><b>add password &lt;router name glob&gt; {&lt;vty passwd&gt;} [{&lt;enable passwd&gt;}]</b></dt> 
<dd>Specifies a vty password, that which is prompted for upon the connection to the router. The last argument is the enable password and need not be specified if the device also has a matching noenable or autoenable directive or the corresponding command-line options are used.</dd> 
<dt><b>add prompt &lt;router name glob&gt; {&lt;regex&gt;}</b></dt> 
<dd>Match login prompt, or initial login prompt in the case of some of the login scripts. This is provided only as a work-around for login banners that contain forbidden characters that conflict with CLI prompt markers. <p>Note that not all login scripts support this.</p> </dd> 
<dt><b>add sshcmd &lt;router name glob&gt; {&lt;ssh&gt;}</b></dt> 
<dd>&lt;ssh&gt; is the name of the ssh executable. OpenSSH uses a command-line option to specify the protocol version, but other implementations use a separate binary such as &quot;ssh1&quot;. <b>sshcmd</b> allows this to be adjusted as necessary for the local environment. <p><b>sshcmd</b> also allows the user to add any other command-line options, such as altering the offered key exchange algorithms. For example: add sshcmd * {ssh\ -o\ KexAlgorithms=+diffie-hellman-group1-sha1}</p> <p>Default: ssh</p> </dd> 
<dt><b>add timeout &lt;router name glob&gt; {&lt;seconds&gt;}</b></dt> 
<dd>Time in seconds that the login script will wait for input from the device before timeout. <p>Default: device dependent</p> </dd> 
<dt><b>add telnetcmd &lt;router name glob&gt; {&lt;telnet&gt;}</b></dt> 
<dd>&lt;telnet&gt; is the name of the telnet executable. <b>telnetcmd</b> allows this to be adjusted as necessary for the local environment. <p><b>telnetcmd</b> also allows the user to add any other command-line options, such as force IPv4. For example: add telnetcmd * {telnet\ -K4}</p> <p>Default: telnet -K</p> </dd> 
<dt><b>add user &lt;router name glob&gt; {&lt;username&gt;}</b></dt> 
<dd>Specifies a username <i>clogin</i> should use if or when prompted for one. <p>Default: $USER (or $LOGNAME), i.e.: your Unix username.</p> </dd> 
<dt><b>add userpassword &lt;router name glob&gt; {&lt;user password&gt;}</b></dt> 
<dd>Specifies a password to be associated with a user, if different from that defined with the password directive.</dd> 
<dt><b>add userprompt &lt;router name glob&gt; {&quot;&lt;username prompt&gt;&quot;}</b></dt> 
<dd>When using AAA with a Cisco router or switch, it is possible to redefine the prompt the device presents to the user for the username. userprompt may be used to adjust the prompt that <i>clogin</i> should look for when trying to login. Note that userprompt can be a Tcl style regular expression. <p>Example: add userprompt rc*.example.net {&quot;\[Ee]nter\ your\ username:&quot;}</p> <p>Default: &quot;(Username|login|user name):&quot;</p> </dd> 
<dt><b>include {&lt;file&gt;}</b></dt> 
<dd>&lt;file&gt; is the pathname of an additional <b>.cloginrc</b> file to include at that point. It is evaluated immediately. That is important with regard to the order of matching hostnames for a given directive, as mentioned above. This is useful if you have your own <b>.cloginrc</b> plus an additional <b>.cloginrc</b> file that is shared among a group of folks. <p>If &lt;file&gt; is not a full pathname, $HOME/ will be prepended.</p> <p>Example: include {.cloginrc.group}</p> </dd>
</dl> <h2>FILES</h2>
<pre><i>$HOME/.cloginrc</i>               Configuration file described here.
<i>share/rancid/cloginrc.sample</i>  A sample <b>.cloginrc</b>.</pre> <h2>ERRORS</h2>
<p><b>.cloginrc</b> is interpreted directly by Tcl, so its syntax follows that of Tcl. Errors may produce quite unexpected results.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-clogin/">clogin</a></b>(1), <b><a href="/docs/linux/man/3-glob/">glob</a></b>(3), <b><a href="/docs/linux/man/1-tclsh/">tclsh</a></b>(1)</p>

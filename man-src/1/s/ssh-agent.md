---

title: "ssh-agent(1)"
name: "ssh-agent"
section: "1"
letter: "s"
url: "/docs/linux/man/1-ssh-agent/"
description: "ssh-agent – OpenSSH authentication agent"
---

<p><code>ssh-agent</code> – OpenSSH authentication agent</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ssh-agent</code></td> <td>[<code>-c</code> | <code>-s</code>] [<code>-DdTU</code>] [<code>-a</code> <var>bind_address</var>] [<code>-E</code> <var>fingerprint_hash</var>] [<code>-O</code> <var>option</var>] [<code>-P</code> <var>allowed_providers</var>] [<code>-t</code> <var>life</var>]</td> </tr>
</table><table> <tr> <td><code>ssh-agent</code></td> <td>[<code>-TU</code>] [<code>-a</code> <var>bind_address</var>] [<code>-E</code> <var>fingerprint_hash</var>] [<code>-O</code> <var>option</var>] [<code>-P</code> <var>allowed_providers</var>] [<code>-t</code> <var>life</var>] <var>command</var> [<var>arg ...</var>]</td> </tr>
</table><table> <tr> <td><code>ssh-agent</code></td> <td>[<code>-c</code> | <code>-s</code>] <code>-k</code></td> </tr>
</table><table> <tr> <td><code>ssh-agent</code></td> <td><code>-u</code></td> </tr>
</table><table> <tr> <td><code>ssh-agent</code></td> <td><code>-V</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>ssh-agent</code> is a program to hold private keys used for public key authentication. Through use of environment variables the agent can be located and automatically used for authentication when logging in to other machines using <a href="/docs/linux/man/1-ssh/">ssh</a>(1).</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-a</code> <var>bind_address</var></dt> 
<dd>Bind the agent to the UNIX-domain socket <var>bind_address</var>. The default is to create a socket at a random path matching $HOME/.ssh/agent/s.*.</dd> 
<dt><code>-c</code></dt> 
<dd>Generate C-shell commands on standard output. This is the default if <code>SHELL</code> looks like it's a csh style of shell.</dd> 
<dt><code>-D</code></dt> 
<dd>Foreground mode. When this option is specified, <code>ssh-agent</code> will not fork.</dd> 
<dt><code>-d</code></dt> 
<dd>Debug mode. When this option is specified, <code>ssh-agent</code> will not fork and will write debug information to standard error.</dd> 
<dt><code>-E</code> <var>fingerprint_hash</var></dt> 
<dd>Specifies the hash algorithm used when displaying key fingerprints. Valid options are: “md5” and “sha256”. The default is “sha256”.</dd> 
<dt><code>-k</code></dt> 
<dd>Kill the current agent (given by the <code>SSH_AGENT_PID</code> environment variable).</dd> 
<dt><code>-O</code> <var>option</var></dt> 
<dd>Specify an option when starting <code>ssh-agent</code>. The supported options are: <code>allow-remote-pkcs11</code>, <code>no-restrict-websafe</code> and <code>websafe-allow</code>. <p>The <code>allow-remote-pkcs11</code> option allows clients of a forwarded <code>ssh-agent</code> to load PKCS#11 or FIDO provider libraries. By default only local clients may perform this operation. Note that signalling that an <code>ssh-agent</code> client is remote is performed by <a href="/docs/linux/man/1-ssh/">ssh</a>(1), and use of other tools to forward access to the agent socket may circumvent this restriction.</p> <p>The <code>no-restrict-websafe</code> option instructs <code>ssh-agent</code> to permit signatures using FIDO keys that might be web authentication requests. By default, <code>ssh-agent</code> refuses signature requests for FIDO keys where the key application string does not start with “ssh:” and when the data to be signed does not appear to be an <a href="/docs/linux/man/1-ssh/">ssh</a>(1) user authentication request or an <a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a>(1) signature. The default behaviour prevents forwarded access to a FIDO key from also implicitly forwarding the ability to authenticate to websites.</p> <p>Alternately the <code>websafe-allow</code> option allows specifying a pattern-list of key application strings to replace the default application allow-list, for example: “websafe-allow=ssh:*,example.org,*.example.com”</p> <p>See PATTERNS in <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5) for a description of pattern-list syntax.</p> </dd> 
<dt><code>-P</code> <var>allowed_providers</var></dt> 
<dd>Specify a pattern-list of acceptable paths for PKCS#11 provider and FIDO authenticator middleware shared libraries that may be used with the <code>-S</code> or <code>-s</code> options to <a href="/docs/linux/man/1-ssh-add/">ssh-add</a>(1). Libraries that do not match the pattern list will be refused. The default list is “/usr/lib*/*,/usr/local/lib*/*”. <p>See PATTERNS in <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5) for a description of pattern-list syntax.</p> </dd> 
<dt><code>-s</code></dt> 
<dd>Generate Bourne shell commands on standard output. This is the default if <code>SHELL</code> does not look like it's a csh style of shell.</dd> 
<dt><code>-T</code></dt> 
<dd>Bind the agent socket in a randomised subdirectory of the form $TMPDIR/ssh-XXXXXXXXXX/agent.&lt;ppid&gt;, instead of the default behaviour of using a randomised name matching $HOME/.ssh/agent/s.*.</dd> 
<dt><code>-t</code> <var>life</var></dt> 
<dd>Set a default value for the maximum lifetime of identities added to the agent. The lifetime may be specified in seconds or in a time format specified in <a href="/docs/linux/man/5-sshd_config/">sshd_config</a>(5). A lifetime specified for an identity with <a href="/docs/linux/man/1-ssh-add/">ssh-add</a>(1) overrides this value. Without this option the default maximum lifetime is forever.</dd> 
<dt><code>-U</code></dt> 
<dd>Instructs <code>ssh-agent</code> not to clean up stale agent sockets under $HOME/.ssh/agent/.</dd> 
<dt><code>-u</code></dt> 
<dd>Instructs <code>ssh-agent</code> to only clean up stale agent sockets under $HOME/.ssh/agent/ and then exit immediately. If this option is given twice, <code>ssh-agent</code> will delete stale agent sockets regardless of the host name that created them.</dd> 
<dt><var>command</var> [<var>arg ...</var>]</dt> 
<dd>If a command (and optional arguments) is given, this is executed as a subprocess of the agent. The agent exits automatically when the command given on the command line terminates.</dd> 
<dt><code>-V</code></dt> 
<dd>Display the version number and exit.</dd>
</dl>
<p>There are three main ways to get an agent set up. The first is at the start of an X session, where all other windows or programs are started as children of the <code>ssh-agent</code> program. The agent starts a command under which its environment variables are exported, for example <code>ssh-agent xterm &amp;</code>. When the command terminates, so does the agent.</p>
<p>The second method is used for a login session. When <code>ssh-agent</code> is started, it prints the shell commands required to set its environment variables, which in turn can be evaluated in the calling shell, for example <code>eval `ssh-agent -s`</code>.</p>
<p>In both of these cases, <a href="/docs/linux/man/1-ssh/">ssh</a>(1) looks at these environment variables and uses them to establish a connection to the agent.</p>
<p>The third way to run <code>ssh-agent</code> is via socket activation from a supervising process, such as systemd. In this mode, the supervising process creates the listening socket and is responsible for starting <code>ssh-agent</code> as needed, and also for communicating the location of the socket listener to other programs in the user's session. Socket activation is used when <code>ssh-agent</code> is started with either of the <code>-d</code> or <code>-D</code> flags, no socket listening address specified by the <code>-a</code> flag, and both the <code>LISTEN_FDS</code> and <code>LISTEN_PID</code> environment variables correctly supplied by the supervising process.</p>
<p>The agent initially does not have any private keys. Keys are added using <a href="/docs/linux/man/1-ssh-add/">ssh-add</a>(1) or by <a href="/docs/linux/man/1-ssh/">ssh</a>(1) when <code>AddKeysToAgent</code> is set in <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5). Multiple identities may be stored in <code>ssh-agent</code> concurrently and <a href="/docs/linux/man/1-ssh/">ssh</a>(1) will automatically use them if present. <a href="/docs/linux/man/1-ssh-add/">ssh-add</a>(1) is also used to remove keys from <code>ssh-agent</code> and to query the keys that are held in one.</p>
<p>Connections to <code>ssh-agent</code> may be forwarded from further remote hosts using the <code>-A</code> option to <a href="/docs/linux/man/1-ssh/">ssh</a>(1) (but see the caveats documented therein), avoiding the need for authentication data to be stored on other machines. Authentication passphrases and private keys never go over the network: the connection to the agent is forwarded over SSH remote connections and the result is returned to the requester, allowing the user access to their identities anywhere in the network in a secure fashion.</p>
<p><code>ssh-agent</code> will delete all keys it has loaded upon receiving <code>SIGUSR1</code>.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>SSH_AGENT_PID</code></dt> 
<dd>When <code>ssh-agent</code> starts, it stores the name of the agent's process ID (PID) in this variable.</dd> 
<dt><code>SSH_AUTH_SOCK</code></dt> 
<dd>When <code>ssh-agent</code> starts, it creates a UNIX-domain socket and stores its pathname in this variable. It is accessible only to the current user, but is easily abused by root or another instance of the same user.</dd>
</dl>
<p>In Debian, <code>ssh-agent</code> is installed with the set-group-id bit set, to prevent <a href="/docs/linux/man/2-ptrace/">ptrace</a>(2) attacks retrieving private key material. This has the side-effect of causing the run-time linker to remove certain environment variables which might have security implications for set-id programs, including <code>LD_PRELOAD</code>, <code>LD_LIBRARY_PATH</code>, and <code>TMPDIR</code>. If you need to set any of these environment variables, you will need to do so in the program executed by ssh-agent.</p> <h2>FILES</h2>
<dl> 
<dt>$HOME/.ssh/agent/s.*</dt> 
<dd>UNIX-domain sockets used to contain the connection to the authentication agent. These sockets should only be readable by the owner. The sockets should get automatically removed when the agent exits.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ssh/">ssh</a>(1), <a href="/docs/linux/man/1-ssh-add/">ssh-add</a>(1), <a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a>(1), <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5), <a href="/docs/linux/man/8-sshd/">sshd</a>(8)</p> <h2>AUTHORS</h2>
<p>OpenSSH is a derivative of the original and free ssh 1.2.12 release by Tatu Ylonen. Aaron Campbell, Bob Beck, Markus Friedl, Niels Provos, Theo de Raadt and Dug Song removed many bugs, re-added newer features and created OpenSSH. Markus Friedl contributed the support for SSH protocol versions 1.5 and 2.0.</p>

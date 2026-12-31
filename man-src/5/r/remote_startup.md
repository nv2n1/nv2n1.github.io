---
title: "remote_startup(5)"
name: "remote_startup"
section: "5"
letter: "r"
url: "/docs/linux/man/5-remote_startup/"
description: "remote_startup – the Grid Engine remote startup mechanism"
---

<p>remote_startup – the Grid Engine remote startup mechanism</p> <h2>DESCRIPTION</h2>
<p>Grid Engine supports several commands to facilitate interactive commands or remote startup of a tightly integrated parallel job. Each command can be set up with <i><a href="/docs/linux/man/1-qconf/">qconf</a></i>(1) (option <b>-sconf</b>) to use different daemons and commands to start the final session. Different startup methods can therefore contain different daemons and commands, and are not related to other startup methods in any way, although it is often desirable to have the same communication method for all startup methods.</p>
<p>Each method requires a separate instance of the communication daemon to be started by <i><a href="/docs/linux/man/8-sge_shepherd/">sge_shepherd</a></i>(8) for each job, which thus must use a randomly-chosen port, to which the client will try to connect. This is necessary to support tight integration, ensuring that everything for a given job stays in the same process tree and can be properly controlled and accounted by Grid Engine.</p> <h2>QLOGIN</h2>
<p>An interactive <b>qlogin</b> session invoked by <i>qlogin</i>(1) will show up in <b>qstat</b> with the default name <b>QLOGIN</b> unless changed by the <b>-N </b><i>name</i> option. The two entries <b>qlogin_daemon</b> and <b>qlogin_command</b> are responsible for establishing the communication to start such a session.</p>
<p>The default is the value <b>builtin</b>, which will trigger an SGE internal communication method:</p>
 <dl> 
<dt><b>qlogin_command</b></dt> 
<dd>builtin</dd> 
<dt><b>qlogin_daemon</b></dt> 
<dd>builtin</dd>
</dl> <p>In cases where you want a different communication method, it can also be set up for the formerly-used communication method based on <b>telnet</b>. Despite the fact that <b>telnet</b> is used, there is no need to have <b>telnetd</b> running all the time - SGE will start a unique one for each job, even when it's from the same user, and telnet can stay disabled as a system service (whether under init or inetd). Only the file /etc/hosts.equiv needs to contain the name of the machines from where a <i>qlogin</i>(1) should be allowed. This is often the head node of a cluster, or particular submit machines. Using telnet, the traffic is not encrypted, but that may be reasonable on a private subnet for the cluster, especially if SGE's CSP security isn't used to secure the system generally.</p>
<p>To achieve this:</p>
 <dl> 
<dt><b>qlogin_command</b></dt> 
<dd>/usr/bin/telnet</dd> 
<dt><b>qlogin_daemon</b></dt> 
<dd>/usr/sbin/in.telnetd</dd>
</dl> <p>must be defined in <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5). The defined <b>qlogin_command</b> will then be called with two additional parameters: ‘HOST’, and ‘PORT’ in exactly that order, which refer to the machine the <b>qlogin_command</b> should address and the port to be used.</p>
<p>This can also be used to set up secure communication using <b>SSH</b> (which can also provide X and credential forwarding, as well as compression). In this case a small wrapper must be implemented, whose sole purpose is to swap the two given arguments and prepend <b>-p</b> to the port argument. A suitable one is installed as <i>$SGE_ROOT/util/resources/wrappers/qlogin_wrapper</i>:</p>
 <dl> 
<dt><b>qlogin_command</b></dt> 
<dd>/opt/sge/util/resources/wrappers/qlogin_wrapper</dd> 
<dt><b>qlogin_daemon</b></dt> 
<dd>/usr/sbin/sshd -i</dd>
</dl> <h2>QRLOGIN</h2>
<p>An interactive <b>qrlogin</b> session invoked by <i>qrsh</i>(1) <b>without</b> a command will show up in <b>qstat</b> having the default name <b>QRLOGIN</b> unless changed by the <b>-N </b><i>name</i> option. The two entries <b>rlogin_daemon</b> and <b>rlogin_command</b> are responsible for establishing the command to start such a session.</p>
<p>The default is the value <b>builtin</b>, which will trigger an SGE internal communication method:</p>
 <dl> 
<dt><b>rlogin_command</b></dt> 
<dd>builtin</dd> 
<dt><b>rlogin_daemon</b></dt> 
<dd>builtin</dd>
</dl> <p>In cases where you want a different communication method, it can follow the formerly-used communication method based on <b>rlogin</b>. As for telnet, rlogin can stay disabled as a system service (whether under init or inetd). Only the file /etc/hosts.equiv needs to contain the name of the machines from where a <i>qrsh</i>(1) should be allowed. This is often the head node of a cluster, or particular submit machines. Using <b>rlogin</b>, the traffic is not encrypted, but that may be reasonable on a private subnet for the cluster, especially if SGE's CSP security isn't used to secure the system generally.</p>
<p>To achieve this:</p>
 <dl> 
<dt><b>rlogin_command</b></dt> 
<dd>$SGE_ROOT/utilbin/<i>$ARC</i>/rlogin</dd> 
<dt><b>rlogin_daemon</b></dt> 
<dd>/usr/sbin/in.rlogind</dd>
</dl> <p>must be defined in <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5). The value of <i>$SGE_ROOT</i> must be replaced by the root of the installation, and <i>$ARC</i> must be replaced by the particular platform architecture, as use of environment variables is not implemented for these entries. When the cluster is homogeneous, it can be set to e.g. ‘lx-amd64’ or ‘lx-x86’. In a heterogeneous cluster local configurations need to be defined, where preferably the minority of machines will get local configurations.</p>
<p>The defined <b>rlogin_command</b> will then be called with three additional parameters: ‘-p’,‘PORT’, and ‘HOST’ in exactly that order, which refer to the machine the <b>rlogin_command</b> should address, and the port to be used.</p>
<p>This can also be used to set up a secure communication using <b>SSH</b>:</p>
 <dl> 
<dt><b>rlogin_command</b></dt> 
<dd>/usr/bin/ssh</dd> 
<dt><b>rlogin_daemon</b></dt> 
<dd>/usr/sbin/sshd -i</dd>
</dl> <h2>QRSH</h2>
<p>An interactive session for a remote command invoked by <i>qrsh</i>(1) <b>with</b> a command will show up in <b>qstat</b> by default with name of the command issued, unless changed by the <b>-N </b><i>name</i> option. The two entries <b>rsh_daemon</b> and <b>rsh_command</b> are responsible for establishing the communication to start such a session. This startup method will also be used by the master task of a tightly integrated parallel job to start slave processes on other granted exechosts.</p>
<p>The default is the value <b>builtin</b>, which will trigger an SGE internal communication method:</p>
 <dl> 
<dt><b>rsh_command</b></dt> 
<dd>builtin</dd> 
<dt><b>rsh_daemon</b></dt> 
<dd>builtin</dd>
</dl> <p>In cases where you want a different communication method, it can also be set up for the formerly-used communication method based on <b>rsh</b>. As for telnet, rsh can stay disabled as a system service (whether under init or inetd). Only the file /etc/hosts.equiv needs to contain the name of the machines from where a <i>qrsh</i>(1) should be allowed. This is often the head node of a cluster, or particular submit machines. Using <b>rsh</b>, the traffic is not encrypted, but that may be reasonable on a private subnet for the cluster, especially if SGE's CSP security isn't used to secure the system generally.</p>
<p>To achieve this:</p>
 <dl> 
<dt><b>rsh_command</b></dt> 
<dd>$SGE_ROOT/utilbin/<i>$ARC</i>/rsh</dd> 
<dt><b>rsh_daemon</b></dt> 
<dd>$SGE_ROOT/utilbin/<i>$ARC</i>/rshd -l</dd>
</dl> <p>must be defined in <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5). The value of <i>$SGE_ROOT</i> must be replaced by the root of the installation, and <i>$ARC</i> must be replaced by the particular platform architecture, as use of environment variables is not implemented for these entries. When the cluster is homogeneous, it can be set to e.g. ‘lx-amd64’ or ‘lx-x86’. In a heterogeneous cluster local configurations need to be defined, where preferably the minority of machines will get local configurations.</p>
<p>The defined <b>rsh_command</b> will then be called with four additional parameters: ‘-n’, ‘-p’, ‘PORT’, and ‘HOST’ in exactly that order, which refer to the machine the <b>rsh_command</b> should address and the port to be used.</p>
<p>This can also be used to set up a secure communication using <b>SSH</b>:</p>
 <dl> 
<dt><b>rsh_command</b></dt> 
<dd>/usr/bin/ssh</dd> 
<dt><b>rsh_daemon</b></dt> 
<dd>/usr/sbin/sshd -i</dd>
</dl><p>Again, this is independent of SSH as a system service, which can remain disabled.</p><h2>LOCAL CONFIGURATIONS OF EXECHOSTS</h2>
<p>It is important to note that the communication method set up for one particular startup method must match at each end. This can either be achieved by using only a global configuration, or carefully setting up local configurations for the exechosts involved. Whether or not local configurations exist, which must be taken care of, can be checked with <b>qconf -sconfl</b>.</p>
<p>As a general rule, for setting up a communication method between a machine A (where the <b>command</b> is issued) and a machine B (where the <b>daemon</b> is started) it must be guaranteed that the:</p>

<p>setup communication method for the <b>command</b> on machine A
<br/>
(either global configuration from <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5) or local configuration <b>qconf -sconf </b><b>A</b> of machine A)</p>
<p>matches</p>

<p>setup communication method for the <b>daemon</b> for machine B
<br/>
(either global configuration from <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5) or local configuration <b>qconf -sconf </b><b>B</b> of machine B)</p>
<p>This way it is also possible to use different communication methods, depending whether a connection from A to B is invoked, or from B to A.</p> <h2>RESTRICTIONS</h2>
<p>For all three communication methods, a direct connection between the target and the source machine where the particular command was issued must exist. This can also be implemented using TCP/IP forwarding, but will usually fail if one machine is behind NAT which will mangle the machines' addresses. The communication methods won't work with simple firewalling of the exec hosts since the methods use a random port. It may be possible to set up application-specific firewalling, if necessary, or to wrap the methods and start an SSH tunnel on the port specified for each communication instance.</p>
<p>The <b>builtin</b> method does not support forwarding of X graphics from the compute nodes, or GSSAPI tokens to them. If you need that for any of the remote methods, you will want to set up SSH communication instead.</p> <h2>SSH AUTHENTICATION</h2>
<p>To allow the <b>SSH</b> setup explained above to work, the user must be authenticated without the use of a <i>passphrase</i>. While entering a <i>passphrase</i> would still work for interactive commands, it will fail in case of a tightly integrated parallel job, where the master process tries to start a slave process on another exechost.</p>
<p>You can set up <i>passphraseless</i> <b>SSH keys</b>, although this is discouraged. A simpler and global working setup is to use host-based authentication ⟨URL: http://arc.liv.ac.uk/SGE/howto/hostbased-ssh.html ⟩ for the machines inside the cluster.</p> <h2>SSH TIGHT INTEGRATION</h2>
<p>To have a tight integration of <b>SSH</b> into SGE, the started <b>sshd</b> needs an additional group ID to be attached. With this additional group ID, SGE is able to record the resource consumption and computing time in a correct way. Also a <b>qdel</b> of such a job will be able to succeed.</p>
<p>Such a tight SSH integration can be achieved by two means:</p>
<dl> 
<dt><b>Use of PAM</b></dt> 
<dd>The easiest way on supported platforms (at least GNU/Linux): a <i><a href="/docs/linux/man/7-pam/">pam</a></i>(7) module <i><a href="/docs/linux/man/8-pam_sge-qrsh-setup/">pam_sge-qrsh-setup</a></i>(8) is available for use with the system ssh; it attaches the necessary additional group ID to the started process to provide tight integration. See also the workshop paper ⟨URL: http://gridengine.org/assets/static/ws2007/K5SGE.pdf ⟩.</dd> 
<dt><b>Recompile Grid Engine with <b>./aimk -tight-ssh ...</b></b></dt> 
<dd>The source of Grid Engine contains the necessary additions to compile a modified <i>sshd</i>, which will honor the additional group ID and attach it also to the started process. It's necessary to provide the source of <i>OpenSSH</i> in the directory <i>3rd_party</i> inside <i>$SGE_ROOT</i> having a plain name ‘openssh’. Inside this directory the file <i>sshd.c</i> needs to be patched:  </dd>
</dl>
<p>in main():</p><p>init_rng();
<br/>
#ifdef SGESSH_INTEGRATION
<br/>
sgessh_readconfig();
<br/>
#endif</p>
<p>in privsep_postauth():</p>
<p>/* Drop privileges */
<br/>
#ifdef SGESSH_INTEGRATION
<br/>
sgessh_do_setusercontext(authctxt-&gt;pw);
<br/>
#else
<br/>
do_setusercontext(authctxt-&gt;pw);
<br/>
#endif</p>
<p>See the original documentation ⟨URL: http://gridengine.org/assets/static/ws2007/SGE-openSSHTightIntegration.RonChen.pdf ⟩.</p> <h2>RESTRICTING ACCESS</h2>
<p>With the builtin method in use, there is no need to allow direct access for normal users to compute nodes with ssh etc. However, you may want to allow users to access the nodes for debugging. If you don't want to over-subscribe the nodes, so that qrsh etc. can be used for access, you can use PAM to restrict access for a user only to the nodes on which they have a running job, so as to minimize interference with other others.</p>
<p>There are two possible ways. The cleanest uses <i><a href="/docs/linux/man/8-pam_sge_authorize/">pam_sge_authorize</a></i>(8). Otherwise you can use generic PAM modules, such as <i><a href="/docs/linux/man/8-pam_limits/">pam_limits</a></i>(8) or <i><a href="/docs/linux/man/8-pam_access/">pam_access</a></i>(8), with modifications to their configuration set up and taken down in the job prolog and epilog respectively. See, for instance, a user list message ⟨URL: http://gridengine.markmail.org/message/mu3i7haeshlevu6q?q=282211 ⟩, and other examples of similar prolog/epilog scripts provided with locking in the pam_authuser contribution in the Torque distribution.</p> <h2>SECURITY</h2>
<p>See the notes above concerning security of the communication channel.</p> <h2>EXAMPLES</h2>
<p>Using SSH with the PAM module, forcing tty allocation, and preventing the delegation of GSSAPI credentials to the compute nodes:</p>
<p>rsh_daemon /opt/sge/util/rshdwrapper
<br/>
rsh_command ssh -tt -o GSSAPIDelegateCredentials=no
<br/>
qlogin_daemon /opt/sge/util/rshdwrapper
<br/>
qlogin_command ssh -tt -o GSSAPIDelegateCredentials=no
<br/>
rlogin_daemon /opt/sge/util/rshdwrapper
<br/>
rlogin_command ssh -tt -o GSSAPIDelegateCredentials=no</p>
<p>Old-style method, using telnet and rlogin:</p>
<p>qlogin_command /usr/bin/telnet
<br/>
qlogin_daemon /usr/sbin/in.telnetd
<br/>
rlogin_command /opt/sge/utilbin/lx-x86/rlogin
<br/>
rlogin_daemon /usr/sbin/in.rlogind
<br/>
rsh_command /opt/sge/utilbin/lx-x86/rsh
<br/>
rsh_daemon /opt/sge/utilbin/lx-x86/rshd -l</p> <h2>FILES</h2>
<dl> 
<dt><i>$SGE_ROOT/util/resources/wrappers/qlogin_wrapper</i></dt> 
<dd>SSH-based wrapper for qlogin (see above)</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-qconf/">qconf</a></i>(1), <i>qlogin</i>(1), <i>qrsh</i>(1), <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5), <i><a href="/docs/linux/man/8-pam_sge_authorize/">pam_sge_authorize</a></i>(8), <i><a href="/docs/linux/man/8-pam_sge-qrsh-setup/">pam_sge-qrsh-setup</a></i>(8), Grid Engine-specific remote programs ⟨URL: http://arc.liv.ac.uk/repos/darcs/sge/source/3rdparty/remote/remote.html ⟩.</p> <h2>AUTHOR</h2>
<p>Man page written by Reuti, partly based on Sun material. Some additions by Dave Love.</p> <h2>COPYRIGHT</h2>
<p>See <i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1) for a full statement of rights and permissions.</p>

---
title: "autopkgtest-virt-ssh(1)"
name: "autopkgtest-virt-ssh"
section: "1"
letter: "a"
url: "/docs/linux/man/1-autopkgtest-virt-ssh/"
description: "autopkgtest-virt-ssh – autopkgtest virtualisation server using SSH"
---

<p>autopkgtest-virt-ssh – autopkgtest virtualisation server using SSH</p>
 <h2>SYNOPSIS</h2>
<pre><code>autopkgtest [...] -- ssh [options] [-- setup script options ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>autopkgtest-virt-ssh</b> provides an autopkgtest virtualisation server using SSH.</p>
<p>Normally <b>autopkgtest-virt-ssh</b> will be invoked by <b>autopkgtest</b>.</p>
<p><b>autopkgtest-virt-ssh</b> can use an already existing ssh target, or call a setup script to create/set up a test bed and the ssh server.</p>
<p><b>WARNING!</b> autopkgtest-virt-ssh will modify the target system by installing packages and running arbitrary test code, so <b>you are responsible for resetting the testbed yourself</b> especially without a setup script. So use this with care.</p>
 <h2>REQUIREMENTS</h2>
<p><b>autopkgtest-virt-ssh</b> doesn't assume anything regarding the target host other than that the given ssh connection (and networking) stay available all the time. You can provide credententials on the command line for already working SSH hosts or use a setup script to prepare the host for the connection (see <b>SETUP SCRIPT</b> below for more information), for example to create a forwarding rule to access an adb host over ssh or start a cloud instance.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>|<b>--help</b></dt> 
<dd>Show the help message and exit  </dd> 
<dt><b>-d</b>|<b>--debug</b></dt> 
<dd>Enable debugging output  </dd> 
<dt><b>-H</b><i> hostname</i><b> | --hostname=</b><i>hostname</i></dt> 
<dd>Connects and logs into the specified hostname or IP address  </dd> 
<dt><b>-l</b><i> user</i><b> | --login=</b><i>user</i></dt> 
<dd>Specifies the user to log in as on the remote machine.  </dd> 
<dt><b>-i</b><i> identity</i><b> | --identity=</b><i>identity</i></dt> 
<dd>Selects a file from which the identity (private key) for public key authentication is read. Should usually be <b>~/.ssh/id_rsa</b>, but you might consider using a different key for tests.  </dd> 
<dt><b>-P</b><i> password</i><b> | --password=</b><i>password</i></dt> 
<dd>Specifies the sudo password on the remote host. <p>It can be the password in clear text or a file containing the password. This password will be used to setup $SUDO_ASKPASS in the case sudo requires a password. The runner will check if the user has sudo access with and without a password. If the check fails, the capability &quot;root-on-testbed&quot; will not be available. If sudo works, then tests that run as user will have $SUDO_ASKPASS in their environment so that they can run <b>sudo -A</b> if needed.</p>  </dd> 
<dt><b>-p</b><i> port</i><b> | --port=</b><i>port</i></dt> 
<dd>ssh port to use to connect to the host  </dd> 
<dt><b>-o</b><i> options</i><b> | --options=</b><i>options</i></dt> 
<dd>Passed verbatim to ssh; see man ssh_config  </dd> 
<dt><b>-r</b>|<b>--reboot</b></dt> 
<dd>Indicate that <b>reboot</b> can be used in the testbed. This is useful when running rebooting tests without a setup script (which can already declare capabilities).  </dd> 
<dt><b>--capability</b><i>CAPABILITY</i></dt> 
<dd>Indicate that the testbed has the given capability (see README.virtualisation-server). This option can be specified multiple times. <p>This is useful when running rebooting tests without a setup script (which can already declare capabilities).</p> <p>WARNING: Never use this on precious testbeds, as specifying options like <b>revert</b> or <b>isolation-machine</b> can irrecoverably destroy the testbed!</p>  </dd> 
<dt><b>-s</b><i> setup_script</i><b> | --setup-script=</b><i>setup_script</i></dt> 
<dd>Setup script to prepare testbed and ssh connection (See <b>SETUP SCRIPT</b> below for more information). File names will be searched in both the current directory and in <b>/usr/share/autopkgtest/ssh-setup/</b> so you do not need to give the full path for setup scripts shipped with autopkgtest.  </dd> 
<dt><b>--timeout-ssh=</b><i>secs</i></dt> 
<dd>Timeout for waiting for ssh connection, in seconds. Default is 300.  </dd> 
<dt><b>--</b><i> [setup script arguments] </i></dt> 
<dd>All the remaining arguments following <b>--</b> will be passed verbatim to the setup script to configure the host.   </dd>
</dl> <h2>CONFIGURATION FILES</h2>
<p>If you use lots of options or hosts, you can put parts of, or the whole command line into a text file, with one line per option. E. g. you can create a file <i>testhost.cfg</i> with contents like</p>
 <pre>-Htest.example.com
-ltestuser
-Ps3kr1t
</pre> <p>and then run</p>
 <pre>autopkgtest [...] -- ssh @testhost.cfg
</pre> <p>The contents of the configuration file will be expanded in-place as if you would have given its contents on the command line. Please ensure that you <b>don't place spaces</b> between short options and their values, they would become a part of the argument value.</p>
 <h2>INPUT, OUTPUT AND EXIT STATUS</h2>
<p>The behaviour of <b>autopkgtest-virt-ssh</b> is as described by the AutomatedTesting virtualisation regime specification.</p>
 <h2>SECURITY WARNING - USE OF ROOT</h2>
<p>If autopkgtest-virt-ssh is used in a way that means it has root access on the testbed, the testbed environment must be an isolated one which <i>does not ever run any untrusted code</i>, or is itself not trusted by anything.</p>
<p>This promise is implied by user-switching capabilities that autopkgtest-virt-ssh may advertise, depending in a complex way on the provided configuration and command line options.</p>
<p>If autopkgtest-virt-ssh only has access to a single user on the remote host, this problem does not arise.</p>
 <h2>NOTES</h2>
<p><b>autopkgtest</b> does not run <b>apt-get update</b> at the start of a package build, which can cause a build failure if you are using a development series template. You will need to run <b>apt-get update</b> in the template yourself (e. g. using <b>--setup-commands</b>).</p>
 <h2>SETUP SCRIPT</h2>
<p><b>autopkgtest-virt-ssh</b> accepts a setup script in argument to prepare the testbed and the ssh connection. A setup script is an executable that gets called with a command as first argument, and additional options for that command.</p>
 <h3>command: open</h3>
<p>When called with &quot;open&quot;, the script has to create a testbed (if necessary), configure ssh, copy ssh key into it, configure sudo, etc.</p>
<p>It then returns the following information on standard output with the form <b>key=value</b>, one line per pair. These mostly mirror the command line options when not using a script.</p>
<p>Required fields:</p>

<ul> <li>login: User name  </li> <li>hostname: hostname or IP address  </li>
</ul>
<p>Optional fields:</p>

<ul> <li>identity: Path to the private key  </li> <li>password: sudo password for the user name to acquire root privileges. If not given, and passwordless sudo does not work, the testbed will not have root privileges.  </li> <li>port: SSH port on hostname, if different than 22  </li> <li>capabilities: extra testbed capabilities such as &quot;isolation-machine&quot; or &quot;revert&quot;, see README.virtualisation-server.rst <p>If the testbed can be rebooted with keeping state, the script should advertise &quot;reboot&quot;.</p>  </li> <li>options: passed verbatim to ssh, see man ssh_config  </li> <li>extraopts: passed verbatim to other commands; this allows extra state (such as temporary directory names, VM identifiers, etc.) to be passed to cleanup  </li>
</ul> <h3>command: cleanup</h3>
<p>Called when closing the testbed; should revert/remove things installed in open as much as possible if the testbed is not ephemeral. This gets called with all the options that open got called with, plus <b>extraopts</b>.</p>
 <h3>command: revert</h3>
<p>If there is a way to reset the testbed to its pristine state (such as using VM snapshots or rebuilding ephemeral testbeds), the script should put &quot;revert&quot; (and if appropriate, &quot;revert-full-system&quot;) into the capabilities and implement this command. This can optionally output some or all of the ssh config keys from open() to update the configuration, in case the hostname/IP changes.</p>
 <h3>command: wait-reboot</h3>
<p>When the testbed is to be rebooted, the virtualisation server waits for the boot_id reported by the kernel to change to consider the reboot successful. If something more elaborate needs to be done after calling &quot;reboot&quot; and before polling the testbed for the boot_id change, that can be implemented in the wait-reboot command. This is only relevant for testbeds advertising the &quot;reboot&quot; capability.</p>
 <h3>command: debug-failure</h3>
<p>This is called when the setup script fails with nonzero or on timeouts waiting for ssh or reboot. If available, this should output some debugging information, such as the boot log from the serial console. Implementing this is optional.</p>
 <h3>Included scripts</h3>
<p>autopkgtest provides setup scripts for common types of testbeds in <b>/usr/share/autopkgtest/ssh-setup/</b>. Please see the comments in these scripts for how to use them. Also, please consider using <b>/usr/share/autopkgtest/ssh-setup/SKELETON</b> as a basis for writing your own.</p>
 <h2>EXAMPLES</h2>
<p>Run the tests of the gdk-pixbuf source package on an existing &quot;mytesthost&quot;:</p>
 <pre>autopkgtest gdk-pixbuf -- ssh -H mytesthost -l joe -P /tmp/joe_password
</pre>  <h2>SEE ALSO</h2>
<p><b>autopkgtest</b>(1), <b>/usr/share/doc/autopkgtest/</b>, <b>/usr/share/autopkgtest/ssh-setup/SKELETON</b>.</p>
 <h2>AUTHORS AND COPYRIGHT</h2>
<p><b>autopkgtest-virt-ssh</b> was written by Martin Pitt &lt;martin.pitt@ubuntu.com&gt; and Jean-Baptiste Lallement &lt;jean.baptiste.lallement@ubuntu.com&gt;.</p>
<p>This manpage is part of autopkgtest, a tool for testing Debian binary packages. autopkgtest is Copyright (C) 2006-2014 Canonical Ltd and others.</p>
<p>See <b>/usr/share/doc/autopkgtest/CREDITS</b> for the list of contributors and full copying conditions.</p>

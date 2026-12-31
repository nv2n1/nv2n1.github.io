---
title: "yppasswdd(8)"
name: "yppasswdd"
section: "8"
letter: "y"
url: "/docs/linux/man/8-yppasswdd/"
description: "rpc.yppasswdd – NIS password update daemon"
---

<p>rpc.yppasswdd – NIS password update daemon</p> <h2>SYNOPSIS</h2>
<p>rpc.yppasswdd [-D directory] -e chsh|chfn [--port number]</p><p>rpc.yppasswdd [-s shadow] [-p passwd] -e chsh|chfn [--port number]</p><p>rpc.yppasswdd -x program | -E program -e chsh|chfn [--port number]</p><h2>DESCRIPTION</h2>
<p><b>rpc.yppasswdd</b> is the RPC server that lets users change their passwords in the presence of NIS (a.k.a. YP). It must be run on the NIS master server for that NIS domain.</p>
<p>When a <b><a href="/docs/linux/man/1-yppasswd/">yppasswd</a></b>(1) client contacts the server, it sends the old user password along with the new one. <b>rpc.yppasswdd</b> will search the system's <b>passwd</b> file for the specified user name, verify that the given (old) password matches, and update the entry. If the user specified does not exist, or if the password, UID or GID doesn't match the information in the password file, the update request is rejected, and an error returned to the client.</p>
<p>If this version of the server is compiled with the CHECKROOT=1 option, the password given is also checked against the systems root password.</p>
<p>After updating the <b>passwd</b> file and returning a success notification to the client, <b>rpc.yppasswdd</b> executes the <b>pwupdate</b> script that updates the NIS server's <b>passwd.*</b> and <b>shadow.byname</b> maps. This script assumes all NIS maps are kept in directories named /var/yp/<i>nisdomain</i> that each contain a <b>Makefile</b> customized for that NIS domain. If no such <b>Makefile</b> is found, the scripts uses the generic one in /var/yp.</p> <h2>OPTIONS</h2>
<p>The following options are available:</p>
<p><b>-D</b><i> directory</i></p>
<p>The <b>passwd</b> and <b>shadow</b> files are located under the specified directory path. <b>rpc.yppasswdd</b> will use this files, not /etc/passwd and /etc/shadow. This is useful if you do not want to give all users in the NIS database automatic access to your NIS server.</p>
<p><b>-E</b><i> program</i></p>
<p>Instead of rpc.yppasswdd editing the passwd &amp; shadow files, the specified program will be run to do the editing. The following environment variables will be set for the program: YP_PASSWD_OLD, YP_PASSWD_NEW, YP_USER, YP_GECOS, YP_SHELL. The program should return an exit status of 0 if the change completes successfully, 1 if the change completes successfully but pwupdate should not be run, and otherwise if the change fails.</p>
<p><b>-p</b><i> passwdfile</i></p>
<p>This options tells <b>rpc.yppasswdd</b> to use a different source file instead of /etc/passwd This is useful if you do not want to give all users in the NIS database automatic access to your NIS server.</p>
<p><b>-s</b><i> shadowfile</i></p>
<p>This options tells <b>rpc.yppasswdd</b> to use a different source file instead of /etc/passwd. See below for a brief discussion of shadow support.</p>
<p><b>-e [chsh|chfn]</b></p>
<p>By default, <b>rpc.yppasswdd</b> will not allow users to change the shell or GECOS field of their <b>passwd</b> entry. Using the <b>-e</b> option, you can enable either of these. Note that when enabling support for <b><a href="/docs/linux/man/1-ypchsh/">ypchsh</a></b>(1), you have to list all shells users are allowed to select in /etc/shells.</p>
<p><b>-x program</b></p>
<p>When the -x option is used, rpc.yppasswdd will not attempt to modify any files itself, but will instead run the specified program, passing to its stdin information about the requested operation(s). There is a defined protocol used to communicate with this external program, which has total freedom in how it propagates the change request. See below for more details on this.</p>
<p><b>-m</b></p>
<p>Will be ignored, for compatibility with Solaris only.</p>
<p><b>--port number</b></p>
<p>rpc.yppasswdd will try to register itself to this port. This makes it possible to have a router filter packets to the NIS ports.</p>
<p><b>-v --version</b></p>
<p>Prints the version number and if this package is compiled with the CHECKROOT option.</p> <h2>MISCELLANEOUS</h2> <h3>Shadow Passwords</h3>
<p>Using Shadow passwords alongside NIS does not make too much sense, because the supposedly inaccesible passwords now become readable through a simple invocation of <b><a href="/docs/linux/man/1-ypcat/">ypcat</a></b>(1).</p>
<p>Shadow support in <b>rpc.yppasswdd</b> does not mean that it offers a very clever solution to this problem, it simply means that it can read and write password entries in the system's <b>shadow</b> file. You have to produce a <b>shadow.byname</b> NIS map to distribute password information to your NIS clients. <b>rpc.yppasswdd</b> will search at first in the /etc/passwd file for the user and password. If it find's the user, but the password is &quot;x&quot; and a /etc/shadow file exists, it will update the password in the shadow map.</p> <h3>Use of the -x option</h3>
<p>The program should expect to read a single line from stdin, which is formatted as follows:</p>
<p>&lt;username&gt; o:&lt;oldpass&gt; p:&lt;password&gt; s:&lt;shell&gt; g:&lt;gcos&gt;\n</p>
<p>where any of the three fields [p, s, g] may or may not be present.</p>
<p>This program should write &quot;OK\n&quot; to stdout if the operation succeeded. On any other result, rpc.yppasswdd will report failure to the client.</p>
<p>Note that the program specified by the -x option is responsible for doing any NIS make and build, and for doing any necessary validation on the shell and gcos field information supplied. The password passed to the client will be in UNIX crypt() format.</p> <h3>Logging</h3>
<p><b>rpc.yppasswdd</b> logs all password update requests to <b>syslogd(8)</b>'s auth facility. The logging information includes the originating host's IP address and the user name and UID contained in the request. The user-supplied password itself is not logged.</p> <h3>Security</h3>
<p><b>rpc.yppasswdd</b> should be as secure or insecure as any program relying on simple password authentication. If you feel that this is not enough, you may want to protect <b>rpc.yppasswdd</b> from outside access by using the `securenets' feature of the new <b>portmap</b>(8) version 3. Better still, look at <b>rpasswdd</b>(8).</p> <h2>FILES</h2>
<p>/usr/sbin/rpc.yppasswdd</p>
<p>/usr/lib/yp/pwupdate</p>
<p>/etc/passwd</p>
<p>/etc/shadow</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5), <b><a href="/docs/linux/man/5-shadow/">shadow</a></b>(5), <b><a href="/docs/linux/man/1-passwd/">passwd</a></b>(1), <b>rpasswdd</b>(8), <b><a href="/docs/linux/man/1-yppasswd/">yppasswd</a></b>(1), <b><a href="/docs/linux/man/1-ypchsh/">ypchsh</a></b>(1), <b><a href="/docs/linux/man/1-ypchfn/">ypchfn</a></b>(1), <b><a href="/docs/linux/man/8-ypserv/">ypserv</a></b>(8), <b><a href="/docs/linux/man/1-ypcat/">ypcat</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Olaf Kirch &lt;okir@monad.swb.de&gt; and Thorsten Kukuk &lt;kukuk@linux-nis.org&gt;</p>

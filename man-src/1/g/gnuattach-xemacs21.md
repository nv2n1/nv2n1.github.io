---
title: "gnuattach.xemacs21(1)"
name: "gnuattach-xemacs21"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnuattach-xemacs21/"
description: "gnuserv, gnuclient – Server and Clients for XEmacs"
---

<p>gnuserv, gnuclient – Server and Clients for XEmacs</p> <h2>SYNOPSIS</h2>
<pre><code>gnuclient [-nw] [-display display] [-q] [-v] [-l library] [-batch] [-f function] [-eval form] [-h hostname] [-p port] [-r remote-pathname] [[+line] file] ...
gnudoit [-q] form
gnuserv
gnuattach Removed as of gnuserv 3.x</code></pre><h2>DESCRIPTION</h2>
<p><i>gnuclient</i> allows the user to request a running XEmacs process to edit the named files or directories and/or evaluate lisp forms. Depending on your environment, it can be an X frame or a TTY frame. One typical use for this is with a dialup connection to a machine on which an XEmacs process is currently running.</p>
<p><i>gnudoit</i> is a shell script frontend to ``gnuclient -batch -eval form''. Its use is deprecated. Try to get used to calling gnuclient directly.</p>
<p><i>gnuserv</i> is the server program that is set running by XEmacs to handle all incoming and outgoing requests. It is not usually invoked directly, but is started from XEmacs by loading the <i>gnuserv</i> package and evaluating the Lisp form (gnuserv-start).</p>
<p><i>gnuattach</i> no longer exists. Its functionality has been replaced by <i>gnuclient -nw</i>.</p> <h2>OPTIONS</h2>
<p><i>gnuclient</i> supports as much of the command line options of Emacs as makes sense in this context. In addition it adds a few of its own. <br/> Options with long names can also be specified using a double hyphen instead of a single one.</p>
<dl> 
<dt><b>-nw</b></dt> 
<dd>This option makes <i>gnuclient</i> act as a frontend such that XEmacs can attach to the current TTY. XEmacs will then open a new TTY frame. The effect is similar to having started a new XEmacs on this TTY with the ``-nw'' option. It currently only works if XEmacs is running on the same machine as gnuclient. This is the default if the `DISPLAY' environment variable is not set.</dd> 
<dt><b>-display</b><i> display, </i><b>--display</b><i> display</i></dt> 
<dd>If this option is given or the `DISPLAY' environment variable is set then gnuclient will tell XEmacs to edit files in a frame on the specified X device.</dd> 
<dt><b>-q</b></dt> 
<dd>This option informs <i>gnuclient</i> to exit once connection has been made with the XEmacs process. Normally <i>gnuclient</i> waits until all of the files on the command line have been finished with (their buffers killed) by the XEmacs process, and all the forms have been evaluated.</dd> 
<dt><b>-v</b></dt> 
<dd>When this option is specified <i>gnuclient</i> will request for the specified files to be viewed instead of edited.</dd> 
<dt><b>-l</b><i> library</i></dt> 
<dd>Tell Emacs to load the specified library.</dd> 
<dt><b>-batch</b></dt> 
<dd>Tell Emacs not to open any frames. Just load libraries and evaluate lisp code. If no files to execute, functions to call or forms to eval are given using the <b>-l</b>, <b>-f</b>, or <b>-eval</b> options, then forms to eval are read from STDIN.</dd> 
<dt><b>-f</b><i> function,</i></dt> 
<dd>Make Emacs execute the lisp function.</dd> 
<dt><b>-eval</b><i> form</i></dt> 
<dd>Make Emacs execute the lisp form.</dd> 
<dt><b>-h</b><i> hostname</i></dt> 
<dd>Used only with Internet-domain sockets, this option specifies the host machine which should be running <i>gnuserv</i>. If this option is not specified then the value of the environment variable GNU_HOST is used if set. If no hostname is specified, and the GNU_HOST variable is not set, an internet connection will not be attempted. N.B.: <i>gnuserv</i> does NOT allow internet connections unless XAUTH authentication is used or the GNU_SECURE variable has been specified and points at a file listing all trusted hosts. (See SECURITY below.) <p>Note that an internet address may be specified instead of a hostname which can speed up connections to the server by quite a bit, especially if the client machine is running YP.</p> <p>Note also that a hostname of <b>unix</b> can be used to specify that the connection to the server should use a Unix-domain socket (if supported) rather than an Internet-domain socket.</p> </dd> 
<dt><b>-p</b><i> port</i></dt> 
<dd>Used only with Internet-domain sockets, this option specifies the service port used to communicate between server and clients. If this option is not specified, then the value of the environment variable GNU_PORT is used, if set, otherwise a service called ``gnuserv'' is looked up in the services database. Finally, if no other value can be found for the port, then a default port is used which is usually 21490 + uid. <br/> Note that since <i>gnuserv</i> doesn't allow command-line options, the port for it will have to be specified via one of the alternative methods.</dd> 
<dt><b>-r</b><i> pathname</i></dt> 
<dd>Used only with Internet-domain sockets, the pathname argument may be needed to inform XEmacs how to reach the root directory of a remote machine. <i>gnuclient</i> prepends this string to each path argument given. For example, if you were trying to edit a file on a client machine called otter, whose root directory was accessible from the server machine via the path /net/otter, then this argument should be set to '/net/otter'. If this option is omitted, then the value is taken from the environment variable GNU_NODE, if set, or the empty string otherwise.</dd> 
<dt><b>[+n] file</b></dt> 
<dd>This is the path of the file to be edited. If the file is a directory, then the directory browsers dired or monkey are usually invoked instead. The cursor is put at line number 'n' if specified.  </dd>
</dl> <h2>SETUP</h2>
<p><i>gnuserv</i> is packaged standardly with recent versions of XEmacs. Therefore, you should be able to start the server simply by evaluating the XEmacs Lisp form (gnuserv-start), or equivalently by typing `M-x gnuserv-start'.</p>
 <h2>CONFIGURATION</h2>
<p>The behavior of this suite of program is mostly controlled on the lisp side in Emacs and its behavior can be customized to a large extent. Type `M-x customize-group RET gnuserv RET' for easy access. More documentation can be found in the file `gnuserv.el'</p>
 <h2>EXAMPLE</h2>
<p>gnuclient -q -f mh-smail
<br/>
gnuclient -h cuckoo -r /ange@otter: /tmp/*
<br/>
gnuclient -nw ../src/listproc.c</p>
<p>More examples and sample wrapper scripts are provided in the etc/gnuserv directory of the Emacs installation.</p>

 <h2>SYSV IPC</h2>
<p>SysV IPC is used to communicate between <i>gnuclient</i> and <i>gnuserv</i> if the symbol SYSV_IPC is defined at the top of gnuserv.h. This is incompatible with both Unix-domain and Internet-domain socket communication as described below. A file called /tmp/gsrv??? is created as a key for the message queue, and if removed will cause the communication between server and client to fail until the server is restarted.</p> <h2>UNIX-DOMAIN SOCKETS</h2>
<p>A Unix-domain socket is used to communicate between <i>gnuclient</i> and <i>gnuserv</i> if the symbol UNIX_DOMAIN_SOCKETS is defined at the top of gnuserv.h. A file called /tmp/gsrvdir????/gsrv is created for communication. If the symbol USE_TMPDIR is set at the top of gnuserv.h, $TMPDIR, when set, is used instead of /tmp. If that file is deleted, or TMPDIR has different values for the server and the client, communication between server and client will fail. Only the user running gnuserv will be able to connect to the socket.</p> <h2>INTERNET-DOMAIN SOCKETS</h2>
<p>Internet-domain sockets are used to communicate between <i>gnuclient</i> and <i>gnuserv</i> if the symbol INTERNET_DOMAIN_SOCKETS is defined at the top of gnuserv.h. Both Internet-domain and Unix-domain sockets can be used at the same time. If a hostname is specified via -h or via the GNU_HOST environment variable, <i>gnuclient</i> establish connections using an internet domain socket. If not, a local connection is attempted via either a unix-domain socket or SYSV IPC.</p> <h2>SECURITY</h2>
<p>Using Internet-domain sockets, a more robust form of security is needed that wasn't necessary with either Unix-domain sockets or SysV IPC. Currently, two authentication protocols are supported to provide this: MIT-MAGIC-COOKIE-1 (based on the X11 <a href="/docs/linux/man/1-xauth/">xauth</a>(1) program) and a simple host-based access control mechanism, hereafter called GNUSERV-1. The GNUSERV-1 protocol is always available, whereas support for MIT-MAGIC-COOKIE-1 may or may not have been enabled (via a #define at the top of gnuserv.h) at compile-time.</p>
<p><i>gnuserv</i>, using GNUSERV-1, performs a limited form of access control at the machine level. By default no internet-domain socket is opened. If the variable GNU_SECURE can be found in <i>gnuserv</i>'s environment, and it names a readable filename, then this file is opened and assumed to be a list of hosts, one per line, from which the server will allow requests. Connections from any other host will be rejected. Even the machine on which <i>gnuserv</i> is running is not permitted to make connections via the internet socket unless its hostname is explicitly specified in this file. Note that a host may be either a numeric IP address or a hostname, and that <i>any</i> user on an approved host may connect to your gnuserv and execute arbitrary elisp (e.g., delete all your files). If this file contains a lot of hostnames then the server may take quite a time to start up.</p>
<p>When the MIT-MAGIC-COOKIE-1 protocol is enabled, an internet socket <i>is</i> opened by default. <i>gnuserv</i> will accept a connection from any host, and will wait for a &quot;magic cookie&quot; (essentially, a password) to be presented by the client. If the client doesn't present the cookie, or if the cookie is wrong, the authentication of the client is considered to have failed. At this point. <i>gnuserv</i> falls back to the GNUSERV-1 protocol; If the client is calling from a host listed in the GNU_SECURE file, the connection will be accepted, otherwise it will be rejected.</p>
<dl> 
<dt><i>Using MIT-MAGIC-COOKIE-1 authentication</i></dt> 
<dd>When the <i>gnuserv</i> server is started, it looks for a cookie defined for display 999 on the machine where it is running. If the cookie is found, it will be stored for use as the authentication cookie. These cookies are defined in an authorization file (usually ~/.Xauthority) that is manipulated by the X11 <a href="/docs/linux/man/1-xauth/">xauth</a>(1) program. For example, a machine &quot;kali&quot; which runs an emacs that invokes <i>gnuserv</i> should respond as follows (at the shell prompt) when set up correctly.</dd>
</dl>

<p>kali% xauth list
<br/>
GS65.SP.CS.CMU.EDU:0 MIT-MAGIC-COOKIE-1 11223344
<br/>
KALI.FTM.CS.CMU.EDU:999 MIT-MAGIC-COOKIE-1 1234</p>

<p>In the above case, the authorization file defines two cookies. The second one, defined for screen 999 on the server machine, is used for gnuserv authentication.</p><p>On the client machine's side, the authorization file must contain an identical line, specifying the <i>server's</i> cookie. In other words, on a machine &quot;foobar&quot; which wishes to connect to &quot;kali,&quot; the `xauth list' output should contain the line:</p>

<p>KALI.FTM.CS.CMU.EDU:999 MIT-MAGIC-COOKIE-1 1234</p>
<p>For more information on authorization files, take a look at the xauth(1X11) man page, or invoke xauth interactively (without any arguments) and type &quot;help&quot; at the prompt. Remember that case in the name of the authorization protocol (i.e.`MIT-MAGIC-COOKIE-1') <i>is</i> significant!</p> 
 <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>Default X device to put edit frame.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/tmp/gsrv???</b></dt> 
<dd>(SYSV_IPC only)</dd> 
<dt><b>/tmp/gsrvdir???/gsrv</b></dt> 
<dd>(unix domain sockets only)</dd> 
<dt><b>~/.emacs</b></dt> 
<dd>XEmacs customization file, see <a href="/docs/linux/man/1-xemacs/">xemacs</a>(1).</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>xauth(1X11), Xsecurity(1X11), gnuserv.el</dt> 

</dl> <h2>BUGS</h2>
<p>NULs occurring in result strings don't get passed back to gnudoit properly.</p>
 <h2>AUTHOR.</h2>
<p>Andy Norman (ange@hplb.hpl.hp.com), based heavily upon etc/emacsclient.c, etc/server.c and lisp/server.el from the GNU Emacs 18.52 distribution. Various modifications from Bob Weiner (weiner@mot.com), Darrell Kindred (dkindred@cmu.edu), Arup Mukherjee (arup@cmu.edu), Ben Wing (ben@xemacs.org) and Hrvoje Niksic (hniksic@xemacs.org).</p>

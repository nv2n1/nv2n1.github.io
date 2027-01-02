---
title: "authbind(1)"
name: "authbind"
section: "1"
letter: "a"
url: "/docs/linux/man/1-authbind/"
description: "authbind – bind sockets to privileged ports without root"
---

<p>authbind – bind sockets to privileged ports without root</p> <h2>SYNOPSIS</h2>
<pre><code>authbind [options] program [argument ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>authbind</b> allows a program which does not or should not run as root to bind to low-numbered ports in a controlled way.</p>
<p>You must invoke the program using <b>authbind</b>. <b>authbind</b> will set up some environment variables, including an <b>LD_PRELOAD</b>, which will allow the program (including any subprocesses it may run) to bind to low-numbered (&lt;512) ports if the system is configured to allow this.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--deep</b></dt> 
<dd>Normally, <b>authbind</b> arranges for only the program which it directly invokes to be affected by its special version of <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2). If you specify <b>--deep</b> then all programs which that program invokes directly or indirectly will be affected, so long as they do not unset the environment variables set up by <b>authbind</b>.</dd> 
<dt><b>--depth</b><i> levels</i></dt> 
<dd>Causes <b>authbind</b> to affect programs which are <i>levels</i> deep in the calling graph. The default is <b>--depth 1</b>.</dd>
</dl> <h2>ACCESS CONTROL</h2>
<p>Access to low numbered ports is controlled by permissions and contents of files in a configuration area, <b>/etc/authbind</b>.</p>
<p>Firstly, <b>/etc/authbind/byport/</b><i>port</i> is tested. If this file is accessible for execution to the calling user, according to <b><a href="/docs/linux/man/2-access/">access</a></b>(2), then binding to the port is authorised. If the file can be seen not to exist (the existence check returns <b>ENOENT</b>) then further tests will be used to find authorisation; otherwise, binding is not authorised, and the <b>bind</b> call will return with the <b>errno</b> value from the <b><a href="/docs/linux/man/2-access/">access</a></b>(2) call, usually <b>EACCES</b> (<i>Permission denied</i>).</p>
<p>Secondly, if that test fails to resolve the matter, <b>/etc/authbind/byaddr/</b><i>addr</i><b>,</b><i>port</i> (any protocol) or failing that <b>/etc/authbind/byaddr/</b><i>addr</i><b>:</b><i>port</i> (IPv4 only) is tested, in the same manner as above. Here <i>addr</i> is as from <b>inet_ntop</b>, and <i>port</i> is the (local) TCP or UDP port number, expressed as an unsigned integer in the minimal non-zero number of digits.</p>
<p>Thirdly, for IPv6 only: since the textual representation from <b>inet_ntop</b> is complicated to predict, a variant of <i>addr</i> is also tested which does not use the double colon abbreviation: each 16-byte chunk expressed in the minimal nonzero number of hex digits (i.e. with leading zeroes removed), the chunks being separated by colons as is conventional.</p>
<p>Fourthly, if the question is still unresolved, the file <b>/etc/authbind/byuid/</b><i>uid</i> will be opened and read. If the file does not exist then the binding is not authorised and <b>bind</b> will return <b>EPERM</b> (<i>Operation not permitted</i>, or <i>Not owner</i>). If the file does exist it will be searched for a line of the form</p>
<pre><i>	addrmin</i>[<b>-</b><i>addrmax</i>]<b>,</b><i>portmin</i>[<b>-</b><i>portmax</i>]
<i>	addr</i>[<b>/</b><i>length</i>]<b>,</b><i>portmin</i>[<b>-</b><i>portmax</i>]
<i>	addr4</i><b>/</b><i>length</i><b>:</b><i>portmin</i><b>,</b><i>portmax</i></pre><p>matching the request. The first form requires that the address lies in the relevant range (inclusive at both ends). The second and third forms require that the initial <i>length</i> bits of <i>addr</i> match those in the proposed <b>bind</b> call. The third form is only available for IPv4 since IPv6 addresses contain colons. Addresses in the byuid file can be in any form acceptable to inet_pton. In all cases the proposed port number must lie is in the inclusive range specified. If such a line is found then the binding is authorised. Otherwise it is not, and <b>bind</b> will fail with <b>ENOENT</b> (<i>No such file or directory</i>).</p><p>If a read error occurs, or the directory <b>/etc/authbind</b> cannot be accessed, then not only will <b>bind</b> fail, but an error message will be printed to stderr. Unrecognised lines in <b>/etc/authbind/byuid/</b><i>uid</i> files are silently ignored, as are lines whose <i>addr</i> has non-zero bits more than <i>length</i> from the top or where some <i>min</i> is larger than <i>max</i>.</p> <h2>EXAMPLE</h2>
<p>So for example an attempt by uid 432 to bind to port 80 of address [2620:106:e002:f00f::21] would result in authbind calling <i><a href="/docs/linux/man/2-access/">access</a>(2)</i> on, in order,</p>
<p><b>/etc/authbind/byport/80</b>
<br/>
<b>/etc/authbind/byaddr/2620:106:e002:f00f::21,80</b>
<br/>
<b>/etc/authbind/byaddr/2620:106:e002:f00f:0:0:0:21,80</b></p><p>If none of these files exist, authbind will read</p><p><b>/etc/authbind/byuid/432</b></p><p>and search for a line to permit the relevant access; examples of lines which would do so are:</p><p><b>2620:106:e002:f00f::21,80</b>
<br/>
<b>::/0,80</b></p> <h2>PORTS 512-1023</h2>
<p>Authorising binding to ports from 512 to 1023 inclusive is not recommended. Some protocols (including some versions of NFS) authorise clients by seeing that they are using a port number in this range. So by authorising a program to be a server for such a port, you are also authorising it to impersonate the whole host for those protocols.</p>
<p>To make sure that this isn't done by accident, if the port number requested is in the range 512-1023, authbind will expect the permission files to have an additional <b>!</b> at the start of their leafname.</p> <h2>MECHANISM</h2>
<p>The shared library loaded using <b>LD_PRELOAD</b> overrides the <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2) system call. When a program invoked via <b>authbind</b> calls <b>bind</b> to bind a socket to a low-numbered TCP/IP port, and if the program doesn't already have an effective uid of 0, the version of <b>bind</b> supposed by <b>authbind</b> forks and executes a setuid-root helper program. For non-TCP/IP sockets, high-numbered ports, or programs which are already root, <b>authbind</b> passes the call to the original <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2) system call, which is found using <b><a href="/docs/linux/man/3-dlsym/">dlsym</a></b>(3) with the handle <b>RTLD_NEXT</b>.</p> <h2>ERROR HANDLING</h2>
<p>Usually the normal C error handling mechanisms apply. If <b>authbind</b> cannot find the program it has been asked to execute it will print a message to stderr and exit with code 255.</p>
<p>The helper program usually reports back to the shared library with an exit status containing an <b>errno</b> value which encodes whether the <b>bind</b> was permitted and successful. This will be returned to the calling program in the usual way.</p>
<p>In the case of apparent configuration or other serious errors the library and/or the helper program may cause messages to be printed to the program's stderr, was well as returning -1 from <b>bind</b>.</p> <h2>BUGS</h2>
<p><b>authbind</b> currently only supports IPv4 and IPv6 sockets. Programs which open other kinds of sockets will not benefit from <b>authbind</b>, but it won't get in their way.</p>
<p>The use of <b>LD_PRELOAD</b> makes an <b>authbind</b> installation specific to a particular C library. This version is for GNU/Linux libc6 (glibc2).</p>
<p><b>authbind</b> may not operate correctly with multithreaded programs. It is inherently very difficult (if not impossible) to perform the kind of trickery that authbind does while preventing all undesirable interactions between authbind's activities and those of (say) a threading runtime system.</p>
<p>It is quite possible that <b>authbind</b> and other programs and facilities which use <b>LD_PRELOAD</b> may interfere with each other, causing unpredictable behaviour or even core dumps. <b>authbind</b> is known sometimes not to work correctly with <b>fakeroot</b>, for example (even supposing it could be determined what `correctly' means in this context).</p>
<p><b>authbind</b> is ineffective with setuid programs, because they do not honour <b>LD_PRELOAD</b> references outside the system directories, for security reasons. (In fact, setuid programs should not honour <b>LD_PRELOAD</b> at all.) Of course a setuid-root program does not need <b>authbind</b>, but it might be useful to apply it to program which are setuid to another user or setgid. If the author or builder of such a programs wishes it to use authbind they could have it load the <b>libauthbind</b> library explicitly rather than via <b>LD_PRELOAD</b>.</p>
<p>Some programs may have trouble because <b>authbind</b> spawns a child process `under their feet', causing (for example) a <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) to happen and <b>SIGCHLD</b> signal to be delivered. Unfortunately the Unix API does not make it possible to deal with this problem in a sane way.</p>
<p>The access control configuration scheme is somewhat strange.</p> <h2>FILES AND ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><i>/usr/lib/authbind/libauthbind.so.1.0</i></dt> 
<dd>The shared library which <b>authbind</b> causes to be loaded using <b>LD_PRELOAD</b>, and which actually implements the diversion of <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2) to an external program.</dd> 
<dt><i>LD_PRELOAD</i></dt> 
<dd>The variable used by the dynamic linker when starting dynamically linked programs and deciding which shared libraries to load and modifed by the <b>authbind</b> program to allow it to override the usual meaning of <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2)<b>.</b></dd> 
<dt><i>AUTHBIND_LIB</i></dt> 
<dd>If set, forces <b>authbind</b> to use its value as the path to the shared library to put in <b>LD_PRELOAD</b>, instead of the compiled-in value. In any case, unless <b>--deep</b> was specified, <b>authbind</b> will set this variable to the name of the library actually added to <b>LD_PRELOAD</b>, so that the library can find and remove the right entry.</dd> 
<dt><i>AUTHBIND_LEVELS</i></dt> 
<dd>This variable is set by <b>authbind</b> to the number of levels left from the <b>--depth</b> or <b>--deep</b> option, minus one. It is decremented during <b>_init</b> by the library on each program call, and the library will remove itself from the <b>LD_PRELOAD</b> when it reaches zero. The special value <b>y</b> means <b>--deep</b> was specified.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-bind/">bind</a></b>(2), <b>authbind-helper</b>(8), <b><a href="/docs/linux/man/3-dlsym/">dlsym</a></b>(3), <b><a href="/docs/linux/man/8-ld-so/">ld.so</a></b>(8)</p> <h2>AUTHOR</h2>
<p><b>authbind</b> and this manpage were written by Ian Jackson. They are Copyright (C)1998,2012 by him and released under the GNU General Public Licence; there is NO WARRANTY. See <b>/usr/doc/authbind/copyright</b> and <b>/usr/doc/copyright/GPL</b> for details.</p>

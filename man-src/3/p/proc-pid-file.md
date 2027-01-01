---
title: "Proc::PID::File(3)"
name: "proc-pid-file"
section: "3"
letter: "p"
url: "/docs/linux/man/3-proc-pid-file/"
description: "Proc::PID::File – a module to manage process id files"
---

<p>Proc::PID::File – a module to manage process id files</p> <h2>SYNOPSIS</h2>
<pre><code>  use Proc::PID::File;
  die "Already running!" if Proc::PID::File-&gt;running();</code></pre><p>Process that spawn child processes may want to protect each separately by using multiple pidfiles.</p><pre><code>  my $child1 = Proc::PID::File-&gt;new(name =&gt; "lock.1");
  my $child2 = Proc::PID::File-&gt;new(name =&gt; "lock.2");</code></pre><p>which may be checked like this:</p><pre><code>  &lt;do-something&gt; if $child1-&gt;alive();</code></pre><p>and should be released manually:</p><pre><code>  $child1-&gt;release();</code></pre><h2>DESCRIPTION</h2>
<p>This Perl module is useful for writers of daemons and other processes that need to tell whether they are already running, in order to prevent multiple process instances. The module accomplishes this via *nix-style <i>pidfiles</i>, which are files that store a process identifier.</p>
<p>The module provides two interfaces: 1) a simple call, and 2) an object-oriented interface</p> <h2>Simple Interface</h2>
<p>The simple interface consists of a call as indicated in the first example of the <b>Synopsis</b> section above. This approach avoids causing race conditions whereby one instance of a daemon could read the <i>pidfile</i> after a previous instance has read it but before it has had a chance to write to it.</p> <h3>running [hash[-ref]]</h3>
<p>The parameter signature for this function is identical to that of the <i>-&gt;</i><b><i>new()</i></b> method described below in the <b>OO Interface</b> section of this document. The method's return value is the same as that of <i>-&gt;</i><b><i>alive()</i></b><i></i>.</p> <h2>OO Interface</h2>
<p>The following methods are provided:</p> <h3>new [hash[-ref]]</h3>
<p>This method is used to create an instance object. It automatically calls the <i>-&gt;</i><b><i>file()</i></b> method described below and receives the same paramters. For a listing of valid keys in this hash please refer to the aforementioned method documentation below.</p>
<p>In addition to the above, the following constitute valid keys:</p>
<dl> 
<dt><i>verify</i> = 1 | string</dt> 
<dd>This parameter implements the second solution outlined in the WARNING section of this document and is used to verify that an existing <i>pidfile</i> correctly represents a live process other than the current. If set to a string, it will be interpreted as a <i>regular expression</i> and used to search within the name of the running process. Alternatively, a 1 may be passed: For Linux/FreeBSD, this indicates that the value of <i>$0</i><i></i> will be used (stripped of its full path); for Cygwin, <i>$^X</i> (stripped of path and extension) will be used. <p>If the parameter is not passed, no verification will take place. Please note that verification will only work for the operating systems listed below and that the OS will be auto-sensed. See also DEPENDENCIES section below.</p> <p>Supported platforms: Linux, FreeBSD, Cygwin</p> </dd> 
<dt><i>debug</i></dt> 
<dd>Any non-zero value turns debugging output on. Additionally, if a string is passed containing the character <b>M</b>, the module name will be prefixed to the debugging output.</dd>
</dl> <h3>file [hash[-ref]]</h3>
<p>Use this method to set the path of the <i>pidfile</i>. The method receives an optional hash (or hash reference) with the keys listed below, from which it makes a path of the format: <i>$dir</i><i>/$name.pid</i>.</p>
<dl> 
<dt><i>dir</i></dt> 
<dd>Specifies the directory to place the pid file. If left unspecified, defaults to <i>/var/run</i>.</dd> 
<dt><i>name</i></dt> 
<dd>Indicates the name of the current process. When not specified, defaults to <i>basename($0)</i>.</dd>
</dl> <h3>alive</h3>
<p>Returns true when the process is already running. Please note that this call must be made *after* daemonisation i.e. subsequent to the call to <b>fork()</b>. If the <b>verify</b> flag was set during the instance creation, the process id is verified, alternatively the flag may be passed directly to this method.</p> <h3>touch</h3>
<p>Causes for the current process id to be written to the <i>pidfile</i>.</p> <h3>release</h3>
<p>This method is used to delete the <i>pidfile</i> and is automatically called by DESTROY method. It should thus be unnecessary to call it directly.</p> <h3>locktime [hash[-ref]]</h3>
<p>This method returns the <i>mtime</i> of the <i>pidfile</i>.</p> <h2>AUTHOR</h2>
<p>Erick Calder &lt;ecalder@cpan.org&gt;</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>1k thx to Steven Haryanto &lt;steven@haryan.to&gt; whose package (Proc::RID_File) inspired this implementation.</p>
<p>Our gratitude also to Alan Ferrency &lt;alan@pair.com&gt; for fingering the boot-up problem and suggesting possible solutions.</p> <h2>DEPENDENCIES</h2>
<p>For Linux, FreeBSD and Cygwin, support of the <i>verify</i> option requires availability of the <b>ps</b> utility. For Linux/FreeBSD This is typically found in the <b>procps</b> package. Cygwin users need to run version 1.5.20 or later for this to work.</p> <h2>WARNING</h2>
<p>This module may prevent daemons from starting at system boot time. The problem occurs because the process id written to the <i>pidfile</i> by an instance of the daemon may coincidentally be reused by another process after a system restart, thus making the daemon think it's already running.</p>
<p>Some ideas on how to fix this problem are catalogued below, but unfortunately, no platform-independent solutions have yet been gleaned.</p>
<dl> 
<dt>- leaving the <i>pidfile</i> open for the duration of the daemon's life</dt> 
 
<dt>- checking a &quot;ps&quot; to make sure the pid is what one expects (current implementation)</dt> 
 
<dt>- looking at /proc/$PID/stat for a process name</dt> 
 
<dt>- check mtime of the pidfile versus uptime; don't trust old pidfiles</dt> 
 
<dt>- try to get the script to nuke its pidfile when it exits (this is vulnerable to hardware resets and hard reboots)</dt> 
 
<dt>- try to nuke the pidfile at boot time before the script runs; this solution suffers from a race condition wherein two instances read the <i>pidfile</i> before one manages to lock it, thus allowing two instances to run simultaneously.</dt> 

</dl> <h2>SUPPORT</h2>
<p>For help and thank you notes, e-mail the author directly. To report a bug, submit a patch or add to our wishlist please visit the CPAN bug manager at: <i>http://rt.cpan.org</i></p> <h2>AVAILABILITY</h2>
<p>The latest version of the tarball, RPM and SRPM may always be found at: <i>http://perl.arix.com/</i> Additionally the module is available from CPAN.</p> <h2>LICENCE</h2>
<p>This utility is free and distributed under GPL, the Gnu Public License. A copy of this license was included in a file called LICENSE. If for some reason, this file was not included, please see <i>http://www.gnu.org/licenses/</i> to obtain a copy of this license.</p>
<p>$Id: File.pm,v 1.16 2004-04-08 02:27:25 ekkis Exp $</p>

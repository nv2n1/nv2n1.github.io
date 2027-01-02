---
title: "Net::OpenSSH::OSTracer(3)"
name: "net-openssh-ostracer"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-openssh-ostracer/"
description: "Net::OpenSSH::OSTracer – trace ssh master process at the OS level"
---

<p>Net::OpenSSH::OSTracer – trace ssh master process at the OS level</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::OpenSSH;
    $Net::OpenSSH::debug |= 512;
    Net::OpenSSH-&gt;new($host)-&gt;system("echo hello world");
    system "less /tmp/net_openssh_master.*.strace";</code></pre><h2>DESCRIPTION</h2>
<p>This is a Net::OpenSSH helper module that allows you to trace the master &quot;ssh&quot; process at the operating system level using the proper utility available in your system (e.g., &quot;strace&quot;, &quot;truss&quot;, &quot;ktruss&quot;, &quot;tusc&quot;, etc.).</p>
<p>This feature can be used when debugging your programs or to report bugs on the module.</p>
<p>It is enabled setting the flag 512 on the $Net::OpenSSH::debug variable:</p>

<pre>  $Net::OpenSSH::debug |= 512;
</pre>
<p>By default the output files of the tracer are saved as &quot;/tmp/net_openssh_master.$pid.$tracer_type&quot;.</p>
<p>Also, the output send by the tracer to stdout/stderr is saved as &quot;/tmp/net_openssh_master.$pid.txt&quot;.</p>
<p>The module can be configured through the following global variables:</p>
<dl> 
<dt>$Net::OpenSSH::OSTracer::type</dt> 
<dd>By default, the module decides which tracer to use in base to the operating system name. This variable allows one to select a different tracer. <p>Currently accepted types are: &quot;strace&quot; (Linux), &quot;ktrace&quot; (*BSD), &quot;tusc&quot; (HP-UX) and &quot;truss&quot; (Solaris and AIX).</p> </dd> 
<dt>$Net::OpenSSH::OSTracer::cmd</dt> 
<dd>Command to execute for tracing the &quot;ssh&quot; process. <p>By default, it infers it from the tracer type selected.</p> </dd> 
<dt>$Net::OpenSSH::OSTracer::output</dt> 
<dd>Basename for the destination file. The PID of the &quot;ssh&quot; process and the tracer type will be appended.</dd> 
<dt>$Net::OpenSSH::OSTracer::sudo</dt> 
<dd>This variable can be used to request the tracer to be run with &quot;sudo&quot; (some operating systems as for example Ubuntu, do not allow one to attach tracers, even to your own processes, unless you do it as root). <p>The variable has to be set with the path of the &quot;sudo&quot; binary. For instance:</p>  <pre>  $Net::OpenSSH::OSTracer::sudo = '/usr/bin/sudo';
    </pre> <p>If you need to pass a password to &quot;sudo&quot;, set the environment variable &quot;SUDO_ASKPASS&quot;. For instance:</p>  <pre>  SUDO_ASKPASS=/usr/bin/ssh-askpass
    </pre> </dd> 
<dt>$Net::OpenSSH::OSTracer::delay</dt> 
<dd>This variable can be used to delay the &quot;ssh&quot; execution so that the tracer can attach the process first. This is specially handy when using &quot;sudo&quot; with a password.</dd>
</dl> <h2>BUGS</h2>
<p>This module has not been tested under all the operating systems is says to support.</p>
<p>If you find any problem, just report it, please!</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2012 by Salvador Fandiño (sfandino@yahoo.com)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.0 or, at your option, any later version of Perl 5 you may have available.</p>

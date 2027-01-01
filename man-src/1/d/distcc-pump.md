---
title: "distcc-pump(1)"
name: "distcc-pump"
section: "1"
letter: "d"
url: "/docs/linux/man/1-distcc-pump/"
description: "distcc-pump – accelerate remote compilation with distcc"
---

<p>distcc-pump – accelerate remote compilation with distcc</p> <h2>SYNOPSIS</h2>
<p>distcc-pump BUILD-COMMAND [ARGS] ...</p><p>eval ` distcc-pump --startup `; BUILD-COMMAND [ARGS] ... ; distcc-pump --shutdown</p><h2>DESCRIPTION</h2>
<p><b>distcc-pump</b> is part of distcc. It is used for distcc's pump mode. Distcc's pump mode accelerates remote compilation with distcc by also distributing preprocessing to the servers.</p>
<p>For a detailed description of pump mode, including most notably some <b>important restrictions,</b> see the <b><a href="/docs/linux/man/1-distcc/">distcc</a>(1)</b> man page, in particular the <b>HOW PUMP-MODE WORKS</b> section and the <b>RESTRICTIONS ON PUMP MODE</b> section.</p>
<p>The simplest usage is the form</p>
<p><b>distcc-pump</b> <i>COMMAND [ARG]</i> ...</p><p>This will start an include server for distcc's &quot;pump&quot; mode; optionally run <b>lsdistcc</b> to compute the distcc host list; set some auxiliary environment variables; change PATH to use the distcc client in the same directory as the &quot;distcc-pump&quot; script; execute <i>COMMAND</i> with the specified <i>ARG(s)</i> ; and then shut down the include server. The <i>COMMAND</i> is typically a parallel build command, such as &quot;make -j80&quot;, that will do many concurrent invocations of distcc.</p><p>An alternative way of invoking <b>distcc-pump</b> is to explicitly invoke &quot;distcc-pump --startup&quot; to start the include server and &quot;distcc-pump --shutdown&quot; to stop the include server. The &quot;distcc-pump --startup&quot; command will start up the include server, and will print out some environment variable settings. These environment variables are used to communicate between the pump-mode &quot;distcc&quot; client and the include server, and to communicate between &quot;distcc-pump --startup&quot; and &quot;distcc-pump --shutdown&quot;. The caller of &quot;distcc-pump --startup&quot; is responsible for setting those environment variables before invoking &quot;distcc&quot; or &quot;distcc-pump --shutdown&quot;.</p>
<p>For example:</p>
<p>eval `distcc-pump --startup`
<br/>
make -j80
<br/>
distcc-pump --shutdown</p>
<p>Note that distcc's pump-mode assumes that sources files will not be <br/> modified during the lifetime of the include server, so modifying source files during a build may cause inconsistent results.</p> <h2>INVOKING LSDISTCC</h2>
<p>When invoked in either the simple &quot; <b>distcc-pump</b> <i>COMMAND [ARG]</i> ... &quot; form, or as &quot; <b>distcc-pump --startup</b> &quot;, the <b>distcc-pump</b> script will invoke <b>lsdistcc</b> whenever DISTCC_POTENTIAL_HOSTS is set and DISTCC_HOSTS isn't. It will pass the value of DISTCC_POTENTIAL_HOSTS to <b>lsdistcc</b> and use the output of <b>lsdistcc</b> to set DISTCC_HOSTS.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Displays summary instructions.</dd> 
<dt><b>--startup</b></dt> 
<dd>Starts an include server, and outputs the environment variable settings needed for <b><a href="/docs/linux/man/1-distcc/">distcc</a>(1)</b> or <b>distcc-pump --shutdown</b> to access it.</dd> 
<dt><b>--shutdown</b></dt> 
<dd>Shuts down an include server started up by <b>distcc-pump --startup.</b></dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables are all optional.</p>
<dl> 
<dt><b>DISTCC_LOCATION</b></dt> 
<dd>The location of the distcc bin directory, which is normally inferred from the link-resolved dirname of argv[0]. If this location is in fact the bin directory inside an installation (as will be the case when the pump script in the installation executes), then Python executables and distcc itself will be retrieved from the parent directory of the location.</dd> 
<dt><b>DISTCC_MAX_DISCREPANCY</b></dt> 
<dd>see the <b><a href="/docs/linux/man/1-distcc/">distcc</a>(1)</b> man page.</dd> 
<dt><b>DISTCC_POTENTIAL_HOSTS</b></dt> 
<dd>The distcc servers that will be queried by lsdistcc in order to produce a value for DISTCC_HOSTS. This value may be unset or null. In such cases, lsdistcc will not be invoked, and distcc will use DISTCC_HOSTS or the distcc hosts configuration file, as described in the &quot;Host Specifications&quot; section of <b><a href="/docs/linux/man/1-distcc/">distcc</a>(1).</b></dd> 
<dt><b>DISTCC_HOSTS</b></dt> 
<dd>This variable is passed through to distcc but only if DISTCC_POTENTIAL_HOSTS is not set.</dd> 
<dt><b>LSDISTCC_ARGS</b></dt> 
<dd>Extra arguments to pass to lsdistcc. See <b>lsdistcc --help</b> for more details.</dd> 
<dt><b>INCLUDE_SERVER_ARGS</b></dt> 
<dd>Extra arguments to pass to the include server.</dd> 
<dt><b>PYTHONOPTIMIZE</b></dt> 
<dd>If set to &quot;&quot;, then Python optimization is disabled.</dd>
</dl> <h2>EXAMPLE</h2>
<p><b>distcc-pump make -j20</b></p> <h2>BUGS</h2>
<p>If you think you have found a distcc bug, please see the file <i>reporting-bugs.txt</i> in the documentation directory for information on how to report it.</p> <h2>AUTHORS</h2>
<p>The distcc-pump script and distcc's pump mode were written by Nils Klarlund, Manos Renieris, Fergus Henderson, and Craig Silverstein. Please report bugs to &lt;distcc@lists.samba.org&gt;.</p> <h2>LICENCE</h2>
<p><b>distcc-pump</b> is part of distcc. You are free to use distcc. distcc (including this manual) may be copied, modified or distributed only under the terms of the GNU General Public Licence version 2 or later. distcc comes with absolutely no warranty. A copy of the GPL is included in the file COPYING.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-distcc/">distcc</a></b>(1), <b><a href="/docs/linux/man/1-distccd/">distccd</a></b>(1), <b><a href="/docs/linux/man/1-include_server/">include_server</a></b>(1), <b><a href="/docs/linux/man/1-gcc/">gcc</a></b>(1), and <b><a href="/docs/linux/man/1-make/">make</a></b>(1)</p>

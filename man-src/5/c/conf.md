---
title: "conf(5)"
name: "conf"
section: "5"
letter: "c"
url: "/docs/linux/man/5-conf/"
description: "conf – LAM node process schema"
---

<p>conf – LAM node process schema</p> <h2>DESCRIPTION</h2>
<p>Most LAM/MPI used can disregard this page.</p>
<p>A process schema lists the system processes that will constitute the LAM environment on a particular node. LAM developers will find process schemata very useful for debugging and for generating custom systems.</p>
<p>Separate default configurations files are normally used for booting either the single-daemon version (conf.lam) or the external-servers version (conf.otb). The single-daemon version is used by default. The external-servers version is typically used by LAM developers when debugging LAM services. The <i>-c</i> option to hboot(1) specifies the file name of a custom process schema. This capability is not available with lamboot(1).</p>
<p>Application programs can be booted with the LAM environment by including the program name in the process schema.</p> <h2>STRUCTURE AND SYNTAX</h2>
<p>The process schema grammar defines three types of statements: comments, processes, and options.</p>
<p>Comments begin with # and terminate with a newline.</p>
<p>Process statements consist of a filename, command line arguments, and possibly options local to the process. The command line arguments are passed to the process when it is started. The process options are used by the booting tools before starting the process.</p>
<p>Filenames may include application programs and any of the system processes listed below.</p>
<dl> 
<dt>bforward</dt> 
<dd>bufferd helper, forwards remote messages.</dd> 
<dt>bufferd</dt> 
<dd>creates, kills, sweeps, and states buffers.</dd> 
<dt>dli_inet</dt> 
<dd>sends data on network connections.</dd> 
<dt>dlo_inet</dt> 
<dd>receives data from network connections.</dd> 
<dt>echod</dt> 
<dd>echoes messages; can be used to test nodes and links.</dd> 
<dt>filed</dt> 
<dd>serves file access.</dd> 
<dt>flatd</dt> 
<dd>provides symbolic access to node memory.</dd> 
<dt>iod</dt> 
<dd>handles stdio data of processes.</dd> 
<dt>kenyad</dt> 
<dd>controls and monitors processes.</dd> 
<dt>kernel</dt> 
<dd>coordinates message passing.</dd> 
<dt>lamd</dt> 
<dd>single-daemon version of all servers excluding ledd and mtvd.</dd> 
<dt>ledd</dt> 
<dd>controls LEDs.</dd> 
<dt>loadd</dt> 
<dd>loads executable files onto nodes.</dd> 
<dt>mtvd</dt> 
<dd>controls a pixel map display.</dd> 
<dt>router</dt> 
<dd>maintains routing tables.</dd> 
<dt>traced</dt> 
<dd>collects and transports trace data.</dd>
</dl>
<p>Processes are started in the order given in the process schema, and for LAM, the order is important. The kernel must be first.</p>
<p>Process options are placed inside braces {} following the command line arguments. Process options consist of a keyword followed by an assigned value in parentheses. Options that are not explicitly given have default settings. Options inside braces in process statements apply only to that process. Options outside process statements apply to all processes that appear later in the process schema, unless locally overridden. All the options are listed below:</p>
<dl> 
<dt>inet_topo</dt> 
<dd>a string of dli_inet or lamd options, global only, default null</dd> 
<dt>rtr_topo</dt> 
<dd>a string of router options, global only, default null</dd> 
<dt>delay</dt> 
<dd>waiting time in seconds after process boot, default 0</dd>
</dl>
<p>The inet_topo and rtr_topo options can be overridden from the command line of hboot(1) using the -I and -R options respectively.</p> <h2>EXAMPLES</h2>
<p>Following are example process schemata. The first file is used for an OTB node in LAM.</p>

<pre>##
## typical LAM process schemata
##
lamd $inet_topo</pre>
<p>The second file is used by LAM developers to control each server as an independent process, typically during debugging.</p>

<pre>##
## external-servers LAM process schemata
##
##
## The kernel is listed first.
##
kernel $delay
##
## daemons
##
router
kenyad
dli_inet $inet_topo
dlo_inet
bufferd
bforward
loadd
echod
flatd
filed
traced
iod</pre> <h2>FILES</h2>
<dl> 
<dt>$LAMHOME/etc/lam-conf.lamd</dt> 
<dd>default LAM node process schema, where $LAMHOME is the installation directory</dd> 
<dt>$LAMHOME/etc/lam-conf.separate</dt> 
<dd>example external-servers node process schema used when debugging LAM</dd>
</dl> <h2>SEE ALSO</h2>
<p>hboot(1)</p>

---
title: "lamwipe(1)"
name: "lamwipe"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lamwipe/"
description: "lamwipe – Shutdown LAM."
---

<p>lamwipe – Shutdown LAM.</p> <h2>SYNOPSIS</h2>
<pre><code>lamwipe [-b] [-d] [-h] [-v] [-nn] [-np] [-n #] [-prefix /lam/install/path] [-prefix /lam/install/path/] [-sessionprefix value] [-sessionsuffix value] [-withlamprefixpath value] [-ssi key value] [bhost]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b></dt> 
<dd>Assume local and remote shell are the same. This means that only one remote shell invocation is used to each node. If <b>-b</b> is not used, two remote shell invocations are used to each node.</dd> 
<dt><b>-d</b></dt> 
<dd>Turn on debugging mode. This implies -v.</dd> 
<dt><b>-h</b></dt> 
<dd>Print the command help menu.</dd> 
<dt><b>-n #</b></dt> 
<dd>Lamwipe only the first # nodes.</dd> 
<dt><b>-prefix</b></dt> 
<dd>Use the LAM installation specified in /lam/install/path/</dd> 
<dt><b>-ssi key value</b></dt> 
<dd>Send arguments to various SSI modules. See the &quot;SSI&quot; section, below.</dd> 
<dt><b>-v</b></dt> 
<dd>Be verbose.</dd> 
<dt><b>-nn</b></dt> 
<dd>Don't add &quot;-n&quot; to the remote agent command line</dd> 
<dt><b>-np</b></dt> 
<dd>Do not force the execution of $HOME/.profile on remote hosts</dd> 
<dt><b>-session-prefix value</b></dt> 
<dd>Set the session prefix, overriding LAM_MPI_SESSION_PREFIX.</dd> 
<dt><b>-session-suffix value</b></dt> 
<dd>Set the session suffix, overriding LAM_MPI_SESSION_SUFFIX.</dd> 
<dt><b>-withlamprefixpath value</b></dt> 
<dd>Override the internal installation path. For internal use only, do not use unless you know what you are doing.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This command has been deprecated in favor of the <i>lamhalt</i> command. <i>lamwipe</i> should only be necessary if <i>lamhalt</i> fails and is unable to clean up the LAM run-time environment properly. The <i>lamwipe</i> tool terminates the LAM software on each of the machines specified in the boot schema, <i>bhost</i>. <i>lamwipe</i> is the topology tool that terminates LAM on the UNIX(tm) nodes of a multicomputer system. It invokes tkill(1) on each machine. See tkill(1) for a description of how LAM is terminated on each node.</p>
<p>The <i>bhost</i> file is a LAM boot schema written in the host file syntax. CPU counts in the boot schema are ignored by <i>lamwipe</i>. See bhost(5). Instead of the command line, a boot schema can be specified in the LAMBHOST environment variable. Otherwise a default file, bhost.def, is used. LAM searches for <i>bhost</i> first in the local directory and then in the installation directory under etc/.</p>
<p><i>lamwipe</i> does not quit if a particular remote node cannot be reached or if tkill(1) fails on any node. A message is printed if either of these failures occur, in which case the user should investigate the cause of failure and, if necessary, terminate LAM by manually executing tkill(1) on the problem node(s). In extreme cases, the user may have to terminate individual LAM processes with <a href="/docs/linux/man/1-kill/">kill</a>(1).</p>
<p><i>lamwipe</i> will terminate after a limited number of nodes if the <i>-n</i> option is given. This is mainly intended for use by lamboot(1), which invokes <i>lamwipe</i> when a boot does not successfully complete.</p> <h3>SSI (System Services Interface)</h3>
<p>The <i>-ssi</i> switch allows the passing of parameters to various SSI modules. LAM's SSI modules are described in detail in lamssi(7). SSI modules have direct impact on MPI programs because they allow tunable parameters to be set at run time (such as which boot device driver to use, what parameters to pass to that driver, etc.).</p>
<p>The <i>-ssi</i> switch takes two arguments: <i>key</i> and <i>value</i>. The <i>key</i> argument generally specifies which SSI module will receive the value. For example, the <i>key</i> &quot;boot&quot; is used to select which RPI to be used for starting processes on remote nodes. The <i>value</i> argument is the value that is passed. For example:</p>
<dl> 
<dt>lamboot -ssi boot tm</dt> 
<dd>Tells LAM to use the &quot;tm&quot; boot module for native launching in PBSPro / OpenPBS environments (the tm boot module does not require a boot schema).</dd> 
<dt>lamboot -ssi boot rsh -ssi rsh_agent &quot;ssh -x&quot; boot_file</dt> 
<dd>Tells LAM to use the &quot;rsh&quot; boot module, and tells the rsh module to use &quot;ssh -x&quot; as the specific agent to launch executables on remote nodes.</dd>
</dl>
<p>And so on. LAM's boot SSI modules are described in lamssi_boot(7).</p>
<p>The <i>-ssi</i> switch can be used multiple times to specify different <i>key</i> and/or <i>value</i> arguments. If the same <i>key</i> is specified more than once, the <i>value</i>s are concatenated with a comma (&quot;,&quot;) separating them.</p>
<p>Note that the <i>-ssi</i> switch is simply a shortcut for setting environment variables. The same effect may be accomplished by setting corresponding environment variables before running <i>lamwipe</i>. The form of the environment variables that LAM sets are: <i>LAM_MPI_SSI_key=value</i>.</p>
<p>Note that the <i>-ssi</i> switch overrides any previously set environment variables. Also note that unknown <i>key</i> arguments are still set as environment variable -- they are not checked (by <i>lamwipe</i>) for correctness. Illegal or incorrect <i>value</i> arguments may or may not be reported -- it depends on the specific SSI module.</p> <h3>Remote Executable Invocation</h3>
<p>All tweakable aspects of launching executables on remote nodes during <i>lamwipe</i> are discussed in lamssi(7) and lamssi_boot(7). Topics include (but are not limited to): discovery of remote shell, run-time overrides of the agent use to launch remote executables (e.g., rsh and ssh), etc.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>lamwipe -v mynodes</dt> 
<dd>Shutdown LAM on the machines described in the boot schema, <i>mynodes</i>. Report about important steps as they are done.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>laminstalldir/etc/lam-bhost.def</dt> 
<dd>default boot schema file, where &quot;laminstalldir&quot; is the directory where LAM/MPI was installed.</dd>
</dl> <h2>SEE ALSO</h2>
<p>recon(1), lamboot(1), tkill(1), bhost(5), lam-helpfile(5), lamssi(7), lamssi_boot(7)</p>

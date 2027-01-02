---
title: "recon(1)"
name: "recon"
section: "1"
letter: "r"
url: "/docs/linux/man/1-recon/"
description: "recon – Check if LAM can be started."
---

<p>recon – Check if LAM can be started.</p> <h2>SYNOPSIS</h2>
<pre><code>recon [-a] [-b] [-d] [-h] [-v] [-nn] [-np] [-ssi key value] [bhost]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Report all host errors.</dd> 
<dt><b>-b</b></dt> 
<dd>Assume local and remote shell are the same. This means that only one remote shell invocation is used to each node. If <b>-b</b> is not used, two remote shell invocations are used to each node.</dd> 
<dt><b>-d</b></dt> 
<dd>Turn on debugging.</dd> 
<dt><b>-h</b></dt> 
<dd>Print the command help menu.</dd> 
<dt><b>-ssi key value</b></dt> 
<dd>Send arguments to various SSI modules. See the &quot;SSI&quot; section, below.</dd> 
<dt><b>-v</b></dt> 
<dd>Be verbose.</dd> 
<dt><b>-nn</b></dt> 
<dd>Don't add &quot;-n&quot; to the remote agent command line</dd> 
<dt><b>-np</b></dt> 
<dd>Do not force the execution of $HOME/.profile on remote hosts</dd>
</dl> <h2>DESCRIPTION</h2>
<p>In order for LAM to be started on a remote UNIX machine, several requirements have to be fulfilled:</p>
<dl> 
<dt>1)</dt> 
<dd>The machine must be reachable via the network.</dd> 
<dt>2)</dt> 
<dd>The user must be able to remotely execute on the machine with the default remote shell program that was chosen when LAM was configured. This is usually <a href="/docs/linux/man/1-rsh/">rsh</a>(1), but any remote shell program is acceptable (such as <a href="/docs/linux/man/1-ssh/">ssh</a>(1), etc.). Note that remote host permission must be configured such that the remote shell program will not ask for a password when a command is invoked on remote host.</dd> 
<dt>3)</dt> 
<dd>The remote user's shell must have a search path that will locate LAM executables.</dd> 
<dt>4)</dt> 
<dd>The remote shell's startup file must not print anything to standard error when invoked non-interactively.</dd>
</dl>
<p>If any of these requirements is not met for any machine declared in <i>bhost</i>, LAM will not be able to start. By running <i>recon</i> first, the user will be able to quickly identify and correct problems in the setup that would inhibit LAM from starting.</p>
<p>The local machine where <i>recon</i> is invoked must be one of the machines specified in <i>bhost</i>.</p>
<p>The <i>bhost</i> file is a LAM boot schema written in the host file syntax. See bhost(5). Instead of the command line, a boot schema can be specified in the LAMBHOST environment variable. Otherwise a default file, bhost.def, is used. LAM seaches for <i>bhost</i> first in the local directory and then in the installation directory under etc/.</p>
<p><i>recon</i> tests each machine defined in <i>bhost</i> by attempting to execute on it the tkill(1) command using its &quot;pretend&quot; option (no action is taken). This test, if successful, indicates that all the requirements listed above are met, and thus LAM can be started on the machine. If the attempt is successful, the next machine is checked. In case the attempt fails, a descriptive error message is displayed and <i>recon</i> stops unless the <i>-a</i> option is used, in which case <i>recon</i> continues checking the remaining machines.</p>
<p>If <i>recon</i> takes a long time to finish successfully, this will be a good indication to the user that the LAM system to be started has slow communication links or heavily loaded machines, and it might be preferable to exclude or replace some of the machines in the system.</p> <h3>SSI (System Services Interface)</h3>
<p>The <i>-ssi</i> switch allows the passing of parameters to various SSI modules. LAM's SSI modules are described in detail in lamssi(7). SSI modules have direct impact on MPI programs because they allow tunable parameters to be set at run time (such as which boot device driver to use, what parameters to pass to that driver, etc.).</p>
<p>The <i>-ssi</i> switch takes two arguments: <i>key</i> and <i>value</i>. The <i>key</i> argument generally specifies which SSI module will receive the value. For example, the <i>key</i> &quot;boot&quot; is used to select which RPI to be used for starting processes on remote nodes. The <i>value</i> argument is the value that is passed. For example:</p>
<dl> 
<dt>recon -ssi boot tm</dt> 
<dd>Tells LAM to use the &quot;tm&quot; boot module for native launching in PBSPro / OpenPBS environments (the tm boot module does not require a boot schema).</dd> 
<dt>recon -ssi boot rsh -ssi rsh_agent &quot;ssh -x&quot; boot_file</dt> 
<dd>Tells LAM to use the &quot;rsh&quot; boot module, and tells the rsh module to use &quot;ssh -x&quot; as the specific agent to launch executables on remote nodes.</dd>
</dl>
<p>And so on. LAM's boot SSI modules are described in lamssi_boot(7). This page should be consulted for specific actions that are taken by, and how to tweak the run-time behavior of each boot module.</p>
<p>The <i>-ssi</i> switch can be used multiple times to specify different <i>key</i> and/or <i>value</i> arguments. If the same <i>key</i> is specified more than once, the <i>value</i>s are concatenated with a comma (&quot;,&quot;) separating them.</p>
<p>Note that the <i>-ssi</i> switch is simply a shortcut for setting environment variables. The same effect may be accomplished by setting corresponding environment variables before running <i>lamboot</i>. The form of the environment variables that LAM sets are: <i>LAM_MPI_SSI_key=value</i>.</p>
<p>Note that the <i>-ssi</i> switch overrides any previously set environment variables. Also note that unknown <i>key</i> arguments are still set as environment variable -- they are not checked (by <i>lamwipe</i>) for correctness. Illegal or incorrect <i>value</i> arguments may or may not be reported -- it depends on the specific SSI module.</p> <h3>Remote Executable Invocation</h3>
<p>All tweakable aspects of launching executables on remote nodes during <i>recon</i> are discussed in lamssi(7) and lamssi_boot(7). Topics include (but are not limited to): discovery of remote shell, run-time overrides of the agent use to launch remote executables (e.g., rsh and ssh), etc.</p> <h2>FILES</h2>
<dl> 
<dt>laminstalldir/etc/lam-bhost.def</dt> 
<dd>default boot schema file, where &quot;laminstalldir&quot; is the directory where LAM/MPI was installed.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>recon -v mynodes</dt> 
<dd>Check if LAM can be started on all the UNIX machines described in the boot schema <i>mynodes</i>. Report about important steps as they are done.</dd> 
<dt>recon -v -a</dt> 
<dd>Check if LAM can be started on all the UNIX machines described in the default boot schema. Report about important steps as they are done. Check all the machines; do not stop after the first error message.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-rsh/">rsh</a>(1), tkill(1), bhost(5), lamboot(1), lamwipe(1), lam-helpfile(5), lamssi(7), lamssi_boot(7)</p>

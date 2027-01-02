---
title: "swtpm_bios(8)"
name: "swtpm_bios"
section: "8"
letter: "s"
url: "/docs/linux/man/8-swtpm_bios/"
description: "swtpm_bios – BIOS simulation tool for swtpm"
---

<p>swtpm_bios – BIOS simulation tool for swtpm</p> <h2>SYNOPSIS</h2>
<pre><code>swtpm_bios [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>swtpm_bios</b> is a tool that can send the commands to the TPM (<i>swtpm</i> program) that typically are used by the BIOS to initialize the TPM. The user can choose among several command line options to choose the state the TPM should be set to.</p>
<p>This command requires the environment variable <i>TCSD_USE_TCP_DEVICE</i> to be set for communication via TCP. Otherwise it will use the device set in the environment variable <i>TPM_DEVICE</i> or fall back to use <i>/dev/tpm0</i> to send the commands to. In TCP mode, the environment variable <i>TCSD_TCP_DEVICE_HOSTNAME</i> is used to indicate the host to send the commands to. By default <i>localhost</i> is assumed. The default TCP port is 6545 unless the environment variable <i>TCSD_TCP_DEVICE_PORT</i> indicates another port.</p>
<p>In case of success 0 will be returned. In case a TPM error was encountered the return code will be 128. In case of communication failure 255 is returned. In case the TPM needs to be reset to become activated, 129 will be returned.</p>
<p>This command will send the following sequence of commands to the TPM.</p>
<dl> 
<dt><b>TPM_Startup(chosen mode)</b> -- startup TPM</dt> 
 
<dt><b>TSC_PhysicalPresence(0x20)</b> -- PhysicalPresenceCMDEnable</dt> 
 
<dt><b>TSC_PhysicalPresence(0x08)</b> -- turn on physical presence</dt> 
 
<dt><b>TPM_GetCapability</b> -- get permanent flags</dt> 
 
<dt><b>TPM_PhysicalEnable</b> -- enable the TPM</dt> 
 
<dt><b>TPM_PhysicalSetDeactivated(0x0)</b> -- activate TPM</dt> 
 
<dt><b>TPM_ContinueSelfTest</b> -- continue self test</dt> 
 
<dt><b>TSC_PhysicalPresence(0x20)</b> -- PhysicalPresenceCMDEnable</dt> 
 
<dt><b>TSC_PhysicalPresence(0x14)</b> -- turn off physical presence &amp; lock it</dt> 

</dl>
<p>The following options are supported:</p>
<dl> 
<dt><b>--tpm-device &lt;device&gt;</b></dt> 
<dd>Use the given device rather than the default /dev/tpm0. This option overrides the TPM_DEVICE environment variable.</dd> 
<dt><b>--tcp &lt;server&gt;:&lt;port&gt;</b></dt> 
<dd>Connect to the given server and port; if no server is given, 127.0.0.1 is used; if port is not given, the default port 6545 is used.</dd> 
<dt><b>--unix &lt;path&gt;</b></dt> 
<dd>Connect to the given UnixIO path.</dd> 
<dt><b>-tpm2</b></dt> 
<dd>The device is a TPM 2.</dd> 
<dt><b>-c</b></dt> 
<dd>Send TPM_Startup(ST_CLEAR) (default). This instructs the TPM to start with clear state.</dd> 
<dt><b>-s</b></dt> 
<dd>Send TPM_Startup(ST_STATE). This instructs the TPM to start by restoring previously saved state.</dd> 
<dt><b>-d</b></dt> 
<dd>Send TPM_Startup(ST_DEACTIVATED). This instructs the TPM to start in deactivated mode. This option has no effect on a TPM 2.</dd> 
<dt><b>-n</b></dt> 
<dd>Don't send a TPM_Startup command.</dd> 
<dt><b>-o</b></dt> 
<dd>Only send the startup command and nothing else.</dd> 
<dt><b>-ea</b></dt> 
<dd>Make sure that the TPM is activated; if the TPM requires a reset, the program will exist and return a return code of 129.</dd> 
<dt><b>-cs</b></dt> 
<dd>Send a TPM_ContinueSelfTest command to a TPM 1.2 and a TPM2_IncrementalSelfTest command to a TPM 2.</dd> 
<dt><b>-u</b></dt> 
<dd>Give up physical presence on a TPM 1.2. In case of a TPM 2 set the platform hierarchy to a random password.</dd> 
<dt><b>-v</b></dt> 
<dd>Display version and exit.</dd> 
<dt><b>-h</b></dt> 
<dd>Display the help screen and exit.</dd>
</dl>  <h2>REPORTING BUGS</h2>
<p>Report bugs to Stefan Berger &lt;stefanb@linux.vnet.ibm.com&gt;</p>

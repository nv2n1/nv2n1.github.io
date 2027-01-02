---
title: "swupdate-ipc(1)"
name: "swupdate-ipc"
section: "1"
letter: "s"
url: "/docs/linux/man/1-swupdate-ipc/"
description: "ipc – SWUpdate IPC tool"
---

<p>ipc – SWUpdate IPC tool</p>
<p>swupdate-ipc sends a specific command to SWUpdate. The following commands are enabled:</p> <h2>AES</h2>
<p>send a new aes key to SWUpdate</p> <h2>SETVERSION</h2>
<p>sends a range of versions that can be accepted.</p> <h2>GETHAWKBIT</h2>
<p>return status of the connection to Hawkbit.</p> <h2>SENDTOHAWKBIT</h2>
<p>send data to the Hawkbit Server. A typical use case is acknowledgement for activation by an application or operator after a new software has been installed. The tool can forward the result for the activation to the hawkBit server.</p> <h2>SYSRESTART</h2>
<p>send a restart command after a network update</p> <h2>SYNOPSIS</h2>
<p>swupdate-ipc &lt;cmd&gt; [option]</p><p>Where cmd is one of the listed above.</p><h2>DESCRIPTION</h2> <dl> 
<dt><b>aes &lt;key&gt; &lt;ivt&gt;</b></dt> 
<dd>AES key to be used for decryption</dd> 
<dt><b>setversion &lt;min&gt; &lt;max&gt; &lt;current&gt;</b></dt> 
<dd>configure the accepted range of versions</dd> 
<dt><b>hawkbitcfg</b></dt> 
<dd>configuration for Hawkbit Module</dd>
</dl><dl> 
<dt><b>-h</b></dt> 
<dd>help</dd> 
<dt><b>-p</b></dt> 
<dd>allows one to set the polling time (in seconds)</dd> 
<dt><b>-e</b></dt> 
<dd>enable suricatta mode</dd> 
<dt><b>-d</b></dt> 
<dd>disable suricatta mode</dd>
</dl><dl> 
<dt><b>swupdate-sendtohawkbit &lt;action id&gt; &lt;status&gt; &lt;finished&gt; &lt;execution&gt; &lt;detail 1&gt; &lt;detail 2&gt; ..</b></dt> 
<dd>Send Acknowledge to Hawkbit server after an update if SWUpdate is set to wait for.</dd> 
<dt><b>sysrestart</b></dt> 
<dd>Used with SWU handler, allow one to perform a network restart</dd>
</dl><dl> 
<dt><b>-r</b></dt> 
<dd>optionally reboot the target after a successful update</dd> 
<dt><b>-w</b></dt> 
<dd>waits for a SWUpdate connection instead of exit with error</dd> 
<dt><b>-s</b><i> &lt;path&gt;</i></dt> 
<dd>path to progress IPC socket</dd>
</dl><h2>Copyright</h2>
<p>2013-2026, Stefano Babic</p>

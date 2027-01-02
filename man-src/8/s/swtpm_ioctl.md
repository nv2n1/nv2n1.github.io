---
title: "swtpm_ioctl(8)"
name: "swtpm_ioctl"
section: "8"
letter: "s"
url: "/docs/linux/man/8-swtpm_ioctl/"
description: "swtpm_ioctl – Utility for sending control commands to swtpm"
---

<p>swtpm_ioctl – Utility for sending control commands to swtpm</p> <h2>SYNOPSIS</h2>
<pre><code>swtpm_ioctl [COMMAND] [&lt;device&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>swtpm_ioctl</b> implements a client tool for controlling the <i>swtpm_cuse</i> and <i>swtpm</i> TPM software emulators, such as for example their initialization and shutdown. Once it has been initialized, TPM commands can be sent to it.</p>
<p>Note: The environment variable SWTPM_IOCTL_BUFFERSIZE can be set to the size for the buffer for state blob transfer to use. If it is not set, the <b>ioctl()</b> interface is used for transferring the state. This environment variable is primarily used for testing purposes.</p>
<p>The following commands are supported:</p>
<dl> 
<dt><b>--tpm-device &lt;device&gt;</b></dt> 
<dd>Use the given device. The full path to the character device must be provided, such as for example /dev/vtpm-200. <p>This option can be used instead of providing the device as the last parameter.</p> </dd> 
<dt><b>--tcp &lt;server&gt;:&lt;port&gt;</b></dt> 
<dd>Connect to the given server and port; if no server is given, 127.0.0.1 is used; if port is not given, the default port 6545 is used.</dd> 
<dt><b>--unix &lt;path&gt;</b></dt> 
<dd>Connect to the given UnixIO path.</dd> 
<dt><b>-c</b></dt> 
<dd>Get the capability flags indicating which commands are supported.</dd> 
<dt><b>-i</b></dt> 
<dd>Send a hardware initialization signal to the swtpm_cuse/swtpm. Volatile state previously written by the TPM will be read and the file automatically delete.</dd> 
<dt><b>-s</b></dt> 
<dd>Initiate a graceful shut down.</dd> 
<dt><b>--stop</b></dt> 
<dd>Stop the swtpm_cuse/swtpm. This does not shut it down. The <i>-i</i> command can again be sent to it. After a stop it is also possible to load TPM stateblobs into the TPM using the <i>--load</i> command.</dd> 
<dt><b>-e</b></dt> 
<dd>Get the tpmEstablished bit.</dd> 
<dt><b>-r locality</b></dt> 
<dd>Reset the tpmEstablished bit using the given locality. Only localities 3 and 4 work. This operation will not permanently change the locality that was previously set using the <i>-l</i> option.</dd> 
<dt><b>-l locality</b></dt> 
<dd>Set the locality for the subsequent TPM commands.</dd> 
<dt><b>-v</b></dt> 
<dd>Have the TPM write the volatile state to a file. Upon a TPM_Init (-i) the TPM state will be read and the TPM can then resume operation without further initialization.</dd> 
<dt><b>-C</b></dt> 
<dd>Cancel an ongoing TPM command.</dd> 
<dt><b>-h data</b></dt> 
<dd>Reset and extend PCR 17 with the hash of the given data. If data is the single character '-', then all data are read from stdin.</dd> 
<dt><b>--save &lt;TPM state blob name&gt; &lt;filename&gt; </b></dt> 
<dd>Save the TPM state blob into the given file. Valid TPM state blob names are 'permanent', 'volatile', and 'savestate'. <p>Note that this command can be executed at any time. However, to retrieve the latest volatile state, the <i>-v</i> command should have been run immediately before running this command. The savestate blob will only be returned if a TPM_SaveState command was executed in the TPM (TPM 1.2).</p> </dd> 
<dt><b>--load &lt;TPM state blob name&gt; &lt;filename&gt;</b></dt> 
<dd>Load the given TPM state blob from the given file. Valid TPM state blob names are 'permanent', 'volatile', and 'savestate'. <p>Note that this command can only be executed on a TPM that is shut down. To then start the TPM with the uploaded state, the <i>-i</i> command must be issued.</p> </dd> 
<dt><b>-g</b></dt> 
<dd>Get configuration flags that for example indicate which keys (file encryption or migration key) are in use by the TPM.</dd> 
<dt><b>--info &lt;flags&gt;</b></dt> 
<dd>Get information about the TPM implementation and its configuration in JSON format. The following values can be provided. All of the values can be or'ed (or added) together to get information about all of them in one query.</dd>
</dl> <ul> <li>0x1: information about the specification the TPM implementation followed</li> <li>0x2: information about the manufacturer, model and version of the TPM</li> <li>0x4: lists supported RSA and Camellia key sizes</li> <li>0x8: describes supported and enabled algorithms</li> <li>0x10: describes supported and enabled commands</li> <li>0x20: describes the active profile</li> <li>0x40: lists all built-in profiles</li> <li>0x80: describes supported attributes</li>
</ul> 
<dl> 
<dt><b>--lock-storage &lt;retries&gt;</b></dt> 
<dd>Lock the storage and retry a given number of times with 10ms delay in between. Locking the storage may be necessary to do after the state of the TPM has been migrated out and the lock on the storage has been released when the 'savestate' blob was received and now the storage should be locked again.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Start swtpm on port 10000 for the control port and emulate a TPM 1.2:</p>

<pre>   #&gt; swtpm socket --tpmstate dir=/tmp/myvtpm1 --log level=4 --ctrl type=tcp,port=10000 --server type=tcp,port=10001 --flags not-need-init
</pre>
<p>Get information about the TPM implementation in JSON:</p>

<pre>   #&gt; swtpm_ioctl --tcp :10000 --info 1
   {&quot;TPMSpecification&quot;:{&quot;family&quot;:&quot;1.2&quot;,&quot;level&quot;:2,&quot;revision&quot;:116}}
   #&gt; swtpm_ioctl --tcp :10000 --info 2
   {&quot;TPMAttributes&quot;:{&quot;manufacturer&quot;:&quot;id:00001014&quot;,&quot;version&quot;:&quot;id:00740001&quot;,&quot;model&quot;:&quot;swtpm&quot;}}
</pre>
<p>Shut down the swtpm</p>

<pre>   #&gt; swtpm_ioctl --tcp :10000 -s
</pre> <h2>SEE ALSO</h2>
<p><b>swtpm_cuse</b></p>

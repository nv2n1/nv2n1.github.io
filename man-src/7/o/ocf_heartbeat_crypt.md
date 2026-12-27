---
title: "ocf_heartbeat_crypt(7)"
name: "ocf_heartbeat_crypt"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_crypt/"
description: "ocf_heartbeat_crypt – LUKS/crypt resource agent"
---

<p>ocf_heartbeat_crypt – LUKS/crypt resource agent</p> <h2>SYNOPSIS</h2>
<pre><code>crypt [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This is a LUKS/crypt Resource Agent managing encrypted devices via <a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a>(8). The agent imposes limitations on device types supported: luks, luks[1..N].</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>encrypted_dev</b></p>
<p>Encrypted backing device, which should be defined by UUID, 36 characters including '-'s as reported by <a href="/docs/linux/man/8-blkid/">blkid</a>(8).</p><p>Although it can be defined as a block device path (e.g. /dev/sdh), the UUID should be preferred over the block device path to allow for the unique discovery of the crypt backing device given the volatile nature of /dev entries (e.g. /dev/sdh on one node may be /dev/sdg on another).</p>
<p>Only define as block device path if you know what you are doing.</p>
<p>(unique, required, string, no default)</p> <p><b>crypt_dev</b></p>
<p>Encrypted device name, no path. I.e. the one given in &quot;cryptsetup open name ...&quot;. The resulting block device path is /dev/mapper/name.</p><p>(unique, required, string, no default)</p> <p><b>key_file</b></p>
<p>Key file path containing the encryption passphrase (aka key; see <a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a>(8)). For LUKS, the passphrase as of the key_file parameter is used to decrypt a randomly selected key when the device was created.</p><p>(optional, string, no default)</p> <p><b>crypt_type</b></p>
<p>Encryption (device) type (e.g. &quot;luks&quot; or &quot;luks2&quot;).</p><p>This parameter affirms the encryption format as of the crypt metadata thus allowing for safety measures when starting the encrypted resource.</p>
<p>(optional, string, no default)</p> <p><b>force_stop</b></p>
<p>If processes or kernel threads are using the crypt device, it cannot be stopped. We will try to stop processes, first by sending TERM and then, if that doesn't help in seconds, using KILL. The <a href="/docs/linux/man/8-lsof/">lsof</a>(8) program is required to get the list of array users. Of course, the kernel threads cannot be stopped this way. If the processes are critical for data integrity, then set this parameter to false. Note that in that case the stop operation will fail and the node will be fenced.</p><p>(optional, boolean, default false)</p> <p><b>use_clevis</b></p>
<p>If LUKS volume is set up to unlock automatically using Tang/Clevis, then set this parameter to &quot;true&quot;. This has the side-effect of ignoring the &quot;key_file&quot; and &quot;crypt_type&quot; parameters.</p><p>(optional, boolean, default false)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 20s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 10s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 10s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a crypt resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_crypt ocf:heartbeat:crypt \
  params \
    encrypted_dev=<i>string</i> \
    crypt_dev=<i>string</i> \
  op monitor timeout=&quot;20s&quot; interval=&quot;10s&quot; depth=&quot;0&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a crypt resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_crypt ocf:heartbeat:crypt \
  encrypted_dev=<i>string</i> \
  crypt_dev=<i>string</i> \
  op monitor timeout=&quot;20s&quot; interval=&quot;10s&quot; OCF_CHECK_LEVEL=&quot;0&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>

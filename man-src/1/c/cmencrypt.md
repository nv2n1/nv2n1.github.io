---
title: "CMEncrypt(1)"
name: "cmencrypt"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmencrypt/"
description: "CMEncrypt – Send Encrypted Payload"
---

<p>CMEncrypt – Send Encrypted Payload</p>
 <h2>SYNOPSIS</h2>
<pre><code>CMEncrypt [options] [device] [device] [...]</code></pre><h2>DESCRIPTION</h2>
<p>Transmit a file over powerline using CM_ENCRYPTED_PAYLOAD messages. This program tests and demonstrates proper (or improper) message routing but does not support encrypted transmission. All payloads are sent unencrypted at this time.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>A</b><i> status</i></dt> 
<dd>The AVLN Status. This indicates the current association status and capabilities of the sending station. Permitted values are <b>0</b> through <b>255</b> but only value 0 through 5 and 8 are recognized by the firmware. Values may be entered in decimal, hexadecimal or binary format. Hexadecimal value are prefixed with &quot;<b>0x</b>&quot; or &quot;<b>0X</b>&quot;. Binary values are prefixed with &quot;<b>0b</b>&quot; or &quot;<b>0B</b>&quot;. The default is <b>0</b>.  </dd> 
<dt>-<b>f</b><i> file</i></dt> 
<dd>The name of the payload file. File content may be text or binary and forms the payload of one or more messages. Payloads are transmitted unencrypted when PID is 4 and PEKS is 15 which is default.  </dd> 
<dt>-<b>K </b><i>PEKS</i></dt> 
<dd>The Payload Encryption Key Select. This value indicates the key used to encrypt the payload. Permitted values are <b>0</b> through <b>15</b>. Values may be entered in decimal, hexadecimal or binary format. Hexadecimal value are prefixed with &quot;<b>0x</b>&quot; or &quot;<b>0X</b>&quot;. Binary values are prefixed with &quot;<b>0b</b>&quot; or &quot;<b>0B</b>&quot;.. The default is <b>15</b> for &quot;No Encryption&quot;.  </dd> 
<dt>-<b>P </b><i>PID</i></dt> 
<dd>The Protocol Identifier. This value detemines how the payload is interpreted by powerline devices. Permitted values are <b>0</b> through <b>4</b>. The default is <b>4</b> for &quot;HLE Protocol&quot;.  </dd> 
<dt>-<b>v</b></dt> 
<dd>Print incoming and outgoing Ethernet frames in hex dump format on stdout.  </dd> 
<dt>-<b>?</b>,--<b>help</b></dt> 
<dd>Print program help summary on stdout. This option takes precedence over other options on the command line.  </dd> 
<dt>-<b>?</b>,--<b>version</b></dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. Use this option when sending screen dumps to Atheros Technical Support so that they know exactly which version of the Linux Toolkit you are using.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>The Media Access Control (MAC) address of a remote host, not a powerline device. Addresses are 6 hexadecimal octets optionally separated by colon. For example, the addresses &quot;00b052000001&quot;, &quot;00:b0:52:00:00:01&quot; and &quot;00b052:000001&quot; are all valid and equivalent. For convenience, the symbolic address &quot;<b>local</b>&quot; resolves to &quot;00:b0:52:00:00:01&quot; and the symbolic addresses &quot;<b>all</b>&quot; and &quot;<b>broadcast</b>&quot; both resolve to &quot;ff:ff:ff:ff:ff:ff&quot;.  </dd>
</dl> <h2>INTERNALS</h2>
<p>This program lets the user specify some CM_ENCRYPTED_PAYLOAD fields but not others. The following are fields that the user cannot specify. The program automatically computes these values.</p>

<dl> 
<dt><b>PRN</b></dt> 
<dd>The Protocol Run Number. This is a random number used to distinguish between runs having the same protocol. This program uses the system time variable.  </dd> 
<dt><b>UUID</b></dt> 
<dd>The Universally Unique Identifier. This program uses the left-most 16 bytes of the SHA256 digest for the payload.  </dd>
</dl> <h2>REFERENCES</h2>
<p>Consult the <i>HomePlug AV Specification</i> or <i>Atheros Firmware Technical Reference Manual</i> for more information.</p>
 <h2>EXAMPLES</h2>
<p>The following example transmits file <b>myfile.txt</b> to host <b>00:85:73:00:94:01</b> in unecrypted format because that is the program default. The remote address is required and refers to the ultimate recipient, not the local device.</p>

<p> <br/> # CMEncrypt -f myfile.txt 00:85:73:00:94:01 The next example does the same but specifies the program defaults. Observe that operands can be expressed in decimal, binary or hexadecimal format.</p>

<p> <br/> # CMEncrypt -f myfile.txt -A 0 -P 0b0100 -K 0x0F 00:85:73:00:94:01</p>
 <h2>DISCLAIMER</h2>
<p>Atheros HomePlug AV Vendor Specific Management Message structure and content is proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information is not available. Qualcomm Atheros reserves the right to modify message structure or content in future firmware releases without any obligation to notify or compensate users of this program.</p>
 <h2>SEE ALSO</h2>
<p>None.</p>
 <h2>CREDITS</h2><p> Charles Maier</p>

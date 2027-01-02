---
title: "modpib(1)"
name: "modpib"
section: "1"
letter: "m"
url: "/docs/linux/man/1-modpib/"
description: "modpib – Qualcomm Atheros PIB File Editor"
---

<p>modpib – Qualcomm Atheros PIB File Editor</p>
 <h2>SYNOPSIS</h2>
<pre><code>modpib [options] filename</code></pre><h2>DESCRIPTION</h2>
<p>Change device identity parameters in a PIB file and update the checksum. Device identity parameters are the <b>MAC</b>, <b>DAK</b>, <b>NMK</b> and the <b>Manufacturer</b><b>, </b><b>Network</b> and <b>User</b> HFID. Collectively, they establish the device network identity.</p>

<p>This program is the safe way to edit identity parameters since only valid PIB files can be edited and only selected values changed. In addition, critical cross-parameter updates are automatically applied.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>AMP</b> man page for an overview and installation instructions.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>C </b><i>mode</i></dt> 
<dd>Set Central Coordinator Selection mode. Permitted values for <b>mode</b> are <b>0</b>=Auto, <b>1</b>=Never, <b>2</b>=Always, <b>3</b>=UserAssigned and <b>4</b>=Covert.  </dd> 
<dt>-<b>D </b><i>xx:xx:xx:xx:xx:xx:xx:xx:xx:xx:xx:xx:xx:xx:xx:xx</i></dt> 
<dd>The new Device Access Key (DAK). This key will replace the original DAK. Keys are 16 hex octet strings. Octets may be seperated by optional colons. The symbol <b>none</b>, <b>key1</b> or <b>key2</b> may be specified in place of a hexadecimal string, for convenience. Use program <b>hpavkey</b> to compute the DAK for a specific password, if required.  </dd> 
<dt>-<b>L </b><i>level</i></dt> 
<dd>Set security level. The security level is written into the PreferredNID. Level <b>0</b> enables pushbutton pairing. Level <b>1</b> disables it. The default secutity level is <b>0</b>.  </dd> 
<dt>-<b>M </b><i>xx:xx:xx:xx:xx:xx</i></dt> 
<dd>The new Media Access Control (MAC) address. This address will replace the original address, if specified. Addresses are 6 hex octet strings. Octets may be seperated by optional colons. Qualcomm Atheros powerline devices derive their MAC address from their PIB and each device on a network must have a unique address. To facilitate the assignement of unique addresses, substituting the word &quot;<b>auto</b>&quot;, &quot;<b>next</b>&quot; or &quot;<b>plus</b>&quot; will cause the original MAC address to be incremented before a new checksum is calculated. Successive uses of this option will continue to increment the stored address. You can inspect the stored MAC address with &quot;chkpib -v pibfile&quot;.  </dd> 
<dt>-<b>N </b><i>xx:xx:xx:xx:xx:xx:xx:xx:xx:xx:xx:xx:xx:xx:xx:xx</i></dt> 
<dd>The new Network Membership Key (NMK). This key will replace the original NMK, create a new <b>PreferredNID</b> and clear the <b>AVLNMembership</b> bit. Keys are 16 hex octets. Optionally, octets may be seperated colons. The symbol <b>key1</b> or <b>key2</b> can be specified in place of a hexadecimal string, for convenience. Use program <b>hpavkey</b> to compute the NMK from a specific password, if required.  </dd> 
<dt>-<b>P </b><i>filename</i></dt> 
<dd>The specified file is loaded from disk and written into the prescaler section of the PIB. This file must be in the format used by the Qualcomm Atheros Windows Device Manager, which is a two column file, each column consisting of 8 ASCII alpha-numeric characters. The first column corresponds to the array index value (00000000 through 00001155, decimal), and the second column is the value stored at that position in the prescaler array (00000000 through 000000ff, hexadecimal). The two columns may be separated by any whitespace characters when using this tool. However, for full compatibility with the Windows Device Manager it is advised to use a single space between the columns. The '#' character may also be used at the start of a line to denote a comment.  </dd> 
<dt>-<b>S </b><i>string</i></dt> 
<dd>The new manufacturing string. The maximum length is 63 characters.  </dd> 
<dt>-<b>T </b><i>string</i></dt> 
<dd>The new network name string. The maximum length is 63 character.  </dd> 
<dt>-<b>U </b><i>string</i></dt> 
<dd>The new username string. The maximum length is 63 characters.  </dd> 
<dt>-<b>q</b></dt> 
<dd>Enable quiet mode. This option has no effect at present.  </dd> 
<dt>-<b>v</b></dt> 
<dd>Print PIB identity parameters on stdout after changes have been applied. This option helps verify that changes have been applied correctly. It can also be used, without changes, to merely inspect existing parameters.  </dd> 
<dt>-<b>?</b>,--<b>help</b></dt> 
<dd>Print program help summary on stdout. This option takes precedence over other options on the command line.  </dd> 
<dt>-<b>!</b>,--<b>version</b></dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. Use this option when sending screen dumps to Qualcomm Atheros Technical Support so that they know exactly which version of the Linux Toolkit you are using.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>filename</i></dt> 
<dd>The name of the PIB file to be modified. No assumptions are made based on filename and no filename conventions are enforced.  </dd>
</dl> <h2>KEYS</h2>
<p>Encryption keys are long, tedious to type and prone to error. For convenience, symbolic names may be used to specify the key for options -<b>D</b> and -<b>N</b>. Symbolic name &quot;<b>none</b>&quot; translates to zeros. Symbolic name &quot;<b>key1</b>&quot; translates to the HomePlug AV compliant key for pass phrase &quot;HomePlugAV&quot;. Symbolic name &quot;key2&quot; translates to the HomePlug AV compliant key for pass phrase &quot;HomePlugAV0123&quot;. The actual key that is generated for <b>key1</b> or <b>key2</b> will differ depending on context.</p>
 <h2>EXAMPLES</h2>
<p>The following example replaces the MAC address in pib file <b>abc.pib</b> and computes a new checksum. The input file is over-written. A command like this one can be used to establish the start MAC address when downloading a series of PIBs.</p>

<p> <br/> # modpib -M 00:b0:52:DA:DA:FF abc.pib</p>

<p>The following example increments the MAC address in pib file <b>abc.pib</b> and computes a new checksum. The word <b>auto</b>, <b>next</b> or <b>plus</b>, in place of a MAC address, will increment the old address each time the command is executed. This command can be used to ensure that unique and consecutive MAC addresses are used each time a PIB is downloaded.</p>

<p> <br/> # modpib -M auto abc.pib</p>

<p>The following command updates pib file <b>abc.pib</b> with the DAK and NMK read from the device connected to <b>eth0</b>. In similar fashion, program <b>rkey</b> can be used to compute random key values from a keyfile.</p>

<p> <br/> # modpib -D $(int6kid -Di eth0) -N $(rkey secret.key -M) abc.pib</p>

<p>The following example displays the current value of keys and strings stored in pib file <b>abc.pib</b> because option <b>-v</b> is present. This can be used to verify PIB identity settings before or after an edit.</p>

<p> <br/> # modpib -v abc.pib <br/> PIB 4-4 15560 bytes <br/> MAC 00:B0:52:00:00:01 <br/> DAK 68:9F:07:4B:8B:02:75:A2:71:0B:0B:57:79:AD:16:30 (HomePlugAV) <br/> NMK 50:D3:E4:93:3F:85:5B:70:40:78:4D:F8:15:AA:8D:B7 (HomePlugAV) <br/> NID B0:F2:E6:95:66:6B:03 <br/> NET Qualcomm Atheros Enabled Network <br/> MFG Qualcomm Atheros HomePlug AV Device <br/> USR Qualcomm Atheros Enabled Product <br/> CCo Auto <br/> MDU N/A</p>
 <h2>DISCLAIMER</h2>
<p>PIB file structure and content is proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information is not available. Qualcomm Atheros reserves the right to modify PIB file structure or content in future firmware releases without any obligation to notify or compensate users of this program.</p>
 <h2>SEE ALSO</h2>
<p><b>chkpib</b>(7), <b>chkpib2</b>(7), <b>getpib</b>(7<b>),</b> <b>modpib</b>(<b>1</b>), <b>pib2xml</b>(<b>1</b>), <b>pibcomp</b>(<b>1</b>), <b>pibdump</b>(<b>1</b>), <b>setpib</b>(<b>1</b>), <b>xml2pib</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Nathaniel Houghton <br/> Charles Maier</p>

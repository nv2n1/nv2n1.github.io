---
title: "int6k(1)"
name: "int6k"
section: "1"
letter: "i"
url: "/docs/linux/man/1-int6k/"
description: "int6k – Qualcomm Atheros INT6x00 Powerline Device Manager"
---

<p>int6k – Qualcomm Atheros INT6x00 Powerline Device Manager</p>
 <h2>SYNOPSIS</h2>
<pre><code>int6k [options] [device] [device] [...]</code></pre><h2>DESCRIPTION</h2>
<p>This version of the Qualcomm Atheros Device Manager for Linux performs basic operations on Atheros INT6x00 devices using the raw Ethernet protocol described in the Qualcomm Atheros HomePlug AV Firmware Technical Reference Manual. It can be used to interrogate and control devices or upgrade firmware if on-board NVRAM is present.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. Is supports legacy chipsets INT6000, INT6300 and INT6400. See program <b>amptool</b> for AR7400 and AR7450 chipsets. See program <b>plctool</b> for QCA6410, QCA7000 and QCA7420 chipsets. See the <b>plc</b> man page for an overview and installation instructions.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>a</b></dt> 
<dd>Read device attributes using VS_OP_ATTRIBUTES. Attributes are short strings and integers that describe device hardware and firmware. They are concatenated to form the output that is similar to option -<b>r</b> but derived differently.  </dd> 
<dt>-<b>B </b><i>action</i></dt> 
<dd>Press the simple connect pushbutton using VS_PB_ENC. The <b>action</b> can be specified by number 1, 2, 3 or 4 or by symbol &quot;<b>join</b>&quot;, &quot;<b>leave</b>&quot;, &quot;<b>status</b>&quot; or &quot;<b>reset</b>&quot;, respectively. Use 1 on both devices that are expected to join. Use 2 only on the device that is expected to leave the network.  </dd> 
<dt>-<b>C </b><i>module</i></dt> 
<dd>Commit (flash) downloaded modules to NVRAM using VS_MOD_NVM. The <b>module</b> can be spedified by number 1, 2 or 3 or by symbol &quot;<b>nvm</b>&quot;, &quot;<b>pib</b>&quot; or &quot;<b>both</b>&quot;, repectively. Module 3 is equivalent to option -<b>F</b> which writes the NVM and PIB together. You cannot force flash NVRAM using this option. Use option -<b>FF</b> to force flash.  </dd> 
<dt>-<b>d</b> <i>filename</i></dt> 
<dd>Read Watchdog Report from the device and write it to the named file in binary format using VS_WD_RPT. The report file can be sent to Qualcomm Atheros for technical analysis. No assumptions are made based on filename and no filename convetions are enforced; however, you should use a <b>.log</b> file extension to indicate binary format.  </dd> 
<dt>-<b>D</b> <i>xx:xx:xx:xx:xx:xx:xx:xx:xx:xx:xx:xx:xx:xx:xx:xx</i></dt> 
<dd>Define the 16 octet Device Access Key (DAK) in hex format. The DAK is used by option -<b>J</b>. It may also be set to &quot;<b>key1</b>&quot; or &quot;<b>key2</b>&quot; as explained in the <b>KEYS</b> section.  </dd> 
<dt>-<b>e</b></dt> 
<dd>Redirects stderr messages to stdout. By convention status and error messages are printed on stderr while primary program output is printed on stdout. This option prints all output on stdout in cases where this is desired.  </dd> 
<dt>-<b>f</b></dt> 
<dd>Read device NVRAM parameters using VS_GET_NVM. An error will be reported when no NVRAM is present. This option can be used to determine if NVRAM is large enough to store the runtime firmware and parameter block.  </dd> 
<dt>-<b>F</b>[<b>F</b>]</dt> 
<dd>Write previously downloaded MAC and PIB to NVRAM using VS_MOD_NVM. Adding a second <b>F</b> here or another -<b>F</b> anywhere on the command line will <b>force-flash</b> a blank or corrupted NVRAM. Firmware loaded from NVRAM will treat force-flash as an error. This option can be used to create factory settings but cannot be used to change them once created. Subsequent use creates and updates operational settings that can be erased using a factory reset. This option is executed after all others on the command line, except for the -<b>R</b> option.  </dd> 
<dt>-<b>i</b> <i>interface</i></dt> 
<dd>Select the host Ethernet interface. All requests are sent via this host interface and only reponses received via this host interface are recognized. The default interface is <b>eth1</b> because most people use <b>eth0</b> as their principle network connection; however, if environment string &quot;PLC&quot; is defined then it takes precedence over the default interface. This option then takes precedence over either default.  </dd> 
<dt>-<b>I</b></dt> 
<dd>Read the device PIB header using VS_RD_MOD and print the firmware major revision number, PIB minor revision number, Device Access Key (DAK), Network Membership Key (NMK), MAC address and other information on stdout.  </dd> 
<dt>-<b>J </b><i>xx:xx:xx:xx:xx:xx</i></dt> 
<dd>Set the Network Membership Key (NMK) on the remote device, specified by MAC, using VS_SET_KEY. This option is similar to option -<b>K</b> but requires the remote device MAC and DAK in addition to the NMK and local device MAC address. The NMK value is defined using option -<b>K</b> unless you want to use the default value. The remote DAK is defined using option -<b>D</b> unless you want to use the default value. Programming remote device keys is complicated. It is often easier to connect the device directly to the host and use the -<b>K</b> option.  </dd> 
<dt>-<b>K</b> <i>xx:xx:xx:xx:xx:xx:xx:xx:xx:xx:xx:xx:xx:xx:xx:xx</i></dt> 
<dd>Define the Network Membership Key (NMK) value used by options -<b>M</b> or -<b>J</b>. The symbolic names &quot;<b>key1</b>&quot; and &quot;<b>key2</b>&quot; are recognized as described in the <b>KEY</b> section.  </dd> 
<dt>-<b>l</b> <i>count</i></dt> 
<dd>Define the number of times that the command will be repeated for each device specified. Normally, you will repeat operations on one device only.  </dd> 
<dt>-<b>m</b></dt> 
<dd>Read network membership information using VS_NW_INFO. This can be used to determine network configuration.  </dd> 
<dt>-<b>M</b></dt> 
<dd>Set the Network Membership Key (NMK) on the local device using VS_SET_KEY. The NMK value is specified using the -<b>K</b> option unless you want to use the default value.  </dd> 
<dt>-<b>n</b> <i>filename</i></dt> 
<dd>Read firmware from the device SDRAM and write it to the named <b>.nvm</b> file using multiple VS_RD_MOD messages. No assumptions are made based on filename and no filename conventions are enforced. This option is performed before option -<b>N</b> when both are specified.  </dd> 
<dt>-<b>N</b> <i>filename</i></dt> 
<dd>Read the named <b>.nvm</b> file and write it to the device using multiple VS_WR_MOD messages. No assumptions are made based on filename and no filename conventions are enforced; however, files having invalid .nvm format will be rejected. This option is executed after -<b>n</b> when both are specified.  </dd> 
<dt>-<b>p</b> <i>filename</i></dt> 
<dd>Read parameters from the device SDRAM and write them to the named <b>.pib</b> file using multiple VS_RD_MOD messages. No assumptions are made based on filename and no filename convetions are enforced. This option is executed before option BP when both are specified.  </dd> 
<dt>-<b>P</b> <i>filename</i></dt> 
<dd>Read the named <b>.pib</b> file and write it to the device using multiple VS_WR_MOD messages. No assumptions are made based on filename and no filename conventions are enforced; however, files having invalid .pib format will be rejected. This option is executed after -<b>p</b> when both are specified.  </dd> 
<dt>-<b>q</b></dt> 
<dd>Suppresses status messages on stderr.  </dd> 
<dt>-<b>Q</b></dt> 
<dd>Quick flash. The program will not wait for a device to reset or the firmware to restart after writing flash memory. This option is desirable with newer firmware that writes flash memory in the background. It has no effect unless used with option <b>-F</b> or <b>-C</b>.  </dd> 
<dt>-<b>r</b></dt> 
<dd>Read device firmware and hardware revision using VS_SW_VER. Output is similar to option -<b>a</b> but is derived differently.  </dd> 
<dt>-<b>R</b></dt> 
<dd>Reset the device using VS_RS_DEV. This option is executed after all others on the same command line.  </dd> 
<dt>-<b>s</b></dt> 
<dd>Read device SDRAM configuration using VS_RD_CBLOCK.  </dd> 
<dt>-<b>S</b> <i>filename</i></dt> 
<dd>Read the named <b>.cfg</b> file and write it to the device using VS_SET_SDRAM. No assumptions are made based on filename and no filename conventions are enforced; however, files having an invalid .cfg file format will be rejected. Do not confuse .cfg files with .config files. See <b>chkcfg</b> and <b>config2cfg</b> for more information on SDRAM configuration file formats.  </dd> 
<dt>-<b>t </b><i>milliseconds</i></dt> 
<dd>Read timeout in milliseconds. Values range from 0 through UINT_MAX. This is the maximum time allowed for a response. The default is shown in brackets on the program menu.  </dd> 
<dt>-<b>T</b></dt> 
<dd>Restore factory defaults. This permanently erases all PIB changes made since the device was last programmed with factory default settings. The device will automatically reset and reboot.  </dd> 
<dt>-<b>v</b></dt> 
<dd>Print additional information on stdout. In particular, this option dumps incoming and outgoing packets which can be saved as text files for reference.  </dd> 
<dt>-<b>w </b><i>seconds</i></dt> 
<dd>Defines the number of <i>seconds</i> to wait before repeating command line options. This option has no effect unless option -<b>l</b> is also specified with a non-zero value.  </dd> 
<dt>-<b>x</b></dt> 
<dd>Cause the program to exit on the first error instead of continuing with remaining iterations, operations or devices. Normally, the program reports errors and moves on to the next operation, iteration or device depending on the command line.  </dd> 
<dt>-<b>?</b>,--<b>help</b></dt> 
<dd>Print program help summary on stdout. This option takes precedence over other options on the command line.  </dd> 
<dt>-<b>?</b>,--<b>version</b></dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. Use this option when sending screen dumps to Atheros Technical Support so that they know exactly which version of the Linux Toolkit you are using.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>The Ethernet hardware address of some powerline device. More than one address may be specified on the command line. If more than one address is specified then operations are performed on each device in turn. The default address is <b>local</b>. as explained in the <b>DEVICES</b> section.  </dd>
</dl> <h2>KEYS</h2>
<p>Passwords are variable length character strings that end-users can remember. Keys are fixed length binary values created by encrypting passwords. There are two encryption algorithms for HomePlugAV. One for DAKs and the other for NMKs. This means that a given password will produce different keys depending on use. This program only deals with keys because that is what powerline devices recognize. The passwords that generated the keys are irrelevant here.</p>

<p>Encryption keys are tedious to type and prone to error. For convenience, symbolic names have been assigned to common encryption keys and are recognized by options -<b>D</b> and -<b>K</b>.</p>

<dl> 
<dt><b>key1</b></dt> 
<dd>Key for encrypted password &quot;<b>HomePlugAV</b>&quot;. This is &quot;689F074B8B0275A2710B0B5779AD1630&quot; for option <b>-D</b> and &quot;50D3E4933F855B7040784DF815AA8DB7&quot; for option <b>-K</b>.  </dd> 
<dt><b>key2</b></dt> 
<dd>Key for encrypted password &quot;<b>HomePlugAV0123</b>&quot;. This is &quot;F084B4E8F6069FF1300C9BDB812367FF&quot; for option <b>-D</b> and &quot;B59319D7E8157BA001B018669CCEE30D&quot; for option <b>-K</b>.  </dd> 
<dt><b>none</b></dt> 
<dd>Always &quot;00000000000000000000000000000000&quot;.  </dd>
</dl> <h2>DEVICES</h2>
<p>Powerline devices use Ethernet hardware, or Media Access Control (MAC), addresses. Device addresses are 12 hexadecimal digits (<b>0123456789ABCDEFabcdef</b>) in upper, lower or mixed case. Individual octets may be separated by colons, for clarity, but not all octets need to be seperated. For example, &quot;00b052000001&quot;, &quot;00:b0:52:00:00:01&quot; and &quot;00b052:000001&quot; are valid and equivalent.</p>

<p>These symbolic addresses are recognized by this program and may be used instead of the actual address value.</p>

<dl> 
<dt><b>all</b></dt> 
<dd>Equivalent to &quot;broadcast&quot;, described next.  </dd> 
<dt><b>broadcast</b></dt> 
<dd>The Ethernet broadcast address, <b>FF:FF:FF:FF:FF:FF</b>. All devices, whether local, remote or foreign will respond to this address.  </dd> 
<dt><b>local</b></dt> 
<dd>The Atheros Local Management Address (LMA), <b>00:B0:52:00:00:01</b>. Local Atheros powerline devices recognize this address but remote and foreign powerline devices do not. A remote device is any poserline device at the far end of the powerline. A foreign device is a powerline device not manufactured by Atheros.  </dd>
</dl> <h2>REFERENCES</h2>
<p>See the Qualcomm Atheros HomePlug AV Firmware Technical Reference Manual for more information.</p>
 <h2>DISCLAIMER</h2>
<p>Atheros HomePlug AV Vendor Specific Management Message structure and content is proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information may not be available. Qualcomm Atheros reserves the right to modify message structure or content in future firmware releases without any obligation to notify or compensate users of this program.</p>
 <h2>EXAMPLES</h2><p> # int6k -n old.nvm -p old.pib -N new.nvm -P new.pib -F 01:23:45:67:89:AB</p>

<p>Performs 5 operations on one device. Uploads the firmware and PIB from the device and writes them to files <b>old.nvm</b> and <b>old.pib</b>, respectively. Reads files <b>new.nvm</b> and <b>new.pib</b> and downloads them as new firmware and PIB, respectively. Commits the downloaded firmware and PIB to NVRAM. Operations are executed in the order just described regardless of the order specified on the command line. If you want reading and writing to occur in a different order then you must use two or more commands to accomplish tasks in the order you want.</p>

<p> <br/> # int6k -N new.nvm 01:23:45:67:89:28 <br/> # int6k -P new.pib 01:23:45:67:89:28 <br/> # int6k -C 3 01:23:45:67:89:28</p>

<p>It is not neccessary to specify all operations on one command line. The three command lines above do essentially the same thing as the command line shown in the previou example. Notice that this example uses -<b>C 3</b>, instead of -<b>F</b>, as an alternate way to write MAC and PIB to NVRAM. Specifying -<b>C 1</b>, instead, would write the .nvm file only. Specifying, -<b>C 2</b>, instead, would write the .pib file only. The value <b>3</b> is the logical OR of <b>1</b> and <b>2</b>.</p>

<p> <br/> # int6k -N new.nvm -P new.pib -FF local</p>

<p>Downloads file <b>new.nvm</b> and file <b>new.pib</b> and force flashes the <b>local</b> device. Force flashing only works on running firmware that has been downloaded and stated by the Qualcomm Atheros Boot Loader. See <b>int6kf</b> to download, start firmware and perform a force flash in one operation.</p>

<p> <br/> # int6k -MK key1 <br/> # int6k -M</p>

<p>These two commands are equivalent. They set the NMK on the local device to key1 as descripted in the <b>KEYS</b> section. The first command resets the NMK on the local device with -<b>M</b> then specifies the NMK as <b>key1</b>. The second command omits the key specification since <b>key1</b> is the program default NMK. One could, of course, type the encryption key.</p>
 <h2>SEE ALSO</h2>
<p><b>plc</b>(<b>1</b>), <b>amptool</b>(<b>1</b>), <b>int6kf</b>(<b>1</b>), <b>int6khost</b>(<b>1</b>), <b>int6kid</b>(<b>1</b>), <b>int6krate</b>(<b>1</b>), <b>int6krule</b>(<b>1</b>), <b>int6kstat</b>(<b>1</b>), <b>int6kwait</b>(<b>1</b>), <b>plctool</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier <br/> Nathaniel Houghton</p>

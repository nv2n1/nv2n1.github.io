---
title: "mac2pwd(1)"
name: "mac2pwd"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mac2pwd/"
description: "mac2pwd – Qualcomm Atheros Ethernet Device Password Generator"
---

<p>mac2pwd – Qualcomm Atheros Ethernet Device Password Generator</p>
 <h2>SYNOPSIS</h2>
<pre><code>mac2pwd [options] file [file] [ ... ]</code></pre><h2>DESCRIPTION</h2>
<p>Read Ethernet MAC addresses from one or more files and print a unique password for each address. Program output is suitable as input to the Qualcomm Atheros HomePlug AV Production Test System or may be used in custom production systems. Input addresses can appear in any order and need not be consecutive. Computed passwords consist of upper case letters and digits with optional group separators. Output consists of address/password pairs in text format.</p>

<p>This program may be used to generate passwords for large numbers of non-consecutive MAC addresses that occur in unspecified order. It complements program <b>mac2pw</b> which generates passwords for consecutive MAC addresses over a given range. Options exist to modify the password algorithm, password length and character bunching.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>AMP</b> man page for an overview and installation instructions.</p>
 <h2>CAVEATS</h2>
<p>Atheros provides this program as a simple means of generating unique and apparently random device passwords for a large volume of Ethernet devices. Two different password algorithms are implemented but neither one is required for HomePlug AV compliance. Vendors are free to use other methods to generate their own device passwords and are encouraged to do so.</p>

<dl> 
<dt>Random Method</dt> 
<dd>Generate random passwords based on system entropy. A different set of passwords is generated for a given address range with each program execution. There is no correlation at between addresses and passwords. This method secure but requires care when programming and labelling devices at the factory. It may be necessary to maintain a database if regular device maintenance and firmware upgrade are needed.  </dd> 
<dt>Device Method</dt> 
<dd>Generate apparently random passwords based on device address. The same set of passwords will be generated for a given address range with each program execution. This method may be appropriate on system where regular maintenance and firmware updates are required. This method is not secure because device addresses can be determined using a variety of network management programs. Anyone having access to this program, or the algorithm, could compute the device password and gain access to device features reserved for privileged users. This program does provide features to mitigate the risks of using this method.  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>-<b>b</b> <i>bunch</i></dt> 
<dd>The password bunching factor. Passwords consists of <i>count</i> uppercase letters and digits optionally displayed in groups separated by hyphens. The bunching factor specifies the number of letters and digits in each group. When <i>bunch</i> is <b>0</b> or greater than <i>count</i>, bunching is suppressed. Separating hyphens increase overall password length. The minimum is <b>0</b> and the maximum is <b>255</b>. The default is <b>0</b> which suppresses bunching.  </dd> 
<dt>-<b>e</b></dt> 
<dd>Compute passwords based on host system entropy. Passwords consist of uppercase letters [A-Z] optionally grouped using option <b>-b</b>. This method produces a non-repeatable set of unique passwords over a given address range. This method is the default and is secure.  </dd> 
<dt>-<b>l </b><i>count</i></dt> 
<dd>The number of letters in the password string. The default <b>count</b> is <b>16</b>. Overall password length is the sum of <b>count</b> plus the number of delimiters implied by <b>bunch</b>.  </dd> 
<dt>-<b>m</b></dt> 
<dd>Compute passwords based on target device address. Passwords consist of uppercase letters [A-Z]. This method produces a repeatable set of unique passwords over a given address range. This method is not secure.  </dd> 
<dt>-<b>q</b></dt> 
<dd>Quiet mode. Exclude the MAC address on output. This option can be used in scripts to return the password associated with a given MAC address.  </dd> 
<dt>-<b>v</b></dt> 
<dd>Verbose mode. Prefix each line with a '0' column. The Atheros Production Test System (PTS) uses the first column of a password database file to indicate which addresses and passwords have already been used.  </dd> 
<dt>-<b>?</b>,--<b>help</b></dt> 
<dd>Print program help information on stdout. This option takes precedence over other options on the command line.  </dd> 
<dt>-<b>!</b>,--<b>version</b></dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. Use this option when sending screen dumps to Atheros Technical Support so that they know exactly which version of the Linux Toolkit you are using.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>file</i></dt> 
<dd>The name of a file that contains Ethernet address strings. Individual address strings consist of 12 consecutive hexadecimal digits. Addresses are seperated by whites space. This allows multiple addresses on a line. There is no line length limit. Punctuation is not permitted; however, a hash ('#') or semicolon (';') in any column starts comment text that continues to the end of that line. An error in any input file terminates the program with an error message.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>An example input file, <b>mac.txt</b>, is shown below. Comment lines document the file. Blank lines are permitted and multiple addresses appear on one line. This file contains 5 MAC addresses. Punctuation is not permitted within a MAC address.</p>

<p> <br/> # ================================= <br/> # unused MAC addresses; <br/> # --------------------------------- <br/> 00b052000004 <br/> 00b052BABE33 <br/> 00b052BABE34 00b052CAFE05 <br/> 00b052CAFE01</p>

<p>Another example input file, <b>mac2.txt</b>, appears below. A hash ('#') and a semi-colon (';') are used to hide selected addresses. Hidden addresses are ignored because they are comments. This file contains 7 addresses but only 5 will be recognized.</p>

<p> <br/> 002b88ffff00 <br/> 002b887fff00 <br/> # 002b88660066 <br/> 002b88660067 <br/> 002b88660063 ; 002b8800FFFF <br/> 002b88660066</p>

<p>The next example reads the two files shown above and prints <b>10</b> addresses, <b>5</b> from each file, with associated passwords. Output appears on the console but may be piped to a file or another process.</p>

<p> <br/> # mac2pwd mac.txt more.mac <br/> 00B052000004 8C69GFCXATB8RA9SF52LK79UD <br/> 00B052BABE33 MMKGF5SP5DP23KHY27BSLRV2A <br/> 00B052BABE34 CVBG6QHJFQVVCYSACPAPBZT79 <br/> 00B052CAFE05 MCXUABFPC33CPMXWFWYX5N2KC <br/> 00B052CAFE01 5GHUWD9YDEL8TCAGEZJ8ESRCC <br/> 002B88FFFF00 CJCW4VB2HZ37DAK2XE9CGCWZZ <br/> 002B887FFF00 W2W9AQU5TE8K4ZLH7R3K5C6X4 <br/> 002B88660067 2LWQ5LGBUCDFDYSZYQ2XZSPJ2 <br/> 002B88660063 62NKW6RM87UBZG34KH87AXXEY <br/> 002B88660066 KNQAGGFH9G9XQGR96GR4HK4SS</p>

<p>The next example does the the two files, as before but shortens password length and groups password character. Overall password length includes password characters plus delimiters. Option <b>-l</b> sets password length to <b>16</b> characters. Option <b>-b</b> sets bunching to <b>4</b> characters.</p>

<p> <br/> # mac2pwd mac.txt more.mac -l 16 -b 4 <br/> 00B052000004 R5YH-E6XG-TECA-24R8 <br/> 00B052BABE33 WBQJ-77PC-VQTX-63Q5 <br/> 00B052BABE34 4M2X-GVUY-6PYH-H5V7 <br/> 00B052CAFE05 Z8JA-A2MV-49JF-WJZZ <br/> 00B052CAFE01 5L7Z-ZXZP-NUFS-RBKE <br/> 002B88FFFF00 3RAD-HQPN-92G2-HJKA <br/> 002B887FFF00 7YD7-9NJJ-39S7-8ZGF <br/> 002B88660067 HZ6K-SBG5-ZL8S-K2DK <br/> 002B88660063 MX5K-W7PF-T823-38MJ <br/> 002B88660066 PDXL-84QH-GKUN-KVEE</p>

<p>The next example is the same but prints output suitable for input to the Qualcomm Atheros PTS because option <b>-v</b> is specified. The output format is similar to that produced by the Qualcomm Atheros DB Builder Utility for Windows.</p>

<p> <br/> # mac2pwd -v mac.txt more.mac <br/> 0 00B052000004 ZZYBQP7EAZKBNWWCKKC4HX3AW <br/> 0 00B052BABE33 LG7XD97UPSBUHA6F7CU28P3WW <br/> 0 00B052BABE34 8BF288CZN4NTBUFSJAQLUYYNF <br/> 0 00B052CAFE05 RTK4XHMWKWWD654QRBQGW5UNH <br/> 0 00B052CAFE01 EE5YLRXD2EGKS6TSGZZK7ES74 <br/> 0 002B88FFFF00 BRYJDWYGP79GFWZN8ZU8ZQ3GN <br/> 0 002B887FFF00 KEULLGC6PYFAM3FE89TYTSMP6 <br/> 0 002B88660067 H4STMXB67QR22J39MAZQRHHA5 <br/> 0 002B88660063 HKF32QX2GCZKGR3XYTMQCWTRB <br/> 0 002B88660066 STKF28Q2JXYEMAQZVQSFVTKFB</p>

<p>The next example omits the MAC address. This may used to generate random passwords for other purposes.</p>

<p> <br/> # mac2pwd -q mac.txt more.mac <br/> W6QXL6KDY4SZLL538CAMWSH8N <br/> PMYLFYMNA5TKYU2S6LBJS6QCR <br/> B2P58XQ2L4JSNR6SXEZ6BSVSN <br/> GYG6MS8NFEVH8EFBPD483WWCJ <br/> 44TQ6FYCVSGP9GLS6YSYRTWFQ <br/> GUGPUJ6284X22ZU4RKXAX5T65 <br/> LGSV6L9Y9398DFY3Z2TUFBCAJ <br/> H95A2FYV3LNT7BBFSLCLHXEH8 <br/> JXSY7TMKK6CP3LDWNE3M74G87 <br/> V4TEAG2ZX3J3NJHPAJMMQTQNT</p>
 <h2>DISCLAIMER</h2>
<p>Qualcomm Atheros reserves the right to modify program names, functionality, input format or output format in future toolkit releases without any obligation to notify or compensate toolkit users.</p>
 <h2>SEE ALSO</h2>
<p><b>hpavkey</b>(<b>1</b>), <b>hpavkeys</b>(<b>1</b>), <b>keys</b>(<b>1</b>), <b>mac2pw</b>(<b>1</b>), <b>rkey</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier <br/> Pouyan Sepehrdad <br/> Ning Shang</p>

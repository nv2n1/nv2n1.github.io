---
title: "mac2pw(1)"
name: "mac2pw"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mac2pw/"
description: "mac2pw – Qualcomm Atheros Ethernet Device Password Generator"
---

<p>mac2pw – Qualcomm Atheros Ethernet Device Password Generator</p>
 <h2>SYNOPSIS</h2>
<pre><code>mac2pw [options] address [address] [...]</code></pre><h2>DESCRIPTION</h2>
<p>Print a range of consecutive Ethernet addresses and passwords on stdout such that each device has a unique password. Program output is suitable as input to the Qualcomm Atheros HomePlug AV Production Test System or may be used in custom production systems. A starting address and an address range are specified. Computed passwords consist of upper case letters and digits with optional group separators. Output consists of address/password pairs in text format.</p>

<p>This program is designed to generate passwords for a large number of consecutive device addresses. It complements program <b>mac2pwd</b> which generates passwords for non-consecutive device addresses occurring in unspecified order.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>AMP</b> man page for an overview and installation instructions.</p>
 <h2>CAVEATS</h2>
<p>Atheros provides this program as a simple means of generating unique device passwords for a large volume of Ethernet devices. Two different password algorithms are implemented but neither one is required for HomePlug AV compliance. Vendors are free to use other methods to generate their own device passwords and are encouraged to do so.</p>

<dl> 
<dt>Random Method</dt> 
<dd>Generate passwords based on system entropy. A different set of passwords is generated for a given address range with each program execution. There is no correlation at between addresses and passwords. This method is secure but requires care when programming and labelling devices at the factory. It may be necessary to maintain a database if regular device maintenance and firmware upgrade are needed.  </dd> 
<dt>Device Method</dt> 
<dd>Generate passwords based on device address. The same set of passwords will be generated for a given address range with each program execution. This method may be appropriate on system where regular maintenance and firmware updates are required. This method is not secure because device addresses can be determined using a variety of network management programs. Anyone having access to this program, or the algorithm, could compute the device password and gain access to device features reserved for privileged users. This program does provide features to mitigate the risks of using this method.  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>-<b>b</b> <i>bunch</i></dt> 
<dd>The password bunching factor. Passwords consists of <i>count</i> uppercase letters and digits optionally displayed in groups separated by hyphens. The bunching factor specifies the number of letters and digits in each group. When <i>bunch</i> is <b>0</b> or greater than <i>count</i>, bunching is suppressed. Separating hyphens increase overall password length. The minimum is <b>0</b> and the maximum is <b>255</b>. The default is <b>0</b> which suppresses bunching.  </dd> 
<dt>-<b>e</b></dt> 
<dd>Compute passwords based on host system entropy. Passwords consist of uppercase letters [A-Z] optionally grouped using option <b>-b</b>. This method produces a non-repeatable set of unique passwords over a given address range. This method is the default and is secure.  </dd> 
<dt>-<b>l </b><i>count</i></dt> 
<dd>The number of letters in the password string. Overall password length is the sum of <i>count</i> plus the number of delimiters implied by <i>bunch</i>. The minimum is <b>12</b> and the maximum is <b>64</b>. The default is <b>16</b>.  </dd> 
<dt>-<b>m</b></dt> 
<dd>Compute passwords based on target device address. Passwords consist of uppercase letters [A-Z]. This method produces a repeatable set of unique passwords over a given address range. This method is not secure.  </dd> 
<dt>-<b>n </b><i>number</i></dt> 
<dd>The number of consecutive addresses and passwords to compute and print. The minimum is <b>0</b> and the maximum is <b>1677215</b> or 0xFFFFFF. The default is <b>1</b>. In addition, <i>number</i> cannot exceed the remaining available addresses in the <i>vendor</i> range. For example, given start address 00:B0:52:FF:FF:00, there are only 255 remaining addresses in the 00:B0:52 vendor range so it would be an error to request more than that number.  </dd> 
<dt>-<b>q</b></dt> 
<dd>Quiet mode. Exclude the device address on output. This option can be used in scripts to return the password associated with a given device address.  </dd> 
<dt>-<b>v</b></dt> 
<dd>Verbose mode. Prefix each line with a '0' column. The Atheros Production Test System (PTS) uses the first column of a password database file to indicate which addresses and passwords have already been used.  </dd> 
<dt>-<b>?</b>,--<b>help</b></dt> 
<dd>Print program help information on stdout. This option takes precedence over other options on the command line.  </dd> 
<dt>-<b>!</b>,--<b>version</b></dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. Use this option when sending screen dumps to Atheros Technical Support so that they know exactly which version of the Linux Toolkit you are using.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><b>address</b></dt> 
<dd>The first Ethernet address expressed as 12 consecutive hexadecimal digits. Puncutation is not permitted. The final address of the range is computed by adding <b>number</b> to this address. This argument is required. There is no default <b>address</b>. If more than one device address is specified then an address/password series will be computed for each.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example prints the given device address and a random password string on stdout. The default password length is 25 characters long but the length can be changes using option <b>-l</b>.</p>

<p> <br/> # mac2pw 00B052000001 <br/> 00B052000001 5KAXCQFQNN4PPNC76XN2YUWMS</p>

<p>Repeating the command will generate a new password string. This is the default behaviour and is the same as specifying option <b>-e</b> for &quot;<b>entropy</b>&quot;.</p>

<p> <br/> # mac2pw 00B052000001 <br/> 00B052000001 CA35TM5JLG4S6XBKSM3HSU6J4</p>

<p>This example ommits the device address. Repeating the command produces a new password string.</p>

<p> <br/> # mac2pw 00B052000001 -q <br/> 2LJ6P5JPEHE6V63GZWC337Q8E <br/> # mac2pw 00B052000001 -q <br/> 5Z8J7EGGL2HJDKMZ978W8V94W</p>

<p>The next example shows how to generate passwords for three different devices with one command. The program generates a password for each device address specified on the command line.</p>

<p> <br/> # mac2pw 00B052000001 00B05200BABE 00B05200DEAD <br/> 00B052000001 NJHWXEFRPVVW87C9J4BQEHYYE <br/> 00B05200BABE 5PT9Z64Z4TVRPEJCK8LR2XFMR <br/> 00B05200DEAD 7R2LJYGJB42329AS4NM29H8V4</p>

<p>The next example prints <b>10</b> consecutive device addresses and random passwords on stdout. The starting device address is given and option <b>-n</b> specifies the number of addresses to print. Output can be piped to a file or another process.</p>

<p> <br/> # mac2pw 00B052000001 -n 10 <br/> 00B052000001 LEKWS42VX92YR3LLL6KBD5RCG <br/> 00B052000002 BHYKXG3VEVXNZ7CF2UERCU4G6 <br/> 00B052000003 UBP87NFZMMW5WY8KK5GJFAWS3 <br/> 00B052000004 CU7Y7JKFNASS6E4GQ3XL3HWGZ <br/> 00B052000005 9RN3WTXAQUXV8THZUB898ZGB3 <br/> 00B052000006 HCXNPW2CM9JVHBJN2TZVRVDU6 <br/> 00B052000007 DFD5QY5HATC5NFC5SF3AWL2PD <br/> 00B052000008 837GAN4HSG9U6TTRCPRXMG84T <br/> 00B052000009 HBLZHG32FSZKQ8TANGK5U8DS9 <br/> 00B05200000A KEY9D3DW66HX68AWZRCD4VPD9</p>

<p>The following example prints <b>10</b> consecutive device addresses and passwords but inserts a <b>0</b> at the start of each line to indicate that the address and password have not been used. The Qualcomm Atheros Production Test System (PTS) will set the <b>0</b> to <b>1</b> after it programs a device. This format is simlar to PTS DBBuilder Utility output.</p>

<p> <br/> # mac2pw 00B052000006 -n 10 -v <br/> 0 00B052000006 VZNKWJUHAV2687NV6EJYUVQ4D <br/> 0 00B052000007 RENKKWRNFLU4ZNZ3P6K4SZ4PG <br/> 0 00B052000008 NEL6LL2V2YZAL2Q27E2DJ25BG <br/> 0 00B052000009 MYX2T5HM68T5JCK7YYJNDWH2P <br/> 0 00B05200000A 6UY4MPYP43GXSD39VLTNZCJEZ <br/> 0 00B05200000B MD47KPFZLSNL9XRLJTN3MKJ5N <br/> 0 00B05200000C BKVTVYE47LE4DKMUNQPPXR7HL <br/> 0 00B05200000D RBJ8DA5DB48TZUTAQXZ9CPFTM <br/> 0 00B05200000E HSK6N9ZGZPGV4T5YXST4DH3W8 <br/> 0 00B05200000F BLW8QQ4JMEVSQJYHRPBDGG5RS</p>

<p>The next example prints <b>10</b> consecutive device addresses and passwords, as before, but changes password length and character bunching. Option <b>-l</b> specifies <b>12</b> characters and option <b>-b</b> specifies a bunching factor of three.</p>

<p> <br/> # mac2pw 00B052000001 -n 10 -l 12 -b 3 <br/> 00B052000001 S2J-V4B-NB6-37M <br/> 00B052000002 QEX-292-CYF-AVV <br/> 00B052000003 5VH-2KR-FYP-EVH <br/> 00B052000004 NYU-TPB-ZK3-6H6 <br/> 00B052000005 MGX-GB7-P2P-42B <br/> 00B052000006 DDM-UD8-8NS-BZA <br/> 00B052000007 MLZ-86G-F4G-MS8 <br/> 00B052000008 DTY-U8D-DT8-3G2 <br/> 00B052000009 6BY-WVU-GB9-UEB <br/> 00B05200000A TX3-NUS-TKM-LVL</p>

<p>The next example prints <b>10</b> consecutive device addresses and passwords, as before, but starts from a different device address. We specified option <b>-m</b> so that passwords are generated based on the MAC address. This ensures that the same password is generated each time for a given device address. We also specified password length or <b>16</b> characters using option <b>-l</b> and bunching factor of <b>4</b> with option <b>-b</b>.</p>

<p> <br/> # mac2pw 00B052000001 -m -l 16 -b 4 -n 10 <br/> 00B052000001 HBXY-FVHN-COML-MVLY <br/> 00B052000002 KYCC-KFFD-BHCN-CSUL <br/> 00B052000003 LQXF-TULV-IOQB-SKJI <br/> 00B052000004 SOBX-FRNC-EIHL-KBPW <br/> 00B052000005 XPAC-KESG-MDYY-OFPQ <br/> 00B052000006 SFTQ-DWEF-GHYC-VOWW <br/> 00B052000007 NNZQ-FCTW-VQLG-ESBV <br/> 00B052000008 SEPC-KYYS-JZEO-HHVT <br/> 00B052000009 OYPS-DSDV-QILZ-JYOV <br/> 00B05200000A HQYV-FIWJ-CJDZ-XPNZ</p>

<p>The following example prints <b>10</b> consecutive device addresses and passwords, as before, but starts from a different device address. The address range here overlaps the range shown above but identical device addresses have identical passwords. Address based passwords may be of interest on large private networks requireing frequent firmware upgrades or device configuration.</p>

<p> <br/> # mac2pw 00B052000006 -m -l 16 -b 4 -n 10 <br/> 00B052000006 SFTQ-DWEF-GHYC-VOWW <br/> 00B052000007 NNZQ-FCTW-VQLG-ESBV <br/> 00B052000008 SEPC-KYYS-JZEO-HHVT <br/> 00B052000009 OYPS-DSDV-QILZ-JYOV <br/> 00B05200000A HQYV-FIWJ-CJDZ-XPNZ <br/> 00B05200000B MQIG-KUKM-YQSJ-KPRM <br/> 00B05200000C VTLW-DAVK-JCMU-JQLU <br/> 00B05200000D PIQB-OITS-RFCY-PUVE <br/> 00B05200000E IWAV-KYJM-JBEM-GPMR <br/> 00B05200000F LQJY-DSEX-WDHE-FVMB</p>
 <h2>DISCLAIMER</h2>
<p>Qualcomm Atheros reserves the right to modify program names, functionality, input format or output format in future toolkit releases without any obligation to notify or compensate toolkit users.</p>
 <h2>SEE ALSO</h2>
<p><b>hpavkey</b>(<b>1</b>), <b>hpavkeys</b>(<b>1</b>), <b>keys</b>(<b>1</b>), <b>mac2pwd</b>(<b>1</b>), <b>rkey</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier <br/> Pouyan Sepehrdad <br/> Ning Shang</p>

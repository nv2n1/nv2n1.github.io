---
title: "hpavkeys(1)"
name: "hpavkeys"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hpavkeys/"
description: "hpavkeys – HomePlug AV Key Generator"
---

<p>hpavkeys – HomePlug AV Key Generator</p>
 <h2>SYNOPSIS</h2>
<pre><code>hpavkeys [options] file [file] [...]</code></pre><h2>DESCRIPTION</h2>
<p>Convert blocks of phrases to encrypted <b>HomePlug AV</b> keys. Phrases are read from one or more files, converted to either Device Access Keys, Networks Membership Keys or Network Identification Keys and printed on stdout. By default, only keys are printed, one per line, but both keys and phrases can be printed, one pair per line.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>AMP</b> man page for an overview and installation instructions.</p>
 <h2>BACKGROUND</h2>
<p>HomePlug AV technology uses 16-byte binary values, called &quot;keys&quot;, for various purposes such as identity and security. Three keys of interest to users are the Device Access Key (DAK), the Network Memership Key (NMK) and Network Identification Key (NID). Their purpose is described in the HomePlug AV Specification.</p>

<p>The HomePlug AV Specification explains how to generate 16-byte binary DAK, NMK and NID values using the SHA-256 algorithm to hash user-supplied ASCII strings, called &quot;pass phrases&quot; in the specification. HomePlug AV compliant pass phrases have from 12 to 64 7-bit ASCII character values in the range 0x20 to 0x7F. In some cases, a specified 8-byte salt is added to the pass phrase before computing the 32-byte hash value. In all cases, the computed hash is then rehashed a specified number of times to produce the final 32-byte value. The HomePlug AV key is the lower 16-bytes of that value.</p>

<p>Keys can be any 16-byte binary value but binary values are difficult to remember. HomePlug AV compliant applications, like the Qualcomm Atheros Device Manager, ask users for a pass phrase that is converted to a 16-byte binary value using a standard hashing algorithm. In principle, no two phrases will produce the same key and it would be computationally expensive to derive the pass phrase given the key. Although HomePlug AV software deals directly with the key, users need only remember the pass phrase in order to reproduce the key.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>D</b></dt> 
<dd>Uses HomePlug AV rules to compute Device Access Keys (DAK) from pass phrases read from file or stdin. A DAK is 16 bytes expressed as 32 hexadecimal digits. This option over-rides any <b>-M</b> and <b>-N</b> options previously specified on the command line.  </dd> 
<dt>-<b>e</b></dt> 
<dd>Enforce HomePlug AV length and content rules for phrases. Non-compliant phrases are reported and ignored. Compliant phrases are 12 to 64 7-bit ASCII characters in the range 0x20 (SP) through 0x7F (DEL). Essentially, this includes any character that can be typed on a standard US or UK keyboard, excluding horizontal tab (HT). Be aware that some command shells intercept and act on special characters instead of passing them to the application. In such cases, you may need to include meta characters.  </dd> 
<dt>-<b>L</b> <i>level</i></dt> 
<dd>Set security level. The security level is encoded into the NID. Level <b>0</b> enables pushbutton pairing. Level <b>1</b> disables it. This option has no effect unless a NID is computed.  </dd> 
<dt>-<b>M</b></dt> 
<dd>Uses HomePlug AV rules to compute Network Membership Keys (NMK) from pass phrases read from file or stdin. An NMK is 16 bytes expressed as 32 hexadecimal characters. This option over-rides any <b>-D</b> or <b>-N</b> options previsously specified on the command line.  </dd> 
<dt>-<b>N</b></dt> 
<dd>Uses HomePlug AV rules to compute Network Identification Keys (NID) from pass phrases read from file or stdin. An NID is 7 bytes expressed as 14 hexadecimal digits. This option over-rides any <b>-D</b> or <b>-M</b> options previously specified on the command line.  </dd> 
<dt>-<b>p</b></dt> 
<dd>Print the password, or pass phrase, used to generate each key after each key on stdout. One single space seperates the pass phrase from the key string. The pass phrase consists of all subsequent characters, including spaces, appearing up to the end of the line. Without this option, only the keys are printed.  </dd> 
<dt>-<b>q</b></dt> 
<dd>Enable quiet mode which, for this application, has no effect. This behavior has changed from earlier program versions.  </dd> 
<dt>-<b>v</b></dt> 
<dd>Enable verbose mode which, for this application, prints the input phrase after each key. This behavior has changed from earlier program versions.  </dd> 
<dt>-<b>?</b>,--<b>help</b></dt> 
<dd>Print program help summary on stdout. This option takes precedence over other options on the command line.  </dd> 
<dt>-<b>!</b>,--<b>version</b></dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. Use this option when sending screen dumps to Atheros Technical Support so that they know exactly which version of the Linux Toolkit you are using.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><b>file</b></dt> 
<dd>Any valid filename. Each file on the command line is read in turn and output is written to stdout, much like the <b>cat</b> utility. Input is read from the console when no filenames are specified.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command reads file <b>example.keys</b> and prints the SHA256 key for each phrase in that file. An SHA256 key is 128 bits or 32 bytes expressed as 32 hexadecimal digits. SHA256 keys are the default output when no key type is specified. SHA256 is a public domain standard, not a HomePlug AV standard.</p>

<p> <br/> # hpavkeys example.keys <br/> EA41A2383355FA7CA3B467DF0848A8EB9C41591BE53696C5F45DDAF621784F07 <br/> 4E76AD8354461437C04EF9B9B242540B6406D782FF2C3FB28AFDAB5B423F88FE <br/> 71C480DF93D6AE2F1EFAD1447C66C9525E316218CF51FC8D9ED832F2DAF18B73 <br/> 7257DF11A035A49119FD881F20AA7FE88970F1A034E4BBBF2D50FAB0D0239F25 <br/> FAC202F439E47EB5EACF6B9CC4151BF6B2B6E736A79BCAB0F589C63BCB78D16B</p>

<p>The following command reads file <b>example.keys</b> and prints the DAK for each phrase in that file. Input phrases are checked for HomePlugAV compliance and illegal phrases are reported then ignored. A legal HomePlug pass phrase is 12 to 64 characters consisting of ASCII characters ' ' through '~'. Essentially, these are the only characters that one can enter on a standard English keyboard.</p>

<p> <br/> # hpavkeys -D example.keys <br/> F084B4E8F6069FF1300C9BDB812367FF <br/> 7A6F36AC0DF1031CF04C5AF8DC0A70F0 <br/> 910B3D08D309BCE66452DBB40FDCB551 <br/> 309743236F0403C450A718494825FC02 <br/> 3C94A168BDF4BC19AA111BAB930171A5 <br/> 72D6E17E6756CD778F59FAFC6BF6D2B6 <br/> 914EB1D58AB66461A27794BFF648C04F <br/> 7B7C094380A6E26F9F4618884C81DB63 <br/> 08AE750B07884E2C380BDCEDBC28D2C8 <br/> F8EE1AC7F4234A3F724D21F8B837B547</p>

<p>The following example reads the same file as above but prints the NMK for each phrase, instead of the DAK. The keys printed here have different values because the <b>HomePlug AV Specification</b> requires different hash algorithms for the DAK and NMK. Don't mix them up.</p>
<p> <br/> # hpavkeys -M example.keys <br/> B59319D7E8157BA001B018669CCEE30D <br/> F2B0C7F6C355981EBDD484FF49957420 <br/> 54CB8AB1235896E45E6B643C7BF11ADB <br/> 75CD66973ED683E041F8AC37ACA88B58 <br/> E20A0A69A3C6326C623202D3F42AF416 <br/> 1671D61F305E81BAF000D58AF09888D5 <br/> 05EFD9C9452BF8415D84BB1C415EE52A <br/> 56F3C7F539D4F8F5EEC00E63F11A8DEC <br/> 9718D29451897404DA2719CB80CA2ADA <br/> E5A7C020E0889A0265759D80DB3F9834</p>
<p>The following command reads the same file as above but prints the pass phrase because the <b>-v</b> option is specified. Keys are printed as 32 hex digits then one space then the phrase. Spaces are significant within the phrase. Printed phrases start in column 34 and continue to the end of the line.</p>
<p> <br/> # hpavkeys -M example.keys -v <br/> B59319D7E8157BA001B018669CCEE30D HomePlugAV0123 <br/> F2B0C7F6C355981EBDD484FF49957420 01234567890123456789 <br/> 54CB8AB1235896E45E6B643C7BF11ADB abcdefghijklmnopqrstuvwxyz <br/> 75CD66973ED683E041F8AC37ACA88B58 I love my dog . <br/> E20A0A69A3C6326C623202D3F42AF416 A.B.C.D.E.F.G.H.I.J.K.L.M.N.O.P.Q.R.S.T.U.V.W.X.Y.Z <br/> 1671D61F305E81BAF000D58AF09888D5 ~!@#$%^&amp;*()_-`{}[]&quot;:;'&lt;&gt;./? <br/> 05EFD9C9452BF8415D84BB1C415EE52A QWRT-YPSD-FGHJ-KLZX <br/> 56F3C7F539D4F8F5EEC00E63F11A8DEC The quick brown fox jumped over the lazy dog. <br/> 9718D29451897404DA2719CB80CA2ADA Super-Duper Electrosonic Frepitator SSEI43 <br/> E5A7C020E0889A0265759D80DB3F9834 A = 3 * (5+2) - 1045</p>
 <h2>TIPS&amp;TRICKS</h2>
<p>The following example illustrates an unusual case where passwords start with dash (&quot;<b>-</b>&quot;). Program <b>hpavkey</b> assumes that the dash is an option prefix which is incorrect in this case. An error occurs because option <b>-H</b> is illegal.</p>

<p> <br/> # hpavkey -vM -HomePlugAV -HomePlugAV123 <br/> hpavkey: Operation canceled: Option 'H' has no meaning</p>

<p>One solution is to insert the keys verbatim in a password file, in this case <b>password.txt</b>, then run program <b>hpavkeys</b> on that file.</p>

<p> <br/> # hpavkeys -vM password.txt <br/> 80B74B14E92A739AD41ACDC377451D1B -HomePlugAV <br/> 1A46BDE6F75209292FDFC4CCE4D19B4E -HomePlugAV123</p>
 <h2>REFERENCES</h2>
<p>See the <b>HomePlug AV Specification</b> for more information on encryption keys, pass phrases and hash algorithms used. See standard <b>FIPS180-2 sec 5.3.2</b> for more information on SHA256 encoding.</p>
 <h2>DISCLAIMER</h2>
<p>Qualcomm Atheros reserves the right to modify program names, functionality, input format or output format in future toolkit releases without any obligation to notify or compensate toolkit users.</p>
 <h2>SEE ALSO</h2>
<p><b>hpavkey</b>(<b>1</b>), <b>keys</b>(<b>1</b>), <b>mac2pw</b>(<b>1</b>), <b>mac2pwd</b>(<b>1</b>), <b>rkey</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier</p>

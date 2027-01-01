---
title: "efisecdb(1)"
name: "efisecdb"
section: "1"
letter: "e"
url: "/docs/linux/man/1-efisecdb/"
description: "efisecdb – utility for managing UEFI signature lists"
---

<p><b>efisecdb</b> - utility for managing UEFI signature lists</p> <h2>SYNOPSIS</h2>
<pre><code>efisecdb [-s SORT] [-i file [-i file] ...] [-g guid ⟨-a | -r⟩ ⟨[-t hash-type] -h hash | -c file⟩ [-g guid ⟨-a | -r⟩ ⟨[-t hash-type] -h hash | -c file⟩] ...] ⟨-d [-A] | -o file | -L⟩</code></pre><h2>DESCRIPTION</h2>
<p><b>efisecdb</b> is a command line utility for management of UEFI signature lists in detached files. That is, it's for command line generation and management of files in the format of KEK, DB, and DBX.</p>
<p>Operation occurs in three phases:</p>
<dl> 
<dt>1.</dt> 
<dd>Loading of security databases specified with <b>--input</b></dd> 
<dt>2.</dt> 
<dd>Left-to-right processing of other options, using <b>--hash-type,</b> <b>--owner-guid,</b> <b>--add,</b> and <b>--remove</b> as state to build selectors to add or remove hashes and certificates specified by <b>--hash</b> and <b>--certificate</b>.</dd> 
<dt>3.</dt> 
<dd>Generation of output</dd>
</dl>
<p>The accumulated state is persistent; once an Owner GUID, Add or Delete operation, or hash type are specified, they need only be present again to change the operations that follow. Operations are added to the list to process when <b>-h</b> <i>hash</i> or <b>-c</b> <i>cert</i> are specified, and are processed in the order they appear. Additionally, at least one <b>-g</b> argument and either <b>--add</b> or <b>--remove</b> must appear before the first use of <b>-h</b> <i>hash</i> or <b>-c</b> <i>cert</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt>⟨<b>-s</b> | <b>--sort</b>⟩ ⟨<i>all</i> | <i>data</i> | <i>none</i> | <i>type</i>⟩</dt> 
<dd>Sort by data after sorting and grouping entry types, entry data, no sorting, or by entry type</dd> 
<dt>⟨<b>-s</b> | <b>--sort</b>⟩ ⟨<i>ascending</i> | <i>descending</i>⟩</dt> 
<dd>Sort in ascending or descending order</dd> 
<dt><b>-i</b> <i>file</i> | <b>--infile</b> <i>file</i></dt> 
<dd>Read EFI Security Database from <i>file</i></dd> 
<dt><b>-g</b> <i>guid</i> | <b>--owner-guid</b> <i>guid</i></dt> 
<dd>Use the specified GUID or symbolic refrence (i.e. {empty}) for forthcoming addition and removal operations</dd> 
<dt><b>-a</b> | <b>--add</b> | <b>-r</b> | <b>--remove</b></dt> 
<dd>Select <i>add</i> or <i>remove</i> for forthcoming operations</dd> 
<dt><b>-t</b> <i>hash-type</i> | <b>--hash-type</b> <i>hash-type</i></dt> 
<dd>Select <i>hash-type</i> for forthcoming addition and removal operations (default <i>sha256</i>) <p>Use hash-type <i>help</i> to list supported hash types.</p> </dd> 
<dt><b>-h</b> <i>hash</i> | <b>--hash</b> <i>hash</i></dt> 
<dd>Add or remove the specified hash</dd> 
<dt><b>-c</b> <i>file</i> | <b>--certificate</b> <i>file</i></dt> 
<dd>Add or remove the specified certificate</dd> 
<dt><b>-d</b> | <b>--dump</b></dt> 
<dd>Produce a hex dump of the output</dd> 
<dt><b>-A</b> | <b>--annotate</b></dt> 
<dd>Annotate the hex dump produced by <b>--dump</b></dd> 
<dt><b>-o</b> <i>file</i> | <b>--outfile</b> <i>file</i></dt> 
<dd>Write EFI Security Database to <i>file</i></dd> 
<dt><b>-L</b> | <b>--list-guids</b></dt> 
<dd>List the well known guids <p>The output is tab delimited: GUID short_name desription</p> </dd>
</dl> <h2>EXAMPLES</h2> <h3>Dumping the current system's <i>DBX</i> database with annotations</h3> <pre>host:~$ <b>efisecdb -d -A -i /sys/firmware/efi/efivars/dbx-d719b2cb-3d3a-4596-a3bc-dad00e67656f</b>
00000000  26 16 c4 c1 4c 50 92 40  ac a9 41 f9 36 93 43 28  |&amp;...LP.@..A.6.C(|  esl[0].signature_type = {sha256}
00000010  60 00 00 00                                       |....|              esl[0].signature_list_size = 96
00000014              00 00 00 00                               |....|          esl[0].signature_header_size = 0
00000018                           30 00 00 00                      |0...|      esl[0].signature_size = 48
0000001c                                                                        esl[0].signature_header (end:0x0000001c)
0000001c                                       bd 9a fa 77              |...w|  esl[0].signature[0].owner = {microsoft}
00000020  59 03 32 4d bd 60 28 f4  e7 8f 78 4b              |Y.2M.`(...xK|
0000002c                                       fe cf b2 32              |...2|  esl[0].signature[0].data (end:0x0000004c)
00000030  d1 2e 99 4b 6d 48 5d 2c  71 67 72 8a a5 52 59 84  |...KmH],qgr..RY.|
00000040  ad 5c a6 1e 75 16 22 1f  07 9a 14 36              |...u.&quot;....6|
0000004c                                       bd 9a fa 77              |...w|  esl[0].signature[1].owner = {microsoft}
00000050  59 03 32 4d bd 60 28 f4  e7 8f 78 4b              |Y.2M.`(...xK|
0000005c                                       fe 63 a8 4f              |.c.O|  esl[0].signature[1].data (end:0x0000007c)
00000060  78 2c c9 d3 fc f2 cc f9  fc 11 fb d0 37 60 87 87  |x,..........7`..|
00000070  58 d2 62 85 ed 12 66 9b  dc 6e 6d 01              |X.b...f..nm.|
0000007c</pre>  <h3>Building a new EFI Security Database for use as <i>KEK</i>, replacing one certificate.</h3> <pre># Figure out the original cert... the easy way
host:~$ <b>strings KEK-* | grep microsoft.*crt</b>
Dhttp://www.microsoft.com/pki/certs/MicCorThiParMarRoo_2010-10-05.crt0
# Find it, because --export isn't implemented yet
host:~$ <b>wget \</b>
<b>        --user-agent='Mozilla/5.0 (Windows NT 10.0; WOW64; Trident/7.0; rv:11.0) like Gecko' \</b>
<b>        http://www.microsoft.com/pki/certs/MicCorThiParMarRoo_2010-10-05.crt</b>
--2020-06-04 20:41:27--  http://www.microsoft.com/pki/certs/MicCorThiParMarRoo_2010-10-05.crt
Resolving www.microsoft.com (www.microsoft.com)... 2600:141b:800:287::356e, 2600:141b:800:2a0::356e, 23.43.254.254
Connecting to www.microsoft.com (www.microsoft.com)|2600:141b:800:287::356e|:80... connected.
HTTP request sent, awaiting response... 200 OK
Length: 1539 (1.5K) [application/octet-stream]
Saving to: ‘MicCorThiParMarRoo_2010-10-05.crt’
MicCorThiParMarRoo_ 100%[===================&gt;]   1.50K  --.-KB/s    in 0s
2020-06-04 20:41:27 (177 MB/s) - ‘MicCorThiParMarRoo_2010-10-05.crt’ saved [1539/1539]
# Pick a GUID-like object, any GUID-like object...
host:~$ <b>uuidgen</b>
aab3960c-501e-485e-ac59-62805970a3dd
# Remove the old KEK entry and add a different one
host:~$ <b>efisecdb -i KEK-8be4df61-93ca-11d2-aa0d-00e098032b8c \</b>
<b>        -g {microsoft} -r -c MicCorThiParMarRoo_2010-10-05.crt \</b>
<b>        -g aab3960c-501e-485e-ac59-62805970a3dd -a -c pjkek.cer \</b>
<b>        -o newkek.bin</b></pre>  <h3>Searching the list of well-known GUIDs</h3> <pre>host:~$ <b>efisecdb -L | grep shim</b>
{605dab50-e046-4300-abb6-3dd810dd8b23}	{shim}	shim</pre>  <h2>STANDARDS</h2>
<p>UEFI Specification Working Group, <i>Unified Extensible Firmware Interface (UEFI) Specification Version 2.8</i>, <i>Unified Extensible Firmware Interface Forum</i>, https://uefi.org/specifications , March 2019.</p> <h2>SEE ALSO</h2>
<p>authvar(1), efikeygen(1), pesign(1)</p> <h2>AUTHORS</h2>
<p>Peter Jones</p> <h2>BUGS</h2>
<p><b>efisecdb</b> is currently lacking several useful features:</p>
<dl> 
<dt><b>•</b></dt> 
<dd>positional exporting of certificates</dd> 
<dt><b>•</b></dt> 
<dd><b>--dump</b> and <b>--annotate</b> do not adjust the output width for the terminal</dd> 
<dt><b>•</b></dt> 
<dd>certificates can't be specified for removal by their <i>ToBeSigned</i> hash</dd>
</dl>

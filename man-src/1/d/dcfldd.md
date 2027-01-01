---

title: "dcfldd(1)"
name: "dcfldd"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dcfldd/"
description: "dcfldd – enhanced version of dd for forensics and security"
---

<p><b>dcfldd </b>- enhanced version of dd for forensics and security <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>dcfldd [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>Copy a file, converting and formatting according to the options.</p>
<p><b>dcfldd</b> was initially developed at Department of Defense Computer Forensics Lab (DCFL). This tool is based on the dd program with the following additional features:</p>
<ul> <li>Hashing on-the-fly: <b>dcfldd</b> can hash the input data as it is being transferred, helping to ensure data integrity.</li> <li>Status output: <b>dcfldd</b> can update the user of its progress in terms of the amount of data transferred and how much longer operation will take.</li> <li>Flexible disk wipes: <b>dcfldd</b> can be used to wipe disks quickly and with a known pattern if desired.</li> <li>Image/wipe verify: <b>dcfldd</b> can verify that a target drive is a bit-for-bit match of the specified input file or pattern.</li> <li>Multiple outputs: <b>dcfldd</b> can output to multiple files or disks at the same time.</li> <li>Split output: <b>dcfldd</b> can split output to multiple files with more configurability than the split command.</li> <li>Piped output and logs: <b>dcfldd</b> can send all its log data and output to commands as well as files natively.</li> <li>When dd uses a default block size (bs, ibs, obs) of 512 bytes, <b>dcfldd</b> uses 32768 bytes (32 KiB) which is HUGELY more efficient.</li> <li>The following options are present in <b>dcfldd</b> but not in dd: ALGORITHMlog:, errlog, hash, hashconv, hashformat, hashlog, hashlog:, hashwindow, limit, of:, pattern, sizeprobe, split, splitformat, statusinterval, textpattern, totalhashformat, verifylog, verifylog:, vf.</li>
</ul>
<p><b>dcfldd</b> supports the following letters to specify amount of data: k for kilo, M for Mega, G for Giga, T for Tera, P for Peta, E for Exa, Z for Zetta and Y for Yotta. E.g. 10M is equal to 10 MiB. See the BLOCKS AND BYTES section to get other possibilities.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>bs=BYTES</b></dt> 
<dd>Force ibs=BYTES and obs=BYTES. Default value is 32768 (32KiB). See BLOCKS AND BYTES section. Warning: the block size will be created in RAM. Make sure you have sufficient amount of free memory.</dd> 
<dt><b>cbs=BYTES</b></dt> 
<dd>Convert BYTES bytes at a time. (see BLOCKS AND BYTES section)</dd> 
<dt><b>conv=KEYWORDS</b></dt> 
<dd>Convert the file as per the comma separated keyword list.</dd> 
<dt><b>count=BLOCKS</b></dt> 
<dd>Copy only BLOCKS input blocks. (see BLOCKS AND BYTES section)</dd> 
<dt><b>limit=BYTES</b></dt> 
<dd>Similar to count but using BYTES instead of BLOCKS. (see BLOCKS AND BYTES section)</dd> 
<dt><b>ibs=BYTES</b></dt> 
<dd>Read BYTES bytes at a time. (see BLOCKS AND BYTES section)</dd> 
<dt><b>if=FILE</b></dt> 
<dd>Read from FILE instead of stdin. (see BLOCKS AND BYTES section)</dd> 
<dt><b>obs=BYTES</b></dt> 
<dd>Write BYTES bytes at a time. (see BLOCKS AND BYTES section)</dd> 
<dt><b>of=FILE</b></dt> 
<dd>Write to FILE instead of stdout. NOTE: of=FILE may be used several times to write output to multiple files simultaneously.</dd> 
<dt><b>of:=COMMAND</b></dt> 
<dd>Exec and write output to process COMMAND.</dd> 
<dt><b>seek=BLOCKS</b></dt> 
<dd>Skip BLOCKS obs-sized blocks at start of output. (see BLOCKS AND BYTES section)</dd> 
<dt><b>skip=BLOCKS</b></dt> 
<dd>Skip BLOCKS ibs-sized blocks at start of input. (see BLOCKS AND BYTES section)</dd> 
<dt><b>pattern=HEX</b></dt> 
<dd>Use the specified binary pattern as input. You can use a byte only.</dd> 
<dt><b>textpattern=TEXT</b></dt> 
<dd>Use repeating TEXT as input. You can use a character only.</dd> 
<dt><b>errlog=FILE</b></dt> 
<dd>Send error messages to FILE as well as stderr.</dd> 
<dt><b>hash=NAME</b></dt> 
<dd>Do hash calculation in parallel with the disk reading. Either md5, sha1, sha256, sha384 or sha512 can be used. Default algorithm is md5. To select multiple algorithms to run simultaneously enter the names in a comma separated list.</dd> 
<dt><b>hashlog=FILE</b></dt> 
<dd>Send hash output to FILE instead of stderr. If you are using multiple hash algorithms you can send each to a separate file using the convention ALGORITHMlog=FILE, for example md5log=FILE1, sha1log=FILE2, etc.</dd> 
<dt><b>hashwindow=BYTES</b></dt> 
<dd>Perform a hash on every BYTES amount of data. The partial results will be shown in screen. The default hash is md5 but you can use hash= option to choose other.</dd> 
<dt><b>hashlog:=COMMAND</b></dt> 
<dd>Exec and write hashlog to process COMMAND.</dd> 
<dt><b>ALGORITHMlog:=COMMAND</b></dt> 
<dd>Also works in the same fashion of hashlog:=COMMAND.</dd> 
<dt><b>hashconv=[before|after]</b></dt> 
<dd>Perform the hashing before or after the conversions.</dd> 
<dt><b>hashformat=FORMAT</b></dt> 
<dd>Display each hashwindow according to FORMAT the hash format mini-language is described below.</dd> 
<dt><b>totalhashformat=FORMAT</b></dt> 
<dd>Display the total hash value according to FORMAT the hash format mini-language is described below.</dd> 
<dt><b>status=[on|off]</b></dt> 
<dd>Display a continual status message on stderr. Default state is &quot;on&quot;.</dd> 
<dt><b>statusinterval=N</b></dt> 
<dd>Update the status message every N blocks. Default value is 256.</dd> 
<dt><b>sizeprobe=[if|of|BYTES]</b></dt> 
<dd>Determine the size of the input or output file or an amount of BYTES for use with status messages. This option gives you a percentage indicator around the sizeprobe value. WARNING: do not use this option against a tape device. (see BLOCKS AND BYTES section)</dd> 
<dt><b>split=BYTES</b></dt> 
<dd>Write every BYTES amount of data to a new file. This operation applies to any of=FILE that follows (split= must be put before of=). (see BLOCKS AND BYTES section)</dd> 
<dt><b>splitformat=[TEXT|MAC|WIN]</b></dt> 
<dd>The file extension format for split operation. You may use &quot;a&quot; for letters and &quot;n&quot; for numbers. If you use annn, an extension started as a000 will be appended; the last possible extension for this format will be z999. splitformat=an will provide a0, a1, a2, a3, a4, a5, a6, a7, a8, a9, b0, b1, b2, b3... If nothing is specified the default format is &quot;nnn&quot;. NOTE: the split and splitformat options take effect only for output files (option of=) specified AFTER these options appear in the command line (e.g. split=50M splitformat=annn of=/tmp/test.iso). Likewise, you may specify it several times for different output files within the same command line. You may use as many digits in any combination you would like. E.g. &quot;anaannnaana&quot; would be valid, but a quite insane (see BLOCKS AND BYTES section). Other possible approach is MAC. If &quot;MAC&quot; is used, a suffix dmg and several dmgpart will be appended. In other words, it will generate a partial disk image file, used by the Mac OS X operating system. dmgpart files are usually provided with a corresponding dmg file, which is the master file for the split archive. If dmg is opened in Mac OS X, all dmgpart will be read too. The last option is WIN, which will automatically output file naming of foo.001, foo.002, ..., foo.999, foo.1000, ....</dd> 
<dt><b>vf=FILE</b></dt> 
<dd>Verify that FILE matches the specified input.</dd> 
<dt><b>verifylog=FILE</b></dt> 
<dd>Send verify results to FILE instead of stderr.</dd> 
<dt><b>verifylog:=COMMAND</b></dt> 
<dd>Exec and write verify results to process COMMAND.</dd> 
<dt><b>diffwr=[on|off]</b></dt> 
<dd>Only write to output if destination block content differs. This operation applies to any of=FILE that follows (diffwr= must be put before any of=).</dd> 
<dt><b><b>--help</b></b></dt> 
<dd>Display a help page and exit.</dd> 
<dt><b><b>--version</b></b></dt> 
<dd>Output version information and exit.</dd>
</dl> <h2>BLOCKS AND BYTES</h2>
<p>BLOCKS and BYTES may be followed by the following multiplicative suffixes: xM M, c 1, w 2, b 512, kD 1000, k 1024, MD 1,000,000, M 1,048,576, GD 1,000,000,000, G 1,073,741,824, and so on for T, P, E, Z, Y.</p> <h2>KEYWORDS</h2>
<p>Each KEYWORD may be:</p>
<dl> 
<dt><b>ascii</b></dt> 
<dd>From EBCDIC to ASCII.</dd> 
<dt><b>ebcdic</b></dt> 
<dd>From ASCII to EBCDIC.</dd> 
<dt><b>ibm</b></dt> 
<dd>From ASCII to alternated EBCDIC.</dd> 
<dt><b>block</b></dt> 
<dd>Pad newline-terminated records with spaces to cbs-size.</dd> 
<dt><b>unblock</b></dt> 
<dd>Replace trailing spaces in cbs-size records with newline.</dd> 
<dt><b>lcase</b></dt> 
<dd>Change upper case to lower case.</dd> 
<dt><b>notrunc</b></dt> 
<dd>Do not truncate the output file.</dd> 
<dt><b>ucase</b></dt> 
<dd>Change lower case to upper case.</dd> 
<dt><b>swab</b></dt> 
<dd>Swap every pair of input bytes.</dd> 
<dt><b>noerror</b></dt> 
<dd>Continue after read errors.</dd> 
<dt><b>sync</b></dt> 
<dd>Pad every input block with NULs to ibs-size. When used with block or unblock, pad with spaces rather than NULs.</dd>
</dl> <h2>FORMAT</h2>
<p>The structure of FORMAT may contain any valid text and special variables. The built-in variables are the following format: #variable_name#. To pass FORMAT strings to the program from a command line, it may be</p>
<dl> 
<dt><b>necessary to surround your FORMAT strings with &quot;quotes.&quot;</b></dt> 
<dd>The built-in variables are listed below:</dd> 
<dt><b>window_start</b></dt> 
<dd>The beginning byte offset of the hashwindow.</dd> 
<dt><b>window_end</b></dt> 
<dd>The ending byte offset of the hashwindow.</dd> 
<dt><b>block_start</b></dt> 
<dd>The beginning block (by input blocksize) of the window.</dd> 
<dt><b>block_end</b></dt> 
<dd>The ending block (by input blocksize) of the hash window.</dd> 
<dt><b>hash</b></dt> 
<dd>The hash value.</dd> 
<dt><b>algorithm</b></dt> 
<dd>The name of the hash algorithm.</dd>
</dl>
<p>For example, the default FORMAT for hashformat and totalhashformat are:</p>

<pre>    hashformat=&quot;#window_start# - #window_end#: #hash#&quot; totalhashformat=&quot;Total (#algorithm#): #hash#&quot;
</pre><p>The FORMAT structure accepts the following escape codes:</p><dl> 
<dt><b>\n</b></dt> 
<dd>Newline</dd> 
<dt><b>\t</b></dt> 
<dd>Tab</dd> 
<dt><b>\r</b></dt> 
<dd>Carriage return</dd> 
<dt><b>\</b></dt> 
<dd>Insert the '\' character</dd> 
<dt><b>##</b></dt> 
<dd>Insert the '#' character as text, not a variable</dd>
</dl> <h2>EXAMPLES</h2>
<p>Each following line will create a 100 MiB file containing zeros:</p>

<pre>    $ dcfldd if=/dev/zero of=test bs=1M count=100
    $ dcfldd if=/dev/zero of=test bs=100M count=1
    $ dcfldd if=/dev/zero of=test bs=50M count=2
    $ dcfldd if=/dev/zero of=test limit=100M
</pre><p>To create a copy (forensics image) from a disk called /dev/sdb inside a file, using input/output blocks of 4096 bytes (4 KiB) instead of 32 KiB (default):</p>
<pre>    $ dcfldd if=/dev/sdb bs=4096 of=sdb.img
</pre><p>As the last example, plus calculating MD5 and SHA256 hashes, putting the results inside sdb.md5 and sdb.sha256. It is very useful for forensics works because the hashes will be processed in real time, avoiding a waste of time to make something as 'dd + md5 + sha256'. Considering that I/O disk is very slow and RAM is very fast, the hashes will be calculated, bit per bit in memory, when the next portion of the disk is read. When all disk was read, all hashes are now ready.</p>
<pre>    $ dcfldd if=/dev/sdb bs=4096 hash=md5,sha256 md5log=sdb.md5 sha256log=sdb.sha256 of=sdb.img
</pre><p>To validate the image file against the original source:</p>
<pre>    $ dcfldd if=/dev/sdb vf=sdb.img
</pre><p>Splitting the image in 500 MiB slices, using the default bs value (32 KiB). Note that split= must be put before of= to work:</p>
<pre>    $ dcfldd if=/dev/sdb split=500M of=sdb.img
</pre><p>At the last example, using from a0000 up to z9999 as suffix for each split file:</p>
<pre>    $ dcfldd if=/dev/sdb split=500M splitformat=annnn of=sdb.img
</pre><p>Now, <b>dcfldd</b> will work byte per byte (bs=1) and will hop 1056087439 bytes. After this, <b>dcfldd</b> will collect 200000 bytes and write the results to a file called airplane.jpg.</p>
<pre>    $ dcfldd if=/dev/sda3 bs=1 skip=1056087439 count=200000 of=airplane.jpg
</pre><p>In the last example, the same result could be obtained using &quot;limit&quot; instead of &quot;count&quot;. The main difference is that count uses 200000*bs and limit uses 200000 bytes (regardless of the value declared in bs option):</p>
<pre>    $ dcfldd if=/dev/sda3 bs=1 skip=1056087439 limit=200000 of=airplane.jpg
</pre><p>To write something inside a file, you can use seek. Suppose you want to write a message from a file called message.txt inside a file called target.iso, hopping 200000 bytes from start of file:</p>
<pre>    $ dcfldd if=message.txt bs=1 seek=200000 of=target.iso
</pre><p><b>dcfldd</b> also can send a result to be processed by an external command:</p>
<pre>    $ dcfldd if=text.txt  of:=&quot;cat | sort -u&quot;
</pre><p>To convert a file from ASCII to EBCDIC:</p>
<pre>    $ dcfldd if=text.asc conv=ebcdic of=text.ebcdic
</pre><p>To convert a file from EBCDIC to ASCII:</p>
<pre>    $ dcfldd if=text.ebcdic conv=ascii of=text.asc
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dd/">dd</a></b>(1)</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at https://github.com/resurrecting-open-source-projects/<b>dcfldd</b>/issues</p> <h2>AUTHORS</h2>
<p><b>dcfldd</b> was originally written by Nicholas Harbour. Currently is maintained by some volunteers.</p>
<p>GNU dd was written by Paul Rubin, David MacKenzie and Stuart Kemp.</p>
<p>This manpage was written by dd authors, Nicholas Harbour, Joao Eriberto Mota Filho and others.</p>

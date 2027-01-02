---
title: "rabbitsign(1)"
name: "rabbitsign"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rabbitsign/"
description: "rabbitsign – sign applications for TI graphing calculators"
---

<p>rabbitsign – sign applications for TI graphing calculators</p> <h2>SYNOPSIS</h2>
<p>rabbitsign [ options ] [ -o appfile ] [ -k keyfile ] hexfile ...</p><p>rabbitsign [ options ] [ -k keyfile ] -c hexfile ...</p><h2>DESCRIPTION</h2>
<p><b>rabbitsign</b> is an implementation of Texas Instruments' Rabin and RSA signing algorithms, as used on the TI-73, TI-83 Plus, TI-84 Plus, TI-89, and TI-92 Plus graphing calculators. These algorithms are used to sign Flash applications and operating systems so that the calculator can recognize them as valid.</p>
<p><b>rabbitsign</b>, like Texas Instruments' official signing programs, needs a private key (a pair of large prime numbers) to sign apps. In order for the app to be accepted, the corresponding public key (their product) must be present on the calculator. As of this writing, the ``shareware'' private key number 0104, used for signing applications for the TI-83 Plus and TI-84 Plus, is available through TI's SDK. Unfortunately, the OS signing keys, as well as the app signing keys for the TI-73, TI-89, and TI-92 Plus, have not been released, which means that only TI can sign apps and OSes for those calculators.</p>
 <h3>OPTIONS</h3>
<dl> 
<dt><b>-a</b></dt> 
<dd>Attempt to match the output of Peter-Martijn Kuipers' <b>appsign</b> program, for testing purposes. The resulting output file will have Unix-style line termination, and hence will not be compatible with all programs. This option is not recommended for ordinary use.</dd> 
<dt><b>-b</b></dt> 
<dd>Assume input files are raw binary files. If this option is not given, the file type is detected automatically.</dd> 
<dt><b>-c</b></dt> 
<dd>Do not sign apps; instead, check that the signatures of the specified apps are valid. Exit status is 0 if all apps are valid, 1 if one or more apps fail, or 2 if there is a non-mathematical error.</dd> 
<dt><b>-f</b></dt> 
<dd>Ignore non-fatal errors, and force the application to be signed if possible. (All of these messages are there for a reason, though, and chances are that if your app generates any of them, it will also either fail validation or crash the calculator. You have been warned.)</dd> 
<dt><b>-g</b></dt> 
<dd>Write the output file in GraphLink ``TIFL'' format. (By default and for historical reasons, apps and OSes for the TI-73 and TI-83 Plus are written in plain TI Hex format instead; you can use <b>packxxk</b>(1) to convert these files into TIFL format.) Apps and OSes for the TI-89 and TI-92 Plus are always written in TIFL format. See <b>APPLICATION</b> <b>FILE FORMATS</b> below for more information.</dd> 
<dt><b>-k</b> <i>keyfile</i></dt> 
<dd>Read signing and/or validation keys from the given file. This file must be in one of the formats used by TI's SDK tools. (See <b>KEY</b> <b>FILE FORMATS</b> below.) By default, <b>rabbitsign</b> searches for the key named in the app header (for example, 0104.key for ``shareware'' TI-83 Plus apps.)</dd> 
<dt><b>-K</b> <i>id</i></dt> 
<dd>Search for the key with the given <i>id</i> (a small hexadecimal number) rather than the ID specified in the app header.</dd> 
<dt><b>-n</b></dt> 
<dd>Attempt to sign the program as-is, without modifying the header. (This option may not produce a file that the calculator will actually accept; it is intended for testing and special-purpose signatures, not for ordinary app signing.)</dd> 
<dt><b>-o</b> <i>outfile</i></dt> 
<dd>Specify the output file. By default, output files are named by taking the name of the input file, removing any suffix, and adding a `.app' or `.8xk' suffix depending on whether <b>-g</b> is specified. (If the input file already has a `.app' or `.8xk' suffix, `-signed' is inserted, so `myapp.8xk' becomes `myapp-signed.8xk'.) <p>If `-' is specified as an input file, that indicates the standard input, and the signed result is written by default to the standard output.</p> </dd> 
<dt><b>-p</b></dt> 
<dd>Fix the app pages header. This is not done by default because an incorrect pages header is generally a sign of a much more serious problem.</dd> 
<dt><b>-P</b></dt> 
<dd>If the application ends close to a page boundary, add an additional page to hold the signature. (Application signatures on the TI-73 and TI-83 Plus are not allowed to span a page boundary.) Keep in mind that this is extremely wasteful, as it consumes 16384 bytes of Flash to hold approximately 69 bytes of data; if your application is in this situation, you should consider trying to reduce its size slightly, or alternatively, adding more data to take advantage of the extra Flash page.</dd> 
<dt><b>-q</b></dt> 
<dd>Do not print non-fatal warning messages.</dd> 
<dt><b>-r</b></dt> 
<dd>Re-sign a previously signed app (i.e., discard the previous signature before signing.)</dd> 
<dt><b>-R</b> <i>n</i></dt> 
<dd>For signing TI-73 and TI-83 Plus applications, use root number <i>n</i> (0 ≤ <i>n</i> ≤ 3) rather than the default, root number 0. All four roots are valid, though distinct, signatures, so this option is mainly for debugging. <p>Root 0 is computed so as to be congruent to <i>m</i>^[(<i>p</i>+1)/4] modulo <i>p</i> and <i>m</i>^[(<i>q</i>+1)/4] modulo <i>q</i>. Root 1 is the negation of root 0 modulo <i>p</i>, root 2 the negation modulo <i>q</i>, and root 3 the negation both modulo <i>p</i> and modulo <i>q</i>.</p> <p>This option has no effect when signing OSes or TI-89/92 Plus applications, which use the RSA algorithm rather than Rabin.</p> </dd> 
<dt><b>-t</b> <i>type</i></dt> 
<dd>Explicitly specify the type of program (e.g., `8xk' for a TI-83 Plus application, or `73u' for a TI-73 operating system.) The default behavior is to infer the program type from the name of the input file. (If the input file does not have a recognized suffix, the type is guessed based on the contents of the program header.)</dd> 
<dt><b>-u</b></dt> 
<dd>Disable automatic page detection, and assume input files are unsorted. This means that page boundaries must be defined explicitly. (See <b>APPLICATION FILE FORMATS</b> below.) This option has no effect in binary (<b>-b</b>) mode.</dd> 
<dt><b>-v</b></dt> 
<dd>Be verbose; print out the names of apps and their signatures as they are signed. Use <b>-vv</b> for more detailed information about the computation.</dd> 
<dt><b>--help</b></dt> 
<dd>Print out a summary of options.</dd> 
<dt><b>--version</b></dt> 
<dd>Print out version information.  </dd>
</dl> <h2>APPLICATION FILE FORMATS</h2> <h3>Intel Hex</h3>
<p>Intel hex is a standard ASCII file format used by many PROM programmers, and a common assembler output format. Each line (or ``record'') consists of the following:</p>
<p>:<i>NNAAAATTDDDDDD...CC</i></p>
<dl> 
<dt>:</dt> 
<dd>The first character of the line is a colon; this is just used to identify the format.</dd> 
<dt><i>NN</i></dt> 
<dd>The next two characters are the number of data bytes on this line, written in uppercase ASCII hexadecimal.</dd> 
<dt><i>AAAA</i></dt> 
<dd>The next four digits are the address of the data on this line. <b>rabbitsign</b> only looks at the low 14 bits of this value.</dd> 
<dt><i>TT</i></dt> 
<dd>These two digits identify the ``type'' of the record. Intel hex defines several record types for various addressing models; the only types which are meaningful for TI calculators are types 00 (ordinary data) and 01 (end of file.)</dd> 
<dt><i>DD...</i></dt> 
<dd>2*<i>NN</i> hex digits follow, the actual data.</dd> 
<dt><i>CC</i></dt> 
<dd>Finally, the inverted checksum is added, so that adding up all the bytes on the line gives a total of zero modulo 256. (As an extension, <b>rabbitsign</b> permits you to use two uppercase `X's in place of a checksum.)</dd>
</dl>
<p>Since the address is only 16 bits, this format cannot unambiguously represent applications larger than 64 kilobytes. To enable multi-page applications to be created, <b>rabbitsign</b> attempts to detect page boundaries automatically, starting a new page for each field with a zero address. Thus to create a multi-page app, you can simply concatenate several Intel Hex files, e.g.</p>
<dl> 
 
<dd>cat page0.hex page1.hex | rabbitsign - -o complete.app</dd>
</dl>
<p>This will only work if the records are correctly sorted within each page. (If the assembler does not generate records in order, you can sort the fields yourself using a command such as `sort -k1.8,1.9 -k1.4,1.7'.)</p>
<p>To turn off this automatic page detection, use the <b>-u</b> option. In this case, you must define page boundaries explicitly using the TI Hex format.</p>
 <h3>TI Hex</h3>
<p>``TI'' hex is an extension to Intel hex which provides unambiguous representation of multi-page apps. It adds records of the form</p>
<p>:0200000200<i>NNCC</i></p>
<p>which indicate that subsequent data is placed on relative page number <i>NN</i>. (Keep in mind that the TI-83 and 84 Plus install applications ``backwards,'' so if relative page 0 is stored on absolute page 69, relative page 1 will be stored on absolute page 68, and so forth.)</p>
<p>Some assemblers can generate multi-page data using type 4 records instead of type 2; <b>rabbitsign</b> treats these as equivalent to type 2.</p>
<p>For compatibility with other software which makes certain assumptions about the format, <b>rabbitsign</b> will write 32 bytes per line, and will end lines with a DOS-style carriage return and line feed.</p>
 <h3>GraphLink TIFL</h3>
<p>The standard (newer) GraphLink format consists of a 78-byte binary header which is added to the start of a hex or binary file. The contents of this header are as follows:</p>

<dl> 
<dt>0x00-07</dt> 
<dd>The string `**TIFL**'.</dd> 
<dt>0x08</dt> 
<dd>The major version number (``App ID'') of the application.</dd> 
<dt>0x09</dt> 
<dd>The minor version number (``App Build'') of the application.</dd> 
<dt>0x0A</dt> 
<dd>Flags; apparently intended to indicate whether the contents of the file are binary (0) or TI Hex (1). This value is not, however, set consistently by other software.</dd> 
<dt>0x0B</dt> 
<dd>``Object Type'' field; apparently indicates something about the type of data. Set to 0x88 in most TI-73 and TI-83 Plus files; set to 0 in TI-89 and TI-92 Plus files.</dd> 
<dt>0x0C-0F</dt> 
<dd>Binary-coded decimal month (one byte), day (one byte), and year (two bytes, big endian) when the app was signed.</dd> 
<dt>0x10</dt> 
<dd>Length of the app's name.</dd> 
<dt>0x11-18</dt> 
<dd>Name of the app.</dd> 
<dt>0x19-2F</dt> 
<dd>Reserved, always set to zero.</dd> 
<dt>0x30</dt> 
<dd>Calculator type (0x73 = TI-83 Plus, 0x74 = TI-73, 0x88 = TI-92 Plus, 0x98 = TI-89.)</dd> 
<dt>0x31</dt> 
<dd>Type of data (0x23 = OS upgrade, 0x24 = application, 0x25 = certificate.)</dd> 
<dt>0x32-49</dt> 
<dd>Reserved, always set to zero.</dd> 
<dt>0x4A-4D</dt> 
<dd>Little endian length of the following data (the length of the hex file, not the on-calculator size of the application.)</dd>
</dl>
<p>There also exist multi-part TIFL files, which simply consist of two or more TIFL files concatentated together. (For instance, a software license agreement or a certificate file can be attached to an application.) <b>rabbitsign</b> handles these files in a limited way: it will read only the first section with a recognized data type, ignoring any other data in the file. <b>rabbitsign</b> cannot create multi-part TIFL files, but they can be created using <b>packxxk</b>(1) (or simply using <b><a href="/docs/linux/man/1-cat/">cat</a></b>(1).)</p>
 <h3>Binary</h3>
<p><b>rabbitsign</b> can also read binary app files; they are assumed to be contiguous, so when signing a multi-page app, each page except the last must be filled to a full 16k.</p>
 <h2>KEY FILE FORMATS</h2>
<p>Key files contain the data needed for signing and validating applications. (The portion of the key file used for validating is known as the ``public'' key; the portion used for signing is the ``private'' key. Only the public key is stored on the calculator itself.) Official key files from TI come in two varieties, known as ``Rabin'' and ``RSA'' formats. Note that <b>rabbitsign</b> currently supports using Rabin-type key files to generate RSA signatures, but not the other way around.</p>
 <h3>Rabin key format</h3>
<p>The Rabin key file format is typically used for TI-73 and TI-83 Plus application signing keys. It consists of three lines, each containing a big integer. The first line is the public key, <i>n</i>; the second and third are its two factors, <i>p</i> and <i>q</i>.</p>
<p>Each line begins with two hexadecimal digits, giving the length of the number in bytes, followed by the bytes themselves, written in hexadecimal in little-endian order.</p>
 <h3>RSA key format</h3>
<p>The RSA key file format is typically used for TI-89 and TI-92 Plus application signing keys. It consists of three lines: the key ID, the public key <i>n</i>, and the signing exponent <i>d</i>. (<i>d</i> is the inverse of the validation exponent, 17, modulo ϕ(<i>n</i>), and thus calculating <i>d</i> is computationally equivalent to factoring <i>n</i>.)</p>
<p>The key ID is a short hexadecimal number, which should match the contents of the 811x header field. The numbers <i>n</i> and <i>d</i> are written as big integers, as in the Rabin key format.</p>
 <h2>FILES</h2>
<dl> 
<dt>/usr/local/share/rabbitsign/*.key</dt> 
<dd>Private key files which will be used if the requested key is not found in the current directory.  </dd>
</dl> <h2>BUGS</h2>
<p>Who needs them?</p>
<p><b>rabbitsign</b> accepts keys, applications, and even file names which cause TI's programs to crash or generate invalid signatures.</p>
<p>Some apps which come very close to filling the last page may not be usable with TI-Connect. This is a bug in TI-Connect. Try TiLP.</p>
<p><b>rabbitsign</b> does not always generate the same signature as do TI's programs. This is not a bug; it is simply due to the differences in implementation. There are in fact four valid signatures for every application hash; all four are accepted by the calculator.</p>
<p>If you encounter a valid app which <b>rabbitsign</b> is unable to sign, or worse, generates an invalid signature, this is a serious bug, and I would like to know about it.</p>
 <h2>SEE ALSO</h2>
<p><b>packxxk</b>(1), <b>rskeygen</b>(1)</p>
 <h2>AUTHOR</h2>
<p>Benjamin Moody &lt;floppusmaximus@users.sf.net&gt;</p>

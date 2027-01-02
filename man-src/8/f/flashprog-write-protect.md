---
title: "flashprog-write-protect(8)"
name: "flashprog-write-protect"
section: "8"
letter: "f"
url: "/docs/linux/man/8-flashprog-write-protect/"
description: "flashprog-write-protect – control write-protection settings of flash chips"
---

<p>flashprog-write-protect – control write-protection settings of flash chips</p>
 <h2>SYNOPSIS</h2>
<p>flashprog write-protect [status] &lt;options&gt; flashprog write-protect list &lt;options&gt; flashprog write-protect disable &lt;options&gt; [--temporary] flashprog write-protect enable &lt;options&gt; [--temporary] flashprog write-protect range &lt;options&gt; [--temporary] &lt;start&gt;,&lt;len&gt; flashprog write-protect region &lt;options&gt; [--temporary] &lt;region-name&gt;</p><p>Where generic &lt;options&gt; are:</p><p>-p &lt;programmername&gt;[:&lt;parameters&gt;] [-c &lt;chipname&gt;] [-V[V[V]]] [-o &lt;logfile&gt;] [-h]</p><p>and layout &lt;options&gt; are:</p><p>[(-l|--layout) &lt;layout-file&gt;|--fmap &lt;fmap-file&gt;|--fmap|--ifd]</p><h2>DESCRIPTION</h2>
<p><b>flashprog-write-protect</b> is a utility for reading and writing the write-protection settings of flash chips. Currently, it supports only block protection of SPI NOR chips.</p>
 <h2>OPERATIONS</h2>
<p>You can specify one operation per call. <b>status</b> is the default operation.</p>
<p><b>status</b></p>
<p>Shows the write-protection state, including the currently programmed protection range.</p>
<p><b>list</b></p>
<p>Prints a list of write-protection ranges supported for the flash chip.</p>
<p><b>disable</b></p>
<p>Disables write protection locks. The configured range usually stays as is, but it will be possible to override it.</p>
<p><b>enable</b></p>
<p>Enables write protection locks. The write-protection range should be set before running the enable operation.</p>
<p><b>range</b> &lt;start&gt;,&lt;len&gt;</p>
<p>Configures the protected range. <b>start</b> and <b>length</b> specify the range in decimal, octal (<b>0</b> prefix), or hexadecimal (<b>0x</b> prefix) numbers of bytes. Any zero-length range will unprotect the entire flash (e.g. <b>range 0,0</b>).</p>
<p><b>region</b> &lt;region-name&gt;</p>
<p>Configures the protected range, matching a region of the loaded layout (from a file or flash, see the respective option-descriptions in for possible layout sources).</p>
 <h2>OPTIONS</h2>
<p>All operations require the <b>-p/--programmer</b> option to be used (please see for more information on programmer support and parameters).</p>
<p><b>-p</b>, <b>--programmer</b> &lt;name&gt;[<b>:</b>&lt;parameter&gt;[<b>,</b>&lt;parameter&gt;]...]</p>
<p>Specify the programmer device. This is mandatory for all operations. Please see the manual for a list of currently supported programmers and their parameters.</p>
<p><b>-c</b>, <b>--chip</b> &lt;chipname&gt;</p>
<p>Probe only for the specified flash ROM chip. This option takes the chip name as printed by <b>flashprog -L</b> without the vendor name as parameter. Please note that the chip name is case sensitive.</p>
<p><b>-V</b>, <b>--verbose</b></p>
<p>More verbose output. This option can be supplied multiple times (max. 3 times, i.e. <b>-VVV</b>) for even more debug output.</p>
<p><b>-o</b>, <b>--output</b> &lt;logfile&gt;</p>
<p>Save the full debug log to <b>&lt;logfile&gt;</b>. If the file already exists, it will be overwritten. This is the recommended way to gather logs from flashprog because they will be verbose even if the on-screen messages are not verbose and don't require output redirection.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show a help text and exit.</p>
<p>(<b>-l</b>|<b>--layout</b>) &lt;layout-file&gt;, <b>--fmap-file</b> &lt;fmap-file&gt;, <b>--fmap</b>, <b>--ifd</b></p>
<p>Please see the manual for information about layout files and other layout sources.</p>
<p><b>--temporary</b></p>
<p>When the <b>--temporary</b> option is provided for any operation that alters the flash chip's configuration, flashprog will attempt to write a temporary value that is not stored to flash. This requires special support by the flash chip for a volatile write status register command. The new value will be lost upon reset of the flash chip. Hence, it is futile to use this with external programmers that toggle power to the flash chip (e.g. Dediprog).</p>
 <h2>EXAMPLES</h2>
<p>To just print the current write-protection state of the internal BIOS flash:</p>

<p><b>flashprog write-protect -p internal</b></p><p>or</p>
<p><b>flashprog write-protect status -p internal</b></p><p>To temporarily enable the currently configured range:</p>
<p><b>flashprog write-protect enable -p internal --temporary</b></p>
 <h2>EXIT STATUS</h2>
<p>flashprog exits with 0 on success, 1 on most failures but with 3 if a call to mmap() fails.</p>
 <h2>REQUIREMENTS</h2>
<p>flashprog needs different access permissions for different programmers. See this section in the manual for details.</p>
 <h2>BUGS</h2>
<p>You can report bugs, ask us questions or send success reports via our communication channels listed here: <b>https://www.flashprog.org/Contact</b>.</p>

 <h2>LICENSE</h2>
<p><b>flashprog</b> is covered by the GNU General Public License (GPL), version 2. Some files are additionally available under any later version of the GPL.</p>
 <h2>COPYRIGHT</h2>
<p>Please see the individual files.</p>
<p>This manual page was written by Nico Huber and is derived from the flashprog(8) manual. It is licensed under the terms of the GNU GPL (version 2 or later).</p>

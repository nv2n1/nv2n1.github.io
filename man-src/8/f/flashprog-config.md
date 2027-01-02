---
title: "flashprog-config(8)"
name: "flashprog-config"
section: "8"
letter: "f"
url: "/docs/linux/man/8-flashprog-config/"
description: "flashprog-config – read and write status and configuration registers of flash chips"
---

<p>flashprog-config – read and write status and configuration registers of flash chips</p> <h2>SYNOPSIS</h2>
<p>flashprog config [get] &lt;options&gt; &lt;setting&gt; flashprog config set &lt;options&gt; [--temporary] &lt;setting&gt; &lt;value&gt;</p><p>Where generic &lt;options&gt; are:</p><p>-p &lt;programmername&gt;[:&lt;parameters&gt;] [-c &lt;chipname&gt;] [-V[V[V]]] [-o &lt;logfile&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p><b>flashprog-config</b> is a utility for reading and writing status and configuration register bits of flash chips. Currently, it supports only SPI NOR chips.</p>
 <h2>OPERATIONS</h2>
<p>You can specify one of <b>get</b> or <b>set</b>, or no operation which defaults to reading a setting.</p>
<p><b>get</b> &lt;setting&gt;</p>
<p>Read and print the value of the given setting. See <b>SETTINGS</b> below.</p>
<p><b>set</b> [<b>--temporary</b>] &lt;setting&gt; &lt;value&gt;</p>
<p>Write the given value to the setting. See <b>SETTINGS</b> and <b>VALUES</b> below.</p><p>When the <b>--temporary</b> option is provided, flashprog will attempt to write a temporary value that is not stored to flash. This requires special support by the flash chip for a volatile write status register command. The new value will be lost upon reset of the flash chip. Hence, it is futile to use this with external programmers that toggle power to the flash chip (e.g. Dediprog).</p>  <h2>SETTINGS</h2>
<p><b>qe, quad-enable</b></p>
<p>SPI NOR flash chips often support muxing some of their pins (usually /WP and /HOLD) with additional i/o lines. This enables them to transfer four bits at once when the <b>quad-enable</b> bit is set.</p>
 <h2>VALUES</h2>
<p><b>false</b>, <b>true</b></p>
<p>The values <b>false</b> and <b>true</b> will be converted to <b>0</b> and <b>1</b> respectively.</p>
<p>natural numbers: <b>0</b>, <b>1</b>, ...</p>
<p>When natural numbers are given, the least-significant bits of their binary representation will be written to a setting.</p>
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
<p><b>--temporary</b></p>
<p>Try to use a volatile write status register command. See <b>set</b> under <b>OPERATIONS</b> above.</p>
 <h2>EXAMPLES</h2>
<p>To read the <b>quad-enable</b> setting of the internal BIOS flash:</p>

<p><b>flashprog config -p internal quad-enable</b></p><p>or</p>
<p><b>flashprog config get -p internal quad-enable</b></p><p>To temporarily set the <b>quad-enable</b> bit of a chip connected to an FT4222H:</p>
<p><b>flashprog config set -p ft4222_spi --temporary quad-enable 1</b></p>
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
<p>This manual page was written by Nico Huber and is derived from the manual. It is licensed under the terms of the GNU GPL (version 2 or later).</p>

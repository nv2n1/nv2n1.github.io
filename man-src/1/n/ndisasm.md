---

title: "ndisasm(1)"
name: "ndisasm"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ndisasm/"
description: "ndisasm – the Netwide Disassembler, an 80x86 binary file disassembler"
---

<p>ndisasm – the Netwide Disassembler, an 80x86 binary file disassembler</p> <h2>SYNOPSIS</h2>
<pre><code>ndisasm [ -o origin ] [ -s sync-point [...]]
    [ -a | -i ] [ -b bits ] [ -u ] [ -e
    hdrlen ] [ -p vendor ] [ -k offset,length [...]] infile</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ndisasm</b> command generates a disassembly listing of the binary file infile and directs it to stdout.</p> <h2>OPTIONS</h2>
<p><b>-h</b></p>
<p>Causes <b>ndisasm</b> to exit immediately, after giving a summary of its invocation options.</p>
<p><b>-r</b>|<b>-v</b></p>
<p>Causes <b>ndisasm</b> to exit immediately, after displaying its version number.</p>
<p><b>-o</b> <i>origin</i></p>
<p>Specifies the notional load address for the file. This option causes <b>ndisasm</b> to get the addresses it lists down the left hand margin, and the target addresses of PC-relative jumps and calls, right.</p>
<p><b>-s</b> <i>sync-point</i></p>
<p>Manually specifies a synchronisation address, such that <b>ndisasm</b> will not output any machine instruction which encompasses bytes on both sides of the address. Hence the instruction which starts at that address will be correctly disassembled.</p>
<p><b>-e</b> <i>hdrlen</i></p>
<p>Specifies a number of bytes to discard from the beginning of the file before starting disassembly. This does not count towards the calculation of the disassembly offset: the first <i>disassembled</i> instruction will be shown starting at the given load address.</p>
<p><b>-k</b> <i>offset,length</i></p>
<p>Specifies that <i>length</i> bytes, starting from disassembly offset <i>offset</i>, should be skipped over without generating any output. The skipped bytes still count towards the calculation of the disassembly offset.</p>
<p><b>-a</b>|<b>-i</b></p>
<p>Enables automatic (or intelligent) sync mode, in which <b>ndisasm</b> will attempt to guess where synchronisation should be performed, by means of examining the target addresses of the relative jumps and calls it disassembles.</p>
<p><b>-b</b> <i>bits</i></p>
<p>Specifies 16-, 32- or 64-bit mode. The default is 16-bit mode.</p>
<p><b>-u</b></p>
<p>Specifies 32-bit mode, more compactly than using ‘-b 32’.</p>
<p><b>-p</b> <i>vendor</i></p>
<p>Prefers instructions as defined by <i>vendor</i> in case of a conflict. Known <i>vendor</i> names include <b>intel</b>, <b>amd</b>, <b>cyrix</b>, and <b>idt</b>. The default is <b>intel</b>.</p> <h2>RESTRICTIONS</h2>
<p><b>ndisasm</b> only disassembles binary files: it has no understanding of the header information present in object or executable files. If you want to disassemble an object file, you should probably be using <b><a href="/docs/linux/man/1-objdump/">objdump</a></b>(1).</p>
<p>Auto-sync mode won’t necessarily cure all your synchronisation problems: a sync marker can only be placed automatically if a jump or call instruction is found to refer to it <i>before</i> <b>ndisasm</b> actually disassembles that part of the code. Also, if spurious jumps or calls result from disassembling non-machine-code data, sync markers may get placed in strange places. Feel free to turn auto-sync off and go back to doing it manually if necessary.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-objdump/">objdump</a></b>(1)</p>

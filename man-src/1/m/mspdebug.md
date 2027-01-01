---

title: "mspdebug(1)"
name: "mspdebug"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mspdebug/"
description: "MSPDebug – debugging tool for MSP430 MCUs"
---

<p>MSPDebug – debugging tool for MSP430 MCUs</p> <h2>SYNOPSIS</h2>
<pre><code>mspdebug [options] driver [command ...]</code></pre><h2>DESCRIPTION</h2>
<p>MSPDebug is a command-line tool designed for debugging and programming the MSP430 family of MCUs. It supports the eZ430-F2013, eZ430-RF2500, Launchpad, Chronos, FET430UIF, GoodFET, Olimex MSP430-JTAG-TINY and MSP430-JTAG-ISO programming tools, as well as a simulation mode.</p>
<p>When started with appropriate options, MSPDebug will attempt to connect to the debugging tool specified and identify the device under test. Once connected, the user is presented with a command prompt which can be used to reflash the device memory, inspect memory and registers, set registers, and control the CPU (single step, run and run to breakpoint).</p>
<p>It supports a variety of file formats, described in the section <b>BINARY FORMATS</b> below. It can also be used as a remote stub for <b><a href="/docs/linux/man/1-gdb/">gdb</a></b>(1).</p>
<p>On startup, MSPDebug will look for a file called .mspdebug first in the current directory, and then in the user's home directory. If either file exists, commands will be read and executed from this file before executing any other commands or starting the interactive reader.</p>
<p>Alternatively, a configuration file can be explicitly specified with the <b>-C</b> option.</p> <h2>COMMAND-LINE OPTIONS</h2>
<p>Command-line options accepted by MSPDebug are described below. If commands are specified on the end of the command-line, then they are executed after connecting to the device, and the interactive prompt is not started. Please be aware that commands consisting of multiple words need to be enclosed in quotation marks, otherwise they are treated as single commands. Thus the common prog command would be used as &quot;prog main.elf&quot;. See the section labelled <b>COMMANDS</b> for more information.</p>
<dl> 
<dt>-q</dt> 
<dd>Start in quiet mode. See the &quot;quiet&quot; option described below.</dd> 
<dt>-v <i>voltage</i></dt> 
<dd>Set the programming voltage. The voltage should be specified as an integer in millivolts. It defaults to 3000 (3.0 V).</dd> 
<dt>-j</dt> 
<dd>Use JTAG instead of Spy-Bi-Wire to communicate with the MSP430. This option doesn't work with eZ430 or eZ430-RF2500 devices, which support Spy-Bi-Wire only.</dd> 
<dt>-d <i>device</i></dt> 
<dd>Specify that the driver should connect via a tty device rather than USB. The supported connection methods vary depending on the driver. See the section <b>DRIVERS</b> below for details.</dd> 
<dt>-U <i>bus</i>:<i>device</i></dt> 
<dd>Specify a particular USB device to connect to. Without this option, the first device of the appropriate type is opened.</dd> 
<dt>-s <i>serial</i></dt> 
<dd>Specify a particular USB device serial number to connect to. Use this option to distinguish between multiple devices of the same type.</dd> 
<dt>-n</dt> 
<dd>Do not process the startup file (~/.mspdebug).</dd> 
<dt>-C <i>file</i></dt> 
<dd>Specify an alternative configuration file (default is ~/.mspdebug). If -n is specified as well, no file will be read.</dd> 
<dt>--long-password</dt> 
<dd>When using the flash-bsl driver, send a 32-byte BSL password instead of the standard 16-byte password.</dd> 
<dt>--help</dt> 
<dd>Display a brief help message and exit.</dd> 
<dt>--fet-list</dt> 
<dd>Display a list of chips supported by the FET driver (the driver used for UIF, RF2500 and Olimex devices).</dd> 
<dt>--fet-force-id <i>string</i></dt> 
<dd>When using a FET device, force the connected chip to be recognised by MSPDebug as one of the given type during initialization. This overrides the device ID returned by the FET. The given string should be a chip name in long form, for example &quot;MSP430F2274&quot;.</dd> 
<dt>--fet-skip-close</dt> 
<dd>When using a FET device, skip the JTAG close procedure when disconnecting. With some boards, this removes the need to replug the debugger after use.</dd> 
<dt>--usb-list</dt> 
<dd>List available USB devices and exit.</dd> 
<dt>--force-reset</dt> 
<dd>When using a FET device, always send a reset during initialization. By default, an initialization without reset will be tried first.</dd> 
<dt>--allow-fw-update</dt> 
<dd>When using a V3 FET device via the TI library, allow the library to perform a firmware update if the FET firmware is incompatible with the library.</dd> 
<dt>--require-fw-update <i>image.txt</i></dt> 
<dd>When using a V3 FET device, or certain Olimex devices, force a firmware update using the given firmware image. The firmware format depends on the driver.</dd> 
<dt>--version</dt> 
<dd>Show program version and copyright information.</dd> 
<dt>--embedded</dt> 
<dd>Start mspdebug as an embedded subprocess. See the documentation accompanying the source release for more information on embedded mode.</dd> 
<dt>--bsl-entry-sequence <i>seq</i></dt> 
<dd>Specify a BSL entry sequence. Each character specifies a modem control line transition (R: RTS on, r: RTS off, D: DTR on, d: DTR off). A comma indicates a delay. The entry and exit sequences are separated by a colon. The default value is <b>dR,r,R,r,R,D:dR,DR</b>, for the <b>flash-bsl</b> driver.</dd>
</dl> <h2>DRIVERS</h2>
<p>For drivers supporting both USB and tty access, USB is the default, unless specified otherwise (see <b>-d</b> above).</p>
<p>On Linux, if USB access is used, the kernel driver (if any) is detached from the tty device. If further access to the tty device is needed, unloading and re-loading of the driver (e.g. cdc-acm.ko) is required.</p>
<p>A driver name must be specified on the command line for MSPDebug to connect to. Valid driver names are listed here.</p>
<dl> 
<dt><b>rf2500</b></dt> 
<dd>Connect to an eZ430-RF2500, Launchpad or Chronos device. Only USB connection is supported.</dd> 
<dt><b>olimex</b></dt> 
<dd>Connect to an Olimex MSP430-JTAG-TINY device. Both USB and tty access are supported.</dd> 
<dt><b>olimex-v1</b></dt> 
<dd>Connect to an Olimex MSP430-JTAG-TINY (V1) device. Both USB and tty access are supported. This driver must be used instead of <b>olimex</b> if connecting to a V1 device via a tty interface.</dd> 
<dt><b>olimex-iso</b></dt> 
<dd>Connect to an Olimex MSP430-JTAG-ISO device. Both USB and tty access are supported.</dd> 
<dt><b>olimex-iso-mk2</b></dt> 
<dd>Connect to an Olimex MSP430-JTAG-ISO-MK2 device. Both USB and tty access are supported.</dd> 
<dt><b>sim</b></dt> 
<dd>Do not connect to any hardware device, but instead start in simulation mode. A 64k buffer is allocated to simulate the device memory. <p>During simulation, addresses below 0x0200 are assumed to be IO memory. Programmed IO writes to and from IO memory are handled by the IO simulator, which can be configured and controlled with the <b>simio</b> command, described below.</p> <p>This mode is intended for testing of changes to MSPDebug, and for aiding the disassembly of MSP430 binaries (as all binary and symbol table formats are still usable in this mode).</p> </dd> 
<dt><b>uif</b></dt> 
<dd>Connect to an eZ430-F2013 or a FET430UIF device. The device argument should be the filename of the appropriate tty device. The TI serial converter chips on these devices are supported by newer versions of the Linux kernel, and should appear as /dev/tty<i>XX</i> when attached. <p>USB connection is supported for this driver. The USB interface chip in these devices is a TI3410, which requires a firmware download on startup. MSPDebug will search for a file called ti_3410.fw.ihex in the configured library directory and the current directory. You can specify an alternate location for the file via the <b>MSPDEBUG_TI3410_FW</b> environment variable.</p> </dd> 
<dt><b>uif-bsl</b></dt> 
<dd>Connect to the bootloader on a FET430UIF device. These devices contain MSP430F1612 chips. By sending a special command sequence, you can obtain access to the bootloader and inspect memory on the MSP430F1612 in the programming device itself. <p>Currently, only memory read/write and erase are supported. CPU control via the bootloader is not possible.</p> </dd> 
<dt><b>flash-bsl</b></dt> 
<dd>Connect to the built-in bootloader in MSP430 devices with flash bootloader memory. Devices with ROM bootloaders require another driver. Currently, this driver must mass-erase the device in order to gain access. Read, write, and erase operations are supported. <p>USB connection is not supported for this driver. Connection is via serial port, and bootloader entry is accomplished via the RTS and DTR lines. Connect RTS to the device's TEST pin and DTR to the device's RST pin. Use an appropriate serial level-shifter to make the connection, if necessary. If connecting to a device with non-multiplexed JTAG pins, connect RTS to the device's TCK pin via an inverter.</p> </dd> 
<dt><b>gdbc</b></dt> 
<dd>GDB client mode. Connect to a server which implements the GDB remote protocol and provide an interface to it. To use this driver, specify the remote address in <i>hostname:port</i> format using the <b>-d</b> option.</dd> 
<dt><b>tilib</b></dt> 
<dd>Use the Texas Instruments MSP430.DLL to access the device. The library file (MSP430.DLL for Windows, libmsp430.so for Unix-like systems) must be present in the dynamic loader search path. <p>USB connection is not supported for this driver. This driver supports watchpoints. Note that the <b>-d</b> option for this driver passes its argument straight through to the library's <b>MSP430_Initialize</b> function. Any special argument supported by that function is therefore accessible via the <b>-d</b> option.</p> <p>Automatic device discovery works only on Linux and Windows. On other systems, the appropriate ACM serial node must be explicitly specified.</p> </dd> 
<dt><b>goodfet</b></dt> 
<dd>Connect to a GoodFET device. JTAG mode must be used, and only tty access is supported. This device can be used for memory access (read, erase and program), but CPU control is limited. The CPU may be halted, run and reset, but register access and breakpoints aren't supported.</dd> 
<dt><b>pif</b></dt> 
<dd>Connect to a parallel-port JTAG controller. JTAG mode must be used, and only tty access is supported. Currently, this driver is only supported on Linux, FreeBSD and DragonFly BSD. A parallel port device (ppdev on Linux, ppi on FreeBSD and DragonFly BSD) must be specified via the <b>-d</b> option.</dd> 
<dt><b>gpio</b></dt> 
<dd>Connect to system gpios. JTAG mode must be used, and only tty access is supported. Currently, this driver is only supported on Linux, FreeBSD and DragonFly BSD. The gpios to used must defined using a string like &quot;tdi=7 tdo=8 tms=9 tck=4 rst=10 tst=11&quot; via the <b>-d</b> option. (dont forget the quotes)  </dd> 
<dt><b>load-bsl</b></dt> 
<dd>Connect to a USB bootloader. The stub bootloader will be used to load a fuller-featured bootloader into RAM for execution.</dd> 
<dt><b>ezfet</b></dt> 
<dd>This driver is for Texas Instruments' eZ-FET devices. It supports USB and tty access. It does not support breakpoint control.</dd> 
<dt><b>rom-bsl</b></dt> 
<dd>This driver is for the old-style (ROM) bootstrap loader. It supports tty access only. Entry is attempted via the RTS/DTR signals. The default sequence is <b>DR,r,R,r,d,R:DR,r</b>, but you can override this with the <b>--bsl-entry-sequence</b> option. <p><b>WARNING:</b> this driver unlocks the BSL by performing a mass erase. There are reports of this operation causing an erase of info A in some devices. Use at your own risk.</p> </dd> 
<dt><b>bus-pirate</b></dt> 
<dd>Raw JTAG using Bus Pirate devices.</dd>
</dl> <h2>COMMANDS</h2>
<p>MSPDebug can accept commands either through an interactive prompt, or non-interactively when specified on the command line. The supported commands are listed below.</p>
<p>Commands take arguments separated by spaces. Any text string enclosed in double-quotation marks is considered to be a single argument, even if it contains space characters. Within a quoted string, the usual C-style backslash substitutions can be used.</p>
<p>Commands can be specified by giving the first few characters of the command name, provided that the prefix is unambiguous. Some commands support automatic repeat. For these commands, pressing enter at the reader prompt without typing anything will cause repeat execution.</p>
<dl> 
<dt><b>!</b> [<i>command</i> [<i>args ...</i>]]</dt> 
<dd>Invoke an interactive operating system shell. If any arguments are specified, the first one is taken as a command to execute, with the rest of the arguments as the arguments to the command. <p>This command is not yet available on non-POSIX systems.</p> </dd> 
<dt><b>=</b> <i>expression</i></dt> 
<dd>Evaluate an address expression and show both its value, and the result when the value is looked up in reverse in the current symbol table. This result is of the form <i>symbol</i>+<i>offset</i>, where <i>symbol</i> is the name of the nearest symbol not past the address in question. <p>See the section marked <b>ADDRESS EXPRESSIONS</b> for more information on the syntax of expressions.</p> </dd> 
<dt><b>alias</b></dt> 
<dd>Show a list of defined command aliases.</dd> 
<dt><b>alias</b> <i>name</i></dt> 
<dd>Remove a previously defined command alias.</dd> 
<dt><b>alias</b> <i>name</i> <i>command</i></dt> 
<dd>Define a command alias. The text <i>command</i> will be substituted for <i>name</i> when looking up commands. The given command text may contain a command plus arguments, if the entire text is wrapped in quotes when defining the alias. To avoid alias substitution when interpreting commands, prefix the command with \ (a backslash character).</dd> 
<dt><b>blow_jtag_fuse</b></dt> 
<dd>Blow the device's JTAG fuse. <p><b>WARNING: this is an irreversible operation!</b></p> </dd> 
<dt><b>break</b></dt> 
<dd>Show a list of active breakpoints. Breakpoints can be added and removed with the <b>setbreak</b> and <b>delbreak</b> commands. Each breakpoint is numbered with an integer index starting at 0.</dd> 
<dt><b>cgraph</b> <i>address</i> <i>length</i> [<i>address</i>]</dt> 
<dd>Construct the call graph of all functions contained or referenced in the given range of memory. If a particular function is specified, then details for that node of the graph are displayed. Otherwise, a summary of all nodes is displayed. <p>Information from the symbol table is used for hinting at the possible locations of function starts. Any symbol which does not contain a &quot;.&quot; is considered a possible function start.</p> <p>Callers and callee names are shown prefixed by a &quot;*&quot; where the transition is a tail-call type transition.</p> </dd> 
<dt><b>delbreak</b> [<i>index</i>]</dt> 
<dd>Delete one or all breakpoints. If an index is given, the selected breakpoint is deleted. Otherwise, all breakpoints are cleared.</dd> 
<dt><b>dis</b> <i>address</i> [<i>length</i>]</dt> 
<dd>Dissassemble a section of memory. Both arguments may be address expressions. If no length is specified, a section of the default length (64 bytes) is disassembled and shown. <p>If symbols are available, then all addresses used as operands are translated into <i>symbol</i>+<i>offset</i> form.</p> <p>This command supports repeat execution. If repeated, it continues to disassemble another block of memory following that last printed.</p> </dd> 
<dt><b>erase</b> [<b>all</b>|<b>segment</b>|<b>segrange</b>] [<i>address</i>] [<i>size</i>] [<i>segrange</i>]</dt> 
<dd>Erase the device under test. With no arguments, all code memory is erased (but not information or boot memory). With the argument &quot;all&quot;, a mass erase is performed (the results may depend on the state of the LOCKA bit in the flash memory controller). <p>Specify &quot;segment&quot; and a memory address to erase an individual flash segment. Specify &quot;segrange&quot;, an address, size and segment size to erase an arbitrary set of contiguous segments.</p> </dd> 
<dt><b>exit</b></dt> 
<dd>Exit from MSPDebug.</dd> 
<dt><b>fill</b> <i>address</i> <i>length</i> <i>b0</i> [<i>b1</i> <i>b2</i> ...]</dt> 
<dd>Fill the memory region of size <i>length</i> starting at <i>address</i> with the pattern of bytes given (specified in hexadecimal). The pattern will be repeated without padding as many times as necessary without exceeding the bounds of the specified region.</dd> 
<dt><b>gdb</b> [<i>port</i>]</dt> 
<dd>Start a GDB remote stub, optionally specifying a TCP port to listen on. If no port is given, the default port is controlled by the option <b>gdb_default_port</b>. <p>MSPDebug will wait for a connection on this port, and then act as a GDB remote stub until GDB disconnects.</p> <p>GDB's &quot;monitor&quot; command can be used to issue MSPDebug commands via the GDB interface. Supplied commands are executed non-interactively, and the output is sent back to be displayed in GDB.</p> </dd> 
<dt><b>help</b> [<i>command</i>]</dt> 
<dd>Show a brief listing of available commands. If an argument is specified, show the syntax for the given command. The help text shown when no argument is given is also shown when MSPDebug starts up.</dd> 
<dt><b>hexout</b> <i>address</i> <i>length</i> <i>filename</i></dt> 
<dd>Read the specified section of the device memory and save it to an Intel HEX file. The address and length arguments may both be address expressions. <p>If the specified file already exists, then it will be overwritten. If you need to dump memory from several disjoint memory regions, you can do this by saving each section to a separate file. The resulting files can then be concatenated together to form a single valid HEX file.</p> </dd> 
<dt><b>isearch</b> <i>address</i> <i>length</i> [<i>options</i> ...]</dt> 
<dd>Search over the given range for an instruction which matches the specified search criteria. The search may be narrowed by specifying one or more of the following terms:</dd>
</dl> <dl> 
<dt><b>opcode</b> <i>opcode</i></dt> 
<dd>Match the specified opcode. Byte/word specifiers are not recognised, as they are specified with other options.</dd> 
<dt><b>byte</b></dt> 
<dd>Match only byte operations.</dd> 
<dt><b>word</b></dt> 
<dd>Match only word operations.</dd> 
<dt><b>aword</b></dt> 
<dd>Match only address-word (20-bit) operations.</dd> 
<dt><b>jump</b></dt> 
<dd>Match only jump instructions (conditional and unconditional jumps, but not instructions such as BR which load the program counter explicitly).</dd> 
<dt><b>single</b></dt> 
<dd>Match only single-operand instructions.</dd> 
<dt><b>double</b></dt> 
<dd>Match only double-operand instructions.</dd> 
<dt><b>noarg</b></dt> 
<dd>Match only instructions with no arguments.</dd> 
<dt><b>src</b> <i>address</i></dt> 
<dd>Match instructions with the specified value in the source operand. The value may be given as an address expression. Specifying this option implies matching of only double-operand instructions.</dd> 
<dt><b>dst</b> <i>address</i></dt> 
<dd>Match instructions with the specified value in the destination operand. This option implies that no-argument instructions are not matched.</dd> 
<dt><b>srcreg</b> <i>register</i></dt> 
<dd>Match instructions using the specified register in the source operand. This option implies matching of only double-operand instructions.</dd> 
<dt><b>dstreg</b> <i>register</i></dt> 
<dd>Match instructions using the specified register in the destination operand. This option implies that no-argument instructions are not matched.</dd> 
<dt><b>srcmode</b> <i>mode</i></dt> 
<dd>Match instructions using the specified mode in the source operand. See below for a list of modes recognised. This option implies matching of only double-operand instructions.</dd> 
<dt><b>dstmode</b> <i>mode</i></dt> 
<dd>Match instructions using the specified mode in the destination operand. See below for a list of modes. This option implies that no-argument instructions are not matched.</dd>
<dd>For single-operand instructions, the operand is considered to be the destination operand. <p>The seven addressing modes used by the MSP430 are represented by single characters, and are listed here:</p> </dd></dl> <dl> 
<dt><b>R</b></dt> 
<dd>Register mode.</dd> 
<dt><b>I</b></dt> 
<dd>Indexed mode.</dd> 
<dt><b>S</b></dt> 
<dd>Symbolic mode.</dd> 
<dt><b>&amp;</b></dt> 
<dd>Absolute mode.</dd> 
<dt><b>@</b></dt> 
<dd>Register-indirect mode.</dd> 
<dt><b>+</b></dt> 
<dd>Register-indirect mode with auto-increment.</dd> 
<dt><b>#</b></dt> 
<dd>Immediate mode.</dd>
</dl> <dl> 
<dt><b>load</b> <i>filename</i></dt> 
<dd>Program the device under test using the binary file supplied. This command is like <b>prog</b>, but it does not load symbols or erase the device before programming. <p>The CPU is reset and halted before and after programming.</p> </dd> 
<dt><b>load_raw</b> <i>filename</i> <i>address</i></dt> 
<dd>Write the data contained in a raw binary file to the given memory address. <p>The CPU is reset and halted before and after programming.</p> </dd> 
<dt><b>md</b> <i>address</i> [<i>length</i>]</dt> 
<dd>Read the specified section of device memory and display it as a canonical-style hexdump. Both arguments may be address expressions. If no length is specified, a section of the default length (64 bytes) is shown. <p>The output is split into three columns. The first column shows the starting address for the line. The second column lists the hexadecimal values of the bytes. The final column shows the ASCII characters corresponding to printable bytes, and . for non-printing characters.</p> <p>This command supports repeat execution. If repeated, it continues to print another block of memory following that last printed.</p> </dd> 
<dt><b>mw</b> <i>address</i> <i>bytes</i> ...</dt> 
<dd>Write a sequence of bytes at the given memory address. The address given may be an address expression. Bytes values are two-digit hexadecimal numbers separated by spaces.</dd> 
<dt><b>opt</b> [<i>name</i>] [<i>value</i>]</dt> 
<dd>Query, set or list option variables. MSPDebug's behaviour can be configured using option variables, described below in the section <b>OPTIONS</b>. <p>Option variables may be of three types: boolean, numeric or text. Numeric values may be specified as address expressions.</p> <p>With no arguments, this command displays all available option variables. With just an option name as its argument, it displays the current value of that option.</p> </dd> 
<dt><b>power info</b></dt> 
<dd>Show basic power statistics gathered over the last few sessions. This includes total charge consumption, run time and average current.</dd> 
<dt><b>power clear</b></dt> 
<dd>Clear all recorded power statistics.</dd> 
<dt><b>power all</b> [<i>granularity</i>]</dt> 
<dd>Show sample data gathered over all sessions. An optional granularity can be specified, in microseconds. For each time slice, relative session time, charge consumption, current consumption and approximate code location are shown.</dd> 
<dt><b>power session</b> <i>N</i> [<i>granularity</i>]</dt> 
<dd>Same as <b>power all</b>, except that data is shown only for the <i>N</i>th session.</dd> 
<dt><b>power export-csv</b> <i>N</i> <i>filename</i></dt> 
<dd>Export raw sample data for the <i>N</i>th session to the given file in CSV format. For each line, the columns are, in order: relative time in microseconds, current consumption in microamps, memory address.</dd> 
<dt><b>power profile</b></dt> 
<dd>If a symbol table is loaded, compile and correlate all gathered power data against the symbol table. A single table is then shown listing, per function, charge consumption, run time and average current. The functions are listed in order of charge consumption (biggest consumers first).</dd> 
<dt><b>prog</b> <i>filename</i></dt> 
<dd>Erase and reprogram the device under test using the binary file supplied. The file format will be auto-detected and may be any of the supported file formats. <p>In the case of a file containing symbols, symbols will be automatically loaded from the file into the symbol table (discarding any existing symbols), if they are present.</p> <p>The CPU is reset and halted before and after programming.</p> </dd> 
<dt><b>read</b> <i>filename</i></dt> 
<dd>Read commands from the given file, line by line and process each one. Any lines whose first non-space character is <b>#</b> are ignored. If an error occurs while processing a command, the rest of the file is not processed.</dd> 
<dt><b>regs</b></dt> 
<dd>Show the current value of all CPU registers in the device under test.</dd> 
<dt><b>reset</b></dt> 
<dd>Reset (and halt) the CPU of the device under test.</dd> 
<dt><b>run</b></dt> 
<dd>Start running the CPU. The interactive command prompt is blocked when the CPU is started and the prompt will not appear again until the CPU halts. The CPU will halt if it encounters a breakpoint, or if Ctrl-C is pressed by the user. <p>After the CPU halts, the current register values are shown as well as a disassembly of the first few instructions at the address selected by the program counter.</p> </dd> 
<dt><b>save_raw</b> <i>address</i> <i>length</i> <i>filename</i></dt> 
<dd>Save a region of memory to a raw binary file. The address and length arguments may both be address expressions. <p>If the specified file already exists, then it will be overwritten.</p> </dd> 
<dt><b>set</b> <i>register</i> <i>value</i></dt> 
<dd>Alter the value of a register. Registers are specified as numbers from 0 through 15. Any leading non-numeric characters are ignored (so a register may be specified as, for example, &quot;R12&quot;). The value argument is an address expression.</dd> 
<dt><b>setbreak</b> <i>address</i> [<i>index</i>]</dt> 
<dd>Add a new breakpoint. The breakpoint location is an address expression. An optional index may be specified, indicating that this new breakpoint should overwrite an existing slot. If no index is specified, then the breakpoint will be stored in the next unused slot.</dd> 
<dt><b>setwatch</b> <i>address</i> [<i>index</i>]</dt> 
<dd>Add a new watchpoint. The watchpoint location is an address expression, and an optional index may be specified. Watchpoints are considered to be a type of breakpoint and can be inspected or removed using the <b>break</b> and <b>delbreak</b> commands. Note that not all drivers support watchpoints.</dd> 
<dt><b>setwatch_r</b> <i>address</i> [<i>index</i>]</dt> 
<dd>Add a watchpoint which is triggered only on read access.</dd> 
<dt><b>setwatch_w</b> <i>address</i> [<i>index</i>]</dt> 
<dd>Add a watchpoint which is triggered only on write access.</dd> 
<dt><b>simio add</b> <i>class</i> <i>name</i> [<i>args ...</i>]</dt> 
<dd>Add a new peripheral to the IO simulator. The <i>class</i> parameter may be any of the peripheral types named in the output of the <b>simio classes</b> command. The <i>name</i> parameter is a unique name assigned by the user to this peripheral instance, and is used with other commands to refer to this instance of the peripheral. <p>Some peripheral classes take arguments upon creation. These are documented in the output to the <b>simio help</b> command.</p> </dd> 
<dt><b>simio classes</b></dt> 
<dd>List the names of the different types of peripherals which may be added to the simulator. You can use the <b>simio help</b> command to obtain more information about each peripheral type.</dd> 
<dt><b>simio config</b> <i>name</i> <i>param</i> [<i>args ...</i>]</dt> 
<dd>Configure or perform some action on a peripheral instance. The <i>param</i> argument is specific to the peripheral type. A list of valid configuration commands can be obtained by using the <b>simio help</b> command.</dd> 
<dt><b>simio del</b> <i>name</i></dt> 
<dd>Remove a previously added peripheral instance. The <i>name</i> argument should be the name of the peripheral that was assigned with the <b>simio add</b> command.</dd> 
<dt><b>simio devices</b></dt> 
<dd>List all peripheral instances currently attached to the simulator, along with their types and interrupt status. You can obtain more detailed information for each instance with the <b>simio info</b> command.</dd> 
<dt><b>simio help</b> <i>class</i></dt> 
<dd>Obtain more information about a peripheral class. The documentation given will list constructor arguments and configuration parameters for the device type.</dd> 
<dt><b>simio info</b> <i>name</i></dt> 
<dd>Display detailed status information for a particular peripheral. The type of information displayed is specific to each type of peripheral.</dd> 
<dt><b>step</b> [<i>count</i>]</dt> 
<dd>Step the CPU through one or more instructions. After stepping, the new register values are displayed, as well as a disassembly of the instructions at the address selected by the program counter. <p>An optional count can be specified to step multiple times. If no argument is given, the CPU steps once. This command supports repeat execution.</p> </dd> 
<dt><b>sym clear</b></dt> 
<dd>Clear the symbol table, deleting all symbols.</dd> 
<dt><b>sym set</b> <i>name</i> <i>value</i></dt> 
<dd>Set or alter the value of a symbol. The value given may be an address expression.</dd> 
<dt><b>sym del</b> <i>name</i></dt> 
<dd>Delete the given symbol from the symbol table.</dd> 
<dt><b>sym import</b> <i>filename</i></dt> 
<dd>Load symbols from the specified file and add them to the symbol table. The file format will be auto-detected and may be either ELF32 or a BSD-style symbol listing (like the output from <b><a href="/docs/linux/man/1-nm/">nm</a></b>(1)). <p>Symbols can be combined from many sources, as the syms command adds to the existing symbol table without discarding existing symbols.</p> </dd> 
<dt><b>sym import+</b> <i>filename</i></dt> 
<dd>This command is similar to <b>sym import</b>, except that the symbol table is not cleared first. By using this command, symbols from multiple sources can be combined.</dd> 
<dt><b>sym export</b> <i>filename</i></dt> 
<dd>Save all symbols currently defined to the given file. The symbols are saved as a BSD-style symbol table. Note that symbol types are not stored by MSPDebug, and all symbols are saved as type <b>t</b>.</dd> 
<dt><b>sym find</b> [<i>regex</i>]</dt> 
<dd>Search for symbols. If a regular expression is given, then all symbols matching the expression are printed. If no expression is specified, then the entire symbol table is listed.</dd> 
<dt><b>sym rename</b> <i>regex</i> <i>string</i></dt> 
<dd>Rename symbols by searching for those matching the given regular expression and substituting the given string for the matched portion. The symbols renamed are displayed, as well as a total count of all symbols renamed.</dd> 
<dt><b>verify </b><i>filename</i></dt> 
<dd>Compare the contents of the given binary file to the chip memory. If any differences are found, a message is printed for the first mismatched byte.</dd> 
<dt><b>verify_raw </b><i>filename</i> <i>address</i></dt> 
<dd>Compare the contents of a raw binary file to the device memory at the given address. If any differences are found, a message is printed for the first mismatched byte.</dd>
</dl> <h2>BINARY FORMATS</h2>
<p>The following binary/symbol formats are supported by MSPDebug:</p>

<p>ELF32
<br/>
COFF
<br/>
Intel HEX (program only)
<br/>
BSD symbol table (symbols only)
<br/>
TI Text (program only)
<br/>
SREC (program only)</p> <h2>IO SIMULATOR</h2>
<p>The IO simulator subsystem consists of a database of device classes, and a list of instances of those classes. Each device class has a different set of constructor arguments, configuration parameters and information which may be displayed. This section describes the operation of the available device classes in detail.</p>
<p>In the list below, each device class is listed, followed by its constructor arguments.</p>
<dl> 
<dt><b>gpio</b></dt> 
<dd>Digital IO port simulator. This device simulates any of the digital ports with or without interrupt capability. It has the following configuration parameters:</dd>
</dl> <dl> 
<dt><b>base</b> <i>address</i></dt> 
<dd>Set the base address for this port. Note that for ports without interrupt capability, the resistor enable port has a special address which is computable from the base address.</dd> 
<dt><b>irq</b> <i>vector</i></dt> 
<dd>Enable interrupt functionality for this port by specifying an interrupt vector number.</dd> 
<dt><b>noirq</b></dt> 
<dd>Disable interrupt functionality for this port.</dd> 
<dt><b>verbose</b></dt> 
<dd>Print a state change message every time the port output changes.</dd> 
<dt><b>quiet</b></dt> 
<dd>Don't print anything when the port state changes (the default).</dd> 
<dt><b>set</b> <i>pin</i> <i>value</i></dt> 
<dd>Set the input pin state for the given pin on this port. The <i>pin</i> parameter should be an index between 0 and 7. The <i>value</i> should be either zero (for a low state) or non-zero (for a high state).</dd>
</dl> <dl> 
<dt><b>hwmult</b></dt> 
<dd>This peripheral simulates the hardware multiplier. It has no constructor or configuration parameters, and does not provide any extended information.</dd> 
<dt><b>timer</b> [<i>size</i>]</dt> 
<dd>This peripheral simulators Timer_A modules, and can be used to simulate Timer_B modules, provided that the extended features aren't required. <p>The constructor takes a size argument specifying the number of capture/compare registers in this peripheral instance. The number of such registers may not be less than 2, or greater than 7.</p> <p>The IO addresses and IRQs used are configurable. The default IO addresses used are those specified for Timer_A in the MSP430 hardware documentation.</p> </dd>
</dl> <dl> 
<dt><b>base</b> <i>address</i></dt> 
<dd>Alter the base IO address. By default, this is 0x0160. By setting this to 0x0180, a Timer_B module may be simulated.</dd> 
<dt><b>irq0</b> <i>number</i></dt> 
<dd>Set the TACCR0 interrupt vector number. By default, this is interrupt vector 9. This interrupt is self-clearing, and higher priority than the TACCR1/TAIFG vector.</dd> 
<dt><b>irq1</b> <i>number</i></dt> 
<dd>Set the TACCR1/TAIFG interrupt vector. By default, this is interrupt vector 8.</dd> 
<dt><b>iv</b> <i>address</i></dt> 
<dd>Alter the address of the interrupt vector register. By default, this is 0x012E. By setting this to 0x011E, a Timer_B module may be simulated.</dd> 
<dt><b>set</b> <i>channel</i> <i>value</i></dt> 
<dd>When Timer_A is used in capture mode, the CCI bit in each capture register reflects the state of the corresponding input pin, and can't be altered in software. This configuration command can be used to simulate changes in input pin state, and will trigger the corresponding interrupts if the peripheral is so configured.</dd>
</dl> <dl> 
<dt><b>tracer</b> [<i>history-size</i>]</dt> 
<dd>The tracer peripheral is a debugging device. It can be used to investigate and record the IO activity of a running program, to benchmark execution time, and to simulate interrupts. <p>The information displayed by the tracer gives a running count of clock cycles from each of the system clocks, and an instruction count. A list of the <i>N</i> most recent IO events is also displayed (this is configurable via the <i>history-size</i> argument of the constructor). Each IO event is timestamped by the number of MCLK cycles that have elapsed since the last reset of the device's counter.</p> <p>The IO events that it records consist of programmed IO reads and writes, interrupt acceptance, and system resets. As well as keeping the IO events in a rotating buffer, the tracer can be configured to display the events as they occur.</p> <p>Note that since clock cycles don't advance while the CPU isn't running, this peripheral can be used to calculate execution times for blocks of code. This can be achieved by setting a breakpoint at the end of the code block, setting the program counter to the start of the code block, clearing the tracer and running the code. After the breakpoint is reached, the information displayed by the tracer will contain a count of MCLK cycles elapsed during the last run.</p> <p>The configuration parameters for this device class are:</p> </dd>
</dl> <dl> 
<dt><b>verbose</b></dt> 
<dd>Start displaying IO events as they occur, as well as recording them in the rotating buffer.</dd> 
<dt><b>quiet</b></dt> 
<dd>Stop displaying IO events as they occur, and just record them in the buffer.</dd> 
<dt><b>trigger</b> <i>irq</i></dt> 
<dd>Signal an interrupt request to the CPU. This request will remain raised until accepted by the CPU or cleared by the user.</dd> 
<dt><b>untrigger</b></dt> 
<dd>Clear a signalled interrupt request.</dd> 
<dt><b>clear</b></dt> 
<dd>Reset the clock cycle and instruction counts to 0, and clear the IO event history.</dd>
</dl> <dl> 
<dt><b>wdt</b></dt> 
<dd>This peripheral simulates the Watchdog Timer+, which can be used in software either as a watchdog or as an interval timer. It has no constructor arguments. <p>The simulated state of the NMI/RST# pin can be controlled through a configuration parameter. Note that if this pin state is held low with the pin mode selected as a reset (the default), the CPU will not run.</p> <p>The extended information for this peripheral shows all register states, including the hidden counter register. Configuration parameters are:</p> </dd>
</dl> <dl> 
<dt><b>nmi</b> <i>state</i></dt> 
<dd>Set the NMI/RST# pin state. The argument should be zero to indicate a low state or non-zero for a high state.</dd> 
<dt><b>irq</b> <i>irq</i></dt> 
<dd>Select the interrupt vector for interval timer mode. The default is to use interrupt vector 10.</dd>
</dl> <h2>ADDRESS EXPRESSIONS</h2>
<p>Any command which accepts a memory address, length or register value as an argument may be given an address expression. An address expression consists of an algebraic combination of values.</p>
<p>An address value can be one of the following:</p>
<p>A symbol name
<br/>
A CPU register name preceded with &quot;@&quot;
<br/>
A hex value preceded with the specifier &quot;0x&quot;
<br/>
A decimal value preceded with the specifier &quot;0d&quot;
<br/>
A number in the default input radix (without a specifier). See the option <b>iradix</b> for more information.</p>
<p>The operators recognised are the usual algebraic operators: <b>+</b>, <b>-</b>, <b>*</b>, <b>/</b>, <b>%</b>, <b>(</b> and <b>)</b>. Operator precedence is the same as in C-like languages, and the <b>-</b> operator may be used as a unary negation operator.</p>
<p>The following are all valid examples of address expressions:</p>
<p><b>2+2</b> <br/> <b>table_start + (elem_size + elem_pad)*4</b> <br/> <b>main+0x3f</b> <br/> <b>__bss_end-__bss_start</b> <br/> <b>@sp</b></p> <h2>OPTIONS</h2>
<p>MSPDebug's behaviour can be configured via the following variables:</p>
<dl> 
<dt><b>color</b> (boolean)</dt> 
<dd>If true, MSPDebug will colorize debugging output.</dd> 
<dt><b>fet_block_size</b> (numeric)</dt> 
<dd>Change the size of the buffer used to transfer memory to and from the FET. Increasing the value from the default of 64 will improve transfer speed, but may cause problems with some chips.</dd> 
<dt><b>enable_bsl_access</b> (boolean)</dt> 
<dd>If set, some drivers will allow erase/program access to flash BSL memory. If in doubt, do not enable this.</dd> 
<dt><b>enable_locked_flash_access</b> (boolean)</dt> 
<dd>If set, some drivers will allow erase/program access to the info A segment. If in doubt, do not enable this. Currently, the tilib and uif drivers are affected by this option.</dd> 
<dt><b>enable_fuse_blow</b></dt> 
<dd>If set, some drivers will allow the JTAG security fuse to be blown. <p><b>WARNING: this is an irreversible operation!</b></p> <p>If in doubt, do not enable this option.</p> </dd> 
<dt><b>gdb_default_port</b> (numeric)</dt> 
<dd>This option controls the default TCP port for the GDB server, if no argument is given to the &quot;<b>gdb</b>&quot; command.</dd> 
<dt><b>gdb_loop</b> (boolean)</dt> 
<dd>Automatically restart the GDB server after disconnection. If this option is set, then the GDB server keeps running until an error occurs, or the user interrupts with Ctrl+C.</dd> 
<dt><b>gdbc_xfer_size</b> (numeric)</dt> 
<dd>Maximum size of memory transfers for the GDB client. Increasing this value will result in faster transfers, but may cause problems with some servers.</dd> 
<dt><b>iradix</b> (numeric)</dt> 
<dd>Default input radix for address expressions. For address values with no radix specifier, this value gives the input radix, which is 10 (decimal) by default.</dd> 
<dt><b>quiet</b> (boolean)</dt> 
<dd>If set, MSPDebug will supress most of its debug-related output. This option defaults to false, but can be set true on start-up using the <b>-q</b> command-line option.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>MSPDEBUG_TI3410_FW</b><i></i></dt> 
<dd>Specifies the location of TI3410 firmware, for raw USB access to FET430UIF or eZ430 devices. This variable should contain the path to an Intel HEX file containing suitable firmware for the TI3410.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>~/.mspdebug</dt> 
<dd>File containing commands to be executed on startup.</dd> 
<dt>ti_3410.fw.ihex</dt> 
<dd>Firmware image for the TI3410 USB interface chip. This file is only required for raw USB access to FET430UIF or eZ430 devices.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nm/">nm</a></b>(1), <b><a href="/docs/linux/man/1-gdb/">gdb</a></b>(1), <b><a href="/docs/linux/man/1-objcopy/">objcopy</a></b>(1)</p> <h2>BUGS</h2>
<p>If you find any bugs, you should report them to the author at dlbeer@gmail.com. It would help if you could include a transcript of an MSPDebug session illustrating the program, as well as any relevant binaries or other files.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009-2013 Daniel Beer &lt;dlbeer@gmail.com&gt;</p>
<p>MSPDebug is free software, distributed under the terms of the GNU General Public license (version 2 or later). See the file COPYING included with the source code for more details.</p>

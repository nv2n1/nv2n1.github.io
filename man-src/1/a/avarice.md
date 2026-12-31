---

title: "avarice(1)"
name: "avarice"
section: "1"
letter: "a"
url: "/docs/linux/man/1-avarice/"
description: "avarice – Provides an interface from avr-gdb to Atmel's AVR in-circuit debugging tools"
---

<p>avarice – Provides an interface from avr-gdb to Atmel's AVR in-circuit debugging tools</p> <h2>SYNOPSIS</h2>
<pre><code>avarice [OPTIONS]... [[HOST_NAME]:PORT]</code></pre><h2>DESCRIPTION</h2>
<p>AVaRICE runs on a POSIX machine and connects to gdb via a TCP socket and communicates via gdb's &quot;serial debug protocol&quot;. This protocol allows gdb to send commands like &quot;set/remove breakpoint&quot; and &quot;read/write memory&quot;.</p>
<p>AVaRICE translates these commands into the Atmel protocol used to control the AVR JTAG ICE. Connection to the AVR JTAG ICE is via a serial port on the POSIX machine.</p>
<p>Because the GDB &lt;---&gt; AVaRICE connection is via a TCP socket, the two programs do not need to run on the same machine. In an office environment, this allows a developer to debug a target in the lab from the comfort of their cube (or even better, their home!)</p>
<p><b>NOTE:</b> Even though you can run <b>avarice</b> and <b>avr-gdb</b> on different systems, it is not recommended because of the security risk involved. <b>avarice</b> was not designed to be a secure server. There is no authentication performed when a client connects to <b>avarice</b> when it is running in gdb server mode.</p> <h3>Supported Devices</h3>
<p><b>avarice</b> currently has support for the following devices:</p>
<p>at90can128
<br/>
at90can32 (<b>o</b>)
<br/>
at90can64 (<b>o</b>)
<br/>
at90pwm2 (<b>o</b>) (<b>+</b>)
<br/>
at90pwm216 (<b>o</b>) (<b>+</b>)
<br/>
at90pwm2b (<b>o</b>) (<b>+</b>)
<br/>
at90pwm3 (<b>o</b>) (<b>+</b>)
<br/>
at90pwm316 (<b>o</b>) (<b>+</b>)
<br/>
at90pwm3b (<b>o</b>) (<b>+</b>)
<br/>
at90usb1287 (<b>o</b>)
<br/>
at90usb162 (<b>o</b>) (<b>+</b>)
<br/>
at90usb646 (<b>o</b>)
<br/>
at90usb647 (<b>o</b>)
<br/>
atmega128
<br/>
atmega1280 (<b>o</b>)
<br/>
atmega1281 (<b>o</b>)
<br/>
atmega1284p (<b>o</b>)
<br/>
atmega128rfa1 (<b>o</b>)
<br/>
atmega16
<br/>
atmega162
<br/>
atmega164p (<b>o</b>)
<br/>
atmega165 (<b>o</b>)
<br/>
atmega165p (<b>o</b>)
<br/>
atmega168 (<b>o</b>) (<b>+</b>)
<br/>
atmega168p (<b>o</b>) (<b>+</b>)
<br/>
atmega169
<br/>
atmega16hva (<b>o</b>)
<br/>
atmega16m1 (<b>o</b>) (<b>+</b>)
<br/>
atmega2560 (<b>o</b>)
<br/>
atmega2561 (<b>o</b>)
<br/>
atmega32
<br/>
atmega323
<br/>
atmega324p (<b>o</b>)
<br/>
atmega325 (<b>o</b>)
<br/>
atmega3250 (<b>o</b>)
<br/>
atmega3250p (<b>o</b>)
<br/>
atmega325p (<b>o</b>)
<br/>
atmega328p (<b>o</b>) (<b>+</b>)
<br/>
atmega329 (<b>o</b>)
<br/>
atmega3290 (<b>o</b>)
<br/>
atmega3290p (<b>o</b>)
<br/>
atmega329p (<b>o</b>)
<br/>
atmega32c1 (<b>o</b>) (<b>+</b>)
<br/>
atmega32hvb (<b>o</b>) (<b>+</b>)
<br/>
atmega32m1 (<b>o</b>) (<b>+</b>)
<br/>
atmega32u4 (<b>o</b>)
<br/>
atmega406 (<b>o</b>)
<br/>
atmega48 (<b>o</b>) (<b>+</b>)
<br/>
atmega48p (<b>o</b>) (<b>+</b>)
<br/>
atmega64
<br/>
atmega640 (<b>o</b>)
<br/>
atmega644 (<b>o</b>)
<br/>
atmega644p (<b>o</b>)
<br/>
atmega645 (<b>o</b>)
<br/>
atmega6450 (<b>o</b>)
<br/>
atmega649 (<b>o</b>)
<br/>
atmega6490 (<b>o</b>)
<br/>
atmega64c1 (<b>o</b>) (<b>+</b>)
<br/>
atmega64m1 (<b>o</b>) (<b>+</b>)
<br/>
atmega88 (<b>o</b>) (<b>+</b>)
<br/>
atmega88p (<b>o</b>) (<b>+</b>)
<br/>
attiny13 (<b>o</b>) (<b>+</b>)
<br/>
attiny167 (<b>o</b>) (<b>+</b>)
<br/>
attiny2313 (<b>o</b>) (<b>+</b>)
<br/>
attiny24 (<b>o</b>) (<b>+</b>)
<br/>
attiny25 (<b>o</b>) (<b>+</b>)
<br/>
attiny261 (<b>o</b>) (<b>+</b>)
<br/>
attiny4313 (<b>o</b>) (<b>+</b>)
<br/>
attiny43u (<b>o</b>) (<b>+</b>)
<br/>
attiny44 (<b>o</b>) (<b>+</b>)
<br/>
attiny45 (<b>o</b>) (<b>+</b>)
<br/>
attiny461 (<b>o</b>) (<b>+</b>)
<br/>
attiny48 (<b>o</b>) (<b>+</b>)
<br/>
attiny84 (<b>o</b>) (<b>+</b>)
<br/>
attiny85 (<b>o</b>) (<b>+</b>)
<br/>
attiny861 (<b>o</b>) (<b>+</b>)
<br/>
attiny88 (<b>o</b>) (<b>+</b>)
<br/>
atxmega128a1 (<b>o</b>) (<b>*</b>)
<br/>
atxmega128a1revd (<b>o</b>) (<b>*</b>)
<br/>
atxmega128a3 (<b>o</b>) (<b>*</b>)
<br/>
atxmega192a3 (<b>o</b>) (<b>*</b>)
<br/>
atxmega256a3 (<b>o</b>) (<b>*</b>)
<br/>
atxmega32a4 (<b>o</b>) (<b>*</b>)
<br/>
atxmega16d4 (<b>o</b>) (<b>*</b>)
<br/>
atxmega128b1 (<b>o</b>) (<b>*</b>)
<br/>
atxmega128b3 (<b>o</b>) (<b>*</b>)
<br/>
atxmega64b1 (<b>o</b>) (<b>*</b>)
<br/>
atxmega64b3 (<b>o</b>) (<b>*</b>)</p>
<p><b>o</b> - Not supported by JTAG ICE mkI <br/> <b>*</b> - Xmega device, requires firmware version of at least 7.x (as shipped with AVR Studio 5) <br/> <b>+</b> - debugWire, see below</p> <h3>Supported File Formats</h3>
<p><b>avarice</b> uses libbfd for reading input files. As such, it can handle any file format that libbfd knowns about. This includes the Intel Hex, Motorola SRecord and ELF formats, among others. If you tell <b>avarice</b> to read an ELF file, it will automatically handle programming all of the sections contained in the file (e.g. flash, eeprom, etc.).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print this message.</dd> 
<dt><b>-1</b>, <b>--mkI</b></dt> 
<dd>Connect to original JTAG ICE (default). This is sometimes also called &quot;mkI&quot; to distinguish it from the more recent versions. Some simple clones are also around talking this protocol version.</dd> 
<dt><b>-2</b>, <b>--mkII</b></dt> 
<dd>Connect to JTAG ICE mkII.</dd> 
<dt><b>-3</b>, <b>--jtag3</b></dt> 
<dd>Connect to JTAGICE3 running firmware 2.x.</dd> 
<dt><b>-4</b>, <b>--edbg</b></dt> 
<dd>Connect to an AtmelICE, or JTAGICE3 running firmware 3+, or embedded debugger (EDBG). Requires that <b>avarice</b> has been compiled with libhidapi support.</dd> 
<dt><b>-B</b>, <b>--jtag-bitrate</b> &lt;rate&gt;</dt> 
<dd>Set the bitrate that the JTAG box communicates with the AVR target device. This must be less than 1/4 of the frequency of the target. Valid values are 1 MHz, 500 kHz, 250 kHz or 125 kHz for the JTAG ICE mkI, anything between 22 kHz through approximately 6400 kHz for the JTAG ICE mkII. (default: 250 kHz)</dd> 
<dt><b>-C</b>, <b>--capture</b></dt> 
<dd>Capture running program. <br/> Note: debugging must have been enabled prior to starting the program. (e.g., by running avarice earlier)</dd> 
<dt><b>-c</b>, <b>--daisy-chain</b> &lt;ub,ua,bb,ba&gt;</dt> 
<dd>Setup JTAG daisy-chain information. <br/> Four comma-separated parameters need to be provided, corresponding to <i>units before</i>, <i>units after</i>, <i>bits before</i>, and <i>bits after</i>.</dd> 
<dt><b>-D</b>, <b>--detach</b></dt> 
<dd>Detach once synced with JTAG ICE</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Enable printing of debug information.</dd> 
<dt><b>-e</b>, <b>--erase</b></dt> 
<dd>Erase target. Not possible in debugWire mode.</dd> 
<dt><b>-E</b>, <b>--event &lt;eventlist&gt;</b></dt> 
<dd>List of events that do not interrupt. JTAG ICE mkII and AVR Dragon only. Default is &quot;none,run,target_power_on,target_sleep,target_wakeup&quot;</dd> 
<dt><b>-f</b>, <b>--file</b> &lt;filename&gt;</dt> 
<dd>Specify a file for use with the --program and --verify options. If --file is passed and neither --program or --verify are given then --program is implied. <b>NOTE:</b> deprecated feature, must be enabled using the --enable-target-programming configuration option.</dd> 
<dt><b>-g</b>, <b>--dragon</b></dt> 
<dd>Connect to an AVR Dragon. This option implies the <b>-2</b> option.</dd> 
<dt><b>-I</b>, <b>--ignore-intr</b></dt> 
<dd>Automatically step over interrupts.</dd> 
<dt><b>-j</b>, <b>--jtag</b> &lt;devname&gt;</dt> 
<dd>Serial port attached to JTAG box (default: /dev/avrjtag). If the JTAG_DEV environmental variable is set, avarice will use that as the default instead. <br/> If <b>avarice</b> has been configured with libusb support, the JTAG ICE mkII can be connected through USB. In that case, the string <i>usb</i> is used as the name of the device. If there are multiple JTAG ICE mkII devices connected to the system through USB, this string may be followed by the (trailing part of the) ICE's serial number, delimited from the <i>usb</i> by a colon. <br/> The AVR Dragon, JTAGICE3, AtmelICE, and EDBG can only be connected through USB, so this option defaults to &quot;usb&quot; in that case.</dd> 
<dt><b>-k</b>, <b>--known-devices</b></dt> 
<dd>Print a list of known devices.</dd> 
<dt><b>-L</b>, <b>--write-lockbits</b> &lt;ll&gt;</dt> 
<dd>Write lock bits. The lock byte data must be given in two digit hexidecimal format with zero padding if needed.</dd> 
<dt><b>-l</b>, <b>--read-lockbits</b></dt> 
<dd>Read the lock bits from the target. The individual bits are also displayed with names.</dd> 
<dt><b>-P</b>, <b>--part</b> &lt;name&gt;</dt> 
<dd>Target device name (e.g. atmega16). Normally, <b>avarice</b> autodetects the device via JTAG or debugWIRE. If this option is provided, it overrides the result from the autodetection.</dd> 
<dt><b>-p</b>, <b>--program</b></dt> 
<dd>Program the target. Binary filename must be specified with --file option. <b>NOTE:</b> deprecated feature, must be enabled using the --enable-target-programming configuration option.</dd> 
<dt><b>-R</b>, <b>--reset-srst</b></dt> 
<dd>Apply nSRST signal (external reset) when connecting. This can override applications that set the JTD bit.</dd> 
<dt><b>-r</b>, <b>--read-fuses</b></dt> 
<dd>Read fuses bytes.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version information.</dd> 
<dt><b>-v</b>, <b>--verify</b></dt> 
<dd>Verify program in device against file specified with --file option. <b>NOTE:</b> deprecated feature, must be enabled using the --enable-target-programming configuration option.</dd> 
<dt><b>-w</b>, <b>--debugwire</b></dt> 
<dd>Connect to JTAG ICE mkII, JTAGICE3, or AVR Dragon, talking debugWire protocol to the target. This option implies the <b>-2</b> option. See the DEBUGWIRE section below.</dd> 
<dt><b>-W</b>, <b>--write-fuses</b> &lt;eehhll&gt;</dt> 
<dd>Write fuses bytes. <b>ee</b> is the extended fuse byte, <b>hh</b> is the high fuse byte and <b>ll</b> is the low fuse byte. The fuse byte data must be given in two digit hexidecimal format with zero padding if needed. All three bytes must currently be given. <br/> <b>NOTE:</b> Current, if the target device doesn't have an extended fuse byte (e.g. the atmega16), the you should set ee==ll when writing the fuse bytes.</dd> 
<dt><b>-x</b>, <b>--xmega</b></dt> 
<dd>The target device is an ATxmega part, using JTAG transport. Since the ATxmega uses a different JTAG communication than other AVRs, the normal device autodetection based on the JTAG ID does not work. If the device has been explicitly selected through the -P option, it is not necessary to also specify the -x option.</dd> 
<dt><b>-X</b>, <b>--pdi</b></dt> 
<dd>The target device is an ATxmega part, using PDI transport.</dd>
</dl>
<p><i>HOST_NAME</i> defaults to 0.0.0.0 (listen on any interface) if not given.</p>
<p>:<i>PORT</i> is required to put avarice into gdb server mode.</p> <h2>EXAMPLE USAGE</h2>
<p>avarice --erase --program --file test.bin --jtag /dev/ttyS0 :4242</p>
<p>Program the file <i>test.bin</i> into the JTAG ICE (mkI) connected to /dev/ttyS0 after erasing the device, then listen in GDB mode on the local port 4242. This functionality is deprecated, and no longer configured by default. Use GDB's &quot;load&quot; command instead.</p>
<p>avarice --jtag usb:1234 --mkII :4242</p>
<p>Connect to the JTAG ICE mkII attached to USB which serial number ends in <i>1234</i>, and listen in GDB mode on local port 4242.</p> <h2>DEBUGGING WITH AVARICE</h2>
<p>The JTAG ICE debugging environment has a few restrictions and changes:</p>
<ul> <li>No &quot;soft&quot; breakpoints, and only three hardware breakpoints. The break command sets hardware breakpoints. The easiest way to deal with this restriction is to enable and disable breakpoints as needed.</li> <li>Two 1-byte hardware watchpoints (but each hardware watchpoint takes away one hardware breakpoint). If you set a watchpoint on a variable which takes more than one byte, execution will be abysmally slow. Instead it is better to do the following:</li>
</ul>
<p>watch *(char *)&amp;myvariable</p>
<dl> 
 
<dd>which watches the least significant byte of <b>myvariable</b>.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>The Atmel AVR processors have a Harvard architecture (separate code and data buses). To distinguish data address 0 from code address 0, <b>avr-gdb</b> adds 0x800000 to all data addresses. Bear this in mind when examining printed pointers, or when passing absolute addresses to gdb commands.</dd>
</dl> <h2>DEBUGWIRE</h2>
<p>The <i>debugWire</i> protocol is a proprietary protocol introduced by Atmel to allow debugging small AVR controllers that don't offer enough pins (and enough chip resources) to implement full JTAG. The communication takes place over the <i>/RESET</i> pin which needs to be turned into a debugWire connection pin by programming the <i>DWEN</i> fuse (debugWire enable), using a normal programmer connection (in-system programming, high-voltage programming). Note that by enabling this fuse, the standard reset functionality of that pin will be lost, so any in-system programming will cease to work as it requires a functional <i>/RESET</i> pin. Thus it should be made <b>absolutely sure there is a way back</b>, like a device (as the STK500, for example) that can handle high-voltage programming of the AVR. Currently, <b>avarice</b> offers no option to turn off the DWEN fuse. However, <b>avrdude</b> offers the option to turn it off either through high-voltage programming, or by using the JTAG ICE mkII to first turn the target into an ISP-compatible mode, and then using normal ISP commands to change the fuse settings. <br/> Note that the debugWire environment is further limited, compared to JTAG. It does not offer hardware breakpoints, so all breakpoints have to be implemented as software breakpoints by rewriting flash pages using <i>BREAK</i> instructions. Some memory spaces (fuse and lock bits) are not accessible through the debugWire protocol.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gdb/">gdb</a></b>(1), <b><a href="/docs/linux/man/1-avrdude/">avrdude</a></b>(1), <b><a href="/docs/linux/man/1-avr-gdb/">avr-gdb</a></b>(1), <b><a href="/docs/linux/man/1-insight/">insight</a></b>(1), <b>avr-insight</b>(1), <b><a href="/docs/linux/man/1-ice-gdb/">ice-gdb</a></b>(1), <b><a href="/docs/linux/man/1-ice-insight/">ice-insight</a></b>(1)</p> <h2>AUTHORS</h2>
<p>Avarice (up to version 1.5) was originally written by Scott Finneran with help from Peter Jansen. They did the work of figuring out the jtagice communication protocol before Atmel released the spec (appnote AVR060).</p>
<p>David Gay made major improvements bringing avarice up to 2.0.</p>
<p>Joerg Wunsch reworked the code to abstract the JTAG ICE communication from the remainder, and then extended the code to support the JTAG ICE mkII protocol (see Atmel appnote AVR067), as well as the JTAGICE3 protocol.</p>

---
title: "ao-dbg(1)"
name: "ao-dbg"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ao-dbg/"
description: "ao-dbg – hex debugger for cc1111 processors"
---

<p>ao-dbg – hex debugger for cc1111 processors</p> <h2>SYNOPSIS</h2>
<pre><code>ao-dbg [-t cpu-type] [-X frequency] [-c] [-r listen-port] [-Z listen-port] [-s] [-S] [-p prompt] [-V] [-v] [-H] [-h] [-m] [-T tty-device] [--tty tty-device] [-D altos-device] [--device altos-device]</code></pre><h2>DESCRIPTION</h2>
<p><i>ao-dbg</i> connects to a cc1111 processor through either a suitable cc1111 board or a cp2103 usb to serial converter board, using the GPIO pins available on that chip. It provides an interface compatible with the 8051 emulator from sdcc called s51, but communicating with the real chip instead of an emulation. Using a modified version of the SDCC debugger (sdcdb), you can control program execution on the target machine at source-level.</p>
 <h2>OPTIONS</h2>
<p>The command line options are designed to be compatible with the 8051 emulator so that it can be used with sdcdb. As such, they're all one letter long.</p>
<dl> 
<dt>-t <i>cpu-type</i></dt> 
<dd>The 8051 emulator can operate as one of several different chips. Oddly, the real hardware cannot, so this option is ignored.</dd> 
<dt>-X <i>frequency</i></dt> 
<dd>Similarly, the emulator can pretend to run at an arbitrary frequency which the real hardware cannot do. Ignored.</dd> 
<dt>-c</dt> 
 
<dt>-s</dt> 
 
<dt>-S</dt> 
 
<dt>-v</dt> 
 
<dt>-V</dt> 
<dd>All ignored.</dd> 
<dt>-r <i>listen-port</i>, -Z <i>listen-port</i></dt> 
<dd>The emulator and sdcdb communicate through a network socket. This option switches the debugger from communicating through stdin/stdout to listening on a specific network port instead. Once a connection is made, the debugger continues on, using that network port for command input and output. The debugger uses port 9756, and attempts to connect before launching ao-dbg, so if ao-dbg is listening on this port before sdcdb is started, sdcdb will end up talking to the existing ao-dbg instance. That's often useful for debugging ao-dbg itself.</dd> 
<dt>-p <i>prompt</i></dt> 
<dd>This sets the command prompt to the specified string.</dd> 
<dt>-P</dt> 
<dd>This sets the command prompt to a single NUL character. This is for use by sdcdb.</dd> 
<dt>-h</dt> 
<dd>This should print a usage message, but does nothing useful currently.</dd> 
<dt>-m</dt> 
<dd>This option is not present in the original 8051 emulator, and causes ao-dbg to dump all commands and replies that are received from and sent to sdcdb.</dd>
</dl>
<dl> 
<dt>-T tty-device | --tty tty-device</dt> 
<dd>This selects which tty device the debugger uses to communicate with the target device. The special name 'BITBANG' directs ao-dbg to use the cp2103 connection, otherwise this should be a usb serial port connected to a suitable cc1111 debug node.</dd> 
<dt>-D AltOS-device | --device AltOS-device</dt> 
<dd>Search for a connected device. This requires an argument of one of the following forms:</dd>
<dd>TeleMetrum:2 <br/> TeleMetrum <br/> 2</dd> 
 
<dd>Leaving out the product name will cause the tool to select a suitable product, leaving out the serial number will cause the tool to match one of the available devices.</dd></dl> <h2>COMMANDS</h2>
<p>Once started, ao-dbg connects to the cc1111 and then reads and executes commands, either from stdin, or the network connection to sdcdb.</p>
<p>Unlike the command line, ao-dbg contains built-in help for each of these commands, via the 'help' command. Most of the commands are available in a long form and a single character short form. Below, the short form follows the long form after a comma.</p>
<dl> 
<dt>help, ? {command}</dt> 
<dd>Without arguments, prints a list of available commands. With an argument prints more detail about the specific command</dd> 
<dt>quit, q</dt> 
<dd>Terminates the application, without changing the state of the target processor.</dd> 
<dt>di [start] [end]</dt> 
<dd>Dumps imem (256 bytes of &quot;internal&quot; memory) from start to end (inclusive).</dd> 
<dt>ds [start] [end]</dt> 
<dd>Dumps sprs from start to end (inclusive). Note that while most sprs are visible in the global address space, some are not, so use this command instead of &quot;dx&quot; to read them.</dd> 
<dt>dx [start] [end]</dt> 
<dd>Dump external (global) memory from start to end (inclusive).</dd> 
<dt>set, t &lt;prefix&gt; [start] {data ...}</dt> 
<dd>Store to the memory space specified by prefix where prefix is one of &quot;xram&quot;, &quot;rom&quot;, &quot;iram&quot;, or &quot;sfr&quot;. Store bytes starting at start.</dd> 
<dt>dump, d &lt;prefix&gt; [start] [end]</dt> 
<dd>Dump from the memory space specified by prefix, where prefix is one of &quot;xram&quot;, &quot;rom&quot;, &quot;iram&quot; or &quot;sfr&quot;. Dumps from start to end (inclusive).</dd> 
<dt>file [filename]</dt> 
<dd>Specifies an intel-format hex file (ihx) that contains the contents of the rom area loaded into the cc1111. This is used to respond to requests to dump rom memory contents without getting them from the cc1111 (which is slow).</dd> 
<dt>pc, p {address}</dt> 
<dd>If the address argument is given, this sets the program counter to the specified value. Otherwise, the current program counter value is displayed.</dd> 
<dt>break, b [address]</dt> 
<dd>Sets a breakpoint at the specified address. This uses the built-in hardware breakpoint support in the cc1111. As a result, it supports no more than four breakpoints at once. You must therefore use a modified version of sdcdb which changes how program execution is controlled to work within this limit.</dd> 
<dt>clear, c [address]</dt> 
<dd>Clear a breakpoint from the specified address.</dd> 
<dt>run, r, go, g {start} {stop}</dt> 
<dd>Resumes execution of the program. If the start argument is present, then it begins at that address, otherwise it continues running at the current pc. If a stop argument is present, then a temporary breakpoint is set at that address. This temporary breakpoint will be removed when execution hits it.</dd> 
<dt>next, n</dt> 
<dd>Step one instruction. In the original s51 program this would ignore subroutines, but as sdcdb doesn't require this functionality, it's not available here.</dd> 
<dt>step, s</dt> 
<dd>Step one instruction.</dd> 
<dt>load, l [filename]</dt> 
<dd>This is not implemented, but it is supposed to load a hex file into flash. Use the ccload program instead.</dd> 
<dt>halt, h</dt> 
<dd>Halt the processor. This is the only command which can be sent while the program is running. It is ignored at other times.</dd> 
<dt>reset, res</dt> 
<dd>Reset the processor. This pulls the reset pin low and re-enables debug mode. Check the cc1111 documentation to see precisely what this does.</dd> 
<dt>status</dt> 
<dd>This dumps the cc1111 debug status register.</dd> 
<dt>info, i breakpoints, b</dt> 
<dd>List the current breakpoints.</dd> 
<dt>info, i help, ?</dt> 
<dd>List the things you can get info on.</dd> 
<dt>stop</dt> 
<dd>This doesn't do anything and is present only to retain compatibility with the original 8051 emulator.</dd>
</dl> <h2>BOARD BRINGUP DEBUGGING</h2>
<p>While the original purpose for this program was to connect the source debugger with the hardware, it can also be used as a low-level hex debugger all on its own. In particular, all of the cc1111 peripherals can be manipulated directly from the ao-dbg command line.</p>
<dl> 
<dt>Starting ao-dbg</dt> 
<dd>First ensure that the target cc1111 device and intermediate cp2103 or cc111 board are all hooked up correctly.</dd> 
 
<dd>$ ao-dbg <br/> Welcome to the non-simulated processor <br/> &gt; status <br/> CPU halted <br/> Halted by debug command <br/> &gt;</dd> 
<dt>Turning on LEDs</dt> 
<dd>Two of the cc1111 GPIO pins, P1_0 and P1_1 are capable of driving external LEDs. To control these, set the Port 1 direction bits to make these output pins and then change the Port 1 data to set them high or low:</dd> 
 
<dd>&gt; set sfr 0xfe 0x02	# set P1DIR to 0x2 <br/> &gt; set sfr 0x90 0x02	# set P1_1 to high <br/> &gt; set sfr 0x90 0x00	# set P1_1 to low</dd> 
<dt>Reading the A/D converters</dt> 
<dd>The six A/D converter inputs can each be connected to any of the P0 pins, ground, the A/D voltage reference, an internal temperature sensor or VDD/3. To read one of these values, select an A/D converter to use then start the conversion process. The cc1111 manual has the table for selecting the input on page 144.</dd> 
 
<dd>To configure one of the P0 pins for use by the A/D unit, we program the ADCCFG register, setting the bits in that which match the pins desired:</dd> 
 
<dd>&gt; set sfr 0xf2 0x3f	# enable all 6 A/D inputs</dd> 
 
<dd>To trigger a single conversion, we ask the A/D unit to perform an 'extra' conversion, which means to do a single conversion not a whole sequence of conversions. This is controlled by the ADCCON3 register at 0xB6:</dd> 
 
<dd>&gt; set sfr 0xb6 0xb2	# sample P0_2 using 12 bits of precision <br/> &gt; ds 0xba 0xbb		# dump the ADC data low and high regs <br/> &gt; set sfr 0xb6 0xbe	# sample internal temperature sensor <br/> &gt; ds 0xba 0xbb		# dump the ADC data low and high regs</dd>
</dl> <h2>SEE ALSO</h2>
<p>sdcdb(1), ccload(1)</p> <h2>AUTHOR</h2>
<p>Keith Packard</p>

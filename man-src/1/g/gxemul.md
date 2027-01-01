---

title: "gxemul(1)"
name: "gxemul"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gxemul/"
description: "gxemul – an experimental framework for full-system machine emulation"
---

<p><code>gxemul</code> – an experimental framework for full-system machine emulation</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gxemul</code></td> <td>[machine, other, and general options] [file <var>...</var>]</td> </tr>
</table><table> <tr> <td><code>gxemul</code></td> <td>[general options] <var>@configfile</var></td> </tr>
</table><table> <tr> <td><code>gxemul</code></td> <td><code>-H</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gxemul</code> is a framework for full-system computer architecture emulation. Several processor architectures and machine types have been implemented. It is working well enough to allow unmodified &quot;guest&quot; operating systems (e.g. NetBSD) to run inside the emulator, as if they were running on real hardware.</p>
<p>The emulator emulates (networks of) real machines. The machines may consist of ARM, MIPS, Motorola 88K, PowerPC, and SuperH processors, and various surrounding hardware components such as framebuffers, busses, interrupt controllers, ethernet controllers, disk controllers, and serial port controllers.</p> <h2>RUNNING GUEST OPERATING SYSTEMS</h2>
<p>Please read the HTML documentation for more details on how to run specific guest operating systems in the emulator.</p> <h2>RUNNING THE EMULATOR</h2>
<p>The emulator can be invoked in the following ways:</p>
<p>1. When emulating a complete machine, configuration options can be supplied directly on the command line.</p>
<p>2. Options can be read from a configuration file.</p>
<p>The easiest way to use the emulator is to supply settings directly on the command line.</p>
<p>The most important thing you need to supply is the file argument. This is the name of a binary file (an ELF, a.out, COFF/ECOFF, SREC, or a raw binary image) which you wish to run in the emulator. This file might be an operating system kernel, or perhaps a ROM image file. If more than one filename is supplied, all files are loaded into memory, and the entry point (if available) is taken from the last file.</p>
<p>Apart from the name of a binary file, you must also use the <code>-E</code> and/or <code>-e</code> options to select which emulation mode to use. This is necessary because the emulator cannot in general deduce this from the file being executed. For example, a MIPS-based machine from DEC (a DECstation) is very different from a MIPS-based machine from SGI. Use <code>gxemul</code> <code>-H</code> to get a list of available emulation modes.</p>
<p>There are three exceptions to the normal invocation usage mentioned above.</p>
<p>1. For DECstation emulation, if you have a bootable DECstation harddisk or CDROM image, then just supplying the diskimage via the <code>-d</code> option is sufficient. The filename of the kernel can then be skipped, as the emulator runs the bootblocks from the diskimage directly and doesn't need the kernel as a separate file.</p>
<p>2. If you supply an ISO9660 CDROM disk image, then using the <code>-j</code> option to indicate a file on the CDROM filesystem to load is sufficient; no additional kernel filename needs to be supplied on the command line.</p>
<p>3. For Dreamcast emulation, when booting e.g. a NetBSD/dreamcast CDROM image, it is enough to supply the disk image (with the correct ISO partition start offset). Bootblocks will be read directly from the CDROM image, and there is no need to supply the name of an external kernel on the command line.</p>
<p>Gzipped kernels are automatically unzipped, by calling the external gunzip program, both when specifying a gzipped file directly on the command line and when loading such a file using the <code>-j</code> option.</p>
<p>Machine selection options:</p>
<dl> 
<dt><code>-E</code> <var>t</var></dt> 
<dd>Try to emulate machine type <var>t</var>. This option is not always needed, if the <code>-e</code> option uniquely selects a machine. (Use <code>-H</code> to get a list of types.)</dd> 
<dt><code>-e</code> <var>st</var></dt> 
<dd>Try to emulate machine subtype <var>st</var>. Use this together with <code>-E</code>. (This option is not always needed, if a machine type has no subtypes.)</dd>
</dl>
<p>Other options:</p>
<dl> 
<dt><code>-C</code> <var>x</var></dt> 
<dd>Try to emulate a specific CPU type, <var>x</var>. This overrides the default CPU type for the machine being emulated. (Use <code>-H</code> to get a list of available CPU types.)</dd> 
<dt><code>-d</code> <var>[modifiers:]filename</var></dt> 
<dd>Add <var>filename</var> as a disk image. By adding one or more modifier characters and then a colon (&quot;:&quot;) as a prefix to <var>filename,</var> you can modify the way the disk image is treated. Available modifiers are: <dl> 
<dt>b</dt> 
<dd>Specifies that this is a boot device.</dd> 
<dt>c</dt> 
<dd>CD-ROM.</dd> 
<dt>d</dt> 
<dd>DISK (this is the default).</dd> 
<dt>f</dt> 
<dd>FLOPPY.</dd> 
<dt>gH;S;</dt> 
<dd>Override the default geometry; use H heads and S sectors-per-track. (The number of cylinders is calculated automatically.)</dd> 
<dt>i</dt> 
<dd>IDE.</dd> 
<dt>oOFS;</dt> 
<dd>Set the base offset for an ISO9660 filesystem on a disk image. The default is 0. A suitable offset when booting from Dreamcast ISO9660 filesystem images, which are offset by 11702 sectors, is 23965696.</dd> 
<dt>r</dt> 
<dd>Read-only (don't allow changes to be written to the file).</dd> 
<dt>R</dt> 
<dd>Don't allow changes to the file, but add a temporary overlay for the disk image to allow guest operating systems to write to the disk. (These changes are lost when the GXemul process exits.)</dd> 
<dt>s</dt> 
<dd>SCSI.</dd> 
<dt>t</dt> 
<dd>Tape.</dd> 
<dt>V</dt> 
<dd>Add an overlay filename to an already defined disk image. (A ID number must also be specified when this flag is used. See the documentation for an example of how to use overlays.)</dd> 
<dt>0-7</dt> 
<dd>Force a specific ID number.</dd> </dl> <p>For SCSI devices, the ID number is the SCSI ID. For IDE harddisks, the ID number has the following meaning:</p> <dl> 
<dt>0</dt> 
<dd>Primary master.</dd> 
<dt>1</dt> 
<dd>Primary slave.</dd> 
<dt>2</dt> 
<dd>Secondary master.</dd> 
<dt>3</dt> 
<dd>Secondary slave.</dd> </dl> <p>Unless otherwise specified, filenames ending with &quot;.iso&quot; or &quot;.cdr&quot; are assumed to be CDROM images. Most others are assumed to be disks. Depending on which machine is being emulated, the default for disks can be either SCSI or IDE. Some disk images that are very small are assumed to be floppy disks. (If you are not happy with the way a disk image is detected, then you need to use explicit prefixes to force a specific type.)</p> <p>For floppies, the gH;S; prefix is ignored. Instead, the number of heads and cylinders are assumed to be 2 and 80, respectively, and the number of sectors per track is calculated automatically. (This works for 720KB, 1.2MB, 1.44MB, and 2.88MB floppies.)</p> </dd> 
<dt><code>-I</code> <var>hz</var></dt> 
<dd>Set the main CPU's frequency to <var>hz</var> Hz. This option does not work for all emulated machine modes. It affects the way count/compare interrupts are faked to simulate emulated time = real world time. If the guest operating system relies on RTC interrupts instead of count/compare interrupts, then this option has no effect. <p>Setting the frequency to zero disables automatic synchronization of emulated time vs real world time, and the count/compare system runs at a fixed rate.</p> </dd> 
<dt><code>-i</code></dt> 
<dd>Enable instruction trace, i.e. display disassembly of each instruction as it is being executed.</dd> 
<dt><code>-J</code></dt> 
<dd>Disable instruction combinations in the dynamic translator.</dd> 
<dt><code>-j</code> <var>n</var></dt> 
<dd>Set the name of the kernel to <var>n</var>. When booting from an ISO9660 filesystem, the emulator will try to boot using this file. (In some emulation modes, eg. DECstation, this name is passed along to the boot program. Useful names are &quot;bsd&quot; for OpenBSD/pmax, &quot;vmunix&quot; for Ultrix, or &quot;vmsprite&quot; for Sprite.)</dd> 
<dt><code>-L</code> <var>tapdev</var></dt> 
<dd>Enable tap networking using device 'tapdev', on systems that support it.</dd> 
<dt><code>-M</code> <var>m</var></dt> 
<dd>Emulate <var>m</var> MBs of physical RAM. This overrides the default amount of RAM for the selected machine type.</dd> 
<dt><code>-N</code></dt> 
<dd>Display the number of executed instructions per second on average, at regular intervals.</dd> 
<dt><code>-n</code> <var>nr</var></dt> 
<dd>Set the number of processors in the machine, for SMP experiments. <p>Note 1: The emulator allocates quite a lot of virtual memory for per-CPU translation tables. On 64-bit hosts, this is normally not a problem. On 32-bit hosts, this can use up all available virtual userspace memory. The solution is to either run the emulator on a 64-bit host, or limit the number of emulated CPUs to a reasonably low number.</p> <p>Note 2: SMP simulation is not working very well yet; multiple processors are simulated, but synchronization between the processors does not map very well to how real-world SMP systems work.</p> </dd> 
<dt><code>-O</code></dt> 
<dd>Force a &quot;netboot&quot; (tftp instead of disk), even when a disk image is present (for DECstation, SGI, and ARC emulation).</dd> 
<dt><code>-o</code> <var>arg</var></dt> 
<dd>Set the boot argument (mostly useful for DEC, ARC, or SGI emulation). Default <var>arg</var> for DEC is &quot;-a&quot;, for ARC/SGI it is &quot;-aN&quot;, and for CATS it is &quot;-A&quot;.</dd> 
<dt><code>-p</code> <var>pc</var></dt> 
<dd>Add a breakpoint. <var>pc</var> can be a symbol, or a numeric value. (Remember to use the &quot;0x&quot; prefix for hexadecimal values.)</dd> 
<dt><code>-Q</code></dt> 
<dd>Disable the built-in (software-only) PROM emulation. This option is useful for experimenting with running raw ROM images from real machines. The default behaviour of the emulator is to &quot;fake&quot; certain PROM calls used by guest operating systems (e.g. NetBSD), so that no real PROM image is needed.</dd> 
<dt><code>-R</code></dt> 
<dd>Use a random bootstrap cpu, instead of CPU nr 0. (This option is only meaningful together with the <code>-n</code> option.)</dd> 
<dt><code>-r</code></dt> 
<dd>Dump register contents for every executed instruction.</dd> 
<dt><code>-S</code></dt> 
<dd>Initialize emulated RAM to random data, instead of zeroes. This option is useful when trying to trigger bugs in a program that occur because the program assumed that uninitialized memory contains zeros. (Use with care.)</dd> 
<dt><code>-s</code> <var>flags:filename</var></dt> 
<dd>Gather statistics based on the current emulated program counter value, while the program executes. The statistics is actually just a raw dump of all program counter values in sequence, suitable for post-analysis with separate tools. Output is appended to <var>filename.</var> <p>The <var>flags</var> should include one or more of the following type specifiers:</p> <dl> 
<dt>v</dt> 
<dd>Virtual. This means that the program counter value is used.</dd> 
<dt>p</dt> 
<dd>Physical. This means that the physical address of where the program is actually running is used.</dd> 
<dt>i</dt> 
<dd>Instruction call. This type of statistics gathering is practically only useful during development of the emulator itself. The output is a list of addresses of instruction call functions (ic-&gt;f), which after some post-processing can be used as a basis for deciding when to implement instruction combinations.</dd> </dl> <p>The <var>flags</var> may also include the following optional modifiers:</p> <dl> 
<dt>d</dt> 
<dd>Disabled at startup.</dd> 
<dt>o</dt> 
<dd>Overwrite the file, instead of appending to it.</dd> </dl> <p>Statistics gathering can be enabled/disabled at runtime by using the &quot;statistics_enabled = yes&quot; and &quot;statistics_enabled = no&quot; debugger commands.</p> <p>When gathering instruction statistics using the <code>-s</code> option, instruction combinations are always disabled (i.e. an implicit <code>-J</code> flag is added to the command line).</p> </dd> 
<dt><code>-T</code></dt> 
<dd>Halt if the emulated program attempts to access non-existing memory.</dd> 
<dt><code>-t</code></dt> 
<dd>Show a trace tree of all function calls being made.</dd> 
<dt><code>-X</code></dt> 
<dd>Use X11. This option enables graphical framebuffers.</dd> 
<dt><code>-Y</code> <var>n</var></dt> 
<dd>Scale down framebuffer windows by <var>n</var> x <var>n</var> times. This option is useful when emulating a very large framebuffer, and the actual display is of lower resolution. If <var>n</var> is negative, then there will be no scaledown, but emulation of certain graphic controllers will be scaled up by <var>-n</var> times instead. E.g. Using <var>-2</var> with VGA text mode emulation will result in 80x25 character cells rendered in a 1280x800 window, instead of the normal resolution of 640x400.</dd> 
<dt><code>-Z</code> <var>n</var></dt> 
<dd>Set the number of graphics cards, for emulating a dual-head or tripple-head environment. (Only for DECstation emulation so far.)</dd> 
<dt><code>-z</code> <var>disp</var></dt> 
<dd>Add <var>disp</var> as an X11 display to use for framebuffers.</dd>
</dl>
<p>General options:</p>
<dl> 
<dt><code>-A</code></dt> 
<dd>Disable colorized output.</dd> 
<dt><code>-c</code> <var>cmd</var></dt> 
<dd>Add <var>cmd</var> as a command to run before starting the simulation. A similar effect can be achieved by using the <code>-V</code> option, and entering the commands manually.</dd> 
<dt><code>-D</code></dt> 
<dd>Causes the emulator to skip a call to srandom(). This leads to somewhat more deterministic behaviour than running without this option. However, if the emulated machine has clocks or timer interrupt sources, or if user interaction is taking place (e.g. keyboard input at irregular intervals), then this option is meaningless.</dd> 
<dt><code>-G</code></dt> 
<dd>Enable colorized output. If the environment variable CLICOLOR is set, then this is the default behavior.</dd> 
<dt><code>-H</code></dt> 
<dd>Display a list of available CPU types and machine types. (Most of these don't work. Please read the HTML documentation included in the <code>gxemul</code> distribution for details on which modes that actually work.)</dd> 
<dt><code>-h</code></dt> 
<dd>Display a list of all available command line options.</dd> 
<dt><code>-k</code> <var>n</var></dt> 
<dd>Set the size of the dyntrans cache (per emulated CPU) to <var>n</var> MB. The default size is 96 MB.</dd> 
<dt><code>-K</code></dt> 
<dd>Show the debugger prompt instead of exiting, when a simulation ends.</dd> 
<dt><code>-q</code></dt> 
<dd>Quiet mode; this suppresses startup messages.</dd> 
<dt><code>-V</code></dt> 
<dd>Start up in the interactive debugger, paused. If this option is used, <code>-q</code> is ignored. This option also sets <code>-K.</code></dd> 
<dt><code>-v</code></dt> 
<dd>Increase verbosity (show more debug messages). This option can be used multiple times.</dd> 
<dt><code>-x</code></dt> 
<dd>Open up separate terminal windows for emulated serial ports. The default behaviour is to open up new terminals when using configuration files with more than one machine specified, or if X11 is enabled. When starting up a simple emulation session with settings directly on the command line (or when using configuration files with a single machine specification), and neither <code>-X</code> nor <code>-x</code> is used, then all output is confined to the terminal that <code>gxemul</code> started in. The default terminal to use is 'xterm', but this can be overriden by the XTERM environment variable.</dd>
</dl>
<p>Configuration file startup:</p>
<dl> 
<dt>@ <var>configfile</var></dt> 
<dd>Start an emulation based on the contents of <var>configfile</var>.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command will start NetBSD/pmax on an emulated DECstation 5000/200 (3MAX):</p>

<p><code>gxemul -e 3max -d nbsd_pmax.img</code></p>
<p>nbsd_pmax.img should be a raw disk image containing a bootable NetBSD/pmax filesystem.</p>
<p>The following command will start an emulation session based on settings in the configuration file &quot;mysession&quot;. The -v option tells gxemul to be verbose.</p>

<p><code>gxemul -v @mysession</code></p>
<p>If you have compiled the small Hello World program mentioned in the <code>gxemul</code> documentation, the following command will start up an emulated test machine in &quot;paused&quot; mode:</p>

<p><code>gxemul -E testmips -V hello_mips</code></p>
<p>Paused mode means that you enter the interactive single-step debugger directly at startup, instead of launching the Hello World program.</p>
<p>The paused mode is also what should be used when running &quot;unknown&quot; files for the first time in the emulator. E.g. if you have a binary which you think is some kind of MIPS ROM image, then you can try the following:</p>

<p><code>gxemul -vv -E baremips -V 0xbfc00000:image.raw</code></p>
<p>You can then use the single-stepping functionality of the built-in debugger to run the code in the ROM image, to see how it behaves. Based on that, you can deduce what machine type it was actually from (the baremips machine is not a real machine), and perhaps try again with another emulation mode.</p>
<p>In general, however, real ROM images require much more emulation detail than GXemul provides, so they can usually not run.</p> <h2>BUGS</h2>
<p>There are many bugs. Some of the known bugs are mentioned in the TODO file in the <code>gxemul</code> source distribution, some are marked as TODO in the source code itself.</p>
<p><code>gxemul</code> is in general not cycle-accurate; it does not simulate individual pipe-line stages or penalties caused by branch-prediction misses or cache misses, so it cannot be used for accurate simulation of any actual real-world processor.</p>
<p><code>gxemul</code> is in general not timing-accurate. Many emulation modes try to make the guest operating system's clock run at the same speed as the host clock. However, the number of instructions executed per clock tick can obviously vary, depending on the current CPU load on the host.</p>
<p><code>gxemul</code> is in general not guaranteed to be secure; when used as a virtual machine to run untrusted code in the form of a guest OS, the untrusted code may be able to crash the emulator, or due to bugs, take over the host.</p> <h2>AUTHOR</h2>
<p>GXemul is Copyright (C) 2003-2021 Anders Gavare &lt;gavare@gmail.com&gt;</p>
<p>See http://gavare.se/gxemul/ for more information. For other Copyright messages, see the corresponding parts of the source code and/or documentation.</p>

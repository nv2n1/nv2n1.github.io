---
title: "mem_sections(3)"
name: "mem_sections"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mem_sections/"
description: "mem_sections – Memory Sections"
---

<p>mem_sections – Memory Sections</p>
<p>Section are used to organize code and data of a program on the binary level.</p>

<p>The (compiler-generated) assembly code assigns code, data and other entities like debug information to so called input sections. These sections serve as input to the linker, which bundles similar sections together to output sections like .text and .data according to rules defined in the linker description file.</p>

<p>The final ELF binary is then used by programming tools like avrdude, simulators, debuggers and other programs, for example programs from the GNU Binutils family like avr-size, avr-objdump and avr-readelf.</p>

<p>Sections may have extra properties like <b>section alignment</b>, <b>section flags</b>, <b>section type</b> and rules to locate them or to assign them to <b>memory regions</b>.</p>

<dl> 
<dt>•</dt> 
<dd><b>Concepts</b></dd>
</dl>
<dl> 
<dt> •</dt> 
<dd><b>Named Sections</b></dd> 
<dt> •</dt> 
<dd><b>Section Flags</b></dd> 
<dt> •</dt> 
<dd><b>Section Type</b></dd> 
<dt> •</dt> 
<dd><b>Section Alignment</b></dd> 
<dt> •</dt> 
<dd><b>Subsections</b></dd> 
<dt> •</dt> 
<dd><b>Orphan Sections</b></dd> 
<dt> •</dt> 
<dd><b>LMA: Load Memory Address</b></dd> 
<dt> •</dt> 
<dd><b>VMA: Virtual Memory Address</b></dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b>The Linker Script: Building Blocks</b></dd>
</dl>
<dl> 
<dt> •</dt> 
<dd><b>Input Sections and Output Sections</b></dd> 
<dt> •</dt> 
<dd><b>Memory Regions</b></dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b>Output Sections of the Default Linker Script</b></dd>
</dl>
<dl> 
<dt> •</dt> 
<dd><b>.text</b></dd> 
<dt> •</dt> 
<dd><b>.data</b></dd> 
<dt> •</dt> 
<dd><b>.bss</b></dd> 
<dt> •</dt> 
<dd><b>.noinit</b></dd> 
<dt> •</dt> 
<dd><b>.rodata</b></dd> 
<dt> •</dt> 
<dd><b>.eeprom</b></dd> 
<dt> •</dt> 
<dd><b>.fuse, .lock and .signature</b></dd> 
<dt> •</dt> 
<dd><b>.note.gnu.avr.deviceinfo</b></dd>
</dl>
<ul> <li><b>Symbols in the Default Linker Script</b></li> <li><b>Output Sections and Code Size</b></li> <li><b>Using Sections</b></li>
</ul>
<dl> 
<dt> •</dt> 
<dd><b>In C/C++ Code</b></dd> 
<dt> •</dt> 
<dd><b>In Assembly Code</b></dd>
</dl> <h2>Concepts</h2> <h3>Named Sections</h3>
<p><i>Named sections</i> are sections that can be referred to by their name. The name and other properties can be provided with the .section directive like in</p>

<pre>.section name, &quot;flags&quot;, @type
</pre>
<p> <br/> or with the .pushsection directive, which directs the assembler to assemble the following code into the named section.</p>

<p>An example of a section that is not referred to by its name is the COMMON section. In order to put an object in that section, special directives like .comm name,size or .lcomm name,size have to be used.</p>

<p>Directives like .text are basically the same like .section .text, where the assembler assumes appropriate section flags and type; same for directives .data and .bss.</p> <h3>Section Flags</h3>
<p>The <i>section flags</i> can be specified with the .section and .pushsection directives, see <b>section type</b> for an example. Section flags of output sections can be specified in the linker description file, and the linker implements heuristics to determine the section flags of output sections from the various input section that go into it.</p>

<p>Flag Meaning a The section will be <b>a</b>llocated, i.e. it occupies space on the target hardware w The section contains data that can be <b>w</b>ritten at run-time. Sections that only contain read-only entities don't have the w flag set x The section contains e<b>x</b>ecutable code, though the section may also contain non-executable objects M A <b>m</b>ergeable section S A <b>s</b>tring section G A section <b>g</b>roup, like used with comdat objects</p>

<p>The last three flags are listed for completeness. They are used by the compiler, for example for header-only C++ modules and to ensure that multiplle instanciations of the same template in different compilaton units does occur at most once in the executable file.</p> <h3>Section Type</h3>
<p>The <i>section type</i> can be specified with the .section and .pushsection directives, like in</p>

<pre>.section .text.myfunc,&quot;ax&quot;,@progbits
.pushsection &quot;.data.myvar&quot;, &quot;a&quot;, &quot;progbits&quot;
</pre>
<p> <br/> On ELF level, the section type is stored in the section header like Elf32_Shdr.sh_type = SHT_PROGBITS.</p>

<p>Type Meaning @progbits The section contains data that will be loaded to the target, like objects in the .text and .data sections. @nobits The section does not contain data that needs to be transferred to the target device, like data in the .bss and .noinit sections. The section still occupies space on the target. @note The section is a note, like for example the <b>.note.gnu.avr.deviceinfo</b> section.</p> <h3>Section Alignment</h3>
<p>The <i>alignment</i> of a section is the maximum over the alignments of the objects in the section.</p> <h3>Subsections</h3>
<p><i>Subsections</i> are compartments of named sections and are introduced with the <b>.subsection</b><b> directive. Subsections are located in order of increasing index in their input section. The default subsection after switching to a new section is subsection 0.</b></p>

<p><b>Note</b></p>
<p>A common misconception is that a section like .text.module.func were a subsection of .text.module. This is not the case. These two sections are independent, and there is no subset relation. The sections may have different flags and type, and they may be assigned to different output sections.</p> <h3>Orphan Sections</h3>
<p><i>Orphan sections</i> are sections that are not mentioned in the linker description file. When an input section is orphan, then the GNU linker implicitly generates an output section of the same name. The linker implements various heuristics to determine sections flags, section type and location of orphaned sections. One use of orphan sections is to <b>locate code to a fixed address</b>.</p>

<p>Like for any other output section, the start address can be specified by means of linking with -Wl,--section-start,<i>secname</i>=<i>address</i><i></i></p> <h3>LMA: Load Memory Address</h3>
<p>The LMA of an object is the address where a loader like avrdude puts the object when the binary is being uploaded to the target device.</p> <h3>VMA: Virtual Memory Address</h3>
<p>The VMA is the address of an object as used by the running program.</p>

<p>VMA and LMA may be different: Suppose a small ATmega8 program with executable code that extends from byte address 0x0 to 0x20f, and one variable my_var in static strorage. The default linker script puts the content of the .data output section after the .text output section and into the text <b>segment</b>. The startup code then copies my_data from its LMA location beginning at 0x210 to its VMA location beginning at 0x800060, because C/C++ requires that all data in static storage must have been initialized when main is entered.</p>

<p>The internal SRAM of ATmega8 starts at RAM address 0x60, which is offset by 0x800000 in order to linearize the address space (VMA 0x60 is a flash address). The AVR program only ever uses the lower 16 bits of VMAs in static storage so that the offset of 0x800000 is masked out. But code like &quot;LDI r24,hh8(my_data)&quot; actually sets R24 to 0x80 and reveals that my_data is an object located in RAM.</p> <h2>The Linker Script: Building Blocks</h2>
<p>The linker description file is the central hub to channel functions and static storage objects of a program to the various memory spaces and address ranges of a device.</p>
 <h3>Input Sections and Output Sections</h3>
<p><i>Input sections</i> are sections that are inputs to the linker. Functions and static variables but also additional notes and debug information are assigned to different input sections by means of <b>assembler directives</b> like .section or .text. The linker takes all these sections and assigns them to output sections as specified in the linker script.</p>

<p><i>Output sections</i> are defind in the linker description file. Contrary to the unlimited number of input sections a program can come up with, there is only a handfull of output sections like .text and .data, that roughly correspond to the memory spaces of the target device.</p>

<p>One step in the final link is to <i>locate</i> the sections, that is the linker/locator determines at which memory location to put the output sections, and how to arrange the many input sections within their assigned output section. <i>Locating</i> means that the linker assigns <b>Load Memory Addresses</b> --- addresses as used by a loader like avrdude --- and <b>Virtual Memory Addresses</b>, which are the addresses as used by the running program.</p>

<p>While it is possible to directly assign LMAs and VMAs to output sections in the linker script, the default linker scripts provided by Binutils assign <i>memory regions</i> (aka. <i>memory segments</i>) to the output sections. This has some advantages like a linker script that is easier to maintain. An output sections can be assigned to more than one memory region. For example, non-zero data in static storage (.data) goes to</p>
<dl> 
<dt>1.</dt> 
<dd>the data region (VMA), because such variables occupy RAM which has to be allocated</dd> 
<dt>2.</dt> 
<dd>the text region (LMA), because the initializers for such data has to be kept in some non-volatile memory (program ROM), so that the startup code can initialize that data so that the variables have their expected initial values when main() is entered.</dd>
</dl>
<p>The SECTIONS{} portion of a linker script models the input and output section, and it assignes the output section to the memory regions defined in the MEMORY{} part.</p> <h3>Memory Regions</h3>
<p>The <i>memory regions</i> defined in the default linker script model and correspond to the different kinds of memories of a device.</p>

<p>Region Virtual <br/> Address1 Flags Purpose text 02 rx <b>Executable code</b>, <b>vector table</b>, data in <b>PROGMEM</b>, __flash and __memx, <b>startup code</b>, <b>linker stubs</b>, initializers for .data data 0x8000002 rw Data in static storage rodata3 0xa000002 r Read-only data in static storage eeprom 0x810000 rw EEPROM data fuse 0x820000 rw Fuse bytes lock 0x830000 rw Lock bytes signature 0x840000 rw Device signature user_signatures 0x850000 rw User signature</p>

<p>Notes</p>

<dl> 
<dt>1.</dt> 
<dd>The <b>VMA</b>s for regions other than text are offset in order to linearize the non-linear memory address space of the AVR Harvard architecture. The target code only ever uses the lower 16 bits of the VMA to access objects in non-text regions.</dd> 
<dt>2.</dt> 
<dd>The addresses for regions text, data and rodata are actually defined as symbols like __TEXT_REGION_ORIGIN__, so that they can be adjusted by means of, say -Wl,--defsym,__DATA_REGION_ORIGIN__=0x800060. Same applies for the lengths of all the regions, which is __<i>NAME</i>_REGION_LENGTH__<i> for region </i><i>name</i><i>.</i></dd> 
<dt>3.</dt> 
<dd>The rodata region is only present in the avrxmega2_flmap and avrxmega4_flmap emulations, which is the case for Binutils since v2.42 for the AVR64 and AVR128 devices without -mrodata-in-ram.</dd>
</dl> <h2>Output Sections of the Default Linker Script</h2>
<p>This section describes the various <b>output sections</b> defined in the default linker description files.</p>

<p>Output Purpose Memory Region Section LMA VMA <b>.text</b><b> Executable code, data in progmem text text </b><b>.data</b><b> Non-zero data in static storage text data </b><b>.bss</b><b> Zero data in static storage --- data </b><b>.noinit</b><b> Non-initialized data in static storage --- data </b><b>.rodata</b><b>1 Read-only data in static storage text LMA + offset3 </b><b>.rodata</b><b>2 Read-only data in static storage 0x8000 * </b>__flmap<b>4 rodata </b><b>.eeprom</b><b> Data in EEPROM Note5 eeprom </b><b>.fuse</b><b> Fuse bytes fuse </b><b>.lock</b><b> Lock bytes lock </b><b>.signature</b><b> Signature bytes signature User signature bytes user_signatures</b></p>

<p>Notes</p>

<dl> 
<dt>1.</dt> 
<dd>On avrxmega3 and avrtiny devices.</dd> 
<dt>2.</dt> 
<dd>On AVR64 and AVR128 devices without -mrodata-in-ram.</dd> 
<dt>3.</dt> 
<dd>With an offset __RODATA_PM_OFFSET__ of 0x4000 or 0x8000 depending on the device.</dd> 
<dt>4.</dt> 
<dd>The value of symbol __flmap defaults to the last 32 KiB block of program memory, see the GCC v14 release notes.</dd> 
<dt>5.</dt> 
<dd>The <b>LMA</b> actually equals the <b>VMA</b>, but is unused. The flash loader like avrdude knows where to put the data,</dd>
</dl> <h3>The .text Output Section</h3>
<p>The .text output section contains the actual machine instructions which make up the program, but also additional code like jump tables and lookup tables placed in program memory with the <b>PROGMEM</b> attribute.</p>

<p>The .text output section contains the input sections described below. Input sections that are not used by the tools are omitted. A <b></b>*<b></b> wildcard stands for any sequence of characters, including empty ones, that are valid in a section name.</p>

<dl> 
<dt><b></b>.vectors<b> </b></dt> 
 
 
<dd>The .vectors sections contains the interrupt vector table which consists of jumps to <b>weak</b>ly defined labels: To __init for the first entry at index 0, and to __vector_<i>N</i><i> for the entry at index </i><i>N</i><i> 1. The default value for </i>__vector_<i>N</i><i> is </i>__bad_interrupt<i>, which jumps to weakly defined </i>__vector_default<i>, which jumps to </i>__vectors<i>, which is the start of the </i>.vectors<i> section.</i>  </dd>
</dl>
<p>Implementing an interrupt service ruotine (ISR) is performed with the help of the <b>ISR</b><b> macro in C/C++ code.</b></p>

<dl> 
<dt><b></b>.progmem.data<b> </b></dt> 
 
 
 
<dt><b></b>.progmem.data.*<b> </b></dt> 
 
 
 
<dt><b></b>.progmem.gcc.*<b> </b></dt> 
 
 
<dd>This section is used for read-only data declared with attribute <b>PROGMEM</b>, and for data in address-space __flash.  </dd>
</dl>
<p>The compiler assumes that the .progmem sectons are located in the lower 64 KiB of program memory. When it does not fit in the lower 64 KiB block, then the program reads garbage except <b>pgm_read_*_far</b> is used. In that case however, code can be located in the <b>.progmemx</b> section which does not require to be located in the lower program memory.</p>

<dl> 
<dt><b>.trampolines </b></dt> 
 
 
<dd>Linker stubs for indirect jumps and calls on devices with more than 128 KiB of program memory. This section must be located in the same 128 KiB block like the interrupt vector table. For some background on linker stubs, see the GCC documentation on EIND.  </dd> 
<dt><b></b>.text<b> </b></dt> 
 
 
 
<dt><b></b>.text.*<b> </b></dt> 
 
 
<dd>Executable code. This is where almost all of the executable code of an application will go.  </dd> 
<dt><b></b>.ctors<b> </b></dt> 
 
 
 
<dt><b></b>.dtors<b> </b></dt> 
 
 
<dd>Tables with addresses of static constructors and destructors, like C++ static constructors and functions declared with attribute constructor.  </dd> 
<dt><b>The </b>.init<i>N</i><i> Sections </i></dt> 
 
 
<dd>These sections are used to hold the startup code from reset up through the start of main().  </dd>
</dl>
<p>The .init<i>N</i><i> sections are executed in order from 0 to 9: The code from one init section falls through to the next higher init section. This is the reason for why code in these sections must be naked (more precisely, it must not contain return instructions), and why code in these sections must never be called explicitly.</i></p>

<p>When several modules put code in the same init section, the order of execuation is not specified.</p>

<p>Section Performs Hosted By Symbol1 .init0 <b>Weak</b>ly defines the __init label which is the jump target of the first vector in the interrupt vector table. When the user defines the __init() function, it will be jumped to instead. AVR-LibC2 .init1 Unused --- .init2</p>
<dl> 
<dt> •</dt> 
<dd>Clears <b></b>__zero_reg__<b> - Initializes the stack pointer to the value of weak symbol </b>__stack<b>, which has a default value of </b>RAMEND<b> as defined in </b>avr/io.h<b> - Initializes </b>EIND<b> to </b>hh8(pm(__vectors))<b> on devices that have it - Initializes </b>RAMPX<b>, </b>RAMPY<b>, </b>RAMPZ<b> and </b>RAMPD<b> on devices that have all of them AVR-LibC </b>.init3<b> Initializes the </b>NVMCTRLB.FLMAP<b> bit-field on devices that have it, except when </b>-mrodata-in-ram<b> is specified AVR-LibC </b>__do_flmap_init<b> </b>.init4<b> Initializes data in static storage: Initializes </b>\ref sec_dot_data <b></b>.data&quot;&lt;/tt&gt; and clears &lt;tt&gt;\ref sec_dot_bss &quot;.bss&quot;&lt;/tt&gt; &lt;td&gt;libgcc &lt;td&gt;\c __do_copy_data&lt;br&gt;\c __do_clear_bss &lt;/tr&gt; &lt;tr&gt; &lt;td&gt;&lt;tt&gt;.init5&lt;/tt&gt; &lt;td&gt;Unused &lt;td&gt;&amp;mdash; &lt;td&gt; &lt;/tr&gt; &lt;tr&gt; &lt;td&gt;&lt;tt&gt;.init6&lt;/tt&gt; &lt;td&gt;Run static C++ constructors and functions defined with &lt;code&gt;__attribute__((constructor))&lt;/code&gt;. &lt;td&gt;libgcc &lt;td&gt;\c __do_global_ctors &lt;/tr&gt; &lt;tr&gt; &lt;td&gt;&lt;tt&gt;.init7&lt;/tt&gt; &lt;td&gt;Unused &lt;td&gt;&amp;mdash; &lt;td rowspan=&quot;3&quot;&gt; &lt;/tr&gt; &lt;tr&gt; &lt;td&gt;&lt;tt&gt;.init8&lt;/tt&gt; &lt;td&gt;Unused &lt;td&gt;&amp;mdash; &lt;/tr&gt; &lt;tr&gt; &lt;td&gt;&lt;tt&gt;.init9&lt;/tt&gt; &lt;td&gt;Calls \c main and then jumps to \c #exit &lt;td&gt;AVR-LibC &lt;/tr&gt; &lt;/table&gt; Notes -# Code in the &lt;tt&gt;.init3&lt;/tt&gt;, &lt;tt&gt;.init4&lt;/tt&gt; and &lt;tt&gt;.init6&lt;/tt&gt; sections is optional; it will only be present when there is something to do. This will be tracked by the compiler &amp;mdash; or has to be tracked by the assembly programmer &amp;mdash; which pulls in the code from the respective library by means of the mentioned symbols, e.g. by linking with &lt;tt&gt;-Wl,-u,__do_flmap_init&lt;/tt&gt; or by means of @code .global __do_copy_data \endcode Conversely, when the respective code is not desired for some reason, the symbol can be satisfied by defining it with, say, &lt;tt&gt;-Wl,\--defsym,__do_copy_data=0&lt;/tt&gt; so that the code is not pulled in any more. -# The code is provided by &lt;a href=&quot;https://github.com/avrdudes/avr-libc/blob/main/crt1/gcrt1.S&quot; &gt;&lt;tt&gt;gcrt1.S&lt;/tt&gt;&lt;/a&gt;.&lt;/dd&gt;&lt;dt&gt;@anchor sec_dot_fini The &lt;code&gt;.fini&lt;em&gt;N&lt;/em&gt;&lt;/code&gt; Sections&lt;/dt&gt;&lt;dd&gt; Shutdown code. These sections are used to hold the exit code executed after return from main() or a call to exit(). The &lt;tt&gt;.fini&lt;em&gt;N&lt;/em&gt;&lt;/tt&gt; sections are executed in descending order from 9 to 0 in a fallthrough manner. &lt;table&gt; &lt;caption&gt;The &lt;tt&gt;.fini&lt;em&gt;N&lt;/em&gt;&lt;/tt&gt; Sections&lt;/caption&gt; &lt;tr&gt; &lt;th&gt;Section &lt;th&gt;Performs &lt;th&gt;Hosted By &lt;th&gt;Symbol &lt;/tr&gt; &lt;tr&gt; &lt;td&gt;&lt;tt&gt;.fini9&lt;/tt&gt; &lt;td&gt;Defines \c _exit and weakly defines the \c #exit label &lt;td&gt;libgcc &lt;td rowspan=&quot;3&quot;&gt; &lt;/tr&gt; &lt;tr&gt; &lt;td&gt;&lt;tt&gt;.fini8&lt;/tt&gt; &lt;td&gt;Run functions registered with \c atexit() &lt;td&gt;AVR-LibC &lt;/tr&gt; &lt;tr&gt; &lt;td&gt;&lt;tt&gt;.fini7&lt;/tt&gt; &lt;td&gt;Unused &lt;td&gt;&amp;mdash; &lt;/tr&gt; &lt;tr&gt; &lt;td&gt;&lt;tt&gt;.fini6&lt;/tt&gt; &lt;td&gt;Run static C++ destructors and functions defined with &lt;code&gt;__attribute__((destructor))&lt;/code&gt; &lt;td&gt;libgcc &lt;td&gt;\c __do_global_dtors &lt;/tr&gt; &lt;tr&gt; &lt;td&gt;&lt;tt&gt;.fini5...1&lt;/tt&gt; &lt;td&gt;Unused &lt;td&gt;&amp;mdash; &lt;td rowspan=&quot;2&quot;&gt; &lt;/tr&gt; &lt;tr&gt; &lt;td&gt;&lt;tt&gt;.fini0&lt;/tt&gt; &lt;td&gt;Globally disables interrupts and enters an infinite loop to label \c __stop_program &lt;td&gt;libgcc &lt;/tr&gt; &lt;/table&gt; It is unlikely that ordinary code uses the fini sections. When there are no static destructors and \c atexit() is not used, then the respective code is not pulled in form the libraries, and the fini code just consumes four bytes: a \c CLI and a RJMP to itself. Common use cases of fini code is when running the GCC test suite where it reduces fallout, and in simulators to determine (un)orderly termination of a simulated program.&lt;/dd&gt;&lt;dt&gt;@anchor sec_dot_progmemx &lt;tt&gt;.progmemx.*&lt;/tt&gt;&lt;/dt&gt;&lt;dd&gt; Read-only data in program memory without the requirement that it must reside in the lower 64 KiB. The compiler uses this section for data in the named address-space \c __memx. Data can be accessed with \ref avr_pgmspace &quot;pgm_read_*_far&quot; when it is not in a named address-space: @code #include &lt;avr/pgmspace.h&gt; const __memx int array1[] = { 1, 4, 9, 16, 25, 36 }; PROGMEM_FAR const int array2[] = { 2, 3, 5, 7, 11, 13, 17 }; int add (uint8_t id1, uint8_t id2) { uint_farptr_t p_array2 = pgm_get_far_address (array2); int val2 = pgm_read_int_far (p_array2 + sizeof(int) * id2); return val2 + array1[id1]; } \endcode&lt;/dd&gt;&lt;dt&gt;@anchor sec_dot_jumptables &lt;tt&gt;.jumptables*&lt;/tt&gt;&lt;/dt&gt;&lt;dd&gt; Used to place jump tables in some cases.&lt;/dd&gt;&lt;/dl&gt;@subsection sec_dot_data The .data Output SectionThis section contains data in static storage which has an initializerthat is not all zeroes.This includes the following input sections:&lt;dl&gt; &lt;dt&gt;&lt;tt&gt;.data*&lt;/tt&gt;&lt;/dt&gt; &lt;dd&gt; Read-write data &lt;/dd&gt; &lt;dt&gt;&lt;tt&gt;.rodata*&lt;/tt&gt;&lt;/dt&gt; &lt;dd&gt; Read-only data. These input sections are only included on devices that host read-only data in RAM. &lt;/dd&gt;&lt;/dl&gt;It is possible to tell the linker the SRAM address of the beginning of the&lt;tt&gt;.data&lt;/tt&gt; section. This is accomplished by linking with@code avr-gcc ... -Tdata addr -Wl,--defsym,__DATA_REGION_START__=addr\endcodeNote that &lt;tt&gt;addr&lt;/tt&gt; must be \ref harvard_arch &quot;offset&quot; by adding0x800000 the to real SRAM address so that the linker knows that the address isin the SRAM memory segment. Thus, if you want the &lt;tt&gt;.data&lt;/tt&gt; sectionto start at \c 0x1100, pass \c 0x801100 as the address to the linker.\noteWhen using \c malloc() in the application (which could even happen insidelibrary calls), \ref malloc_extram &quot;additional adjustments&quot; are required.@subsection sec_dot_bss The .bss Output SectionData in static storage that will be zeroed by the startup code.This are data objects without explicit initializer, and data objectswith initializers that are all zeroes.Input sections are &lt;tt&gt;.bss*&lt;/tt&gt; and \c COMMON. Common symbols aredefined with directives &lt;tt&gt;.comm&lt;/tt&gt; or &lt;tt&gt;.lcomm&lt;/tt&gt;.@subsection sec_dot_noinit The .noinit Output SectionData objects in static storage that should not be initialized by thestartup code. As the C/C++ standard requires that &lt;em&gt;all&lt;/em&gt; datain static storage is initialized &amp;mdash; which includes data without explicitinitializer, which will be initialized to all zeroes &amp;mdash; such objectshave to be put into section &lt;tt&gt;.noinit&lt;/tt&gt; by hand:@code __attribute__ ((section (&quot;.noinit&quot;)))int foo;\endcodeThe only input section in this output section is &lt;tt&gt;.noinit&lt;/tt&gt;.Only data without initializer can be put in this section.@subsection sec_dot_rodata The .rodata Output SectionThis section contains read-only data in static storage from&lt;tt&gt;.rodata*&lt;/tt&gt; input sections. This output section is onlypresent for devices where read-only data remains in program memory,which are the devices where (parts of) the program memory are visible in theRAM address space. This is currently the case for the emulations\c avrtiny, \c avrxmega3, \c avrxmega2_flmap and \c avrxmega4_flmap.@subsection sec_dot_eeprom The .eeprom Output SectionThis is where EEPROM variables are stored, for example variables declaredwith the \c #EEMEM attribute.The only input section (pattern) is &lt;tt&gt;.eeprom*&lt;/tt&gt;.@subsection sec_dot_fuse The .fuse, .lock and .signature Output SectionsThese sections contain fuse bytes, lock bytes and device signature bytes,respectively. The respective input section patterns are&lt;tt&gt;.fuse*&lt;/tt&gt; &lt;tt&gt;.lock*&lt;/tt&gt; and &lt;tt&gt;.signature*&lt;/tt&gt;.@subsection sec_dot_note The .note.gnu.avr.deviceinfo SectionThis section is actually &lt;em&gt;not mentioned&lt;/em&gt; in the default linkerscript, which means it is an \ref sec_orphan &quot;orphan section&quot;and hence the respective output section is implicit.The startup code from AVR-LibC puts device information in that sectionto be picked up by simulators or tools like avr-size, avr-objdump,avr-readelf, etc,The section is contained in the ELF file but not loaded onto the target.Source of the device specific information are the device header fileand compiler builtin macros. The layout conforms to the standard&lt;a href=&quot;https://man7.org/linux/man-pages/man5/elf.5.html&quot; &gt;ELF note section&lt;/a&gt; layout and is laid out as follows.@code #include &lt;elf.h&gt;typedef struct{ Elf32_Word n_namesz; /* AVR_NOTE_NAME_LEN */ Elf32_Word n_descsz; /* size of avr_desc */ Elf32_Word n_type; /* 1 - the only AVR note type */} Elf32_Nhdr;#define AVR_NOTE_NAME_LEN 4struct note_gnu_avr_deviceinfo{ Elf32_Nhdr nhdr; char note_name[AVR_NOTE_NAME_LEN]; /* = &quot;AVR\0&quot; */ struct { Elf32_Word flash_start; Elf32_Word flash_size; Elf32_Word sram_start; Elf32_Word sram_size; Elf32_Word eeprom_start; Elf32_Word eeprom_size; Elf32_Word offset_table_size; /* Offset table containing byte offsets into string table that immediately follows it. index 0: Device name byte offset */ Elf32_Off offset_table[1]; /* Standard ELF string table. index 0 : NULL index 1 : Device name index 2 : NULL */ char strtab[2 + strlen(__AVR_DEVICE_NAME__)]; } avr_desc;};\endcodeThe contents of this section can be displayed with- &lt;tt&gt;avr-objdump -P avr-deviceinfo &lt;em&gt;file&lt;/em&gt;&lt;/tt&gt;, which is supported sinceBinutils v2.43.- &lt;tt&gt;avr-readelf -n &lt;em&gt;file&lt;/em&gt;&lt;/tt&gt;, which displays all notes.@section sec_symbols Symbols in the Default Linker ScriptMost of the symbols like \c main are defined in the code of theapplication, but some symbols are defined in the default linker script:&lt;dl&gt;&lt;dt&gt;&lt;tt&gt;__&lt;em&gt;name&lt;/em&gt;_REGION_ORIGIN__&lt;/tt&gt;&lt;/dt&gt;&lt;dd&gt; Describes the physical properties of memory region &lt;tt&gt;&lt;em&gt;name&lt;/em&gt;&lt;/tt&gt;, where &lt;tt&gt;&lt;em&gt;name&lt;/em&gt;&lt;/tt&gt; is one of \c TEXT or \c DATA. The address is a VMA and offset at explained above. &lt;br&gt; The linker script only supplies a default for the symbol values when they have not been defined by other means, like for example in the startup code or by &lt;tt&gt;\ref opt_defsym &quot;--defsym&quot;&lt;/tt&gt;. For example, to let the code start at address \c 0x100, one can link with @verbatim avr-gcc ... -Ttext=0x100 -Wl,--defsym,__TEXT_REGION_ORIGIN__=0x100 \endverbatim&lt;/dd&gt;&lt;dt&gt;&lt;tt&gt;__&lt;em&gt;name&lt;/em&gt;_REGION_LENGTH__&lt;/tt&gt;&lt;/dt&gt;&lt;dd&gt; Describes the physical properties of memory region &lt;tt&gt;&lt;em&gt;name&lt;/em&gt;&lt;/tt&gt;, where &lt;tt&gt;&lt;em&gt;name&lt;/em&gt;&lt;/tt&gt; is one of: \c TEXT, \c DATA, \c EEPROM, \c LOCK, \c FUSE, \c SIGNATURE or \c USER_SIGNATURE. &lt;br&gt; Only a default is supplied when the symbol is not yet defined by other means. Most of these symbols are \ref dot_weak &quot;weakly&quot; defined in the startup code.&lt;/dd&gt;&lt;dt&gt;&lt;tt&gt;__data_start&lt;/tt&gt;&lt;/dt&gt;&lt;dt&gt;&lt;tt&gt;__data_end&lt;/tt&gt;&lt;/dt&gt;&lt;dd&gt; Start and (one past the) end \ref sec_vma &quot;VMA&quot; address of the &lt;tt&gt;\ref sec_dot_data &quot;.data&quot;&lt;/tt&gt; section in RAM.&lt;/dd&gt;&lt;dt&gt;&lt;tt&gt;__data_load_start&lt;/tt&gt;&lt;/dt&gt;&lt;dt&gt;&lt;tt&gt;__data_load_end&lt;/tt&gt;&lt;/dt&gt;&lt;dd&gt; Start and (one past the) end \ref sec_lma &quot;LMA&quot; address of the &lt;tt&gt;\ref sec_dot_data &quot;.data&quot;&lt;/tt&gt; section initializers located in program memory. Used together with the VMA addresses above by the \ref sec_dot_init &quot;startup code&quot; to copy data initializers from program memory to RAM.&lt;/dd&gt;&lt;dt&gt;&lt;tt&gt;__bss_start&lt;/tt&gt;&lt;/dt&gt;&lt;dt&gt;&lt;tt&gt;__bss_end&lt;/tt&gt;&lt;/dt&gt;&lt;dd&gt; Start and (one past the) end VMA address of the &lt;tt&gt;\ref sec_dot_bss &quot;.bss&quot;&lt;/tt&gt; section. The startup code clears this part of the RAM.&lt;/dd&gt;&lt;dt&gt;&lt;tt&gt;__rodata_start&lt;/tt&gt;&lt;/dt&gt;&lt;dt&gt;&lt;tt&gt;__rodata_end&lt;/tt&gt;&lt;/dt&gt;&lt;dt&gt;&lt;tt&gt;__rodata_load_start&lt;/tt&gt;&lt;/dt&gt;&lt;dt&gt;&lt;tt&gt;__rodata_load_end&lt;/tt&gt;&lt;/dt&gt;&lt;dd&gt; Start and (one past the) end VMA resp. LMA address of the \c \.rodata output section. These symbols are only defined when \c \.rodata is not output to the \c text region, which is the case for emulations \c avrxmega2_flmap and \c avrxmega4_flmap.&lt;/dd&gt;&lt;dt&gt;&lt;tt&gt;__heap_start&lt;/tt&gt;&lt;/dt&gt;&lt;dd&gt; One past the last object located in static storage. Immediately follows the &lt;tt&gt;\ref sec_dot_noinit &quot;.noinit&quot;&lt;/tt&gt; section (which immediately follows &lt;tt&gt;\ref sec_dot_bss &quot;.bss&quot;&lt;/tt&gt;, which immediately follows &lt;tt&gt;\ref sec_dot_data &quot;.data&quot;&lt;/tt&gt;). Used by \ref malloc &quot;malloc()&quot; and friends.&lt;/dd&gt;&lt;/dl&gt;Code that computes a checksum over all relevant code and data in programmemory has to consider:- The range from the beginning of the \c \.text section(address 0x0 in the default layout) up to \c __data_load_start.- For emulations that have the \c rodata\ref sec_memory_regions &quot;memory region&quot;,the range from \c __rodata_load_start to \c __rodata_load_end has also to betaken into account.@section sec_size Output Sections and Code SizeThe \c avr-size program (part of Binutils), coming from a Unix background,doesn't account for the &lt;code&gt;\ref sec_dot_data &quot;.data&quot;&lt;/code&gt; initializationspace added to the &lt;code&gt;\ref sec_dot_text &quot;.text&quot;&lt;/code&gt; section,so in order to know how much flash the final program will consume, oneneeds to add the values for both, &lt;code&gt;.text&lt;/code&gt; and &lt;code&gt;.data&lt;/code&gt;(but not &lt;code&gt;\ref sec_dot_bss &quot;.bss&quot;&lt;/code&gt;), while the amount ofpre-allocated SRAM is the sum of &lt;code&gt;.data&lt;/code&gt; and &lt;code&gt;.bss&lt;/code&gt;.Memory usage and free memory can also be displayed with@verbatim avr-objdump -P mem-usage code.elf\endverbatim@section sec_using Using Sections@subsection c_sections In C/C++ CodeThe following example shows how to read and reset the \c MCUCR specialfunction register on ATmega328.This SFR holds to reset source like &quot;watchdog reset&quot; or &quot;external reset&quot;,and should be read early, prior to the initialization of RAM andexecution of static constructors which may take some time. This means thecode has to be placed prior to &lt;tt&gt;\ref sec_dot_init &quot;.init4&quot;&lt;/tt&gt;which initializes static storage, but after &lt;tt&gt;.init2&lt;/tt&gt; whichinitializes &lt;tt&gt;\ref zero_reg &quot;__zero_reg__&quot;&lt;/tt&gt;.As the code runs prior to the initialization of static storage,variable \c mcucr must be placed in section&lt;tt&gt;\ref sec_dot_noinit &quot;.noinit&quot;&lt;/tt&gt; so that it won't be overriddenby that part of the startup code:@code #include &lt;avr/io.h&gt;__attribute__((section(&quot;.noinit&quot;)))uint8_t mcucr;__attribute__((used, unused, naked, section(&quot;.init3&quot;)))static void read_MCUCR (void){ mcucr = MCUCR; MCUCR = 0;}\endcode- The \c used attribute tells the compiler that the functionis used although it is never called.- The \c unused attribute tells the compiler that it is fine thatthe function is unused, and silences respective diagnosticsabout the seemingly unused functions.- The \c naked attribute is required because the code is located in aninit section. The function &lt;em&gt;must not have a \c RET statement&lt;/em&gt;because the function is never called.According to the GCC documentation, the only code supported in nakedfunctions is inline assembly, but the code above is simple enough sothat GCC can deal with it.@subsection asm_sections In Assembly CodeExample:@code #include &lt;avr/io.h&gt;.section .init3,&quot;ax&quot;,@progbits lds r0, MCUCR.pushsection .noinit,&quot;a&quot;,@nobitsmcucr: .type mcucr, @object .size mcucr, 1 .space 1.popsection ; Proceed with .init3 sts mcucr, r0 sts MCUCR, __zero_reg__ ; Initialized in .init2.text .global main .type main, @function lds r24, mcucr clr r25 rjmp putchar .size main, .-main\endcode- The &lt;tt&gt;&quot;ax&quot;&lt;/tt&gt; \ref sec_flags &quot;flags&quot; tells that the sections is&lt;b&gt;a&lt;/b&gt;llocatable (consumes space on the target hardware) and ise&lt;b&gt;x&lt;/b&gt;ecutable.- The &lt;tt&gt;\@progbits&lt;/tt&gt; \ref sec_type &quot;type&quot;tells that the section contains bits that have to be uploaded to thetarget hardware.For more detais, see the see the gas user manual on the&lt;a href=&quot;https://sourceware.org/binutils/docs/as/Section.html#ELF-Version&quot; &gt;.section</dd>
</dl>
<p>directive.</p>

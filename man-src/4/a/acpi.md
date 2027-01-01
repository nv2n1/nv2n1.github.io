---
title: "acpi(4)"
name: "acpi"
section: "4"
letter: "a"
url: "/docs/linux/man/4-acpi/"
description: "acpi – Advanced Configuration and Power Management support"
---

<p><code>acpi</code> – Advanced Configuration and Power Management support</p> <h2>SYNOPSIS</h2>
<p>device acpi</p><p>options ACPI_DEBUG options DDB</p><h2>DESCRIPTION</h2>
<p>The <code>acpi</code> driver provides support for the Intel/Microsoft/Compaq/Toshiba ACPI standard. This support includes platform hardware discovery (superseding the PnP and PCI BIOS), as well as power management (superseding APM) and other features. ACPI core support is provided by the ACPI CA reference implementation from Intel.</p>
<p>Note that the <code>acpi</code> driver is automatically loaded by the loader(8), and should only be compiled into the kernel on platforms where ACPI is mandatory.</p> <h2>SYSCTL VARIABLES</h2>
<p>The <code>acpi</code> driver is intended to provide power management without user intervention. If the default settings are not optimal, the following sysctls can be used to modify or monitor <code>acpi</code> behavior. Note that some variables will be available only if the given hardware supports them (such as <var>hw.acpi.acline</var>).</p>
<dl> 
<dt><var>debug.acpi.enable_debug_objects</var></dt> 
<dd>Enable dumping Debug objects without <code>options ACPI_DEBUG</code>. Default is 0, ignore Debug objects.</dd> 
<dt><var>dev.cpu.N.cx_usage</var></dt> 
<dd>Debugging information listing the percent of total usage for each sleep state. The values are reset when <var>dev.cpu.N.cx_lowest</var> is modified.</dd> 
<dt><var>dev.cpu.N.cx_lowest</var></dt> 
<dd>Lowest Cx state to use for idling the CPU. A scheduling algorithm will select states between <code>C1</code> and this setting as system load dictates. To enable ACPI CPU idling control, <var>machdep.idle</var> should be set to <code>acpi</code> if it is listed in <var>machdep.idle_available</var>.</dd> 
<dt><var>hw.acpi.cpu.cx_supported</var></dt> 
<dd>List of supported CPU idle states and their transition latency in microseconds. Each state has a type (e.g., <code>C2</code>). <code>C1</code> is equivalent to the ia32 <code>HLT</code> instruction, <code>C2</code> provides a deeper sleep with the same semantics, and <code>C3</code> provides the deepest sleep but additionally requires bus mastering to be disabled. States greater than <code>C3</code> provide even more power savings with the same semantics as the <code>C3</code> state. Deeper sleeps provide more power savings but increased transition latency when an interrupt occurs.</dd> 
<dt><var>dev.cpu.N.cx_method</var></dt> 
<dd>List of supported CPU idle states and their transition methods, as directed by the firmware.</dd> 
<dt><var>hw.acpi.acline</var></dt> 
<dd>AC line state (1 means online, 0 means on battery power).</dd> 
<dt><var>hw.acpi.disable_on_reboot</var></dt> 
<dd>Disable ACPI during the reboot process. Most systems reboot fine with ACPI still enabled, but some require exiting to legacy mode first. Default is 0, leave ACPI enabled.</dd> 
<dt><var>hw.acpi.handle_reboot</var></dt> 
<dd>Use the ACPI Reset Register capability to reboot the system. Some newer systems require use of this register, while some only work with legacy rebooting support.</dd> 
<dt><var>hw.acpi.lid_switch_state</var></dt> 
<dd>Suspend state (<code>S1</code>–<code>S5</code>) to enter when the lid switch (i.e., a notebook screen) is closed. Default is “<code>NONE</code>” (do nothing).</dd> 
<dt><var>hw.acpi.power_button_state</var></dt> 
<dd>Suspend state (<code>S1</code>–<code>S5</code>) to enter when the power button is pressed. Default is <code>S5</code> (power-off nicely).</dd> 
<dt><var>hw.acpi.reset_video</var></dt> 
<dd>Reset the video adapter from real mode during the resume path. Some systems need this help, others have display problems if it is enabled. Default is 0 (disabled).</dd> 
<dt><var>hw.acpi.s4bios</var></dt> 
<dd>Indicate whether the system supports <code>S4BIOS</code>. This means that the BIOS can handle all the functions of suspending the system to disk. Otherwise, the OS is responsible for suspending to disk (<code>S4OS</code>). Most current systems do not support <code>S4BIOS</code>.</dd> 
<dt><var>hw.acpi.sleep_button_state</var></dt> 
<dd>Suspend state (<code>S1</code>–<code>S5</code>) to enter when the sleep button is pressed. This is usually a special function button on the keyboard. Default is <code>S3</code> (suspend-to-RAM).</dd> 
<dt><var>hw.acpi.sleep_delay</var></dt> 
<dd>Wait this number of seconds between preparing the system to suspend and actually entering the suspend state. Default is 1 second.</dd> 
<dt><var>hw.acpi.supported_sleep_state</var></dt> 
<dd>Suspend states (<code>S1</code>–<code>S5</code>) supported by the BIOS. <dl> 
<dt><code>S1</code></dt> 
<dd>Quick suspend to RAM. The CPU enters a lower power state, but most peripherals are left running.</dd> 
<dt><code>S2</code></dt> 
<dd>Lower power state than <code>S1</code>, but with the same basic characteristics. Not supported by many systems.</dd> 
<dt><code>S3</code></dt> 
<dd>Suspend to RAM. Most devices are powered off, and the system stops running except for memory refresh.</dd> 
<dt><code>S4</code></dt> 
<dd>Suspend to disk. All devices are powered off, and the system stops running. When resuming, the system starts as if from a cold power on. Not yet supported by FreeBSD unless <code>S4BIOS</code> is available.</dd> 
<dt><code>S5</code></dt> 
<dd>System shuts down cleanly and powers off.</dd> </dl> </dd> 
<dt><var>hw.acpi.verbose</var></dt> 
<dd>Enable verbose printing from the various ACPI subsystems.</dd>
</dl> <h2>LOADER TUNABLES</h2>
<p>Tunables can be set at the loader(8) prompt before booting the kernel or stored in /boot/loader.conf. Many of these tunables also have a matching <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) entry for access after boot.</p>
<dl> 
<dt><var>acpi_dsdt_load</var></dt> 
<dd>Enables loading of a custom ACPI DSDT.</dd> 
<dt><var>acpi_dsdt_name</var></dt> 
<dd>Name of the DSDT table to load, if loading is enabled.</dd> 
<dt><var>debug.acpi.cpu_unordered</var></dt> 
<dd>Do not use the MADT to match ACPI Processor objects to CPUs. This is needed on a few systems with a buggy BIOS that does not use consistent processor IDs. Default is 0 (disabled).</dd> 
<dt><var>debug.acpi.disabled</var></dt> 
<dd>Selectively disables portions of ACPI for debugging purposes.</dd> 
<dt><var>debug.acpi.interpreter_slack</var></dt> 
<dd>Enable less strict ACPI implementations. Default is 1, ignore common BIOS mistakes.</dd> 
<dt><var>debug.acpi.max_threads</var></dt> 
<dd>Specify the number of task threads that are started on boot. Limiting this to 1 may help work around various BIOSes that cannot handle parallel requests. The default value is 3.</dd> 
<dt><var>debug.acpi.quirks</var></dt> 
<dd>Override any automatic quirks completely.</dd> 
<dt><var>debug.acpi.resume_beep</var></dt> 
<dd>Beep the PC speaker on resume. This can help diagnose suspend/resume problems. Default is 0 (disabled).</dd> 
<dt><var>hint.acpi.0.disabled</var></dt> 
<dd>Set this to 1 to disable all of ACPI. If ACPI has been disabled on your system due to a blacklist entry for your BIOS, you can set this to 0 to re-enable ACPI for testing.</dd> 
<dt><var>hw.acpi.ec.poll_timeout</var></dt> 
<dd>Delay in milliseconds to wait for the EC to respond. Try increasing this number if you get the error &quot;<code>AE_NO_HARDWARE_RESPONSE</code>&quot;.</dd> 
<dt><var>hw.acpi.host_mem_start</var></dt> 
<dd>Override the assumed memory starting address for PCI host bridges.</dd> 
<dt><var>hw.acpi.install_interface</var>, <var>hw.acpi.remove_interface</var></dt> 
<dd>Install or remove OS interface(s) to control return value of ‘<code>_OSI</code>’ query method. When an OS interface is specified in <var>hw.acpi.install_interface</var>, <code>_OSI</code> query for the interface returns it is <i>supported</i>. Conversely, when an OS interface is specified in <var>hw.acpi.remove_interface</var>, <code>_OSI</code> query returns it is <i>not supported</i>. Multiple interfaces can be specified in a comma-separated list and any leading white spaces will be ignored. For example, &quot;<code>FreeBSD, Linux</code>&quot; is a valid list of two interfaces &quot;<code>FreeBSD</code>&quot; and &quot;<code>Linux</code>&quot;.</dd> 
<dt><var>hw.acpi.reset_video</var></dt> 
<dd>Enables calling the VESA reset BIOS vector on the resume path. This can fix some graphics cards that have problems such as LCD white-out after resume. Default is 0 (disabled).</dd> 
<dt><var>hw.acpi.serialize_methods</var></dt> 
<dd>Allow override of whether methods execute in parallel or not. Enable this for serial behavior, which fixes &quot;<code>AE_ALREADY_EXISTS</code>&quot; errors for AML that really cannot handle parallel method execution. It is off by default since this breaks recursive methods and some IBMs use such code.</dd> 
<dt><var>hw.acpi.verbose</var></dt> 
<dd>Turn on verbose debugging information about what ACPI is doing.</dd> 
<dt><var>hw.pci.link.%s.%d.irq</var></dt> 
<dd>Override the interrupt to use for this link and index. This capability should be used carefully, and only if a device is not working with <code>acpi</code> enabled. &quot;%s&quot; is the name of the link (e.g., LNKA). &quot;%d&quot; is the resource index when the link supports multiple IRQs. Most PCI links only have one IRQ resource, so the below form should be used.</dd> 
<dt><var>hw.pci.link.%s.irq</var></dt> 
<dd>Override the interrupt to use. This capability should be used carefully, and only if a device is not working with <code>acpi</code> enabled. &quot;%s&quot; is the name of the link (e.g., LNKA).</dd>
</dl> <h2>DISABLING ACPI</h2>
<p>Since ACPI support on different platforms varies greatly, there are many debugging and tuning options available.</p>
<p>For machines known not to work with <code>acpi</code> enabled, there is a BIOS blacklist. Currently, the blacklist only controls whether <code>acpi</code> should be disabled or not. In the future, it will have more granularity to control features (the infrastructure for that is already there).</p>
<p>To enable <code>acpi</code> (for debugging purposes, etc.) on machines that are on the blacklist, set the kernel environment variable <var>hint.acpi.0.disabled</var> to 0. Before trying this, consider updating your BIOS to a more recent version that may be compatible with ACPI.</p>
<p>To disable the <code>acpi</code> driver completely, set the kernel environment variable <var>hint.acpi.0.disabled</var> to 1.</p>
<p>Some i386 machines totally fail to operate with some or all of ACPI disabled. Other i386 machines fail with ACPI enabled. Disabling all or part of ACPI on non-i386 platforms (i.e., platforms where ACPI support is mandatory) may result in a non-functional system.</p>
<p>The <code>acpi</code> driver comprises a set of drivers, which may be selectively disabled in case of problems. To disable a sub-driver, list it in the kernel environment variable <var>debug.acpi.disabled</var>. Multiple entries can be listed, separated by a space.</p>
<p>ACPI sub-devices and features that can be disabled:</p>
<dl> 
<dt><code>all</code></dt> 
<dd>Disable all ACPI features and devices.</dd> 
<dt><code>acad</code></dt> 
<dd>(<var>device</var>) Supports AC adapter.</dd> 
<dt><code>bus</code></dt> 
<dd>(<var>feature</var>) Probes and attaches subdevices. Disabling will avoid scanning the ACPI namespace entirely.</dd> 
<dt><code>children</code></dt> 
<dd>(<var>feature</var>) Attaches standard ACPI sub-drivers and devices enumerated in the ACPI namespace. Disabling this has a similar effect to disabling “<code>bus</code>”, except that the ACPI namespace will still be scanned.</dd> 
<dt><code>button</code></dt> 
<dd>(<var>device</var>) Supports ACPI button devices (typically power and sleep buttons).</dd> 
<dt><code>cmbat</code></dt> 
<dd>(<var>device</var>) Control-method batteries device.</dd> 
<dt><code>cpu</code></dt> 
<dd>(<var>device</var>) Supports CPU power-saving and speed-setting functions.</dd> 
<dt><code>ec</code></dt> 
<dd>(<var>device</var>) Supports the ACPI Embedded Controller interface, used to communicate with embedded platform controllers.</dd> 
<dt><code>isa</code></dt> 
<dd>(<var>device</var>) Supports an ISA bus bridge defined in the ACPI namespace, typically as a child of a PCI bus.</dd> 
<dt><code>lid</code></dt> 
<dd>(<var>device</var>) Supports an ACPI laptop lid switch, which typically puts a system to sleep.</dd> 
<dt><code>mwait</code></dt> 
<dd>(<var>feature</var>) Do not ask firmware for available x86-vendor specific methods to enter <code>Cx</code> sleep states. Only query and use the generic I/O-based entrance method. The knob is provided to work around inconsistencies in the tables filled by firmware.</dd> 
<dt><code>quirks</code></dt> 
<dd>(<var>feature</var>) Do not honor quirks. Quirks automatically disable ACPI functionality based on the XSDT table's OEM vendor name and revision date.</dd> 
<dt><code>pci</code></dt> 
<dd>(<var>device</var>) Supports Host to PCI bridges.</dd> 
<dt><code>pci_link</code></dt> 
<dd>(<var>feature</var>) Performs PCI interrupt routing.</dd> 
<dt><code>sysresource</code></dt> 
<dd>(<var>device</var>) Pseudo-devices containing resources which ACPI claims.</dd> 
<dt><code>thermal</code></dt> 
<dd>(<var>device</var>) Supports system cooling and heat management.</dd> 
<dt><code>timer</code></dt> 
<dd>(<var>device</var>) Implements a timecounter using the ACPI fixed-frequency timer.</dd> 
<dt><code>video</code></dt> 
<dd>(<var>device</var>) Supports acpi_video(4) which may conflict with agp(4) device.</dd>
</dl>
<p>It is also possible to avoid portions of the ACPI namespace which may be causing problems, by listing the full path of the root of the region to be avoided in the kernel environment variable <var>debug.acpi.avoid</var>. The object and all of its children will be ignored during the bus/children scan of the namespace. The ACPI CA code will still know about the avoided region.</p> <h2>DEBUGGING OUTPUT</h2>
<p>To enable debugging output, <code>acpi</code> must be compiled with <code>options ACPI_DEBUG</code>. Debugging output is separated between layers and levels, where a layer is a component of the ACPI subsystem, and a level is a particular kind of debugging output.</p>
<p>Both layers and levels are specified as a whitespace-separated list of tokens, with layers listed in <var>debug.acpi.layer</var> and levels in <var>debug.acpi.level</var>.</p>
<p>The first set of layers is for ACPI-CA components, and the second is for FreeBSD drivers. The ACPI-CA layer descriptions include the prefix for the files they refer to. The supported layers are:</p>

<dl> 
<dt><code>ACPI_UTILITIES</code></dt> 
<dd>Utility (&quot;ut&quot;) functions</dd> 
<dt><code>ACPI_HARDWARE</code></dt> 
<dd>Hardware access (&quot;hw&quot;)</dd> 
<dt><code>ACPI_EVENTS</code></dt> 
<dd>Event and GPE (&quot;ev&quot;)</dd> 
<dt><code>ACPI_TABLES</code></dt> 
<dd>Table access (&quot;tb&quot;)</dd> 
<dt><code>ACPI_NAMESPACE</code></dt> 
<dd>Namespace evaluation (&quot;ns&quot;)</dd> 
<dt><code>ACPI_PARSER</code></dt> 
<dd>AML parser (&quot;ps&quot;)</dd> 
<dt><code>ACPI_DISPATCHER</code></dt> 
<dd>Internal representation of interpreter state (&quot;ds&quot;)</dd> 
<dt><code>ACPI_EXECUTER</code></dt> 
<dd>Execute AML methods (&quot;ex&quot;)</dd> 
<dt><code>ACPI_RESOURCES</code></dt> 
<dd>Resource parsing (&quot;rs&quot;)</dd> 
<dt><code>ACPI_CA_DEBUGGER</code></dt> 
<dd>Debugger implementation (&quot;db&quot;, &quot;dm&quot;)</dd> 
<dt><code>ACPI_OS_SERVICES</code></dt> 
<dd>Usermode support routines (&quot;os&quot;)</dd> 
<dt><code>ACPI_CA_DISASSEMBLER</code></dt> 
<dd>Disassembler implementation (unused)</dd> 
<dt><code>ACPI_ALL_COMPONENTS</code></dt> 
<dd>All the above ACPI-CA components</dd> 
<dt><code>ACPI_AC_ADAPTER</code></dt> 
<dd>AC adapter driver</dd> 
<dt><code>ACPI_BATTERY</code></dt> 
<dd>Control-method battery driver</dd> 
<dt><code>ACPI_BUS</code></dt> 
<dd>ACPI, ISA, and PCI bus drivers</dd> 
<dt><code>ACPI_BUTTON</code></dt> 
<dd>Power and sleep button driver</dd> 
<dt><code>ACPI_EC</code></dt> 
<dd>Embedded controller driver</dd> 
<dt><code>ACPI_FAN</code></dt> 
<dd>Fan driver</dd> 
<dt><code>ACPI_OEM</code></dt> 
<dd>Platform-specific driver for hotkeys, LED, etc.</dd> 
<dt><code>ACPI_POWER</code></dt> 
<dd>Power resource driver</dd> 
<dt><code>ACPI_PROCESSOR</code></dt> 
<dd>CPU driver</dd> 
<dt><code>ACPI_THERMAL</code></dt> 
<dd>Thermal zone driver</dd> 
<dt><code>ACPI_TIMER</code></dt> 
<dd>Timer driver</dd> 
<dt><code>ACPI_ALL_DRIVERS</code></dt> 
<dd>All the above FreeBSD ACPI drivers</dd>
</dl>
<p>The supported levels are:</p>

<dl> 
<dt><code>ACPI_LV_INIT</code></dt> 
<dd>Initialization progress</dd> 
<dt><code>ACPI_LV_DEBUG_OBJECT</code></dt> 
<dd>Stores to objects</dd> 
<dt><code>ACPI_LV_INFO</code></dt> 
<dd>General information and progress</dd> 
<dt><code>ACPI_LV_REPAIR</code></dt> 
<dd>Repair a common problem with predefined methods</dd> 
<dt><code>ACPI_LV_ALL_EXCEPTIONS</code></dt> 
<dd>All the previous levels</dd> 
<dt><code>ACPI_LV_PARSE</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>ACPI_LV_DISPATCH</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>ACPI_LV_EXEC</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>ACPI_LV_NAMES</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>ACPI_LV_OPREGION</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>ACPI_LV_BFIELD</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>ACPI_LV_TABLES</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>ACPI_LV_VALUES</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>ACPI_LV_OBJECTS</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>ACPI_LV_RESOURCES</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>ACPI_LV_USER_REQUESTS</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>ACPI_LV_PACKAGE</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>ACPI_LV_VERBOSITY1</code></dt> 
<dd>All the previous levels</dd> 
<dt><code>ACPI_LV_ALLOCATIONS</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>ACPI_LV_FUNCTIONS</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>ACPI_LV_OPTIMIZATIONS</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>ACPI_LV_VERBOSITY2</code></dt> 
<dd>All the previous levels</dd> 
<dt><code>ACPI_LV_ALL</code></dt> 
<dd>Synonym for &quot;<code>ACPI_LV_VERBOSITY2</code>&quot;</dd> 
<dt><code>ACPI_LV_MUTEX</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>ACPI_LV_THREADS</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>ACPI_LV_IO</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>ACPI_LV_INTERRUPTS</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>ACPI_LV_VERBOSITY3</code></dt> 
<dd>All the previous levels</dd> 
<dt><code>ACPI_LV_AML_DISASSEMBLE</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>ACPI_LV_VERBOSE_INFO</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>ACPI_LV_FULL_TABLES</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>ACPI_LV_EVENTS</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>ACPI_LV_VERBOSE</code></dt> 
<dd>All levels after &quot;<code>ACPI_LV_VERBOSITY3</code>&quot;</dd> 
<dt><code>ACPI_LV_INIT_NAMES</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>ACPI_LV_LOAD</code></dt> <dd style="width: auto;"> </dd>
</dl>
<p>Selection of the appropriate layer and level values is important to avoid massive amounts of debugging output. For example, the following configuration is a good way to gather initial information. It enables debug output for both ACPI-CA and the <code>acpi</code> driver, printing basic information about errors, warnings, and progress.</p> <pre>debug.acpi.layer=&quot;ACPI_ALL_COMPONENTS ACPI_ALL_DRIVERS&quot;
debug.acpi.level=&quot;ACPI_LV_ALL_EXCEPTIONS&quot;</pre> <p>Debugging output by the ACPI CA subsystem is prefixed with the module name in lowercase, followed by a source line number. Output from the FreeBSD-local code follows the same format, but the module name is uppercased.</p> <h2>OVERRIDING YOUR BIOS BYTECODE</h2>
<p>ACPI interprets bytecode named AML (ACPI Machine Language) provided by the BIOS vendor as a memory image at boot time. Sometimes, the AML code contains a bug that does not appear when parsed by the Microsoft implementation. FreeBSD provides a way to override it with your own AML code to work around or debug such problems. Note that all AML in your DSDT and any SSDT tables is overridden.</p>
<p>In order to load your AML code, you must edit /boot/loader.conf and include the following lines.</p> <pre>acpi_dsdt_load=&quot;YES&quot;
acpi_dsdt_name=&quot;/boot/acpi_dsdt.aml&quot; # You may change this name.</pre> <p>In order to prepare your AML code, you will need the acpidump(8) and iasl(8) utilities and some ACPI knowledge.</p> <h2>COMPATIBILITY</h2>
<p>ACPI is only found and supported on i386/ia32 and amd64.</p> <h2>SEE ALSO</h2>
<p>kenv(1), acpi_thermal(4), device.hints(5), <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5), acpiconf(8), acpidump(8), config(8), iasl(8)</p>
<p><cite>Compaq Computer Corporation, Intel Corporation, Microsoft Corporation, Phoenix Technologies Ltd., and Toshiba Corporation, Advanced Configuration and Power Interface Specification, <a href="http://acpi.info/spec.htm">http://acpi.info/spec.htm</a>, August 25, 2003.</cite></p> <h2>AUTHORS</h2>
<p>The ACPI CA subsystem is developed and maintained by Intel Architecture Labs.</p>
<p>The following people made notable contributions to the ACPI subsystem in FreeBSD: Michael Smith, Takanori Watanabe &lt;<a href="mailto:takawata@jp.FreeBSD.org">takawata@jp.FreeBSD.org</a>&gt;, Mitsuru IWASAKI &lt;<a href="mailto:iwasaki@jp.FreeBSD.org">iwasaki@jp.FreeBSD.org</a>&gt;, Munehiro Matsuda, Nate Lawson, the ACPI-jp mailing list at &lt;<a href="mailto:acpi-jp@jp.FreeBSD.org">acpi-jp@jp.FreeBSD.org</a>&gt;, and many other contributors.</p>
<p>This manual page was written by Michael Smith &lt;<a href="mailto:msmith@FreeBSD.org">msmith@FreeBSD.org</a>&gt;.</p> <h2>BUGS</h2>
<p>Many BIOS versions have serious bugs that may cause system instability, break suspend/resume, or prevent devices from operating properly due to IRQ routing problems. Upgrade your BIOS to the latest version available from the vendor before deciding it is a problem with <code>acpi</code>.</p>

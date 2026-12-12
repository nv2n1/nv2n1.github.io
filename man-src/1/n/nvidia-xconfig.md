---

title: "nvidia-xconfig(1)"
name: "nvidia-xconfig"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvidia-xconfig/"
description: "nvidia-xconfig – manipulate X configuration files for the NVIDIA driver"
---

<p> nvidia-xconfig &#8211; manipulate X configuration files for the NVIDIA driver </p>
<h2>SYNOPSIS</h2>
<p> <code>nvidia-xconfig</code> [ <i>options</i> ]</p>
<h2>DESCRIPTION</h2>
<p> <code>nvidia-xconfig</code> is a tool intended to provide basic control over configuration options available in the NVIDIA X driver. </p>
<p> <code>nvidia-xconfig</code> performs its operations in several steps:</p>
<dl>
<dt>1)</dt>
<dd> The system X configuration file is found and read into memory. If no configuration file can be found, <code>nvidia-xconfig</code> generates one from scratch using default settings; in this case, <code>nvidia-xconfig</code> will write the configuration to <i>/etc/X11/xorg.conf</i></dd>
<dt>2)</dt>
<dd> The configuration in memory is modified to support the NVIDIA driver. This consists of changing the display driver to &quot;nvidia&quot;, removing the commands to load the &quot;GLcore&quot; and &quot;dri&quot; modules, and adding the command to load the &quot;glx&quot; module.</dd>
<dt>3)</dt>
<dd> The configuration in memory is modified according to the options specified on the command line. Please see the NVIDIA README for a description of the NVIDIA X configuration file options. Note that <code>nvidia-xconfig </code> does not perform any validation of the X configuration file options requested on the command line; X configuration file option validation is left for the NVIDIA X driver.</dd>
<dt>4)</dt>
<dd> The configuration is written back to the file from which it was read. A backup of the original configuration is created with &quot;.backup&quot; appended. For example, if your X configuration is <i>/etc/X11/xorg.conf</i> then <code>nvidia-xconfig</code> will copy it to <i>/etc/X11/xorg.conf.backup</i> before writing the new configuration. The <code>--post-tree (-T)</code> option can be used to print the new configuration to standard out in tree form instead. This option is useful to see what <code>nvidia-xconfig</code> will do while leaving the original configuration intact.</dd></dl>
<p> The source code to <code>nvidia-xconfig</code> is released under the GPL and available here: </p>
<p> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp; &lt; <a rel="nofollow" href="https://download.nvidia.com/XFree86/nvidia-xconfig/">https://download.nvidia.com/XFree86/nvidia-xconfig/</a> &gt; </p>
<p> Patches are welcome.</p>
<h2>OPTIONS</h2>
<dl>
<dt><code>-c </code><i>XCONFIG</i><code>, --xconfig=</code><i>XCONFIG</i></dt>
<dd> Use <i>XCONFIG</i> as the input X config file; if this option is not specified, then the same search path used by the X server will be used to find the X configuration file.</dd>
<dt><code>-o </code><i>OUTPUT-XCONFIG</i><code>, --output-xconfig=</code><i>OUTPUT-XCONFIG</i></dt>
<dd> Use <i>OUTPUT-XCONFIG</i> as the output X configuration file; if this option is not specified, then the input X configuration filename will also be used as the output X configuration filename.</dd>
<dt><code>-s, --silent</code></dt>
<dd> Run silently; no messages will be printed to stdout, except for warning and error messages to stderr.</dd>
<dt><code>-t, --tree</code></dt>
<dd> Read the X configuration file, print to stdout the X configuration data in a tree format, and exit.</dd>
<dt><code>-v, --version</code></dt>
<dd> Print the nvidia-xconfig version and exit.</dd>
<dt><code>-h, --help</code></dt>
<dd> Print usage information for the common commandline options and exit.</dd>
<dt><code>-A, --advanced-help</code></dt>
<dd> Print usage information for the common commandline options as well as the advanced options, and then exit.</dd></dl>
<h2>ADVANCED OPTIONS</h2>
<dl>
<dt><code>--acpid-socket-path=</code><i>ACPID-SOCKET-PATH</i><code>, --no-acpid-socket-path</code></dt>
<dd> Set this option to specify an alternate path to the Linux ACPI daemon (acpid)&#8217;s socket, which the NVIDIA X driver will use to connect to acpid.</dd>
<dt><code>--add-argb-glx-visuals, --no-add-argb-glx-visuals</code></dt>
<dd> Enables or disables support for OpenGL rendering into 32-bit ARGB windows and pixmaps.</dd>
<dt><code>--allow-glx-with-composite, --no-allow-glx-with-composite</code></dt>
<dd> Enable or disable the &quot;AllowGLXWithComposite&quot; X configuration option.</dd>
<dt><code>--busid=</code><i>BUSID</i><code>, --no-busid</code></dt>
<dd> This option writes the specified BusID to the device section of the X configuration file. If there are multiple device sections, then it adds the BusID field to each of them. To add the BusID to only a specific device or screen section, use the &#8216;&#8211;device&#8217; or &#8216;&#8211;screen&#8217; options.</dd>
<dt><code>--preserve-busid, --no-preserve-busid</code></dt>
<dd> By default, nvidia-xconfig preserves the existing BusID in the X configuration file only if there are multiple X screens configured for the X server. Use &#8216;&#8211;preserve-busid&#8217; or &#8216;&#8211;no-preserve-busid&#8217; to force the BusID to be preserved or not preserved, overriding the default behavior.</dd>
<dt><code>--cool-bits=</code><i>COOL-BITS</i><code>, --no-cool-bits</code></dt>
<dd> Enable or disable the &quot;Coolbits&quot; X configuration option. Setting this option will enable support in the NV-CONTROL X extension for manipulating GPU clock and GPU fan control settings. Default value is 0. For fan control set it to 4. WARNING: this may cause system damage and void warranties.</dd>
<dt><code>--composite, --no-composite</code></dt>
<dd> Enable or disable the &quot;Composite&quot; X extension.</dd>
<dt><code>--connected-monitor=</code><i>CONNECTED-MONITOR</i><code>, --no-connected-monitor</code></dt>
<dd> Enable or disable the &quot;ConnectedMonitor&quot; X configuration option; setting this option forces the X driver to behave as if the specified display devices are connected to the GPU.</dd>
<dt><code>--connect-to-acpid, --no-connect-to-acpid</code></dt>
<dd> Enable or disable the &quot;ConnectToAcpid&quot; X configuration option. If this option is set, the NVIDIA X driver will attempt to connect to the Linux ACPI daemon (acpid). Set this option to off to prevent the X driver from attempting to connect to acpid.</dd>
<dt><code>--constant-dpi, --no-constant-dpi</code></dt>
<dd> Enable or disable the &quot;ConstantDPI&quot; X configuration option, which controls whether the NVIDIA X driver maintains a constant dots per inch (DPI) value by recomputing the reported size in millimeters of the X screen when XRandR changes the size in pixels of the X screen.</dd>
<dt><code>--custom-edid=</code><i>CUSTOM-EDID</i><code>, --no-custom-edid</code></dt>
<dd> Enable or disable the &quot;CustomEDID&quot; X configuration option; setting this option forces the X driver to use the EDID specified.This option is a semicolon-separated list of pairs of display device names and filename pairs; e.g &quot;CRT-0: mp\did.bin&quot;. Note that a display device name must always be specified even if only one EDID is specified.</dd>
<dt><code>--dac-8bit, --no-dac-8bit</code></dt>
<dd> Most Quadro parts by default use a 10 bit color look up table (LUT) by default; setting this option to TRUE forces these graphics chips to use an 8 bit (LUT).</dd>
<dt><code>-d </code><i>DEPTH</i><code>, --depth=</code><i>DEPTH</i></dt>
<dd> Set the default depth to <i>DEPTH</i> ; valid values for <i>DEPTH</i> are 8, 15, 16, 24, and 30.</dd>
<dt><code>--device=</code><i>DEVICE</i></dt>
<dd> The nvidia-xconfig utility operates on one or more devices in the X configuration file. If this option is specified, the device named <i>DEVICE</i> in the X configuration file will be used. If this option is not specified, all the devices within the X configuration file will be used.</dd>
<dt><code>--disable-glx-root-clipping, --no-disable-glx-root-clipping</code></dt>
<dd> Disable or enable clipping OpenGL rendering to the root window via the &quot;DisableGLXRootClipping&quot; X configuration option.</dd>
<dt><code>--damage-events, --no-damage-events</code></dt>
<dd> Use OS-level events to notify the X server when a direct-rendering client has performed rendering that needs to be composited to the screen. Improves performance when using GLX with the composite extension.</dd>
<dt><code>--preserve-driver-name</code></dt>
<dd> By default nvidia-xconfig changes the display driver to &quot;nvidia&quot; for all configured X screens; this option preserves the existing driver name of each X screen.</dd>
<dt><code>--egpu, --no-egpu</code></dt>
<dd> Enable or disable the &quot;AllowExternalGpus&quot; X configuration option.</dd>
<dt><code>-a, --enable-all-gpus</code></dt>
<dd> Delete all existing X screens in the current configuration, then configure an X screen on every GPU in your system.</dd>
<dt><code>--exact-mode-timings-dvi, --no-exact-mode-timings-dvi</code></dt>
<dd> Forces the initialization of the X server with the exact timings specified in the ModeLine.</dd>
<dt><code>-E </code><i>FILE</i><code>, --extract-edids-from-file=</code><i>FILE</i></dt>
<dd> Extract any raw EDID byte blocks contained in the specified X log file <i>LOG</i> ; raw EDID bytes are printed by the NVIDIA X driver to the X log as hexadecimal when verbose logging is enabled with the &quot;-logverbose 6&quot; X server commandline option. Any extracted EDIDs are then written as binary data to individual files. These files can later be used by the NVIDIA X driver through the &quot;CustomEDID&quot; X configuration option.</dd>
<dt><code>--extract-edids-output-file=</code><i>FILENAME</i></dt>
<dd> When the &#8216;&#8211;extract-edids-from-file&#8217; option is used, nvidia-xconfig writes any extracted EDID to a file, typically &quot;edid.bin&quot; in the current directory. Use this option to specify an alternate filename. Note that nvidia-xconfig, if necessary, will append a unique number to the EDID filename, to avoid overwriting existing files (e.g., &quot;edid.bin.1&quot; if &quot;edid.bin&quot; already exists).</dd>
<dt><code>--flatpanel-properties=</code><i>FLATPANEL-PROPERTIES</i><code>, --no-flatpanel-properties</code></dt>
<dd> Set the flat panel properties. The supported properties are &#8216;dithering&#8217; and &#8216;ditheringmode&#8217;. Please see the NVIDIA README &#8216;Appendix B. X Config Options&#8217; for more details on the possible values and syntax.</dd>
<dt><code>--flip, --no-flip</code></dt>
<dd> Enable or disable OpenGL flipping</dd>
<dt><code>--force-generate</code></dt>
<dd> Force generation of a new X config file, ignoring any existing system X config file. This is not typically recommended, as things like the mouse protocol, keyboard layout, font paths, etc, are setup by your Unix distribution. While nvidia-xconfig can attempt to infer these values, it is best to use your Unix distribution&#8217;s X config file for the basis of anything that nvidia-xconfig creates.</dd>
<dt><code>--force-stereo-flipping, --no-force-stereo-flipping</code></dt>
<dd> Normally, stereo flipping is only performed when a stereo drawable is visible. This option forces stereo flipping even when no stereo drawables are visible.</dd>
<dt><code>--handle-special-keys=</code><i>WHEN</i><code>, --no-handle-special-keys</code></dt>
<dd> Specify when the X server should use the builtin keyboard handler to process special key combinations (such as Ctrl+Alt+Backspace); see the X configuration man page for details. The value of <i>WHEN</i> can be &#8216;Always&#8217;, &#8216;Never&#8217;, or &#8216;WhenNeeded&#8217;.</dd>
<dt><code>--include-implicit-metamodes, --no-include-implicit-metamodes</code></dt>
<dd> Enable or disable the &quot;IncludeImplicitMetaModes&quot; X configuration option.</dd>
<dt><code>--keyboard=</code><i>KEYBOARD</i></dt>
<dd> When generating a new X configuration file (which happens when no system X configuration file can be found, or the &#8216;&#8211;force-generate&#8217; option is specified), use <i>KEYBOARD</i> as the keyboard type, rather than attempting to probe the system for the keyboard type. For a list of possible keyboard types, see the &#8216;&#8211;keyboard-list&#8217; option.</dd>
<dt><code>--keyboard-driver=</code><i>DRIVER</i></dt>
<dd> In most cases nvidia-xconfig can automatically determine the correct keyboard driver to use (either &#8216;kbd&#8217; or &#8216;keyboard&#8217;). Use this option to override what nvidia-xconfig detects. Typically, if you are using an X.Org X server, use &#8216;kdb&#8217;; if you are using an XFree86 X server, use &#8216;keyboard&#8217;.</dd>
<dt><code>--keyboard-list</code></dt>
<dd> Print to stdout the available keyboard types recognized by the &#8216;&#8211;keyboard&#8217; option, and then exit.</dd>
<dt><code>--layout=</code><i>LAYOUT</i></dt>
<dd> The nvidia-xconfig utility operates on a Server Layout within the X configuration file. If this option is specified, the layout named <i>LAYOUT</i> in the X configuration file will be used. If this option is not specified, the first Server Layout in the X configuration file is used.</dd>
<dt><code>--mode=</code><i>MODE</i></dt>
<dd> Add the specified mode to the mode list.</dd>
<dt><code>--mode-debug, --no-mode-debug</code></dt>
<dd> Enable or disable the &quot;ModeDebug&quot; X configuration option; when enabled, this option causes the X driver to print verbose details about mode validation to the X log file.</dd>
<dt><code>--mode-list=</code><i>MODELIST</i></dt>
<dd> Remove all existing modes from the X configuration&#8217;s modelist and add the one(s) specified in the <i>MODELIST</i> string.</dd>
<dt><code>--remove-mode=</code><i>MODE</i></dt>
<dd> Remove the specified mode from the mode list.</dd>
<dt><code>--metamodes=</code><i>METAMODES</i></dt>
<dd> Add the MetaMode X configuration option with the value <i>METAMODES</i> which will replace any existing MetaMode option already in the X configuration file.</dd>
<dt><code>--mouse=</code><i>MOUSE</i></dt>
<dd> When generating a new X configuration file (which happens when no system X configuration file can be found, or the &#8216;&#8211;force-generate&#8217; option is specified), use <i>MOUSE</i> as the mouse type, rather than attempting to probe the system for the mouse type. For a list of possible mouse types, see the &#8216;&#8211;mouse-list&#8217; option.</dd>
<dt><code>--mouse-list</code></dt>
<dd> Print to stdout the available mouse types recognized by the &#8216;&#8211;mouse&#8217; option, and then exit.</dd>
<dt><code>--multigpu=</code><i>MULTIGPU</i><code>, --no-multigpu</code></dt>
<dd> Enable or disable MultiGPU. Valid values for <i>MULTIGPU</i> are &#8216;Off&#8217; and &#8216;Mosaic&#8217;.</dd>
<dt><code>--multisample-compatibility, --no-multisample-compatibility</code></dt>
<dd> Enable or disable the use of separate front and back multisample buffers.</dd>
<dt><code>--nvidia-cfg-path=</code><i>PATH</i></dt>
<dd> The nvidia-cfg library is used to communicate with the NVIDIA kernel module to query basic properties of every GPU in the system. This library is typically only used by nvidia-xconfig when configuring multiple X screens. This option tells nvidia-xconfig where to look for this library (in case it cannot find it on its own). This option should normally not be needed.</dd>
<dt><code>--only-one-x-screen</code></dt>
<dd> Disable all but one X screen.</dd>
<dt><code>--overlay, --no-overlay</code></dt>
<dd> Enable or disable the &quot;Overlay&quot; X configuration option.</dd>
<dt><code>--cioverlay, --no-cioverlay</code></dt>
<dd> Enable or disable the color index overlay.</dd>
<dt><code>--overlay-default-visual, --no-overlay-default-visual</code></dt>
<dd> Enable or disable the &quot;OverlayDefaultVisual&quot; X configuration option.</dd>
<dt><code>--transparent-index=</code><i>INDEX</i><code>, --no-transparent-index</code></dt>
<dd> Pixel to use as transparent when using color index overlays. Valid values for <i>TRANSPARENT-INDEX</i> are 0-255.</dd>
<dt><code>-T, --post-tree</code></dt>
<dd> Like the &#8216;&#8211;tree&#8217; option, but goes through the full process of applying any user requested updates to the X configuration, before printing the final configuration to stdout in a tree format. Effectively, this option just causes the configuration to be printed to stdout as a tree instead of writing the results to file.</dd>
<dt><code>--power-connector-check, --no-power-connector-check</code></dt>
<dd> Disable or enable the &quot;NoPowerConnectorCheck&quot; X configuration option.</dd>
<dt><code>--probe-all-gpus, --no-probe-all-gpus</code></dt>
<dd> Disable or enable the &quot;ProbeAllGpus&quot; X configuration option.</dd>
<dt><code>--query-gpu-info</code></dt>
<dd> Print information about all recognized NVIDIA GPUs in the system.</dd>
<dt><code>--registry-dwords=</code><i>REGISTRY-DWORDS</i><code>, --no-registry-dwords</code></dt>
<dd> Enable or disable the &quot;RegistryDwords&quot; X configuration option.</dd>
<dt><code>--render-accel, --no-render-accel</code></dt>
<dd> Enable or disable the &quot;RenderAccel&quot; X configuration option.</dd>
<dt><code>--render-extension, --no-render-extension</code></dt>
<dd> Disable or enable the &quot;NoRenderExtension&quot; X configuration option.</dd>
<dt><code>--screen=</code><i>SCREEN</i></dt>
<dd> The nvidia-xconfig utility operates on one or more screens within a Server Layout in the X configuration file. If this option is specified, the screen named <i>SCREEN</i> in the X configuration file will be used. If this option is not specified, all screens within the selected Server Layout in the X configuration file will be used used.</dd>
<dt><code>--separate-x-screens, --no-separate-x-screens</code></dt>
<dd> A GPU that supports multiple simultaneous display devices can either drive these display devices in a single X screen, or as separate X screens. When the &#8216;&#8211;separate-x-screens&#8217; option is specified, each GPU on which an X screen is currently configured will be updated to have two or more (depending on the capabilities of that GPU) X screens configured. The &#8216;&#8211;no-separate-x-screens&#8217; option will remove any extra configured X screens on each GPU. Please see the NVIDIA README description of &quot;Separate X Screens on One GPU&quot; for further details.</dd>
<dt><code>--x-screens-per-gpu=</code><i>X-SCREENS-PER-GPU</i></dt>
<dd> A GPU that supports multiple simultaneous display devices can either drive these display devices in a single X screen, or as separate X screens. When the &#8216;&#8211;x-screens-per-gpu=&lt;quantity&gt;&#8217; option is specified, each GPU on which an X screen is currently configured will be updated to have &lt;quantity&gt; X screens. &lt;quantity&gt; has to be greater than 0. Setting &lt;quantity&gt; to 1 is equivalent to specifying the &#8216;&#8211;no-separate-x-screens&#8217; option. Please see the NVIDIA README description of &quot;Separate X Screens on One GPU&quot; for further details.</dd>
<dt><code>--sli=</code><i>SLI</i><code>, --no-sli</code></dt>
<dd> Enable or disable SLI. Valid values for <i>SLI</i> are &#8216;Off&#8217; and &#8216;Mosaic&#8217;.</dd>
<dt><code>--stereo=</code><i>STEREO</i><code>, --no-stereo</code></dt>
<dd> Enable or disable the stereo mode. Valid values for <i>STEREO</i> are: 0 (Disabled), 1 (DDC glasses), 2 (Blueline glasses), 3 (Onboard stereo), 4 (multi-display clone mode stereo), 5 (SeeReal digital flat panel), 6 (Sharp3D digital flat panel), 7 (Arisawa/Hyundai/Zalman/Pavione/Miracube), 8 (3D DLP), 9 (3D DLP INV), 10 (NVIDIA 3D VISION), 11 (NVIDIA 3D VISION PRO), 12 (HDMI 3D), 13 (Tridelity SL).</dd>
<dt><code>--thermal-configuration-check, --no-thermal-configuration-check</code></dt>
<dd> Disable or enable the &quot;ThermalConfigurationCheck&quot; X configuration option.</dd>
<dt><code>--tv-standard=</code><i>TV-STANDARD</i><code>, --no-tv-standard</code></dt>
<dd> Enable or disable the &quot;TVStandard&quot; X configuration option. Valid values for &quot;TVStandard&quot; are: &quot;PAL-B&quot;, &quot;PAL-D&quot;, &quot;PAL-G&quot;, &quot;PAL-H&quot;, &quot;PAL-I&quot;, &quot;PAL-K1&quot;, &quot;PAL-M&quot;, &quot;PAL-N&quot;, &quot;PAL-NC&quot;, &quot;NTSC-J&quot;, &quot;NTSC-M&quot;, &quot;HD480i&quot;, &quot;HD480p&quot;, &quot;HD720p&quot;, &quot;HD1080i&quot;, &quot;HD1080p&quot;, &quot;HD576i&quot;, &quot;HD576p&quot;.</dd>
<dt><code>--tv-out-format=</code><i>TV-OUT-FORMAT</i><code>, --no-tv-out-format</code></dt>
<dd> Enable or disable the &quot;TVOutFormat&quot; X configuration option. Valid values for &quot;TVOutFormat&quot; are: &quot;SVIDEO&quot; and &quot;COMPOSITE&quot;.</dd>
<dt><code>--metamode-orientation=</code><i>ORIENTATION</i><code>, --no-metamode-orientation</code></dt>
<dd> Specify the MetaModeOrientation. Valid values for <i>ORIENTATION</i> are: &quot;RightOf&quot; (the default), &quot;LeftOf&quot;, &quot;Above&quot;, &quot;Below&quot;, or &quot;Clone&quot;.</dd>
<dt><code>--nvidia-xinerama-info, --no-nvidia-xinerama-info</code></dt>
<dd> Enable or disable providing Xinerama information from the NVIDIA X driver.</dd>
<dt><code>--nvidia-xinerama-info-order=</code><i>NVIDIA-XINERAMA-INFO-ORDER</i><code>, --no-nvidia-xinerama-info-order</code></dt>
<dd> Enable or disable the &quot;nvidiaXineramaInfoOrder&quot; X configuration option. <i>NVIDIA-XINERAMA-INFO-ORDER</i> is a comma-separated list of display device names that describe the order in which nvidiaXineramaInfo should be reported. E.g., &quot;CRT, DFP, TV&quot;.</dd>
<dt><code>--ubb, --no-ubb</code></dt>
<dd> Enable or disable the &quot;UBB&quot; X configuration option.</dd>
<dt><code>--use-edid, --no-use-edid</code></dt>
<dd> Enable or disable use of the EDID (Extended Display Identification Data) from your display device(s). The EDID will be used for driver operations such as building lists of available modes, determining valid frequency ranges, and computing the DPI (Dots Per Inch). This option defaults to TRUE (the NVIDIA X driver will use the EDID, when available). It is NOT recommended that you use this option to globally disable use of the EDID; instead, use &#8216;&#8211;no-use-edid-freqs&#8217; or &#8216;&#8211;no-use-edid-dpi&#8217; to disable specific uses of the EDID.</dd>
<dt><code>--use-edid-dpi, --no-use-edid-dpi</code></dt>
<dd> Enable or disable use of the physical size information in the display device&#8217;s EDID, if any, to compute the DPI (Dots Per Inch) of the X screen. This option defaults to TRUE (the NVIDIA X driver uses the EDID&#8217;s physical size, when available, to compute the DPI).</dd>
<dt><code>--use-edid-freqs, --no-use-edid-freqs</code></dt>
<dd> Enable or disable use of the HorizSync and VertRefresh ranges given in a display device&#8217;s EDID, if any. EDID provided range information will override the HorizSync and VertRefresh ranges specified in the Monitor section. This option defaults to TRUE (the NVIDIA X driver will use frequency information from the EDID, when available).</dd>
<dt><code>--use-display-device=</code><i>DISPLAY-DEVICE</i><code>, --no-use-display-device</code></dt>
<dd> Force the X driver to use the display device specified.</dd>
<dt><code>--use-events, --no-use-events</code></dt>
<dd> Enable or disable &quot;UseEvents&quot; X configuration option. Setting this option will enable the X driver to use the system events in some cases when it is waiting for the hardware. With this option X driver sets an event handler and waits for the hardware through the poll() system call. This option defaults to FALSE.</dd>
<dt><code>--virtual=</code><i>WIDTHxHEIGHT</i><code>, --no-virtual</code></dt>
<dd> Specify the virtual screen resolution.</dd>
<dt><code>--x-prefix=</code><i>X-PREFIX</i></dt>
<dd> The X installation prefix; the default is /usr/X11R6/. Only under rare circumstances should this option be needed.</dd>
<dt><code>--xinerama, --no-xinerama</code></dt>
<dd> Enable or disable Xinerama.</dd>
<dt><code>--color-space=</code><i>COLORSPACE</i><code>, --no-color-space</code></dt>
<dd> Enable or disable the &quot;ColorSpace&quot; X configuration option. Valid values for &quot;COLORSPACE&quot; are: &quot;RGB&quot; and &quot;YCbCr444&quot;.</dd>
<dt><code>--color-range=</code><i>COLORRANGE</i><code>, --no-color-range</code></dt>
<dd> Sets the &quot;ColorRange&quot; X configuration option. Valid values for &quot;COLORRANGE&quot; are: &quot;Full&quot; and &quot;Limited&quot;.</dd>
<dt><code>--3dvision-usb-path=</code><i>3DVISION-USB-PATH</i></dt>
<dd> Set this option to specify the sysfs path of the connected USB dongle.</dd>
<dt><code>--3dvisionpro-config-file=</code><i>3DVISIONPRO-CONFIG-FILE</i></dt>
<dd> Set this option to specify the NVIDIA 3DVisionPro configuration file. Ensure X server has a read and write access permissions to this file. NVIDIA X driver stores the hub and the pairing configuration in this file to re-use across X restarts. If this option is not provided, 3D VisionPro configuration will not be stored.</dd>
<dt><code>--3dvision-display-type=</code><i>3DVISION-DISPLAY-TYPE</i><code>, --no-3dvision-display-type</code></dt>
<dd> When NVIDIA 3D Vision is enabled with a non 3D Vision ready display, use this option to specify the display type. Valid values are: 0 (Assume it is a CRT), 1 (Assume it is a DLP) and 2 (Assume it is a DLP TV and enable the checkerboard output).</dd>
<dt><code>--base-mosaic, --no-base-mosaic</code></dt>
<dd> Enable or disable the &quot;BaseMosaic&quot; X configuration option.</dd>
<dt><code>--restore-original-backup</code></dt>
<dd> Restore a backup of the X configuration that was made before any changes were made by nvidia-xconfig, if such a backup is available. This type of backup is made by nvidia-xconfig before it modifies an X configuration file that it has not previously touched; this is assumed to be an X configuration file that predates the involvement of the NVIDIA X driver. As an example, nvidia-xconfig will copy an X configuration file at /etc/X11/xorg.conf to /etc/X11/xorg.conf.nvidia-xconfig-original the first time it makes changes to that file.</dd>
<dt><code>--allow-empty-initial-configuration, --no-allow-empty-initial-configuration</code></dt>
<dd> Allow the X server to start even if no connected display devices could be detected.</dd>
<dt><code>--inband-stereo-signaling, --no-inband-stereo-signaling</code></dt>
<dd> Enable or disable the &quot;InbandStereoSignaling&quot; X configuration option.</dd>
<dt><code>--force-yuv-420, --no-force-yuv-420</code></dt>
<dd> Enable or disable the &quot;ForceYUV420&quot; X configuration option. If the current display and GPU both support uncompressed RGB 4:4:4 output and YUV 4:2:0 compressed output with the current mode, then RGB 4:4:4 output is selected by default. This option forces the use of YUV 4:2:0 output (where supported) instead.</dd>
<dt><code>--force-composition-pipeline=</code><i>FORCE-COMPOSITION-PIPELINE</i><code>, --no-force-composition-pipeline</code></dt>
<dd> Enable or disable the &quot;ForceCompositionPipeline&quot; X configuration option.</dd>
<dt><code>--force-full-composition-pipeline=</code><i>FORCE-FULL-COMPOSITION-PIPELINE</i><code>, --no-force-full-composition-pipeline</code></dt>
<dd> Enable or disable the &quot;ForceFullCompositionPipeline&quot; X configuration option.</dd>
<dt><code>--allow-hmd=</code><i>ALLOW-HMD</i><code>, --no-allow-hmd</code></dt>
<dd> Enable or disable the &quot;AllowHMD&quot; X configuration option.</dd>
<dt><code>--prime, --no-prime</code></dt>
<dd> Enable PRIME for the generated X config file. Cannot be run with &#8211;no-busid or &#8211;no-allow-empty-initial-configuration. On a system with more than 1 GPU, specify the GPU to use for PRIME with &#8211;busid or the first available will be chosen. Note that to enable PRIME it is necessary to run &quot;xrandr &#8211;setprovideroutputsource modesetting NVIDIA-0&quot; and &quot;xrandr &#8211;auto&quot; after completion.</dd></dl>
<h2>EXAMPLES</h2>
<dl>
<dt><code>nvidia-xconfig</code></dt>
<dd> Reads an existing X config file and adapts it to use the NVIDIA driver. If no X config file can be found, a new one is created at /etc/X11/xorg.conf with default settings.</dd>
<dt><code>nvidia-xconfig --post-tree --metamode-orientation=clone</code></dt>
<dd> Reads the existing X configuration file, adds the MetaModeOrientation option, and then prints the resulting config file to standard out in tree form. The configuration file is not modified.</dd>
<dt><code>nvidia-xconfig --enable-all-gpus</code></dt>
<dd> Examines the system and configures an X screen for each display device it finds.</dd>
<dt><code>nvidia-xconfig --mode=</code><i>1600&#215;1200</i></dt>
<dd> Adds a 1600&#215;1200 mode to an existing X configuration.</dd>
<dt><code>nvidia-xconfig --mode-list=</code><i>1600&#215;1200 1280&#215;1024</i></dt>
<dd> Removes any existing modes from the X configuration file, replacing them with &quot;1600&#215;1200&quot; and &quot;1280&#215;1024&quot;.</dd>
<dt><code>nvidia-xconfig --metamodes=</code><i>1024&#215;768 +0+0, 1024&#215;768 +1024+0</i></dt>
<dd> Adds the MetaMode &quot;1024&#215;768 +0+0, 1024&#215;768 +1024+0&quot; to the existing X configuration file, replacing any existing MetaModes X configuration option.</dd>
<dt><code>nvidia-xconfig --only-one-x-screen --sli=Auto</code></dt>
<dd> Configures the X server to have just one X screen that will use SLI when available.</dd></dl>
<h2>AUTHOR</h2>
<p> Aaron Plattner<br/>
 NVIDIA Corporation</p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-nvidia-settings/">nvidia-settings</a></code>(1), <i>/usr/share/doc/NVIDIA_GLX-1.0/README.txt</i></p>
<h2>COPYRIGHT</h2>
<p> Copyright &#169; 2005-2010 NVIDIA Corporation. </p>

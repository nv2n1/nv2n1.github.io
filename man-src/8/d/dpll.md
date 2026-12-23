---
title: "dpll(8)"
name: "dpll"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dpll/"
description: "dpll – Digital Phase Locked Loop (DPLL) subsystem management"
---

<p>dpll – Digital Phase Locked Loop (DPLL) subsystem management</p> <h2>SYNOPSIS</h2>
<p>dpll [ OPTIONS ] device { COMMAND | help }</p><p>dpll [ OPTIONS ] pin { COMMAND | help }</p><p>dpll [ OPTIONS ] monitor</p><p>OPTIONS := { -V | --Version | -j | --json | -p | --pretty | -t | --timestamp | --tshort }</p><h2>DESCRIPTION</h2>
<p>The <b>dpll</b> utility is used to configure and monitor Digital Phase Locked Loop (DPLL) devices and pins. DPLLs are used for clock synchronization in various hardware, particularly in telecommunications and networking equipment.</p>
<p>A DPLL device can lock to one or more input pins and provide synchronized output. Pins can be physical external signals (like GNSS 1PPS, SyncE), or internal oscillators.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-V</b>,<b> --Version</b></dt> 
<dd>Print the version of the <b>dpll</b> utility and exit.  </dd> 
<dt><b>-j</b>,<b> --json</b></dt> 
<dd>Output results in JavaScript Object Notation (JSON).  </dd> 
<dt><b>-p</b>,<b> --pretty</b></dt> 
<dd>When combined with -j, generates a pretty JSON output with indentation and newlines for better human readability.  </dd> 
<dt><b>-t</b>,<b> --timestamp</b></dt> 
<dd>When used with the <b>monitor</b> object, print a <b>Timestamp:</b> line before each received notification, in the same format used by <b>ip monitor</b>.  </dd> 
<dt><b>--tshort</b></dt> 
<dd>Like <b>-t</b>, but emits a more compact, ISO 8601 inline prefix “<b>[</b>YYYY-MM-DD<b>T</b>HH:MM:SS<b>.</b>uuuuuu<b>]</b>” in front of each notification instead of a separate <b>Timestamp:</b> line.  </dd>
</dl> <h2>DEVICE COMMANDS</h2> <h3>dpll device show [ id ID ] [ module-name NAME ] [ clock-id ID ] [ type TYPE ] [ mode MODE ] [ lock-status STATUS ]</h3>
<p>Display information about DPLL devices. If no arguments are specified, shows all devices in the system.</p>

<dl> 
<dt><b>id</b><i> ID</i></dt> 
<dd>Show only the device with the specified numeric identifier.  </dd> 
<dt><b>module-name</b><i> NAME</i></dt> 
<dd>Show only devices provided by the specified kernel module.  </dd> 
<dt><b>clock-id</b><i> ID</i></dt> 
<dd>Show only devices with the specified 64-bit clock identifier.  </dd> 
<dt><b>type</b><i> TYPE</i></dt> 
<dd>Show only devices of the specified type: <b>pps</b> or <b>eec</b>.  </dd> 
<dt><b>mode</b><i> MODE</i></dt> 
<dd>Show only devices in the specified operating mode: <b>manual</b> or <b>automatic</b>.  </dd> 
<dt><b>lock-status</b><i> STATUS</i></dt> 
<dd>Show only devices with the specified lock status: <b>unlocked</b>, <b>locked</b>, <b>locked-ho-acq</b>, <b>holdover</b>.  </dd>
</dl>
<p>Output includes:</p> <dl> 
<dt>•</dt> 
<dd>Device ID</dd> 
<dt>•</dt> 
<dd>Module name providing the device</dd> 
<dt>•</dt> 
<dd>Clock ID (unique identifier)</dd> 
<dt>•</dt> 
<dd>Operating mode (manual, automatic)</dd> 
<dt>•</dt> 
<dd>Lock status (unlocked, locked, locked-ho-acq, holdover)</dd> 
<dt>•</dt> 
<dd>Lock status error (if present)</dd> 
<dt>•</dt> 
<dd>Clock quality level (if supported)</dd> 
<dt>•</dt> 
<dd>Temperature (if supported)</dd> 
<dt>•</dt> 
<dd>Type (PPS or EEC)</dd> 
<dt>•</dt> 
<dd>Supported modes</dd> 
<dt>•</dt> 
<dd>Phase offset monitor status (enable/disable)</dd> 
<dt>•</dt> 
<dd>Phase offset averaging factor</dd> 
<dt>•</dt> 
<dd>Frequency monitor status (enable/disable)</dd>
</dl>  <h3>dpll device set id ID [ PARAMETER VALUE ] ...</h3>
<p>Configure DPLL device parameters.</p>

<dl> 
<dt><b>id</b><i> ID</i></dt> 
<dd>Specifies which device to configure (required).  </dd> 
<dt><b>mode</b><i> { automatic | manual }</i></dt> 
<dd>Set the operating mode of the DPLL device. In <b>automatic</b> mode, the DPLL autonomously selects the best available input source based on priority and quality. In <b>manual</b> mode, the input source must be explicitly configured and the DPLL will not automatically switch sources.  </dd> 
<dt><b>phase-offset-monitor</b><i> { enable | disable }</i></dt> 
<dd>Enable or disable phase offset monitoring between the device and its pins. When enabled, the kernel continuously measures and reports phase differences.  </dd> 
<dt><b>phase-offset-avg-factor</b><i> FACTOR</i></dt> 
<dd>Set the averaging factor (1-255) applied to phase offset calculations. Higher values provide smoother but slower-responding measurements.  </dd> 
<dt><b>frequency-monitor</b><i> { enable | disable }</i></dt> 
<dd>Enable or disable frequency monitoring on the device. When enabled, the kernel continuously measures and reports actual pin frequencies, which can be read via the <b>measured-frequency</b> field in pin show output.  </dd>
</dl> <h3>dpll device id-get [ module-name NAME ] [ clock-id ID ] [ type TYPE ]</h3>
<p>Retrieve the device ID based on identifying attributes. Useful for scripting when you need to find a device's numeric ID. At least one attribute should be specified to identify the device.</p>

<dl> 
<dt><b>module-name</b><i> NAME</i></dt> 
<dd>Kernel module name.  </dd> 
<dt><b>clock-id</b><i> ID</i></dt> 
<dd>64-bit clock identifier in decimal or hex (0x prefix).  </dd> 
<dt><b>type</b><i> TYPE</i></dt> 
<dd>Device type: <b>pps</b> or <b>eec</b>.  </dd>
</dl> <h2>PIN COMMANDS</h2> <h3>dpll pin show [ id ID ] [ parent-device DEVICE_ID ] [ parent-pin PIN_ID ] [ module-name NAME ] [ clock-id ID ] [ board-label LABEL ] [ panel-label LABEL ] [ package-label LABEL ] [ type TYPE ] [ direction DIR ] [ state STATE ] [ operstate OPERSTATE ]</h3>
<p>Display information about DPLL pins. If no arguments are specified, shows all pins in the system.</p>

<dl> 
<dt><b>id</b><i> ID</i></dt> 
<dd>Show only the pin with the specified numeric identifier.  </dd> 
<dt><b>parent-device</b><i> DEVICE_ID</i></dt> 
<dd>Show only pins that have the specified DPLL device as a parent.  </dd> 
<dt><b>parent-pin</b><i> PIN_ID</i></dt> 
<dd>Show only pins that have the specified pin as a parent (mux pins).  </dd> 
<dt><b>module-name</b><i> NAME</i></dt> 
<dd>Show only pins provided by the specified kernel module.  </dd> 
<dt><b>clock-id</b><i> ID</i></dt> 
<dd>Show only pins with the specified 64-bit clock identifier.  </dd> 
<dt><b>board-label</b><i> LABEL</i></dt> 
<dd>Show only pins with the specified board label.  </dd> 
<dt><b>panel-label</b><i> LABEL</i></dt> 
<dd>Show only pins with the specified panel label.  </dd> 
<dt><b>package-label</b><i> LABEL</i></dt> 
<dd>Show only pins with the specified package label.  </dd> 
<dt><b>type</b><i> TYPE</i></dt> 
<dd>Show only pins of the specified type: <b>mux</b>, <b>ext</b>, <b>synce-eth-port</b>, <b>int-oscillator</b>, <b>gnss</b>.  </dd> 
<dt><b>direction</b><i> DIR</i></dt> 
<dd>Show only pins that have a parent-device relationship with the specified direction: <b>input</b>, <b>output</b>. When combined with <b>parent-device</b>, only the specified parent-device relationship is checked.  </dd> 
<dt><b>state</b><i> STATE</i></dt> 
<dd>Show only pins that have a parent-device relationship with the specified state: <b>connected</b>, <b>disconnected</b>, <b>selectable</b>. When combined with <b>parent-device</b>, only the specified parent-device relationship is checked.  </dd> 
<dt><b>operstate</b><i> OPERSTATE</i></dt> 
<dd>Show only pins that have a parent-device relationship with the specified operational state: <b>active</b>, <b>standby</b>, <b>no-signal</b>, <b>qual-failed</b>. When combined with <b>parent-device</b>, only the specified parent-device relationship is checked.  </dd>
</dl>
<p>Output includes:</p> <dl> 
<dt>•</dt> 
<dd>Pin ID</dd> 
<dt>•</dt> 
<dd>Module name</dd> 
<dt>•</dt> 
<dd>Clock ID</dd> 
<dt>•</dt> 
<dd>Board label (hardware label from device tree or ACPI)</dd> 
<dt>•</dt> 
<dd>Panel label</dd> 
<dt>•</dt> 
<dd>Package label</dd> 
<dt>•</dt> 
<dd>Pin type (mux, ext, synce-eth-port, int-oscillator, gnss)</dd> 
<dt>•</dt> 
<dd>Configured frequency and supported frequency ranges</dd> 
<dt>•</dt> 
<dd>Measured frequency in Hz (when frequency monitoring is enabled)</dd> 
<dt>•</dt> 
<dd>Capabilities (state-can-change, priority-can-change, direction-can-change)</dd> 
<dt>•</dt> 
<dd>Phase adjustment range, granularity, and current value</dd> 
<dt>•</dt> 
<dd>Fractional frequency offset</dd> 
<dt>•</dt> 
<dd>Parent device relationships (direction, priority, state, phase offset)</dd> 
<dt>•</dt> 
<dd>Parent pin relationships</dd> 
<dt>•</dt> 
<dd>Reference sync information</dd> 
<dt>•</dt> 
<dd>Esync frequency and pulse support (if applicable)</dd>
</dl>  <h3>dpll pin set id ID [ PARAMETER VALUE ] ...</h3>
<p>Configure DPLL pin parameters. Multiple parameters can be specified in a single command.</p>

<dl> 
<dt><b>id</b><i> ID</i></dt> 
<dd>Specifies which pin to configure (required).  </dd> 
<dt><b>frequency</b><i> FREQ</i></dt> 
<dd>Set pin frequency in Hz. The pin must support the specified frequency (check frequency-supported ranges in pin show output).  </dd> 
<dt><b>phase-adjust</b><i> ADJUSTMENT</i></dt> 
<dd>Set phase adjustment in picoseconds. This value fine-tunes the phase of the output signal. Negative values shift the phase backwards, positive values shift it forwards. The value must be within the phase-adjust-min and phase-adjust-max range.  </dd> 
<dt><b>esync-frequency</b><i> FREQUENCY</i></dt> 
<dd>Set enhanced SyncE (Synchronous Ethernet) frequency in Hz for capable pins.  </dd> 
<dt><b>parent-device</b><i> DEVICE_ID </i><b>[ </b><i>direction DIR</i><b> ] [ </b><i>prio PRIO</i><b> ] [ </b><i>state STATE</i><b> ]</b></dt> 
<dd>Configure the relationship between this pin and a parent DPLL device.</dd>
</dl> <dl> 
<dt><b>direction</b><i> { input | output }</i></dt> 
<dd>Set the pin's direction relative to the parent device.</dd> 
<dt><b>prio</b><i> PRIORITY</i></dt> 
<dd>Set priority (0-255) for this pin on the parent device.</dd> 
<dt><b>state</b><i> { connected | disconnected | selectable }</i></dt> 
<dd>Set the pin's state on the parent device.</dd>
</dl> 
<dl> 
<dt><b>parent-pin</b><i> PIN_ID </i><b>[ </b><i>state STATE</i><b> ]</b></dt> 
<dd>Configure the relationship to a parent pin.  </dd> 
<dt><b>reference-sync</b><i> PIN_ID </i><b>[ </b><i>state STATE</i><b> ]</b></dt> 
<dd>Configure reference sync relationship with another pin.  </dd>
</dl> <h3>dpll pin id-get [ SELECTOR ] ...</h3>
<p>Retrieve a pin ID based on identifying attributes.</p>

<dl> 
<dt><b>module-name</b><i> NAME</i></dt> 
<dd>Filter by kernel module name.  </dd> 
<dt><b>clock-id</b><i> ID</i></dt> 
<dd>Filter by 64-bit clock identifier.  </dd> 
<dt><b>board-label</b><i> LABEL</i></dt> 
<dd>Filter by board label (hardware identifier).  </dd> 
<dt><b>panel-label</b><i> LABEL</i></dt> 
<dd>Filter by panel label.  </dd> 
<dt><b>package-label</b><i> LABEL</i></dt> 
<dd>Filter by package label.  </dd> 
<dt><b>type</b><i> TYPE</i></dt> 
<dd>Filter by pin type: <b>mux</b>, <b>ext</b>, <b>synce-eth-port</b>, <b>int-oscillator</b>, <b>gnss</b>.  </dd>
</dl> <h2>MONITOR COMMAND</h2> <h3>dpll monitor</h3>
<p>Monitor DPLL subsystem events in real-time. Displays notifications about:</p> <dl> 
<dt>•</dt> 
<dd>Device creation, deletion, and configuration changes</dd> 
<dt>•</dt> 
<dd>Pin creation, deletion, and configuration changes</dd> 
<dt>•</dt> 
<dd>Lock status changes</dd> 
<dt>•</dt> 
<dd>Phase offset updates</dd> 
<dt>•</dt> 
<dd>Frequency changes</dd>
</dl> 
<p>Events are prefixed with their type: [DEVICE_CREATE], [DEVICE_CHANGE], [DEVICE_DELETE], [PIN_CREATE], [PIN_CHANGE], [PIN_DELETE].</p>

<p>Press Ctrl+C to stop monitoring.</p>
 <h2>EXAMPLES</h2> <h3>Show all DPLL devices</h3>
<pre><b>dpll device show</b></pre>
 <h3>Show specific device in JSON format</h3>
<pre><b>dpll -j device show id 0</b></pre>
 <h3>Set device 0 to manual mode</h3>
<pre><b>dpll device set id 0 mode manual</b></pre>
 <h3>Enable phase offset monitoring on device 0</h3>
<pre><b>dpll device set id 0 phase-offset-monitor enable</b></pre>
 <h3>Enable frequency monitoring on device 0</h3>
<pre><b>dpll device set id 0 frequency-monitor enable</b></pre>
 <h3>Show all EEC devices</h3>
<pre><b>dpll device show type eec</b></pre>
 <h3>Show devices from specific module in JSON</h3>
<pre><b>dpll -jp device show module-name ice</b></pre>
 <h3>Show all pins</h3>
<pre><b>dpll pin show</b></pre>
 <h3>Show all GNSS pins</h3>
<pre><b>dpll pin show type gnss</b></pre>
 <h3>Show GNSS pins from specific module</h3>
<pre><b>dpll pin show type gnss module-name ice</b></pre>
 <h3>Show pin with pretty JSON output</h3>
<pre><b>dpll -jp pin show id 5</b></pre>
 <h3>Show connected input pins on device 0</h3>
<pre><b>dpll pin show parent-device 0 direction input state connected</b></pre>
 <h3>Set pin frequency to 10 MHz</h3>
<pre><b>dpll pin set id 0 frequency 10000000</b></pre>
 <h3>Configure pin relationship to parent device</h3>
<pre><b>dpll pin set id 1 parent-device 0 prio 10 direction input state connected</b></pre>
 <h3>Adjust phase by -1000 picoseconds</h3>
<pre><b>dpll pin set id 2 phase-adjust -1000</b></pre>
 <h3>Set multiple pin parameters at once</h3>
<pre><b>dpll pin set id 3 frequency 10000000 phase-adjust -1000</b></pre>
 <h3>Monitor DPLL events</h3>
<pre><b>dpll monitor</b></pre>
 <h3>Monitor events in JSON format</h3>
<pre><b>dpll -jp monitor</b></pre>
 <h3>Get device ID by module name</h3>
<pre><b>dpll device id-get module-name ice</b></pre>
 <h3>Get pin ID by board label</h3>
<pre><b>dpll pin id-get board-label GNSS-1PPS</b></pre>
 <h2>PHASE ADJUSTMENT</h2>
<p>Phase adjustment is specified in picoseconds (1e-12 seconds) and allows fine-tuning of signal phase. This is crucial for precise time synchronization applications like 5G networks and high-frequency trading.</p>

<p>Important considerations:</p> <dl> 
<dt>•</dt> 
<dd>Check phase-adjust-min and phase-adjust-max before setting values</dd> 
<dt>•</dt> 
<dd>Some hardware requires values to be multiples of phase-adjust-gran</dd> 
<dt>•</dt> 
<dd>Negative values shift phase backwards (earlier in time)</dd> 
<dt>•</dt> 
<dd>Positive values shift phase forwards (later in time)</dd> 
<dt>•</dt> 
<dd>The kernel validates all phase adjustment requests</dd>
</dl>  <h2>CAPABILITIES</h2>
<p>Pins may have various capabilities that determine which operations are allowed:</p>

<dl> 
<dt><b>state-can-change</b></dt> 
<dd>The pin's state (connected/disconnected/selectable) can be modified.  </dd> 
<dt><b>priority-can-change</b></dt> 
<dd>The pin's priority can be modified. This may apply to top-level priority or priority within parent-device relationships.  </dd> 
<dt><b>direction-can-change</b></dt> 
<dd>The pin's direction (input/output) can be modified.  </dd>
</dl>
<p>Use <b>dpll pin show</b> to check which capabilities a pin supports before attempting configuration changes.</p>
 <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Success</dd> 
<dt><b>1</b></dt> 
<dd>Failure  </dd>
</dl> <h2>NOTES</h2>
<dl> 
<dt>•</dt> 
<dd>The DPLL subsystem requires kernel support (CONFIG_DPLL=y or m)</dd> 
<dt>•</dt> 
<dd>Hardware support varies by device and driver</dd> 
<dt>•</dt> 
<dd>Some operations require specific hardware capabilities</dd> 
<dt>•</dt> 
<dd>Phase offset values are measured by hardware and cannot be set directly</dd> 
<dt>•</dt> 
<dd>Changes to device/pin configuration may affect system clock synchronization  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ip/">ip</a></b>(8), <b><a href="/docs/linux/man/8-devlink/">devlink</a></b>(8), <b><a href="/docs/linux/man/8-ethtool/">ethtool</a></b>(8)</p>

<p>Linux kernel documentation: <i>Documentation/driver-api/dpll.rst</i></p>

<p>Netlink specification: <i>Documentation/netlink/specs/dpll.yaml</i></p>
 <h2>AUTHOR</h2>
<p>dpll was written by Arkadiusz Kubalewski, Vadim Fedorenko, and others.</p>
<p>This manual page was written by Petr Oros.</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;netdev@vger.kernel.org&gt;</p>

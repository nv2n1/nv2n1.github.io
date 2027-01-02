---
title: "eg25-manager(5)"
name: "eg25-manager"
section: "5"
letter: "e"
url: "/docs/linux/man/5-eg25-manager/"
description: "eg25-manager configuration file format"
---

<p>eg25-manager configuration file format</p> <h2>SYNOPSIS</h2>
<p>eg25-manager uses toml formatted files for configuration.</p><p>Configurations are loaded from:</p><ul> <li><b>/etc/eg25-manager/&lt;compatible&gt;.toml</b>: User-provided overrides (optional)</li> <li><b>/usr/share/eg25-manager/&lt;compatible&gt;.toml</b>: Default configuration (required)</li>
</ul><h2>SECTION: manager</h2>
<p>General settings for eg25-manager.</p>
<p><b>poweron_delay</b> int (microseconds)</p>
<p>Delay between de-asserting RESET and starting the PWRKEY sequence.</p> <h2>SECTION: suspend</h2>
<p>Settings for how to handle suspend on the system where eg25-manager is running.</p>
<p><b>boot_timeout</b> int (seconds)</p>
<p>Prevent the system from suspending for boot_timeout seconds to allow the modem to fully boot.</p><p>Default: 120 if unset or zero.</p> <p><b>recovery_timeout</b> int (seconds)</p>
<p>Amount of time to wait for the modem to reappear after suspend. If the timeout is reached the modem's USB connection will be reset.</p><p>Default: 9 if unset or zero.</p> <h2>SECTION: at</h2>
<p>AT commands to send when different events happen, and where to send them to.</p>
<p>Each command has 4 possible elements:</p> <ul> <li><b>cmd</b>: the AT command itself, which will be translated to &quot;AT+`cmd`&quot;</li> <li><b>subcmd</b>: the subcommand in case a single AT command can be used to change multiple parameters, such as QCFG</li> <li><b>value</b>: the command's argument(s), usually used to set the value of a specific parameter</li> <li><b>expect</b>: the expected return value; the command is first executed without any value in order to query the current state. This state is then compared to the <b>expect</b> string; if they don't match, the command is then executed with value <b>expect</b> in order to set the parameter to the expected value</li>
</ul><p>A command can have <b>expect</b> OR <b>value</b> configured, but it shouldn't have both</p><p><b>NOTE:</b> If a command sequence is configured in an override file, the default commands won't be loaded from the system configuration. The default commands should be copied into the override file when changing them.</p>
<p><b>uart</b> string</p>
<p>The serial port to use for sending AT commands to the modem.</p>
<p><b>configure</b> List of commands</p>
<p>AT commands to send to the modem when it is first started.</p>
<p><b>suspend</b> List of commands</p>
<p>AT commands to send to the modem before the system suspends.</p>
<p><b>resume</b> List of commands</p>
<p>AT commands to send to the modem after the system resumes from suspend.</p>
<p><b>reset</b> List of commands</p>
<p>AT commands to send to the modem if resetting the usb port fails.</p> <h2>SECTION: gnss</h2>
<p>Settings for uploading AGPS assistance data to the modem.</p>
<p><b>enabled</b> boolean</p>
<p>Enable or disable uploading AGPS data to the modem</p>
<p><b>url</b> string</p>
<p>The directory on the server that contains the assistance files</p><p>Example: https://xtrapath4.izatcloud.net</p> <p><b>file</b> string</p>
<p>The name of the assistance file on the server.</p><p>Example: xtra2.bin</p> <h2>SECTION: gpio</h2>
<p>The <b>gpio</b> section defines the GPIO pins to use for different modem functions. These settings should only be changed when porting eg25-manager to a new device; for this reason they aren't documented here.</p> <h2>EXAMPLES</h2>
<p>Print the firmware version every time the phone wakes from suspend:</p> <pre>[at]
resume = [
    { cmd = &quot;QGMR&quot; },
]</pre> <p>Disable uploading AGPS data to the modem:</p> <pre>[gnss]
enabled = false</pre> <h2>SEE AlSO</h2>
<p><b>eg25-manager</b>(8)</p>

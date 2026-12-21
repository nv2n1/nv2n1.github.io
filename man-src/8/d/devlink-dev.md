---
title: "devlink-dev(8)"
name: "devlink-dev"
section: "8"
letter: "d"
url: "/docs/linux/man/8-devlink-dev/"
description: "devlink-dev – devlink device configuration"
---

<p>devlink-dev – devlink device configuration</p> <h2>SYNOPSIS</h2>
<p>devlink [ OPTIONS ] dev { COMMAND | help }</p><p>OPTIONS := { -V[ersion] | -n[no-nice-names] }</p><p>devlink dev show [ DEV ]</p><p>devlink dev help</p><p>devlink dev eswitch set DEV [ mode { legacy | switchdev } ] [ inline-mode { none | link | network | transport } ] [ encap-mode { none | basic } ]</p><p>devlink dev eswitch show DEV</p><p>devlink dev param set DEV name PARAMETER [ value VALUE | default ] cmode { runtime | driverinit | permanent }</p><p>devlink dev param show [ DEV name PARAMETER ]</p><p>devlink dev reload DEV [ netns { PID | NAME | ID } ] [ action { driver_reinit | fw_activate } ] [ limit no_reset ]</p><p>devlink dev info [ DEV ]</p><p>devlink dev flash DEV file PATH [ target ID ]</p><p>devlink dev selftests show [ DEV ]</p><p>devlink dev selftests run DEV [ id ID... ]</p><h2>DESCRIPTION</h2> <h3>devlink dev show - display devlink device attributes</h3>
<p><i>DEV</i> - specifies the devlink device to show. If this argument is omitted all devices are listed.</p>
<p> <br/> Format is: <br/> BUS_NAME/BUS_ADDRESS</p>
 <h3>devlink dev eswitch show - display devlink device eswitch attributes</h3> <h3>devlink dev eswitch set - sets devlink device eswitch attributes</h3>
<dl> 
<dt><b>mode</b> { <b>legacy</b> | <b>switchdev</b> } </dt> 
<dd>Set eswitch mode <p><i>legacy</i> - Legacy SRIOV</p> <p><i>switchdev</i> - SRIOV switchdev offloads</p>  </dd> 
<dt><b>inline-mode</b> { <b>none</b> | <b>link</b> | <b>network</b> | <b>transport</b> } </dt> 
<dd>Some hardware devices need the VF driver to put part of the packet headers on the TX descriptor so the e-switch can do proper matching and steering. <p><i>none</i> - None</p> <p><i>link</i> - L2 mode</p> <p><i>network</i> - L3 mode</p> <p><i>transport</i> - L4 mode</p>  </dd> 
<dt><b>encap-mode</b> { <b>none</b> | <b>basic</b> } </dt> 
<dd>Set eswitch encapsulation support <p><i>none</i> - Disable encapsulation support</p> <p><i>basic</i> - Enable encapsulation support</p>  </dd>
</dl> <h3>devlink dev param set - set new value to devlink device configuration parameter</h3>
<dl> 
<dt><b>name</b><i> PARAMETER</i></dt> 
<dd>Specify parameter name to set.  </dd> 
<dt><b>value</b><i> VALUE</i></dt> 
<dd>New value to set. Mutually exclusive with <b>default</b>.  </dd> 
<dt><b>default</b></dt> 
<dd>Restore parameter to its default value. Mutually exclusive with <b>value</b>.  </dd> 
<dt><b>cmode</b> { <b>runtime</b> | <b>driverinit</b> | <b>permanent</b> } </dt> 
<dd>Configuration mode in which the new value is set. <p><i>runtime</i> - Set new value while driver is running. This configuration mode doesn't require any reset to apply the new value.</p> <p><i>driverinit</i> - Set new value which will be applied during driver initialization. This configuration mode requires restarting the driver by devlink reload command to apply the new value.</p> <p><i>permanent</i> - New value is written to device's non-volatile memory. This configuration mode requires hard reset to apply the new value.</p>  </dd>
</dl> <h3>devlink dev param show - display devlink device supported configuration parameters attributes</h3>
<dl> 
<dt><b>name</b></dt> 
<dd><i>PARAMETER</i> Specify parameter name to show. If this argument is omitted all parameters supported by devlink devices are listed. When the kernel provides a default value for a parameter, it will be automatically displayed in the output alongside the current value.  </dd>
</dl> <h3>devlink dev reload - perform hot reload of the driver.</h3>
<p><i>DEV</i> - Specifies the devlink device to reload.</p>
<p><b>netns</b> {<i> PID </i>|<i> NAME </i>|<i> ID </i>} - Specifies the network namespace to reload into, either by pid, name or id.</p>
<p><b>action</b> { <b>driver_reinit</b> | <b>fw_activate</b> } - Specifies the reload action required. If this argument is omitted <i>driver_reinit</i> action will be used. Note that even though user asks for a specific action, the driver implementation might require to perform another action alongside with it. For example, some drivers do not support driver reinitialization being performed without fw activation. Therefore, the devlink reload command returns the list of actions which were actually performed.</p>
<p><i>driver_reinit</i> - Driver entities re-initialization, applying devlink-param and devlink-resource values.</p>
<p><i>fw_activate</i> - Activates new firmware if such image is stored and pending activation. If no limitation specified this action may involve firmware reset. If no new image pending this action will reload current firmware image.</p>
<p><b>limit no_reset</b> - Specifies limitation on reload action. If this argument is omitted limit is unspecified and the reload action is not limited. In such case driver implementation may include reset or downtime as needed to perform the actions.</p>
<p><i>no_reset</i> - No reset allowed, no down time allowed, no link flap and no configuration is lost.</p>
 <h3>devlink dev info - display device information.</h3>
<p>Display device information provided by the driver. This command can be used to query versions of the hardware components or device components which can't be updated ( <i>fixed</i> ) as well as device firmware which can be updated. For firmware components <i>running</i> displays the versions of firmware currently loaded into the device, while <i>stored</i> reports the versions in device's flash. <i>Running</i> and <i>stored</i> versions may differ after flash has been updated, but before reboot.</p>

<p><i>DEV</i> - specifies the devlink device to show. If this argument is omitted all devices are listed.</p>
 <h3>devlink dev flash - write device's non-volatile memory.</h3>
<p><i>DEV</i> - specifies the devlink device to write to.</p>
<p><b>file</b> <i>PATH</i> - Path to the file which will be written into device's flash. The path needs to be relative to one of the directories searched by the kernel firmware loader, such as /lib/firmware.</p>
<p><b>component</b> <i>NAME</i> - If device stores multiple firmware images in non-volatile memory, this parameter may be used to indicate which firmware image should be written. The value of <i>NAME</i> should match the component names from <b>devlink dev info</b> and may be driver-dependent.</p>
 <h3>devlink dev selftests show - shows supported selftests on devlink device.</h3>
<p><i>DEV</i> - specifies the devlink device. If this argument is omitted all selftests for devlink devices are listed.</p>
 <h3>devlink dev selftests run - runs selftests on devlink device.</h3>
<p><i>DEV</i> - specifies the devlink device to execute selftests.</p>
<p><b>id</b> <i>ID...</i> - The value of <i>ID(s)</i> should match the selftests shown in <b>devlink dev selftests show</b> to execute selftests on the devlink device. If this argument is omitted all selftests supported by devlink devices are executed.</p>
 <h2>EXAMPLES</h2>
<p>devlink dev show</p>
<p>Shows the state of all devlink devices on the system.</p>
<p>devlink dev show pci/0000:01:00.0</p>
<p>Shows the state of specified devlink device.</p>
<p>devlink dev eswitch show pci/0000:01:00.0</p>
<p>Shows the eswitch mode of specified devlink device.</p>
<p>devlink dev eswitch set pci/0000:01:00.0 mode switchdev</p>
<p>Sets the eswitch mode of specified devlink device to switchdev.</p>
<p>devlink dev param show pci/0000:01:00.0 name max_macs</p>
<p>Shows the parameter max_macs attributes. If a default value exists, it will be displayed alongside the current value.</p>
<p>devlink dev param set pci/0000:01:00.0 name internal_error_reset value true cmode runtime</p>
<p>Sets the parameter internal_error_reset of specified devlink device to true.</p>
<p>devlink dev param set pci/0000:01:00.0 name internal_error_reset default cmode runtime</p>
<p>Restores the parameter internal_error_reset of specified devlink device to its default value.</p>
<p>devlink dev reload pci/0000:01:00.0</p>
<p>Performs hot reload of specified devlink device.</p>
<p>devlink dev flash pci/0000:01:00.0 file firmware.bin</p>
<p>Flashes the specified devlink device with provided firmware file name. If the driver supports it, user gets updates about the flash status. For example:
<br/>
Preparing to flash
<br/>
Flashing 100%
<br/>
Flashing done</p>
<p>devlink dev selftests show pci/0000:01:00.0</p>
<p>Shows the supported selftests by the devlink device.</p>
<p>devlink dev selftests run pci/0000:01:00.0 id flash</p>
<p>Perform a flash test on the devlink device.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-devlink/">devlink</a></b>(8), <b><a href="/docs/linux/man/8-devlink-port/">devlink-port</a></b>(8), <b><a href="/docs/linux/man/8-devlink-sb/">devlink-sb</a></b>(8), <b><a href="/docs/linux/man/8-devlink-monitor/">devlink-monitor</a></b>(8),</p>
 <h2>AUTHOR</h2>
<p>Jiri Pirko &lt;jiri@mellanox.com&gt;</p>

---
title: "ModuleSiteStatus.conf(5)"
name: "modulesitestatus-conf"
section: "5"
letter: "m"
url: "/docs/linux/man/5-modulesitestatus-conf/"
description: "ModuleSiteStatus.conf – Configuration file for the SvxLink server Site status module"
---

<p>ModuleSiteStatus.conf – Configuration file for the SvxLink server Site status module</p> <h2>DESCRIPTION</h2>
<p><b>svxlink</b> is a general purpose voice service system for ham radio use. This man-page describe the SvxLink server configuration for the SiteStatus module.</p>
<p>The SiteStatus module is used to monitor auxiliary sensors that are triggered by either a GPIO event (digital type sensors) or crossing a threshold outside the hysteresis (analog type sensors)</p> <h2>CONFIGURATION VARIABLES</h2>
<p>There are a couple of configuration variables that are common to all modules. The documentation for these can be found in the <b>svxlink.conf</b>(5) manual page.</p>
<p>Here is the description of all module specific configuration variables that the SvxLink SiteStatus module understands.</p> <h3>ModuleSiteStatus</h3>
<dl> 
<dt><b>DIGITAL_GPIO_PATH</b></dt> 
<dd>The absolute path to the digital gpio pins stopping before the actual pin number. Typically &quot;/sys/class/gpio/gpio&quot; for a raspberry pi, but may vary.</dd> 
<dt><b>DIGITAL_SENSORS_COUNT</b></dt> 
<dd>The DIGITAL_SENSORS_COUNT tells the module how many digital type sensors are connected to the system that are to be monitored.</dd> 
<dt><b>DIGITAL_#</b></dt> 
<dd>The sensor number (increments from 0 by 1), value corresponds to the digital gpio pin number. Example &quot;DIGITAL_0=496&quot;. corresponds to sensor 0, which uses GPIO496 as the input pin to monitor.</dd> 
<dt><b>DIGITAL_TYPE_#</b></dt> 
<dd>The DIGITAL_TYPE_# number (increments from 0 by 1), value corresponds to the type of sensor being monitored. Currently defined valid entries are: # DOOR_ACTIVE_HIGH - Announces a door is open (open = true, closed = false) # DOOR_ACTIVE_LOW - Announces a door is open (open = false, closed = true) # FUEL_ACTIVE_HIGH - Announces a low fuel sensor is activated (active signal = true) # FUEL_ACTIVE_LOW - Announces a low fuel sensor is activated (active signal = false) # WATER - Not implemented yet # FIRE - Not implemented yet # SOLAR_ACTIVE_HIGH - Announces a Solar Charger state (active signal = true) # SOLAR_ACTIVE_LOW - Announces a Solar Charger state (active signal = false) # BATTERY - not implemented yet as an example: DIGITAL_TYPE_0=DOOR_ACTIVE_HIGH means the sensor that is attached to the pin defined by DIGITAL_0 is a door sensor that when the value toggle from logic low to logic high indicates the door has been opened.</dd> 
<dt><b>ANALOG_SENSORS_COUNT</b></dt> 
<dd>The ANALOG_SENSORS_COUNT tells the module how many analog type sensors are connected to the system that are to be monitored.</dd> 
<dt><b>ANALOG_GPIO_PATH</b></dt> 
<dd>The absolute path to the analog sensor pins stopping before the actual pin number. The functional tcl file may need manipulated if the following structure does not reflect the final location of the raw data values in the system. /sys/bus/iio/devices/iio:device0/in_voltage&lt;number 0-N&gt;_raw</dd> 
<dt><b>ANALOG_#</b></dt> 
<dd>The sensor number (increments from 0 by 1), value corresponds to the analog channel number. Example &quot;ANALOG_0=0&quot;. corresponds to sensor channel 0</dd> 
<dt><b>ANALOG_TYPE_#</b></dt> 
<dd>The ANALOG_TYPE_# number (increments from 0 by 1), value corresponds to the type of sensor being monitored. Currently defined valid entries are: TEMPERATURE - Placeholder only, user to configure based on scaling factors BATTERY_VOLTAGE - Placeholder only, user to configure based on scaling factors as an example: # ANALOG_TYPE_0=TEMPERATURE</dd> 
<dt><b>ANALOG_HYSTERISIS_#</b></dt> 
<dd>The amount of signal &quot;noise&quot; that should be tolerated before an alarm is triggered. For example, during development, an open analog pin had noise of +/- 35 counts from the mean value. Setting the ANALOG_HYSTERISIS_#=40 would suppress the alarms from being triggered every second for in-range/out-of-range.... It is best to understand the expected behavior of the circuit in the environment before locking down this value or the hysteresis may be too low or to high causing false alarms or missed alarms.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/svxlink/svxlink.conf</i> (or deprecated <i>/etc/svxlink.conf</i>)</dt> 
<dd>The system wide configuration file.</dd> 
<dt><i>~/.svxlink/svxlink.conf</i></dt> 
<dd>Per user configuration file.</dd> 
<dt><i>/etc/svxlink/svxlink.d/ModuleSiteStatus.conf</i></dt> 
<dd>Global modularized configuration file. Depends on the CFG_DIR configuration variable setting.</dd> 
<dt><i>~/.svxlink/svxlink.d/ModuleSiteStatus.conf</i></dt> 
<dd>Per user modularized configuration file. Depends on the CFG_DIR configuration variable setting.</dd>
</dl> <h2>AUTHOR</h2>
<p>Dan Loranger (KG7PAR) &lt;support at ICS-CTRL dot com&gt;</p> <h2>SEE ALSO</h2>
<p><b>svxlink.conf</b>(5)</p>

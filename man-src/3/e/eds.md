---
title: "EDS(3)"
name: "eds"
section: "3"
letter: "e"
url: "/docs/linux/man/3-eds/"
description: "EDS – Embedded Data Systems Sensors"
---

<p>EDS – Embedded Data Systems Sensors</p>
<dl> 
<dt><b>EDS0064</b></dt> 
<dd>- Temperature</dd> 
<dt><b>EDS0065</b></dt> 
<dd>- Temperature and Humidity</dd> 
<dt><b>EDS0066</b></dt> 
<dd>- Temperature and Barometric Pressure</dd> 
<dt><b>EDS0067</b></dt> 
<dd>- Temperature and Light</dd> 
<dt><b>EDS0068</b></dt> 
<dd>- Temperature, Barometric Pressure and Light</dd> 
<dt><b>EDS0070</b></dt> 
<dd>- Vibration</dd> 
<dt><b>EDS0071</b></dt> 
<dd>- RTD 4-wire temperature</dd> 
<dt><b>EDS0072</b></dt> 
<dd>- RTD 3-wire temperature</dd> 
<dt><b>EDS0080</b></dt> 
<dd>- 8 Channel Analog Current Input</dd> 
<dt><b>EDS0082</b></dt> 
<dd>- 8 Channel Analog Voltage Input</dd> 
<dt><b>EDS0083</b></dt> 
<dd>- 4 Channel Analog Current Input</dd> 
<dt><b>EDS0085</b></dt> 
<dd>- 4 Channel Analog Voltage Input</dd> 
<dt><b>EDS0090</b></dt> 
<dd>- 8 Discrete I/O</dd>
</dl> <h2>SYNOPSIS</h2>
<p>Embedded Data Systems microprocessor-based sensors</p><h3>Sub-type ( all )</h3><p>7E [.]XXXXXXXXXXXX[XX][/[ device_id | device_type | tag ]]</p><h3>Memory ( all )</h3><p>7E [.]XXXXXXXXXXXX[XX][/[ memory | pages/page.[0-2|ALL] ]]</p><h3>Standard ( all )</h3><p>7E [.]XXXXXXXXXXXX[XX][/[ address | crc8 | id | locator | r_address | r_id | r_locator | type ]]</p><h3>Temperature ( EDS0064/5/6/7/8 )</h3><p>7E.XXXXXXXXXXXX/EDS006X [/[ temperature | counters/seconds | alarm/temp_[hi|low] | alarm/clear | set_alarm/temp_[hi|low] | threshold/temp_[hi|low] ]]</p><h3>Humidity ( EDS0065/8 )</h3><p>7E.XXXXXXXXXXXX/EDS006X [/[ humidity | humidex | dew_point | heat_index | alarm/humidity_[hi|low] | alarm/humidex_[hi|low] | alarm/dew_point_[hi|low] | alarm/heat_index_[hi|low] | alarm/clear | set_alarm/humidity_[hi|low] | set_alarm/humidex_[hi|low] | set_alarm/dew_point_[hi|low] | set_alarm/heat_index_[hi|low] | threshold/humidity_[hi|low] | threshold/humidex_[hi|low] | threshold/dew_point_[hi|low] | threshold/heat_index_[hi|low] ]]</p><h3>Barometric Pressure ( EDS0066/8 )</h3><p>7E.XXXXXXXXXXXX/EDS006X [/[ pressure | inHg | alarm/pressure_[hi|low] | alarm/inHg_[hi|low] | alarm/clear | set_alarm/pressure_[hi|low] | set_alarm/inHg_[hi|low] | threshold/pressure_[hi|low] | threshold/inHg_[hi|low] ]]</p><h3>Light ( EDS0067/8 )</h3><p>7E.XXXXXXXXXXXX/EDS006X [/[ light | alarm/light_[hi|low] | alarm/clear | set_alarm/light_[hi|low] | threshold/light_[hi|low] ]]</p><h3>Vibration ( EDS0070 )</h3><p>7E.XXXXXXXXXXXX/EDS0070 [/[ vib_level | vib_peak | vib_min | vib_max | counter/seconds | alarm/vib_[hi|low] | alarm/clear | set_alarm/vib_[hi|low] | threshold/vib_[hi|low] ]]</p><h3>RTD Temperature ( EDS0071/2 )</h3><p>7E.XXXXXXXXXXXX/EDS007X [/[ temperature | resistance | raw | delay | user_byte | calibration/[key|constant] | counter/[seconds|samples] | alarm/temp_[hi|low] | alarm/RTD_[hi_low] | alarm/clear | set_alarm/temp_[hi|low] | set_alarm/RTD_[hi_low] | threshold/temp_[hi|low] | threshold/RTD_[hi_low] ]]</p><h3>Analog Current ( EDS0080 [0-7] EDS0083 [0-3] )</h3><p>7E.XXXXXXXXXXXX/EDS0080 [/[ current.[0-7|ALL] | max_current.[0-7|ALL] | min_current.[0-7|ALL] | threshold/current_hi.[0-7|ALL] | threshold/current_low.[0-7|ALL] | alarm/current_hi.[0-7|ALL|BYTE] | alarm/current_low.[0-7|ALL|BYTE] | set_alarm/current_hi.[0-7|ALL|BYTE] | set_alarm/current_low.[0-7|ALL|BYTE] | counter/seconds | memory | pages/page.[0-4|ALL]</p><h3>Analog Voltage ( EDS0082 [0-7] EDS0085 [0-3] )</h3><p>7E.XXXXXXXXXXXX/EDS0082 [/[ volts.[0-7|ALL] | max_volts.[0-7|ALL] | min_volts.[0-7|ALL] | threshold/volts_hi.[0-7|ALL] | threshold/volts_low.[0-7|ALL] | alarm/volts_hi.[0-7|ALL|BYTE] | alarm/volts_low.[0-7|ALL|BYTE] | set_alarm/volts_hi.[0-7|ALL|BYTE] | set_alarm/volts_low.[0-7|ALL|BYTE] | counter/seconds | memory | pages/page.[0-4|ALL]</p><h3>I/O ( EDS0090 )</h3><p>7E.XXXXXXXXXXXX/EDS009X [/[ input.[0-7|ALL] | counter/[seconds | pulses.[0-7|ALL]|reset.[0-7|ALL|BYTE]] | output/[set.[0-7|ALL|BYTE]|off.[0-7|ALL|BYTE]|reset.[0-7|ALL|BYTE]] | latch/[state.[0-7|ALL|BYTE]|reset.[0-7|ALL|BYTE]] | alarm/[hi.[0-7|ALL]|low.[0-7|ALL]|clear] | set_alarm/[hi.[0-7|ALL]|low.[0-7|ALL]]</p><h3>LED ( all )</h3><p>7E.XXXXXXXXXXXX/EDS00XX/LED/[state|control]</p><h3>relay ( all )</h3><p>7E.XXXXXXXXXXXX/EDS00XX/relay/[state|control]</p><h2>FAMILY CODE</h2>
<dl> 
<dt><i>7E</i></dt> 

</dl> <h2>TEMPERATURE</h2> <h3>EDS006X/temperature</h3>
<p><i>read-only, floating-point</i> <br/> Temperature for the EDS006X series of chips. In the -55C to 125C range, with 0.0636C precision. The temperature is read every second, continually. Data is presented in the specified temperature scale, Celsius by default.</p> <h3>EDS007X/temperature</h3>
<p><i>read-only, floating-point</i> <br/> Temperature for the EDS007X series of chips. Read using a wide-range precise RTD sensor. Typical range is -60C to 260C with 0.15C accuracy, although a range of -200C to 850C is possible. The temperature is read every second unless a longer <i>EDS007X/delay</i> is given. Data is presented in the specified temperature scale, Celsius by default.</p> <h3>EDS007X/resistance</h3>
<p><i>read-only, floating-point</i> <br/> Actual measured resistance (Ohms) of the RTD element. Useful if the RTD element doesn't conform to the typical European IEC 60751 standard.</p> <h2>HUMIDITY</h2> <h3>EDS006X/humidity</h3>
<p><i>read-only, floating-point</i> <br/> Relative humidity in the 0-100 range (percent). Read every 0.2 seconds.</p> <h3>EDS006X/dew_point</h3>
<p><i>read-only, floating-point</i> <br/> Dew point computed from <i>EDS006X/temperature</i> and <i>EDS006X/humidity</i> computered every 0.2 seconds. Data is a calculated temperature and is reported in the specified temperature scale. Default Celsius.</p> <h3>EDS006X/heat_index</h3>
<p><i>read-only, floating-point</i> <br/> Heat index computed from <i>EDS006X/temperature</i> and <i>EDS006X/humidity</i> computered every 0.2 seconds. Data is a calculated temperature and is reported in the specified temperature scale. Default Celsius.</p> <h3>EDS006X/humidex</h3>
<p><i>read-only, floating-point</i> <br/> Humidex (popular in Canada) computed from <i>EDS006X/temperature</i> and <i>EDS006X/humidity</i> computed every 0.2 seconds. Data is a percent and reported in the 0-100 range.</p> <h2>LIGHT</h2> <h3>EDS006X/light</h3>
<p><i>read-only, unsigned integer</i> <br/> Ambient light in Lux. Measured every 0.2 seconds.</p> <h2>PRESSURE</h2> <h3>EDS006X/pressure</h3>
<p><i>read-only, floating-point</i> <br/> Ambient pressure, measured every 0.2 seconds. Data in the selected pressure scale (default mBar).</p> <h3>EDS006X/inHg</h3>
<p><i>read-only, floating-point</i> <br/> Ambient pressure, measured every 0.2 seconds. Data in the inHg scale.</p> <h2>VIBRATION</h2> <h3>EDS0070/vib_level</h3>
<p><i>read_only, unsigned integer</i> <br/> Vibration registered by sensor (instantaneous value) in 0-1023 range.</p> <h3>EDS0070/vib_peak</h3>
<p><i>read_only, unsigned integer</i> <br/> Vibration registered by sensor (highest recent value -- slowly decays) in 0-1023 range.</p> <h3>EDS0070/vib_min</h3>
<p><i>read_only, unsigned integer</i> <br/> Vibration registered by sensor (lowest value) in 0-1023 range.</p> <h3>EDS0070/vib_max</h3>
<p><i>read_only, unsigned integer</i> <br/> Vibration registered by sensor (highest value) in 0-1023 range.</p> <h2>CURRENT</h2>
<p>The <b>EDS0080</b> and <b>EDS0083</b> measure current in the 4-20mA range, with upper and threshold limits and the ability to set an alarm and independently trigger a relay if the value is out of range.</p> <h3>EDS0080/current.[0-7|ALL] EDS0083/current.[0-3|ALL]</h3>
<p><i>read-only, floating point</i> <br/> Current current level. (4-20mA)</p> <h3>EDS0080/max_current.[0-7|ALL] EDS0080/max_current.[0-3|ALL]</h3> <h3>EDS0083/min_current.[0-7|ALL] EDS0083/min_current.[0-3|ALL]</h3>
<p><i>read-only, floating point</i> <br/> Maximum and minimum current readings since last <i>alarm/clear</i> command.</p> <h2>VOLTAGE</h2>
<p>The <b>EDS0082</b> and <b>EDS0085</b> measure voltage in the 0-10V range, with upper and threshold limits and the ability to set an alarm and independently trigger a relay if the value is out of range.</p> <h3>EDS0082/volts.[0-7|ALL] EDS0085/volts.[0-3|ALL]</h3>
<p><i>read-only, floating point</i> <br/> Current voltage level. (0-10V)</p> <h3>EDS0082/max_volts.[0-7|ALL] EDS0085/max_volts.[0-3|ALL]</h3> <h3>EDS0082/min_volts.[0-7|ALL] EDS0085/min_volts.[0-3|ALL]</h3>
<p><i>read-only, floating point</i> <br/> Maximum and minimum voltage readings since last <i>alarm/clear</i> command.</p> <h2>THRESHOLD</h2>
<p>High and low range of acceptable sensor readings. Values outside this range will trigger an alarm if the corresponding <i>EDS00XX/set_alarm flag is set.</i></p> <h3>EDS00XX/threshold/temp_hi EDS00XX/threshold/temp_low</h3>
<p><i>read-write, floating-point</i> <br/> Threshold temperatures in the specified temperature scale. Default Celsius.</p> <h3>EDS006X/threshold/humidity_hi EDS006X/threshold/humidity_low</h3> <h3>EDS006X/threshold/dew_point_hi EDS006X/threshold/dew_point_low</h3> <h3>EDS006X/threshold/heat_index_hi EDS006X/threshold/heat_index_low</h3> <h3>EDS006X/threshold/humidex_hi tEDS006X/threshold/humidex_low</h3>
<p><i>read-write, floating-point</i> <br/> Threshold humidity values. <i>Dew point</i> and <i>Heat index</i> are in the specified temperature scale. Default Celsius.</p> <h3>EDS006X/threshold/pressure_hi EDS006X/threshold/pressure_low</h3> <h3>EDS006X/threshold/inHg_hi EDS006X/threshold/inHg_low</h3>
<p><i>read-write, floating-point</i> <br/> Threshold barometric pressure values. <i>Pressure</i> is the specified pressure scale. Default mBar.</p> <h3>EDS006X/threshold/light_hi EDS006X/threshold/light_low</h3>
<p><i>read-write, unsigned</i> <br/> Threshold light (lux) values.</p> <h3>EDS0070/threshold/vib_hi EDS0070/threshold/vib_low</h3>
<p><i>read-write, unsigned</i> <br/> Vibration sensor alarm limits in 0-1023 range.</p> <h3>EDS007X/threshold/resistance_hi EDS007X/threshold/resistance_low</h3>
<p><i>read-write, floating-point</i> <br/> Threshold RTD resistance values (Ohm).</p> <h3>EDS0080/threshold/current_hi.[0-7|ALL] EDS0080/threshold/current_low.[0-7|ALL]</h3> <h3>EDS0082/threshold/volts_hi.[0-7|ALL] EDS0082/threshold/volts_low.[0-7|ALL]</h3> <h3>EDS0083/threshold/current_hi.[0-3|ALL EDS0083/threshold/current_low.[0-3|ALL]</h3> <h3>EDS0085/threshold/volts_hi.[0-3|ALL] EDS0085/threshold/volts_low.[0-3|ALL|]</h3>
<p><i>read-write, floating-point</i> <br/> Voltage or current threshold limits</p> <h2>SET ALARM</h2>
<p>Set conditional alarm to trigger if corresponding flag is set. Also must set high and low <i>threshold.</i></p> <h3>EDS00XX/set_alarm/temp_hi EDS00XX/set_alarm/temp_low</h3> <h3>EDS006X/set_alarm/humidity_hi EDS006X/set_alarm/humidity_low</h3> <h3>EDS006X/set_alarm/dew_point_hi EDS006X/set_alarm/dew_point_low</h3> <h3>EDS006X/set_alarm/heat_index_hi EDS006X/set_alarm/heat_index_low</h3> <h3>EDS006X/set_alarm/humidex_hi EDS006X/set_alarm/humidex_low</h3> <h3>EDS006X/set_alarm/pressure_hi EDS006X/set_alarm/pressure_low</h3> <h3>EDS006X/set_alarm/inHg_hi EDS006X/set_alarm/inHg_low</h3> <h3>EDS006X/set_alarm/light_hi EDS006X/set_alarm/light_low</h3> <h3>EDS0070/set_alarm/vib_hi EDS0070/set_alarm/vib_low</h3> <h3>EDS007X/set_alarm/resistance_hi EDS007X/set_alarm/resistance_low</h3> <h3>EDS0080/set_alarm/current_hi.[0-7|ALL|BYTE]</h3> <h3>EDS0080/set_alarm/current_low.[0-7|ALL|BYTE]</h3> <h3>EDS0082/set_alarm/volts_hi.[0-7|ALL|BYTE]</h3> <h3>EDS0082/set_alarm/volts_low.[0-7|ALL|BYTE]</h3> <h3>EDS0083/set_alarm/current_hi.[0-3|ALL|BYTE]</h3> <h3>EDS0083/set_alarm/current_low.[0-3|ALL|BYTE]</h3> <h3>EDS0085/set_alarm/volts_hi.[0-3|ALL|BYTE]</h3> <h3>EDS0085/set_alarm/volts_low.[0-3|ALL|BYTE]</h3>
<p><i>read-write, yes-no</i> <br/> Flag to set corresponding out-of-range alarm. &quot;1&quot; turns on flag, and &quot;0&quot; turns off.</p> <h2>ALARM</h2>
<p>Show or clear the out-of-range flags. When set, the device will respond to a conditional search. Clearing the flags is performed with the <i>EDS00XX/alarm/clear</i> command, not just having the measured value return to the center range.</p> <h3>EDS00XX/alarm/clear</h3>
<p><i>write-only, yes-no</i> <br/> Write &quot;1&quot; to clear <b>ALL</b> the alarm flags.</p> <h3>EDS00XX/alarm/temp_hi EDS00XX/alarm/temp_low</h3> <h3>EDS006X/alarm/humidity_hi EDS006X/alarm/humidity_low</h3> <h3>EDS006X/alarm/dew_point_hi EDS006X/alarm/dew_point_low</h3> <h3>EDS006X/alarm/heat_index_hi EDS006X/alarm/heat_index_low</h3> <h3>EDS006X/alarm/humidex_hi EDS006X/alarm/humidex_low</h3> <h3>EDS006X/alarm/pressure_hi EDS006X/alarm/pressure_low</h3> <h3>EDS006X/alarm/inHg_hi EDS006X/alarm/inHg_low</h3> <h3>EDS006X/alarm/light_hi EDS006X/alarm/light_low</h3> <h3>EDS0070/alarm/vib_hi EDS007X/alarm/vib_low</h3> <h3>EDS007X/alarm/resistance_hi EDS007X/alarm/resistance_low</h3> <h3>EDS0080/alarm/current_hi.[0-7|ALL|BYTE]</h3> <h3>EDS0080/alarm/current_low.[0-7|ALL|BYTE]</h3> <h3>EDS0082/alarm/volts_hi.[0-7|ALL|BYTE]</h3> <h3>EDS0082/alarm/volts_low.[0-7|ALL|BYTE]</h3> <h3>EDS0083/alarm/current_hi.[0-3|ALL|BYTE]</h3> <h3>EDS0083/alarm/current_low.[0-3|ALL|BYTE]</h3> <h3>EDS0085/alarm/volts_hi.[0-3|ALL|BYTE]</h3> <h3>EDS0085/alarm/volts_low.[0-3|ALL|BYTE]</h3> <h3>EDS0090/alarm/hi[0-7|ALL] EDS0090/alarm/low[0-7|ALL]</h3>
<p><i>read-only, yes-no</i> <br/> Show corresponding out-of-range alarm. &quot;1&quot; means in alarm state. Can only be turned off with <i>clear</i></p> <h2>RELAY</h2>
<p>Optionally found on the EDS006X and EDS007X. Can be controlled by software or the alarm condition.</p> <h3>EDS00XX/relay/control</h3>
<p><i>read-write, unsigned</i> <br/> Set the relay control scheme:</p>
<dl> 
<dt>0</dt> 
<dd>alarm control with hysteresis</dd> 
<dt>1</dt> 
<dd>alarm control but need <i>EDS00XX/alarm/clear</i> to unset</dd> 
<dt>2</dt> 
<dd>Control with <i>EDS00XX/relay/state</i></dd> 
<dt>3</dt> 
<dd>Always off</dd>
</dl> <h3>EDS00XX/relay/state</h3>
<p><i>read-write, yes-no</i> <br/> Turn the relay on or off if the <i>EDS00XX/relay/control is set to 2</i></p> <h2>LED light</h2>
<p>Found on the EDS006X and EDS007X. Can be controlled by software or the alarm condition.</p> <h3>EDS00XX/LED/control</h3>
<p><i>read-write, unsigned</i> <br/> Set the LED control scheme:</p>
<dl> 
<dt>0</dt> 
<dd>alarm control with hysteresis</dd> 
<dt>1</dt> 
<dd>alarm control but need <i>EDS00XX/alarm/clear</i> to unset</dd> 
<dt>2</dt> 
<dd>Control with <i>EDS00XX/LED/state</i></dd> 
<dt>3</dt> 
<dd>Always off</dd>
</dl> <h3>EDS00XX/LED/state</h3>
<p><i>read-write, yes-no</i> <br/> Turn the LED on or off if the <i>EDS00XX/LED/control is set to 2</i></p> <h2>COUNTER</h2> <h3>EDS00XX/counter/seconds</h3>
<p><i>read-only, unsigned integer</i> <br/> Approximate seconds since power up.</p> <h3>EDS0090/counter/pulses.0-7 | ALL</h3>
<p><i>read-only, unsigned integer</i> <br/> Pulses on each channel since power up or reset. Channel should be set to input ( <i>EDS0090/output/set.x</i> =0 )</p> <h3>EDS0090/counter/reset.0-7 | ALL | BYTE</h3>
<p><i>read-write, yes-no</i> <br/> Clear the pulse count on the corresponding channel.</p> <h3>EDS007X/counter/samples</h3>
<p><i>read-only, unsigned integer</i> <br/> Approximate samples since power up.</p> <h2>MEMORY</h2> <h3>memory</h3>
<p><i>read-write, binary</i> <br/> 96 bytes of memory. Not all is writable. Access to <i>EDS00XX</i> functions is better accomplished through the data fields, which expose all the chip features.</p> <h3>pages/page.0 ... pages/page.2 pages/page.ALL</h3>
<p><i>read-write, binary</i> <br/> Memory is split into 3 pages of 32 bytes each. Only page 2 is writable. <i>ALL</i> is an aggregate of the pages. Each page is accessed sequentially.</p> <h3>EDS008X/memory</h3>
<p><i>read-write, binary</i> <br/> 160 bytes of memory. Not all is writable. Access to <i>EDS008X</i> functions is better accomplished through the data fields, which expose all the chip features. The <i>EDS008X</i> has more memory than the other chips, so a separate entry in the sudbirectory makes it available.</p> <h3>EDS008X/pages/page.0-4 EDS008X/pages/page.ALL</h3>
<p><i>read-write, binary</i> <br/> Memory is split into 5 pages of 32 bytes each. Only page 5 is writable. The <i>EDS008X</i> has more memory than the other chips, so a separate entry in the sudbirectory makes the extra pages available. <i>ALL</i> is an aggregate of the pages. Each page is accessed sequentially.</p> <h2>SUB-TYPE</h2> <h3>tag</h3>
<p><i>read-only, ascii</i> <br/> Text description of the device. Up to 30 characters.</p> <h3>device_type</h3>
<p><i>read-only, ascii</i> <br/> Device name. E.g: &quot;EDS0071&quot;</p> <h3>device_id</h3>
<p><i>read-only, unsigned</i> <br/> Number corresponding to the hexadecimal type. E.g: <br/> EDS0071 -&gt; 0x0071 -&gt; 113 in decimal</p> <h2>STANDARD PROPERTIES</h2> <h3>address</h3> <h3>r_address</h3>
<p><i>read-only, ascii</i> <br/> The entire 64-bit unique ID. Given as upper case hexadecimal digits (0-9A-F). <br/> <i>address</i> starts with the <i>family</i> code <br/> <i>r address</i> is the <i>address</i> in reverse order, which is often used in other applications and labeling.</p> <h3>crc8</h3>
<p><i>read-only, ascii</i> <br/> The 8-bit error correction portion. Uses cyclic redundancy check. Computed from the preceding 56 bits of the unique ID number. Given as upper case hexadecimal digits (0-9A-F).</p> <h3>family</h3>
<p><i>read-only, ascii</i> <br/> The 8-bit family code. Unique to each <i>type</i> of device. Given as upper case hexadecimal digits (0-9A-F).</p> <h3>id</h3> <h3>r_id</h3>
<p><i>read-only, ascii</i> <br/> The 48-bit middle portion of the unique ID number. Does not include the family code or CRC. Given as upper case hexadecimal digits (0-9A-F). <br/> <i>r id</i> is the <i>id</i> in reverse order, which is often used in other applications and labeling.</p> <h3>locator</h3> <h3>r_locator</h3>
<p><i>read-only, ascii</i> <br/> Uses an extension of the 1-wire design from iButtonLink company that associated 1-wire physical connections with a unique 1-wire code. If the connection is behind a <b>Link Locator</b> the <i>locator will show a unique 8-byte number (16 character hexadecimal) starting with family code FE.</i> <br/> If no <b>Link Locator</b> is between the device and the master, the <i>locator</i> field will be all FF. <br/> <i>r locator</i> is the <i>locator</i> in reverse order.</p> <h3>present (DEPRECATED)</h3>
<p><i>read-only, yes-no</i> <br/> Is the device currently <i>present</i> on the 1-wire bus?</p> <h3>type</h3>
<p><i>read-only, ascii</i> <br/> Part name assigned by Dallas Semi. E.g. <i>DS2401</i> Alternative packaging (iButton vs chip) will not be distiguished.</p> <h2>ALARMS</h2>
<p>None.</p> <h2>DESCRIPTION</h2> <h3>1-Wire</h3>
<p><i>1-wire</i> is a wiring protocol and series of devices designed and manufactured by Dallas Semiconductor, Inc. The bus is a low-power low-speed low-connector scheme where the data line can also provide power.</p>
<p>Each device is uniquely and unalterably numbered during manufacture. There are a wide variety of devices, including memory, sensors (humidity, temperature, voltage, contact, current), switches, timers and data loggers. More complex devices (like thermocouple sensors) can be built with these basic devices. There are also 1-wire devices that have encryption included.</p>
<p>The 1-wire scheme uses a single <i>bus master</i> and multiple <i>slaves</i> on the same wire. The bus master initiates all communication. The slaves can be individually discovered and addressed using their unique ID.</p>
<p>Bus masters come in a variety of configurations including serial, parallel, i2c, network or USB adapters.</p> <h3>OWFS design</h3>
<p><i>OWFS</i> is a suite of programs that designed to make the 1-wire bus and its devices easily accessible. The underlying principle is to create a virtual filesystem, with the unique ID being the directory, and the individual properties of the device are represented as simple files that can be read and written.</p>
<p>Details of the individual slave or master design are hidden behind a consistent interface. The goal is to provide an easy set of tools for a software designer to create monitoring or control applications. There are some performance enhancements in the implementation, including data caching, parallel access to bus masters, and aggregation of device communication. Still the fundamental goal has been ease of use, flexibility and correctness rather than speed.</p> <h3>EDS00XX Overview</h3>
<p>The EDS00XX sensors are a family of devices from <i>Embedded Data Systems.</i> Although provisional support for several types is included, only early <i>EDS0071</i> has been tested with <i>OWFS.</i></p>
<p>The sensors all share the same <i>7E</i> family code. They have the same first memory page layout with a text <i>tag</i> property that describes them, and a <i>sub-type</i> field giving the particular sensor. The data properties shown in a directory listing will be specific to the sensor <i>sub-type.</i></p> <h3>EDS0071</h3>
<p>The <b>EDS0071 (3)</b> is a micro-processor based 1-wire slave made by EDS (Embedded Data Systams). Is uses a high accuracy and extended range RTD sensor to accurately measure temperatures.</p> <h3>Memory</h3>
<p>The <i>EDS00XX</i> sensors are read and controlled by accessing parts of their on-chip memory. Although the raw memory contents are exposed in the <i>memory</i> and <i>pages</i> fields, all the available functionality is best accessed by the other fields. In fact, directly changing memory will confuse <i>OWFS.</i></p> <h3>Relay and LED</h3>
<p>All the <i>EDS00XX</i> sensors have an LED and optional relay. Both can be controlled either directly, or when the sensors reaches an alarm state.</p> <h2>ADDRESSING</h2>
<p>All 1-wire devices are factory assigned a unique 64-bit address. This address is of the form:</p>
<dl> 
<dt><b>Family Code</b></dt> 
<dd>8 bits</dd> 
<dt><b>Address</b></dt> 
<dd>48 bits</dd> 
<dt><b>CRC</b></dt> 
<dd>8 bits</dd>
</dl>
<p>Addressing under OWFS is in hexadecimal, of form:</p>
<dl> 
 
<dd><b>01.123456789ABC</b></dd>
</dl>
<p>where <b>01</b> is an example 8-bit family code, and <b>12345678ABC</b> is an example 48 bit address.</p>
<p>The dot is optional, and the CRC code can included. If included, it must be correct.</p> <h2>DATASHEET</h2>
<dl> 
<dt><b>EDS0064 EDS0065 EDS0066 EDS0067 EDS0068</b></dt> 
<dd>https://docs.google.com/viewer?a=v&amp;pid=explorer&amp;chrome=true&amp;srcid=0B_K3iXLLAI7vN2E4NGUwMGItMzc5MS00NDNmLTljZGYtN2NmM2Q3YWE5NmVh&amp;hl=en</dd> 
<dt><b>EDS0070</b></dt> 
<dd>http://www.embeddeddatasystems.com/assets/images/supportFiles/manuals/EN-UserMan%20%20OW-Vibration%20V01.pdf</dd> 
<dt><b>EDS0071 EDS0072</b></dt> 
<dd>https://docs.google.com/viewer?a=v&amp;pid=explorer&amp;chrome=true&amp;srcid=0B_K3iXLLAI7vMjVhNWQzYzItZTRhMi00NGY2LWI4NTQtYjZlYTgzYzY0NmNm&amp;hl=en</dd> 
<dt><b>EDS0080 EDS0083</b></dt> 
<dd>https://eds.zendesk.com/attachments/token/ulnpj6mvpp6yzwo/?name=EN-USERMAN+OW-IO-AIX-420+v1p0.pdf</dd> 
<dt><b>EDS0082 EDS0085</b></dt> 
<dd>https://eds.zendesk.com/attachments/token/vyai6ylpw6edala/?name=EN-USERMAN+OW-IO-AIX-10V+v1p0.pdf</dd> 
<dt><b>EDS0090</b></dt> 
<dd>8 Discrete I/O</dd>
</dl> <h2>SEE ALSO</h2> <h3>Programs</h3>
<p><b>owfs (1) owhttpd (1) owftpd (1) owserver (1)</b> <b>owdir (1) owread (1) owwrite (1) owpresent (1)</b> <b>owtap (1)</b></p> <h3>Configuration and testing</h3>
<p><b>owfs (5) owtap (1) owmon (1)</b></p> <h3>Language bindings</h3>
<p><b>owtcl (3) owperl (3) owcapi (3)</b></p> <h3>Clocks</h3>
<p><b>DS1427 (3) DS1904 (3) DS1994 (3) DS2404 (3) DS2404S (3) DS2415 (3) DS2417 (3)</b></p> <h3>ID</h3>
<p><b>DS2401 (3) DS2411 (3) DS1990A (3)</b></p> <h3>Memory</h3>
<p><b>DS1982 (3) DS1985 (3) DS1986 (3) DS1991 (3) DS1992 (3) DS1993 (3) DS1995 (3) DS1996 (3) DS2430A (3) DS2431 (3) DS2433 (3) DS2502 (3) DS2506 (3) DS28E04 (3) DS28EC20 (3)</b></p> <h3>Switches</h3>
<p><b>DS2405 (3) DS2406 (3) DS2408 (3) DS2409 (3) DS2413 (3) DS28EA00 (3) InfernoEmbedded (3)</b></p> <h3>Temperature</h3>
<p><b>DS1822 (3) DS1825 (3) DS1820 (3) DS18B20 (3) DS18S20 (3) DS1920 (3) DS1921 (3) DS1821 (3) DS28EA00 (3) DS28E04 (3) EDS0064 (3) EDS0065 (3) EDS0066 (3) EDS0067 (3) EDS0068 (3) EDS0071 (3) EDS0072 (3) MAX31826 (3)</b></p> <h3>Humidity</h3>
<p><b>DS1922 (3) DS2438 (3) EDS0065 (3) EDS0068 (3)</b></p> <h3>Voltage</h3>
<p><b>DS2450 (3)</b></p> <h3>Resistance</h3>
<p><b>DS2890 (3)</b></p> <h3>Multifunction (current, voltage, temperature)</h3>
<p><b>DS2436 (3) DS2437 (3) DS2438 (3) DS2751 (3) DS2755 (3) DS2756 (3) DS2760 (3) DS2770 (3) DS2780 (3) DS2781 (3) DS2788 (3) DS2784 (3)</b></p> <h3>Counter</h3>
<p><b>DS2423 (3)</b></p> <h3>LCD Screen</h3>
<p><b>LCD (3) DS2408 (3)</b></p> <h3>Crypto</h3>
<p><b>DS1977 (3)</b></p> <h3>Pressure</h3>
<p><b>DS2406 (3) TAI8570 (3) EDS0066 (3) EDS0068 (3)</b></p> <h3>Moisture</h3>
<p><b>EEEF (3) DS2438 (3)</b></p> <h2>AVAILABILITY</h2>
<p>http://www.owfs.org</p> <h2>AUTHOR</h2>
<p>Paul Alfille (paul.alfille@gmail.com)</p>

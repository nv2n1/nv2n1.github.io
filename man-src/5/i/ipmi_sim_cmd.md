---
title: "ipmi_sim_cmd(5)"
name: "ipmi_sim_cmd"
section: "5"
letter: "i"
url: "/docs/linux/man/5-ipmi_sim_cmd/"
description: "The ipmi_sim emulation is set up using these commands. They can be read from a command file, run from the command line, or executed inside the simulator after it is started."
---

<p>The <b>ipmi_sim</b> emulation is set up using these commands. They can be read from a command file, run from the command line, or executed inside the simulator after it is started.</p>
<p>This may be a little confusing, but the network interfaces are configured by the ipmi_lan configuration file, and the various management controllers, sensors, etc. are specified using this file. Plus, this can be used to configure the simulator after it is up, set sensor values, inject events, and things of that nature.</p>
 <h2>GENERAL COMMANDS</h2>
<p>Blank lines and lines starting with `#' are ignored. Long lines may be broken up by putting a '´ at the end of the line to be continued.</p>

<dl> 
<dt><b>quit</b></dt> 
<dd>Exit the simulator  </dd> 
<dt><b>include</b> <i>&quot;file&quot;</i></dt> 
<dd>Include the given file.  </dd> 
<dt><b>define</b> <i>name</i> <i>&quot;value&quot;</i></dt> 
<dd> <p>Define the given name as a variable with the given value. This variable may be used later by doing <i>$name</i>. This cannot be used in quotes, but quotes may be broken up and the variable put between them. For instance, if you say:</p> <p>define MCNUM &quot;40&quot;</p> <p>you can use it later as in</p> <p>mc_add $MCNUM 1 no-device-sdrs 00 00 00 0xc9 0x009000 0x0002</p> <p>or</p> <p>sensor_add $MCNUM 0 21 12 0x6f poll 1000 file &quot;/sys/dev/sens1-&quot;$MCNUM&quot;-1&quot;</p>  </dd> 
<dt><b>sleep</b> <i>time</i></dt> 
<dd>Pause the command interface for the given number of seconds. This does not affect the execution of the simulator.  </dd> 
<dt><b>debug</b> <i>options</i></dt> 
<dd>Set the debugging output. Valid options are: <p><i>msg</i> Dump messages.</p> <p><i>raw</i> Dump raw I/O</p> <p>Entering nothing turns of debugging.</p>  </dd> 
<dt><b>read_cmds</b> <i>filename</i></dt> 
<dd>Execute the commands in the given file.  </dd>
</dl> <h2>MC COMMANDS</h2>
<dl> 
<dt><b>mc_add</b> <i>IPMBAddress</i> <i>DeviceID</i> <i>HasDeviceSDRs</i> <i>DeviceRevision</i> <i>MajorFWRev</i> <i>MinorFWRev</i> <i>DeviceSupport</i> <i>ManufacturerID</i> <i>ProductID</i></dt> 
<dd>Add an MC to the simulator. All values are hexadecimal. These are mostly values for the ``Get Device ID'' command, see the spec for details. Note that the MC is not enabled after being added, you must add it. <p>Note that some of these values control the capabilities of the MC. For instance, HasDeviceSDRs sets whether device SDR repository commands will work.</p> <p>You may use has-device-sdrs or no-device-sdrs in the HasDeviceSDRs field.</p>  </dd> 
<dt><b>mc_add_fru_data</b> <i>mc-addr</i> <i>DeviceID</i> <i>FRUSize</i> (data [<i>byte1</i> [<i>byte2</i> [...]]] | <i>file</i> <i>offset</i> <i>filename)</i></dt> 
<dd>Set the FRU data for a given MC and device id. Data may be supplied directly here, or it may be given as a file. The offset is the start from the beginning of the file where the data is kept.  </dd> 
<dt><b>mc_dump_fru_data</b> <i>mc-addr</i> <i>DeviceID</i></dt> 
<dd>Dump the FRU data for a given MC and device id.  </dd> 
<dt><b>mc_delete</b> <i>mc-addr</i></dt> 
<dd>Remove the MC from the system.  </dd> 
<dt><b>mc_disable</b> <i>mc-addr</i></dt> 
<dd>Disable the MC, but don't remove it.  </dd> 
<dt><b>mc_enable</b> <i>mc-addr</i></dt> 
<dd>Enable the given MC.  </dd> 
<dt><b>mc_setbmc</b> <i>mc-addr</i></dt> 
<dd>Set the BMC's address.  </dd> 
<dt><b>mc_set_guid</b> <i>mc-addr</i> <i>guid</i></dt> 
<dd>Set the GUID value. The guid may be a string (in quotes) or a hexadecimal string.  </dd> 
<dt><b>sel_enable</b> <i>mc-addr</i> <i>max-entries</i> <i>flags</i></dt> 
<dd>Enable the System Event Log on the given MC. The flags is a byte this is returned from the ``Get SEL Info'' command; it controls various aspects of the SEL. See the spec for details.  </dd> 
<dt><b>sel_add</b> <i>mc-addr</i> <i>RecordType</i> <i>byte1</i> <i>byte2</i> ... <i>byte13</i></dt> 
<dd>Add an entry to the MC's SEL.  </dd> 
<dt><b>main_sdr_add</b> <i>mc-addr</i> <i>byte1</i> [<i>byte2</i> [...]]</dt> 
<dd>Add an entry to the main SDR of the MC.  </dd> 
<dt><b>device_sdr_add</b> <i>mc-addr</i> <i>LUN</i> <i>byte1</i> [<i>byte2</i> [...]]</dt> 
<dd>Add an entry to the device SDR of the MC.  </dd>
</dl> <h2>SENSOR COMMANDS</h2>
<dl> 
<dt><b>sensor_add</b> <i>mc-addr</i> <i>LUN</i> <i>sensor-num</i> <i>sensor-type</i> <i>event-reading-code</i> [<i>poll</i> <i>poll_rate</i> <i>poll_type</i> <i>poll_type_options</i>] [event-only]</dt> 
<dd> <p>Add a sensor to the given MC and LUN. The type of sensor is set by the event reading code.</p> <p>If <i>poll</i> is specified, then the sensor will be polled for data. Only the <i>file</i> poll type is currently supported. The value is a number read from a file. It has the following options, all optional:</p> <p><i>div=val</i> will divide the read value by the given number. This is done after the multiply operation.</p> <p><i>mult=val</i> will multiply the read value by the given number. This is done after the subtraction.</p> <p><i>sub=val</i> will subtract the value by the given number. This is done after the mask.</p> <p><i>mask=val</i> will mask (bitwise and) the value by the given number.</p> <p><i>base=value</i> Specify the base of the value read from the file. By default this is zero, meaning &quot;C&quot; conventions are used.</p> <p><i>initstate=value</i> sets what the event state is initially set to. This is useful for discrete sensors with bits that should normally be set to &quot;1&quot;, like a presence bit, to keep the program from issuing an event every time the program starts.</p> <p><i>raw</i> specifies that the data from the file is a raw value. Only <i>length</i> bytes are read from <i>offset</i>.</p> <p><i>ascii</i> specifies that the data from the file is in ASCII. This is the default. The <i>offset</i> value is used, but no the <i>length</i>.</p> <p><i>length=val</i> specifies the length of the data to read from the file. The maximum value is 4,and this is only used for raw data.</p> <p><i>depends=&lt;mc_addr&gt;,&lt;lun&gt;,&lt;sensor_number&gt;,&lt;bit&gt;</i> specifies a discrete sensor bit that must be set to 1 for the sensor to be active. Generally, you use the presence bit of a sensor to mark whether other sensors on the device are actually present. Each of the other sensors would have one of these pointing to the presence bit.</p> <p><i>event-only</i> specifies that the sensor will not be readable, it will only generate events (specified with a type 3 SDR).</p>  </dd> 
<dt><b>sensor_set_bit</b> <i>mc-addr</i> <i>LUN</i> <i>sensor-num</i> <i>bit-to-set</i> <i>bit-value</i> <i>generate-event</i></dt> 
<dd>Set the given bit to bit-value (0 or 1) for the sensor by bit number, either the threshold for analog or the discrete sensor bit. If generate-event is non-zero and the sensor has events enabled for that bit, then generate an event.  </dd> 
<dt><b>sensor_set_bit_clr_rest</b> <i>mc-addr</i> <i>LUN</i> <i>sensor-num</i> <i>bit-to-set</i> <i>bit-value</i> <i>generate-event</i></dt> 
<dd>Like sensor_set_bit, but automatically clears all other bits.  </dd> 
<dt><b>sensor_set_value</b> <i>mc-addr</i> <i>LUN</i> <i>sensor-num</i> <i>value</i> <i>generate-event</i></dt> 
<dd>Set the byte value for an analog sensor. If the sensor exceeds a threshold, the sensor has events enabled, and generate-event is non-zero, then generate an event for the condition.  </dd> 
<dt><b>sensor_set_hysteresis</b> <i>mc-addr</i> <i>LUN</i> <i>sensor-num</i> <i>support</i> <i>positive</i> <i>negative</i></dt> 
<dd>Set the hysteresis capabilities of the sensor. It must be an analog sensor. The support value is the hysteresis capability, the same as the hysteresis support value in the sensor SDR. The positive and negative hysteresis values are also set by this command. <p>The support value may also be none, readable, settable, or fixed instead of the numbers.</p>  </dd> 
<dt><b>sensor_set_threshold</b> <i>mc-addr</i> <i>LUN</i> <i>sensor-num</i> <i>threshold-support</i> <i>threshold-enabled</i> [<i>value5</i> [<i>value4</i> [... [<i>value0</i>]]]]</dt> 
<dd> <p>Set the threshold support for a sensor. It must be an analog sensor. The threshold-support value is the same as the threshold access support value in the sensor SDR. The threshold-enabled values is a string of ``0'' and ``1'' characters that enable the 6 corresponding thresholds; the rightmost value is value 0, the leftmost is value 5. Optionally, the threshold values may be specified as their byte values.</p> <p>The threshold-support value may also be none, readable, settable, or fixed to make it a bit more readable. The thresholds are:</p> <p><i>0</i> - lower non critical</p> <p><i>1</i> - lower critical</p> <p><i>2</i> - lower non recoverable</p> <p><i>3</i> - upper non critical</p> <p><i>4</i> - upper critical</p> <p><i>5</i> - upper non recoverable</p>  </dd> 
<dt><b>sensor_set_event_support</b> <i>mc-addr</i> <i>LUN</i> <i>sensor-num</i> <i>events-enable</i> <i>scanning</i> <i>event-support</i> <i>assert-support</i> <i>deassert-support</i> <i>assert-enabled</i> <i>deassert-enabled</i></dt> 
<dd> <p>Set the event support of a sensor. The events-enable will enable global events on the sensor if non-zero, otherwise they are disabled. The scanning values set the scanning value for the sensor. The event-support value sets the event capabilities in the sensor, this is the same as the ``sensor event message control support'' value in the sensor SDR. The assert-support, deassert-support, assert-enabled, and deassert-enabled are all bitmasks (a string of ``0'' and ``1'' characters) that set their corresponding sensor bit's capability to generate events (support) and whether it will generate events now (enabled).</p> <p>Note that all bitmasks have the rightmost digit as the zeroth bit, and the leftmost digit as the highest order bit. Note that you must specify 15 bits here, even if you don't use all of them.</p> <p>Note that you may use enable or disable in the events-enable field, and you may use scanning or no-scanning in the scanning field.</p> <p>For event-support, you may use per-state, entire-sensor, global or none instead of a number.</p> <p>For a threshold sensor, the values are:</p> <p><i>0</i> <br/> - lower non-critical going low</p> <p><i>1</i> <br/> - lower non-critical going high</p> <p><i>2</i> <br/> - lower critical going low</p> <p><i>3</i> <br/> - lower critical going high</p> <p><i>4</i> <br/> - lower non-recoverable going low</p> <p><i>5</i> <br/> - lower non-recoverable going high</p> <p><i>6</i> <br/> - upper non-critical going low</p> <p><i>7</i> <br/> - upper non-critical going high</p> <p><i>8</i> <br/> - upper critical going low</p> <p><i>9</i> <br/> - upper critical going high</p> <p><i>1</i> <br/> - upper non-recoverable going low</p> <p><i>1</i> <br/> - upper non-recoverable going high</p> <p>Note that the &quot;lower going high&quot; and &quot;upper going low&quot; values are not supported, since they are simply stupid.</p>   </dd>
</dl> <h2>ATCA OEM COMMANDS</h2>
<p>These are for emulation of special ATCA capabilities.</p>

<dl> 
<dt><b>atca_enable</b></dt> 
<dd>The system is an ATCA system, enables the other ATCA capabilities. <p>Note that you should do this *before* creating any MCs (this should really be first) because the MCs are set up a little differently for ATCA mode. This causes the MCs to be able to handle PICMG commands properly, sets up 2 LEDs by default, and enables proper hot-swap handling, including the blue LED. By default the blue LED supports local control and the other LEDs do not and are red.</p> <p>In ATCA mode, to drive the hot-swap state machine, you should use sensor_set_bit_clr_rest to set the hot-swap state.</p>  </dd> 
<dt><b>atca_set_site</b> <i>hardware-address</i> <i>site-type</i> <i>site-number</i></dt> 
<dd>Sets the given values for an ATCA system, the values returned by the get address commands.  </dd> 
<dt><b>mc_set_num_leds</b> <i>mc-addr</i> <i>count</i></dt> 
<dd>Set the number of ATCA LEDs the MC has.  </dd> 
<dt><b>mc_set_power</b> <i>mc-addr</i> <i>power</i> <i>gen-event</i></dt> 
<dd>Set the ATCA power setting for the MC as its numeric value. If gen-event is non-zero, generate an event for the change.  </dd>
</dl> <h2>FILES</h2>
<p>/etc/ipmi/lan.conf</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ipmi_sim/">ipmi_sim</a></b>(1)</p>
 <h2>KNOWN PROBLEMS</h2>
<p>IPMI is unnecessarily complicated. Hords of capabilities are not yet implemented.</p>
 <h2>AUTHOR</h2>
<p>Corey Minyard &lt;cminyard@mvista.com&gt;</p>

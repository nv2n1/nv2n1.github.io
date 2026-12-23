---
title: "phc_ctl(8)"
name: "phc_ctl"
section: "8"
letter: "p"
url: "/docs/linux/man/8-phc_ctl/"
description: "phc_ctl – directly control PHC device clock"
---

<p>phc_ctl – directly control PHC device clock</p>
 <h2>SYNOPSIS</h2>
<pre><code>phc_ctl [ options ] &lt;device&gt; [ commands ]</code></pre><h2>DESCRIPTION</h2>
<p><b>phc_ctl</b> is a program which can be used to directly control a PHC clock device. Typically, it is used for debugging purposes, and has little use for general control of the device. For general control of PHC clock devices, <b>phc2sys (8)</b> should be preferred.</p>
<p>&lt;device&gt; may be either CLOCK_REALTIME, any /dev/ptpX device, or any ethernet device which supports ethtool's get_ts_info ioctl.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-l</b><i> print-level</i></dt> 
<dd>Set the maximum syslog level of messages which should be printed or sent to the system logger. The default is 6 (LOG_INFO).</dd> 
<dt><b>-q</b></dt> 
<dd>Do not send messages to syslog. By default messages will be sent.</dd> 
<dt><b>-Q</b></dt> 
<dd>Do not print messages to standard output. By default messages will be printed.</dd> 
<dt><b>-h</b></dt> 
<dd>Display a help message.</dd> 
<dt><b>-v</b></dt> 
<dd>Prints the software version and exits.  </dd>
</dl> <h2>COMMANDS</h2>
<p><b>phc_ctl</b> is controlled by passing commands which take either an optional or required parameter. The commands (outlined below) will control aspects of the PHC clock device. These commands may be useful for inspecting or debugging the PHC driver, but may have adverse side effects on running instances of <b>ptp4l (8)</b> or <b>phc2sys (8)</b></p>

<dl> 
<dt><b>set</b><i> seconds</i></dt> 
<dd>Set the PHC clock time to the value specified in seconds. Defaults to reading CLOCK_REALTIME if no value is provided.</dd> 
<dt><b>get</b></dt> 
<dd>Get the current time of the PHC clock device.</dd> 
<dt><b>adj</b><i> seconds</i></dt> 
<dd>Adjust the PHC clock by an amount of seconds provided. This argument is required.</dd> 
<dt><b>freq</b><i> ppb</i></dt> 
<dd>Adjust the frequency of the PHC clock by the specified parts per billion. If no argument is provided, it will attempt to read the current frequency and report it.</dd> 
<dt><b>phase</b><i> seconds</i></dt> 
<dd>Pass an amount in seconds to the PHC clock's phase control keyword. This argument is required.</dd> 
<dt><b>cmp</b></dt> 
<dd>Compare the PHC clock device to CLOCK_REALTIME, using the best method available.</dd> 
<dt><b>caps</b></dt> 
<dd>Display the device capabilities. This is the default command if no commands are provided.</dd> 
<dt><b>wait</b><i> seconds</i></dt> 
<dd>Sleep the process for the specified period of time, waking up and resuming afterwards. This command may be useful for sanity checking whether the PHC clock is running as expected. <p>The arguments specified in seconds are read as double precision floating point values, and will scale to nanoseconds. This means providing a value of 5.5 means 5 and one half seconds. This allows specifying fairly precise values for time.</p>  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Read the current clock time from the device</p>
<p>phc_ctl /dev/ptp0 get</p>
<p>Set the PHC clock time to CLOCK_REALTIME</p>
<p>phc_ctl /dev/ptp0 set</p>
<p>Set PHC clock time to 0 (seconds since Epoch)</p>
<p>phc_ctl /dev/ptp0 set 0.0</p>
<p>Quickly sanity check frequency slewing by setting slewing frequency by positive 10%, resetting clock to 0.0 time, waiting for 10 seconds, and then reading time. The time read back should be (roughly) 11 seconds, since the clock was slewed 10% faster.</p>
<p>phc_ctl /dev/ptp0 freq 100000000 set 0.0 wait 10.0 get</p>
 <h2>SEE ALSO</h2>
<p><b>ptp4l</b>(8) <b>phc2sys</b>(8)</p>

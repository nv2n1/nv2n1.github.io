---
title: "cec-ctl(1)"
name: "cec-ctl"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cec-ctl/"
description: "cec-ctl – An application to control cec devices"
---

<p>cec-ctl – An application to control cec devices</p> <h2>SYNOPSIS</h2>
<pre><code>cec-ctl [-h] [-d &lt;dev&gt;] [many other options]</code></pre><h2>DESCRIPTION</h2>
<p>The cec-ctl tool is used to control cec devices. It is able to control almost any aspect of such devices covering the full CEC API.</p>
<p>The easiest way to quickly test a CEC adapter of an HDMI output is:</p>
<p>	cec-ctl -d/dev/cecX --playback -S</p>
<p>This is what you would use if the HDMI output of your device supports CEC: your device will play back video, so it is a CEC Playback device.</p>
<p>And for an HDMI input:</p>
<p>	cec-ctl -d/dev/cecX --tv -S</p>
<p>This is what you would use if your device has an HDMI input, i.e. it acts like a TV.</p>
<p>Both commands configure the CEC adapter and show the CEC topology. The '--playback' and '--tv' options configure <i>your</i> device, they are not about what device you will be talking to.</p>
<p>To put a display to standby use:</p>
<p>	cec-ctl -d/dev/cecX --to 0 --standby</p>
<p>To wake up the display:</p>
<p>	cec-ctl -d/dev/cecX --to 0 --image-view-on</p>
<p>To switch the TV to our HDMI output (replace the physical address with what cec-ctl -d/dev/cecX reported):</p>
<p>	cec-ctl -d/dev/cecX --to 0 --active-source phys-addr=1.0.0.0</p>
<p>Instead of '-d/dev/cecX' you can also write this as '-dX'. And instead of '--to 0' you can also write this as '-t0'.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-A</b>, <b>--list-devices</b></dt> 
<dd>List all cec devices.</dd> 
<dt><b>-d</b>, <b>--device</b> <i>&lt;dev&gt;</i></dt> 
<dd>Use device &lt;dev&gt; as the CEC device. If &lt;dev&gt; is a number, then /dev/cec&lt;dev&gt; is used.</dd> 
<dt><b>-D</b>, <b>--driver</b> <i>&lt;drv&gt;</i></dt> 
<dd>Use a cec device that has driver name <i>&lt;drv&gt;</i>, as returned by the CEC_ADAP_G_CAPS ioctl. This option can be combined with <b>-a</b> to uniquely identify a CEC device without having to rely on the device node number.</dd> 
<dt><b>-a</b>, <b>--adapter</b> <i>&lt;adap-name&gt;</i></dt> 
<dd>Use a cec device that has adapter name <i>&lt;adap-name&gt;</i>, as returned by the CEC_ADAP_G_CAPS ioctl. This option can be combined with <b>-D</b> to uniquely identify a CEC device without having to rely on the device node number.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Turn on verbose reporting.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version information.</dd> 
<dt><b>-w</b>, <b>--wall-clock</b></dt> 
<dd>Show timestamps as wall-clock time. This also turns on verbose reporting.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Prints the help message.</dd> 
<dt><b>-p</b>, <b>--phys-addr</b> <i>&lt;addr&gt;</i></dt> 
<dd>Use this physical address. The address can be a number (e.g. 0 or 0x11b1) or formatted as a.b.c.d where each component is a hex value from 0-f (e.g. 0.0.0.0 or 1.1.b.1).</dd> 
<dt><b>-e</b>, <b>--phys-addr-from-edid</b> <i>&lt;path&gt;</i></dt> 
<dd>Parse the given EDID file (in raw binary format) and extract the physical address. If the EDID file does not exist or does not contain a physical address, then invalidate the physical address.</dd> 
<dt><b>-E</b>, <b>--phys-addr-from-edid-poll</b> <i>&lt;path&gt;</i></dt> 
<dd>Parse the given EDID file (in raw binary format) and extract the physical address. If the EDID file does not exist or does not contain a physical address, then invalidate the physical address. Poll for changes in this EDID file every 100 ms and, if changed, update the physical address. <p>This provides a way for Pulse-Eight (or similar) USB CEC dongles to become aware of HDMI disconnect and reconnect events.</p> <p>Polling happens in the background while cec-ctl processes other requested actions (i.e. transmitting messages, waiting for replies, etc.) and when that is all done cec-ctl will keep polling until the user kills cec-ctl (Ctrl-C).</p> </dd> 
<dt><b>-o</b>, <b>--osd-name</b> <i>&lt;name&gt;</i></dt> 
<dd>Use this OSD name. The maximum length is 14 characters.</dd> 
<dt><b>-V</b>, <b>--vendor-id</b> <i>&lt;id&gt;</i></dt> 
<dd>Use this vendor ID. The vendor ID is a number from 0x0 to 0xffffff.</dd> 
<dt><b>-x</b>, <b>--physical-address</b></dt> 
<dd>Show the physical address. If invalid, the physical address will be reported as f.f.f.f. Useful for scripts, e.g.: la=`cec-ctl -s -x`</dd> 
<dt><b>-l</b>, <b>--logical-address</b></dt> 
<dd>Show first configured logical address or nothing if the device is unconfigured. Useful for scripts, e.g.: la=`cec-ctl -s -l`</dd> 
<dt><b>-L</b>, <b>--logical-addresses</b></dt> 
<dd>Show all configured logical addresses or nothing if the device is unconfigured. Useful for scripts, e.g.: las=`cec-ctl -s -L`</dd> 
<dt><b>-C</b>, <b>--clear</b></dt> 
<dd>Clear all logical addresses, leaving the CEC device unconfigured.</dd> 
<dt><b>-n</b>, <b>--no-reply</b></dt> 
<dd>By default when sending a CEC message that expects a reply this utility will wait for that reply. With this option it will just send it without waiting for the reply. This option applies to the messages following this option. It acts as a toggle, so after you specify it a second time then the following messages will wait for a reply again.</dd> 
<dt><b>-N</b>, <b>--non-blocking</b></dt> 
<dd>Transmit messages in non-blocking mode.</dd> 
<dt><b>-t</b>, <b>--to</b> <i>&lt;la&gt;</i></dt> 
<dd>Send the message to the given logical address (0-15).</dd> 
<dt><b>-f</b>, <b>--from</b> <i>&lt;la&gt;</i></dt> 
<dd>Send message from the given logical address. It is only necessary to use this option if multiple logical addresses are claimed. By default the first assigned logical address will be used.</dd> 
<dt><b>-r</b>, <b>--show-raw</b></dt> 
<dd>Show the raw CEC message in hex.</dd> 
<dt><b>-s</b>, <b>--skip-info</b></dt> 
<dd>Skip the Driver Info output section.</dd> 
<dt><b>-S</b>, <b>--show-topology</b></dt> 
<dd>Show the CEC topology, detecting which other CEC devices are on the CEC bus.</dd> 
<dt><b>-P</b>, <b>--poll</b></dt> 
<dd>Send a poll message.</dd> 
<dt><b>-T</b>, <b>--trace</b></dt> 
<dd>Trace all called ioctls. Useful for debugging.</dd> 
<dt><b>--cec-version-1.4</b></dt> 
<dd>Use CEC Version 1.4 instead of 2.0 (the default).</dd> 
<dt><b>--allow-unreg-fallback</b></dt> 
<dd>Allow fallback to Unregistered if all logical addresses are claimed. By default the adapter will remain unconfigured.</dd> 
<dt><b>--no-rc-passthrough</b></dt> 
<dd>Disable the RC passthrough. By default remote control CEC messages are passed on as input keystrokes (the <b>CEC_LOG_ADDRS_FL_ALLOW_RC_PASSTHRU</b> flag is set when calling the <b>CEC_ADAP_S_LOG_ADDRS</b> ioctl), but this can be blocked by using this option.</dd> 
<dt><b>--reply-to-followers</b></dt> 
<dd>The reply will be sent to followers as well. By default the reply will only go to the follower that initiated the CEC message. But if you have other followers running as well, then by giving this option they will also receive the reply.</dd> 
<dt><b>--timeout</b> <i>&lt;ms&gt;</i></dt> 
<dd>Set the reply timeout in milliseconds (default is 1000 ms).</dd> 
<dt><b>--tv</b></dt> 
<dd>Configure the CEC adapter as a TV.</dd> 
<dt><b>--record</b></dt> 
<dd>Configure the CEC adapter as a recording and playback device.</dd> 
<dt><b>--tuner</b></dt> 
<dd>Configure the CEC adapter as a tuner device.</dd> 
<dt><b>--playback</b></dt> 
<dd>Configure the CEC adapter as a playback device.</dd> 
<dt><b>--audio</b></dt> 
<dd>Configure the CEC adapter as an audio system device.</dd> 
<dt><b>--processor</b></dt> 
<dd>Configure the CEC adapter as a processor device.</dd> 
<dt><b>--switch</b></dt> 
<dd>Configure the CEC adapter as a pure CEC switch.</dd> 
<dt><b>--cdc-only</b></dt> 
<dd>Configure the CEC adapter as a CDC-only device.</dd> 
<dt><b>--unregistered</b></dt> 
<dd>Configure the CEC adapter as an unregistered device.</dd> 
<dt><b>--feat-record-tv-screen</b></dt> 
<dd>Signal the Record TV Screen feature.</dd> 
<dt><b>--feat-set-osd-string</b></dt> 
<dd>Signal the Set OSD String feature.</dd> 
<dt><b>--feat-deck-control</b></dt> 
<dd>Signal the Deck Control feature.</dd> 
<dt><b>--feat-set-audio-rate</b></dt> 
<dd>Signal the Set Audio Rate feature.</dd> 
<dt><b>--feat-sink-has-arc-tx</b></dt> 
<dd>Signal the sink ARC Tx feature.</dd> 
<dt><b>--feat-source-has-arc-rx</b></dt> 
<dd>Signal the source ARC Rx feature.</dd> 
<dt><b>--rc-tv-profile-1</b></dt> 
<dd>Signal RC TV Profile 1.</dd> 
<dt><b>--rc-tv-profile-2</b></dt> 
<dd>Signal RC TV Profile 2.</dd> 
<dt><b>--rc-tv-profile-3</b></dt> 
<dd>Signal RC TV Profile 3.</dd> 
<dt><b>--rc-tv-profile-4</b></dt> 
<dd>Signal RC TV Profile 4.</dd> 
<dt><b>--rc-src-dev-root</b></dt> 
<dd>Signal that the RC source has a Dev Root Menu.</dd> 
<dt><b>--rc-src-dev-setup</b></dt> 
<dd>Signal that the RC source has a Dev Setup Menu.</dd> 
<dt><b>--rc-src-contents</b></dt> 
<dd>Signal that the RC source has a Contents Menu.</dd> 
<dt><b>--rc-src-media-top</b></dt> 
<dd>Signal that the RC source has a Media Top Menu.</dd> 
<dt><b>--rc-src-media-context</b></dt> 
<dd>Signal that the RC source has a Media Context Menu.</dd> 
<dt><b>-m</b>, <b>--monitor</b></dt> 
<dd>Start monitoring CEC traffic. This will monitor broadcast messages, messages directed to this CEC adapter and messages transmitted by this CEC adapter. Directed messages between other CEC devices are not monitored. This option requires root.</dd> 
<dt><b>-M</b>, <b>--monitor-all</b></dt> 
<dd>Start monitoring all CEC traffic. This will monitor all CEC messages, including directed messages between other CEC devices. This option requires root. Not all CEC devices support this monitoring mode. It will fallback to regular monitoring mode if it is not supported.</dd> 
<dt><b>--monitor-pin</b></dt> 
<dd>Start monitoring and analyzing the low-level CEC pin transitions. This is only possible if the device has the CEC_CAP_MONITOR_PIN capability. This option requires root. When in pin monitoring mode all 0-&gt;1 and 1-&gt;0 CEC pin transitions are monitored and analysed. This is effectively a cheap CEC bus analyzer.</dd> 
<dt><b>--monitor-time</b> <i>&lt;secs&gt;</i></dt> 
<dd>Monitor for the given number of seconds, then exit. The default (0) is to monitor forever.</dd> 
<dt><b>--ignore</b> <i>&lt;la&gt;</i>,<i>&lt;opcode&gt;</i></dt> 
<dd>Ignore messages from logical address &lt;la&gt; and opcode &lt;opcode&gt; when monitoring. &quot;all&quot; can be used for &lt;la&gt; or &lt;opcode&gt; to match all logical addresses or opcodes. To ignore poll messages use &quot;poll&quot; as &lt;opcode&gt;.</dd> 
<dt><b>--store-pin</b> <i>&lt;to&gt;</i></dt> 
<dd>Store the CEC pin events to the given file. This can be read and analyzed later via the <b>--analyze-pin</b> option. Use - to write to stdout instead of to a file.</dd> 
<dt><b>--analyze-pin</b> <i>&lt;from&gt;</i></dt> 
<dd>Read and analyze the CEC pin events from the given file. Use - to read from stdin instead of from a file.</dd> 
<dt><b>--test-reliability</b> <i>&lt;secs&gt;</i></dt> 
<dd>This option tests the CEC reliability by transmitting &lt;Give Physical Addr&gt; up to <i>&lt;secs&gt;</i> seconds (or forever if <i>&lt;secs&gt;</i> is 0) and check if the reply is always the same. Since the reply is a broadcast message, it is in practice never Nacked and so any bit errors due to poor CEC signal quality will clearly show up. The message will be sent to the logical address specified by <b>--to</b>.</dd> 
<dt><b>--test-standby-wakeup-cycle</b> [<i>polls</i>=<i>&lt;n&gt;</i>][,<i>sleep</i>=<i>&lt;secs&gt;</i>][,<i>hpd-may-be-low</i>=<i>&lt;0/1&gt;</i>]</dt> 
<dd>This option tests the standby-wakeup cycle behavior of the display. It polls up to <i>&lt;n&gt;</i> times (default 15), waiting for a state change. If that fails then it waits <i>&lt;secs&gt;</i> seconds (default 10) before retrying this. If <i>&lt;hpd-may-be-low&gt;</i> is 1, then the HPD is allowed to be low when in standby.</dd> 
<dt><b>--stress-test-standby-wakeup-cycle</b> <i>cnt</i>=<i>&lt;count&gt;</i>[,<i>polls</i>=<i>&lt;n&gt;</i>][,<i>max-sleep</i>=<i>&lt;maxsecs&gt;</i>][,<i>min-sleep</i>=<i>&lt;minsecs&gt;</i>][,<i>seed</i>=<i>&lt;seed&gt;</i>][,<i>repeats</i>=<i>&lt;reps&gt;</i>][,<i>sleep-before-on</i>=<i>&lt;secs1&gt;</i>][,<i>sleep-before-off</i>=<i>&lt;secs2&gt;</i>][,<i>hpd-may-be-low</i>=<i>&lt;0/1&gt;</i>]</dt> 
<dd>This option performs a stress test for a display: it cycles the display <i>&lt;count&gt;</i> times in and out of standby using the CEC Standby and Image View On commands. If <i>&lt;count&gt;</i> is 0, then never stop. It polls up to <i>&lt;n&gt;</i> times (default 30), waiting for a state change. If <i>&lt;maxsecs&gt;</i> is non-zero (0 is the default), then sleep for a random number of seconds between <i>&lt;minsecs&gt;</i> (0 is the default) and <i>&lt;maxsecs&gt;</i> before each &lt;Standby&gt; or &lt;Image View On&gt; message. If <i>&lt;seed&gt;</i> is specified, then set the randomizer seed to that value instead of using the current time as seed. If <i>&lt;reps&gt;</i> is specified, then repeat the &lt;Image View On&gt; and &lt;Standby&gt; up to <i>&lt;reps&gt;</i> times. Note that this test should work without any repeats. If a non-zero <i>&lt;reps&gt;</i> value is needed in order to pass this test, then that indicates a problem. If <i>&lt;secs1&gt;</i> is specified, then sleep for &lt;secs1&gt; seconds before transmitting &lt;Image View On&gt;. If <i>&lt;secs2&gt;</i> is specified, then sleep for &lt;secs2&gt; seconds before transmitting &lt;Standby&gt;. If <i>&lt;hpd-may-be-low&gt;</i> is 1, then the HPD is allowed to be low when in standby.</dd> 
<dt><b>--stress-test-random-standby-wakeup-cycle</b> <i>cnt</i>=<i>&lt;count&gt;</i>[,<i>max-sleep</i>=<i>&lt;maxsecs&gt;</i>][,<i>min-sleep</i>=<i>&lt;minsecs&gt;</i>][,<i>seed</i>=<i>&lt;seed&gt;</i>][,<i>hpd-may-be-low</i>=<i>&lt;0/1&gt;</i>]</dt> 
<dd>This option performs a stress test for a display: it cycles the display <i>&lt;count&gt;</i> times in and out of standby using the CEC Standby and Image View On commands. After each command wait between <i>&lt;minsecs&gt;</i> (default is 0) and <i>&lt;maxsecs&gt;</i> (default is 10) seconds. This test does not check if the display reached the new state, this test is meant to check if the display can handle state change commands while still transitioning to a new state. After every 10 cycles it attempts to properly wake up the display and check if that works. If not, this test fails. If <i>&lt;count&gt;</i> is 0, then never stop. If <i>&lt;seed&gt;</i> is specified, then set the randomizer seed to that value instead of using the current time as seed. If <i>&lt;hpd-may-be-low&gt;</i> is 1, then the HPD is allowed to be low when in standby.</dd> 
<dt><b>--help-all</b></dt> 
<dd>Prints the help message for all options.</dd> 
<dt><b>--help-audio-rate-control</b></dt> 
<dd>Show help for the Audio Rate Control feature.</dd> 
<dt><b>--help-audio-return-channel-control</b></dt> 
<dd>Show help for the Audio Return Channel Control feature.</dd> 
<dt><b>--help-capability-discovery-and-control</b></dt> 
<dd>Show help for the Capability Discovery and Control feature.</dd> 
<dt><b>--help-deck-control</b></dt> 
<dd>Show help for the Deck Control feature.</dd> 
<dt><b>--help-device-menu-control</b></dt> 
<dd>Show help for the Device Menu Control feature.</dd> 
<dt><b>--help-device-osd-transfer</b></dt> 
<dd>Show help for the Device OSD Transfer feature.</dd> 
<dt><b>--help-dynamic-audio-lipsync</b></dt> 
<dd>Show help for the Dynamic Audio Lipsync feature.</dd> 
<dt><b>--help-htng</b></dt> 
<dd>Show help for the Hospitality Profile Next Generation feature. This is an optional CEC extension for Hotel displays and is not generally available for regular displays. See http://www.htng.org for more information.</dd> 
<dt><b>--help-osd-display</b></dt> 
<dd>Show help for the OSD Display feature.</dd> 
<dt><b>--help-one-touch-play</b></dt> 
<dd>Show help for the One Touch Play feature.</dd> 
<dt><b>--help-one-touch-record</b></dt> 
<dd>Show help for the One Touch Record feature.</dd> 
<dt><b>--help-power-status</b></dt> 
<dd>Show help for the Power Status feature.</dd> 
<dt><b>--help-remote-control-passthrough</b></dt> 
<dd>Show help for the Remote Control Passthrough feature.</dd> 
<dt><b>--help-routing-control</b></dt> 
<dd>Show help for the Routing Control feature.</dd> 
<dt><b>--help-standby</b></dt> 
<dd>Show help for the Standby feature.</dd> 
<dt><b>--help-system-audio-control</b></dt> 
<dd>Show help for the System Audio Control feature.</dd> 
<dt><b>--help-system-information</b></dt> 
<dd>Show help for the System Information feature.</dd> 
<dt><b>--help-timer-programming</b></dt> 
<dd>Show help for the Timer Programming feature.</dd> 
<dt><b>--help-tuner-control</b></dt> 
<dd>Show help for the Tuner Control feature.</dd> 
<dt><b>--help-vendor-specific-commands</b></dt> 
<dd>Show help for the Vendor Specific Commands feature.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, it returns 0. Otherwise, it will return the error code.</p> <h2>BUGS</h2>
<p>This manual page is a work in progress.</p>
<p>Bug reports or questions about this utility should be sent to the linux-media@vger.kernel.org mailinglist.</p>

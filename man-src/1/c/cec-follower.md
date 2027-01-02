---
title: "cec-follower(1)"
name: "cec-follower"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cec-follower/"
description: "cec-follower – An application to emulate CEC followers"
---

<p>cec-follower – An application to emulate CEC followers</p> <h2>SYNOPSIS</h2>
<pre><code>cec-follower [-h] [-d &lt;dev&gt;] [other options]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cec-follower</b> tool is used to emulate CEC followers. Based on the configured logical address(es) of the CEC device it will emulate the CEC behavior accordingly.</p>
<p>Configuring the CEC device is done using <b>cec-ctl</b>. Certain CEC functionalities are only emulated if the corresponding Device Features flag is set (these are set when configuring with <b>cec-ctl</b>). These are:</p>
<p> <br/> - Audio Return Channel (RX and TX) <br/> - Audio Rate Control <br/> - Deck Control <br/> - Record TV screen</p>
<p><b>cec-follower</b> is basically a message loop, waiting for messages to arrive and taking the appropriate action for each message (incoming messages can be shown with the <i>--show-msgs</i> option). The follower maintains an internal state with appropriate parameters such as volume, current active source, power state and so on (state changes can be shown with the <i>--show-state</i> option).</p>
<p>It also aims to be a reference implementation on how a follower should behave.</p>
<p><b>cec-follower</b> will keep track of incoming messages and look for violations of the CEC specification with regards to timings. For example, it will warn if it receives the same message again within 200ms after it replied &lt;Feature Abort&gt; [&quot;Unrecognized Opcode&quot;] to that message, and it will check that press and hold behavior is done properly.</p>
<p><b>cec-follower</b> will periodically send out polling messages to discover when a remote device is removed or a new one has appeared. When a device is removed, the recorded information about it is cleared. Each logical address is polled about once every 15 seconds. In between polls, removing a remote device or replacing it with a new one is not detected.</p>
<p>When running compliance tests with <b>cec-compliance</b>, <b>cec-follower</b> should be run on the same device to act on incoming messages that are not replies to messages sent by the compliance tool. Before each test-run <b>cec-follower</b> should be restarted if it is running, to initialize the emulated device with a clean and known initial state.</p> <h2>OPTIONS</h2>
<dl> 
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
<dt><b>-T</b>, <b>--trace</b></dt> 
<dd>Trace all called ioctls. Useful for debugging.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Prints the help message.</dd> 
<dt><b>-n</b>, <b>--no-warnings</b></dt> 
<dd>Turn off warning messages.</dd> 
<dt><b>-e</b>, <b>--exclusive</b></dt> 
<dd>If specified, then the follower uses exclusive mode (CEC_MODE_EXCL_FOLLOWER).</dd> 
<dt><b>-m</b>, <b>--show-msgs</b></dt> 
<dd>Show received messages.</dd> 
<dt><b>-s</b>, <b>--show-state</b></dt> 
<dd>Show state changes from the emulated device.</dd> 
<dt><b>--service-by-dig-id</b></dt> 
<dd>Report digital services by digital ID instead of by channel.</dd> 
<dt><b>--standby</b></dt> 
<dd>Start the follower in the Standby status.</dd> 
<dt><b>--toggle-power-status</b> <i>&lt;secs&gt;</i></dt> 
<dd>Toggle the power status every &lt;secs&gt; seconds. Only supported if the follower is emulating a TV.</dd> 
<dt><b>-i</b>, <b>--ignore</b> <i>&lt;la&gt;,&lt;opcode&gt;</i></dt> 
<dd>Ignore messages from logical address <i>&lt;la&gt;</i> and opcode <i>&lt;opcode&gt;</i>. 'all' can be used for <i>&lt;la&gt;</i> or <i>&lt;opcode&gt;</i> to match all logical addresses or opcodes.</dd> 
<dt><b>--ignore-standby</b> <i>&lt;n&gt;</i></dt> 
<dd>Ignore every &lt;n&gt;th received Standby message.</dd> 
<dt><b>--ignore-view-on</b> <i>&lt;n&gt;</i></dt> 
<dd>Ignore every &lt;n&gt;th received Image/Text View On message.  </dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, it returns 0. Otherwise, it will return the error code.</p> <h2>BUGS</h2>
<p>This manual page is a work in progress.</p>
<p>Bug reports or questions about this utility should be sent to the linux-media@vger.kernel.org mailinglist.</p> <h2>SEE ALSO</h2>
<p><b>cec-compliance</b>(1), <b>cec-ctl</b>(1)</p>

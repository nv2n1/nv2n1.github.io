---
title: "cec-compliance(1)"
name: "cec-compliance"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cec-compliance/"
description: "cec-compliance – An application to verify remote CEC devices"
---

<p>cec-compliance – An application to verify remote CEC devices</p> <h2>SYNOPSIS</h2>
<pre><code>cec-compliance [-h] [-d &lt;dev&gt;] [other options]</code></pre><h2>DESCRIPTION</h2>
<p>The cec-compliance utility can be used to test how well remote CEC devices comply with the CEC specification. It can also be used to test the local CEC adapter (with the <i>-A</i> option).</p>
<p>By default it will run through all tests, but if one or more of the feature test options is given, then only those tests will be performed. A set of core tests is always run.</p>
<p>The CEC adapter needs to be configured before it is used to run tests with <b>cec-compliance</b>. Use <b>cec-ctl</b> for configuration.</p>
<p>If the CEC adapter has claimed several logical addresses, the test set is run from each logical address in succession. The remote device needs to report a valid physical address in order to run tests on it.</p>
<p>When running compliance tests, <b>cec-follower</b> should be run on the same adapter. <b>cec-follower</b> will reply to messages that are not handled by <b>cec-compliance</b>. <b>cec-follower</b> will also monitor the device under test for behaviors that are not compliant with the specification. Before each test-run <b>cec-follower</b> should be restarted if it is already running, to initialize the emulated device with a clean and known initial state.</p>
<p>Some tests require interactive mode (with the <i>-i</i> option) to confirm that the test passed. When in interactive mode, the user is asked to observe or perform actions on the remote device. Some tests also give conclusive test results when run in interactive mode.</p>
<p>When testing the local CEC adapter's compliance with the CEC API, there must be at least one remote device present in order to test transmitting and receiving.</p>
<p>The compliance tests can have several possible outcomes besides passing and failing:</p>
<p> <br/> OK The test passed.</p>
<p> <br/> OK (Unexpected) The test passed, but it was unexpected for the device <br/> under test to support it. This might for example occur <br/> when a TV replies to messages in the Deck Control <br/> feature.</p>
<p> <br/> OK (Not Supported) The feature that was tested is not supported by the <br/> device under test, and that feature was not mandatory for <br/> the device to pass.</p>
<p> <br/> OK (Presumed) Nothing went wrong during the test, but the test cannot <br/> positively verify that the required effects of the test <br/> occurred. The test runner should verify that the test <br/> passed by manually observing the device under test. This <br/> is typically the test result for tests that send <br/> messages that are not replied to, but which induce some <br/> side effect on the device under test, such as a TV <br/> switching to another input or sending a Remote Control <br/> command.</p>
<p> <br/> OK (Refused) The device supports the feature or message being tested, <br/> but responded &lt;Feature Abort&gt; [&quot;Refused&quot;] to indicate <br/> that it cannot perform the given operation. This might <br/> for example occur when trying to test the One Touch <br/> Record feature on a TV with copy protection enabled.</p>
<p> <br/> FAIL The test failed and was expected to pass on the device.</p>
<p> <br/> OK (Expected Failure) Failed but this was expected. This can only happen <br/> if the <b>--expect</b> option was used that specified <br/> that a particular test would return a FAIL result.</p>
<p> <br/> FAIL (Expected X, got Y) The test returned a different result than was expected. <br/> This can only happen if the <b>--expect</b> option was used <br/> that specified that a particular test would return a specific <br/> non-FAIL result.</p>
<p>Some tests depend on other tests being successful. These are not run if the tests they depend on failed, and they will not be shown in the test listing.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--device</b> <i>&lt;dev&gt;</i></dt> 
<dd>Use device &lt;dev&gt; as the CEC device. If &lt;dev&gt; is a number, then /dev/cec&lt;dev&gt; is used.</dd> 
<dt><b>-D</b>, <b>--driver</b> <i>&lt;drv&gt;</i></dt> 
<dd>Use a cec device that has driver name <i>&lt;drv&gt;</i>, as returned by the CEC_ADAP_G_CAPS ioctl. This option can be combined with <b>-a</b> to uniquely identify a CEC device without having to rely on the device node number.</dd> 
<dt><b>-a</b>, <b>--adapter</b> <i>&lt;adap-name&gt;</i></dt> 
<dd>Use a cec device that has adapter name <i>&lt;adap-name&gt;</i>, as returned by the CEC_ADAP_G_CAPS ioctl. This option can be combined with <b>-D</b> to uniquely identify a CEC device without having to rely on the device node number.</dd> 
<dt><b>-E</b>, <b>--exit-on-fail</b></dt> 
<dd>Exit this application when the first failure occurs instead of continuing with a possible inconsistent state.</dd> 
<dt><b>-l</b>, <b>--list-tests</b></dt> 
<dd>List all tests and the possible test results. This is used by the <b>--expect</b> option.</dd> 
<dt><b>-e</b>, <b>--expect</b> <i>&lt;test&gt;</i>=<i>&lt;result&gt;</i></dt> 
<dd><b>-n</b>, <b>--expect-with-no-warnings</b> <i>&lt;test&gt;</i>=<i>&lt;result&gt;</i> Fail if the test gave a different result. The <b>--list-tests</b> option lists all the possible tests and what result values can be used. <p>This can be used in test scripts to verify that a specific result was returned by the test. One use-case is to verify that an optional feature is actually supported, so an <i>OK</i> result instead of an <i>OK (Not Supported)</i> result is expected.</p> <p>It can also be used to accept known failures. In that case the test will not fail, but return an <i>OK (Expected Failure)</i> result.</p> <p>The <b>--expect-with-no-warnings</b> variant is more strict and will also check that the test produced no warnings.</p> </dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Turn on verbose reporting.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version information.</dd> 
<dt><b>-w</b>, <b>--wall-clock</b></dt> 
<dd>Show timestamps as wall-clock time.</dd> 
<dt><b>-S</b>, <b>--show-timestamp</b></dt> 
<dd>For each test, show the timestamp of when the test started.</dd> 
<dt><b>-T</b>, <b>--trace</b></dt> 
<dd>Trace all called ioctls. Useful for debugging.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Prints the help message.</dd> 
<dt><b>-W</b>, <b>--exit-on-warn</b></dt> 
<dd>Exit this application when the first warning occurs instead of continuing.</dd> 
<dt><b>-s</b>, <b>--skip-info</b></dt> 
<dd>Skip the Driver Info output section.</dd> 
<dt><b>-C</b>, <b>--color</b> <i>&lt;when&gt;</i></dt> 
<dd>Highlight OK/warn/fail/FAIL strings with colors. OK is marked green, warn is marked bold, and fail/FAIL are marked bright red if enabled. <i>&lt;when&gt;</i> can be <i>always</i>, <i>never</i>, or <i>auto</i> (the default).</dd> 
<dt><b>-N</b>, <b>--no-warnings</b></dt> 
<dd>Turn off warning messages.</dd> 
<dt><b>-r</b>, <b>--remote</b> <i>&lt;la&gt;</i></dt> 
<dd>As initiator test the remote logical address &lt;la&gt; or all LAs if no LA was given.</dd> 
<dt><b>-i</b>, <b>--interactive</b></dt> 
<dd>Interactive mode when doing remote tests.</dd> 
<dt><b>-R</b>, <b>--reply-threshold</b> <i>&lt;timeout&gt;</i></dt> 
<dd>Warn if replies take longer than this threshold (default 1000ms).</dd> 
<dt><b>-t</b>, <b>--timeout</b> <i>&lt;secs&gt;</i></dt> 
<dd>Set the standby/resume timeout to the given number of seconds. Default is 60s.</dd> 
<dt><b>-A</b>, <b>--test-adapter</b></dt> 
<dd>Test the CEC adapter API</dd> 
<dt><b>-F</b>, <b>--test-fuzzing</b></dt> 
<dd>Test the remote CEC adapter by randomly creating CEC messages. This runs forever until an error occurs.</dd> 
<dt><b>--test-core</b></dt> 
<dd>Test the core functionality</dd> 
<dt><b>--test-audio-rate-control</b></dt> 
<dd>Test the Audio Rate Control feature</dd> 
<dt><b>--test-audio-return-channel-control</b></dt> 
<dd>Test the Audio Return Channel Control feature</dd> 
<dt><b>--test-capability-discovery-and-control</b></dt> 
<dd>Test the Capability Discovery and Control feature</dd> 
<dt><b>--test-deck-control</b></dt> 
<dd>Test the Deck Control feature</dd> 
<dt><b>--test-device-menu-control</b></dt> 
<dd>Test the Device Menu Control feature</dd> 
<dt><b>--test-device-osd-transfer</b></dt> 
<dd>Test the Device OSD Transfer feature</dd> 
<dt><b>--test-dynamic-audio-lipsync</b></dt> 
<dd>Test the Dynamic Audio Lipsync feature</dd> 
<dt><b>--test-osd-display</b></dt> 
<dd>Test the OSD Display feature</dd> 
<dt><b>--test-one-touch-play</b></dt> 
<dd>Test the One Touch Play feature</dd> 
<dt><b>--test-one-touch-record</b></dt> 
<dd>Test the One Touch Record feature</dd> 
<dt><b>--test-power-status</b></dt> 
<dd>Test the Power Status feature</dd> 
<dt><b>--test-remote-control-passthrough</b></dt> 
<dd>Test the Remote Control Passthrough feature</dd> 
<dt><b>--test-routing-control</b></dt> 
<dd>Test the Routing Control feature</dd> 
<dt><b>--test-system-audio-control</b></dt> 
<dd>Test the System Audio Control feature</dd> 
<dt><b>--test-system-information</b></dt> 
<dd>Test the System Information feature</dd> 
<dt><b>--test-timer-programming</b></dt> 
<dd>Test the Timer Programming feature</dd> 
<dt><b>--test-tuner-control</b></dt> 
<dd>Test the Tuner Control feature</dd> 
<dt><b>--test-vendor-specific-commands</b></dt> 
<dd>Test the Vendor Specific Commands feature</dd> 
<dt><b>--test-standby-resume</b></dt> 
<dd>Test standby and resume functionality. This will activate testing of Standby, Give Device Power Status and One Touch Play.  </dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, it returns 0. Otherwise, it will return the error code.</p> <h2>EXAMPLE</h2>
<p>We want to test the compliance of a TV when it is interacting with a Playback device. The device node of the CEC adapter which the TV is connected to is /dev/cec1.</p>
<p>The local CEC adapter first needs to be configured as a Playback device, and it must have an appropriate physical address. It is important that the physical address is correct, so as to not confuse the device under test. For example, if the CEC adapter is connected to the first input of the TV, the physical address 1.0.0.0 should generally be used.</p>
<p> <br/> cec-ctl -d1 --playback --phys-addr 1.0.0.0</p>
<p>Most CEC adapters will automatically detect the physical address, and for those adapters the <i>--phys-addr</i> option is not needed.</p>
<p>Next, <b>cec-follower</b> also has to be started on the same device:</p>
<p> <br/> cec-follower -d1</p>
<p><b>cec-compliance</b> can now be run towards the TV by supplying the <i>-r</i> option with the logical address 0:</p>
<p> <br/> cec-compliance -d1 -r0</p> <h2>BUGS</h2>
<p>This manual page is a work in progress.</p>
<p>Bug reports or questions about this utility should be sent to the linux-media@vger.kernel.org mailinglist.</p> <h2>SEE ALSO</h2>
<p><b>cec-follower</b>(1), <b>cec-ctl</b>(1)</p>

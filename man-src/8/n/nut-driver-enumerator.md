---
title: "nut-driver-enumerator(8)"
name: "nut-driver-enumerator"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nut-driver-enumerator/"
description: "nut-driver-enumerator – Tool to map NUT device entries to service instances"
---

<p>nut-driver-enumerator – Tool to map NUT device entries to service instances</p> <h2>SYNOPSIS</h2>
<p>nut-driver-enumerator.sh -h</p><pre><code>nut-driver-enumerator.sh (no args)</code></pre><p>nut-driver-enumerator.sh [--COMMAND]</p><h2>DESCRIPTION</h2>
<p>The <b>nut-driver-enumerator.sh</b> (also known as &quot;NDE&quot;) script implements the set-up and querying of the mapping between NUT driver configuration sections for each individual monitored device, and the service instances of an operating system service management framework (on platforms where NUT already supports this integration — currently this covers Linux distributions with systemd and systems derived from Solaris 10 codebase, including proprietary Sun/Oracle Solaris and numerous open-source illumos distributions with SMF), into which such drivers are wrapped for independent execution and management. It may be not installed in packaging for other operating systems.</p>
<p>With each NUT driver represented as a separate service instance, dependencies can be defined (e.g. networked drivers must start after the network ability appears in the OS, but USB/Serial drivers should not wait for that), and they can fail or be brought into maintenance independently (unlike a monolithic service based on <b><a href="/docs/linux/man/8-upsdrvctl/">upsdrvctl</a></b>(8) requiring everything configured to be started). For a few special drivers like <b><a href="/docs/linux/man/8-dummy-ups/">dummy-ups</a></b>(8), <b><a href="/docs/linux/man/8-clone/">clone</a></b>(8), <b><a href="/docs/linux/man/8-clone-outlet/">clone-outlet</a></b>(8), and <b><a href="/docs/linux/man/8-failover/">failover</a></b>(8) this may also involve a dependency between service instances of different NUT drivers themselves.</p>
<p>This script provides a uniform interface for further NUT tools such as <b>upsdrvsvcctl</b>(8) to implement their logic as platform-independently as was possible and practical. It is not currently intended for end-user consumption (and so is located in the <i>libexec</i> directory), with <b>upsdrvsvcctl</b> exposing the most useful data and actions with its <i>list</i> and <i>resync</i> arguments.</p>
<p>One part of the platform complexity that <b>nut-driver-enumerator.sh</b> hides is the difference of rules for valid service instance names in various frameworks, as well as system tools and naming patterns involved.</p>
<p>Depending on the platform, the script may also be wrapped by different service unit types to run automatically (e.g. upon system start-up, or regularly to pick up changes of <b>ups.conf</b>(5) soon after it is edited, or integrated with a file system monitor to be triggered when the configuration is changed). Some of these modes make sense for use-cases with a rarely (if ever) changing population of power devices, e.g. a home or small-office UPS monitored same way for years at a time; others can help automate a data-center monitoring system where device deployments (or discovery) can be much more dynamic.</p> <h2>COMMANDS</h2>
<p><b>nut-driver-enumerator.sh (no args)</b></p>
<p>Update wrapping of devices into services</p>
<p><b>nut-driver-enumerator.sh --daemon(=freq)</b></p>
<p>Update wrapping of devices into services in an infinite loop; Default freq is 60 sec.</p>
<p><b>nut-driver-enumerator.sh --daemon-after(=freq)</b></p>
<p>Update wrapping of devices into services in an infinite loop; first do one run of the loop though, then daemonize (this way service unit is deemed started only when NUT config and driver instances are in sync). Default freq is 60 sec.</p>
<p><b>nut-driver-enumerator.sh --reconfigure</b></p>
<p>Stop and un-register all service instances and recreate them (e.g. if new dependency template was defined in a new version of the script or package)</p>
<p><b>nut-driver-enumerator.sh --get-service-framework</b></p>
<p>Print the detected service management framework in this OS</p>
<p><b>nut-driver-enumerator.sh --list-devices</b></p>
<p>Print list of devices in NUT config</p>
<p><b>nut-driver-enumerator.sh --list-services</b></p>
<p>Print list of service instances which wrap registered NUT devices (full name of service unit)</p>
<p><b>nut-driver-enumerator.sh --list-instances</b></p>
<p>Print list of service instances which wrap registered NUT devices (just instance suffix)</p>
<p><b>nut-driver-enumerator.sh --get-service-for-device DEV</b></p>
<p>Print the full name of service unit which wraps a NUT device named DEV</p>
<p><b>nut-driver-enumerator.sh --get-device-for-service SVC</b></p>
<p>Print the NUT device name for full or instance-suffix name of a service unit SVC which wraps it</p>
<p><b>nut-driver-enumerator.sh --list-services-for-devices</b></p>
<p>Print a TAB-separated list of service units and corresponding NUT device names which each such unit wraps</p>
<p><b>nut-driver-enumerator.sh --show-all-configs</b></p>
<p>Show the complete normalized list of device configuration blocks (same as used later by the parser in the script to make decisions)</p>
<p><b>nut-driver-enumerator.sh --show-device-config DEV</b></p>
<p>Show configuration block of the specified NUT device</p>
<p><b>nut-driver-enumerator.sh --show-device-config-value DEV KEY</b></p>
<p>Show single configuration key of the specified NUT device</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>By default <b>nut-driver-enumerator.sh</b> executed without arguments would automatically start any newly registered service instances wrapping the NUT devices, and would also restart the nut-server service if the configuration was changed. Environment variable AUTO_START=no disables this default part of the action.</p>
<p>Also see below for environment variable REPORT_RESTART_42=no value.</p> <h2>DIAGNOSTICS</h2>
<p><b>nut-driver-enumerator.sh</b> will return a zero exit code if it had nothing to do (all currently defined drivers match all of the currently defined service instances, one-to-one) and if it had no errors in its operation.</p>
<p>Other codes can be returned as a result of re-synchronization of mappings:</p>
<p><b>42</b></p>
<p>NUT device sections and system service instances differed before, but now match up — so now the caller should likely restart some services. Note that the drivers' service instances may have been started or stopped as required (by AUTO_START=yes) — but maybe the upsmon or upssched services should restart. If you pass environment variable REPORT_RESTART_42=no then this codepath would return 0 (as a non-error exit code). In default mode, such non-null reconfiguration should cause the nut-driver-enumerator service to restart and this would propagate to other NUT services that depend on it.</p>
<p><b>13</b></p>
<p>Sections and services differed, and still do not match up</p>
<p><b>1</b></p>
<p>Bad inputs, e.g. unrecognized service management framework</p>
<p><b>2</b></p>
<p>Absent or unreadable ups.conf file</p> <h2>AUTHOR</h2>
<p>Jim Klimov &lt;jimklimov+nut@gmail.com&gt;</p> <h2>SEE ALSO</h2>
<p><b>upsdrvsvcctl</b>(8), <b>ups.conf</b>(5)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>

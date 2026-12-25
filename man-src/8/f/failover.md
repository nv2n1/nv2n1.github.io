---
title: "failover(8)"
name: "failover"
section: "8"
letter: "f"
url: "/docs/linux/man/8-failover/"
description: "failover – UPS Failover Driver"
---

<p>failover – UPS Failover Driver</p> <h2>SYNOPSIS</h2>
<p>failover -h</p><p>failover -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the specific features of the failover driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>DESCRIPTION</h2>
<p>The failover driver acts as a smart proxy for multiple &quot;real&quot; UPS drivers. It connects to and monitors these underlying UPS drivers through their local UNIX sockets (or Windows named pipes), continuously evaluating health and suitability for &quot;primary&quot; duty according to a set of user configurable rules and priorities.</p>
<p>At any given time, failover designates one UPS driver as the <b>primary</b>, and presents its commands, variables and status to the outside world as if it were directly talking to that UPS. From the perspective of the clients (such as <b><a href="/docs/linux/man/8-upsmon/">upsmon</a></b>(8) or <b><a href="/docs/linux/man/8-upsc/">upsc</a></b>(8)), the failover driver behaves like any single UPS, abstracting away the underlying redundancy, and allowing for seamless transitioning between all monitored UPS drivers and their datasets.</p>
<p>The driver dynamically promotes or demotes the primary UPS driver based on:</p>

<p>•Socket availability and communication status</p>

<p>•Data freshness and UPS online/offline indicators</p>

<p>•User-defined status filters (e.g., presence or absence of OL, LB, ...)</p>

<p>•Administrative override via control commands (force.primary, force.ignore)</p>
<p>If the current primary becomes unavailable or no longer meets the criteria, the driver automatically fails over to a more suitable driver. During transitions, it ensures that any data is switched out instantly, without the <b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8) considering it as stale or the clients acting on any previously degraded status.</p>
<p>When no suitable primary is available, a configurable fallback state is entered:</p>

<p>•Keep last primary and declare the data as stale</p>

<p>•Raise ALARM and declare the data as stale</p>

<p>•Raise ALARM and set forced shutdown (FSD)</p>
<p>Different communication media can be used to connect to individual UPS drivers (e.g., USB, Serial, Ethernet). failover communicates directly at the socket level and therefore does not rely on <b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8) being active.</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver supports the following settings:</p>
<p><b>port</b>=<i>drivername-devicename,drivername2-devicename2,...</i></p>
<p>Required. Specifies the local sockets (or Windows named pipes) of the underlying UPS drivers to be tracked. Entries must either be a path or follow the format drivername-devicename, as used by NUT’s internal socket naming convention (e.g. usbhid-ups-myups). Multiple entries are comma-separated with no spaces.</p>
<p><b>inittime</b>=<i>seconds</i></p>
<p>Optional. Sets a grace period after driver startup during which the absence of a primary is tolerated. This allows time for underlying drivers to initialize. For networked connections or drivers that require &quot;lock-picking&quot; their communication protocol, consider increasing this value to accommodate potential longer delays. Defaults to 30 seconds.</p>
<p><b>deadtime</b>=<i>seconds</i></p>
<p>Optional. Sets a grace period in seconds after which a non-responsive UPS driver is considered dead. Defaults to 30 seconds.</p>
<p><b>relogtime</b>=<i>seconds</i></p>
<p>Optional. Time interval in which repeated connection failure logs are emitted for a UPS, reducing log spam during unstable conditions. Defaults to 5 seconds.</p>
<p><b>noprimarytime</b>=<i>seconds</i></p>
<p>Optional. Duration to wait without a suitable primary UPS driver before entering the configured fallback mode (fsdmode). Defaults to 15 seconds.</p>
<p><b>maxconnfails</b>=<i>count</i></p>
<p>Optional. Number of consecutive connection failures allowed per UPS driver before entering into the cooldown period (coolofftime). Defaults to 5.</p>
<p><b>coolofftime</b>=<i>seconds</i></p>
<p>Optional. Cooldown period during which the driver pauses reconnect attempts after exceeding maxconnfails. Defaults to 15 seconds.</p>
<p><b>fsdmode</b>=<i>0|1|2</i></p>
<p>Optional. Defines the behavior when no suitable primary UPS driver is found after noprimarytime has elapsed. Defaults to 0.</p>
<p>•0: <b>Do not demote the last primary, but mark its data as stale.</b> This is similar to how a regular UPS driver would behave when it loses its connection to the target UPS device. <b><a href="/docs/linux/man/8-upsmon/">upsmon</a></b>(8) will act on the last known (online or not) status, and decide itself whether that UPS should be considered critical.</p>

<p>•1: <b>Demote the primary, raise </b><b>ALARM</b><b>, and mark the data as stale after an additional few seconds have elapsed (ensuring full propagation).</b> This will cause <b><a href="/docs/linux/man/8-upsmon/">upsmon</a></b>(8) to detect that a device previously in an alarm state has lost its connection, consider the UPS driver critical, and possibly trigger a forced shutdown (FSD) due to depletion of MINSUPPLIES.</p>

<p>•2: <b>Demote the primary, raise </b><b>ALARM</b><b>, and immediately set </b><b>FSD</b><b>.</b> This will set FSD from the driver side and preempt <b><a href="/docs/linux/man/8-upsmon/">upsmon</a></b>(8) from raising it itself. This mode is for setups where immediate shutdown is warranted, regardless of anything else, and getting FSD out to the clients as fast as just possible.</p> <p><b>checkruntime</b>=<i>0|1|2|3</i></p>
<p>Optional. Controls how battery.runtime values are used to break ties between non-fully-online UPS devices <b>at priority 3 or lower</b>. Has no effect on initial priority selection or when strictfiltering is enabled. Defaults to 1.</p>
<p>•0: <b>Disabled.</b> No runtime comparison is done. The first candidate with the best priority is selected according to the order of the port argument.</p>

<p>•1: <b>Compare </b><b>battery.runtime</b><b>.</b> The UPS with the higher value is preferred. If the value is missing or invalid, the UPS cannot win the tie-break.</p>

<p>•2: <b>Compare </b><b>battery.runtime.low</b><b>.</b> The UPS with the higher value is preferred. If the value is missing or invalid, the UPS cannot win the tie-break.</p>

<p>•3: <b>Compare both variables strictly.</b> The UPS is preferred only if it has both a higher battery.runtime and battery.runtime.low value. If either is missing or invalid, the UPS cannot win the tie-break.</p> <p><b>strictfiltering</b>=<i>0|1</i></p>
<p>Optional. If set to 1, only UPS drivers matching the configured status filters are considered for promotion to primary. If set to 0, the hard-coded default logic is also considered when no status filters match (read more about this in the section PRIORITIES). Defaults to 0.</p>
<p><b>status_have_any</b>=<i>OL,CHRG,...</i></p>
<p>Optional. If any of these comma-separated tokens are present in a UPS driver’s ups.status, it passes this status filtering criteria. Defaults to unset.</p>
<p><b>status_have_all</b>=<i>OL,CHRG,...</i></p>
<p>Optional. All listed comma-separated tokens must be present in ups.status for the UPS driver to pass this status filtering criteria. Defaults to unset.</p>
<p><b>status_nothave_any</b>=<i>OB,OFF,...</i></p>
<p>Optional. If any of these comma-separated tokens are present in ups.status, the UPS driver does not pass this status filtering criteria. Defaults to unset.</p>
<p><b>status_nothave_all</b>=<i>OB,LB,...</i></p>
<p>Optional. If all of these comma-separated tokens are present in ups.status, the UPS driver does not pass this status filtering criteria. Defaults to unset.</p>

<p><br/>
<b>Note</b></p><p>The status_* arguments are primarily intended to adjust the weighting of UPS drivers, allowing some to be prioritized over others based on their status. For example, a driver reporting OL might be preferred over one reporting ALARM OL. While strictfiltering can be enabled, status filters are most effective when used in combination with the default set of connectivity-based PRIORITIES. For more details, see the respective section further below.</p>
 <h2>IMPLEMENTATION</h2>
<p>The port argument in the <b>ups.conf</b>(5) should reference the local driver sockets (or Windows named pipes) that the &quot;real&quot; UPS drivers are using. A basic default setup with multiple drivers could look like this:</p>
 <pre>  [realups]
     driver = usbhid-ups
     port = auto
  [realups2]
     driver = usbhid-ups
     port = auto
  [failover]
     driver = failover
     port = usbhid-ups-realups,usbhid-ups-realups2</pre> <p>Any <b><a href="/docs/linux/man/8-upsmon/">upsmon</a></b>(8) clients would be set to monitor the failover UPS.</p>
<p>The driver fully supports setting variables and performing instant commands on the currently elected primary UPS driver, which are proxied and with end-to-end tracking also being possible (<b><a href="/docs/linux/man/8-upscmd/">upscmd</a></b>(8) and <b><a href="/docs/linux/man/8-upsrw/">upsrw</a></b>(8) -w). You may notice some variables and commands will be prefixed with upstream., this is to clearly separate the upstream commands from those of failover itself.</p>
<p>For your convenience, additional administrative commands are exposed to directly influence and override the primary election process, e.g. for maintenance:</p>

<p>•&lt;socketname&gt;.force.ignore [seconds] prevents the specified UPS driver from being selected as primary for the given duration, or permanently if a negative value is used. A value of 0 resets this override and re-enables selection.</p>

<p>•&lt;socketname&gt;.force.primary [seconds] forces the specified UPS driver to be treated with the highest priority for the given duration, or permanently if a negative value is used. A value of 0 resets this override.</p>
<p>Calling either command without an argument has the same effect as passing 0, but only for that specific override - it does not affect the other.</p> <h2>PRIORITIES</h2>
<p>As outlined above, primaries are dynamically elected based on their current state and according to a strict set of user influenceable priorities, which are:</p>

<p>•0 (highest): UPS driver was forced to the top by administrative command.</p>

<p>•1: UPS driver has passed the user-defined status filters.</p>

<p>•2: UPS driver has fresh data and is online (in status OL).</p>

<p>•3: UPS driver has fresh data, but may not be fully online.</p>

<p>•4 (lowest): UPS driver is alive, but may not have fresh data.</p>
<p>The UPS driver with the highest calculated priority is chosen as primary, ties are resolved through order of the socket names given within the port argument.</p>
<p>For the user-defined status filters, the following internal order is respected:</p>

<p>1.status_nothave_any (first)</p>

<p>2.status_have_all</p>

<p>3.status_nothave_all</p>

<p>4.status_have_any (last)</p>
<p>If strictfiltering is enabled, priorities 2 to 4 are not applicable.</p>
<p>If no user-defined status filters are set, the priority 1 is not applicable.</p>

<p><br/>
<b>Note</b></p><p>The base requirement for any election is the UPS socket being connectable and the UPS driver having published at least one full batch of data during its lifetime. UPS driver not fulfilling that requirement are always disqualified.</p>
 <h2>RATIONALE</h2>
<p>In complex power environments, presenting a single, consistent source of UPS information to <b><a href="/docs/linux/man/8-upsmon/">upsmon</a></b>(8) is sometimes preferable to monitoring multiple independent drivers directly. The failover driver serves as a bridge, allowing <b><a href="/docs/linux/man/8-upsmon/">upsmon</a></b>(8) to make decisions based on the most suitable available data, without having to interpret conflicting inputs or degraded sources.</p>
<p>Originally designed for use cases such as dual-PSU systems or redundant communication paths to a single UPS, failover also supports more advanced setups - for example, when multiple UPSes feed a shared downstream load (via STS/ATS switches), or when drivers vary in reliability. In these cases, the driver can be combined with external logic or scripting to dynamically adjust primary selection and facilitate graceful degradation. Such setups may also benefit from further integration with the clone family of drivers, such as <b><a href="/docs/linux/man/8-clone/">clone</a></b>(8) or <b><a href="/docs/linux/man/8-clone-outlet/">clone-outlet</a></b>(8), for greater granularity and monitoring control down to the outlet level.</p>
<p>Additionally, in more niche scenarios, some third-party NUT integrations or graphical interfaces may be limited to monitoring a single UPS device. In such cases, failover can help by exposing only the most relevant or highest-priority data source, allowing those tools to operate within their constraints without missing critical information.</p>
<p>Ultimately, this driver enables more nuanced power monitoring and control than binary online/offline logic alone, allowing administrators to respond to degraded conditions early - before they escalate into critical events or require <b><a href="/docs/linux/man/8-upsmon/">upsmon</a></b>(8) to take action.</p> <h2>LIMITATIONS</h2>
<p>When using failover for redundancy between multiple UPS drivers connected to the same underlying UPS device, data is not multiplexed between the drivers. As a result, some data points may be available in some drivers but not in others.</p>
<p>For checkruntime considerations, the unit of both battery.runtime and battery.runtime.low is assumed to be <b>seconds</b>. UPS drivers that report these values using different units are considered non-compliant with the NUT variable standards and should be reported to the NUT developers as faulty.</p> <h2>AUTHOR</h2>
<p>Sebastian Kuttnig &lt;sebastian.kuttnig@gmail.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-upscmd/">upscmd</a></b>(8), <b><a href="/docs/linux/man/8-upsrw/">upsrw</a></b>(8), <b>ups.conf</b>(5), <b><a href="/docs/linux/man/8-upsc/">upsc</a></b>(8), <b><a href="/docs/linux/man/8-upsmon/">upsmon</a></b>(8), <b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8), <b><a href="/docs/linux/man/8-clone/">clone</a></b>(8), <b><a href="/docs/linux/man/8-clone-outlet/">clone-outlet</a></b>(8)</p> <h3>Internet Resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>

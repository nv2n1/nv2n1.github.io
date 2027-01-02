---
title: "int6kwait(1)"
name: "int6kwait"
section: "1"
letter: "i"
url: "/docs/linux/man/1-int6kwait/"
description: "int6kwait – Qualcomm Atheros INT6x00 Powerline Device Procrastinator"
---

<p>int6kwait – Qualcomm Atheros INT6x00 Powerline Device Procrastinator</p>
 <h2>SYNOPSIS</h2>
<pre><code>int6kwait [options] [device] [device] [...]</code></pre><h2>DESCRIPTION</h2>
<p>Poll a Qualcomm Atheros powerline device, waiting for one or more events to occur before continuing or returning. The events include reset or power off, restart or power on and network association. It is used to pause shell scripts at critical points where a device must be in a known state before continuing.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>plc</b> man page for an overview and installation instructions.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>a</b></dt> 
<dd>Poll the device every few seconds using VS_NW_INFO messages until the device indicates that a networks exists and has at least one station. This option can give false readings if other devices have dropped off-line and the device bridging table still holds information about them. The program always checks for this event last if other event options are specified.  </dd> 
<dt>-<b>c </b><i>count</i></dt> 
<dd>The number of times the program will poll the device before declaring an event failure. The program will wait a fixed period of time between each poll attempt. Overall wait time is <b>count/frequency</b> where count can be modified using option <b>-c</b>. Overall wait time is always approximate since operating system overhead and latency are not taken into account. The default count is <b>300</b>.  </dd> 
<dt>-<b>e</b></dt> 
<dd>Redirects stderr messages to stdout. By convention status and error messages are printed on stderr while primary program output is printed on stdout. This option prints all output on stdout in cases where this is desired.  </dd> 
<dt>-<b>f </b><i>firmware</i></dt> 
<dd>The identification string for firmware that should be running after the device starts. This option can be used to detect a failed firmware load. If the actual identification string does not match this one once the device starts then an error is reported. If option -<b>x</b> is present then the program terminates with a non-zero exit code. This option has no effect unless option -<b>s</b> is present. An identification string looks like &quot;INT6000-MAC-3-1-3143-1690-20071107-FINAL-B&quot; and can be obtained using <b>int6k -r</b><b>.</b>  </dd> 
<dt>-<b>i</b></dt> 
<dd>Select the host Ethernet interface. All requests are sent via this host interface and only reponses received via this host interface are recognized. The default interface is <b>eth1</b> because most people use <b>eth0</b> as their principle network connection; however, if environment string &quot;PLC&quot; is defined then it takes precedence over the default interface. This option then takes precedence over either default.  </dd> 
<dt>-<b>p </b><i>frequency</i></dt> 
<dd>The polling frequency expressed in polls-per-second. For example, 1 means one poll per second and 10 means ten polls per second. Overall wait time is <b>count/frequency</b> where count may be modified using option <b>-c</b>. Overall wait time is always approximate since operating system overhead and latency are not taken into account. The default frequency is <b>5</b>.  </dd> 
<dt>-<b>q</b></dt> 
<dd>Enter quiet mode. Progress messages are suppressed.  </dd> 
<dt>-<b>r</b></dt> 
<dd>Poll the device every few seconds using VS_SW_VER messages until the bootloader or runtime firmware fails to respond or the poll count exhausts. The absence of a response indicates that the device either lost connection to the host, lost power or has reset. The program always checks for this event first when other events are specified.  </dd> 
<dt>-<b>R</b></dt> 
<dd>Reset the device then check return status. Exit program on error if option <b>-x</b> is present; otherwise, repeat the reset request until the device either accepts the request or the wait time is exceeded.  </dd> 
<dt>-<b>s</b></dt> 
<dd>Poll the device every few seconds using VS_SW_VER messages until the bootloader or runtime firmware responds or the poll count exhausts. The presence of a response indicates that the device has either connected to the host, received power or finished reboot.  </dd> 
<dt>-<b>t</b></dt> 
<dd>Display the actual time in seconds taken for successful completion, or waited for unsuccessful completion, of ecah event.  </dd> 
<dt>-<b>v</b></dt> 
<dd>Enter verbose mode. All Etherenet frames sent or received by the program are displayed on stdout.  </dd> 
<dt>-<b>w </b><i>seconds</i></dt> 
<dd>Additional time to wait once all events have occured. This wait does not occur if any of the events timeout. When no other events are specified this option is effectively equivalent to <b>sleep</b>. This option can be used to allow the device or the network to settle. For example, a nominal 5 second wait is recommended after a device successfully associates before attempting to transfer data.  </dd> 
<dt>-<b>x</b></dt> 
<dd>Exit program on first error with a non-zero exit code. This option allows shell scripts to detect failed or incomplete operations and take the appropriate action.  </dd> 
<dt>-<b>?</b>, --<b>help</b></dt> 
<dd>Print program help summary on stdout. This option takes precedence over other options on the command line.  </dd> 
<dt>-<b>!</b>, --<b>version</b></dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. Use this option when sending screen dumps to Atheros Technical Support so that they know exactly which version of the Linux Toolkit you are using.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>The Media Access Control (MAC) address of some device. Addresses are 6 hexadecimal octets optionally separated by colon. For example, the addresses &quot;00b052000001&quot;, &quot;00:b0:52:00:00:01&quot; and &quot;00b052:000001&quot; are all valid and equivalent. For convenience, the symbolic address &quot;<b>local</b>&quot; resolves to &quot;00:b0:52:00:00:01&quot; and the symbolic addresses &quot;<b>all</b>&quot; and &quot;<b>broadcast</b>&quot; both resolve to &quot;ff:ff:ff:ff:ff:ff&quot;.  </dd>
</dl> <h2>REFERENCES</h2>
<p>See the Qualcomm Atheros HomePlug AV Firmware Technical Reference Manual for more information.</p>
 <h2>DISCLAIMER</h2>
<p>Atheros HomePlug AV Vendor Specific Management Message Entry structure and content is proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information may not be available. Qualcomm Atheros reserves the right to modify message structure and content in future firmware releases without any obligation to notify or compensate users of this program.</p>
 <h2>EXAMPLES</h2>
<p>The following command polls the local device until firmware stops running then polls the device until firmware starts running again. This command can be inserted into a shell script at a point where the device must reset and reboot before proceeding. Observer that the program waits up to 60 seconds for each event, in turn. The 60 seconds is the product of 60 poll attempts spaced 1 second apart.</p>

<p> <br/> # int6kwait -rs <br/> eth0 00:B0:52:BA:BA:01 Allow 60 seconds for Reset <br/> eth0 00:B0:52:BA:BA:01 Allow 60 seconds for Start</p>

<p>The following example specifies 5 poll attempts spaced 10 seconds apart. Less frequent polling reduces network traffic but makes the program less responsive to events. Observe that the allotted time applies to each event in turn.</p>

<p> <br/> # int6kwait -rs -p 10 -c 5 <br/> eth0 00:B0:52:BA:BA:01 Allow 50 seconds for Reset <br/> eth0 00:B0:52:BA:BA:01 Allow 50 seconds for Start</p>

<p>The next example reports the actual amount of time taken for each event to occur. Observe that the last event, device association, did not occur within the allotted time.</p>

<p> <br/> # int6kwait -rsat <br/> eth0 00:B0:52:BA:BA:01 Allow 60 seconds for Reset <br/> etho 00:B0:52:BA:BA:01 Waited 22 seconds to Reset <br/> eth0 00:B0:52:BA:BA:01 Allow 60 seconds for Start <br/> etho 00:B0:52:BA:BA:01 Waited 4 seconds to Start <br/> eth0 00:B0:52:BA:BA:01 Allow 60 seconds for Assoc <br/> etho 00:B0:52:BA:BA:01 Waited 60 seconds for Assoc <br/> etho 00:B0:52:BA:BA:01 Device did not Assoc</p>

<p>The following example illustrates use of the revision string to detect mismatched firmware. In this example, we reset the device first, using program <b>int6k</b>, then wait for it to reset then start up again. There are also operation that can cause the device to reset.</p>

<p> <br/> # int6k -R <br/> # int6kwait -xrsf INT6000-MAC-3-1-3143-1690-20071107-FINAL-B <br/> eth0 00:B0:52:BA:BA:01 Device started wrong firmware</p>

<p>Immediately after a reset we wait for the firmware to stop responding, with option -<b>r</b>, and then start responding, with option -<b>s</b>, and then perform a string comparison against the actual firmware revision string, with option -<b>f</b>. If the strings do not match then an error is reported. In this case, the program will exit with a non-zero return code since option -<b>x</b> is present.</p>
 <h2>DISCLAIMER</h2>
<p>Atheros HomePlug AV Vendor Specific Management Message Entry structure and content is proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information may not be available. Qualcomm Atheros reserves the right to modify message structure and content in future firmware releases without any obligation to notify or compensate users of this program.</p>
 <h2>SEE ALSO</h2>
<p><b>plc</b>(<b>1</b>), <b>int6k</b>(<b>1</b>), <b>int6kf</b>(<b>1</b>), <b>int6khost</b>(<b>1</b>), <b>int6kid</b>(<b>1</b>), <b>int6krate</b>(<b>1</b>), <b>int6krule</b>(<b>1</b>), <b>int6kstat</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier</p>

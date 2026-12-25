---
title: "ipp-usb(8)"
name: "ipp-usb"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ipp-usb/"
description: "ipp-usb – Daemon for IPP over USB printer support"
---

<p><b>ipp-usb</b> - Daemon for IPP over USB printer support</p> <h2>DESCRIPTION</h2>
<p><b>ipp-usb</b> daemon enables driver-less printing and scanning on USB-only AirPrint-compatible printers and MFPs.</p>
<p>It works by connecting to the device by USB using IPP-over-USB protocol, and exposing the device to the network, including DNS-SD (ZeroConf) advertising.</p>
<p>IPP printing, eSCL scanning and web console are fully supported.</p> <h2>SYNOPSIS</h2>
<h3>Usage:</h3><p>ipp-usb mode [options]</p><h3>Modes are:</h3><dl> 
<dt><b>standalone</b></dt> 
<dd>run forever, automatically discover IPP-over-USB devices and serve them all</dd> 
<dt><b>udev</b></dt> 
<dd>like standalone, but exit when last IPP-over-USB device is disconnected</dd> 
<dt><b>debug</b></dt> 
<dd>logs duplicated on console, -bg option is ignored</dd> 
<dt><b>check</b></dt> 
<dd>check configuration and exit. It also prints a list of all connected devices</dd> 
<dt><b>status</b></dt> 
<dd>print status of the running <b>ipp-usb</b> daemon, including information of all connected devices</dd>
</dl><h3>Options are</h3><ul> <li><b>-bg</b> <br/> run in background (ignored in debug mode)</li> <li><b>-path-conf-files-srch dir1[:dir2...]</b> <br/> List of directories where configuration files (ipp-usb.conf) are searched (/etc/ipp-usb)</li> <li><b>-path-log-dir dir</b> <br/> Path to the directory where log files (main.log and per-device <i>DEVICE</i>.log) are written (/var/log/ipp-usb)</li> <li><b>-path-lock-file file</b> <br/> Path to the program's lock file (/var/ipp-usb/lock/ipp-usb.lock)</li> <li><b>-path-dev-state-dir dir</b> <br/> Path to the directory where per-device state files are written (/var/ipp-usb/dev)</li> <li><b>-path-ctrl-sock file</b> <br/> Path to the program's control socket (/var/ipp-usb/ctrl)</li> <li><b>-path-quirks-files-srch dir1[:dir2...]</b> <br/> List of directories where quirks files (*.conf) is searched (/etc/ipp-usb/quirks:/usr/share/ipp-usb/quirks)</li>
</ul><dl> 
 

</dl><h2>NETWORKING</h2>
<p>Essentially, <b>ipp-usb</b> makes printer or scanner accessible from the network, converting network-side HTTP operations to the USB operations.</p>
<p>By default, <b>ipp-usb</b> exposes device only to the loopback interface, using the <b>localhost</b> address (both <b>127.0.0.1</b> and <b>::1</b>, for IPv4 and IPv6, respectively). TCP ports are allocated automatically, and allocation is persisted in the association with the particular device, so the next time the device is plugged on, it will get the same port. The default port range for TCP ports allocation is <b>60000-65535</b>.</p>
<p>This default behavior can be changed, using configuration file. See <b>CONFIGURATION</b> section below for details.</p>
<p>If you decide to publish your device to the real network, the following things should be taken into consideration:</p>
<dl> 
<dt>1.</dt> 
<dd>Your <b>private</b> device will become <b>public</b> and it will become accessible by other computers from the network</dd> 
<dt>2.</dt> 
<dd>Firewall rules needs to be updated appropriately. The <b>ipp-usb</b> daemon will not do it automatically by itself</dd> 
<dt>3.</dt> 
<dd>IPP over USB specification explicitly require that the <b>Host</b> field in the HTTP request is set to <b>localhost</b> or <b>localhost:port</b>. If device is accessed from the real network, <b>Host</b> header will reflect the real network address. Most of devices allow it, but some are more restrictive and will not work in this configuration.</dd> 
 

</dl> <h2>DNS-SD (AVAHI INTEGRATION)</h2>
<p>IPP over USB is intended to be used with the automatic device discovery, and for this purpose <b>ipp-usb</b> advertises all devices it handles, using DNS-SD protocol. On Linux, DNS-SD is handled with a help of Avahi daemon.</p>
<p>DNS-SD advertising can be disabled via configuration file. Also, if Avahi is not installed or not running, <b>ipp-usb</b> will still work correctly, although DNS-SD advertising will not work.</p>
<p>For every device the following services will be advertised:</p>
<table border="1" style="border-style: solid;"> <tr> <td>Instance</td> <td>Type</td> <td>Subtypes</td> </tr> <tr> <td>Device name</td> <td>_ipp._tcp</td> <td>_universal._sub._ipp._tcp</td> </tr> <tr> <td>Device name</td> <td>_printer._tcp</td> <td> </td> </tr> <tr> <td>Device name</td> <td>_uscan._tcp</td> <td> </td> </tr> <tr> <td>Device name</td> <td>_http._tcp</td> <td> </td> </tr> <tr> <td>BBPP</td> <td>_ipp-usb._tcp</td> <td> </td> </tr>
</table>
<p>Notes:</p>
<ul> <li><b>Device name</b> is the name under which device appears in the list of available devices, for example, in the printing dialog (it is DNS-SD device name, in another words), and for most of devices will match the device's model name. It is appended with the <b>&quot; (USB)&quot;</b> suffix, so if device is connected via network and via USB simultaneously, these two connections can be easily distinguished. If there are two devices with the same name connected simultaneously, the suffix becomes <b>&quot; (USB NNN)&quot;</b>, with NNN number unique for each device, for disambiguation. In another words, the single <b>&quot;Kyocera ECOSYS M2040dn&quot;</b> device will be listed as <b>&quot;Kyocera ECOSYS M2040dn (USB)&quot;</b>, and two such a devices will be listed as <b>&quot;Kyocera ECOSYS M2040dn (USB 1)&quot;</b> and <b>&quot;Kyocera ECOSYS M2040dn (USB 2)&quot;</b></li> <li><b>_ipp._tcp</b> and <b>_printer._tcp</b> are only advertises for printer devices and MFPs</li> <li><b>_uscan._tcp</b> is only advertised for scanner devices and MFPs</li> <li>for the <b>_ipp._tcp</b> service, the <b>_universal._sub._ipp._tcp</b> subtype is also advertised for iOS compatibility</li> <li><b>_printer._tcp</b> is advertised with TCP port set to 0. Other services are advertised with the actual port number</li> <li><b>_http._tcp</b> is device web-console. It is always advertises in assumption it is always exist</li> <li><b>BBPP</b>, used for the <b>_ipp-usb._tcp</b> service, is the USB bus (BB) and port (PP) numbers in hex. The purpose of this advertising is to help CUPS and other possible &quot;clients&quot; to guess which devices are handled by the <b>ipp-usb</b> service, to avoid possible conflicts with the legacy USB drivers.</li>
</ul>
<dl> 
 

</dl> <h2>Matching DNS-SD announcements against local USB bus</h2>
<p>Client software may need to match local devices exposed by <b>ipp-usb</b> with those found on the local USB bus. This can be useful, for example, to avoid offering USB devices in the print or scan dialog that cannot be used because they are already in use by <b>ipp-usb</b>.</p>
<p>As a rough guideline, clients might consider USB devices that offer interfaces with Class=7, SubClass=1, and Protocol=4 as belonging to <b>ipp-usb</b>. However, this is not a precise method. Some devices may not properly implement the IPP over USB protocol and could be blacklisted in the <b>ipp-usb</b> configuration for this reason. Additionally, some devices may be automatically recognized by <b>ipp-usb</b> as incompatible and thus skipped. It's also possible that <b>ipp-usb</b> is disabled on the system entirely.</p>
<p>A more reliable approach is to directly query the running <b>ipp-usb</b> instance to determine which devices it actually handles.</p>
<p>To facilitate the matching of devices that <b>ipp-usb</b> manages and announces via DNS-SD against local devices found on the USB bus, <b>ipp-usb</b> adds two TXT records to each <b>_ipp._tcp</b>, <b>_printer._tcp</b>, and <b>_uscan._tcp</b> services it announces:</p>
<ul> <li>usb_SER=VCF9192281 - USB serial number for the device</li> <li>usb_HWID=0482&amp;069d - USB vendor and hardware ID for the device in hex</li>
</ul>
<dl> 
 

</dl>
<p>Please note that when matching devices discovered via DNS-SD with USB devices, it is important to only consider DNS-SD advertisements from IP addresses that are either loopback addresses (127.0.0.1 or ::1) or belong to a local interface.</p> <h2>CONFIGURATION</h2>
<p><b>ipp-usb</b> searched for its configuration file in two places:</p>
<dl> 
<dt>1.</dt> 
<dd><b>/etc/ipp-usb/ipp-usb.conf</b></dd> 
<dt>2.</dt> 
<dd><b>ipp-usb.conf</b> in the directory where executable file is located</dd> 
 

</dl>
<p>Configuration file syntax is very similar to .INI files syntax. It consist of named sections, and each section contains a set of named variables. Comments are started from # or ; characters and continues until end of line:</p>
<dl> 
 
<dd> <pre># This is a comment
[section 1]
variable 1 = value 1  ; and another comment
variable 2 = value 2</pre> </dd> 
 

</dl> <h3>Network parameters</h3>
<p>Network parameters are all in the <b>[network]</b> section:</p>
<dl> 
 
<dd> <pre>[network]
  # TCP ports for HTTP will be automatically allocated in the
  # following range
  http-min-port = 60000
  http-max-port = 65535
  # Enable or disable DNS-SD advertisement
  dns-sd = enable      # enable | disable
  # Network interface to use. Set to `all` if you want to expose you
  # printer to the local network. This way you can share your printer
  # with other computers in the network, as well as with iOS and
  # Android devices.
  interface = loopback # all | loopback
  # Enable or disable IPv6
  ipv6 = enable        # enable | disable</pre> </dd> 
 

</dl> <h3>Authentication</h3>
<p>By default, <b>ipp-usb</b> exposes locally connected USB printer to all users of the system.</p>
<p>Though this is reasonable behavior in most cases, when computer and printer are both in personal use, for bigger installation this approach can be too simple and primitive.</p>
<p><b>ipp-usb</b> provides a mechanism, which allows to control local clients access based on UID the client program runs under.</p>
<p>Please note, this mechanism will not work for remote connections (disabled by default but supported). Authentication of remote users requires some different mechanism, which is under consideration but is not yet implemented.</p>
<p>Note also, this mechanism may or may not work in containerized installation (i.e., snap, flatpak and similar). The container namespace may be isolated from the system and/or user's namespaces, so even for local clients the UID as seen by the <b>ipp-usb</b> may be different from the system-wide UID.</p>
<p>Authentication parameters are all in the [auth uid] section:</p>
<dl> 
 
<dd> <pre># Local user authentication by UID/GID
[auth uid]
  # Syntax:
  #     operations = users
  #
  # Operations are comma-separated list of following operations:
  #     all    - all operations
  #     config - configuration web-console
  #     fax    - faxing
  #     print  - printing
  #     scan   - scanning
  #
  # Users have the following suntax:
  #     user   - user name
  #     @group - all users that belongs to the group
  #
  # Users and groups may be specified either by names or by
  # numbers. &quot;*&quot; means any
  #
  # Note, if user/group is not known in the context of request
  # (for example, in the case of non-local network connection),
  # &quot;*&quot; used for matching, which will only match wildcard
  # rules.
  #
  # User/group names are resolved at the moment of request
  # processing (and cached for a couple of seconds), so running
  # daemon will see changes to the /etc/passwd and /etc/group
  #
  # Examples:
  #     fax, print = lp, @lp   # Allow CUPS to do its work
  #     scan       = *         # Allow any user to scan
  #     config     = @wheel    # Only wheel group members can do that
  all = *</pre> </dd> 
 

</dl> <h3>Logging configuration</h3>
<p>Logging parameters are all in the <b>[logging]</b> section:</p>
<dl> 
 
<dd> <pre>[logging]
  # device-log  - what logs are generated per device
  # main-log    - what common logs are generated
  # console-log - what of generated logs goes to console
  #
  # parameter contains a comma-separated list of
  # the following keywords:
  #   error     - error messages
  #   info      - informative messages
  #   debug     - debug messages
  #   trace-ipp, trace-escl, trace-http - very detailed
  #               per-protocol traces
  #   trace-usb - hex dump of all USB traffic
  #   all       - all logs
  #   trace-all - alias to all
  #
  # Note, trace-* implies debug, debug implies info, info implies
  # error
  device-log    = all
  main-log      = debug
  console-log   = debug
  # Log rotation parameters:
  #   log-file-size    - max log file before rotation. Use suffix
  #                      M for megabytes or K for kilobytes
  #   log-backup-files - how many backup files to preserve during
  #                      rotation
  #
  max-file-size    = 256K
  max-backup-files = 5
  # Enable or disable ANSI colors on console
  console-color = enable # enable | disable
  # ipp-usb queries IPP printer attributes at the initialization time
  # for its own purposes and writes received attributes to the log.
  # By default, only necessary attributes are requested from device.
  #
  # If this parameter is set to true, all printer attributes will
  # be requested. Normally, it only affects the logging. However,
  # some enterprise-level HP printers returns such huge amount of
  # data and do it so slowly, so it can cause initialization timeout.
  # This is why this feature is not enabled by default
  get-all-printer-attrs = false # false | true</pre> </dd> 
 

</dl> <h3>Quirks</h3>
<p>Some devices, due to their firmware bugs, require special handling, called device-specific <b>quirks</b>. <b>ipp-usb</b> loads quirks from the <b>/usr/share/ipp-usb/quirks/*.conf</b> files and from the <b>/etc/ipp-usb/quirks/*.conf</b> files. The <b>/etc/ipp-usb/quirks</b> directory is for system quirks overrides or admin changes. These files have .INI-file syntax with the content that looks like this:</p>
<dl> 
 
<dd> <pre># Various HP printers - match by bame
[HP LaserJet MFP M28-M31]
  http-connection = keep-alive
[HP OfficeJet Pro 8730]
  http-connection = close
[HP Inc. HP Laser MFP 135a]
  blacklist = true
# Xerox B210. Match by HWID, as model name is not reliable
# before reset.
[0924:42ea]
  mfg        = Xerox
  model      = B210
  init-reset = hard
# Default configuration
[*]
  http-connection = &quot;&quot;</pre> </dd> 
 

</dl>
<p>Section name defines the device (or group of devices) quirks are applied to, and section body contains the applied quirks.</p>
<p>For each discovered device, quirks are searched by the USB HWID (Vendor:Product, in hex) and by the model name.</p>
<p>Section names may contain wildcards:</p>
<dl> 
 
<dd> <pre>`[HP OfficeJet Pro 8730]` - match the &quot;HP OfficeJet Pro 8730&quot; device
`[HP OfficeJet *]`        - match all models with name started with
                            the &quot;HP OfficeJet&quot; prefix.
`[0924:42ea]`             - match the device with the USB HWID 0924:42ea
`[0924:*]`                - match all devices with the Vendor ID equal
                            to 0924 (this ID owned by Xerox).</pre> </dd> 
 

</dl>
<p>Model names may contain glob-style wildcards: <b>*</b> that matches any sequence of characters and <b>?</b> , that matches any single character. To match one of these characters (<b>*</b> and <b>?</b>) literally, use backslash as escape.</p>
<p>HWID sections may only contain a <b>*</b> wildcard in a place of the Product ID.</p>
<p>Note, the simplest way to guess the exact model name for the particular device is to use <b>ipp-usb check</b> command, which prints a list of all connected devices. To obtain list if USB HWIDs, use the <b>lsusb</b> command.</p>
<p>If some parameter found in multiple matching sections, <b>ipp-usb</b> follows the principle: most specific match wins.</p>
<p>To be more precise, the following prioritization algorithm is used:</p>
<ul> <li>The exact HWID (non-wildcard, i.e., <b>[0924:42ea]</b>) considered the most specific.</li> <li>The next candidates are model name match with at least one matched non-wildcard character. If there are multiple model name matches, amount of non-wildcard matched characters is counted, and the longer match wins.</li> <li>The next candidate is the wildcard HWID match (i.e., <b>[0924:*]</b>).</li> <li>And the least specific is the all-wildcard model name match (i.e., <b>[*]</b>).</li>
</ul>
<dl> 
 

</dl>
<p>In a case of multiple matches even after applying this algorithm, the first definition wins. Files are loaded in alphabetical order, sections read sequentially</p>
<p>In another words, non-wildcard HWID match considered most specific, model name matches are ranked by the amount of non-wildcard matched characters, and wildcard HWID match considered less specific as any of above, because it can only be applied to all devices of the particular vendor, and the least specific is the all-wildcard model name match, used to specify defaults.</p>
<p>Please notice that HWID-matched quirks are loaded early and may cause some actions to be performed before the model-name matched quirks are loaded and applied, and the model-name matched quirks cannot withdraw these early performed actions. It happens because some printers cannot reliably report their model name before appropriate actions is applied. It is related to the following quirks:</p>
<ul> <li><b>blacklist = true</b>. Model-name quirks will not be loaded if device is blacklisted by HWID.</li> <li><b>init-reset = hard</b>. Reset will be issued, even if model-name matched quirk has a different setting.</li> <li><b>mfg = name</b> and <b>model = name</b>. These parameters are only available for the HWID quirks and override identification information, provided by the device, when searching quirks by the model name.</li>
</ul>
<dl> 
 

</dl>
<p>The following parameters are defined:</p>
<ul> <li><b>blacklist = true | false</b> <br/> If <b>true</b>, the matching device is ignored by the <b>ipp-usb</b></li> <li><b>buggy-ipp-responses = reject | allow | sanitize</b> <br/> Some devices send buggy (malformed) IPP responses that violate IPP specification. <b>ipp-usb</b> may <b>reject</b> these responses (so <b>ipp-usb</b> initialization will fail), <b>allow</b> them (<b>ipp-usb</b> initialization will succeed, but CUPS needs to accept them as well) or <b>sanitize</b> them (fix IPP specs violations).</li> <li><b>disable-fax = true | false</b> <br/> If <b>true</b>, the matching device's fax capability is ignored.</li> <li><b>http-XXX = YYY</b> <br/> Set XXX header of the HTTP requests forwarded to device to YYY. If YYY is empty string, XXX header is removed.</li> <li><b>ignore-ipp-status = true | false</b> <br/> If <b>true</b>, IPP status of IPP requests sent by the <b>ipp-usb</b> by itself will be ignored. This quirk is useful, when device correctly handles IPP request but returned status is not reliable. Affects only <b>ipp-usb</b> initialization.</li> <li><b>init-delay = DELAY</b> <br/> Delay, between device is opened and, optionally, reset, and the first request is sent to device.</li> <li><b>init-retry-partial = true | false</b> <br/> Retry the initialization in case only part of the device's functions have been initialized, instead of continuing to operate with incomplete functionality.</li>
</ul>
<dl> 
 
<dd>It can be useful if the device takes a long time to fully initialize. During this period, some components may respond normally while others are still initializing. For example, the device may quickly report its scanning capabilities shortly after startup, while its printing functionality may take several minutes to become operational.</dd> 
 
<dd>Some enterprise-level HP printers are known to have this problem.</dd>
</dl>
<ul> <li><b>init-reset = none | soft | hard</b> <br/> How to reset device during initialization. Default is <b>none</b></li> <li><b>init-timeout = DELAY</b> <br/> Timeout for HTTP requests send by the <b>ipp-usb</b> during initialization.</li> <li><b>mfg = name</b> <br/> Overrides the USB manufacturer (vendor) name. This quirk can only be used in the HWID section and affects searching quirks by model name.</li> <li><b>model = name</b> <br/> Overrides the USB model (product) name. This quirk can only be used in the HWID section and affects searching quirks by model name.</li> <li><b>request-delay = DELAY</b> <br/> Delay between subsequent HTTP requests, sent to device (this is not the same as <b>usb-send-delay</b>, which inserts delays between each subsequent USB send-to-device requests).</li> <li><b>usb-max-interfaces = N</b> <br/> Don't use more that N USB interfaces, even if more is available.</li> <li><b>usb-send-delay = DELAY</b> <br/> Delay between low-level USB send-to-device requests (this is not the same as <b>request-delay</b>, which inserts delays between the whole HTTP-level requests).</li> <li><b>usb-send-delay-threshold = N</b> <br/> <b>usb-send-delay</b> only applied if USB send-to-device request size exceeds this threshold.</li> <li><b>zlp-recv-hack = true | false</b> <br/> Some enterprise-level HP devices, during the initialization phase (which can last several minutes), may respond with an HTTP 503 status or similar, which is expected. However, the response body may be truncated (typically, the terminating '\n' is lost). In such cases, <b>ipp-usb</b> will wait indefinitely for a response to maintain synchronization with the device.</li>
</ul>
<dl> 
 
<dd>At the same time, these devices send a zero-length UDP packet at the end of the truncated output. If the <b>zlp-recv-hack</b> quirk is enabled, when ipp-usb receives a zero-length packet from the USB followed by a receive timeout, it interprets this combination of events as a valid termination of the response body. It works only at the initialization time and doesn't affect futher operations.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b>zlp-send = true | false</b> <br/> Terminate outgoing transfers that a multiple of the endpoint's packet size win an extra zero length packet.</dd>
</dl>
<p>The DELAY parameter can be specified either as an unsigned integer (in milliseconds) or as a sequence of decimal numbers with an optional fraction and a unit suffix, such as &quot;300ms,&quot; &quot;0.5s,&quot; or &quot;2m30s.&quot; Valid time units are &quot;ns,&quot; &quot;us&quot; (or &quot;µs&quot;), &quot;ms&quot; &quot;s&quot; &quot;m&quot; and &quot;h&quot;</p>
<p>If you found out about your device that it needs a quirk to work properly or it does not work with <b>ipp-usb</b> at all, although it provides IPP-over-USB interface, please report the issue at https://github.com/OpenPrinting/ipp-usb. It will let us to update our collection of quirks, so helping other owners of such a device.</p> <h2>FILES</h2>
<ul> <li><b>/etc/ipp-usb/ipp-usb.conf</b>: the daemon configuration file</li> <li><b>/var/log/ipp-usb/main.log</b>: the main log file</li> <li><b>/var/log/ipp-usb/&lt;DEVICE&gt;.log</b>: per-device log files</li> <li><b>/var/ipp-usb/dev/&lt;DEVICE&gt;.state</b>: device state (HTTP port allocation, DNS-SD name)</li> <li><b>/var/ipp-usb/lock/ipp-usb.lock</b>: lock file, that helps to prevent multiple copies of daemon to run simultaneously</li> <li><b>/var/ipp-usb/ctrl</b>: <b>ipp-usb</b> control socket. Currently only used to obtain the per-device status (printed by <b>ipp-usb status</b>), but its functionality may be extended in a future</li> <li><b>/usr/share/ipp-usb/quirks/*.conf</b>: device-specific quirks (see above)</li> <li><b>/etc/ipp-usb/quirks/*.conf</b>: device-specific quirks defined by sysadmin (see above)</li>
</ul>
<dl> 
 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) by Alexander Pevzner (pzz@apevzner.com, pzz@pzz.msk.ru) <br/> All rights reserved.</p>
<p>This program is licensed under 2-Clause BSD license. See LICENSE file for details.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cups/">cups</a>(1)</b></p>

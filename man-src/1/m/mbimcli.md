---

title: "mbimcli(1)"
name: "mbimcli"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mbimcli/"
description: "mbimcli – Control MBIM devices"
---

<p>mbimcli – Control MBIM devices</p> <h2>DESCRIPTION</h2> <h3>Usage:</h3>
<dl> 
 
<dd>mbimcli [OPTION???] - Control MBIM devices</dd>
</dl> <h3>Help Options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options</dd> 
<dt><b>--help-all</b></dt> 
<dd>Show all help options</dd> 
<dt><b>--help-basic-connect</b></dt> 
<dd>Show Basic Connect Service options</dd> 
<dt><b>--help-phonebook</b></dt> 
<dd>Show Phonebook Service options</dd> 
<dt><b>--help-dss</b></dt> 
<dd>Show Device Service Stream options</dd> 
<dt><b>--help-ms-firmware-id</b></dt> 
<dd>Show Microsoft Firmware ID Service options</dd> 
<dt><b>--help-ms-host-shutdown</b></dt> 
<dd>Show Microsoft Host Shutdown Service options</dd> 
<dt><b>--help-ms-sar</b></dt> 
<dd>Show Microsoft SAR Service options</dd> 
<dt><b>--help-atds</b></dt> 
<dd>Show AT&amp;T Device Service options</dd> 
<dt><b>--help-intel-firmware-update</b></dt> 
<dd>Show Intel Firmware Update Service options</dd> 
<dt><b>--help-ms-basic-connect-extensions</b></dt> 
<dd>Show Microsoft Basic Connect Extensions Service options</dd> 
<dt><b>--help-quectel</b></dt> 
<dd>Show Quectel Service options</dd> 
<dt><b>--help-link-management</b></dt> 
<dd>Show link management specific options</dd> 
<dt><b>--help-intel-thermal-rf</b></dt> 
<dd>Show Intel Thermal RF Service options</dd> 
<dt><b>--help-ms-voice-extensions</b></dt> 
<dd>Show Microsoft Voice Extensions Service options</dd> 
<dt><b>--help-ms-uicc-low-level-access</b></dt> 
<dd>Show Microsoft UICC Low Level Access Service options</dd> 
<dt><b>--help-intel-mutual-authentication</b></dt> 
<dd>Show Intel mutual authentication Service options</dd> 
<dt><b>--help-intel-tools</b></dt> 
<dd>Show Intel 5G tools options</dd> 
<dt><b>--help-google</b></dt> 
<dd>Show Google Service options</dd> 
<dt><b>--help-fibocom</b></dt> 
<dd>Show Fibocom Service options</dd> 
<dt><b>--help-sms</b></dt> 
<dd>Show SMS service options</dd> 
<dt><b>--help-compal</b></dt> 
<dd>Show Compal Service options</dd> 
<dt><b>--help-intel-at-tunnel</b></dt> 
<dd>Show Intel AT Tunnel Service options</dd>
</dl> <h3>Basic Connect options:</h3>
<dl> 
<dt><b>--query-device-caps</b></dt> 
<dd>Query device capabilities</dd> 
<dt><b>--query-subscriber-ready-status</b></dt> 
<dd>Query subscriber ready status</dd> 
<dt><b>--query-radio-state</b></dt> 
<dd>Query radio state</dd> 
<dt><b>--set-radio-state</b>=<i>[</i>(on|off)]</dt> 
<dd>Set radio state</dd> 
<dt><b>--query-device-services</b></dt> 
<dd>Query device services</dd> 
<dt><b>--query-pin-state</b></dt> 
<dd>Query PIN state</dd> 
<dt><b>--enter-pin</b>=<i>[</i>(PIN type),(current PIN)]</dt> 
<dd>Enter PIN (PIN type is optional, defaults to PIN1, allowed options: (pin1,network-pin,network-subset-pin,service-provider-pin,corporate-pin)</dd> 
<dt><b>--change-pin</b>=<i>[</i>(current PIN),(new PIN)]</dt> 
<dd>Change PIN</dd> 
<dt><b>--enable-pin</b>=<i>[</i>(current PIN)]</dt> 
<dd>Enable PIN</dd> 
<dt><b>--disable-pin</b>=<i>[</i>(PIN type),(current PIN)]</dt> 
<dd>Disable PIN (PIN type is optional, see enter-pin for details)</dd> 
<dt><b>--enter-puk</b>=<i>[</i>(PUK type),(PUK),(new PIN)]</dt> 
<dd>Enter PUK (PUK type is optional, defaults to PUK1, allowed options: (puk1,network-puk,network-subset-puk,service-provider-puk,corporate-puk)</dd> 
<dt><b>--query-pin-list</b></dt> 
<dd>Query PIN list</dd> 
<dt><b>--query-home-provider</b></dt> 
<dd>Query home provider</dd> 
<dt><b>--query-preferred-providers</b></dt> 
<dd>Query preferred providers</dd> 
<dt><b>--query-visible-providers</b></dt> 
<dd>Query visible providers</dd> 
<dt><b>--query-register-state</b></dt> 
<dd>Query register state</dd> 
<dt><b>--set-register-state</b>=<i>[</i>&quot;key=value,...&quot;]</dt> 
<dd>Set basic register settings (allowed keys: action, provider-id, data-class)</dd> 
<dt><b>--query-signal-state</b></dt> 
<dd>Query signal state</dd> 
<dt><b>--query-packet-service-state</b></dt> 
<dd>Query packet service state</dd> 
<dt><b>--attach-packet-service</b></dt> 
<dd>Attach to the packet service</dd> 
<dt><b>--detach-packet-service</b></dt> 
<dd>Detach from the packet service</dd> 
<dt><b>--query-connection-state</b>=<i>[SessionID]</i></dt> 
<dd>Query connection state (SessionID is optional, defaults to 0)</dd> 
<dt><b>--connect</b>=<i>[</i>&quot;key=value,...&quot;]</dt> 
<dd>Connect (allowed keys: session-id, access-string, ip-type, auth, username, password, compression, context-type)</dd> 
<dt><b>--query-ip-configuration</b>=<i>[SessionID]</i></dt> 
<dd>Query IP configuration (SessionID is optional, defaults to 0)</dd> 
<dt><b>--disconnect</b>=<i>[SessionID]</i></dt> 
<dd>Disconnect (SessionID is optional, defaults to 0)</dd> 
<dt><b>--query-packet-statistics</b></dt> 
<dd>Query packet statistics</dd> 
<dt><b>--query-ip-packet-filters</b>=<i>[SessionID]</i></dt> 
<dd>Query IP packet filters (SessionID is optional, defaults to 0)</dd> 
<dt><b>--set-ip-packet-filters</b>=<i>[</i>&quot;key=value,...&quot;]</dt> 
<dd>Set IP packet filters (allowed keys: session-id, packet-filter, packet-mask, filter-id)</dd> 
<dt><b>--query-provisioned-contexts</b></dt> 
<dd>Query provisioned contexts</dd> 
<dt><b>--set-provisioned-contexts</b>=<i>[</i>&quot;key=value,...&quot;]</dt> 
<dd>Set provisioned contexts (allowed keys: context-id, context-type, auth, compression, username, password, access-string, provider-id)</dd> 
<dt><b>--set-signal-state</b>=<i>[</i>&quot;key=value,...&quot;]</dt> 
<dd>Set signal state (allowed keys: signal-strength-interval, rssi-threshold, error-rate-threshold)</dd> 
<dt><b>--set-network-idle-hint</b>=<i>[</i>(enabled|disabled)]</dt> 
<dd>Set network idle hint</dd> 
<dt><b>--query-network-idle-hint</b></dt> 
<dd>Query network idle hint</dd> 
<dt><b>--set-emergency-mode</b>=<i>[</i>(on|off)]</dt> 
<dd>Set emergency mode</dd> 
<dt><b>--query-emergency-mode</b></dt> 
<dd>Query emergency mode</dd> 
<dt><b>--set-service-activation</b>=<i>[Data]</i></dt> 
<dd>Set service activation</dd>
</dl> <h3>Phonebook options:</h3>
<dl> 
<dt><b>--phonebook-query-configuration</b></dt> 
<dd>Query the phonebook configuration</dd> 
<dt><b>--phonebook-read</b>=<i>[</i>(Phonebook index)]</dt> 
<dd>Read phonebook entry with given index</dd> 
<dt><b>--phonebook-read-all</b></dt> 
<dd>Read all phonebook entries</dd> 
<dt><b>--phonebook-write</b>=<i>[</i>(Name),(Number)[,(Index)]]</dt> 
<dd>Add new phonebook entry or update an existing one</dd> 
<dt><b>--phonebook-delete</b>=<i>[</i>(Phonebook index)]</dt> 
<dd>Delete phonebook entry with given index</dd> 
<dt><b>--phonebook-delete-all</b></dt> 
<dd>Delete all phonebook entries</dd>
</dl> <h3>Device Service Stream options:</h3>
<dl> 
<dt><b>--dss-connect</b>=<i>[</i>(UUID),(Session ID)]</dt> 
<dd>Connect DSS session</dd> 
<dt><b>--dss-disconnect</b>=<i>[</i>(UUID),(Session ID)]</dt> 
<dd>Disconnect DSS session</dd>
</dl> <h3>Microsoft Firmware ID options:</h3>
<dl> 
<dt><b>--ms-query-firmware-id</b></dt> 
<dd>Query firmware ID</dd>
</dl> <h3>Microsoft Host Shutdown options:</h3>
<dl> 
<dt><b>--ms-notify-host-shutdown</b></dt> 
<dd>Notify that host is shutting down</dd>
</dl> <h3>Microsoft SAR options:</h3>
<dl> 
<dt><b>--ms-set-sar-config</b>=<i>[</i>(device|os),(enabled|disabled)[,[{antenna_index,backoff_index}...]]]</dt> 
<dd>Set SAR config</dd> 
<dt><b>--ms-query-sar-config</b></dt> 
<dd>Query SAR config</dd> 
<dt><b>--ms-set-transmission-status</b>=<i>[</i>(enabled|disabled),(timer)]</dt> 
<dd>Set transmission status and hysteresis timer (in seconds)</dd> 
<dt><b>--ms-query-transmission-status</b></dt> 
<dd>Query transmission status</dd>
</dl> <h3>AT&amp;T Device Service options:</h3>
<dl> 
<dt><b>--atds-query-signal</b></dt> 
<dd>Query signal info</dd> 
<dt><b>--atds-query-location</b></dt> 
<dd>Query cell location</dd> 
<dt><b>--atds-query-operators</b></dt> 
<dd>Query operators</dd> 
<dt><b>--atds-query-rat</b></dt> 
<dd>Query Radio Access Technology</dd>
</dl> <h3>Intel Firmware Update Service options:</h3>
<dl> 
<dt><b>--intel-modem-reboot</b>=<i>[</i>(Boot Mode),(Timeout)]</dt> 
<dd>Reboot modem. Boot mode and timeout arguments only required if MBIMEx &gt;= 2.0.</dd>
</dl> <h3>Microsoft Basic Connect Extensions options:</h3>
<dl> 
<dt><b>--ms-query-pco</b>=<i>[SessionID]</i></dt> 
<dd>Query PCO value (SessionID is optional, defaults to 0)</dd> 
<dt><b>--ms-query-lte-attach-configuration</b></dt> 
<dd>Query LTE attach configuration</dd> 
<dt><b>--ms-set-lte-attach-configuration</b>=<i>[</i>(default|restore-factory)[,&quot;key=value,...&quot;[/&quot;key=value,...&quot;[/&quot;key=value,...&quot;]]]</dt> 
<dd>Set LTE attach configurations (groups separated by '/' if more than one, with allowed-keys: ip-type, roaming-control, source, access-string, username, password, compression, auth)</dd> 
<dt><b>--ms-query-lte-attach-info</b></dt> 
<dd>Query LTE attach status information</dd> 
<dt><b>--ms-query-sys-caps</b></dt> 
<dd>Query system capabilities</dd> 
<dt><b>--ms-query-device-caps</b></dt> 
<dd>Query device capabilities</dd> 
<dt><b>--ms-query-slot-info-status</b>=<i>[SlotIndex]</i></dt> 
<dd>Query slot information status</dd> 
<dt><b>--ms-set-device-slot-mappings</b>=<i>[</i>(SlotIndex)[,(SlotIndex)[,...]]]</dt> 
<dd>Set device slot mappings for each executor</dd> 
<dt><b>--ms-query-device-slot-mappings</b></dt> 
<dd>Query device slot mappings</dd> 
<dt><b>--ms-query-location-info-status</b></dt> 
<dd>Query location info status</dd> 
<dt><b>--ms-set-provisioned-contexts</b>=<i>[</i>&quot;key=value,...&quot;]</dt> 
<dd>Set provisioned contexts (allowed keys: operation, context-type, ip-type, state, roaming-control, media-type, source, auth, compression, username, password, access-string)</dd> 
<dt><b>--ms-query-provisioned-contexts</b></dt> 
<dd>Query provisioned contexts</dd> 
<dt><b>--ms-query-base-stations-info</b></dt> 
<dd>Query base stations info</dd> 
<dt><b>--ms-device-reset</b></dt> 
<dd>Reset device</dd> 
<dt><b>--ms-query-version</b>=<i>[</i>(MBIM version),(MBIM extended version)]</dt> 
<dd>Exchange supported version information. Since MBIMEx v2.0.</dd> 
<dt><b>--ms-query-registration-parameters</b></dt> 
<dd>Query registration parameters. Since MBIMEx v3.0.</dd> 
<dt><b>--ms-set-registration-parameters</b>=<i>[</i>&quot;key=value,...&quot;]</dt> 
<dd>Set registration parameters (required keys: mico-mode, drx-cycle, ladn-info, default-pdu-activation-hint, re-register-if-needed). Since MBIMEx v3.0.</dd> 
<dt><b>--ms-query-modem-configuration</b></dt> 
<dd>Query modem configuration. Since MBIMEx v3.0.</dd> 
<dt><b>--ms-query-wake-reason</b></dt> 
<dd>Query wake reason. Since MBIMEx v3.0.</dd>
</dl> <h3>Quectel options:</h3>
<dl> 
<dt><b>--quectel-query-radio-state</b></dt> 
<dd>Query radio state</dd> 
<dt><b>--quectel-set-radio-state</b>=<i>[</i>(on)]</dt> 
<dd>Set radio state</dd> 
<dt><b>--quectel-set-command</b>=<i>[</i>(Command type),(&quot;Command&quot;)]</dt> 
<dd>Send command to module (Command type is optional, defaults to AT, allowed options: (at, system)</dd>
</dl> <h3>Link management options:</h3>
<dl> 
<dt><b>--link-list</b>=<i>[IFACE]</i></dt> 
<dd>List links created from a given interface</dd> 
<dt><b>--link-add</b>=<i>[iface=IFACE</i>,prefix=PREFIX[,session-id=N]]</dt> 
<dd>Create new network interface link</dd> 
<dt><b>--link-delete</b>=<i>IFACE</i></dt> 
<dd>Delete a given network interface link</dd> 
<dt><b>--link-delete-all</b>=<i>[IFACE]</i></dt> 
<dd>Delete all network interface links from the given interface</dd>
</dl> <h3>Intel Thermal RF Service options:</h3>
<dl> 
<dt><b>--intel-query-rfim</b></dt> 
<dd>Query RFIM frequency information</dd> 
<dt><b>--intel-set-rfim</b>=<i>[</i>(on|off)]</dt> 
<dd>Enable or disable RFIM (disabled by default)</dd>
</dl> <h3>Microsoft Voice Extensions Service options:</h3>
<dl> 
<dt><b>--ms-query-nitz</b></dt> 
<dd>Query network identity and time zone</dd>
</dl> <h3>Microsoft UICC Low Level Access Service options:</h3>
<dl> 
<dt><b>--ms-query-uicc-application-list</b></dt> 
<dd>Query UICC application list</dd> 
<dt><b>--ms-query-uicc-file-status</b>=<i>[</i>&quot;key=value,...&quot;]</dt> 
<dd>Query UICC file status (allowed keys: application-id, file-path)</dd> 
<dt><b>--ms-query-uicc-read-binary</b>=<i>[</i>&quot;key=value,...&quot;]</dt> 
<dd>Read UICC binary file (allowed keys: application-id, file-path, read-offset, read-size, local-pin and data)</dd> 
<dt><b>--ms-query-uicc-read-record</b>=<i>[</i>&quot;key=value,...&quot;]</dt> 
<dd>Read UICC record file (allowed keys: application-id, file-path, record-number, local-pin and data)</dd> 
<dt><b>--ms-set-uicc-open-channel</b>=<i>[</i>&quot;key=value,...&quot;]</dt> 
<dd>Set UICC open channel (allowed keys: application-id, selectp2arg, channel-group)</dd> 
<dt><b>--ms-set-uicc-close-channel</b>=<i>[</i>&quot;key=value,...&quot;]</dt> 
<dd>Set UICC close channel (allowed keys: channel, channel-group)</dd> 
<dt><b>--ms-query-uicc-atr</b></dt> 
<dd>Query UICC atr</dd> 
<dt><b>--ms-set-uicc-apdu</b>=<i>[</i>&quot;key=value,...&quot;]</dt> 
<dd>Set UICC apdu (allowed keys: channel, secure-message, classbyte-type, command)</dd> 
<dt><b>--ms-set-uicc-reset</b>=<i>[</i>(Pass Through Action)]</dt> 
<dd>Set UICC reset</dd> 
<dt><b>--ms-query-uicc-reset</b></dt> 
<dd>Query UICC reset</dd> 
<dt><b>--ms-set-uicc-terminal-capability</b>=<i>[</i>&quot;key=value,...&quot;]</dt> 
<dd>Set UICC terminal capability (allowed keys: terminal-capability)</dd> 
<dt><b>--ms-query-uicc-terminal-capability</b></dt> 
<dd>Query UICC terminal capability</dd>
</dl> <h3>Intel mutual authentication Service options:</h3>
<dl> 
<dt><b>--intel-query-fcc-lock</b></dt> 
<dd>Query FCC lock information</dd> 
<dt><b>--intel-set-fcc-lock</b>=<i>[</i>(ResponsePresent),(Response)]</dt> 
<dd>Set FCC lock information</dd>
</dl>
<p>Intel 5G tools options</p>
<dl> 
<dt><b>--intel-set-trace-config</b>=<i>[</i>(TraceCmd)|(TraceValue)]</dt> 
<dd>Set trace configuration</dd> 
<dt><b>--intel-query-trace-config</b>=<i>[</i>(TraceCmd)]</dt> 
<dd>Query trace configuration</dd>
</dl> <h3>Google options:</h3>
<dl> 
<dt><b>--google-set-carrier-lock</b>=<i>[</i>(Data)]</dt> 
<dd>Set Google Carrier Lock</dd> 
<dt><b>--google-query-carrier-lock</b></dt> 
<dd>Query Google Carrier Lock</dd>
</dl> <h3>FIbocom options:</h3>
<dl> 
<dt><b>--fibocom-set-at-command=</b>&quot;&lt;AT command&gt;&quot;</dt> 
<dd>send AT command to modem, and receive AT response</dd>
</dl> <h3>Simple message service options:</h3>
<dl> 
<dt><b>--sms-query-configuration</b></dt> 
<dd>Query SMS configuration</dd> 
<dt><b>--sms-query-message-store-status</b></dt> 
<dd>Query SMS message store status</dd> 
<dt><b>--sms-delete</b>=<i>[</i>(all|new|old|sent|draft|index=N)]</dt> 
<dd>Delete all SMS matching a given filter</dd> 
<dt><b>--sms-read</b>=<i>[</i>(all|new|old|sent|draft|index=N)]</dt> 
<dd>Read all SMS matching a given filter</dd>
</dl> <h3>Compal options:</h3>
<dl> 
<dt><b>--compal-query-at-command=</b>&quot;&lt;AT command&gt;&quot;</dt> 
<dd>send AT command to modem, and receive AT response</dd>
</dl> <h3>Intel AT Tunnel options:</h3>
<dl> 
<dt><b>--intel-at-tunnel-set-at-command=</b>&quot;&lt;AT command&gt;&quot;</dt> 
<dd>send AT command to modem, and receive AT response</dd>
</dl> <h3>Application Options:</h3>
<dl> 
<dt><b>-d</b>, <b>--device</b>=<i>[PATH]</i></dt> 
<dd>Specify device path</dd> 
<dt><b>-p</b>, <b>--device-open-proxy</b></dt> 
<dd>Request to use the 'mbim-proxy' proxy</dd> 
<dt><b>--device-open-ms-mbimex-v2</b></dt> 
<dd>Request to enable Microsoft MBIMEx v2.0 support</dd> 
<dt><b>--device-open-ms-mbimex-v3</b></dt> 
<dd>Request to enable Microsoft MBIMEx v3.0 support</dd> 
<dt><b>--no-open</b>=<i>[Transaction</i> ID]</dt> 
<dd>Do not explicitly open the MBIM device before running the command</dd> 
<dt><b>--no-close</b></dt> 
<dd>Do not close the MBIM device after running the command</dd> 
<dt><b>--noop</b></dt> 
<dd>Don't run any command</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Run action with verbose logs, including the debug ones</dd> 
<dt><b>--verbose-full</b></dt> 
<dd>Run action with verbose logs, including the debug ones and personal info</dd> 
<dt><b>--silent</b></dt> 
<dd>Run action with no logs; not even the error/warning ones</dd> 
<dt><b>--printable</b>=<i>[</i>(Data)]</dt> 
<dd>Get the printable info of the given hex encoded MBIM message</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2013-2023 Aleksander Morgado License GPLv2+: GNU GPL version 2 or later &lt;http://gnu.org/licenses/gpl-2.0.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>mbimcli</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>mbimcli</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info mbimcli</b></dd>
</dl>
<p>should give you access to the complete manual.</p>

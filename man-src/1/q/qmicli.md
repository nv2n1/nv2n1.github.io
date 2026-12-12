---

title: "qmicli(1)"
name: "qmicli"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qmicli/"
description: "qmicli – Control QMI devices"
---

<p> qmicli &#8211; Control QMI devices</p>
<h2>DESCRIPTION</h2>
<h3>Usage:</h3>
<dl>
<dd> lt-qmicli [OPTION&#8230;] &#8211; Control QMI devices</dd></dl>
<h3>Help Options:</h3>
<dl>
<dt><code>-h</code>, <code>--help</code></dt>
<dd> Show help options</dd>
<dt><code>--help-all</code></dt>
<dd> Show all help options</dd>
<dt><code>--help-dms</code></dt>
<dd> Show Device Management Service options</dd>
<dt><code>--help-nas</code></dt>
<dd> Show Network Access Service options</dd>
<dt><code>--help-wds</code></dt>
<dd> Show Wireless Data Service options</dd>
<dt><code>--help-pbm</code></dt>
<dd> Show Phonebook Management options</dd>
<dt><code>--help-uim</code></dt>
<dd> Show User Identity Module options</dd>
<dt><code>--help-wms</code></dt>
<dd> Show Wireless Messaging Service options</dd>
<dt><code>--help-wda</code></dt>
<dd> Show Wireless Data Administrative options</dd>
<dt><code>--help-voice</code></dt>
<dd> Show Voice Service options</dd></dl>
<p> DMS options</p>
<dl>
<dt><code>--dms-get-ids</code></dt>
<dd> Get IDs</dd>
<dt><code>--dms-get-capabilities</code></dt>
<dd> Get capabilities</dd>
<dt><code>--dms-get-manufacturer</code></dt>
<dd> Get manufacturer</dd>
<dt><code>--dms-get-model</code></dt>
<dd> Get model</dd>
<dt><code>--dms-get-revision</code></dt>
<dd> Get revision</dd>
<dt><code>--dms-get-msisdn</code></dt>
<dd> Get MSISDN</dd>
<dt><code>--dms-get-power-state</code></dt>
<dd> Get power state</dd>
<dt><code>--dms-uim-set-pin-protection</code>=<i>[</i>(PIN|PIN2),(disable|enable),(current PIN)]</dt>
<dd> Set PIN protection in the UIM</dd>
<dt><code>--dms-uim-verify-pin</code>=<i>[</i>(PIN|PIN2),(current PIN)]</dt>
<dd> Verify PIN</dd>
<dt><code>--dms-uim-unblock-pin</code>=<i>[</i>(PIN|PIN2),(PUK),(new PIN)]</dt>
<dd> Unblock PIN</dd>
<dt><code>--dms-uim-change-pin</code>=<i>[</i>(PIN|PIN2),(old PIN),(new PIN)]</dt>
<dd> Change PIN</dd>
<dt><code>--dms-uim-get-pin-status</code></dt>
<dd> Get PIN status</dd>
<dt><code>--dms-uim-get-iccid</code></dt>
<dd> Get ICCID</dd>
<dt><code>--dms-uim-get-imsi</code></dt>
<dd> Get IMSI</dd>
<dt><code>--dms-uim-get-state</code></dt>
<dd> Get UIM State</dd>
<dt><code>--dms-uim-get-ck-status</code>=<i>[</i>(pn|pu|pp|pc|pf)]</dt>
<dd> Get CK Status</dd>
<dt><code>--dms-uim-set-ck-protection</code>=<i>[</i>(pn|pu|pp|pc|pf),(disable),(key)]</dt>
<dd> Disable CK protection</dd>
<dt><code>--dms-uim-unblock-ck</code>=<i>[</i>(pn|pu|pp|pc|pf),(key)]</dt>
<dd> Unblock CK</dd>
<dt><code>--dms-get-hardware-revision</code></dt>
<dd> Get the HW revision</dd>
<dt><code>--dms-get-operating-mode</code></dt>
<dd> Get the device operating mode</dd>
<dt><code>--dms-set-operating-mode</code>=<i>[</i>(Operating mode)]</dt>
<dd> Set the device operating mode</dd>
<dt><code>--dms-get-time</code></dt>
<dd> Get the device time</dd>
<dt><code>--dms-get-prl-version</code></dt>
<dd> Get the PRL version</dd>
<dt><code>--dms-get-activation-state</code></dt>
<dd> Get the state of the service activation</dd>
<dt><code>--dms-activate-automatic</code>=<i>[Activation</i> Code]</dt>
<dd> Request automatic service activation</dd>
<dt><code>--dms-activate-manual</code>=<i>[SPC</i>,SID,MDN,MIN]</dt>
<dd> Request manual service activation</dd>
<dt><code>--dms-get-user-lock-state</code></dt>
<dd> Get the state of the user lock</dd>
<dt><code>--dms-set-user-lock-state</code>=<i>[</i>(disable|enable),(current lock code)]</dt>
<dd> Set the state of the user lock</dd>
<dt><code>--dms-set-user-lock-code</code>=<i>[</i>(old lock code),(new lock code)]</dt>
<dd> Change the user lock code</dd>
<dt><code>--dms-read-user-data</code></dt>
<dd> Read user data</dd>
<dt><code>--dms-write-user-data</code>=<i>[</i>(User data)]</dt>
<dd> Write user data</dd>
<dt><code>--dms-read-eri-file</code></dt>
<dd> Read ERI file</dd>
<dt><code>--dms-restore-factory-defaults</code>=<i>[</i>(Service Programming Code)]</dt>
<dd> Restore factory defaults</dd>
<dt><code>--dms-validate-service-programming-code</code>=<i>[</i>(Service Programming Code)]</dt>
<dd> Validate the Service Programming Code</dd>
<dt><code>--dms-get-band-capabilities</code></dt>
<dd> Get band capabilities</dd>
<dt><code>--dms-get-factory-sku</code></dt>
<dd> Get factory stock keeping unit</dd>
<dt><code>--dms-list-stored-images</code></dt>
<dd> List stored images</dd>
<dt><code>--dms-select-stored-image</code>=<i>[modem</i>#,pri#] where # is the index</dt>
<dd> Select stored image</dd>
<dt><code>--dms-delete-stored-image</code>=<i>[modem</i>#|pri#] where # is the index</dt>
<dd> Delete stored image</dd>
<dt><code>--dms-set-fcc-authentication</code></dt>
<dd> Set FCC authentication</dd>
<dt><code>--dms-get-supported-messages</code></dt>
<dd> Get supported messages</dd>
<dt><code>--dms-reset</code></dt>
<dd> Reset the service state</dd>
<dt><code>--dms-noop</code></dt>
<dd> Just allocate or release a DMS client. Use with `&#8211;client-no-release-cid&#8217; and/or `&#8211;client-cid&#8217;</dd></dl>
<p> NAS options</p>
<dl>
<dt><code>--nas-get-signal-strength</code></dt>
<dd> Get signal strength</dd>
<dt><code>--nas-get-signal-info</code></dt>
<dd> Get signal info</dd>
<dt><code>--nas-get-tx-rx-info</code>=<i>[</i>(Radio Interface)]</dt>
<dd> Get TX/RX info</dd>
<dt><code>--nas-get-home-network</code></dt>
<dd> Get home network</dd>
<dt><code>--nas-get-serving-system</code></dt>
<dd> Get serving system</dd>
<dt><code>--nas-get-system-info</code></dt>
<dd> Get system info</dd>
<dt><code>--nas-get-technology-preference</code></dt>
<dd> Get technology preference</dd>
<dt><code>--nas-get-system-selection-preference</code></dt>
<dd> Get system selection preference</dd>
<dt><code>--nas-set-system-selection-preference</code>=<i>[cdma-1x</i>|cdma-1xevdo|gsm|umts|lte|td-scdma]</dt>
<dd> Set system selection preference</dd>
<dt><code>--nas-network-scan</code></dt>
<dd> Scan networks</dd>
<dt><code>--nas-get-cell-location-info</code></dt>
<dd> Get Cell Location Info</dd>
<dt><code>--nas-force-network-search</code></dt>
<dd> Force network search</dd>
<dt><code>--nas-get-lte-cphy-ca-info</code></dt>
<dd> Get LTE Cphy CA Info</dd>
<dt><code>--nas-get-supported-messages</code></dt>
<dd> Get supported messages</dd>
<dt><code>--nas-reset</code></dt>
<dd> Reset the service state</dd>
<dt><code>--nas-noop</code></dt>
<dd> Just allocate or release a NAS client. Use with `&#8211;client-no-release-cid&#8217; and/or `&#8211;client-cid&#8217;</dd></dl>
<p> WDS options</p>
<dl>
<dt><code>--wds-start-network</code>=<i>[</i>&quot;key=value,&#8230;&quot;]</dt>
<dd> Start network (allowed keys: apn, 3gpp-profile, 3gpp2-profile, auth (PAP|CHAP|BOTH), username, password, autoconnect=yes)</dd>
<dt><code>--wds-follow-network</code></dt>
<dd> Follow the network status until disconnected. Use with `&#8211;wds-start-network&#8217;</dd>
<dt><code>--wds-stop-network</code>=<i>[Packet</i> data handle] OR [disable-autoconnect]</dt>
<dd> Stop network</dd>
<dt><code>--wds-get-current-settings</code></dt>
<dd> Get current settings</dd>
<dt><code>--wds-get-packet-service-status</code></dt>
<dd> Get packet service status</dd>
<dt><code>--wds-get-packet-statistics</code></dt>
<dd> Get packet statistics</dd>
<dt><code>--wds-get-data-bearer-technology</code></dt>
<dd> Get data bearer technology</dd>
<dt><code>--wds-get-current-data-bearer-technology</code></dt>
<dd> Get current data bearer technology</dd>
<dt><code>--wds-get-profile-list</code>=<i>[3gpp</i>|3gpp2]</dt>
<dd> Get profile list</dd>
<dt><code>--wds-get-default-settings</code>=<i>[3gpp</i>|3gpp2]</dt>
<dd> Get default settings</dd>
<dt><code>--wds-get-autoconnect-settings</code></dt>
<dd> Get autoconnect settings</dd>
<dt><code>--wds-set-autoconnect-settings</code>=<i>[</i>(enabled|disabled|paused)[,(roaming-allowed|home-only)]]</dt>
<dd> Set autoconnect settings (roaming settings optional)</dd>
<dt><code>--wds-get-supported-messages</code></dt>
<dd> Get supported messages</dd>
<dt><code>--wds-reset</code></dt>
<dd> Reset the service state</dd>
<dt><code>--wds-noop</code></dt>
<dd> Just allocate or release a WDS client. Use with `&#8211;client-no-release-cid&#8217; and/or `&#8211;client-cid&#8217;</dd></dl>
<p> PBM options</p>
<dl>
<dt><code>--pbm-get-all-capabilities</code></dt>
<dd> Get all phonebook capabilities</dd>
<dt><code>--pbm-noop</code></dt>
<dd> Just allocate or release a PBM client. Use with `&#8211;client-no-release-cid&#8217; and/or `&#8211;client-cid&#8217;</dd></dl>
<p> UIM options</p>
<dl>
<dt><code>--uim-set-pin-protection</code>=<i>[</i>(PIN1|PIN2|UPIN),(disable|enable),(current PIN)]</dt>
<dd> Set PIN protection</dd>
<dt><code>--uim-verify-pin</code>=<i>[</i>(PIN1|PIN2|UPIN),(current PIN)]</dt>
<dd> Verify PIN</dd>
<dt><code>--uim-unblock-pin</code>=<i>[</i>(PIN1|PIN2|UPIN),(PUK),(new PIN)]</dt>
<dd> Unblock PIN</dd>
<dt><code>--uim-change-pin</code>=<i>[</i>(PIN1|PIN2|UPIN),(old PIN),(new PIN)]</dt>
<dd> Change PIN</dd>
<dt><code>--uim-read-transparent</code>=<i>[0xNNNN</i>,0xNNNN,&#8230;]</dt>
<dd> Read a transparent file given the file path</dd>
<dt><code>--uim-get-file-attributes</code>=<i>[0xNNNN</i>,0xNNNN,&#8230;]</dt>
<dd> Get the attributes of a given file</dd>
<dt><code>--uim-get-card-status</code></dt>
<dd> Get card status</dd>
<dt><code>--uim-get-supported-messages</code></dt>
<dd> Get supported messages</dd>
<dt><code>--uim-reset</code></dt>
<dd> Reset the service state</dd>
<dt><code>--uim-noop</code></dt>
<dd> Just allocate or release a UIM client. Use with `&#8211;client-no-release-cid&#8217; and/or `&#8211;client-cid&#8217;</dd></dl>
<p> WMS options</p>
<dl>
<dt><code>--wms-get-supported-messages</code></dt>
<dd> Get supported messages</dd>
<dt><code>--wms-reset</code></dt>
<dd> Reset the service state</dd>
<dt><code>--wms-noop</code></dt>
<dd> Just allocate or release a WMS client. Use with `&#8211;client-no-release-cid&#8217; and/or `&#8211;client-cid&#8217;</dd></dl>
<p> WDA options</p>
<dl>
<dt><code>--wda-set-data-format</code>=<i>[raw-ip</i>|802-3]</dt>
<dd> Set data format</dd>
<dt><code>--wda-get-data-format</code></dt>
<dd> Get data format</dd>
<dt><code>--wda-get-supported-messages</code></dt>
<dd> Get supported messages</dd>
<dt><code>--wda-noop</code></dt>
<dd> Just allocate or release a WDA client. Use with `&#8211;client-no-release-cid&#8217; and/or `&#8211;client-cid&#8217;</dd></dl>
<p> VOICE options</p>
<dl>
<dt><code>--voice-get-config</code></dt>
<dd> Get Voice service configuration</dd>
<dt><code>--voice-get-supported-messages</code></dt>
<dd> Get supported messages</dd>
<dt><code>--voice-noop</code></dt>
<dd> Just allocate or release a VOICE client. Use with `&#8211;client-no-release-cid&#8217; and/or `&#8211;client-cid&#8217;</dd></dl>
<h3>Application Options:</h3>
<dl>
<dt><code>-d</code>, <code>--device</code>=<i>[PATH]</i></dt>
<dd> Specify device path</dd>
<dt><code>-w</code>, <code>--get-wwan-iface</code></dt>
<dd> Get the WWAN iface name associated with this control port</dd>
<dt><code>-e</code>, <code>--get-expected-data-format</code></dt>
<dd> Get the expected data format in the WWAN iface</dd>
<dt><code>-E</code>, <code>--set-expected-data-format</code>=<i>[802-3</i>|raw-ip]</dt>
<dd> Set the expected data format in the WWAN iface</dd>
<dt><code>--get-service-version-info</code></dt>
<dd> Get service version info</dd>
<dt><code>--device-set-instance-id</code>=<i>[Instance</i> ID]</dt>
<dd> Set instance ID</dd>
<dt><code>--device-open-version-info</code></dt>
<dd> Run version info check when opening device</dd>
<dt><code>--device-open-sync</code></dt>
<dd> Run sync operation when opening device</dd>
<dt><code>-p</code>, <code>--device-open-proxy</code></dt>
<dd> Request to use the &#8216;qmi-proxy&#8217; proxy</dd>
<dt><code>--device-open-mbim</code></dt>
<dd> Open an MBIM device with EXT_QMUX support</dd>
<dt><code>--device-open-net</code>=<i>[net-802-3</i>|net-raw-ip|net-qos-header|net-no-qos-header]</dt>
<dd> Open device with specific link protocol and QoS flags</dd>
<dt><code>--client-cid</code>=<i>[CID]</i></dt>
<dd> Use the given CID, don&#8217;t allocate a new one</dd>
<dt><code>--client-no-release-cid</code></dt>
<dd> Do not release the CID when exiting</dd>
<dt><code>-v</code>, <code>--verbose</code></dt>
<dd> Run action with verbose logs, including the debug ones</dd>
<dt><code>--silent</code></dt>
<dd> Run action with no logs; not even the error/warning ones</dd>
<dt><code>-V</code>, <code>--version</code></dt>
<dd> Print version</dd></dl>
<p> qmicli 1.15.0 Copyright &#169; 2015 Aleksander Morgado License GPLv2+: GNU GPL version 2 or later &lt;<a rel="nofollow" href="http://gnu.org/licenses/gpl-2.0.html">http://gnu.org/licenses/gpl-2.0.html</a>&gt; This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
<h2>SEE ALSO</h2>
<p> The full documentation for <code>qmicli</code> is maintained as a Texinfo manual. If the <code>info</code> and <code>qmicli</code> programs are properly installed at your site, the command</p>
<dl>
<dd> <code>info qmicli</code></dd></dl>
<p> should give you access to the complete manual. </p>

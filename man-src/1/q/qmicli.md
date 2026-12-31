---

title: "qmicli(1)"
name: "qmicli"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qmicli/"
description: "qmicli – Control QMI devices"
---

<p>qmicli – Control QMI devices</p> <h2>DESCRIPTION</h2> <h3>Usage:</h3>
<dl> 
 
<dd>qmicli [OPTION???] - Control QMI devices</dd>
</dl> <h3>Help Options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options</dd> 
<dt><b>--help-all</b></dt> 
<dd>Show all help options</dd> 
<dt><b>--help-dms</b></dt> 
<dd>Show Device Management Service options</dd> 
<dt><b>--help-nas</b></dt> 
<dd>Show Network Access Service options</dd> 
<dt><b>--help-wds</b></dt> 
<dd>Show Wireless Data Service options</dd> 
<dt><b>--help-pbm</b></dt> 
<dd>Show Phonebook Management options</dd> 
<dt><b>--help-pdc</b></dt> 
<dd>Show platform device configurations options</dd> 
<dt><b>--help-uim</b></dt> 
<dd>Show User Identity Module options</dd> 
<dt><b>--help-sar</b></dt> 
<dd>Show Specific Absorption Rate options</dd> 
<dt><b>--help-wms</b></dt> 
<dd>Show Wireless Messaging Service options</dd> 
<dt><b>--help-wda</b></dt> 
<dd>Show Wireless Data Administrative options</dd> 
<dt><b>--help-voice</b></dt> 
<dd>Show Voice Service options</dd> 
<dt><b>--help-loc</b></dt> 
<dd>Show location options</dd> 
<dt><b>--help-qos</b></dt> 
<dd>Show Quality of Service options</dd> 
<dt><b>--help-gas</b></dt> 
<dd>Show General Application Service options</dd> 
<dt><b>--help-gms</b></dt> 
<dd>Show General Modem Service options</dd> 
<dt><b>--help-dsd</b></dt> 
<dd>Show Data System Determination options</dd> 
<dt><b>--help-dpm</b></dt> 
<dd>Show Data Port Mapper Service options</dd> 
<dt><b>--help-fox</b></dt> 
<dd>Show Foxconn Modem Service options</dd> 
<dt><b>--help-atr</b></dt> 
<dd>Show AT Relay Service options</dd> 
<dt><b>--help-imsp</b></dt> 
<dd>Show IP Multimedia Subsystem Presence Service options</dd> 
<dt><b>--help-imsa</b></dt> 
<dd>Show IP Multimedia Subsystem Application Service options</dd> 
<dt><b>--help-ims</b></dt> 
<dd>Show IP Multimedia Subsystem Settings Service options</dd> 
<dt><b>--help-link-management</b></dt> 
<dd>Show link management specific options</dd> 
<dt><b>--help-qmiwwan</b></dt> 
<dd>Show qmi_wwan driver specific options</dd>
</dl> <h3>DMS options:</h3>
<dl> 
<dt><b>--dms-get-ids</b></dt> 
<dd>Get IDs</dd> 
<dt><b>--dms-get-capabilities</b></dt> 
<dd>Get capabilities</dd> 
<dt><b>--dms-get-manufacturer</b></dt> 
<dd>Get manufacturer</dd> 
<dt><b>--dms-get-model</b></dt> 
<dd>Get model</dd> 
<dt><b>--dms-get-revision</b></dt> 
<dd>Get revision</dd> 
<dt><b>--dms-get-msisdn</b></dt> 
<dd>Get MSISDN</dd> 
<dt><b>--dms-get-power-state</b></dt> 
<dd>Get power state</dd> 
<dt><b>--dms-uim-set-pin-protection</b>=<i>[</i>(PIN|PIN2),(disable|enable),(current PIN)]</dt> 
<dd>Set PIN protection in the UIM</dd> 
<dt><b>--dms-uim-verify-pin</b>=<i>[</i>(PIN|PIN2),(current PIN)]</dt> 
<dd>Verify PIN</dd> 
<dt><b>--dms-uim-unblock-pin</b>=<i>[</i>(PIN|PIN2),(PUK),(new PIN)]</dt> 
<dd>Unblock PIN</dd> 
<dt><b>--dms-uim-change-pin</b>=<i>[</i>(PIN|PIN2),(old PIN),(new PIN)]</dt> 
<dd>Change PIN</dd> 
<dt><b>--dms-uim-get-pin-status</b></dt> 
<dd>Get PIN status</dd> 
<dt><b>--dms-uim-get-iccid</b></dt> 
<dd>Get ICCID</dd> 
<dt><b>--dms-uim-get-imsi</b></dt> 
<dd>Get IMSI</dd> 
<dt><b>--dms-uim-get-state</b></dt> 
<dd>Get UIM State</dd> 
<dt><b>--dms-uim-get-ck-status</b>=<i>[</i>(pn|pu|pp|pc|pf)]</dt> 
<dd>Get CK Status</dd> 
<dt><b>--dms-uim-set-ck-protection</b>=<i>[</i>(pn|pu|pp|pc|pf),(disable),(key)]</dt> 
<dd>Disable CK protection</dd> 
<dt><b>--dms-uim-unblock-ck</b>=<i>[</i>(pn|pu|pp|pc|pf),(key)]</dt> 
<dd>Unblock CK</dd> 
<dt><b>--dms-get-hardware-revision</b></dt> 
<dd>Get the HW revision</dd> 
<dt><b>--dms-get-operating-mode</b></dt> 
<dd>Get the device operating mode</dd> 
<dt><b>--dms-set-operating-mode</b>=<i>[</i>(Operating mode)]</dt> 
<dd>Set the device operating mode</dd> 
<dt><b>--dms-get-time</b></dt> 
<dd>Get the device time</dd> 
<dt><b>--dms-get-prl-version</b></dt> 
<dd>Get the PRL version</dd> 
<dt><b>--dms-get-activation-state</b></dt> 
<dd>Get the state of the service activation</dd> 
<dt><b>--dms-activate-automatic</b>=<i>[Activation</i> Code]</dt> 
<dd>Request automatic service activation</dd> 
<dt><b>--dms-activate-manual</b>=<i>[SPC</i>,SID,MDN,MIN]</dt> 
<dd>Request manual service activation</dd> 
<dt><b>--dms-get-user-lock-state</b></dt> 
<dd>Get the state of the user lock</dd> 
<dt><b>--dms-set-user-lock-state</b>=<i>[</i>(disable|enable),(current lock code)]</dt> 
<dd>Set the state of the user lock</dd> 
<dt><b>--dms-set-user-lock-code</b>=<i>[</i>(old lock code),(new lock code)]</dt> 
<dd>Change the user lock code</dd> 
<dt><b>--dms-read-user-data</b></dt> 
<dd>Read user data</dd> 
<dt><b>--dms-write-user-data</b>=<i>[</i>(User data)]</dt> 
<dd>Write user data</dd> 
<dt><b>--dms-read-eri-file</b></dt> 
<dd>Read ERI file</dd> 
<dt><b>--dms-restore-factory-defaults</b>=<i>[</i>(Service Programming Code)]</dt> 
<dd>Restore factory defaults</dd> 
<dt><b>--dms-validate-service-programming-code</b>=<i>[</i>(Service Programming Code)]</dt> 
<dd>Validate the Service Programming Code</dd> 
<dt><b>--dms-set-firmware-id</b></dt> 
<dd>Set firmware id</dd> 
<dt><b>--dms-get-band-capabilities</b></dt> 
<dd>Get band capabilities</dd> 
<dt><b>--dms-get-factory-sku</b></dt> 
<dd>Get factory stock keeping unit</dd> 
<dt><b>--dms-list-stored-images</b></dt> 
<dd>List stored images</dd> 
<dt><b>--dms-select-stored-image</b>=<i>[modem</i>#,pri#] where # is the index</dt> 
<dd>Select stored image</dd> 
<dt><b>--dms-delete-stored-image</b>=<i>[modem</i>#|pri#] where # is the index</dt> 
<dd>Delete stored image</dd> 
<dt><b>--dms-get-firmware-preference</b></dt> 
<dd>Get firmware preference</dd> 
<dt><b>--dms-set-firmware-preference</b>=<i>[</i>&quot;key=value,...&quot;]</dt> 
<dd>Set firmware preference (required keys: firmware-version, config-version, carrier; optional keys: modem-storage-index, override-download=yes)</dd> 
<dt><b>--dms-get-boot-image-download-mode</b></dt> 
<dd>Get boot image download mode</dd> 
<dt><b>--dms-set-boot-image-download-mode</b>=<i>[normal</i>|boot-and-recovery]</dt> 
<dd>Set boot image download mode</dd> 
<dt><b>--dms-get-software-version</b></dt> 
<dd>Get software version</dd> 
<dt><b>--dms-set-fcc-authentication</b></dt> 
<dd>Set FCC authentication</dd> 
<dt><b>--dms-get-supported-messages</b></dt> 
<dd>Get supported messages</dd> 
<dt><b>--dms-hp-change-device-mode</b>=<i>[fastboot]</i></dt> 
<dd>Change device mode (HP specific)</dd> 
<dt><b>--dms-swi-get-current-firmware</b></dt> 
<dd>Get Current Firmware (Sierra Wireless specific)</dd> 
<dt><b>--dms-swi-get-usb-composition</b></dt> 
<dd>Get current and supported USB compositions (Sierra Wireless specific)</dd> 
<dt><b>--dms-swi-set-usb-composition</b>=<i>[</i>#]</dt> 
<dd>Set USB composition (Sierra Wireless specific)</dd> 
<dt><b>--dms-foxconn-change-device-mode</b>=<i>[fastboot-ota</i>|fastboot-online]</dt> 
<dd>Change device mode (Foxconn specific)</dd> 
<dt><b>--dms-foxconn-get-firmware-version</b>=<i>[firmware-mcfg-apps</i>|firmware-mcfg|apps]</dt> 
<dd>Get firmware version (Foxconn specific)</dd> 
<dt><b>--dms-foxconn-set-fcc-authentication</b>=<i>[magic]</i></dt> 
<dd>Set FCC authentication (Foxconn specific)</dd> 
<dt><b>--dms-foxconn-set-fcc-authentication-v2</b>=<i>[magic-string</i>,magic-number]</dt> 
<dd>Set FCC authentication (Foxconn specific, v2)</dd> 
<dt><b>--dms-get-mac-address</b>=<i>[wlan</i>|bt]</dt> 
<dd>Get default MAC address</dd> 
<dt><b>--dms-reset</b></dt> 
<dd>Reset the service state</dd> 
<dt><b>--dms-noop</b></dt> 
<dd>Just allocate or release a DMS client. Use with `--client-no-release-cid' and/or `--client-cid'</dd>
</dl> <h3>NAS options:</h3>
<dl> 
<dt><b>--nas-get-signal-strength</b></dt> 
<dd>Get signal strength</dd> 
<dt><b>--nas-get-signal-info</b></dt> 
<dd>Get signal info</dd> 
<dt><b>--nas-get-tx-rx-info</b>=<i>[</i>(Radio Interface)]</dt> 
<dd>Get TX/RX info</dd> 
<dt><b>--nas-get-home-network</b></dt> 
<dd>Get home network</dd> 
<dt><b>--nas-get-serving-system</b></dt> 
<dd>Get serving system</dd> 
<dt><b>--nas-get-system-info</b></dt> 
<dd>Get system info</dd> 
<dt><b>--nas-get-technology-preference</b></dt> 
<dd>Get technology preference</dd> 
<dt><b>--nas-get-preferred-networks</b></dt> 
<dd>Get preferred networks</dd> 
<dt><b>--nas-set-preferred-networks</b>=<i>[[MCCMNC</i>,access_tech],...]</dt> 
<dd>Set preferred networks list</dd> 
<dt><b>--nas-get-system-selection-preference</b></dt> 
<dd>Get system selection preference</dd> 
<dt><b>--nas-set-system-selection-preference</b>=<i>[cdma-1x</i>|cdma-1xevdo|gsm|umts|lte|td-scdma][,[automatic|manual=MCCMNC]]</dt> 
<dd>Set system selection preference</dd> 
<dt><b>--nas-network-scan</b>=<i>[gsm</i>|umts|lte|td-scdma|5gnr]</dt> 
<dd>Scan all networks (no argument) or scan one specific network type</dd> 
<dt><b>--nas-incremental-network-scan</b>=<i>[gsm</i>|umts|lte|td-scdma|5gnr]</dt> 
<dd>Incrementally scan all networks (no argument) or scan one specific network type</dd> 
<dt><b>--nas-get-cell-location-info</b></dt> 
<dd>Get Cell Location Info</dd> 
<dt><b>--nas-force-network-search</b></dt> 
<dd>Force network search</dd> 
<dt><b>--nas-get-operator-name</b></dt> 
<dd>Get operator name data</dd> 
<dt><b>--nas-get-plmn-name</b>=<i>[mccmnc]</i></dt> 
<dd>Get plmn name data</dd> 
<dt><b>--nas-get-lte-cphy-ca-info</b></dt> 
<dd>Get LTE Cphy CA Info</dd> 
<dt><b>--nas-get-rf-band-info</b></dt> 
<dd>Get RF Band Info</dd> 
<dt><b>--nas-get-network-time</b></dt> 
<dd>Get Network Time</dd> 
<dt><b>--nas-get-drx</b></dt> 
<dd>Get DRX</dd> 
<dt><b>--nas-get-endc-config</b></dt> 
<dd>Get EN-DC Config</dd> 
<dt><b>--nas-get-supported-messages</b></dt> 
<dd>Get supported messages</dd> 
<dt><b>--nas-swi-get-status</b></dt> 
<dd>Get status ((Sierra Wireless specific)</dd> 
<dt><b>--nas-reset</b></dt> 
<dd>Reset the service state</dd> 
<dt><b>--nas-noop</b></dt> 
<dd>Just allocate or release a NAS client. Use with `--client-no-release-cid' and/or `--client-cid'</dd>
</dl> <h3>WDS options:</h3>
<dl> 
<dt><b>--wds-start-network</b>=<i>[</i>&quot;key=value,...&quot;]</dt> 
<dd>Start network (allowed keys: apn, 3gpp-profile, 3gpp2-profile, auth (PAP|CHAP|BOTH), username, password, autoconnect=yes, ip-type (4|6))</dd> 
<dt><b>--wds-follow-network</b></dt> 
<dd>Follow the network status until disconnected. Use with `--wds-start-network'</dd> 
<dt><b>--wds-stop-network</b>=<i>[Packet</i> data handle] OR [disable-autoconnect]</dt> 
<dd>Stop network</dd> 
<dt><b>--wds-get-current-settings</b></dt> 
<dd>Get current settings</dd> 
<dt><b>--wds-get-packet-service-status</b></dt> 
<dd>Get packet service status</dd> 
<dt><b>--wds-get-packet-statistics</b></dt> 
<dd>Get packet statistics</dd> 
<dt><b>--wds-get-data-bearer-technology</b></dt> 
<dd>Get data bearer technology</dd> 
<dt><b>--wds-get-current-data-bearer-technology</b></dt> 
<dd>Get current data bearer technology</dd> 
<dt><b>--wds-go-dormant</b></dt> 
<dd>Make the active data connection go dormant</dd> 
<dt><b>--wds-go-active</b></dt> 
<dd>Make the active data connection go active</dd> 
<dt><b>--wds-get-dormancy-status</b></dt> 
<dd>Get the dormancy status of the active data connection</dd> 
<dt><b>--wds-create-profile</b>=<i>[</i>&quot;(3gpp|3gpp2)[,key=value,...]&quot;]</dt> 
<dd>Create new profile using first available profile index (optional keys: name, apn, pdp-type (IP|PPP|IPV6|IPV4V6), auth (NONE|PAP|CHAP|BOTH), username, password, context-num, no-roaming=yes, disabled=yes)</dd> 
<dt><b>--wds-swi-create-profile-indexed</b>=<i>[</i>&quot;(3gpp|3gpp2),#[,key=value,...]&quot;]</dt> 
<dd>Create new profile at specified profile index [Sierra Wireless specific] (optional keys: name, apn, pdp-type (IP|PPP|IPV6|IPV4V6), auth (NONE|PAP|CHAP|BOTH), username, password, context-num, no-roaming=yes, disabled=yes)</dd> 
<dt><b>--wds-modify-profile</b>=<i>[</i>&quot;(3gpp|3gpp2),#,key=value,...&quot;]</dt> 
<dd>Modify existing profile (optional keys: name, apn, pdp-type (IP|PPP|IPV6|IPV4V6), auth (NONE|PAP|CHAP|BOTH), username, password, context-num, no-roaming=yes, disabled=yes)</dd> 
<dt><b>--wds-delete-profile</b>=<i>[</i>(3gpp|3gpp2),#]</dt> 
<dd>Delete existing profile</dd> 
<dt><b>--wds-get-profile-list</b>=<i>[3gpp</i>|3gpp2]</dt> 
<dd>Get profile list</dd> 
<dt><b>--wds-get-default-profile-number</b>=<i>[3gpp</i>|3gpp2]</dt> 
<dd>Get default profile number</dd> 
<dt><b>--wds-set-default-profile-number</b>=<i>[</i>(3gpp|3gpp2),#]</dt> 
<dd>Set default profile number</dd> 
<dt><b>--wds-get-default-settings</b>=<i>[3gpp</i>|3gpp2]</dt> 
<dd>Get default settings</dd> 
<dt><b>--wds-get-autoconnect-settings</b></dt> 
<dd>Get autoconnect settings</dd> 
<dt><b>--wds-set-autoconnect-settings</b>=<i>[</i>(enabled|disabled|paused)[,(roaming-allowed|home-only)]]</dt> 
<dd>Set autoconnect settings (roaming settings optional)</dd> 
<dt><b>--wds-get-supported-messages</b></dt> 
<dd>Get supported messages</dd> 
<dt><b>--wds-reset</b></dt> 
<dd>Reset the service state</dd> 
<dt><b>--wds-bind-data-port</b>=<i>[a2-mux-rmnet0-7</i>|#]</dt> 
<dd>Bind data port to controller device to be used with `--client-no-release-cid'</dd> 
<dt><b>--wds-bind-mux-data-port</b>=<i>[</i>&quot;key=value,...&quot;]</dt> 
<dd>Bind qmux data port to controller device (allowed keys: mux-id, ep-type (undefined|hsusb|pcie|embedded|bam-dmux), ep-iface-number) to be used with `--client-no-release-cid'</dd> 
<dt><b>--wds-set-ip-family</b>=<i>[4</i>|6]</dt> 
<dd>Set IP family</dd> 
<dt><b>--wds-get-channel-rates</b></dt> 
<dd>Get channel data rates</dd> 
<dt><b>--wds-get-lte-attach-parameters</b></dt> 
<dd>Get LTE attach parameters</dd> 
<dt><b>--wds-get-max-lte-attach-pdn-num</b></dt> 
<dd>Get the maximum number of LTE attach PDN</dd> 
<dt><b>--wds-get-lte-attach-pdn-list</b></dt> 
<dd>Get the list of LTE attach PDN</dd> 
<dt><b>--wds-set-lte-attach-pdn-list</b>=<i>[</i>#,#,...]</dt> 
<dd>Set the list of LTE attach PDN</dd> 
<dt><b>--wds-noop</b></dt> 
<dd>Just allocate or release a WDS client. Use with `--client-no-release-cid' and/or `--client-cid'</dd>
</dl> <h3>PBM options:</h3>
<dl> 
<dt><b>--pbm-get-all-capabilities</b></dt> 
<dd>Get all phonebook capabilities</dd> 
<dt><b>--pbm-get-emergency-list</b></dt> 
<dd>Get list of emergency numbers</dd> 
<dt><b>--pbm-noop</b></dt> 
<dd>Just allocate or release a PBM client. Use with `--client-no-release-cid' and/or `--client-cid'</dd>
</dl> <h3>PDC options:</h3>
<dl> 
<dt><b>--pdc-list-configs</b>=<i>[</i>(platform|software)]</dt> 
<dd>List all configs</dd> 
<dt><b>--pdc-delete-config</b>=<i>[</i>(platform|software),ConfigId]</dt> 
<dd>Delete config</dd> 
<dt><b>--pdc-activate-config</b>=<i>[</i>(platform|software),ConfigId]</dt> 
<dd>Activate config</dd> 
<dt><b>--pdc-deactivate-config</b>=<i>[</i>(platform|software),ConfigId]</dt> 
<dd>Deactivate config</dd> 
<dt><b>--pdc-load-config</b>=<i>[Path</i> to config]</dt> 
<dd>Load config to device</dd> 
<dt><b>--pdc-monitor-refresh</b></dt> 
<dd>Watch for refresh indications</dd> 
<dt><b>--pdc-noop</b></dt> 
<dd>Just allocate or release a PDC client. Use with `--client-no-release-cid' and/or `--client-cid'</dd>
</dl> <h3>UIM options:</h3>
<dl> 
<dt><b>--uim-set-pin-protection</b>=<i>[</i>(PIN1|PIN2|UPIN),(disable|enable),(current PIN)[,&quot;key=value,...&quot;]]</dt> 
<dd>Set PIN protection (allowed keys: session-type ((primary|secondary|tertiary|quarternary|quinary)-gw-provisioning|card-slot-[1-5]))</dd> 
<dt><b>--uim-verify-pin</b>=<i>[</i>(PIN1|PIN2|UPIN),(current PIN)[,&quot;key=value,...&quot;]]</dt> 
<dd>Verify PIN (allowed keys: session-type ((primary|secondary|tertiary|quarternary|quinary)-gw-provisioning|card-slot-[1-5]))</dd> 
<dt><b>--uim-unblock-pin</b>=<i>[</i>(PIN1|PIN2|UPIN),(PUK),(new PIN)[,&quot;key=value,...&quot;]]</dt> 
<dd>Unblock PIN (allowed keys: session-type ((primary|secondary|tertiary|quarternary|quinary)-gw-provisioning|card-slot-[1-5]))</dd> 
<dt><b>--uim-change-pin</b>=<i>[</i>(PIN1|PIN2|UPIN),(old PIN),(new PIN)[,&quot;key=value,...&quot;]]</dt> 
<dd>Change PIN (allowed keys: session-type ((primary|secondary|tertiary|quarternary|quinary)-gw-provisioning|card-slot-[1-5]))</dd> 
<dt><b>--uim-read-transparent</b>=<i>[0xNNNN</i>,0xNNNN,...]</dt> 
<dd>Read a transparent file given the file path</dd> 
<dt><b>--uim-get-file-attributes</b>=<i>[0xNNNN</i>,0xNNNN,...]</dt> 
<dd>Get the attributes of a given file</dd> 
<dt><b>--uim-read-record</b>=<i>[</i>&quot;key=value,...&quot;]</dt> 
<dd>Read a record from given file (allowed keys: record-number, record-length, file ([0xNNNN-0xNNNN,...])</dd> 
<dt><b>--uim-get-card-status</b></dt> 
<dd>Get card status</dd> 
<dt><b>--uim-get-supported-messages</b></dt> 
<dd>Get supported messages</dd> 
<dt><b>--uim-sim-power-on</b>=<i>[</i>(slot number)]</dt> 
<dd>Power on SIM card</dd> 
<dt><b>--uim-sim-power-off</b>=<i>[</i>(slot number)]</dt> 
<dd>Power off SIM card</dd> 
<dt><b>--uim-change-provisioning-session</b>=<i>[</i>&quot;key=value,...&quot;]</dt> 
<dd>Change provisioning session (allowed keys: session-type ((primary|secondary|tertiary|quarternary|quinary)-gw-provisioning), activate (yes|no), slot, aid)</dd> 
<dt><b>--uim-get-slot-status</b></dt> 
<dd>Get slot status</dd> 
<dt><b>--uim-switch-slot</b>=<i>[</i>(slot number)]</dt> 
<dd>Switch active physical slot</dd> 
<dt><b>--uim-monitor-slot-status</b></dt> 
<dd>Watch for slot status indications</dd> 
<dt><b>--uim-reset</b></dt> 
<dd>Reset the service state</dd> 
<dt><b>--uim-monitor-refresh-file</b>=<i>[0xNNNN</i>,0xNNNN,...]</dt> 
<dd>Watch for REFRESH events for given file paths</dd> 
<dt><b>--uim-monitor-refresh-all</b></dt> 
<dd>Watch for REFRESH events for any file</dd> 
<dt><b>--uim-get-configuration</b></dt> 
<dd>Get personalization status of the modem</dd> 
<dt><b>--uim-depersonalization</b>=<i>[</i>(feature),(operation),(control key)[,(slot number)]]</dt> 
<dd>Deactivates or unblocks personalization feature</dd> 
<dt><b>--uim-remote-unlock</b>=<i>[XX</i>:XX:...]</dt> 
<dd>Updates the SimLock configuration data</dd> 
<dt><b>--uim-open-logical-channel</b>=<i>[</i>(slot number),(aid)]</dt> 
<dd>Open logical channel</dd> 
<dt><b>--uim-close-logical-channel</b>=<i>[</i>(slot number),(channel ID)]</dt> 
<dd>Close logical channel</dd> 
<dt><b>--uim-send-apdu</b>=<i>[</i>(slot number),(channel ID),(apdu)]</dt> 
<dd>Send APDU</dd> 
<dt><b>--uim-noop</b></dt> 
<dd>Just allocate or release a UIM client. Use with `--client-no-release-cid' and/or `--client-cid'</dd>
</dl> <h3>SAR options:</h3>
<dl> 
<dt><b>--sar-rf-get-state</b></dt> 
<dd>Get RF state</dd> 
<dt><b>--sar-rf-set-state</b>=<i>[</i>(state number)]</dt> 
<dd>Set RF state.</dd> 
<dt><b>--sar-noop</b></dt> 
<dd>Just allocate or release a SAR client. Use with `--client-no-release-cid' and/or `--client-cid'</dd>
</dl> <h3>WMS options:</h3>
<dl> 
<dt><b>--wms-get-supported-messages</b></dt> 
<dd>Get supported messages</dd> 
<dt><b>--wms-get-routes</b></dt> 
<dd>Get SMS route information</dd> 
<dt><b>--wms-set-routes</b>=<i>[</i>&quot;key=value,...&quot;]</dt> 
<dd>Set SMS route information (keys: type, class, storage, receipt-action)</dd> 
<dt><b>--wms-set-cbs-channels</b>=<i>[start-end</i>,start-end]</dt> 
<dd>Set CBS channels (e.g. 4371-4372,4370,4373-4380</dd> 
<dt><b>--wms-get-cbs-channels</b></dt> 
<dd>Get CBS channels</dd> 
<dt><b>--wms-reset</b></dt> 
<dd>Reset the service state</dd> 
<dt><b>--wms-noop</b></dt> 
<dd>Just allocate or release a WMS client. Use with `--client-no-release-cid' and/or `--client-cid'</dd>
</dl> <h3>WDA options:</h3>
<dl> 
<dt><b>--wda-set-data-format</b>=<i>[</i>&quot;key=value,...&quot;]</dt> 
<dd>Set data format (allowed keys: link-layer-protocol (802-3|raw-ip), ul-protocol (disabled|tlp|qc-ncm|mbim|rndis|qmap|qmapv5), dl-protocol (disabled|tlp|qc-ncm|mbim|rndis|qmap|qmapv5), dl-datagram-max-size, dl-max-datagrams, ep-type (undefined|hsusb|pcie|embedded), ep-iface-number, ul-datagram-max-size, ul-max-datagrams)</dd> 
<dt><b>--wda-get-data-format</b>=<i>[</i>&quot;key=value,...&quot;]</dt> 
<dd>Get data format (allowed keys: ep-type (undefined|hsusb|pcie|embedded), ep-iface-number); also allows empty key list</dd> 
<dt><b>--wda-get-supported-messages</b></dt> 
<dd>Get supported messages</dd> 
<dt><b>--wda-set-loopback-configuration</b>=<i>[</i>&quot;key=value,...&quot;]</dt> 
<dd>Set loopback configuration (allowed keys: state (enabled|disabled), replication-factor);</dd> 
<dt><b>--wda-noop</b></dt> 
<dd>Just allocate or release a WDA client. Use with `--client-no-release-cid' and/or `--client-cid'</dd>
</dl> <h3>VOICE options:</h3>
<dl> 
<dt><b>--voice-get-config</b></dt> 
<dd>Get Voice service configuration</dd> 
<dt><b>--voice-get-supported-messages</b></dt> 
<dd>Get supported messages</dd> 
<dt><b>--voice-noop</b></dt> 
<dd>Just allocate or release a VOICE client. Use with `--client-no-release-cid' and/or `--client-cid'</dd>
</dl> <h3>LOC options:</h3>
<dl> 
<dt><b>--loc-session-id</b>=<i>[ID]</i></dt> 
<dd>Session ID for the LOC session</dd> 
<dt><b>--loc-start</b></dt> 
<dd>Start location gathering</dd> 
<dt><b>--loc-stop</b></dt> 
<dd>Stop location gathering</dd> 
<dt><b>--loc-get-position-report</b></dt> 
<dd>Get position reported by the location module</dd> 
<dt><b>--loc-get-gnss-sv-info</b></dt> 
<dd>Show GNSS space vehicle info</dd> 
<dt><b>--loc-timeout</b>=<i>[SECS]</i></dt> 
<dd>Maximum time to wait for information in `--loc-get-position-report' and `--loc-get-gnss-sv-info' (default 30s)</dd> 
<dt><b>--loc-follow-position-report</b></dt> 
<dd>Follow all position updates reported by the location module indefinitely</dd> 
<dt><b>--loc-follow-gnss-sv-info</b></dt> 
<dd>Follow all GNSS space vehicle info updates reported by the location module indefinitely</dd> 
<dt><b>--loc-follow-nmea</b></dt> 
<dd>Follow all NMEA trace updates reported by the location module indefinitely</dd> 
<dt><b>--loc-delete-assistance-data</b></dt> 
<dd>Delete positioning assistance data</dd> 
<dt><b>--loc-get-nmea-types</b></dt> 
<dd>Get list of enabled NMEA traces</dd> 
<dt><b>--loc-set-nmea-types</b>=<i>[type1</i>|type2|type3...]</dt> 
<dd>Set list of enabled NMEA traces</dd> 
<dt><b>--loc-get-operation-mode</b></dt> 
<dd>Get operation mode</dd> 
<dt><b>--loc-set-operation-mode</b>=<i>[default</i>|msb|msa|standalone|cellid|wwan]</dt> 
<dd>Set operation mode</dd> 
<dt><b>--loc-get-engine-lock</b></dt> 
<dd>Get engine lock status</dd> 
<dt><b>--loc-set-engine-lock</b>=<i>[none</i>|mi|mt|all]</dt> 
<dd>Set engine lock status</dd> 
<dt><b>--loc-inject-position-latitude</b>=<i>-90</i>.0 to 90.0. Positive values indicate northern latitude.</dt> 
<dd>Inject latitude into GNSS engine</dd> 
<dt><b>--loc-inject-position-longitude</b>=<i>-180</i>.0 to 180.0. Positive values indicate eastern longitude.</dt> 
<dd>Inject longitude into GNSS engine</dd> 
<dt><b>--loc-inject-time</b></dt> 
<dd>Inject UTC time into GNSS engine</dd> 
<dt><b>--loc-get-predicted-orbits-data-source</b></dt> 
<dd>Get predicted orbits data source</dd> 
<dt><b>--loc-get-predicted-orbits-data-validity</b></dt> 
<dd>Get predicted orbits data validity information</dd> 
<dt><b>--loc-noop</b></dt> 
<dd>Just allocate or release a LOC client. Use with `--client-no-release-cid' and/or `--client-cid'</dd>
</dl> <h3>QoS options:</h3>
<dl> 
<dt><b>--qos-get-flow-status</b>=<i>[QoS</i> ID]</dt> 
<dd>Get QoS flow status</dd> 
<dt><b>--qos-get-network-status</b></dt> 
<dd>Gets the network status</dd> 
<dt><b>--qos-swi-read-data-stats</b>=<i>[APN</i> ID]</dt> 
<dd>Read data stats (Sierra Wireless specific)</dd> 
<dt><b>--qos-reset</b></dt> 
<dd>Reset the service state</dd> 
<dt><b>--qos-noop</b></dt> 
<dd>Just allocate or release a QOS client. Use with `--client-no-release-cid' and/or `--client-cid'</dd>
</dl> <h3>GAS options:</h3>
<dl> 
<dt><b>--gas-dms-set-usb-composition</b>=<i>[pid]</i></dt> 
<dd>Sets the USB composition</dd> 
<dt><b>--gas-dms-get-usb-composition</b></dt> 
<dd>Gets the current USB composition</dd> 
<dt><b>--gas-dms-get-firmware-list</b></dt> 
<dd>Gets the list of stored firmware</dd> 
<dt><b>--gas-dms-get-active-firmware</b></dt> 
<dd>Gets the currently active firmware</dd> 
<dt><b>--gas-dms-set-active-firmware</b>=<i>[index]</i></dt> 
<dd>Sets the active firmware index</dd> 
<dt><b>--gas-dms-get-ethernet-mac-address</b></dt> 
<dd>Gets the Ethernet PDU MAC address available in the modem</dd> 
<dt><b>--gas-dms-set-firmware-auto-sim</b>=<i>[</i>&quot;key=value,...&quot;]</dt> 
<dd>Sets the automatic carrier switching mode according to the sim (allowed keys: mode (disable|enable|enable-one-shot), config-id</dd> 
<dt><b>--gas-dms-get-firmware-auto-sim</b></dt> 
<dd>Gets the automatic carrier switching mode according to the sim</dd> 
<dt><b>--gas-noop</b></dt> 
<dd>Just allocate or release a GAS client. Use with `--client-no-release-cid' and/or `--client-cid'</dd>
</dl> <h3>GMS options:</h3>
<dl> 
<dt><b>--gms-test-get-value</b></dt> 
<dd>Gets test value</dd> 
<dt><b>--gms-test-set-value</b>=<i>[mandatory-value][</i>,[optional-value]]</dt> 
<dd>Sets test value</dd> 
<dt><b>--gms-noop</b></dt> 
<dd>Just allocate or release a GMS client. Use with `--client-no-release-cid' and/or `--client-cid'</dd>
</dl> <h3>DSD options:</h3>
<dl> 
<dt><b>--dsd-get-apn-info</b>=<i>[</i>(type)]</dt> 
<dd>Gets the settings associated to a given APN type</dd> 
<dt><b>--dsd-set-apn-type</b>=<i>[</i>(name), (type1|type2|type3...)]</dt> 
<dd>Sets the types associated to a given APN name</dd> 
<dt><b>--dsd-get-system-status</b></dt> 
<dd>Gets system status</dd> 
<dt><b>--dsd-noop</b></dt> 
<dd>Just allocate or release a DSD client. Use with `--client-no-release-cid' and/or `--client-cid'</dd>
</dl> <h3>DPM options:</h3>
<dl> 
<dt><b>--dpm-open-port</b>=<i>[</i>&quot;key=value,...&quot;]</dt> 
<dd>Open port (allowed-keys: ctrl-ep-type, ctrl-ep-iface-number, ctrl-port-name, hw-data-ep-type, hw-data-ep-iface-number, hw-data-rx-id, hw-data-tx-id, sw-data-ep-type, sw-data-ep-iface-number, sw-data-port-name)</dd> 
<dt><b>--dpm-close-port</b></dt> 
<dd>Close port</dd> 
<dt><b>--dpm-noop</b></dt> 
<dd>Just allocate or release a DPM client. Use with `--client-no-release-cid' and/or `--client-cid'</dd>
</dl> <h3>FOX options:</h3>
<dl> 
<dt><b>--fox-get-firmware-version</b>=<i>[firmware-mcfg-apps</i>|firmware-mcfg|apps]</dt> 
<dd>Get firmware version</dd> 
<dt><b>--fox-set-fcc-authentication</b>=<i>[magic-string</i>,magic-number]</dt> 
<dd>Set FCC authentication</dd> 
<dt><b>--fox-noop</b></dt> 
<dd>Just allocate or release a FOX client. Use with `--client-no-release-cid' and/or `--client-cid'</dd>
</dl> <h3>ATR options:</h3>
<dl> 
<dt><b>--atr-send</b>=<i>[AT</i> command]</dt> 
<dd>Send an AT command and wait for the reply</dd> 
<dt><b>--atr-send-only</b>=<i>[AT</i> command]</dt> 
<dd>Send an AT command without waiting for the reply</dd> 
<dt><b>--atr-monitor</b></dt> 
<dd>Watch for unsolicited indications</dd> 
<dt><b>--atr-noop</b></dt> 
<dd>Just allocate or release an ATR client. Use with `--client-no-release-cid' and/or `--client-cid'</dd>
</dl> <h3>IMSP options:</h3>
<dl> 
<dt><b>--imsp-get-enabler-state</b></dt> 
<dd>Get IMSP enabler state</dd> 
<dt><b>--imsp-noop</b></dt> 
<dd>Just allocate or release a IMSP client. Use with `--client-no-release-cid' and/or `--client-cid'</dd>
</dl> <h3>IMSA options:</h3>
<dl> 
<dt><b>--imsa-bind</b>=<i>[binding]</i></dt> 
<dd>Bind to IMSA (use with <b>--client-no-release-cid</b>)</dd> 
<dt><b>--imsa-get-ims-registration-status</b></dt> 
<dd>Get IMS registration status</dd> 
<dt><b>--imsa-get-ims-services-status</b></dt> 
<dd>Get IMS services status</dd> 
<dt><b>--imsa-noop</b></dt> 
<dd>Just allocate or release a IMSA client. Use with `--client-no-release-cid' and/or `--client-cid'</dd>
</dl> <h3>IMS options:</h3>
<dl> 
<dt><b>--ims-bind</b>=<i>[binding]</i></dt> 
<dd>Bind to IMS Settings (use with <b>--client-no-release-cid</b>)</dd> 
<dt><b>--ims-get-ims-services-enabled-setting</b></dt> 
<dd>Get IMS Services Enabled Setting</dd> 
<dt><b>--ims-noop</b></dt> 
<dd>Just allocate or release a IMS client. Use with `--client-no-release-cid' and/or `--client-cid'</dd>
</dl> <h3>Link management options:</h3>
<dl> 
<dt><b>--link-list</b>=<i>[IFACE]</i></dt> 
<dd>List links created from a given interface</dd> 
<dt><b>--link-add</b>=<i>[iface=IFACE</i>,prefix=PREFIX[,mux-id=N[,initial-mux-id=M]][,flags=FLAGS]]</dt> 
<dd>Create new network interface link</dd> 
<dt><b>--link-delete</b>=<i>[link-iface=IFACE][</i>,[mux-id=N]]</dt> 
<dd>Delete a given network interface link</dd> 
<dt><b>--link-delete-all</b>=<i>[IFACE]</i></dt> 
<dd>Delete all network interface links from the given interface</dd>
</dl> <h3>qmi_wwan specific options:</h3>
<dl> 
<dt><b>-w</b>, <b>--get-wwan-iface</b></dt> 
<dd>Get the associated WWAN iface name</dd> 
<dt><b>-e</b>, <b>--get-expected-data-format</b></dt> 
<dd>Get the expected data format in the WWAN iface</dd> 
<dt><b>-E</b>, <b>--set-expected-data-format</b>=<i>[802-3</i>|raw-ip|qmap-pass-through]</dt> 
<dd>Set the expected data format in the WWAN iface</dd>
</dl> <h3>Application Options:</h3>
<dl> 
<dt><b>-d</b>, <b>--device</b>=<i>[PATH</i>|URI]</dt> 
<dd>Specify device path or QRTR URI (e.g. qrtr://0)</dd> 
<dt><b>--get-service-version-info</b></dt> 
<dd>Get service version info</dd> 
<dt><b>--device-set-instance-id</b>=<i>[Instance</i> ID]</dt> 
<dd>Set instance ID</dd> 
<dt><b>--device-open-version-info</b></dt> 
<dd>Run version info check when opening device</dd> 
<dt><b>--device-open-sync</b></dt> 
<dd>Run sync operation when opening device</dd> 
<dt><b>-p</b>, <b>--device-open-proxy</b></dt> 
<dd>Request to use the 'qmi-proxy' proxy</dd> 
<dt><b>--device-open-qmi</b></dt> 
<dd>Open a cdc-wdm device explicitly in QMI mode</dd> 
<dt><b>--device-open-mbim</b></dt> 
<dd>Open a cdc-wdm device explicitly in MBIM mode</dd> 
<dt><b>--device-open-auto</b></dt> 
<dd>Open a cdc-wdm device in either QMI or MBIM mode (default)</dd> 
<dt><b>--device-open-net</b>=<i>[net-802-3</i>|net-raw-ip|net-qos-header|net-no-qos-header]</dt> 
<dd>Open device with specific link protocol and QoS flags</dd> 
<dt><b>--client-cid</b>=<i>[CID]</i></dt> 
<dd>Use the given CID, don't allocate a new one</dd> 
<dt><b>--client-no-release-cid</b></dt> 
<dd>Do not release the CID when exiting</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Run action with verbose logs, including the debug ones</dd> 
<dt><b>--verbose-full</b></dt> 
<dd>Run action with verbose logs, including the debug ones and personal info</dd> 
<dt><b>--silent</b></dt> 
<dd>Run action with no logs; not even the error/warning ones</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2012-2023 Aleksander Morgado License GPLv2+: GNU GPL version 2 or later &lt;http://gnu.org/licenses/gpl-2.0.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>qmicli</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>qmicli</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info qmicli</b></dd>
</dl>
<p>should give you access to the complete manual.</p>

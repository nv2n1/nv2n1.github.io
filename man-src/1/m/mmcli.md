---

title: "mmcli(1)"
name: "mmcli"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mmcli/"
description: "mmcli – Control and monitor the ModemManager"
---

<p>mmcli – Control and monitor the ModemManager</p>
 <h2>SYNOPSIS</h2>
<pre><code>mmcli [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p>ModemManager is a DBus-powered Linux daemon which provides a unified high level API for communicating with (mobile broadband) modems. It acts as a standard RIL (Radio Interface Layer) and may be used by different connection managers, like NetworkManager. Thanks to the built-in plugin architecture, ModemManager talks to very different kinds of modems with very different kinds of ports. In addition to the standard AT serial ports, Qualcomm-based QCDM and QMI ports are also supported.</p>
 <h2>HELP OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options by group.</dd> 
<dt><b>--help-all</b></dt> 
<dd>Show all groups and options.</dd> 
<dt><b>--help-manager</b></dt> 
<dd>Show manager specific options.</dd> 
<dt><b>--help-common</b></dt> 
<dd>Show common options. These are used for defining the device an option operates on. For example, modems, bearers, SIMs, SMS', etc.</dd> 
<dt><b>--help-modem</b></dt> 
<dd>Show modem specific options.</dd> 
<dt><b>--help-3gpp</b></dt> 
<dd>Show 3GPP specific options.</dd> 
<dt><b>--help-cdma</b></dt> 
<dd>Show CDMA specific options.</dd> 
<dt><b>--help-simple</b></dt> 
<dd>Show simple options. These are useful for getting connected or disconnected and understanding the state of things as fast as possible without worrying so much about the details.</dd> 
<dt><b>--help-location</b></dt> 
<dd>Show location or positioning specific options.</dd> 
<dt><b>--help-messaging</b></dt> 
<dd>Show messaging specific options. See also <b>--help-sms</b> which is related.</dd> 
<dt><b>--help-cell-broadcast</b></dt> 
<dd>Show cell broadcast specific options. is related.</dd> 
<dt><b>--help-time</b></dt> 
<dd>Show time specific options.</dd> 
<dt><b>--help-firmware</b></dt> 
<dd>Show firmware specific options.</dd> 
<dt><b>--help-oma</b></dt> 
<dd>Show OMA specific options.</dd> 
<dt><b>--help-sim</b></dt> 
<dd>Show SIM card specific options.</dd> 
<dt><b>--help-bearer</b></dt> 
<dd>Show bearer specific options.</dd> 
<dt><b>--help-sms</b></dt> 
<dd>Show SMS specific options. See also <b>--help-messaging</b> which is related.  </dd>
</dl> <h2>MANAGER OPTIONS</h2>
<dl> 
<dt><b>-B, --get-daemon-version</b></dt> 
<dd>Retrieve the version of the currently running ModemManager daemon.</dd> 
<dt><b>-G, --set-logging=[ERR|WARN|INFO|DEBUG]</b></dt> 
<dd>Set the logging level in ModemManager daemon. For debugging information you can supply <b>DEBUG</b>. Each value above <b>DEBUG</b> provides less detail. In most cases <b>ERR</b> (for displaying errors) are the important messages. <p>The default mode is <b>ERR</b>.</p> </dd> 
<dt><b>-L, --list-modems</b></dt> 
<dd>List available modems.</dd> 
<dt><b>-M, --monitor-modems</b></dt> 
<dd>List available modems and monitor modems added or removed.</dd> 
<dt><b>-S, --scan-modems</b></dt> 
<dd>Scan for any potential new modems. This is only useful when expecting pure RS232 modems, as they are not notified automatically by the kernel.</dd> 
<dt><b>-I, --inhibit-device=[UID]</b></dt> 
<dd>Inhibit the specific device from being used by ModemManager. The <b>UID</b> that should be given is the value of the <b>Device</b> property exposed by a given modem (i.e. equal to the <b>ID_MM_PHYSDEV_UID</b> if one set, or otherwise equal to the full device sysfs path). <p>This command will not exit right away, as that would implicitly remove the inhibition. The user must make sure to stop the mmcli process hitting Ctrl+C in order to un-inhibit the device.</p> <p>When a device is inhibited via this method, ModemManager will disable the modem (therefore stopping any ongoing connection) and will no longer use it until it is uninhibited.</p> </dd> 
<dt><b>--report-kernel-event=['KEY1=VALUE1,KEY2=VALUE2,...']</b></dt> 
<dd>Manually report kernel events, instead of relying on udev (e.g. if the daemon is running with <b>--no-auto-scan</b> or if the system was built without udev support). <p>The supported <b>KEY</b>s are:</p> </dd>
</dl> <dl> 
<dt><b>'action'</b></dt> 
<dd>Action to report, one of 'add' or 'remove'. Required.</dd> 
<dt><b>'subsystem'</b></dt> 
<dd>Subsystem of the specific port being reported, e.g. 'tty' (for serial ports), 'net' (for network interfaces), or 'usbmisc' (for cdc-wdm ports).</dd> 
<dt><b>'name'</b></dt> 
<dd>Name of the port being reported, e.g. 'ttyACM0', 'wwan0' or 'cdc-wdm0'.</dd> 
<dt><b>'uid'</b></dt> 
<dd>The specific UID of the device, equivalent to the <b>ID_MM_PHYSDEV_UID</b> udev tag. All ports reported with the same 'UID' value will be considered part of the same device, which may be useful for e.g. modems with multiple platform TTYs.</dd>
</dl> 
<dl> 
<dt><b>--report-kernel-event-auto-scan</b></dt> 
<dd>When built with udev support but the daemon is running with <b>--no-auto-scan</b>, this method may be used to automatically report kernel events based on udev. <p>This command will not exit right away. The user must make sure to stop the mmcli process hitting Ctrl+C in order to stopping monitoring for new events.</p>  </dd>
</dl> <h2>COMMON OPTIONS</h2>
<p>All options below take a <b>PATH</b> or <b>INDEX</b> argument. If no action is provided, the default information about the modem, bearer, etc. is shown instead.</p>
<p>The <b>PATH</b> and <b>INDEX</b> are created automatically when the modem is plugged in. They can be found using <b>mmcli -L</b>. This produces something like (for modems only):</p>

<p>Found 1 modems:
<br/> /org/freedesktop/ModemManager1/Modem/<b>4</b></p>
<p>In this case, the <b>INDEX</b> is <b>4</b> and the <b>PATH</b> is the entire string above.</p>
<p>However, for the bearers, SIMs and SMS cases, the <b>PATH</b> is slightly different. The <i>Modem</i> is replaced with the object name in use, like <i>Bearer</i>. For example:</p>

<p>/org/freedesktop/ModemManager1/<i>Bearer</i>/4</p>

<dl> 
<dt><b>-m, --modem=[PATH|INDEX]</b></dt> 
<dd>Specify a modem.</dd> 
<dt><b>-b, --bearer=[PATH|INDEX]</b></dt> 
<dd>Specify a bearer.</dd> 
<dt><b>-i, --sim=[PATH|INDEX]</b></dt> 
<dd>Specify a SIM card.</dd> 
<dt><b>-s, --sms=[PATH|INDEX]</b></dt> 
<dd>Specify an SMS.  </dd>
</dl> <h2>MODEM OPTIONS</h2>
<p>All of the modem options below make use of the <b>--modem</b> or <b>-m</b> switch to specify the modem to act on.</p>
<p>Some operations require a <b>MODE</b>. <b>MODE</b> can be any combination of the modes actually supported by the modem. In the perfect case, the following are possible:</p>
<p> <br/> <b>'2G'</b> - 2G technologies, e.g. EDGE, CDMA1x <br/> <b>'3G'</b> - 3G technologies, e.g. HSPA, EV-DO <br/> <b>'4G'</b> - 4G technologies, e.g. LTE <br/> <b>'ANY'</b> - for all supported modes.</p>
<dl> 
<dt><b>-w, --monitor-state</b></dt> 
<dd>Monitor the state of a given modem.</dd> 
<dt><b>-e, --enable</b></dt> 
<dd>Enable a given modem. <p>This powers the antenna, starts the automatic registration process and in general prepares the modem to be connected.</p> </dd> 
<dt><b>-d, --disable</b></dt> 
<dd>Disable a given modem. <p>This disconnects the existing connection(s) for the modem and puts it into a low power mode.</p> </dd> 
<dt><b>-r, --reset</b></dt> 
<dd>Resets the modem to the settings it had when it was power cycled.</dd> 
<dt><b>--factory-reset=CODE</b></dt> 
<dd>Resets the modem to its original factory default settings. <p>The <b>CODE</b> provided is vendor specific. Without the correct vendor code, it's unlikely this operation will succeed. This is not a common user action.</p> </dd> 
<dt><b>--command=COMMAND</b></dt> 
<dd>Send an AT <b>COMMAND</b> to the given modem. For example, <b>COMMAND</b> could be 'AT+GMM' to probe for phone model information. This operation is only available when ModemManager is run in debug mode.</dd> 
<dt><b>--create-bearer=['KEY1=VALUE1,KEY2=VALUE2,...']</b></dt> 
<dd>Create a new packet data bearer for a given modem. The <b>KEY</b>s and some <b>VALUE</b>s are listed below:</dd>
</dl> <dl> 
<dt><b>'apn'</b></dt> 
<dd>Access Point Name. Required in 3GPP.</dd> 
<dt><b>'ip-type'</b></dt> 
<dd>Addressing type. Given as a MMBearerIpFamily value (e.g. 'ipv4', 'ipv6', 'ipv4v6'). Optional in 3GPP and CDMA.</dd> 
<dt><b>'allowed-auth'</b></dt> 
<dd>Authentication method to use. Given as a MMBearerAllowedAuth value (e.g. 'none|pap|chap|mschap|mschapv2|eap'). Optional in 3GPP.</dd> 
<dt><b>'user'</b></dt> 
<dd>User name (if any) required by the network. Optional in 3GPP.</dd> 
<dt><b>'password'</b></dt> 
<dd>Password (if any) required by the network. Optional in 3GPP.</dd> 
<dt><b>'allow-roaming'</b></dt> 
<dd>Flag to tell whether connection is allowed during roaming, given as a boolean value (i.e 'yes' or 'no'). Optional in 3GPP.</dd> 
<dt><b>'rm-protocol'</b></dt> 
<dd>Protocol of the Rm interface, given as a MMModemCdmaRmProtocol value (e.g. 'async', 'packet-relay', 'packet-network-ppp', 'packet-network-slip', 'stu-iii'). Optional in CDMA.</dd> 
<dt><b>'number'</b></dt> 
<dd>Telephone number to dial. Required in POTS.</dd>
</dl> <dl> 
<dt><b>--delete-bearer=[PATH|INDEX]</b></dt> 
<dd>Delete bearer from a given modem.</dd> 
<dt><b>--set-allowed-modes=[MODE1|MODE2|...]</b></dt> 
<dd>Set allowed modes for a given modem. For possible modes, see the beginning of this section.</dd> 
<dt><b>--set-preferred-mode=MODE</b></dt> 
<dd>Set the preferred <b>MODE</b> for the given modem. The <b>MODE</b> <i>MUST</i> be one of the allowed modes as set with the <b>--set-allowed-modes</b> option. Possible <b>MODE</b> arguments are detailed at the beginning of this section.</dd> 
<dt><b>--set-current-bands=[BAND1|BAND2|...]</b></dt> 
<dd>Set bands to be used for a given modem. These are frequency ranges the modem should use. There are quite a number of supported bands and listing them all here would be quite extensive. For details, see the MMModemBand documentation. <p>An example would be: 'egsm|dcs|pcs|g850' to select all the GSM frequency bands.</p> </dd> 
<dt><b>--set-primary-sim-slot=[SLOT]</b></dt> 
<dd>Request to switch the primary SIM slot. <p>The given <b>SLOT</b> must be a valid slot number in the [1,N] range, where N is the amount of SIM slots available in the system.</p> </dd> 
<dt><b>--inhibit</b></dt> 
<dd>Inhibit the specific modem from being used by ModemManager. This method is completely equivalent to <b>--inhibit-device</b>, with the only difference being that in this case, the modem must be managed by the daemon at the time the inhibition is requested. <p>This command will not exit right away, as that would implicitly remove the inhibition. The user must make sure to stop the mmcli process hitting Ctrl+C in order to un-inhibit the device.</p> <p>When a device is inhibited via this method, ModemManager will disable the modem (therefore stopping any ongoing connection) and will no longer use it until it is uninhibited.</p>  </dd>
</dl> <h2>3GPP OPTIONS</h2>
<p>The 3rd Generation Partnership Project (3GPP) is a collaboration between groups of telecommunications associations. These options pertain to devices which support 3GPP.</p>
<p>Included are options to control USSD (Unstructured Supplementary Service Data) sessions.</p>
<p>All of the 3GPP options below make use of the <b>--modem</b> or <b>-m</b> switch to specify the modem to act on.</p>
<dl> 
<dt><b>--3gpp-scan</b></dt> 
<dd>Scan for available 3GPP networks.</dd> 
<dt><b>--3gpp-register-home</b></dt> 
<dd>Request a given modem to register in its home network. <p>This registers with the default network(s) specified by the modem,</p> </dd> 
<dt><b>--3gpp-register-in-operator=MCCMNC</b></dt> 
<dd>Request a given modem to register on the network of the given <b>MCCMNC</b> (Mobile Country Code, Mobile Network Code) based operator. This code is used for GSM/LTE, CDMA, iDEN, TETRA and UMTS public land mobile networks and some satellite mobile networks. The ITU-T Recommendation E.212 defines mobile country codes.</dd> 
<dt><b>--3gpp-ussd-status</b></dt> 
<dd>Request the status of <i>ANY</i> ongoing USSD session.</dd> 
<dt><b>--3gpp-ussd-initiate=COMMAND</b></dt> 
<dd>Request the given modem to initiate a USSD session with <b>COMMAND</b>. <p>For example, <b>COMMAND</b> could be '*101#' to give your current pre-pay balance.</p> </dd> 
<dt><b>--3gpp-ussd-respond=RESPONSE</b></dt> 
<dd>When initiating an USSD session, a RESPONSE may be needed by a network-originated request. This option allows for that.</dd> 
<dt><b>--3gpp-ussd-cancel</b></dt> 
<dd>Cancel an ongoing USSD session for a given modem.</dd> 
<dt><b>--3gpp-disable-facility-lock=FACILITY,CONTROL_KEY</b></dt> 
<dd>Disable selected facility lock using provided control key.</dd>
</dl> <dl> 
<dt><b>'FACILITY'</b></dt> 
<dd>One of the following types of lock: <br/> <b>'net-pers'</b> - network personalization <br/> <b>'net-sub-pers'</b> - network subset personalization <br/> <b>'provider-pers'</b> - provider personalization <br/> <b>'corp-pers'</b> - corporate personalization</dd> 
<dt><b>'CONTROL_KEY'</b></dt> 
<dd>Alphanumeric code to unlock facility.</dd>
</dl>  <h2>CDMA OPTIONS</h2>
<p>All CDMA (Code Division Multiple Access) options require the <b>--modem</b> or <b>-m</b> option.</p>

<dl> 
<dt><b>--cdma-activate=CARRIER</b></dt> 
<dd>Activate the given modem using OTA (Over the Air) settings. The <b>CARRIER</b> is a code provided by the network for the default settings they provide.  </dd>
</dl> <h2>SIMPLE OPTIONS</h2>
<p>All simple options must be used with <b>--modem</b> or <b>-m</b>.</p>

<dl> 
<dt><b>--simple-connect=['KEY1=VALUE1,KEY2=VALUE2,...']</b></dt> 
<dd>Run a full connection sequence using <b>KEY</b> / <b>VALUE</b> pairs. You can use the <b>--create-bearer</b> options, plus any of the following ones:</dd>
</dl> <dl> 
<dt><b>'pin'</b></dt> 
<dd>SIM-PIN unlock code.</dd> 
<dt><b>'operator-id'</b></dt> 
<dd>ETSI MCC-MNC of a network to force registration.</dd>
</dl> <dl> 
<dt><b>--simple-disconnect</b></dt> 
<dd>Disconnect <i>ALL</i> connected bearers for a given modem.  </dd>
</dl> <h2>LOCATION OPTIONS</h2>
<p>These options detail how to discover your location using Global Positioning System (GPS) or directly from your mobile network infrastructure (either 3GPP or 3GPP2).</p>
<p>All location options must be used with <b>--modem</b> or <b>-m</b>.</p>

<dl> 
<dt><b>--location-status</b></dt> 
<dd>Show the current status for discovering our location.</dd> 
<dt><b>--location-get</b></dt> 
<dd>Show all location information available.</dd> 
<dt><b>--location-enable-3gpp</b></dt> 
<dd>Enable location discovery using the 3GPP network.</dd> 
<dt><b>--location-disable-3gpp</b></dt> 
<dd>Disable location discovery using the 3GPP network.</dd> 
<dt><b>--location-enable-agps-msa</b></dt> 
<dd>Enable A-GPS (MSA) support. This command does not implicitly start the GPS engine, it just specifies that A-GPS should be enabled when the engine is started. Therefore, the user should request enabling A-GPS before the raw or NMEA outputs are enabled with <b>--location-enable-gps-raw</b> or <b>--location-enable-gps-nmea</b>.</dd> 
<dt><b>--location-disable-agps-msa</b></dt> 
<dd>Disable A-GPS (MSA) support.</dd> 
<dt><b>--location-enable-agps-msb</b></dt> 
<dd>Enable A-GPS (MSB) support. This command does not implicitly start the GPS engine, it just specifies that A-GPS should be enabled when the engine is started. Therefore, the user should request enabling A-GPS before the raw or NMEA outputs are enabled with <b>--location-enable-gps-raw</b> or <b>--location-enable-gps-nmea</b>.</dd> 
<dt><b>--location-disable-agps-msb</b></dt> 
<dd>Disable A-GPS (MSB) support.</dd> 
<dt><b>--location-enable-gps-nmea</b></dt> 
<dd>Enable location discovery using GPS and reported with NMEA traces. <p>This command will start the GPS engine, if it isn't started already.</p> </dd> 
<dt><b>--location-disable-gps-nmea</b></dt> 
<dd>Disable location discovery using GPS and NMEA traces. <p>If the raw output is not enabled at the same time, the GPS engine will be stopped.</p> </dd> 
<dt><b>--location-enable-gps-raw</b></dt> 
<dd>Enable location discovery using GPS and reported with raw (i.e. longitude/latitude) values. <p>This command will start the GPS engine, if it isn't started already.</p> </dd> 
<dt><b>--location-disable-gps-raw</b></dt> 
<dd>Disable location discovery using GPS and raw values. <p>If the NMEA output is not enabled at the same time, the GPS engine will be stopped.</p> </dd> 
<dt><b>--location-enable-cdma-bs</b></dt> 
<dd>Enable location discovery using the 3GPP2 network.</dd> 
<dt><b>--location-disable-cdma-bs</b></dt> 
<dd>Disable location discovery using the 3GPP2 network.</dd> 
<dt><b>--location-enable-gps-unmanaged</b></dt> 
<dd>Enable location discovery using GPS but without taking control of the NMEA tty port. This allows other programs, e.g. gpsd, to use the NMEA tty once the GPS engine has been enabled.</dd> 
<dt><b>--location-disable-gps-unmanaged</b></dt> 
<dd>Disable location discovery using GPS and unmanaged port.</dd> 
<dt><b>--location-set-gps-refresh-rate=SEC</b></dt> 
<dd>Set the location refresh rate on the DBus interface to SEC seconds. If set to 0, the new location is published on the DBus interface as soon as ModemManager detects it.</dd> 
<dt><b>--location-set-supl-server=[IP:PORT] or --location-set-supl-server=[FQDN:PORT]</b></dt> 
<dd>Configure the location of the A-GPS SUPL server, either specifying the IP address (<b>IP:PORT</b>) or specifying a fully qualified domain name (<b>[FQDN:PORT]</b>).</dd> 
<dt><b>--location-inject-assistance-data=[PATH]</b></dt> 
<dd>Inject assistance data into the GNSS module, loaded from a local file at <b>PATH</b>. The assistance data should be in a format expected by the device, e.g. downloaded from the URLs exposed by the 'AssistanceDataServers' property.</dd> 
<dt><b>--location-set-enable-signal</b></dt> 
<dd>Enable reporting location updates via DBus property signals. This is required if applications rely on listening to 'Location' property updates, instead of explicit queries with the policy-protected 'GetLocation' method. <p>This DBus property signal updates are by default disabled.</p> </dd> 
<dt><b>--location-set-disable-signal</b></dt> 
<dd>Disable reporting location updates via DBus property signals.  </dd>
</dl> <h2>MESSAGING OPTIONS</h2>
<p>All messaging options must be used with <b>--modem</b> or <b>-m</b>.</p>

<dl> 
<dt><b>--messaging-status</b></dt> 
<dd>Show the status of the messaging support.</dd> 
<dt><b>--messaging-list-sms</b></dt> 
<dd>List SMS messages available on a given modem.</dd> 
<dt><b>--messaging-create-sms=['KEY1=VALUE1,...']</b></dt> 
<dd>Create a new SMS on a given modem. <b>KEY</b>s can be any of the following:</dd>
</dl> <dl> 
<dt><b>'number'</b></dt> 
<dd>Number to which the message is addressed.</dd> 
<dt><b>'text'</b></dt> 
<dd>Message text, in UTF-8. When sending, if the text is larger than the limit of the technology or modem, the message will be broken into multiple parts or messages. Note that text and data are never given at the same time.</dd> 
<dt><b>'smsc'</b></dt> 
<dd>Indicates the SMS service center number.</dd> 
<dt><b>'validity'</b></dt> 
<dd>Specifies when the SMS expires in the SMSC.</dd> 
<dt><b>'class'</b></dt> 
<dd>3GPP message class (0..3).</dd> 
<dt><b>'delivery-report-request'</b></dt> 
<dd>Specifies whether delivery report is requested when sending the SMS ('yes' or 'no')</dd> 
<dt><b>'storage'</b></dt> 
<dd>Specifies the storage where this message is kept. Storages may be 'sm', 'me', 'mt', 'sr', 'bm', 'ta'.</dd>
</dl> <dl> 
<dt><b>--messaging-create-sms-with-data=PATH</b></dt> 
<dd>Use <b>PATH</b> to a filename as the data to create a new SMS.</dd> 
<dt><b>--messaging-create-sms-with-text=PATH</b></dt> 
<dd>Use <b>PATH</b> to a filename as the message to create a new SMS.</dd> 
<dt><b>--messaging-delete-sms=[PATH|INDEX]</b></dt> 
<dd>Delete an SMS from a given modem.  </dd>
</dl> <h2>TIME OPTIONS</h2>
<p>All time operations require the <b>--modem</b> or <b>-m</b> option.</p>

<dl> 
<dt><b>--time</b></dt> 
<dd>Display the current network time from the operator. This includes the timezone which is usually of importance.  </dd>
</dl> <h2>VOICE OPTIONS</h2>
<p>All voice operations require the <b>--modem</b> or <b>-m</b> option.</p>

<dl> 
<dt><b>--voice-list-calls</b></dt> 
<dd>List calls managed (initiated, received, ongoing) on a given modem.</dd> 
<dt><b>--voice-create-call=['KEY1=VALUE1,...']</b></dt> 
<dd>Create a new outgoing call on a given modem. <b>KEY</b>s can be any of the following:</dd>
</dl> <dl> 
<dt><b>'number'</b></dt> 
<dd>Number to call.</dd>
</dl> <dl> 
<dt><b>--voice-delete-call=[PATH|INDEX]</b></dt> 
<dd>Delete a call from a given modem.  </dd>
</dl> <h2>FIRMWARE OPTIONS</h2>
<p>All firmware options require the <b>--modem</b> or <b>-m</b> option.</p>

<dl> 
<dt><b>--firmware-status</b></dt> 
<dd>Show firmware update specific details and properties.</dd> 
<dt><b>--firmware-list</b></dt> 
<dd>List all the firmware images installed on a given modem.</dd> 
<dt><b>--firmware-select=ID</b></dt> 
<dd>Select a firmware image from those installed on a given modem. A list of available firmware images can be seen using the <b>--firmware-list</b> option. <p>The <b>ID</b> provided is a <i>UNIQUE</i> identifier for the firmware.</p>  </dd>
</dl> <h2>SIGNAL OPTIONS</h2>
<p>All signal options require the <b>--modem</b> or <b>-m</b> option.</p>

<dl> 
<dt><b>--signal-setup=[Rate]</b></dt> 
<dd>Setup extended signal quality information retrieval at the specified rate (in seconds). <p>By default this is disabled (rate set to 0).</p> </dd> 
<dt><b>--signal-get</b></dt> 
<dd>Retrieve the last extended signal quality information loaded.  </dd>
</dl> <h2>OMA OPTIONS</h2>
<p>All OMA options require the <b>--modem</b> or <b>-m</b> option.</p>

<dl> 
<dt><b>--oma-status</b></dt> 
<dd>Show the status of the OMA device management subsystem.</dd> 
<dt><b>--oma-start-client-initiated-session=[SESSION TYPE]</b></dt> 
<dd>Request to start a client initiated session. <p>The given session type must be one of: <br/> 'client-initiated-device-configure' <br/> 'client-initiated-prl-update' <br/> 'client-initiated-hands-free-activation'</p> </dd> 
<dt><b>--oma-accept-network-initiated-session=[SESSION ID]</b></dt> 
<dd>Request to accept a network initiated session.</dd> 
<dt><b>--oma-reject-network-initiated-session=[SESSION ID]</b></dt> 
<dd>Request to reject a network initiated session.</dd> 
<dt><b>--oma-cancel-session</b></dt> 
<dd>Request to cancel current OMA session, if any.  </dd>
</dl> <h2>SIM OPTIONS</h2>
<dl> 
<dt><b>--pin=PIN</b></dt> 
<dd>Send <b>PIN</b> code to a given SIM card.</dd> 
<dt><b>--puk=PUK</b></dt> 
<dd>Send <b>PUK</b> code to a given SIM card. This must be used <i>WITH</i> <b>--pin</b>.</dd> 
<dt><b>--enable-pin</b></dt> 
<dd>Enable PIN request for a given SIM card. This must be used <i>WITH</i> <b>--pin</b>.</dd> 
<dt><b>--disable-pin</b></dt> 
<dd>Disable PIN request for a given SIM card. This must be used <i>WITH</i> <b>--pin</b>.</dd> 
<dt><b>--change-pin=PIN</b></dt> 
<dd>Change the PIN for a given SIM card. It will be set to <b>PIN</b>. This must be used <i>WITH</i> <b>--pin</b> to supply the old PIN number.  </dd>
</dl> <h2>BEARER OPTIONS</h2>
<p>All bearer options require the <b>--bearer</b> or <b>-b</b> option.</p>

<dl> 
<dt><b>-c, --connect</b></dt> 
<dd>Connect to a given bearer.</dd> 
<dt><b>-x, --disconnect</b></dt> 
<dd>Disconnect from a given bearer.  </dd>
</dl> <h2>SMS OPTIONS</h2>
<p>All SMS options require the <b>--sms</b> or <b>-s</b> option.</p>

<dl> 
<dt><b>--send</b></dt> 
<dd>Send an SMS.</dd> 
<dt><b>--store</b></dt> 
<dd>This option will store the SMS in the default storage defined by the modem, which may be either modem-memory or SMS-memory. To know what the existing default storage is, see the <b>--messaging-status</b> option.  </dd> 
<dt><b>--store-in-storage=STORAGE</b></dt> 
<dd>This option states which <b>STORAGE</b> to use for SMS messages. Possible values for <b>STORAGE</b> include:</dd>
</dl> <dl> 
<dt><b>'sm'</b></dt> 
<dd>SIM card storage area.</dd> 
<dt><b>'me'</b></dt> 
<dd>Mobile equipment storage area.</dd> 
<dt><b>'mt'</b></dt> 
<dd>Sum of SIM and Mobile equipment storages</dd> 
<dt><b>'sr'</b></dt> 
<dd>Status report message storage area.</dd> 
<dt><b>'bm'</b></dt> 
<dd>Broadcast message storage area.</dd> 
<dt><b>'ta'</b></dt> 
<dd>Terminal adaptor message storage area.</dd>
</dl> <dl> 
<dt><b>--create-file-with-data=PATH</b></dt> 
<dd>This option takes an SMS that has <i>DATA</i> (not <i>TEXT</i>) and will create a local file described by <b>PATH</b> and store the content of the SMS there.  </dd>
</dl> <h2>CALL OPTIONS</h2>
<dl> 
<dt><b>--start</b></dt> 
<dd>Initiate an outgoing call.</dd> 
<dt><b>--accept</b></dt> 
<dd>Accept an incoming call.</dd> 
<dt><b>--hangup</b></dt> 
<dd>Reject an incoming call or hangup an ongoing one.</dd> 
<dt><b>--send-dtmf=[0-9A-D*#]</b></dt> 
<dd>Send a DTMF sequence through an ongoing call.  </dd>
</dl> <h2>APPLICATION OPTIONS</h2>
<dl> 
<dt><b>-J, --output-json</b></dt> 
<dd>Run action with machine-friendly JSON output, to be used e.g. by shell scripts that rely on mmcli operations.</dd> 
<dt><b>-K, --output-keyvalue</b></dt> 
<dd>Run action with machine-friendly key-value output, to be used e.g. by shell scripts that rely on mmcli operations.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Perform actions with more details reported and/or logged.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Returns the version of this program.</dd> 
<dt><b>-a, --async</b></dt> 
<dd>Use asynchronous methods. This is purely a development tool and has no practical benefit to most user operations.</dd> 
<dt><b>--timeout=SECONDS</b></dt> 
<dd>Use <b>SECONDS</b> for the timeout when performing operations with this command. This option is useful when executing long running operations, like <b>--3gpp-scan</b>.  </dd>
</dl> <h2>CELL BROADCAST OPTIONS</h2>
<p>All cell broadcast options must be used with <b>--modem</b> or <b>-m</b>.</p>

<dl> 
<dt><b>--cell-broadcast-status</b></dt> 
<dd>Show the status of the cell broadcast support.</dd> 
<dt><b>--cell-broadcast-list-cbm</b></dt> 
<dd>List cell broadcast messages available on a given modem.</dd> 
<dt><b>--cell-broadcast-delete-cbm=[PATH|INDEX]</b></dt> 
<dd>Delete cell broadcast message at the given path or index</dd> 
<dt><b>--cell-broadcast-set-channels=[CHANNELS]</b></dt> 
<dd>Set the list of channels on which cell broadcasts are received (e.g. <b>5370,5371-5372</b>)</dd>
</dl>  <h2>EXAMPLES</h2> <h3>Send the PIN to the SIM card</h3>
<p>You'll need first to know which the proper path/index is for the SIM in your modem: <br/> $ mmcli -m 0 -K | grep &quot;modem.generic.sim&quot; | awk -F &quot;: &quot; '{ print $2 }' <br/> /org/freedesktop/ModemManager1/SIM/0</p>
<p>And after that, you can just use the SIM index: <br/> $ sudo mmcli -i 0 --pin=1234 <br/> successfully sent PIN code to the SIM</p>
 <h3>Simple connect and disconnect</h3>
<p>You can launch the simple connection process like: <br/> $ sudo mmcli -m 0 --simple-connect=&quot;pin=1234,apn=internet&quot; <br/> successfully connected the modem</p>
<p>Then, you can disconnect it like: <br/> $ sudo mmcli -m 0 --simple-disconnect <br/> successfully disconnected all bearers in the modem</p>
 <h3>3GPP network scan</h3>
<p>Scanning for 3GPP networks may really take a long time, so a specific timeout must be given: <br/> $ sudo mmcli -m 0 --3gpp-scan --timeout=300 <br/> --------------------- <br/> 3GPP scan | networks: 21403 - Orange SP (gprs, unknown) <br/> | 21407 - Movistar (gprs, unknown) <br/> | 21404 - YOIGO (gprs, unknown) <br/> | 21401 - vodafone ES (gprs, unknown)</p>
 <h3>Creating a new SMS message &amp; storing it</h3>
<p>Using the “sm” (SIM), you can do this using:</p>
<p> <br/> $ sudo mmcli -m 0 --messaging-create-sms=&quot;text='Hello world',number='+1234567890'&quot; <br/> Successfully created new SMS: <br/> /org/freedesktop/ModemManager1/SMS/21 (unknown)</p>
<p> <br/> $ sudo mmcli -s 21 --store-in-storage=&quot;sm&quot; <br/> successfully stored the SMS</p>
<p> <br/> $ sudo mmcli -s 21 <br/> ------------------------------- <br/> General | dbus path: /org/freedesktop/ModemManager1/SMS/21 <br/> ------------------------------- <br/> Content | number: +1234567890 <br/> | text: Hello world <br/> ------------------------------- <br/> Properties | PDU type: submit <br/> | state: stored <br/> | smsc: unknown <br/> | validity: 0 <br/> | class: 0 <br/> | storage: sm <br/> | delivery report: not requested <br/> | message reference: 0</p>
<p> <br/> $ sudo mmcli -m 0 --messaging-status <br/> ---------------------------- <br/> Messaging | supported storages: sm, me <br/> | default storage: me</p>
 <h3>Sending binary SMS messages from files</h3>
<p>As you can see below, the important part is the <b>--messaging-create-sms-with-data</b> and the <b>PATH</b> provided.</p>
<p> <br/> $ sudo mmcli -m 0 \ <br/> --messaging-create-sms=&quot;number='+1234567890'&quot; \ <br/> --messaging-create-sms-with-data=/path/to/your/file <br/> Successfully created new SMS: <br/> /org/freedesktop/ModemManager1/SMS/22 (unknown)</p>
<p> <br/> $ sudo mmcli -s 22 --send <br/> successfully sent the SMS</p>
 <h3>Listing SMS messages</h3>
<p>When the receiver gets all the parts of the message, they can now recover the sent file with another <b>mmcli</b> command in their ModemManager setup:</p>
<p> <br/> $&gt; sudo mmcli -m 0 --messaging-list-sms <br/> /org/freedesktop/ModemManager1/SMS/0 (received)</p>
<p> <br/> $&gt; sudo mmcli -s 0 --create-file-with-data=/path/to/the/output/file</p>
 <h3>GPS location status</h3>
<p>You first need to check whether the modem has GPS-specific location capabilities. Note that we’ll assume the modem is exposed as index 0; if you have more than one modem, just use --list-modems to check the proper modem index:</p>
<p> <br/> $ mmcli -m 0 --location-status <br/> ---------------------------- <br/> Location | capabilities: 3gpp-lac-ci, gps-raw, gps-nmea <br/> | enabled: none <br/> | signals: no</p>
<p>The output says that the modem supports 3GPP Location area code/Cell ID, GPS raw and GPS-NMEA location sources. None is enabled yet, as we didn’t enable the modem, which we can do issuing:</p>
<p> <br/> $ sudo mmcli -m 0 --enable <br/> successfully enabled the modem</p>
<p> <br/> $ mmcli -m 0 --location-status <br/> ---------------------------- <br/> Location | capabilities: 3gpp-lac-ci, gps-raw, gps-nmea <br/> | enabled: 3gpp-lac-ci <br/> | signals: no</p>
 <h3>GPS location technology enabling</h3>
<p>We can start the GPS engine by enabling the RAW or NMEA GPS location sources:</p>
<p> <br/> $ sudo mmcli -m 0 \ <br/> --location-enable-gps-raw \ <br/> --location-enable-gps-nmea <br/> successfully setup location gathering</p>
<p>If we do check again the status, we’ll see the GPS-specific locations are enabled:</p>
<p> <br/> $ mmcli -m 0 --location-status <br/> -------------------------------- <br/> Location | capabilities: 3gpp-lac-ci, gps-raw, gps-nmea <br/> | enabled: 3gpp-lac-ci, gps-raw, gps-nmea <br/> | signals: no</p>
 <h3>GPS location retrieval</h3>
<p>You can query all location information at the same time with a single command. If any of the specific outputs is not available, the corresponding section will be omitted from the output.</p>
<p> <br/> $ sudo mmcli -m 0 --location-get <br/> ------------------------- <br/> 3GPP location | Mobile country code: 214 <br/> | Mobile network code: 3 <br/> | Location area code: 21071 <br/> | Cell ID: 7033737 <br/> ------------------------- <br/> GPS NMEA traces | $GPGGA,,,,,,0,,,,,,,,*66 <br/> | $GPRMC,,V,,,,,,,,,,N*53 <br/> | $GPGSA,A,1,,,,,,,,,,,,,,,*1E <br/> | $GPGSV,4,1,16,24,,,,29,,,,05,,,,18,,,*7A <br/> | $GPGSV,4,2,16,22,,,,14,,,,11,,,,17,,,*7B <br/> | $GPGSV,4,3,16,03,,,,12,,,,30,,,,13,,,*78 <br/> | $GPGSV,4,4,16,23,,,,15,,,,27,,,,07,,,*79 <br/> | $GPVTG,,T,,M,,N,,K,N*2C</p>
 <h3>A-GPS support</h3>
<p>If A-GPS is enabled before starting the GPS engine, and if a data connection is available in the modem, the configured SUPL servers may be used to obtain a faster initial position fix.</p>
<p>Note that the GPS engine will not be started when just A-GPS capability is enabled. An explicit output (RAW or NMEA) is required to be enabled in order to start the GPS engine.</p>
<p> <br/> $ mmcli -m 0 --location-status <br/> -------------------------------- <br/> Location | capabilities: 3gpp-lac-ci, gps-raw, gps-nmea, agps-msa, agps-msb <br/> | enabled: 3gpp-lac-ci <br/> | signals: no <br/> ----------------------------- <br/> GPS | refresh rate: 30 seconds <br/> | a-gps supl server: supl.google.com:7276</p>
<p> <br/> $ sudo mmcli -m 0 --location-enable-agps-msa <br/> successfully setup location gathering</p>
<p> <br/> $ sudo mmcli -m 0 --location-enable-gps-nmea <br/> successfully setup location gathering</p>
<p> <br/> $ sudo mmcli -m 0 --location-enable-gps-raw <br/> successfully setup location gathering</p>
 <h3>Injecting assistance data</h3>
<p>If the modem device does not have an ongoing connection (e.g. no mobile network coverage) but the system has other means to access the Internet (e.g. WiFi), the user may be able to download location assistance data and inject it in the module.</p>
<p>E.g. If the device supports XTRA assistance data, the user may download it from one of the servers listed by ModemManager and manually inject it afterwards. The XTRA assistance data is usually valid for several days.</p>
<p> <br/> $ mmcli -m 0 --location-status <br/> -------------------------------- <br/> Location | capabilities: 3gpp-lac-ci, gps-raw, gps-nmea, agps-msa, agps-msb <br/> | enabled: 3gpp-lac-ci <br/> | signals: no <br/> -------------------------------- <br/> GPS | refresh rate: 30 seconds <br/> | a-gps supl server: supl.google.com:7276 <br/> | supported assistance: xtra <br/> | assistance servers: https://xtrapath3.izatcloud.net/xtra3grcej.bin <br/> | https://xtrapath1.izatcloud.net/xtra3grcej.bin <br/> | https://xtrapath2.izatcloud.net/xtra3grcej.bin</p>
<p> <br/> $ wget -q https://xtrapath3.izatcloud.net/xtra3grcej.bin</p>
<p> <br/> $ sudo mmcli -m 0 --location-inject-assistance-data=./xtra3grcej.bin <br/> successfully injected assistance data</p>
<p> <br/> $ sudo mmcli -m 0 --location-enable-gps-nmea <br/> successfully setup location gathering</p>
<p> <br/> $ sudo mmcli -m 0 --location-enable-gps-raw <br/> successfully setup location gathering</p>
 <h3>Setting the Cell Broadcast channel list</h3>
<p>The channel list can be set as a comma separated list of channels or channel intervals:</p>
<p> <br/> $ sudo mmcli -m 0 \ <br/> --cell-broadcast-set-channels=5370,5371,5373-5000 <br/> successfully set channels in the modem</p>
 <h3>Key-Value output</h3>
<p>Writing shell scripts that use mmcli to perform operations with the modem is easy when using the <b>--output-keyvalue</b> option. For example, you could gather all the main status information of the modem with a single call and then parse it to read single fields:</p>
<p> <br/> $ STATUS=$(mmcli -m 0 --output-keyvalue) <br/> $ echo &quot;${STATUS}&quot; | grep &quot;modem.generic.state &quot; | awk -F &quot;: &quot; '{ print $2 }' <br/> failed <br/> $ echo &quot;${STATUS}&quot; | grep &quot;modem.generic.state-failed-reason &quot; | awk -F &quot;: &quot; '{ print $2 }' <br/> sim-missing</p>
 <h2>AUTHORS</h2>
<p>Written by Martyn Russell &lt;martyn@lanedo.com&gt; and Aleksander Morgado &lt;aleksander@aleksander.es&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-modemmanager/">ModemManager</a></b>(8), <b><a href="/docs/linux/man/8-networkmanager/">NetworkManager</a></b>(8)</p>
<p>AT (http://en.wikipedia.org/wiki/AT_commands).</p>
<p>3GPP (http://en.wikipedia.org/wiki/3GPP).</p>
<p>MCCMNC (http://en.wikipedia.org/wiki/Mobile_Network_Code).</p>
<p>USSD (http://en.wikipedia.org/wiki/Unstructured_Supplementary_Service_Data).</p>
<p>CDMA (http://en.wikipedia.org/wiki/Code_division_multiple_access).</p>
<p>OTA (http://en.wikipedia.org/wiki/Over-the-air_programming).</p>
<p>GPS (http://en.wikipedia.org/wiki/Global_Positioning_System)</p>
<p>NMEA (http://en.wikipedia.org/wiki/NMEA_0183)</p>

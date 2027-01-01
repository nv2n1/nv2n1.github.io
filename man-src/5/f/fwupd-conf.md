---
title: "fwupd.conf(5)"
name: "fwupd-conf"
section: "5"
letter: "f"
url: "/docs/linux/man/5-fwupd-conf/"
description: "fwupd.conf – configuration file for the fwupd daemon."
---

<p><b>fwupd.conf</b> - configuration file for the fwupd daemon.</p> <h2>SYNOPSIS</h2>
<p>The /etc/fwupd/fwupd.conf file is the main configuration file for the fwupd daemon. The complete description of the file format and possible parameters are documented here for reference purposes.</p><h2>FILE FORMAT</h2>
<p>The file consists of a multiple sections with optional parameters. Parameters are of the form:</p>

<pre><b></b><b></b></pre>
<pre>[section]</pre>
<pre>key = value</pre><p><b></b></p><p>The file is line-based, each newline-terminated line represents either a comment, a section name or a parameter.</p>
<p>Section and parameter names are case sensitive.</p>
<p>Only the first equals sign in a parameter is significant. Whitespace before or after the first equals sign is discarded as is leading and trailing whitespace in a parameter value. Internal whitespace within a parameter value is retained.</p>
<p>Any line beginning with a hash (<b>#</b>) character is ignored, as are lines containing only whitespace.</p>
<p>The values following the equals sign in parameters are all either a string (no quotes needed), unsigned integers, or a boolean, which may be given as <b>true</b> or <b>false</b>. Case is not significant in boolean values, but is preserved in string values.</p> <h2>DAEMON PARAMETERS</h2>
<p>The <b>[fwupd]</b> section can contain the following parameters:</p>
<p><b>DisabledDevices=</b></p>
<p> <br/> Allow blocking specific devices by their GUID, using semicolons as delimiter.</p>
<p><b>DisabledPlugins=</b></p>
<p> <br/> Allow blocking specific plugins by name. Use <b>fwupdmgr get-plugins</b> to get the list of plugins.</p>
<p><b>ArchiveSizeMax=</b></p>
<p> <br/> Maximum archive size that can be loaded in Mb, with 25% of the total system memory as the default.</p>
<p><b>IdleTimeout=300</b></p>
<p> <br/> Idle time in seconds to shut down the daemon, where a value of <b>0</b> specifies “never”.</p>
<p> <br/> <b>NOTE:</b> some plugins might inhibit the auto-shutdown, for instance thunderbolt.</p>
<p><b>IdleInhibitStartupThreshold=500</b></p>
<p> <br/> If the daemon takes more than this time to startup (in milliseconds) then inhibit the idle shutdown timer. A value of <b>0</b> specifies “never”.</p>
<p><b>VerboseDomains=</b></p>
<p> <br/> Comma separated list of domains to log in verbose mode. If unset, no domains are set to verbose. If set to “*”, all domains are verbose, which is the same as running the daemon with <b>--verbose --verbose</b>.</p>
<p><b>UpdateMotd=true</b></p>
<p> <br/> Update the message of the day (MOTD) on device and metadata changes.</p>
<p><b>EnumerateAllDevices=false</b></p>
<p> <br/> For some plugins, enumerate only devices supported by metadata.</p>
<p><b>ApprovedFirmware=</b></p>
<p> <br/> A list of firmware checksums that has been approved by the site admin If unset, all firmware is approved.</p>
<p><b>UriSchemes=file;https;http;ipfs</b></p>
<p> <br/> Allowed URI schemes in the preference order; failed downloads from the first scheme will be retried with the next in order until no choices remain.</p>
<p><b>IgnorePower=false</b></p>
<p> <br/> Ignore power levels of devices when running updates.</p>
<p><b>IgnoreRequirements=false</b></p>
<p> <br/> Ignore some device requirements, for instance removing the generic GUID requirement of a CHID, child, parent or sibling. This is not recommended for production systems, although it may be useful for firmware development.</p>
<p><b>IgnoreEfivarsFreeSpace=false</b></p>
<p> <br/> Ignore the efivars free space requirement for db, dbx, KEK and PK updates. This may be required on Linux kernels older than 6.4, or where the hardware does not support UEFI <b>RT-&gt;QueryVariableInfo</b>.</p>
<p><b>OnlyTrustPostQuantumSignatures=false</b></p>
<p> <br/> Only trust post-quantum cryptographic signatures. This is only recommended when you are sure the firmware contains a valid PQ signature.</p>
<p><b>OnlyTrusted=true</b></p>
<p> <br/> Only support installing firmware signed with a trusted key. Do not set this to <b>false</b> on a production or trusted system.</p>
<p><b>ShowDevicePrivate=true</b></p>
<p> <br/> Show data such as device serial numbers which some users may consider private.</p>
<p><b>TrustedUids=</b></p>
<p> <br/> UIDs matching these values that call the D-Bus interface should marked as trusted.</p>
<p><b>HostBkc=</b></p>
<p> <br/> Comma separated list of best known configuration IDs to be used when using <b>fwupdmgr sync</b>. This can downgrade firmware to factory versions or upgrade firmware to a supported config level. e.g. <b>vendor-factory-2021q1,mycompany-2023</b></p>
<p><b>ReleaseDedupe=true</b></p>
<p> <br/> Deduplicate duplicate releases by the archive checksum are available from more than one source.</p>
<p><b>ReleasePriority=local</b></p>
<p> <br/> When the same version release is available from more than one source this option can be used to either prefer the local version (avoiding a potentially expensive download) or to prefer the remote version (which may have updated metadata such as release notes).</p>
<p> <br/> The possible options are <b>local</b> or <b>remote</b> or empty to not make any adjustment to the policy, relying on the <b>OrderAfter</b> and <b>OrderBefore</b> sections in the remote.</p>
<p><b>EspLocation=</b></p>
<p> <br/> Set the preferred location used for the EFI system partition (ESP) path. This is typically used if UDisks was not able to automatically identify the location for any reason.</p>
<p><b>RequireImmutableEnumeration=false</b></p>
<p> <br/> Don't allow fwupd plugins to directly interact with devices during probe or setup stages. The kernel should provide all device information in sysfs files or udev properties. This will block some plugins from working.</p>
<p><b>Manufacturer=</b></p>
<p><b>ProductName=</b></p>
<p><b>ProductSku=</b></p>
<p><b>Family=</b></p>
<p><b>EnclosureKind=</b></p>
<p><b>BaseboardProduct=</b></p>
<p><b>BaseboardManufacturer=</b></p>
<p> <br/> Override values for SMBIOS or Device Tree data on the local system. These are only required when the SMBIOS or Device Tree data is invalid, missing, or to simulate running on another system. Empty values should be used to populate blank entries or add values to populate specific entries.</p>
<p><b>TrustedReports=VendorId=$OEM</b></p>
<p> <br/> Vendor reports matching these expressions will have releases marked as <b>trusted-report</b>. Each *OR* section is delimited by a <b>;</b> and each *AND* section delimited by <b>&amp;</b>, e.g.</p>
<dl> 
<dt>•</dt> 
<dd><b>DistroId=chromeos</b></dd>
</dl>
<p> <br/> Any report uploaded from ChromeOS is trusted.</p>
<dl> 
<dt>•</dt> 
<dd><b>DistroId=chromeos&amp;RemoteId=lvfs</b></dd>
</dl>
<p> <br/> Any report found in the <b>lvfs</b> remote uploaded from a ChromeOS machine is trusted.</p>
<dl> 
<dt>•</dt> 
<dd><b>DistroId=fedora&amp;VendorId=19</b></dd>
</dl>
<p> <br/> Any report uploaded from Fedora 19 is trusted.</p>
<dl> 
<dt>•</dt> 
<dd><b>DistroId=fedora&amp;VendorId=$OEM</b></dd>
</dl>
<p> <br/> Any report uploaded from Fedora by the hardware OEM is trusted.</p>
<dl> 
<dt>•</dt> 
<dd><b>DistroId=fedora;DistroId=rhel&amp;DistroVersion=9</b></dd>
</dl>
<p> <br/> Any report uploaded from Fedora (any version) or from RHEL 9 is trusted.</p>
<p> <br/> NOTE: a <b>VendorId</b> of <b>$OEM</b> represents the OEM vendor ID of the vendor that owns the firmware, for example, where Lenovo QA has generated a signed report for a Lenovo laptop.</p>
<p> <br/> There are also three os-release values available, <b>$ID</b>, <b>$VERSION_ID</b> and <b>$VARIANT_ID</b>, which allow expressions like:</p>
<dl> 
<dt>•</dt> 
<dd><b>DistroId=$ID</b></dd> 
<dt>•</dt> 
<dd><b>DistroId=$ID,DistroVersion=$VERSION_ID</b></dd> 
<dt>•</dt> 
<dd><b>Flags=is-upgrade,from-oem</b></dd>
</dl>
<p> <br/> Any flags listed here must all be matched by the report.</p>
<p><b>P2pPolicy=metadata</b></p>
<p> <br/> This tells the daemon what peer-to-peer policy to use. For instance, using Passim, an optional local caching service. Using peer-to-peer data might reduce the amount of bandwidth used on your network considerably.</p>
<p> <br/> There are three possible values:</p>
<dl> 
<dt>•</dt> 
<dd><b>nothing</b>: Do not publish any files</dd> 
<dt>•</dt> 
<dd><b>metadata</b>: Only publish shared metadata that is common to each machine.</dd> 
<dt>•</dt> 
<dd><b>firmware</b>: Only publish firmware archives <b>after the next reboot</b> of the machine.</dd>
</dl>
<p> <br/> At some point in the future fwupd will change the default to <b>metadata,firmware</b>.</p>
<p><b>TestDevices=false</b></p>
<p> <br/> Create virtual test devices and remote for validating daemon flows. This is only intended for CI testing and development purposes.</p> <h2>UEFI_CAPSULE PARAMETERS</h2>
<p>The <b>[uefi_capsule]</b> section can contain the following parameters:</p>
<p><b>EnableGrubChainLoad=false</b></p>
<p> <br/> Configure GRUB to launch <b>fwupdx64.efi</b> instead of using other methods such as NVRAM or Capsule-On-Disk.</p>
<p><b>DisableShimForSecureBoot=false</b></p>
<p> <br/> The shim loader is required to chainload the fwupd EFI binary unless the <b>fwupd.efi</b> file has been self-signed manually.</p>
<p><b>RequireESPFreeSpace=0</b></p>
<p> <br/> Amount of free space required on the ESP, for example using <b>32</b> for 32Mb. By default this is dynamically set to at least twice the size of the payload.</p>
<p><b>DisableCapsuleUpdateOnDisk=false</b></p>
<p> <br/> Allow ignoring the CapsuleOnDisk support advertised by the firmware.</p>
<p><b>EnableEfiDebugging=false</b></p>
<p> <br/> Enable the low-level debugging of <b>fwupdx64.efi</b> to the <b>FWUPDATE_DEBUG_LOG</b> EFI variable.</p>
<p> <br/> <b>NOTE:</b> enabling this option is going to fill up the NVRAM store much more quickly and should only be enabled when debugging an issue with the EFI binary.</p>
<p> <br/> This value also has no affect when using Capsule-on-Disk as the EFI helper binary is not being used.</p>
<p><b>RebootCleanup=true</b></p>
<p> <br/> Delete any capsule files copy to the ESP, and remove any EFI variables set for the update.</p>
<p> <br/> <b>NOTE:</b> disabling this option is only required when debugging the flash process and normal users should not need to change this setting.</p>
<p><b>ScreenWidth=0</b></p>
<p> <br/> Override the screen width in pixels of the EFI framebuffer as used by the UX capsule.</p>
<p><b>ScreenHeight=0</b></p>
<p> <br/> Override the screen height in pixels of the EFI framebuffer as used by the UX capsule.</p> <h2>UEFI_DB PARAMETERS</h2>
<p>The <b>[uefi_db]</b> section can contain the following parameters:</p>
<p><b>UpdateWindowsCA=false</b></p>
<p> <br/> The flash space used by UEFI updates is limited -- if we update the Windows CA (when we're not dual-booted with Windows) then we are using the flash space we need for UEFI db and dbx updates.</p>
<p> <br/> This setting forces the Windows UEFI certificate to be updatable even if Microsoft Windows is not detected.</p> <h2>MSR PARAMETERS</h2>
<p>The <b>[msr]</b> section can contain the following parameter:</p>
<p><b>MinimumSmeKernelVersion=5.18.0</b></p>
<p> <br/> Minimum kernel version required for reliable AMD SME detection via the SYSCFG MSR.</p>
<p> <br/> This only needs to be modified by enterprise kernels that have cherry picked the feature into a kernel with an old version number.</p> <h2>REDFISH PARAMETERS</h2>
<p>The <b>[redfish]</b> section can contain the following parameters:</p>
<p><b>Uri=</b></p>
<p> <br/> The URI to the Redfish service in the format <b>scheme://ip:port</b> for instance <b>https://192.168.0.133:443</b></p>
<p><b>Username=</b></p>
<p> <br/> The username to use when connecting to the Redfish service.</p>
<p><b>Password=</b></p>
<p> <br/> The password to use when connecting to the Redfish service.</p>
<p><b>BearerToken=</b></p>
<p> <br/> The bearer token to use for authenticating to the Redfish service.</p>
<p><b>CACheck=false</b></p>
<p> <br/> Whether to verify the server certificate or not. This is turned off by default. BMCs using self-signed certificates will not work unless the plugin does not verify it against the system CAs.</p>
<p><b>IpmiDisableCreateUser=false</b></p>
<p> <br/> Do not use IPMI KCS to create an initial user account if no SMBIOS data. Setting this to <b>true</b> prevents creating user accounts on the BMC automatically.</p>
<p><b>ManagerResetTimeout=1800</b></p>
<p> <br/> Amount of time in seconds to wait for a BMC restart.</p> <h2>THUNDERBOLT PARAMETERS</h2>
<p>The <b>[thunderbolt]</b> section can contain the following parameters:</p>
<p><b>MinimumKernelVersion=4.13.0</b></p>
<p> <br/> Minimum kernel version to allow use of this plugin.</p>
<p> <br/> This only needs to be modified by enterprise kernels that have cherry picked the feature into a kernel with an old version number.</p>
<p><b>DelayedActivation=false</b></p>
<p> <br/> Forces delaying activation until shutdown/logout/reboot.</p> <h2>DELL_KESTREL PARAMETERS</h2>
<p>The <b>[dell_kestrel]</b> section can contain the following parameters:</p>
<p><b>UpdateOnDisconnect=true</b></p>
<p> <br/> Delaying firmware activation until the dock cable is unplugged.</p> <h2>TEST PARAMETERS</h2>
<p>The <b>[test]</b> section can contain the following parameters:</p>
<p><b>AnotherWriteRequired=false</b></p>
<p> <br/> Do two passes of the write function.</p>
<p><b>CompositeChild=false</b></p>
<p> <br/> If the device should have a child device.</p>
<p><b>DecompressDelay=0</b></p>
<p> <br/> Delay in milliseconds to use when decompressing the test device.</p>
<p><b>NeedsActivation=false</b></p>
<p> <br/> If the device needs activating before deploying the update.</p>
<p><b>NeedsReboot=false</b></p>
<p> <br/> If the device needs a reboot before deploying the update.</p>
<p><b>RegistrationSupported=</b></p>
<p> <br/> If the device should register with other plugins.</p>
<p><b>RequestDelay=10</b></p>
<p> <br/> Delay in milliseconds to use when requesting user input from the user.</p>
<p><b>RequestSupported=false</b></p>
<p> <br/> If the device interactive request is supported.</p>
<p><b>VerifyDelay=0</b></p>
<p> <br/> Delay in milliseconds to use when verifying the test device.</p>
<p><b>WriteDelay=0</b></p>
<p> <br/> Delay in milliseconds to use when writing the test device.</p>
<p><b>WriteSupported=</b></p>
<p> <br/> If the device write is supported. If unsupported the device write will not start.</p> <h2>NOTES</h2>
<p><b>/etc/fwupd/fwupd.conf</b> may contain either hardcoded or autogenerated credentials and must only be readable by the user that is running the fwupd process, which is typically <b>root</b>.</p> <h2>SEE ALSO</h2>
<p>&lt;<a href="/docs/linux/man/1-fwupdmgr/">fwupdmgr</a>(1)&gt; &lt;fwupd-remotes.d(5)&gt;</p>

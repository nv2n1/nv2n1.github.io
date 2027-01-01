---
title: "Sys::Virt::Error(3)"
name: "sys-virt-error"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-virt-error/"
description: "Sys::Virt::Error – Error object for libvirt APIs"
---

<p>Sys::Virt::Error – Error object for libvirt APIs</p> <h2>DESCRIPTION</h2>
<p>The &quot;Sys::Virt::Error&quot; class provides an encoding of the libvirt errors. Instances of this object can be thrown by pretty much any of the Sys::Virt APIs.</p> <h2>METHODS</h2>
<dl> 
<dt>$err-&gt;stringify</dt> 
<dd>Convert the object into string format suitable for printing on a console to inform a user of the error.</dd> 
<dt>my $level = $err-&gt;level</dt> 
<dd>Return the raw error level represented by this error. One of the ERROR LEVEL CONSTANTS</dd> 
<dt>my $code = $err-&gt;code</dt> 
<dd>Return the raw error code represented by this error. One of the ERROR CODE CONSTANTS</dd> 
<dt>my $from = $err-&gt;domain</dt> 
<dd>Return the error domain raising this error. One of the ERROR DOMAIN CONSTANTS</dd> 
<dt>my $msg = $err-&gt;message</dt> 
<dd>Return an informative message describing the error condition.</dd>
</dl> <h2>CONSTANTS</h2> <h3>ERROR LEVEL CONSTANTS</h3>
<dl> 
<dt>Sys::Virt::Error::LEVEL_NONE</dt> 
<dd>Undefined error level</dd> 
<dt>Sys::Virt::Error::LEVEL_WARNING</dt> 
<dd>Warning error level</dd> 
<dt>Sys::Virt::Error::LEVEL_ERROR</dt> 
<dd>Fatal error level</dd>
</dl> <h3>ERROR DOMAIN CONSTANTS</h3>
<p>The error domain indicates which internal part of libvirt the error report was raised from.</p>
<dl> 
<dt>Sys::Virt::Error::FROM_CONF</dt> 
<dd>Configuration file handling</dd> 
<dt>Sys::Virt::Error::FROM_DOM</dt> 
<dd>Error while operating on a domain</dd> 
<dt>Sys::Virt::Error::FROM_DOMAIN</dt> 
<dd>Domain configuration handling</dd> 
<dt>Sys::Virt::Error::FROM_LXC</dt> 
<dd>LXC virtualization driver</dd> 
<dt>Sys::Virt::Error::FROM_NET</dt> 
<dd>Error while operating on a network</dd> 
<dt>Sys::Virt::Error::FROM_NETWORK</dt> 
<dd>Network configuration handling</dd> 
<dt>Sys::Virt::Error::FROM_NODEDEV</dt> 
<dd>Node device configuration handling</dd> 
<dt>Sys::Virt::Error::FROM_NONE</dt> 
<dd>No specific error domain.</dd> 
<dt>Sys::Virt::Error::FROM_OPENVZ</dt> 
<dd>OpenVZ virtualization driver</dd> 
<dt>Sys::Virt::Error::FROM_PROXY</dt> 
<dd>Xen proxy virtualization driver</dd> 
<dt>Sys::Virt::Error::FROM_QEMU</dt> 
<dd>QEMU virtualization driver</dd> 
<dt>Sys::Virt::Error::FROM_REMOTE</dt> 
<dd>Remote client virtualization driver</dd> 
<dt>Sys::Virt::Error::FROM_RPC</dt> 
<dd>XML-RPC handling code</dd> 
<dt>Sys::Virt::Error::FROM_SECURITY</dt> 
<dd>Security services driver</dd> 
<dt>Sys::Virt::Error::FROM_SEXPR</dt> 
<dd>SEXPR parsing code</dd> 
<dt>Sys::Virt::Error::FROM_STATS_LINUX</dt> 
<dd>Device statistics code</dd> 
<dt>Sys::Virt::Error::FROM_STORAGE</dt> 
<dd>Storage configuration handling</dd> 
<dt>Sys::Virt::Error::FROM_TEST</dt> 
<dd>Test virtualization driver</dd> 
<dt>Sys::Virt::Error::FROM_UML</dt> 
<dd>UML virtualization driver</dd> 
<dt>Sys::Virt::Error::FROM_XEN</dt> 
<dd>Xen hypervisor driver</dd> 
<dt>Sys::Virt::Error::FROM_XEND</dt> 
<dd>XenD daemon driver</dd> 
<dt>Sys::Virt::Error::FROM_XENSTORE</dt> 
<dd>XenStore driver</dd> 
<dt>Sys::Virt::Error::FROM_XENXM</dt> 
<dd>Xen XM configuration file driver</dd> 
<dt>Sys::Virt::Error::FROM_XEN_INOTIFY</dt> 
<dd>Xen Inotify events driver</dd> 
<dt>Sys::Virt::Error::FROM_XML</dt> 
<dd>Low level XML parser</dd> 
<dt>Sys::Virt::Error::FROM_ESX</dt> 
<dd>The VMWare ESX driver</dd> 
<dt>Sys::Virt::Error::FROM_INTERFACE</dt> 
<dd>The host network interface driver</dd> 
<dt>Sys::Virt::Error::FROM_ONE</dt> 
<dd>The Open Nebula driver. This constant is no longer used and retained only for backwards compatibility</dd> 
<dt>Sys::Virt::Error::FROM_PHYP</dt> 
<dd>The IBM Power Hypervisor driver</dd> 
<dt>Sys::Virt::Error::FROM_SECRET</dt> 
<dd>The secret management driver</dd> 
<dt>Sys::Virt::Error::FROM_VBOX</dt> 
<dd>The VirtualBox driver</dd> 
<dt>Sys::Virt::Error::FROM_AUDIT</dt> 
<dd>The audit driver</dd> 
<dt>Sys::Virt::Error::FROM_CPU</dt> 
<dd>The CPU information driver</dd> 
<dt>Sys::Virt::Error::FROM_DOMAIN_SNAPSHOT</dt> 
<dd>The domain snapshot driver</dd> 
<dt>Sys::Virt::Error::FROM_HOOK</dt> 
<dd>The daemon hook driver</dd> 
<dt>Sys::Virt::Error::FROM_NWFILTER</dt> 
<dd>The network filter driver</dd> 
<dt>Sys::Virt::Error::FROM_STREAMS</dt> 
<dd>The data streams driver</dd> 
<dt>Sys::Virt::Error::FROM_SYSINFO</dt> 
<dd>The system information driver</dd> 
<dt>Sys::Virt::Error::FROM_VMWARE</dt> 
<dd>The VMWare driver</dd> 
<dt>Sys::Virt::Error::FROM_XENAPI</dt> 
<dd>The XenAPI driver</dd> 
<dt>Sys::Virt::Error::FROM_EVENT</dt> 
<dd>The event driver</dd> 
<dt>Sys::Virt::Error::FROM_LIBXL</dt> 
<dd>The libxl Xen driver</dd> 
<dt>Sys::Virt::Error::FROM_LOCKING</dt> 
<dd>The lock manager drivers</dd> 
<dt>Sys::Virt::Error::FROM_HYPERV</dt> 
<dd>The Hyper-V driver</dd> 
<dt>Sys::Virt::Error::FROM_CAPABILITIES</dt> 
<dd>The capabilities driver</dd> 
<dt>Sys::Virt::Error::FROM_AUTH</dt> 
<dd>The authentication handling code</dd> 
<dt>Sys::Virt::Error::FROM_URI</dt> 
<dd>The URI handling code</dd> 
<dt>Sys::Virt::Error::FROM_DBUS</dt> 
<dd>The DBus handling code</dd> 
<dt>Sys::Virt::Error::FROM_DEVICE</dt> 
<dd>The device handling code</dd> 
<dt>Sys::Virt::Error::FROM_SSH</dt> 
<dd>The libSSH2 socket client</dd> 
<dt>Sys::Virt::Error::FROM_PARALLELS</dt> 
<dd>The Parallels virtualization driver</dd> 
<dt>Sys::Virt::Error::FROM_LOCKSPACE</dt> 
<dd>The lockspace handling code</dd> 
<dt>Sys::Virt::Error::FROM_INITCTL</dt> 
<dd>The initctl client code</dd> 
<dt>Sys::Virt::Error::FROM_CGROUP</dt> 
<dd>The cgroups code</dd> 
<dt>Sys::Virt::Error::FROM_IDENTITY</dt> 
<dd>The identity management code</dd> 
<dt>Sys::Virt::Error::FROM_ACCESS</dt> 
<dd>The access control code</dd> 
<dt>Sys::Virt::Error::FROM_SYSTEMD</dt> 
<dd>The systemd init service</dd> 
<dt>Sys::Virt::Error::FROM_BHYVE</dt> 
<dd>The FreeBSD BHyve driver</dd> 
<dt>Sys::Virt::Error::FROM_CRYPTO</dt> 
<dd>The cryptographic helper APIs.</dd> 
<dt>Sys::Virt::Error::FROM_FIREWALL</dt> 
<dd>The firewall helper APIs.</dd> 
<dt>Sys::Virt::Error::FROM_POLKIT</dt> 
<dd>The polkit authentication / authorization APIs</dd> 
<dt>Sys::Virt::Error::FROM_THREAD</dt> 
<dd>The thread helper utils</dd> 
<dt>Sys::Virt::Error::FROM_ADMIN</dt> 
<dd>The administrative service</dd> 
<dt>Sys::Virt::Error::FROM_LOGGING</dt> 
<dd>The logging service</dd> 
<dt>Sys::Virt::Error::FROM_XENXL</dt> 
<dd>The Xen XL driver</dd> 
<dt>Sys::Virt::Error::FROM_PERF</dt> 
<dd>The performance events subsystem</dd> 
<dt>Sys::Virt::Error::FROM_LIBSSH</dt> 
<dd>The libSSH socket client</dd> 
<dt>Sys::Virt::Error::FROM_RESCTRL</dt> 
<dd>The resource control subsystem</dd> 
<dt>Sys::Virt::Error::FROM_FIREWALLD</dt> 
<dd>The firewalld service</dd> 
<dt>Sys::Virt::Error::FROM_DOMAIN_CHECKPOINT</dt> 
<dd>The domain checkpoint</dd> 
<dt>Sys::Virt::Error::FROM_TPM</dt> 
<dd>The TPM subsystem</dd> 
<dt>Sys::Virt::Error::FROM_BPF</dt> 
<dd>The BPF subsystem</dd> 
<dt>Sys::Virt::Error::FROM_CH</dt> 
<dd>The Cloud Hypervisor driver</dd>
</dl> <h3>ERROR CODE CONSTANTS</h3>
<p>The error codes allow for specific problems to be identified and handled separately from generic error handling.</p>
<dl> 
<dt>Sys::Virt::Error::ERR_AUTH_FAILED</dt> 
<dd>Authentication failure when connecting to a driver</dd> 
<dt>Sys::Virt::Error::ERR_CALL_FAILED</dt> 
<dd>Operation not supported by driver (DEPRECATED &amp; unused)</dd> 
<dt>Sys::Virt::Error::ERR_CONF_SYNTAX</dt> 
<dd>Configuration file syntax error</dd> 
<dt>Sys::Virt::Error::ERR_DOM_EXIST</dt> 
<dd>The domain already exists</dd> 
<dt>Sys::Virt::Error::ERR_DRIVER_FULL</dt> 
<dd>Too many hypervisor drivers have been registered</dd> 
<dt>Sys::Virt::Error::ERR_GET_FAILED</dt> 
<dd>HTTP GET command failed talking to XenD</dd> 
<dt>Sys::Virt::Error::ERR_GNUTLS_ERROR</dt> 
<dd>GNUTLS encryption error in RPC driver</dd> 
<dt>Sys::Virt::Error::ERR_HTTP_ERROR</dt> 
<dd>Unexpected HTTP error code from XenD</dd> 
<dt>Sys::Virt::Error::ERR_INTERNAL_ERROR</dt> 
<dd>Generic internal error</dd> 
<dt>Sys::Virt::Error::ERR_INVALID_ARG</dt> 
<dd>Invalid argument supplied to function</dd> 
<dt>Sys::Virt::Error::ERR_INVALID_CONN</dt> 
<dd>Invalid connection object</dd> 
<dt>Sys::Virt::Error::ERR_INVALID_DOMAIN</dt> 
<dd>Invalid domain object</dd> 
<dt>Sys::Virt::Error::ERR_INVALID_MAC</dt> 
<dd>Invalid MAC address string</dd> 
<dt>Sys::Virt::Error::ERR_INVALID_NETWORK</dt> 
<dd>Invalid network object</dd> 
<dt>Sys::Virt::Error::ERR_INVALID_NODE_DEVICE</dt> 
<dd>Invalid node device object</dd> 
<dt>Sys::Virt::Error::ERR_INVALID_STORAGE_POOL</dt> 
<dd>Invalid storage pool object</dd> 
<dt>Sys::Virt::Error::ERR_INVALID_STORAGE_VOL</dt> 
<dd>Invalid storage vol object</dd> 
<dt>Sys::Virt::Error::ERR_NETWORK_EXIST</dt> 
<dd>Network with this name/uuid already exists</dd> 
<dt>Sys::Virt::Error::ERR_NO_CONNECT</dt> 
<dd>Unable to connect to requested hypervisor driver</dd> 
<dt>Sys::Virt::Error::ERR_NO_DEVICE</dt> 
<dd>Missing device information</dd> 
<dt>Sys::Virt::Error::ERR_NO_DOMAIN</dt> 
<dd>No such domain with that name/uuid/id</dd> 
<dt>Sys::Virt::Error::ERR_NO_KERNEL</dt> 
<dd>Missing kernel information in domain configuration</dd> 
<dt>Sys::Virt::Error::ERR_NO_MEMORY</dt> 
<dd>Missing memory information in domain configuration</dd> 
<dt>Sys::Virt::Error::ERR_NO_NAME</dt> 
<dd>Missing name in object configuration</dd> 
<dt>Sys::Virt::Error::ERR_NO_NETWORK</dt> 
<dd>No such network with that name/uuid</dd> 
<dt>Sys::Virt::Error::ERR_NO_NODE_DEVICE</dt> 
<dd>No such node device with that name</dd> 
<dt>Sys::Virt::Error::ERR_NO_OS</dt> 
<dd>Missing OS information in domain configuration</dd> 
<dt>Sys::Virt::Error::ERR_NO_ROOT</dt> 
<dd>Missing root device information in domain configuration</dd> 
<dt>Sys::Virt::Error::ERR_NO_SECURITY_MODEL</dt> 
<dd>Missing security model information in domain configuration</dd> 
<dt>Sys::Virt::Error::ERR_NO_SOURCE</dt> 
<dd>Missing source device information in domain configuration</dd> 
<dt>Sys::Virt::Error::ERR_NO_STORAGE_POOL</dt> 
<dd>No such storage pool with that name/uuid</dd> 
<dt>Sys::Virt::Error::ERR_NO_STORAGE_VOL</dt> 
<dd>No such storage volume with that name/path/key</dd> 
<dt>Sys::Virt::Error::ERR_NO_SUPPORT</dt> 
<dd>This operation is not supported by the active driver</dd> 
<dt>Sys::Virt::Error::ERR_NO_TARGET</dt> 
<dd>Missing target device information in domain configuration</dd> 
<dt>Sys::Virt::Error::ERR_NO_XEN</dt> 
<dd>Unable to connect to Xen hypervisor</dd> 
<dt>Sys::Virt::Error::ERR_NO_XENSTORE</dt> 
<dd>Unable to connect to XenStorage daemon</dd> 
<dt>Sys::Virt::Error::ERR_OK</dt> 
<dd>No error code. This should never be see</dd> 
<dt>Sys::Virt::Error::ERR_OPEN_FAILED</dt> 
<dd>Unable to open a configuration file</dd> 
<dt>Sys::Virt::Error::ERR_OPERATIONED_DENIED</dt> 
<dd>The operation is forbidden for the current connection</dd> 
<dt>Sys::Virt::Error::ERR_OPERATION_FAILED</dt> 
<dd>The operation failed to complete</dd> 
<dt>Sys::Virt::Error::ERR_OS_TYPE</dt> 
<dd>Missing/incorrect OS type in domain configuration</dd> 
<dt>Sys::Virt::Error::ERR_PARSE_FAILED</dt> 
<dd>Failed to parse configuration file</dd> 
<dt>Sys::Virt::Error::ERR_POST_FAILED</dt> 
<dd>HTTP POST failure talking to XenD</dd> 
<dt>Sys::Virt::Error::ERR_READ_FAILED</dt> 
<dd>Unable to read from configuration file</dd> 
<dt>Sys::Virt::Error::ERR_RPC</dt> 
<dd>Generic RPC error talking to XenD</dd> 
<dt>Sys::Virt::Error::ERR_SEXPR_SERIAL</dt> 
<dd>Failed to generic SEXPR for XenD</dd> 
<dt>Sys::Virt::Error::ERR_SYSTEM_ERROR</dt> 
<dd>Generic operating system error</dd> 
<dt>Sys::Virt::Error::ERR_UNKNOWN_HOST</dt> 
<dd>Unknown hostname</dd> 
<dt>Sys::Virt::Error::ERR_WRITE_FAILED</dt> 
<dd>Failed to write to configuration file</dd> 
<dt>Sys::Virt::Error::ERR_XEN_CALL</dt> 
<dd>Failure while talking to Xen hypervisor</dd> 
<dt>Sys::Virt::Error::ERR_XML_DETAIL</dt> 
<dd>Detailed XML parsing error</dd> 
<dt>Sys::Virt::Error::ERR_XML_ERROR</dt> 
<dd>Generic XML parsing error</dd> 
<dt>Sys::Virt::Error::WAR_NO_NETWORK</dt> 
<dd>Warning that no network driver is activated</dd> 
<dt>Sys::Virt::Error::WAR_NO_NODE</dt> 
<dd>Warning that no node device driver is activated</dd> 
<dt>Sys::Virt::Error::WAR_NO_STORAGE</dt> 
<dd>Warning that no storage driver is activated</dd> 
<dt>Sys::Virt::Error::ERR_INVALID_INTERFACE</dt> 
<dd>Invalid network interface object</dd> 
<dt>Sys::Virt::Error::ERR_NO_INTERFACE</dt> 
<dd>No interface with the matching name / mac address</dd> 
<dt>Sys::Virt::Error::ERR_OPERATION_INVALID</dt> 
<dd>The requested operation is not valid for the current object state</dd> 
<dt>Sys::Virt::Error::WAR_NO_INTERFACE</dt> 
<dd>The network interface driver is not available</dd> 
<dt>Sys::Virt::Error::ERR_MULTIPLE_INTERFACES</dt> 
<dd>There are multiple interfaces with the requested MAC address</dd> 
<dt>Sys::Virt::Error::ERR_BUILD_FIREWALL</dt> 
<dd>The firewall could not be constructed</dd> 
<dt>Sys::Virt::Error::WAR_NO_NWFILTER</dt> 
<dd>The network filter driver could not be activated</dd> 
<dt>Sys::Virt::Error::ERR_NO_NWFILTER</dt> 
<dd>There is no network filter driver available</dd> 
<dt>Sys::Virt::Error::ERR_INVALID_NWFILTER</dt> 
<dd>The network filter object was invalid</dd> 
<dt>Sys::Virt::Error::WAR_NO_SECRET</dt> 
<dd>There secret management driver is not available</dd> 
<dt>Sys::Virt::Error::ERR_NO_SECRET</dt> 
<dd>No secret with the matching uuid / usage ID</dd> 
<dt>Sys::Virt::Error::ERR_INVALID_SECRET</dt> 
<dd>Invalid secret object</dd> 
<dt>Sys::Virt::Error::ERR_CONFIG_UNSUPPORTED</dt> 
<dd>The requested XML configuration is not supported by the hypervisor</dd> 
<dt>Sys::Virt::Error::ERR_OPERATION_TIMEOUT</dt> 
<dd>The operation could not be completed in a satisfactory time</dd> 
<dt>Sys::Virt::Error::ERR_MIGRATE_PERSIST_FAILED</dt> 
<dd>Unable to persistent the domain configuration after migration successfully completed</dd> 
<dt>Sys::Virt::Error::ERR_HOOK_SCRIPT_FAILED</dt> 
<dd>Execution of a daemon hook script failed</dd> 
<dt>Sys::Virt::Error::ERR_INVALID_DOMAIN_SNAPSHOT</dt> 
<dd>The domain snapshot object pointer was invalid</dd> 
<dt>Sys::Virt::Error::ERR_NO_DOMAIN_SNAPSHOT</dt> 
<dd>No matching domain snapshot was found</dd> 
<dt>Sys::Virt::Error::ERR_INVALID_STREAM</dt> 
<dd>The stream object pointer was invalid</dd> 
<dt>Sys::Virt::Error::ERR_ARGUMENT_UNSUPPORTED</dt> 
<dd>The argument value was not supported by the driver</dd> 
<dt>Sys::Virt::Error::ERR_STORAGE_POOL_BUILT</dt> 
<dd>The storage pool has already been built</dd> 
<dt>Sys::Virt::Error::ERR_STORAGE_PROBE_FAILED</dt> 
<dd>Probing the storage pool failed</dd> 
<dt>Sys::Virt::Error::ERR_SNAPSHOT_REVERT_RISKY</dt> 
<dd>Reverting the snapshot could cause data loss</dd> 
<dt>Sys::Virt::Error::ERR_OPERATION_ABORTED</dt> 
<dd>The asynchronous operation was aborted at admin request</dd> 
<dt>Sys::Virt::Error::ERR_AUTH_CANCELLED</dt> 
<dd>The user cancelled the authentication process</dd> 
<dt>Sys::Virt::Error::ERR_NO_DOMAIN_METADATA</dt> 
<dd>The requested metadata does not exist</dd> 
<dt>Sys::Virt::Error::ERR_MIGRATE_UNSAFE</dt> 
<dd>The migration operation would be unsafe to perform</dd> 
<dt>Sys::Virt::Error::ERR_OVERFLOW</dt> 
<dd>The calculation would overflow</dd> 
<dt>Sys::Virt::Error::ERR_BLOCK_COPY_ACTIVE</dt> 
<dd>Action prevented by block copy job</dd> 
<dt>Sys::Virt::Error::ERR_AGENT_UNRESPONSIVE</dt> 
<dd>The guest agent is not responding</dd> 
<dt>Sys::Virt::Error::ERR_OPERATION_UNSUPPORTED</dt> 
<dd>The operation is not supported on this host</dd> 
<dt>Sys::Virt::Error::ERR_SSH</dt> 
<dd>The SSH operation failed</dd> 
<dt>Sys::Virt::Error::ERR_RESOURCE_BUSY</dt> 
<dd>The resource requested is already in use</dd> 
<dt>Sys::Virt::Error::ERR_ACCESS_DENIED</dt> 
<dd>Not authorized to perform the operation</dd> 
<dt>Sys::Virt::Error::ERR_DBUS_SERVICE</dt> 
<dd>An error from a DBus service API</dd> 
<dt>Sys::Virt::Error::ERR_STORAGE_VOL_EXIST</dt> 
<dd>The storage volume already exists</dd> 
<dt>Sys::Virt::Error::ERR_CPU_INCOMPATIBLE</dt> 
<dd>The CPUs are not compatible</dd> 
<dt>Sys::Virt::Error::ERR_INVALID_SCHEMA</dt> 
<dd>The XML document does not comply with the XML schema</dd> 
<dt>Sys::Virt::Error::ERR_MIGRATE_FINISH_OK</dt> 
<dd>Migration finished but expected to return NULL domain.</dd> 
<dt>Sys::Virt::Error::ERR_AUTH_UNAVAILABLE</dt> 
<dd>Authentication services were not available</dd> 
<dt>Sys::Virt::Error::ERR_NO_SERVER</dt> 
<dd>Libvirt server was not found</dd> 
<dt>Sys::Virt::Error::ERR_NO_CLIENT</dt> 
<dd>Libvirt client was not found</dd> 
<dt>Sys::Virt::Error::ERR_AGENT_UNSYNCED</dt> 
<dd>Libvirt guest agent replies with wrong id to guest-sync command</dd> 
<dt>Sys::Virt::Error::ERR_LIBSSH</dt> 
<dd>The libSSH operation failed</dd> 
<dt>Sys::Virt::Error::ERR_DEVICE_MISSING</dt> 
<dd>Libvirt fail to find the desired device.</dd> 
<dt>Sys::Virt::Error::ERR_INVALID_NWFILTER_BINDING</dt> 
<dd>Invalid nwfilter binding</dd> 
<dt>Sys::Virt::Error::ERR_NO_NWFILTER_BINDING</dt> 
<dd>No nwfilter binding</dd> 
<dt>Sys::Virt::Error::ERR_INVALID_DOMAIN_CHECKPOINT</dt> 
<dd>Invalid domain checkpoint</dd> 
<dt>Sys::Virt::Error::ERR_NO_DOMAIN_BACKUP</dt> 
<dd>Domain checkpoint not found</dd> 
<dt>Sys::Virt::Error::ERR_NO_DOMAIN_CHECKPOINT</dt> 
<dd>Domain backup job id not found</dd> 
<dt>Sys::Virt::Error::ERR_NO_NETWORK_PORT</dt> 
<dd>No matching network port</dd> 
<dt>Sys::Virt::Error::ERR_INVALID_NETWORK_PORT</dt> 
<dd>Invalid network port object</dd> 
<dt>Sys::Virt::Error::ERR_NETWORK_PORT_EXIST</dt> 
<dd>Network port already exists</dd> 
<dt>Sys::Virt::Error::ERR_NO_HOSTNAME</dt> 
<dd>No domain hostname found</dd> 
<dt>Sys::Virt::Error::ERR_CHECKPOINT_INCONSISTENT</dt> 
<dd>The checkpoint is inconsistent</dd> 
<dt>Sys::Virt::Error::ERR_MULTIPLE_DOMAINS</dt> 
<dd>More than one matching domain found</dd> 
<dt>Sys::Virt::Error::ERR_NO_NETWORK_METADATA</dt> 
<dd>The requested metadata does not exist</dd> 
<dt>Sys::Virt::Error::ERR_AGENT_COMMAND_TIMEOUT</dt> 
<dd>Guest agent didn't respond to a non-sync command within timeout</dd> 
<dt>Sys::Virt::Error::ERR_AGENT_COMMAND_FAILED</dt> 
<dd>Guest agent responded with failure to a command</dd> 
<dt>Sys::Virt::Error::ERR_INVALID_ENCR_KEY_SECRET</dt> 
<dd>Secret encryption key is invalid</dd>
</dl> <h2>AUTHORS</h2>
<p>Daniel P. Berrange &lt;berrange@redhat.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006 Red Hat Copyright (C) 2006-2007 Daniel P. Berrange</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either the GNU General Public License as published by the Free Software Foundation (either version 2 of the License, or at your option any later version), or, the Artistic License, as specified in the Perl README file.</p> <h2>SEE ALSO</h2>
<p>Sys::Virt::Domain, Sys::Virt, &quot;http://libvirt.org&quot;</p>

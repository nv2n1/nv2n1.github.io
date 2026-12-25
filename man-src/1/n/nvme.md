---

title: "nvme(1)"
name: "nvme"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme/"
description: "nvme – the NVMe storage command line interface utility (nvme-cli)"
---

<p>nvme – the NVMe storage command line interface utility (nvme-cli)</p> <h2>SYNOPSIS</h2>
<p>built-in plugin:</p><pre><code>nvme &lt;command&gt; &lt;device&gt; [&lt;args&gt;]</code></pre><p>extension plugins:</p><pre><code>nvme &lt;plugin&gt; &lt;command&gt; &lt;device&gt; [&lt;args&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>NVM-Express is a fast, scalable host controller interface designed to address the needs for not only PCI Express based solid state drives, but also NVMe-oF(over fabrics).</p>
<p>This <i>nvme</i> program is a user space utility to provide standards compliant tooling for NVM-Express drives. It was made specifically for Linux as it relies on the IOCTLs defined by the mainline kernel driver.</p> <h2>NVME COMMANDS</h2>
<p>The utility has sub-commands for all admin and io commands defined in the specification and for displaying controller registers. There is also an option to submit completely arbitrary commands. For a list of commands available, run &quot;nvme help&quot;.</p> <h2>NVME CLI SUB-COMMANDS</h2> <h3>Main commands</h3>
<p><b><a href="/docs/linux/man/1-nvme-admin-passthru/">nvme-admin-passthru</a></b>(1)</p>
<p>Admin Passthrough Command</p>
<p><b><a href="/docs/linux/man/1-nvme-compare/">nvme-compare</a></b>(1)</p>
<p>IO Compare</p>
<p><b><a href="/docs/linux/man/1-nvme-error-log/">nvme-error-log</a></b>(1)</p>
<p>Retrieve error logs</p>
<p><b><a href="/docs/linux/man/1-nvme-flush/">nvme-flush</a></b>(1)</p>
<p>Submit flush</p>
<p><b><a href="/docs/linux/man/1-nvme-dsm/">nvme-dsm</a></b>(1)</p>
<p>Submit Data Set Management</p>
<p><b><a href="/docs/linux/man/1-nvme-format/">nvme-format</a></b>(1)</p>
<p>Format namespace(s)</p>
<p><b><a href="/docs/linux/man/1-nvme-fw-activate/">nvme-fw-activate</a></b>(1)</p>
<p>F/W Activate (in old version &lt; 1.2)</p>
<p><b>nvme-fw-commit</b>(1)</p>
<p>F/W Commit (in &gt; 1.2)</p>
<p><b><a href="/docs/linux/man/1-nvme-fw-download/">nvme-fw-download</a></b>(1)</p>
<p>F/W Download</p>
<p><b><a href="/docs/linux/man/1-nvme-fw-log/">nvme-fw-log</a></b>(1)</p>
<p>Retrieve f/w log</p>
<p><b><a href="/docs/linux/man/1-nvme-get-feature/">nvme-get-feature</a></b>(1)</p>
<p>Get Features</p>
<p><b><a href="/docs/linux/man/1-nvme-get-log/">nvme-get-log</a></b>(1)</p>
<p>Generic Get Log</p>
<p><b>nvme-telemetry-log</b>(1)</p>
<p>Telemetry Host-Initiated Log</p>
<p><b>nvme-changed-ns-list-log</b>(1)</p>
<p>Retrieve Changed Namespace List Log</p>
<p><b><a href="/docs/linux/man/1-nvme-smart-log/">nvme-smart-log</a></b>(1)</p>
<p>Retrieve Smart Log</p>
<p><b>nvme-ana-log</b>(1)</p>
<p>Retrieve ANA(Asymmetric Namespace Access) Log</p>
<p><b>nvme-endurance-log</b>(1)</p>
<p>Retrieve endurance Log</p>
<p><b>nvme-effects-log</b>(1)</p>
<p>Retrieve effects Log</p>
<p><b>nvme-self-test-log</b>(1)</p>
<p>Retrieve Device Self-test Log</p>
<p><b><a href="/docs/linux/man/1-nvme-get-ns-id/">nvme-get-ns-id</a></b>(1)</p>
<p>Retrieve namespace identifier</p>
<p><b><a href="/docs/linux/man/1-nvme-help/">nvme-help</a></b>(1)</p>
<p>NVMe CLI Help</p>
<p><b><a href="/docs/linux/man/1-nvme-id-ctrl/">nvme-id-ctrl</a></b>(1)</p>
<p>Identify Controller</p>
<p><b><a href="/docs/linux/man/1-nvme-id-ns/">nvme-id-ns</a></b>(1)</p>
<p>Identify Namespace</p>
<p><b>nvme-id-nvmset</b>(1)</p>
<p>Identify NVM Set List</p>
<p><b>nvme-id-iocs</b>(1)</p>
<p>Identify I/O Command Set</p>
<p><b><a href="/docs/linux/man/1-nvme-create-ns/">nvme-create-ns</a></b>(1)</p>
<p>Create a new namespace</p>
<p><b><a href="/docs/linux/man/1-nvme-delete-ns/">nvme-delete-ns</a></b>(1)</p>
<p>Delete existing namespace</p>
<p><b><a href="/docs/linux/man/1-nvme-attach-ns/">nvme-attach-ns</a></b>(1)</p>
<p>Attach namespace</p>
<p><b><a href="/docs/linux/man/1-nvme-detach-ns/">nvme-detach-ns</a></b>(1)</p>
<p>Detach namespace</p>
<p><b><a href="/docs/linux/man/1-nvme-io-passthru/">nvme-io-passthru</a></b>(1)</p>
<p>IO Passthrough Command</p>
<p><b><a href="/docs/linux/man/1-nvme-list-ns/">nvme-list-ns</a></b>(1)</p>
<p>List all nvme namespaces</p>
<p><b>nvme-ns-descs</b>(1)</p>
<p>Identify Namespace Identification Descriptor</p>
<p><b><a href="/docs/linux/man/1-nvme-list/">nvme-list</a></b>(1)</p>
<p>List all nvme controllers</p>
<p><b><a href="/docs/linux/man/1-nvme-list-ctrl/">nvme-list-ctrl</a></b>(1)</p>
<p>List controller in NVMe subsystem</p>
<p><b>nvme-list-subsys</b>(1)</p>
<p>List NVMe subsystems</p>
<p><b><a href="/docs/linux/man/1-nvme-reset/">nvme-reset</a></b>(1)</p>
<p>Reset a NVMe controller</p>
<p><b>nvme-device-self-test</b>(1)</p>
<p>Issue Device Self-test Command</p>
<p><b><a href="/docs/linux/man/1-nvme-read/">nvme-read</a></b>(1)</p>
<p>Issue IO Read Command</p>
<p><b><a href="/docs/linux/man/1-nvme-write/">nvme-write</a></b>(1)</p>
<p>Issue IO Write Command</p>
<p><b><a href="/docs/linux/man/1-nvme-write-zeroes/">nvme-write-zeroes</a></b>(1)</p>
<p>Issue IO Write Zeroes Command</p>
<p><b><a href="/docs/linux/man/1-nvme-write-uncor/">nvme-write-uncor</a></b>(1)</p>
<p>Issue IO Write Uncorrectable Command</p>
<p><b><a href="/docs/linux/man/1-nvme-resv-acquire/">nvme-resv-acquire</a></b>(1)</p>
<p>Acquire Namespace Reservation</p>
<p><b><a href="/docs/linux/man/1-nvme-resv-register/">nvme-resv-register</a></b>(1)</p>
<p>Register Namespace Reservation</p>
<p><b><a href="/docs/linux/man/1-nvme-resv-release/">nvme-resv-release</a></b>(1)</p>
<p>Release Namespace Reservation</p>
<p><b><a href="/docs/linux/man/1-nvme-resv-report/">nvme-resv-report</a></b>(1)</p>
<p>Report Reservation Capabilities</p>
<p><b><a href="/docs/linux/man/1-nvme-security-recv/">nvme-security-recv</a></b>(1)</p>
<p>Security Receive</p>
<p><b><a href="/docs/linux/man/1-nvme-security-send/">nvme-security-send</a></b>(1)</p>
<p>Security Send</p>
<p><b><a href="/docs/linux/man/1-nvme-dsm/">nvme-dsm</a></b>(1)</p>
<p>Issue Data Set Management Command</p>
<p><b>nvme-copy</b>(1)</p>
<p>Issue Simple Copy Command</p>
<p><b><a href="/docs/linux/man/1-nvme-set-feature/">nvme-set-feature</a></b>(1)</p>
<p>Set Feature</p>
<p><b><a href="/docs/linux/man/1-nvme-show-regs/">nvme-show-regs</a></b>(1)</p>
<p>Show NVMe Controller Registers</p>
<p><b>nvme-discover</b>(1)</p>
<p>Send Get Log Page request to Discovery Controller</p>
<p><b>nvme-connect-all</b>(1)</p>
<p>Discover and connect to all NVMe-over-Fabrics subsystems</p>
<p><b>nvme-connect</b>(1)</p>
<p>Connect to an NVMe-over-Fabrics subsystem</p>
<p><b>nvme-dim</b>(1)</p>
<p>Send Discovery Information Management command to a Discovery Controller</p>
<p><b>nvme-disconnect</b>(1)</p>
<p>Disconnect from an NVMe-over-Fabrics subsystem</p>
<p><b>nvme-disconnect-all</b>(1)</p>
<p>Disconnect from all NVMe-over-Fabrics subsystems</p>
<p><b>nvme-get-property</b>(1)</p>
<p>Reads and shows NVMe-over-Fabrics controller property</p>
<p><b>nvme-media-unit-stat-log</b>(1)</p>
<p>Retrieve and show the configuration and wear of media units</p>
<p><b>nvme-supported-cap-config-log</b>(1)</p>
<p>Retrieve and show the list of Supported Capacity Configuration Descriptors</p>
<p><b>nvme-boot-part-log</b>(1)</p>
<p>Retrieve Boot Partition Log</p>
<p><b>nvme-capacity-mgmt</b>(1)</p>
<p>Capacity Management Command</p>
<p><b>nvme-check-dhchap-key</b>(1)</p>
<p>Generate NVMeoF DH-HMAC-CHAP host key</p>
<p><b>nvme-check-tls-key</b>(1)</p>
<p>Validate NVMeoF TLS PSK</p>
<p><b>nvme-cmdset-ind-id-ns</b>(1)</p>
<p>I/O Command Set Independent Identify Namespace</p>
<p><b>nvme-endurance-event-agg-log</b>(1)</p>
<p>Retrieve Endurance Group Event Aggregate Log</p>
<p><b>nvme-fid-support-effects-log</b>(1)</p>
<p>Retrieve FID Support and Effects log</p>
<p><b>nvme-gen-dhchap-key</b>(1)</p>
<p>Generate NVMeoF DH-HMAC-CHAP host key</p>
<p><b>nvme-gen-hostnqn</b>(1)</p>
<p>Generate NVMeoF host NQN</p>
<p><b>nvme-gen-tls-key</b>(1)</p>
<p>Generate NVMeoF TLS PSK</p>
<p><b>nvme-get-lba-status</b>(1)</p>
<p>Get LBA Status command</p>
<p><b>nvme-id-domain</b>(1)</p>
<p>NVMe Identify Domain List</p>
<p><b>nvme-id-ns-lba-format</b>(1)</p>
<p>NVMe Identify Namespace for the specified LBA Format index</p>
<p><b>nvme-lba-status-log</b>(1)</p>
<p>Retrieve LBA Status Information Log</p>
<p><b>nvme-list-endgrp</b>(1)</p>
<p>NVMe Identify Endurance Group List</p>
<p><b>nvme-ns-rescan</b>(1)</p>
<p>Rescans the NVME namespaces</p>
<p><b>nvme-nvm-id-ctrl</b>(1)</p>
<p>NVMe Identify Controller NVM Command Set</p>
<p><b>nvme-nvm-id-ns</b>(1)</p>
<p>NVMe Identify Namespace NVM Command Set</p>
<p><b>nvme-nvm-id-ns-lba-format</b>(1)</p>
<p>NVMe Identify Namespace NVM Command Set for the specified LBA Format index</p>
<p><b>nvme-persistent-event-log</b>(1)</p>
<p>Retrieve Persistent Event Log</p>
<p><b>nvme-predictable-lat-log</b>(1)</p>
<p>Retrieve Predictable Latency per Nvmset Log</p>
<p><b>nvme-pred-lat-event-agg-log</b>(1)</p>
<p>Retrieve Predictable Latency Event Aggregate Log</p>
<p><b>nvme-primary-ctrl-caps</b>(1)</p>
<p>NVMe Identify Primary Controller Capabilities</p>
<p><b><a href="/docs/linux/man/1-nvme-reset/">nvme-reset</a></b>(1)</p>
<p>Resets the controller</p>
<p><b>nvme-rpmb</b>(1)</p>
<p>Replay Protection Memory Block commands</p>
<p><b>nvme-sanitize-log</b>(1)</p>
<p>Retrieve sanitize log</p>
<p><b>nvme-set-property</b>(1)</p>
<p>Set a property and show the resulting value</p>
<p><b>nvme-show-hostnqn</b>(1)</p>
<p>Show NVMeoF host NQN</p>
<p><b><a href="/docs/linux/man/1-nvme-subsystem-reset/">nvme-subsystem-reset</a></b>(1)</p>
<p>Resets the subsystem</p>
<p><b>nvme-supported-log-pages</b>(1)</p>
<p>Retrieve the Supported Log pages details</p>
<p><b>nvme-verify</b>(1)</p>
<p>verify command</p>
<p><b>nvme-show-topology</b>(1)</p>
<p>Show NVMe topology</p> <h3>Plugins/Vendor extension commands</h3>
<p><b>nvme-intel-id-ctrl</b>(1)</p>
<p>Intel - NVMe Identify Controller</p>
<p><b>nvme-intel-internal-log</b>(1)</p>
<p>Retrieve Intel device’s internal log and save to file</p>
<p><b>nvme-intel-lat-stats</b>(1)</p>
<p>Retrieve NVMe Identify Controller, return result and structure</p>
<p><b>nvme-intel-market-name</b>(1)</p>
<p>Intel vendor specific marketing name log page</p>
<p><b>nvme-intel-smart-log-add</b>(1)</p>
<p>NVMe Intel Additional SMART log page</p>
<p><b>nvme-intel-temp-stats</b>(1)</p>
<p>NVMe Intel Additional SMART log page for temp stats</p>
<p><b>nvme-huawei-id-ctrl</b>(1)</p>
<p>NVMe huawei Identify Controller</p>
<p><b>nvme-huawei-list</b>(1)</p>
<p>List all recognized Huawei NVMe devices</p>
<p><b>nvme-dera-stat</b>(1)</p>
<p>NVMe Dera Device status and Additional SMART log page request</p>
<p><b>nvme-micron-clear-pcie-errors</b>(1)</p>
<p>Clears correctable PCIe correctable errors of given Micron device</p>
<p><b>nvme-micron-internal-log</b>(1)</p>
<p>Retrieve Micron device’s internal logs and save to given zip file</p>
<p><b>nvme-micron-nand-stats</b>(1)</p>
<p>Retrieves NAND statistics of given micron device</p>
<p><b>nvme-micron-pcie-stats</b>(1)</p>
<p>Retrieves pcie error statistics for given micron device</p>
<p><b>nvme-micron-selective-download</b>(1)</p>
<p>Performs selective firmware download</p>
<p><b>nvme-micron-smart-add-log</b>(1)</p>
<p>Retrieves NAND statistics</p>
<p><b>nvme-micron-temperature-stats</b>(1)</p>
<p>Retrieves temperature information of given micron device</p>
<p><b>nvme-ocp-internal-log</b>(1)</p>
<p>Retrieves and parses OCP Telemetry DA1 and DA2 logs.</p>
<p><b>nvme-ocp-telemetry-string-log</b>(1)</p>
<p>Retrieves and parses OCP Telemetry String Log page.</p>
<p><b>nvme-netapp-ontapdevices</b>(1)</p>
<p>Display information about ONTAP devices</p>
<p><b>nvme-netapp-smdevices</b>(1)</p>
<p>Display information for each NVMe path to an E-Series volume</p>
<p><b>nvme-sndk-capabilities</b>(1)</p>
<p>Display Sandisk plugin command capabilities</p>
<p><b>nvme-sndk-clear-assert-dump</b>(1)</p>
<p>Clears the assert dump (if present)</p>
<p><b>nvme-sndk-clear-fw-activate-history</b>(1)</p>
<p>Clears the firmware activate history table</p>
<p><b>nvme-sndk-clear-pcie-correctable-errors</b>(1)</p>
<p>Clears the pcie correctable errors returned in the smart-log-add command</p>
<p><b>nvme-sndk-cloud-SSD-plugin-version</b>(1)</p>
<p>Display Sandisk plugin Cloud SSD Plugin Version</p>
<p><b>nvme-sndk-cloud-boot-SSD-version</b>(1)</p>
<p>Display Sandisk Cloud Boot SSD Version</p>
<p><b>nvme-sndk-cu-smart-log</b>(1)</p>
<p>Display Sandisk Customer Unique Smart log pagee</p>
<p><b>nvme-sndk-drive-resize</b>(1)</p>
<p>Send NVMe Sandisk Resize Vendor Unique Command</p>
<p><b>nvme-sndk-get-drive-status</b>(1)</p>
<p>Send the NVMe Sandisk get-drive-status command</p>
<p><b>nvme-sndk-get-dev-capabilities-log</b>(1)</p>
<p>Display device capabilities og page data in human readable format</p>
<p><b>nvme-sndk-get-error-recovery-log</b>(1)</p>
<p>Display error recovery log page data in human readable format</p>
<p><b>nvme-sndk-get-latency-monitor-log</b>(1)</p>
<p>Display latency monitor log page data in human readable format</p>
<p><b>nvme-sndk-get-unsupported-reqs-log</b>(1)</p>
<p>Display unsupported requirements log page data in human readable format</p>
<p><b>nvme-sndk-log-page-directory</b>(1)</p>
<p>Retrieves the list of Log IDs supported by the drive</p>
<p><b>nvme-sndk-namespace-resize</b>(1)</p>
<p>Resizes the device’s namespace</p>
<p><b>nvme-sndk-set-latency-monitor-feature</b>(1)</p>
<p>Set Latency Monitor feature</p>
<p><b>nvme-sndk-vs-cloud-log</b>(1)</p>
<p>Display the cloud log page</p>
<p><b>nvme-sndk-vs-device-waf</b>(1)</p>
<p>Display calculated device Write Amplication Factor</p>
<p><b>nvme-sndk-vs-drive-info</b>(1)</p>
<p>Send the NVMe Sandisk vs-drive-info command</p>
<p><b>nvme-sndk-vs-error-reason-identifier</b>(1)</p>
<p>Retrieve Sandisk device’s telemetry log error reason identifier field</p>
<p><b>nvme-sndk-vs-fw-activate-history</b>(1)</p>
<p>Execute NVMe Sandisk vs-fw-activate-history Vendor Unique Command</p>
<p><b>nvme-sndk-vs-hw-rev-log</b>(1)</p>
<p>Display hardware revision log page</p>
<p><b>nvme-sndk-vs-internal-log</b>(1)</p>
<p>Retrieve Sandisk device’s internal firmware log and save to file</p>
<p><b>nvme-sndk-vs-nand-stats</b>(1)</p>
<p>Send NVMe Sandisk vs-nand-stats Vendor Unique Command</p>
<p><b>nvme-sndk-vs-pcie-stats</b>(1)</p>
<p>Send the NVMe Sandisk vs-pcie-stats command</p>
<p><b>nvme-sndk-vs-smart-add-log</b>(1)</p>
<p>Send NVMe Sandisk smart add log Vendor Unique Command</p>
<p><b>nvme-sndk-vs-telemetry-controller-option</b>(1)</p>
<p>Disable/Enable the controller initiated option of the telemetry log page</p>
<p><b>nvme-sndk-vs-temperature-stats</b>(1)</p>
<p>Display temperature-related statistics</p>
<p><b>nvme-toshiba-clear-pcie-correctable-errors</b>(1)</p>
<p>Reset the PCIe correctable errors count to zero</p>
<p><b>nvme-toshiba-vs-internal-log</b>(1)</p>
<p>Retrieve a Toshiba device’s vendor specific internal log</p>
<p><b>nvme-toshiba-vs-smart-add-log</b>(1)</p>
<p>Retrieve a Toshiba device’s vendor specific extended SMART log page</p>
<p><b>nvme-transcend-badblock</b>(1)</p>
<p>Retrieve Transcend NVMe device’s bad blocks</p>
<p><b>nvme-transcend-healthvalue</b>(1)</p>
<p>Use NVMe SMART table to analyze the health value of Transcend device</p>
<p><b>nvme-virtium-show-identify</b>(1)</p>
<p>Show a complete detail of identify device information in json format</p>
<p><b>nvme-virtium-save-smart-to-vtview-log</b>(1)</p>
<p>Periodically save smart attributes into a log file</p>
<p><b>nvme-wdc-cap-diag</b>(1)</p>
<p>Retrieve WDC device’s diagnostic log and save to file</p>
<p><b>nvme-wdc-capabilities</b>(1)</p>
<p>Display WDC plugin command capabilities</p>
<p><b>nvme-wdc-clear-assert-dump</b>(1)</p>
<p>Clears the assert dump (if present)</p>
<p><b>nvme-wdc-clear-fw-activate-history</b>(1)</p>
<p>Clears the firmware activate history table</p>
<p><b>nvme-wdc-clear-pcie-corr</b>(1)</p>
<p>Clears the pcie correctable errors field</p>
<p><b>nvme-wdc-clear-pcie-correctable-errors</b>(1)</p>
<p>Clears the pcie correctable errors returned in the smart-log-add command</p>
<p><b>nvme-wdc-cloud-SSD-plugin-version</b>(1)</p>
<p>Display WDC plugin Cloud SSD Plugin Version</p>
<p><b>nvme-wdc-cu-smart-log</b>(1)</p>
<p>Display WDC plugin Customer Unique Log Page</p>
<p><b>nvme-wdc-drive-essentials</b>(1)</p>
<p>Retrieve WDC device’s drive essentials bin files</p>
<p><b>nvme-wdc-drive-log</b>(1)</p>
<p>Retrieve WDC device’s drive log and save to file</p>
<p><b>nvme-wdc-drive-resize</b>(1)</p>
<p>Send NVMe WDC Resize Vendor Unique Command</p>
<p><b>nvme-wdc-enc-get-log</b>(1)</p>
<p>Send NVMe WDC enc-get-log Vendor Unique Command</p>
<p><b>nvme-wdc-get-crash-dump</b>(1)</p>
<p>Retrieve WDC device’s crash dump</p>
<p><b>nvme-wdc-get-drive-status</b>(1)</p>
<p>Send the NVMe WDC get-drive-status command</p>
<p><b>nvme-wdc-get-latency-monitor-log</b>(1)</p>
<p>Display latency monitor log page data in human readable format</p>
<p><b>nvme-wdc-get-pfail-dump</b>(1)</p>
<p>Retrieve WDC device’s pfail crash dump</p>
<p><b>nvme-wdc-id-ctrl</b>(1)</p>
<p>Send NVMe Identify Controller, return result and structure</p>
<p><b>nvme-wdc-log-page-directory</b>(1)</p>
<p>Retrieves the list of Log IDs supported by the drive</p>
<p><b>nvme-wdc-namespace-resize</b>(1)</p>
<p>Resizes the device’s namespace</p>
<p><b>nvme-wdc-purge-monitor</b>(1)</p>
<p>Send NVMe WDC Purge-Monitor Vendor Unique Command</p>
<p><b>nvme-wdc-purge</b>(1)</p>
<p>Send NVMe WDC Purge Vendor Unique Command</p>
<p><b>nvme-wdc-smart-add-log</b>(1)</p>
<p>Send NVMe WDC smart add log Vendor Unique Command</p>
<p><b>nvme-wdc-vs-drive-info</b>(1)</p>
<p>Send the NVMe WDC vs-drive-info command</p>
<p><b>nvme-wdc-vs-error-reason-identifier</b>(1)</p>
<p>Retrieve WDC device’s telemetry log error reason identifier field</p>
<p><b>nvme-wdc-vs-fw-activate-history</b>(1)</p>
<p>Execute NVMe WDC vs-fw-activate-history Vendor Unique Command</p>
<p><b>nvme-wdc-vs-internal-log</b>(1)</p>
<p>Retrieve WDC device’s internal firmware log and save to file</p>
<p><b>nvme-wdc-vs-nand-stats</b>(1)</p>
<p>Send NVMe WDC vs-nand-stats Vendor Unique Command</p>
<p><b>nvme-wdc-vs-telemetry-controller-option</b>(1)</p>
<p>Disable/Enable the controller initiated option of the telemetry log page</p>
<p><b>nvme-wdc-vs-temperature-stats</b>(1)</p>
<p>Display temperature-related statistics</p>
<p><b>nvme-zns-changed-zone-list</b>(1)</p>
<p>Retrieve Changed Zone log for the given device</p>
<p><b>nvme-zns-close-zone</b>(1)</p>
<p>Closes one or all zones</p>
<p><b>nvme-zns-finish-zone</b>(1)</p>
<p>Finishes one or all zones</p>
<p><b>nvme-zns-id-ctrl</b>(1)</p>
<p>Send NVMe Zoned Command Set Identify Controller</p>
<p><b>nvme-zns-id-ns</b>(1)</p>
<p>Send NVMe Zoned Command Set Identify Namespace</p>
<p><b>nvme-zns-offline-zone</b>(1)</p>
<p>Offlines one or all zones</p>
<p><b>nvme-zns-open-zone</b>(1)</p>
<p>Opens one or all zones</p>
<p><b>nvme-zns-report-zones</b>(1)</p>
<p>Retrieve and display the Report Zones data structure</p>
<p><b>nvme-zns-reset-zone</b>(1)</p>
<p>Resets one or all zones</p>
<p><b>nvme-zns-set-zone-desc</b>(1)</p>
<p>Set extended descriptor data for a zone</p>
<p><b>nvme-zns-zone-append</b>(1)</p>
<p>Send an NVMe write command, provide results</p>
<p><b>nvme-zns-zone-mgmt-recv</b>(1)</p>
<p>Zone Management Receive command</p>
<p><b>nvme-zns-zone-mgmt-send</b>(1)</p>
<p>Zone Management Send command</p>
<p><b>nvme-zns-zrwa-flush-zone</b>(1)</p>
<p>Flush LBAs associated with a ZRWA to a zone</p>
<p><b>nvme-inspur-nvme-vendor-log</b>(1)</p>
<p>NVMe Inspur Device Vendor log page request</p>
<p><b>nvme-dapustor-smart-log-add</b>(1)</p>
<p>NVMe DapuStor Additional SMART log page</p>
<p><b>nvme-solidigm-id-ctrl</b>(1)</p>
<p>Solidigm - NVMe Identify Controller</p>
<p><b>nvme-solidigm-smart-log-add</b>(1)</p>
<p>Retrieve Solidigm SMART Log</p>
<p><b>nvme-solidigm-vs-internal-log</b>(1)</p>
<p>Retrieve Debug log binaries</p>
<p><b>nvme-solidigm-garbage-collect-log</b>(1)</p>
<p>Retrieve Garbage Collection Log</p>
<p><b>nvme-solidigm-market-log</b>(1)</p>
<p>Retrieve Market Log</p>
<p><b>nvme-solidigm-latency-tracking-log</b>(1)</p>
<p>Enable/Retrieve Latency tracking Log</p>
<p><b>nvme-solidigm-parse-telemetry-log</b>(1)</p>
<p>Parse Telemetry Log binary</p>
<p><b>nvme-solidigm-log-page-directory</b>(1)</p>
<p>Retrieve log page directory</p>
<p><b>nvme-solidigm-temp-stats</b>(1)</p>
<p>Retrieve Temperature Statistics log</p>
<p><b>nvme-solidigm-vs-drive-info</b>(1)</p>
<p>Retrieve drive information</p>
<p><b>nvme-solidigm-workload-tracker</b>(1)</p>
<p>Real Time capture Workload Tracker samples</p>
<p><b>nvme-sed-discover</b>(1)</p>
<p>Discover SED Opal Locking Features</p>
<p><b>nvme-sed-initialize</b>(1)</p>
<p>Initialize a SED Opal Device for locking</p>
<p><b>nvme-sed-revert</b>(1)</p>
<p>Revert a SED Opal Device from locking</p>
<p><b>nvme-sed-lock</b>(1)</p>
<p>Lock a SED Opal Device</p>
<p><b>nvme-sed-unlock</b>(1)</p>
<p>Unlock a SED Opal Device</p>
<p><b>nvme-sed-password</b>(1)</p>
<p>Change the SED Opal Device password</p>
<p><b>nvme-mangoboost-id-ctrl</b>(1)</p>
<p>MangoBoost - NVMe Identify Controller</p> <h2>RETURNS</h2>
<p>All commands will behave the same, they will return 0 on success and 1 on failure.</p> <h2>FURTHER DOCUMENTATION</h2>
<p>See the freely available references on the <b>Official NVM-Express Site</b>[1].</p> <h2>AUTHORS</h2>
<p>This is written and maintained by <b>Keith Busch</b>[2].</p> <h2>REPORTING BUGS</h2>
<p>Patches and issues may be submitted to the official repository at <b>https://github.com/linux-nvme/nvme-cli</b> or the Linux NVMe mailing list <b>linux-nvme</b>[3]</p> <h2>NVME</h2>
<p>Part of the nvme suite</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Official NVM-Express Site</dd>
</dl>
<p>http://nvmexpress.org</p>
<dl> 
<dt> 2.</dt> 
<dd>Keith Busch</dd>
</dl>
<p>mailto:kbusch@kernel.org</p>
<dl> 
<dt> 3.</dt> 
<dd>linux-nvme</dd>
</dl>
<p>mailto:linux-nvme@lists.infradead.org</p>

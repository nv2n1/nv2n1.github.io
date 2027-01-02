---
title: "drbdsetup(8)"
name: "drbdsetup"
section: "8"
letter: "d"
url: "/docs/linux/man/8-drbdsetup/"
description: "drbdsetup – Setup tool for DRBD"
---

<p>drbdsetup – Setup tool for DRBD</p> <h2>SYNOPSIS</h2>
<p>drbdsetup new-resource resource [--cpu-mask {val}] [--on-no-data-accessible {io-error | suspend-io}]</p><p>drbdsetup new-minor resource minor volume</p><p>drbdsetup del-resource resource</p><p>drbdsetup del-minor minor</p><p>drbdsetup attach minor lower_dev meta_data_dev meta_data_index [--size {val}] [--max-bio-bvecs {val}] [--on-io-error {pass_on | call-local-io-error | detach}] [--fencing {dont-care | resource-only | resource-and-stonith}] [--disk-barrier] [--disk-flushes] [--disk-drain] [--md-flushes] [--resync-rate {val}] [--resync-after {val}] [--al-extents {val}] [--al-updates] [--discard-zeroes-if-aligned] [--disable-write-same] [--c-plan-ahead {val}] [--c-delay-target {val}] [--c-fill-target {val}] [--c-max-rate {val}] [--c-min-rate {val}] [--disk-timeout {val}] [--read-balancing {prefer-local | prefer-remote | round-robin | least-pending | when-congested-remote | 32K-striping | 64K-striping | 128K-striping | 256K-striping | 512K-striping | 1M-striping}] [--rs-discard-granularity {val}]</p><p>drbdsetup connect resource local_addr remote_addr [--tentative] [--discard-my-data] [--protocol {A | B | C}] [--timeout {val}] [--max-epoch-size {val}] [--max-buffers {val}] [--unplug-watermark {val}] [--connect-int {val}] [--ping-int {val}] [--sndbuf-size {val}] [--rcvbuf-size {val}] [--ko-count {val}] [--allow-two-primaries] [--cram-hmac-alg {val}] [--shared-secret {val}] [--after-sb-0pri {disconnect | discard-younger-primary | discard-older-primary | discard-zero-changes | discard-least-changes | discard-local | discard-remote}] [--after-sb-1pri {disconnect | consensus | discard-secondary | call-pri-lost-after-sb | violently-as0p}] [--after-sb-2pri {disconnect | call-pri-lost-after-sb | violently-as0p}] [--always-asbp] [--rr-conflict {disconnect | call-pri-lost | violently}] [--ping-timeout {val}] [--data-integrity-alg {val}] [--tcp-cork] [--on-congestion {block | pull-ahead | disconnect}] [--congestion-fill {val}] [--congestion-extents {val}] [--csums-alg {val}] [--csums-after-crash-only] [--verify-alg {val}] [--use-rle] [--socket-check-timeout {val}]</p><p>drbdsetup disk-options minor [--on-io-error {pass_on | call-local-io-error | detach}] [--fencing {dont-care | resource-only | resource-and-stonith}] [--disk-barrier] [--disk-flushes] [--disk-drain] [--md-flushes] [--resync-rate {val}] [--resync-after {val}] [--al-extents {val}] [--al-updates] [--discard-zeroes-if-aligned] [--disable-write-same] [--c-plan-ahead {val}] [--c-delay-target {val}] [--c-fill-target {val}] [--c-max-rate {val}] [--c-min-rate {val}] [--disk-timeout {val}] [--read-balancing {prefer-local | prefer-remote | round-robin | least-pending | when-congested-remote | 32K-striping | 64K-striping | 128K-striping | 256K-striping | 512K-striping | 1M-striping}] [--rs-discard-granularity {val}]</p><p>drbdsetup net-options local_addr remote_addr [--protocol {A | B | C}] [--timeout {val}] [--max-epoch-size {val}] [--max-buffers {val}] [--unplug-watermark {val}] [--connect-int {val}] [--ping-int {val}] [--sndbuf-size {val}] [--rcvbuf-size {val}] [--ko-count {val}] [--allow-two-primaries] [--cram-hmac-alg {val}] [--shared-secret {val}] [--after-sb-0pri {disconnect | discard-younger-primary | discard-older-primary | discard-zero-changes | discard-least-changes | discard-local | discard-remote}] [--after-sb-1pri {disconnect | consensus | discard-secondary | call-pri-lost-after-sb | violently-as0p}] [--after-sb-2pri {disconnect | call-pri-lost-after-sb | violently-as0p}] [--always-asbp] [--rr-conflict {disconnect | call-pri-lost | violently}] [--ping-timeout {val}] [--data-integrity-alg {val}] [--tcp-cork] [--on-congestion {block | pull-ahead | disconnect}] [--congestion-fill {val}] [--congestion-extents {val}] [--csums-alg {val}] [--csums-after-crash-only] [--verify-alg {val}] [--use-rle] [--socket-check-timeout {val}]</p><p>drbdsetup resource-options resource [--cpu-mask {val}] [--on-no-data-accessible {io-error | suspend-io}]</p><p>drbdsetup disconnect local_addr remote_addr [--force]</p><p>drbdsetup detach minor [--force]</p><p>drbdsetup primary minor [--force]</p><p>drbdsetup secondary minor</p><p>drbdsetup down resource</p><p>drbdsetup verify minor [--start {val}] [--stop {val}]</p><p>drbdsetup invalidate minor</p><p>drbdsetup invalidate-remote minor</p><p>drbdsetup wait-connect minor [--wfc-timeout {val}] [--degr-wfc-timeout {val}] [--outdated-wfc-timeout {val}] [--wait-after-sb {val}]</p><p>drbdsetup wait-sync minor [--wfc-timeout {val}] [--degr-wfc-timeout {val}] [--outdated-wfc-timeout {val}] [--wait-after-sb {val}]</p><p>drbdsetup role minor</p><p>drbdsetup cstate minor</p><p>drbdsetup dstate minor</p><p>drbdsetup resize minor [--size {val}] [--assume-peer-has-space] [--assume-clean] [--al-stripes {val}] [--al-stripe-size-kB {val}]</p><p>drbdsetup check-resize minor</p><p>drbdsetup pause-sync minor</p><p>drbdsetup resume-sync minor</p><p>drbdsetup outdate minor</p><p>drbdsetup show-gi minor</p><p>drbdsetup get-gi minor</p><p>drbdsetup show {resource | minor | all}</p><p>drbdsetup suspend-io minor</p><p>drbdsetup resume-io minor</p><p>drbdsetup status {resource | all} [--color {val}]</p><p>drbdsetup events2 {resource | all}</p><p>drbdsetup events {resource | minor | all}</p><p>drbdsetup new-current-uuid minor [--clear-bitmap]</p><h2>DESCRIPTION</h2>
<p>drbdsetup is used to associate DRBD devices with their backing block devices, to set up DRBD device pairs to mirror their backing block devices, and to inspect the configuration of running DRBD devices.</p> <h2>NOTE</h2>
<p>drbdsetup is a low level tool of the DRBD program suite. It is used by the data disk and drbd scripts to communicate with the device driver.</p> <h2>COMMANDS</h2>
<p>Each drbdsetup sub-command might require arguments and bring its own set of options. All values have default units which might be overruled by K, M or G. These units are defined in the usual way (e.g. K = 2^10 = 1024).</p> <h3>Common options</h3>
<p>All drbdsetup sub-commands accept these two options</p>
<p><b>--create-device</b></p>
<p>In case the specified DRBD device (minor number) does not exist yet, create it implicitly.</p> <h3>new-resource</h3>
<p>Resources are the primary objects of any DRBD configuration. A resource must be created with the <b>new-resource</b> command before any volumes or minor devices can be created. Connections are referenced by name.</p> <h3>new-minor</h3>
<p>A <i>minor</i> is used as a synonym for replicated block device. It is represented in the /dev/ directory by a block device. It is the application's interface to the DRBD-replicated block devices. These block devices get addressed by their minor numbers on the drbdsetup commandline.</p>
<p>A pair of replicated block devices may have different minor numbers on the two machines. They are associated by a common <i>volume-number</i>. Volume numbers are local to each connection. Minor numbers are global on one node.</p> <h3>del-resource</h3>
<p>Destroys a resource object. This is only possible if the resource has no volumes.</p> <h3>del-minor</h3>
<p>Minors can only be destroyed if its disk is detached.</p> <h3>attach, disk-options</h3>
<p>Attach associates <i>device</i> with <i>lower_device</i> to store its data blocks on. The <b>-d</b> (or <b>--disk-size</b>) should only be used if you wish not to use as much as possible from the backing block devices. If you do not use <b>-d</b>, the <i>device</i> is only ready for use as soon as it was connected to its peer once. (See the <b>net</b> command.)</p>
<p>With the disk-options command it is possible to change the options of a minor while it is attached.</p>
<p><b>--disk-size </b><b></b><i>size</i></p>
<p>You can override DRBD's size determination method with this option. If you need to use the device before it was ever connected to its peer, use this option to pass the <i>size</i> of the DRBD device to the driver. Default unit is sectors (1s = 512 bytes).</p><p>If you use the <i>size</i> parameter in drbd.conf, we strongly recommend to add an explicit unit postfix. drbdadm and drbdsetup used to have mismatching default units.</p> <p><b>--on-io-error </b><b></b><i>err_handler</i></p>
<p>If the driver of the <i>lower_device</i> reports an error to DRBD, DRBD will mark the disk as inconsistent, call a helper program, or detach the device from its backing storage and perform all further IO by requesting it from the peer. The valid <i>err_handlers</i> are: <b>pass_on</b>, <b>call-local-io-error</b> and <b>detach</b>.</p>
<p><b>--fencing </b><b></b><i>fencing_policy</i></p>
<p>Under <b>fencing</b> we understand preventive measures to avoid situations where both nodes are primary and disconnected (AKA split brain).</p><p>Valid fencing policies are:</p>
<p><b>dont-care</b></p>
<p>This is the default policy. No fencing actions are done.</p>
<p><b>resource-only</b></p>
<p>If a node becomes a disconnected primary, it tries to outdate the peer's disk. This is done by calling the fence-peer handler. The handler is supposed to reach the other node over alternative communication paths and call 'drbdadm outdate res' there.</p>
<p><b>resource-and-stonith</b></p>
<p>If a node becomes a disconnected primary, it freezes all its IO operations and calls its fence-peer handler. The fence-peer handler is supposed to reach the peer over alternative communication paths and call 'drbdadm outdate res' there. In case it cannot reach the peer, it should stonith the peer. IO is resumed as soon as the situation is resolved. In case your handler fails, you can resume IO with the <b>resume-io</b> command.</p> <p><b>--disk-barrier</b>, <br/> <b>--disk-flushes</b>, <br/> <b>--disk-drain</b></p>
<p>DRBD has four implementations to express write-after-write dependencies to its backing storage device. DRBD will use the first method that is supported by the backing storage device and that is not disabled. By default the <i>flush</i> method is used.</p><p>Since drbd-8.4.2 <b>disk-barrier</b> is disabled by default because since linux-2.6.36 (or 2.6.32 RHEL6) there is no reliable way to determine if queuing of IO-barriers works. <i>Dangerous</i> only enable if you are told so by one that knows for sure.</p>
<p>When selecting the method you should not only base your decision on the measurable performance. In case your backing storage device has a volatile write cache (plain disks, RAID of plain disks) you should use one of the first two. In case your backing storage device has battery-backed write cache you may go with option 3. Option 4 (disable everything, use &quot;none&quot;) <i>is dangerous</i> on most IO stacks, may result in write-reordering, and if so, can theoretically be the reason for data corruption, or disturb the DRBD protocol, causing spurious disconnect/reconnect cycles. <i>Do not use</i> <b>no-disk-drain</b>.</p>
<p>Unfortunately device mapper (LVM) might not support barriers.</p>
<p>The letter after &quot;wo:&quot; in /proc/drbd indicates with method is currently in use for a device: b, f, d, n. The implementations:</p>
<p>barrier</p>
<p>The first requires that the driver of the backing storage device support barriers (called 'tagged command queuing' in SCSI and 'native command queuing' in SATA speak). The use of this method can be enabled by setting the <b>disk-barrier</b> options to <b>yes</b>.</p>
<p>flush</p>
<p>The second requires that the backing device support disk flushes (called 'force unit access' in the drive vendors speak). The use of this method can be disabled setting <b>disk-flushes</b> to <b>no</b>.</p>
<p>drain</p>
<p>The third method is simply to let write requests drain before write requests of a new reordering domain are issued. That was the only implementation before 8.0.9.</p>
<p>none</p>
<p>The fourth method is to not express write-after-write dependencies to the backing store at all, by also specifying <b>--no-disk-drain</b>. This <i>is dangerous</i> on most IO stacks, may result in write-reordering, and if so, can theoretically be the reason for data corruption, or disturb the DRBD protocol, causing spurious disconnect/reconnect cycles. <i>Do not use</i> <b>--no-disk-drain</b>.</p> <p><b>--md-flushes</b></p>
<p>Disables the use of disk flushes and barrier BIOs when accessing the meta data device. See the notes on <b>--disk-flushes</b>.</p>
<p><b>--max-bio-bvecs</b></p>
<p>In some special circumstances the device mapper stack manages to pass BIOs to DRBD that violate the constraints that are set forth by DRBD's merge_bvec() function and which have more than one bvec. A known example is: phys-disk -&gt; DRBD -&gt; LVM -&gt; Xen -&gt; misaligned partition (63) -&gt; DomU FS. Then you might see &quot;bio would need to, but cannot, be split:&quot; in the Dom0's kernel log.</p><p>The best workaround is to proper align the partition within the VM (E.g. start it at sector 1024). That costs 480 KiB of storage. Unfortunately the default of most Linux partitioning tools is to start the first partition at an odd number (63). Therefore most distributions install helpers for virtual linux machines will end up with misaligned partitions. The second best workaround is to limit DRBD's max bvecs per BIO (i.e., the <b>max-bio-bvecs</b> option) to 1, but that might cost performance.</p>
<p>The default value of <b>max-bio-bvecs</b> is 0, which means that there is no user imposed limitation.</p> <p><b>--resync-rate </b><b></b><i>rate</i></p>
<p>To ensure smooth operation of the application on top of DRBD, it is possible to limit the bandwidth that may be used by background synchronization. The default is 250 KiB/sec, the default unit is KiB/sec.</p>
<p><b>--resync-after </b><b></b><i>minor</i></p>
<p>Start resync on this device only if the device with <i>minor</i> is already in connected state. Otherwise this device waits in SyncPause state.</p>
<p><b>--al-extents </b><b></b><i>extents</i></p>
<p>DRBD automatically performs hot area detection. With this parameter you control how big the hot area (=active set) can get. Each extent marks 4M of the backing storage. In case a primary node leaves the cluster unexpectedly, the areas covered by the active set must be resynced upon rejoining of the failed node. The data structure is stored in the meta-data area, therefore each change of the active set is a write operation to the meta-data device. A higher number of extents gives longer resync times but less updates to the meta-data. The default number of <i>extents</i> is 1237. (Minimum: 7, Maximum: 65534)</p><p>See also <b>drbd.conf</b>(5) and <b>drbdmeta</b>(8) for additional limitations and necessary preparation.</p> <p><b>--al-updates </b><b>{yes | no}</b></p>
<p>DRBD's activity log transaction writing makes it possible, that after the crash of a primary node a partial (bit-map based) resync is sufficient to bring the node back to up-to-date. Setting <b>al-updates</b> to <b>no</b> might increase normal operation performance but causes DRBD to do a full resync when a crashed primary gets reconnected. The default value is <b>yes</b>.</p>
<p><b>--c-plan-ahead </b><b></b><i>plan_time</i>, <br/> <b>--c-fill-target </b><b></b><i>fill_target</i>, <br/> <b>--c-delay-target </b><b></b><i>delay_target</i>, <br/> <b>--c-max-rate </b><b></b><i>max_rate</i></p>
<p>The dynamic resync speed controller gets enabled with setting <i>plan_time</i> to a positive value. It aims to fill the buffers along the data path with either a constant amount of data <i>fill_target</i>, or aims to have a constant delay time of <i>delay_target</i> along the path. The controller has an upper bound of <i>max_rate</i>.</p><p>By <i>plan_time</i> the agility of the controller is configured. Higher values yield for slower/lower responses of the controller to deviation from the target value. It should be at least 5 times RTT. For regular data paths a <i>fill_target</i> in the area of 4k to 100k is appropriate. For a setup that contains drbd-proxy it is advisable to use <i>delay_target</i> instead. Only when <i>fill_target</i> is set to 0 the controller will use <i>delay_target</i>. 5 times RTT is a reasonable starting value. <i>Max_rate</i> should be set to the bandwidth available between the DRBD-hosts and the machines hosting DRBD-proxy, or to the available disk-bandwidth.</p>
<p>The default value of <i>plan_time</i> is 0, the default unit is 0.1 seconds. <i>Fill_target</i> has 0 and sectors as default unit. <i>Delay_target</i> has 1 (100ms) and 0.1 as default unit. <i>Max_rate</i> has 10240 (100MiB/s) and KiB/s as default unit.</p> <p><b>--c-min-rate </b><b></b><i>min_rate</i></p>
<p>We track the disk IO rate caused by the resync, so we can detect non-resync IO on the lower level device. If the lower level device seems to be busy, and the current resync rate is above <i>min_rate</i>, we throttle the resync.</p><p>The default value of <i>min_rate</i> is 4M, the default unit is k. If you want to not throttle at all, set it to zero, if you want to throttle always, set it to one.</p> <p><b>-t</b>, <b>--disk-timeout </b><b></b><i>disk_timeout</i></p>
<p>If the lower-level device on which a DRBD device stores its data does not finish an I/O request within the defined <b>disk-timeout</b>, DRBD treats this as a failure. The lower-level device is detached, and the device's disk state advances to Diskless. If DRBD is connected to one or more peers, the failed request is passed on to one of them.</p><p>This option is <i>dangerous and may lead to kernel panic!</i></p>
<p>&quot;Aborting&quot; requests, or force-detaching the disk, is intended for completely blocked/hung local backing devices which do no longer complete requests at all, not even do error completions. In this situation, usually a hard-reset and failover is the only way out.</p>
<p>By &quot;aborting&quot;, basically faking a local error-completion, we allow for a more graceful swichover by cleanly migrating services. Still the affected node has to be rebooted &quot;soon&quot;.</p>
<p>By completing these requests, we allow the upper layers to re-use the associated data pages.</p>
<p>If later the local backing device &quot;recovers&quot;, and now DMAs some data from disk into the original request pages, in the best case it will just put random data into unused pages; but typically it will corrupt meanwhile completely unrelated data, causing all sorts of damage.</p>
<p>Which means delayed successful completion, especially for READ requests, is a reason to panic(). We assume that a delayed *error* completion is OK, though we still will complain noisily about it.</p>
<p>The default value of <b>disk-timeout</b> is 0, which stands for an infinite timeout. Timeouts are specified in units of 0.1 seconds. This option is available since DRBD 8.3.12.</p> <p><b>--discard-zeroes-if-aligned </b><b>{yes | no}</b></p>
<p>Setting <b>discard-zeroes-if-aligned</b> to <b>no</b> will cause DRBD to always fall-back to zero-out on the receiving side, and to not even announce discard capabilities on the Primary, if the respective backend announces discard_zeroes_data=false.</p><p>Setting <b>discards-zeroes-if-aligned</b> to <b>yes</b> will allow DRBD to use discards, and to announce discard_zeroes=true, even on backends that announce discard_zeroes_data=false.</p>
<p>We used to ignore the discard_zeroes_data setting completely. To not break established and expected behaviour, the default value is <b>yes</b>.</p>
<p>This option is available since 8.4.7. See also <b>drbd.conf</b>(5).</p> <p><b>--disable-write-same </b><b>{yes | no}</b></p> <p>Some disks announce WRITE_SAME support to the kernel but fail with an I/O error upon actually receiving such a request. This mostly happens when using virtualized disks -- notably, this behavior has been observed with VMware's virtual disks.</p>
<p>When <b>disable-write-same</b> is set to <b>yes</b>, WRITE_SAME detection is manually overriden and support is disabled.</p>
<p>The default value of <b>disable-write-same</b> is <b>no</b>. This option is available since 8.4.7.</p> <p><b>--read-balancing </b><b></b><i>method</i></p>
<p>The supported <i>methods</i> for load balancing of read requests are <b>prefer-local</b>, <b>prefer-remote</b>, <b>round-robin</b>, <b>least-pending</b> and <b>when-congested-remote</b>, <b>32K-striping</b>, <b>64K-striping</b>, <b>128K-striping</b>, <b>256K-striping</b>, <b>512K-striping</b> and <b>1M-striping</b>.</p><p>The default value of <b>read-balancing</b> is <b>prefer-local</b>. This option is available since 8.4.1.</p> <p><b>--rs-discard-granularity </b><b></b><i>bytes</i></p>
<p>When <b>rs-discard-granularity</b> is set to a non zero, positive value then DRBD tries to do a resync operation in requests of this size. In case such a block contains only zero bytes on the sync source node, the sync target node will issue a discard/trim/unmap command for the area.</p><p>The value is constrained by the discard granularity of the backing block device. In case <b>rs-discard-granularity</b> is not a multiplier of the discard granularity of the backing block device DRBD rounds it up. The feature only gets active if the backing block device reads back zeroes after a discard command.</p>
<p>The default value of <b>rs-discard-granularity</b> is 0. This option is available since 8.4.7.</p> <h3>connect, net-options</h3>
<p>Connect sets up the <i>device</i> to listen on <i>af:local_addr:port</i> for incoming connections and to try to connect to <i>af:remote_addr:port</i>. If <i>port</i> is omitted, 7788 is used as default. If <i>af</i> is omitted <b>ipv4</b> gets used. Other supported address families are <b>ipv6</b>, <b>ssocks</b> for Dolphin Interconnect Solutions' &quot;super sockets&quot; and <b>sdp</b> for Sockets Direct Protocol (Infiniband).</p>
<p>The net-options command allows you to change options while the connection is established.</p>
<p><b>--protocol </b><b></b><i>protocol</i></p>
<p>On the TCP/IP link the specified <i>protocol</i> is used. Valid protocol specifiers are A, B, and C.</p><p>Protocol A: write IO is reported as completed, if it has reached local disk and local TCP send buffer.</p>
<p>Protocol B: write IO is reported as completed, if it has reached local disk and remote buffer cache.</p>
<p>Protocol C: write IO is reported as completed, if it has reached both local and remote disk.</p> <p><b>--connect-int </b><b></b><i>time</i></p>
<p>In case it is not possible to connect to the remote DRBD device immediately, DRBD keeps on trying to connect. With this option you can set the time between two retries. The default value is 10. The unit is seconds.</p>
<p><b>--ping-int </b><b></b><i>time</i></p>
<p>If the TCP/IP connection linking a DRBD device pair is idle for more than <i>time</i> seconds, DRBD will generate a keep-alive packet to check if its partner is still alive. The default value is 10. The unit is seconds.</p>
<p><b>--timeout </b><b></b><i>val</i></p>
<p>If the partner node fails to send an expected response packet within <i>val</i> tenths of a second, the partner node is considered dead and therefore the TCP/IP connection is abandoned. The default value is 60 (= 6 seconds).</p>
<p><b>--sndbuf-size </b><b></b><i>size</i></p>
<p>The socket send buffer is used to store packets sent to the secondary node, which are not yet acknowledged (from a network point of view) by the secondary node. When using protocol A, it might be necessary to increase the size of this data structure in order to increase asynchronicity between primary and secondary nodes. But keep in mind that more asynchronicity is synonymous with more data loss in the case of a primary node failure. Since 8.0.13 resp. 8.2.7 setting the <i>size</i> value to 0 means that the kernel should autotune this. The default <i>size</i> is 0, i.e. autotune.</p>
<p><b>--rcvbuf-size </b><b></b><i>size</i></p>
<p>Packets received from the network are stored in the socket receive buffer first. From there they are consumed by DRBD. Before 8.3.2 the receive buffer's size was always set to the size of the socket send buffer. Since 8.3.2 they can be tuned independently. A value of 0 means that the kernel should autotune this. The default <i>size</i> is 0, i.e. autotune.</p>
<p><b>--ko-count </b><b></b><i>count</i></p>
<p>In case the secondary node fails to complete a single write request for <i>count</i> times the <i>timeout</i>, it is expelled from the cluster, i.e. the primary node goes into StandAlone mode. To disable this feature, you should explicitly set it to 0; defaults may change between versions.</p>
<p><b>--max-epoch-size </b><b></b><i>val</i></p>
<p>With this option the maximal number of write requests between two barriers is limited. Typically set to the same as <b>--max-buffers</b>, or the allowed maximum. Values smaller than 10 can lead to degraded performance. The default value is 2048.</p>
<p><b>--max-buffers </b><b></b><i>val</i></p>
<p>With this option the maximal number of buffer pages allocated by DRBD's receiver thread is limited. Typically set to the same as <b>--max-epoch-size</b>. Small values could lead to degraded performance. The default value is 2048, the minimum 32. Increase this if you cannot saturate the IO backend of the receiving side during linear write or during resync while otherwise idle.</p><p>See also <b>drbd.conf</b>(5)</p> <p><b>--unplug-watermark </b><b></b><i>val</i></p>
<p>This setting has no effect with recent kernels that use explicit on-stack plugging (upstream Linux kernel 2.6.39, distributions may have backported).</p><p>When the number of pending write requests on the standby (secondary) node exceeds the unplug-watermark, we trigger the request processing of our backing storage device. Some storage controllers deliver better performance with small values, others deliver best performance when the value is set to the same value as max-buffers, yet others don't feel much effect at all. Minimum 16, default 128, maximum 131072.</p> <p><b>--allow-two-primaries </b></p>
<p>With this option set you may assign primary role to both nodes. You only should use this option if you use a shared storage file system on top of DRBD. At the time of writing the only ones are: OCFS2 and GFS. If you use this option with any other file system, you are going to crash your nodes and to corrupt your data!</p>
<p><b>--cram-hmac-alg </b><b></b><i>alg</i></p>
<p>You need to specify the HMAC algorithm to enable peer authentication at all. You are strongly encouraged to use peer authentication. The HMAC algorithm will be used for the challenge response authentication of the peer. You may specify any digest algorithm that is named in /proc/crypto.</p>
<p><b>--shared-secret </b><b></b><i>secret</i></p>
<p>The shared secret used in peer authentication. May be up to 64 characters.</p>
<p><b>--after-sb-0pri </b><b></b><i>asb-0p-policy</i></p>
<p>possible policies are:</p><p><b>disconnect</b></p>
<p>No automatic resynchronization, simply disconnect.</p>
<p><b>discard-younger-primary</b></p>
<p>Auto sync from the node that was primary before the split-brain situation occurred.</p>
<p><b>discard-older-primary</b></p>
<p>Auto sync from the node that became primary as second during the split-brain situation.</p>
<p><b>discard-zero-changes</b></p>
<p>In case one node did not write anything since the split brain became evident, sync from the node that wrote something to the node that did not write anything. In case none wrote anything this policy uses a random decision to perform a &quot;resync&quot; of 0 blocks. In case both have written something this policy disconnects the nodes.</p>
<p><b>discard-least-changes</b></p>
<p>Auto sync from the node that touched more blocks during the split brain situation.</p>
<p><b>discard-node-NODENAME</b></p>
<p>Auto sync to the named node.</p> <p><b>--after-sb-1pri </b><b></b><i>asb-1p-policy</i></p>
<p>possible policies are:</p><p><b>disconnect</b></p>
<p>No automatic resynchronization, simply disconnect.</p>
<p><b>consensus</b></p>
<p>Discard the version of the secondary if the outcome of the <b>after-sb-0pri</b> algorithm would also destroy the current secondary's data. Otherwise disconnect.</p>
<p><b>discard-secondary</b></p>
<p>Discard the secondary's version.</p>
<p><b>call-pri-lost-after-sb</b></p>
<p>Always honor the outcome of the <b>after-sb-0pri </b> algorithm. In case it decides the current secondary has the correct data, call the <b>pri-lost-after-sb</b> on the current primary.</p>
<p><b>violently-as0p</b></p>
<p>Always honor the outcome of the <b>after-sb-0pri </b> algorithm. In case it decides the current secondary has the correct data, accept a possible instantaneous change of the primary's data.</p> <p><b>--after-sb-2pri </b><b></b><i>asb-2p-policy</i></p>
<p>possible policies are:</p><p><b>disconnect</b></p>
<p>No automatic resynchronization, simply disconnect.</p>
<p><b>call-pri-lost-after-sb</b></p>
<p>Always honor the outcome of the <b>after-sb-0pri </b> algorithm. In case it decides the current secondary has the right data, call the <b>pri-lost-after-sb</b> on the current primary.</p>
<p><b>violently-as0p</b></p>
<p>Always honor the outcome of the <b>after-sb-0pri </b> algorithm. In case it decides the current secondary has the right data, accept a possible instantaneous change of the primary's data.</p> <p><b>--always-asbp</b></p>
<p>Normally the automatic after-split-brain policies are only used if current states of the UUIDs do not indicate the presence of a third node.</p><p>With this option you request that the automatic after-split-brain policies are used as long as the data sets of the nodes are somehow related. This might cause a full sync, if the UUIDs indicate the presence of a third node. (Or double faults have led to strange UUID sets.)</p> <p><b>--rr-conflict </b><b></b><i>role-resync-conflict-policy</i></p>
<p>This option sets DRBD's behavior when DRBD deduces from its meta data that a resynchronization is needed, and the SyncTarget node is already primary. The possible settings are: <b>disconnect</b>, <b>call-pri-lost</b> and <b>violently</b>. While <b>disconnect</b> speaks for itself, with the <b>call-pri-lost</b> setting the <b>pri-lost</b> handler is called which is expected to either change the role of the node to secondary, or remove the node from the cluster. The default is <b>disconnect</b>.</p><p>With the <b>violently</b> setting you allow DRBD to force a primary node into SyncTarget state. This means that the data exposed by DRBD changes to the SyncSource's version of the data instantaneously. USE THIS OPTION ONLY IF YOU KNOW WHAT YOU ARE DOING.</p> <p><b>--data-integrity-alg </b><b></b><i>hash_alg</i></p>
<p>DRBD can ensure the data integrity of the user's data on the network by comparing hash values. Normally this is ensured by the 16 bit checksums in the headers of TCP/IP packets. This option can be set to any of the kernel's data digest algorithms. In a typical kernel configuration you should have at least one of <b>md5</b>, <b>sha1</b>, and <b>crc32c</b> available. By default this is not enabled.</p><p>See also the notes on data integrity on the drbd.conf manpage.</p> <p><b>--no-tcp-cork</b></p>
<p>DRBD usually uses the TCP socket option TCP_CORK to hint to the network stack when it can expect more data, and when it should flush out what it has in its send queue. There is at least one network stack that performs worse when one uses this hinting method. Therefore we introduced this option, which disable the setting and clearing of the TCP_CORK socket option by DRBD.</p>
<p><b>--ping-timeout </b><b></b><i>ping_timeout</i></p>
<p>The time the peer has to answer to a keep-alive packet. In case the peer's reply is not received within this time period, it is considered dead. The default unit is tenths of a second, the default value is 5 (for half a second).</p>
<p><b>--discard-my-data</b></p>
<p>Use this option to manually recover from a split-brain situation. In case you do not have any automatic after-split-brain policies selected, the nodes refuse to connect. By passing this option you make this node a sync target immediately after successful connect.</p>
<p><b>--tentative</b></p>
<p>Causes DRBD to abort the connection process after the resync handshake, i.e. no resync gets performed. You can find out which resync DRBD would perform by looking at the kernel's log file.</p>
<p><b>--on-congestion </b><b></b><i>congestion_policy</i>, <br/> <b>--congestion-fill </b><b></b><i>fill_threshold</i>, <br/> <b>--congestion-extents </b><b></b><i>active_extents_threshold</i></p>
<p>By default DRBD blocks when the available TCP send queue becomes full. That means it will slow down the application that generates the write requests that cause DRBD to send more data down that TCP connection.</p><p>When DRBD is deployed with DRBD-proxy it might be more desirable that DRBD goes into AHEAD/BEHIND mode shortly before the send queue becomes full. In AHEAD/BEHIND mode DRBD does no longer replicate data, but still keeps the connection open.</p>
<p>The advantage of the AHEAD/BEHIND mode is that the application is not slowed down, even if DRBD-proxy's buffer is not sufficient to buffer all write requests. The downside is that the peer node falls behind, and that a resync will be necessary to bring it back into sync. During that resync the peer node will have an inconsistent disk.</p>
<p>Available <i>congestion_policy</i>s are <b>block</b> and <b>pull-ahead</b>. The default is <b>block</b>. <i>Fill_threshold</i> might be in the range of 0 to 10GiBytes. The default is 0 which disables the check. <i>Active_extents_threshold</i> has the same limits as <b>al-extents</b>.</p>
<p>The AHEAD/BEHIND mode and its settings are available since DRBD 8.3.10.</p> <p><b>--verify-alg </b><b></b><i>hash-alg</i></p>
<p>During online verification (as initiated by the <b>verify</b> sub-command), rather than doing a bit-wise comparison, DRBD applies a hash function to the contents of every block being verified, and compares that hash with the peer. This option defines the hash algorithm being used for that purpose. It can be set to any of the kernel's data digest algorithms. In a typical kernel configuration you should have at least one of <b>md5</b>, <b>sha1</b>, and <b>crc32c</b> available. By default this is not enabled; you must set this option explicitly in order to be able to use on-line device verification.</p><p>See also the notes on data integrity on the drbd.conf manpage.</p> <p><b>--csums-alg </b><b></b><i>hash-alg</i></p>
<p>A resync process sends all marked data blocks from the source to the destination node, as long as no <b>csums-alg</b> is given. When one is specified the resync process exchanges hash values of all marked blocks first, and sends only those data blocks over, that have different hash values.</p><p>This setting is useful for DRBD setups with low bandwidth links. During the restart of a crashed primary node, all blocks covered by the activity log are marked for resync. But a large part of those will actually be still in sync, therefore using <b>csums-alg</b> will lower the required bandwidth in exchange for CPU cycles.</p> <p><b>--use-rle</b></p>
<p>During resync-handshake, the dirty-bitmaps of the nodes are exchanged and merged (using bit-or), so the nodes will have the same understanding of which blocks are dirty. On large devices, the fine grained dirty-bitmap can become large as well, and the bitmap exchange can take quite some time on low-bandwidth links.</p><p>Because the bitmap typically contains compact areas where all bits are unset (clean) or set (dirty), a simple run-length encoding scheme can considerably reduce the network traffic necessary for the bitmap exchange.</p>
<p>For backward compatibility reasons, and because on fast links this possibly does not improve transfer time but consumes cpu cycles, this defaults to off.</p>
<p>Introduced in 8.3.2.</p> <p><b>--socket-check-timeout</b></p>
<p>In setups involving a DRBD-proxy and connections that experience a lot of buffer-bloat it might be necessary to set <b>ping-timeout</b> to an unusual high value. By default DRBD uses the same value to wait if a newly established TCP-connection is stable. Since the DRBD-proxy is usually located in the same data center such a long wait time may hinder DRBD's connect process.</p><p>In such setups <b>socket-check-timeout</b> should be set to at least to the round trip time between DRBD and DRBD-proxy. I.e. in most cases to 1.</p>
<p>The default unit is tenths of a second, the default value is 0 (which causes DRBD to use the value of <b>ping-timeout</b> instead). Introduced in 8.4.5.</p> <h3>resource-options</h3>
<p>Changes the options of the resource at runtime.</p>
<p><b>--cpu-mask </b><b></b><i>cpu-mask</i></p>
<p>Sets the cpu-affinity-mask for DRBD's kernel threads of this device. The default value of <i>cpu-mask</i> is 0, which means that DRBD's kernel threads should be spread over all CPUs of the machine. This value must be given in hexadecimal notation. If it is too big it will be truncated.</p>
<p><b>--on-no-data-accessible </b><b></b><i>ond-policy</i></p>
<p>This setting controls what happens to IO requests on a degraded, disk less node (I.e. no data store is reachable). The available policies are <b>io-error</b> and <b>suspend-io</b>.</p><p>If <i>ond-policy</i> is set to <b>suspend-io</b> you can either resume IO by attaching/connecting the last lost data storage, or by the <b>drbdadm resume-io </b><b></b><i>res</i> command. The latter will result in IO errors of course.</p>
<p>The default is <b>io-error</b>. This setting is available since DRBD 8.3.9.</p> <h3>primary</h3>
<p>Sets the <i>device</i> into primary role. This means that applications (e.g. a file system) may open the <i>device</i> for read and write access. Data written to the <i>device</i> in primary role are mirrored to the device in secondary role.</p>
<p>Normally it is not possible to set both devices of a connected DRBD device pair to primary role. By using the <b>--allow-two-primaries</b> option, you override this behavior and instruct DRBD to allow two primaries.</p>
<p><b>--overwrite-data-of-peer</b></p>
<p>Alias for --force.</p>
<p><b>--force</b></p>
<p>Becoming primary fails if the local replica is not up-to-date. I.e. when it is inconsistent, outdated of consistent. By using this option you can force it into primary role anyway. USE THIS OPTION ONLY IF YOU KNOW WHAT YOU ARE DOING.</p> <h3>secondary</h3>
<p>Brings the <i>device</i> into secondary role. This operation fails as long as at least one application (or file system) has opened the device.</p>
<p>It is possible that both devices of a connected DRBD device pair are secondary.</p> <h3>verify</h3>
<p>This initiates on-line device verification. During on-line verification, the contents of every block on the local node are compared to those on the peer node. Device verification progress can be monitored via /proc/drbd. Any blocks whose content differs from that of the corresponding block on the peer node will be marked out-of-sync in DRBD's on-disk bitmap; they are <i>not</i> brought back in sync automatically. To do that, simply disconnect and reconnect the resource.</p>
<p>If on-line verification is already in progress (and this node is &quot;VerifyS&quot;), this command silently &quot;succeeds&quot;. In this case, any start-sector (see below) will be ignored, and any stop-sector (see below) will be honored. This can be used to stop a running verify, or to update/shorten/extend the coverage of the currently running verify.</p>
<p>This command will fail if the <i>device</i> is not part of a connected device pair.</p>
<p>See also the notes on data integrity on the drbd.conf manpage.</p>
<p><b>--start </b><b></b><i>start-sector</i></p>
<p>Since version 8.3.2, on-line verification should resume from the last position after connection loss. It may also be started from an arbitrary position by setting this option. If you had reached some stop-sector before, and you do not specify an explicit start-sector, verify should resume from the previous stop-sector.</p><p>Default unit is sectors. You may also specify a unit explicitly. The <b>start-sector</b> will be rounded down to a multiple of 8 sectors (4kB).</p> <p><b>-S</b>, <b>--stop </b><b></b><i>stop-sector</i></p>
<p>Since version 8.3.14, on-line verification can be stopped before it reaches end-of-device.</p><p>Default unit is sectors. You may also specify a unit explicitly. The <b>stop-sector</b> may be updated by issuing an additional drbdsetup verify command on the same node while the verify is running. This can be used to stop a running verify, or to update/shorten/extend the coverage of the currently running verify.</p> <h3>invalidate</h3>
<p>This forces the local device of a pair of connected DRBD devices into SyncTarget state, which means that all data blocks of the device are copied over from the peer.</p>
<p>This command will fail if the <i>device</i> is not either part of a connected device pair, or disconnected Secondary.</p> <h3>invalidate-remote</h3>
<p>This forces the local device of a pair of connected DRBD devices into SyncSource state, which means that all data blocks of the device are copied to the peer.</p>
<p>On a disconnected Primary device, this will set all bits in the out of sync bitmap. As a side affect this suspends updates to the on disk activity log. Updates to the on disk activity log resume automatically when necessary.</p> <h3>wait-connect</h3>
<p>Returns as soon as the <i>device</i> can communicate with its partner device.</p>
<p><b>--wfc-timeout </b><b></b><i>wfc_timeout</i>, <br/> <b>--degr-wfc-timeout </b><b></b><i>degr_wfc_timeout</i>, <br/> <b>--outdated-wfc-timeout </b><b></b><i>outdated_wfc_timeout</i>, <br/> <b>--wait-after-sb</b></p>
<p>This command will fail if the <i>device</i> cannot communicate with its partner for <i>timeout</i> seconds. If the peer was working before this node was rebooted, the <i>wfc_timeout</i> is used. If the peer was already down before this node was rebooted, the <i>degr_wfc_timeout</i> is used. If the peer was successfully outdated before this node was rebooted the <i>outdated_wfc_timeout</i> is used. The default value for all those timeout values is 0 which means to wait forever. The unit is seconds. In case the connection status goes down to StandAlone because the peer appeared but the devices had a split brain situation, the default for the command is to terminate. You can change this behavior with the <b>--wait-after-sb</b> option.</p> <h3>wait-sync</h3>
<p>Returns as soon as the <i>device</i> leaves any synchronization into connected state. The options are the same as with the <i>wait-connect</i> command.</p> <h3>disconnect</h3>
<p>Removes the information set by the <b>net</b> command from the <i>device</i>. This means that the <i>device</i> goes into unconnected state and will no longer listen for incoming connections.</p> <h3>detach</h3>
<p>Removes the information set by the <b>disk</b> command from the <i>device</i>. This means that the <i>device</i> is detached from its backing storage device.</p>
<p><b>-f</b>, <b>--force</b></p>
<p>A regular detach returns after the disk state finally reached diskless. As a consequence detaching from a frozen backing block device never terminates.</p><p>On the other hand A forced detach returns immediately. It allows you to detach DRBD from a frozen backing block device. Please note that the disk will be marked as failed until all pending IO requests where finished by the backing block device.</p> <h3>down</h3>
<p>Removes all configuration information from the <i>device</i> and forces it back to unconfigured state.</p> <h3>role</h3>
<p>Shows the current roles of the <i>device</i> and its peer, as <i>local</i>/<i>peer</i>.</p> <h3>state</h3>
<p>Deprecated alias for &quot;role&quot;</p> <h3>cstate</h3>
<p>Shows the current connection state of the <i>device</i>.</p> <h3>dstate</h3>
<p>Shows the current states of the backing storage devices, as <i>local</i>/<i>peer</i>.</p> <h3>resize</h3>
<p>This causes DRBD to reexamine the size of the <i>device</i>'s backing storage device. To actually do online growing you need to extend the backing storages on both devices and call the <b>resize</b> command on one of your nodes.</p>
<p>The <b>--size</b> option can be used to online shrink the usable size of a drbd device. It's the users responsibility to make sure that a file system on the device is not truncated by that operation.</p>
<p>The <b>--assume-peer-has-space</b> allows you to resize a device which is currently not connected to the peer. Use with care, since if you do not resize the peer's disk as well, further connect attempts of the two will fail.</p>
<p>When the <b>--assume-clean</b> option is given DRBD will skip the resync of the new storage. Only do this if you know that the new storage was initialized to the same content by other means.</p>
<p>The options <b>--al-stripes</b> and <b>--al-stripe-size-kB</b> may be used to change the layout of the activity log online. In case of internal meta data this may invovle shrinking the user visible size at the same time (unsing the <b>--size</b>) or increasing the avalable space on the backing devices.</p> <h3>check-resize</h3>
<p>To enable DRBD to detect offline resizing of backing devices this command may be used to record the current size of backing devices. The size is stored in files in /var/lib/drbd/ named drbd-minor-??.lkbd</p>
<p>This command is called by <b>drbdadm resize </b><b></b><i>res</i> after <b>drbdsetup </b><b></b><i>device</i><b> resize</b> returned.</p> <h3>pause-sync</h3>
<p>Temporarily suspend an ongoing resynchronization by setting the local pause flag. Resync only progresses if neither the local nor the remote pause flag is set. It might be desirable to postpone DRBD's resynchronization after eventual resynchronization of the backing storage's RAID setup.</p> <h3>resume-sync</h3>
<p>Unset the local sync pause flag.</p> <h3>outdate</h3>
<p>Mark the data on the local backing storage as outdated. An outdated device refuses to become primary. This is used in conjunction with <b>fencing</b> and by the peer's <b>fence-peer</b> handler.</p> <h3>show-gi</h3>
<p>Displays the device's data generation identifiers verbosely.</p> <h3>get-gi</h3>
<p>Displays the device's data generation identifiers.</p> <h3>show</h3>
<p>Shows all available configuration information of a resource, or of all resources. Available options:</p>
<p><b>--show-defaults</b></p>
<p>Show all configuration parameters, even the ones with default values. Normally, parameters with default values are not shown.</p> <h3>suspend-io</h3>
<p>This command is of no apparent use and just provided for the sake of completeness.</p> <h3>resume-io</h3>
<p>If the fence-peer handler fails to stonith the peer node, and your <b>fencing</b> policy is set to resource-and-stonith, you can unfreeze IO operations with this command.</p> <h3>status</h3>
<p>Show the status of a resource, or of all resources. The output consists of one paragraph for each configured resource. Each paragraph contains one line for each resource, followed by one line for each device, and one line for each connection. The device and connection lines are indented. The connection lines are followed by one line for each peer device; these lines are indented against the connection line.</p>
<p>Long lines are wrapped around at terminal width, and indented to indicate how the lines belongs together. Available options:</p>
<p><b>--verbose</b></p>
<p>Include more information in the output even when it is likely redundant or irrelevant.</p>
<p><b>--statistics</b></p>
<p>Include data transfer statistics in the output.</p>
<p><b>--color=</b><b>{always | auto | never}</b><b> </b></p>
<p>Colorize the output. With <b>--color=auto</b>, <b>drbdsetup</b> emits color codes only when standard output is connected to a terminal.</p>
<p>For example, the non-verbose output for a resource with only one connection and only one volume could look like this:</p>
 <pre>fs-backoffice role:Primary
  disk:UpToDate
  peer role:Secondary
    replication:Established peer-disk:UpToDate
	      </pre> <p>With the <b>--verbose</b> <b>--statistics</b> options, the same resource could be reported as:</p>
 <pre>fs-data role:Primary suspended:no
    write-ordering:drain
  volume:0 minor:1 disk:UpToDate
      size:10616472 read:134465 written:144800 al-writes:18 bm-writes:0
      upper-pending:0 lower-pending:0 al-suspended:no blocked:no
  peer connection:Connected role:Secondary congested:no
    volume:0 replication:Established peer-disk:UpToDate resync-suspended:no
        received:122596 sent:22204 out-of-sync:0 pending:0 unacked:0
	      </pre>  <h3>events2</h3>
<p>Show the current state of all configured DRBD objects, followed by all changes to the state.</p>
<p>The output format is meant to be human as well as machine readable. Each line starts with the event number, which is followed by an asterisk if the event continues in the next line. The second word in each line indicates the kind of event: <b>exists</b> for an existing object; <b>create</b>, <b>destroy</b>, and <b>change</b> if an object is created, destroyed, or changed; or <b>call</b> or <b>response</b> if an event handler is called or it returns. The third word indicates the object the event applies to: <b>resource</b>, <b>device</b>, <b>connection</b>, <b>peer-device</b>, <b>helper</b>, or a dash (<b>-</b>) to indicate that the current state has been dumped completely.</p>
<p>The remaining words identify the object and describe the state that he object is in. Available options:</p>
<p><b>--now</b></p>
<p>Terminate after reporting the current state. The default is to continuously listen and report state changes.</p>
<p><b>--statistics</b></p>
<p>Include statistics in the output.</p> <h3>events</h3>
<p>Deprecated. If possible, change to the events2 subcommand instead.</p>
<p>Displays every state change of DRBD and all calls to helper programs. This might be used to get notified of DRBD's state changes by piping the output to another program.</p>
<p><b>--all-devices</b></p>
<p>Display the events of all DRBD minors.</p>
<p><b>--unfiltered</b></p>
<p>This is a debugging aid that displays the content of all received netlink messages.</p> <h3>new-current-uuid</h3>
<p>Generates a new current UUID and rotates all other UUID values. This has at least two use cases, namely to skip the initial sync, and to reduce network bandwidth when starting in a single node configuration and then later (re-)integrating a remote site.</p>
<p>Available option:</p>
<p><b>--clear-bitmap</b></p>
<p>Clears the sync bitmap in addition to generating a new current UUID.</p>
<p>This can be used to skip the initial sync, if you want to start from scratch. This use-case does only work on &quot;Just Created&quot; meta data. Necessary steps:</p>

<p>1.On <i>both</i> nodes, initialize meta data and configure the device.</p><p><b>drbdadm -- --force create-md </b><b></b><i>res</i></p> 
<p>2.They need to do the initial handshake, so they know their sizes.</p><p><b>drbdadm up </b><b></b><i>res</i></p> 
<p>3.They are now Connected Secondary/Secondary Inconsistent/Inconsistent. Generate a new current-uuid and clear the dirty bitmap.</p><p><b>drbdadm new-current-uuid --clear-bitmap </b><b></b><i>res</i></p> 
<p>4.They are now Connected Secondary/Secondary UpToDate/UpToDate. Make one side primary and create a file system.</p><p><b>drbdadm primary </b><b></b><i>res</i></p>
<p><b>mkfs -t </b><b></b><i>fs-type</i><b> $(drbdadm sh-dev </b><b></b><i>res</i><b>)</b></p> <p>One obvious side-effect is that the replica is full of old garbage (unless you made them identical using other means), so any online-verify is expected to find any number of out-of-sync blocks.</p>
<p><i>You must not use this on pre-existing data!</i> Even though it may appear to work at first glance, once you switch to the other node, your data is toast, as it never got replicated. So <i>do not leave out the mkfs</i> (or equivalent).</p>
<p>This can also be used to shorten the initial resync of a cluster where the second node is added after the first node is gone into production, by means of disk shipping. This use-case works on disconnected devices only, the device may be in primary or secondary role.</p>
<p>The necessary steps on the current active server are:</p>

<p>1.<b>drbdsetup new-current-uuid --clear-bitmap </b><b></b><i>minor</i><b> </b></p>

<p>2.Take the copy of the current active server. E.g. by pulling a disk out of the RAID1 controller, or by copying with dd. You need to copy the actual data, and the meta data.</p>

<p>3.<b>drbdsetup new-current-uuid </b><b></b><i>minor</i><b> </b></p>
<p>Now add the disk to the new secondary node, and join it to the cluster. You will get a resync of that parts that were changed since the first call to <b>drbdsetup</b> in step 1.</p> <h2>EXAMPLES</h2>
<p>For examples, please have a look at the <b>DRBD User's Guide</b>[1].</p> <h2>VERSION</h2>
<p>This document was revised for version 8.3.2 of the DRBD distribution.</p> <h2>AUTHOR</h2>
<p>Written by Philipp Reisner &lt;philipp.reisner@linbit.com&gt; and Lars Ellenberg &lt;lars.ellenberg@linbit.com&gt;</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;drbd-user@lists.linbit.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2008 LINBIT Information Technologies, Philipp Reisner, Lars Ellenberg. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>drbd.conf</b>(5), <b>drbd</b>(8), <b>drbddisk</b>(8), <b>drbdadm</b>(8), <b>DRBD User's Guide</b>[1], <b>DRBD web site</b>[2]</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>DRBD User's Guide</dd>
</dl>
<p>http://www.drbd.org/users-guide/</p>
<dl> 
<dt> 2.</dt> 
<dd>DRBD web site</dd>
</dl>
<p>http://www.drbd.org/</p>

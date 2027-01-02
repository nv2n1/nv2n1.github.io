---
title: "gnt-instance(8)"
name: "gnt-instance"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gnt-instance/"
description: "gnt-instance – Ganeti instance administration"
---

<p>gnt-instance - Ganeti instance administration</p> <h2>Synopsis</h2>
<pre><code>gnt-instance {command} [arguments...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gnt-instance</b> command is used for instance administration in the Ganeti system.</p> <h2>COMMANDS</h2> <h3>Creation/removal/querying</h3> <h3>ADD</h3>
<p><b>add</b></p>
<p>{-t|--disk-template {diskless | file | plain | drbd | rbd}}</p>
<p>{--disk=*N*: {size=*VAL*[,spindles=*VAL*] | adopt=*LV*}[,options...]</p>
<p> | {size=*VAL*,provider=*PROVIDER*}[,param=*value*... ][,options...]</p>
<p> | {-s|--os-size} <i>SIZE</i>}</p>
<p>[--ip-check] [--name-check] [--no-conflicts-check]</p>
<p>[--no-start] [--no-install] [{--forthcoming | --commit}]</p>
<p>[--net=*N* [:options...] | --no-nics]</p>
<p>[{-B|--backend-parameters} <i>BEPARAMS</i>]</p>
<p>[{-H|--hypervisor-parameters} <i>HYPERVISOR</i> [: option=*value*... ]]</p>
<p>[{-O|--os-parameters} <i>param</i>=*value*... ]</p>
<p>[--os-parameters-private <i>param</i>=*value*... ]</p>
<p>[--os-parameters-secret <i>param</i>=*value*... ]</p>
<p>[--file-storage-dir <i>dir_path</i>] [--file-driver {loop | blktap | blktap2}]</p>
<p>{{-n|\--node} *node[:secondary-node]* \| {-I|--iallocator} <i>name</i> | {-g|--node-group} <i>nodegroup</i>}</p>
<p>{{-o|--os-type} <i>os-type</i>}</p>
<p>[--submit] [--print-jobid]</p>
<p>[--ignore-ipolicy]</p>
<p>[--no-wait-for-sync]</p>
<p>[{-c|\--communication=yes|no}]</p>
<p>[{--tags [: <a href="tag:value">tag:value</a>... ]</p>
<p>{<i>instance-name</i>}</p>
<p>Creates a new instance on the specified host. The <i>instance-name</i> argument must be in DNS, but depending on the bridge/routing setup, need not be in the same network as the nodes in the cluster.</p>
<p>The disk option specifies the parameters for the disks of the instance. The numbering of disks starts at zero, and at least one disk needs to be passed. For each disk, either the size or the adoption source needs to be given. The size is interpreted (when no unit is given) in mebibytes. You can also use one of the suffixes <i>m</i>, <i>g</i> or <i>t</i> to specify the exact the units used; these suffixes map to mebibytes, gibibytes and tebibytes. Each disk can also take these parameters (all optional):</p>
<dl> 
<dt>spindles</dt> 
<dd>How many spindles (physical disks on the node) the disk should span.</dd> 
<dt>mode</dt> 
<dd>The access mode. Either ro (read-only) or the default rw (read-write).</dd> 
<dt>name</dt> 
<dd>This option specifies a name for the disk, which can be used as a disk identifier. An instance can not have two disks with the same name.</dd> 
<dt>vg</dt> 
<dd>The LVM volume group. This works only for LVM and DRBD devices.</dd> 
<dt>metavg</dt> 
<dd>This option specifies a different VG for the metadata device. This works only for DRBD devices. If not specified, the default metavg of the node-group (possibly inherited from the cluster-wide settings) will be used.</dd> 
<dt>access</dt> 
<dd>If 'userspace', instance will access this disk directly without going through a block device, avoiding expensive context switches with kernel space. This option works only for RBD, Gluster and ExtStorage devices. If not specified, the default access of the node-group (possibly inherited from the cluster-wide settings) will be used.</dd>
</dl>
<p>When creating ExtStorage disks, also arbitrary parameters can be passed, to the ExtStorage provider. Those parameters are passed as additional comma separated options. Therefore, an ExtStorage disk provided by provider pvdr1 with parameters param1, param2 would be passed as --disk 0:size=10G,provider=pvdr1,param1=val1,param2=val2.</p>
<p>When using the adopt key in the disk definition, Ganeti will reuse those volumes (instead of creating new ones) as the instance's disks. Ganeti will rename these volumes to the standard format, and (without installing the OS) will use them as-is for the instance. This allows migrating instances from non-managed mode (e.g. plain KVM with LVM) to being managed via Ganeti. Please note that this works only for the `plain' disk template (see below for template details).</p>
<p>Alternatively, a single-disk instance can be created via the -s option which takes a single argument, the size of the disk. This is similar to the Ganeti 1.2 version (but will only create one disk).</p>
<p>The minimum disk specification is therefore --disk 0:size=20G (or -s 20G when using the -s option), and a three-disk instance can be specified as --disk 0:size=20G --disk 1:size=4G --disk 2:size=100G.</p>
<p>The minimum information needed to specify an ExtStorage disk are the size and the provider. For example: --disk 0:size=20G,provider=pvdr1.</p>
<p>The --ip-check option checks that the instance's IP is not already alive (i.e. reachable from the master node). If you pass this option you must also pass the --name-check option, because the name check is used to compute the IP address via the resolver (e.g. in DNS or /etc/hosts, depending on your setup).</p>
<p>The --name-check checks for the instance name via the resolver (e.g. in DNS or /etc/hosts, depending on your setup). The name check can be used to compute the IP address (when set to auto).</p>
<p>If you don't want the instance to automatically start after creation, this is possible via the --no-start option. This will leave the instance down until a subsequent <b>gnt-instance</b> <b>start</b> command.</p>
<p>The NICs of the instances can be specified via the --net option. By default, one NIC is created for the instance, with a random MAC, and set up according to the cluster level NIC parameters. Each NIC can take these parameters (all optional):</p>
<dl> 
<dt>mac</dt> 
<dd>either a value or 'generate' to generate a new unique MAC</dd> 
<dt>ip</dt> 
<dd>specifies the IP address assigned to the instance from the Ganeti side (this is not necessarily what the instance will use, but what the node expects the instance to use). Note that if an IP in the range of a network configured with <b>gnt-network</b>(8) is used, and the NIC is not already connected to it, this network has to be passed in the <b>network</b> parameter if this NIC is meant to be connected to the said network. --no-conflicts-check can be used to override this check. The special value <b>pool</b> causes Ganeti to select an IP from the network the NIC is or will be connected to. The special value <b>auto</b> must be combined with --name-check and will use the resolved IP. One can pick an externally reserved IP of a network along with --no-conflict-check. Note that this IP cannot be assigned to any other instance until it gets released.</dd> 
<dt>mode</dt> 
<dd>specifies the connection mode for this NIC: routed, bridged or openvswitch.</dd> 
<dt>link</dt> 
<dd>in bridged or openvswitch mode specifies the interface to attach this NIC to, in routed mode it's intended to differentiate between different routing tables/instance groups (but the meaning is dependent on the network script, see <b>gnt-cluster</b>(8) for more details). Note that openvswitch support is also hypervisor dependent.</dd> 
<dt>network</dt> 
<dd>derives the mode and the link from the settings of the network which is identified by its name. If the network option is chosen, link and mode must not be specified. Note that the mode and link depend on the network-to-nodegroup connection, thus allowing different nodegroups to be connected to the same network in different ways.</dd> 
<dt>name</dt> 
<dd>this option specifies a name for the NIC, which can be used as a NIC identifier. An instance can not have two NICs with the same name.</dd> 
<dt>vlan</dt> 
<dd>in bridged and openvswitch mode specifies the VLANs that the NIC will be connected to. To connect as an access port use n or .n with <b>n</b> being the VLAN ID. To connect as a trunk port use :n[:n]. A hybrid port can be created with .n:n[:n]. For bridged mode, the bridge needs VLAN filtering enabled. Assuming a bridge named <b>gnt-br</b>, this is accomplished by running ip link set dev gnt-br type bridge vlan_filtering 1. Please make sure to only use VLAN IDs accepted by your network equipment (e.g. do not set the PVID) as this will break traffic flow otherwise.</dd>
</dl>
<p>Of these &quot;mode&quot; and &quot;link&quot; are NIC parameters, and inherit their default at cluster level. Alternatively, if no network is desired for the instance, you can prevent the default of one NIC with the --no-nics option.</p>
<p>The -o (--os-type) option specifies the operating system to be installed. The available operating systems can be listed with <b>gnt-os</b> <b>list</b>. Passing --no-install will however skip the OS installation, allowing a manual import if so desired. Note that the no-installation mode will automatically disable the start-up of the instance (without an OS, it most likely won't be able to start-up successfully).</p>
<p>Passing the --forthcoming option, Ganeti will not at all try to create the instance or its disks. Instead the instance will only be added to the configuration, so that the resources are reserved. If the --commit option is passed, then it is a prerequisite that an instance with that name has already been added to the configuration as a forthcoming instance and the request is to replace this instance by the newly created real one. Note that if the reason for reserving an instance is that DNS names still need to be propagated, the reservation has to be done without --name-check and --ip-check.</p>
<p>The -B (--backend-parameters) option specifies the backend parameters for the instance. If no such parameters are specified, the values are inherited from the cluster. Possible parameters are:</p>
<dl> 
<dt>maxmem</dt> 
<dd>the maximum memory size of the instance; as usual, suffixes can be used to denote the unit, otherwise the value is taken in mebibytes</dd> 
<dt>minmem</dt> 
<dd>the minimum memory size of the instance; as usual, suffixes can be used to denote the unit, otherwise the value is taken in mebibytes</dd> 
<dt>vcpus</dt> 
<dd>the number of VCPUs to assign to the instance (if this value makes sense for the hypervisor)</dd> 
<dt>auto_balance</dt> 
<dd>whether the instance is considered in the N+1 cluster checks (enough redundancy in the cluster to survive a node failure)</dd> 
<dt>always_failover</dt> 
<dd>True or False, whether the instance must be failed over (shut down and rebooted) always or it may be migrated (briefly suspended)</dd>
</dl>
<p>Note that before 2.6 Ganeti had a memory parameter, which was the only value of memory an instance could have. With the maxmem/minmem change Ganeti guarantees that at least the minimum memory is always available for an instance, but allows more memory to be used (up to the maximum memory) should it be free.</p>
<p>The -H (--hypervisor-parameters) option specified the hypervisor to use for the instance (must be one of the enabled hypervisors on the cluster) and optionally custom parameters for this instance. If not other options are used (i.e. the invocation is just -H <i>NAME</i>) the instance will inherit the cluster options. The defaults below show the cluster defaults at cluster creation time.</p>
<p>The possible hypervisor options are as follows:</p>
<dl> 
<dt>boot_order</dt> 
<dd>Valid for the Xen HVM and KVM hypervisors.</dd>
</dl> <p>A string value denoting the boot order. This has different meaning for the Xen HVM hypervisor and for the KVM one.</p>
<p>For Xen HVM, The boot order is a string of letters listing the boot devices, with valid device letters being:</p>
<dl> 
<dt>a</dt> 
<dd>floppy drive</dd> 
<dt>c</dt> 
<dd>hard disk</dd> 
<dt>d</dt> 
<dd>CDROM drive</dd> 
<dt>n</dt> 
<dd>network boot (PXE)</dd>
</dl>
<p>The default is not to set an HVM boot order, which is interpreted as 'dc'.</p>
<p>For KVM the boot order is either &quot;floppy&quot;, &quot;cdrom&quot;, &quot;disk&quot; or &quot;network&quot;. Please note that older versions of KVM couldn't netboot from virtio interfaces. This has been fixed in more recent versions and is confirmed to work at least with qemu-kvm 0.11.1. Also note that if you have set the kernel_path option, that will be used for booting, and this setting will be silently ignored.</p> <dl> 
<dt>blockdev_prefix</dt> 
<dd>Valid for the Xen HVM and PVM hypervisors.</dd>
</dl> <p>Relevant to non-pvops guest kernels, in which the disk device names are given by the host. Allows one to specify 'xvd', which helps run Red Hat based installers, driven by anaconda.</p> <dl> 
<dt>floppy_image_path</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>The path to a floppy disk image to attach to the instance. This is useful to install Windows operating systems on Virt/IO disks because you can specify here the floppy for the drivers at installation time.</p> <dl> 
<dt>cdrom_image_path</dt> 
<dd>Valid for the Xen HVM and KVM hypervisors.</dd>
</dl> <p>The path to a CDROM image to attach to the instance.</p> <dl> 
<dt>cdrom2_image_path</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>The path to a second CDROM image to attach to the instance. <b>NOTE</b>: This image can't be used to boot the system. To do that you have to use the 'cdrom_image_path' option.</p> <dl> 
<dt>nic_type</dt> 
<dd>Valid for the Xen HVM and KVM hypervisors.</dd>
</dl> <p>This parameter determines the way the network cards are presented to the instance. The possible options are:</p>
<ul> <li>rtl8139 (default for Xen HVM) (HVM &amp; KVM)</li> <li>ne2k_isa (HVM &amp; KVM)</li> <li>ne2k_pci (HVM &amp; KVM)</li> <li>i82551 (KVM)</li> <li>i82557b (KVM)</li> <li>i82559er (KVM)</li> <li>pcnet (KVM)</li> <li>e1000 (KVM)</li> <li>paravirtual (default for KVM) (HVM &amp; KVM)</li>
</ul> <dl> 
<dt>vif_type</dt> 
<dd>Valid for the Xen HVM hypervisor.</dd>
</dl> <p>This parameter specifies the vif type of the nic configuration of the instance. Unsetting the value leads to no type being specified in the configuration. Note that this parameter only takes effect when the 'nic_type' is not set. The possible options are:</p>
<ul> <li>ioemu</li> <li>vif</li>
</ul> <dl> 
<dt>scsi_controller_type</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>This parameter specifies which type of SCSI controller to use. The possible options are:</p>
<ul> <li>lsi [default]</li> <li>megasas</li> <li>virtio-scsi-pci</li>
</ul> <dl> 
<dt>kvm_pci_reservations</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>The number of PCI slots that QEMU will manage implicitly. By default Ganeti will let QEMU use the first 12 slots (i.e. PCI slots 0-11) on its own and will start adding disks and NICs from the 13rd slot (i.e. PCI slot 12) onwards. So by default one can add 20 PCI devices (32 - 12). To support more than that, this hypervisor parameter should be set accordingly (e.g. to 8).</p> <dl> 
<dt>disk_type</dt> 
<dd>Valid for the Xen HVM and KVM hypervisors.</dd>
</dl> <p>This parameter determines the way the disks are presented to the instance. The possible options are:</p>
<ul> <li>ioemu [default] (HVM &amp; KVM)</li> <li>paravirtual (HVM &amp; KVM)</li> <li>ide (KVM)</li> <li>scsi (KVM)</li> <li>sd (KVM)</li> <li>mtd (KVM)</li> <li>pflash (KVM)</li>
</ul> <dl> 
<dt>cdrom_disk_type</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>This parameter determines the way the cdroms disks are presented to the instance. The default behavior is to get the same value of the earlier parameter (disk_type). The possible options are:</p>
<ul> <li>paravirtual</li> <li>ide</li> <li>scsi</li> <li>sd</li> <li>mtd</li> <li>pflash</li>
</ul> <dl> 
<dt>vnc_bind_address</dt> 
<dd>Valid for the Xen HVM and KVM hypervisors.</dd>
</dl> <p>Specifies the address that the VNC listener for this instance should bind to. Valid values are IPv4 addresses. Use the address 0.0.0.0 to bind to all available interfaces (this is the default) or specify the address of one of the interfaces on the node to restrict listening to that interface.</p> <dl> 
<dt>vnc_password_file</dt> 
<dd>Valid for the Xen HVM and KVM hypervisors.</dd>
</dl> <p>Specifies the location of the file containing the password for connections using VNC. The default is a file named vnc-cluster-password which can be found in the configuration directory.</p> <dl> 
<dt>vnc_tls</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>A boolean option that controls whether the VNC connection is secured with TLS.</p> <dl> 
<dt>vnc_x509_path</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>If vnc_tls is enabled, this options specifies the path to the x509 certificate to use.</p> <dl> 
<dt>vnc_x509_verify</dt> 
<dd>Valid for the KVM hypervisor.</dd> 
<dt>spice_bind</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>Specifies the address or interface on which the SPICE server will listen. Valid values are:</p>
<ul> <li>IPv4 addresses, including 0.0.0.0 and 127.0.0.1</li> <li>IPv6 addresses, including :: and ::1</li> <li>names of network interfaces</li>
</ul>
<p>If a network interface is specified, the SPICE server will be bound to one of the addresses of that interface.</p> <dl> 
<dt>spice_ip_version</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>Specifies which version of the IP protocol should be used by the SPICE server.</p>
<p>It is mainly intended to be used for specifying what kind of IP addresses should be used if a network interface with both IPv4 and IPv6 addresses is specified via the spice_bind parameter. In this case, if the spice_ip_version parameter is not used, the default IP version of the cluster will be used.</p> <dl> 
<dt>spice_password_file</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>Specifies a file containing the password that must be used when connecting via the SPICE protocol. If the option is not specified, passwordless connections are allowed.</p> <dl> 
<dt>spice_image_compression</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>Configures the SPICE lossless image compression. Valid values are:</p>
<ul> <li>auto_glz</li> <li>auto_lz</li> <li>quic</li> <li>glz</li> <li>lz</li> <li>off</li>
</ul> <dl> 
<dt>spice_jpeg_wan_compression</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>Configures how SPICE should use the jpeg algorithm for lossy image compression on slow links. Valid values are:</p>
<ul> <li>auto</li> <li>never</li> <li>always</li>
</ul> <dl> 
<dt>spice_zlib_glz_wan_compression</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>Configures how SPICE should use the zlib-glz algorithm for lossy image compression on slow links. Valid values are:</p>
<ul> <li>auto</li> <li>never</li> <li>always</li>
</ul> <dl> 
<dt>spice_streaming_video</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>Configures how SPICE should detect video streams. Valid values are:</p>
<ul> <li>off</li> <li>all</li> <li>filter</li>
</ul> <dl> 
<dt>spice_playback_compression</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>Configures whether SPICE should compress audio streams or not.</p> <dl> 
<dt>spice_use_tls</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>Specifies that the SPICE server must use TLS to encrypt all the traffic with the client.</p> <dl> 
<dt>spice_tls_ciphers</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>Specifies a list of comma-separated ciphers that SPICE should use for TLS connections. For the format, see man <b>cipher</b>(1).</p> <dl> 
<dt>spice_use_vdagent</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>Enables or disables passing mouse events via SPICE vdagent.</p> <dl> 
<dt>cpu_type</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>This parameter determines the emulated cpu for the instance. If this parameter is empty (which is the default configuration), it will not be passed to KVM which defaults to the emulated 'qemu64' type.</p>
<p>Be aware of setting this parameter to &quot;host&quot; if you have nodes with mixed CPU models. Live migration may stop working or crash the instance in this situation.</p>
<p>If you leave this parameter unset or use one of the generic types (e.g. &quot;qemu32&quot;, &quot;qemu64&quot;, &quot;kvm32&quot; or &quot;kvm64&quot;) your instances will not be able to benefit from advanced CPU instructions such as AES-NI or RDRAND. Please be aware these generic CPU types also lack security features such as mitigations to the Meltdown and Spectre family of processor vulnerabilities.</p>
<p>You can query for supported CPU types by running the QEMU/KVM binary with the following parameter:</p>
<dl> 
 
<dd> <pre>qemu-system-x86_64 -cpu ?
    </pre> </dd>
</dl>
<p>More information can be found in the Qemu / KVM CPU model configuration documentation. Please check there for the recommended settings.</p> <dl> 
<dt>acpi</dt> 
<dd>Valid for the Xen HVM and KVM hypervisors.</dd>
</dl> <p>A boolean option that specifies if the hypervisor should enable ACPI support for this instance. By default, ACPI is disabled.</p>
<p>ACPI should be enabled for user shutdown detection. See user_shutdown.</p> <dl> 
<dt>pae</dt> 
<dd>Valid for the Xen HVM and KVM hypervisors.</dd>
</dl> <p>A boolean option that specifies if the hypervisor should enable PAE support for this instance. The default is false, disabling PAE support.</p> <dl> 
<dt>viridian</dt> 
<dd>Valid for the Xen HVM hypervisor.</dd>
</dl> <p>A boolean option that specifies if the hypervisor should enable viridian (Hyper-V) for this instance. The default is false, disabling viridian support.</p> <dl> 
<dt>use_guest_agent</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>A boolean option that specifies if the hypervisor should enable the QEMU Guest Agent protocol for this instance. By default, the Guest Agent is disabled.</p> <dl> 
<dt>use_localtime</dt> 
<dd>Valid for the Xen HVM and KVM hypervisors.</dd>
</dl> <p>A boolean option that specifies if the instance should be started with its clock set to the localtime of the machine (when true) or to the UTC (When false). The default is false, which is useful for Linux/Unix machines; for Windows OSes, it is recommended to enable this parameter.</p> <dl> 
<dt>kernel_path</dt> 
<dd>Valid for the Xen PVM and KVM hypervisors.</dd>
</dl> <p>This option specifies the path (on the node) to the kernel to boot the instance with. Xen PVM instances always require this, while for KVM if this option is empty, it will cause the machine to load the kernel from its disks (and the boot will be done accordingly to boot_order).</p> <dl> 
<dt>kernel_args</dt> 
<dd>Valid for the Xen PVM and KVM hypervisors.</dd>
</dl> <p>This options specifies extra arguments to the kernel that will be loaded. This is always used for Xen PVM, while for KVM it is only used if the kernel_path option is also specified.</p>
<p>The default setting for this value is simply &quot;ro&quot;, which mounts the root disk (initially) in read-only one. For example, setting this to single will cause the instance to start in single-user mode.</p>
<p>Note that the hypervisor setting serial_console appends &quot;console=ttyS0,&lt;serial_speed&gt;&quot; to the end of kernel_args in KVM.</p> <dl> 
<dt>initrd_path</dt> 
<dd>Valid for the Xen PVM and KVM hypervisors.</dd>
</dl> <p>This option specifies the path (on the node) to the initrd to boot the instance with. Xen PVM instances can use this always, while for KVM if this option is only used if the kernel_path option is also specified. You can pass here either an absolute filename (the path to the initrd) if you want to use an initrd, or use the format no_initrd_path for no initrd.</p> <dl> 
<dt>root_path</dt> 
<dd>Valid for the Xen PVM and KVM hypervisors.</dd>
</dl> <p>This options specifies the name of the root device. This is always needed for Xen PVM, while for KVM it is only used if the kernel_path option is also specified.</p>
<p>Please note, that if this setting is an empty string and the hypervisor is Xen it will not be written to the Xen configuration file</p> <dl> 
<dt>serial_console</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>This boolean option specifies whether to emulate a serial console for the instance. Note that some versions of KVM have a bug that will make an instance hang when configured to use the serial console unless a connection is made to it within about 2 seconds of the instance's startup. For such case it's recommended to disable this option, which is enabled by default.</p>
<p>Enabling serial console emulation also appends &quot;console=ttyS0,&lt;serial_speed&gt;&quot; to the end of kernel_args in KVM and may interfere with previous settings.</p> <dl> 
<dt>serial_speed</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>This integer option specifies the speed of the serial console. Common values are 9600, 19200, 38400, 57600 and 115200: choose the one which works on your system. (The default is 38400 for historical reasons, but newer versions of kvm/qemu work with 115200)</p> <dl> 
<dt>disk_cache</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>The disk cache mode. It controls QEMUs internal 'cache.writeback', 'cache.direct' and 'cache.no-flush' settings, based on the table found in man <b><a href="/docs/linux/man/1-qemu-system-x86_64/">qemu-system-x86_64</a></b>(1). It supports three cache modes: <i>none</i> (for direct I/O), <i>writethrough</i> (to use the host cache but report completion to the guest only when the host has committed the changes to disk) or <i>writeback</i> (to use the host cache and report completion as soon as the data is in the host cache). The value 'default' has been kept in Ganeti for backwards compatibility and corresponds to <i>writeback</i>. Note that certain disk templates in Ganeti may override the cache mode to allow for safe live migrations.</p> <dl> 
<dt>disk_aio</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>This parameter controls the way in which KVM interactions with the kernel I/O subsystem. It defaults to <i>threads</i> for backwards compatibility, but on recent installations <i>native</i> or <i>io_uring</i> would be the recommended way. For <i>io_uring</i> to work, QEMU 5.0 and Linux kernel 5.1 are the minimum requirements.</p> <dl> 
<dt>disk_discard</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>discard is one of <i>ignore</i> or <i>unmap</i> and controls whether discard (also known as trim or unmap) requests are ignored or passed to the filesystem. Some machine types may not support discard requests.</p> <dl> 
<dt>security_model</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>The security model for kvm. Currently one of <i>none</i>, <i>user</i> or <i>pool</i>. Under <i>none</i>, the default, nothing is done and instances are run as the Ganeti daemon user (normally root).</p>
<p>Under <i>user</i> kvm will drop privileges and become the user specified by the security_domain parameter.</p>
<p>Under <i>pool</i> a global cluster pool of users will be used, making sure no two instances share the same user on the same node. (this mode is not implemented yet)</p> <dl> 
<dt>security_domain</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>Under security model <i>user</i> the username to run the instance under. It must be a valid username existing on the host.</p>
<p>Cannot be set under security model <i>none</i> or <i>pool</i>.</p> <dl> 
<dt>kvm_flag</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>If <i>enabled</i> accel=kvm is appended to the -machine parameter <i>Disabling</i> (or not setting this flag at all) currently does nothing.</p> <dl> 
<dt>mem_path</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>This option passes the -mem-path argument to kvm with the path (on the node) to the mount point of the hugetlbfs file system, along with the -mem-prealloc argument too.</p> <dl> 
<dt>use_chroot</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>This boolean option determines whether to run the KVM instance in a chroot directory.</p>
<p>If it is set to true, an empty directory is created before starting the instance and its path is passed via the -chroot flag to kvm. The directory is removed when the instance is stopped.</p>
<p>It is set to false by default.</p> <dl> 
<dt>user_shutdown</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>This boolean option determines whether the KVM instance supports user shutdown detection. This option does not necessarily require ACPI enabled, but ACPI must be enabled for users to poweroff their KVM instances.</p>
<p>If it is set to true, the user can shutdown this KVM instance and its status is reported as USER_down.</p>
<p>It is set to false by default.</p> <dl> 
<dt>migration_downtime</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>The maximum amount of time (in ms) a KVM instance is allowed to be frozen during a live migration, in order to copy dirty memory pages. Default value is 30ms, but you may need to increase this value for busy instances.</p>
<p>This option is only effective with kvm versions &gt;= 87 and qemu-kvm versions &gt;= 0.11.0.</p> <dl> 
<dt>cpu_mask</dt> 
<dd>Valid for the Xen, KVM and LXC hypervisors.</dd>
</dl> <p>The processes belonging to the given instance are only scheduled on the specified CPUs.</p>
<p>The format of the mask can be given in three forms. First, the word &quot;all&quot;, which signifies the common case where all VCPUs can live on any CPU, based on the hypervisor's decisions.</p>
<p>Second, a comma-separated list of CPU IDs or CPU ID ranges. The ranges are defined by a lower and higher boundary, separated by a dash, and the boundaries are inclusive. In this form, all VCPUs of the instance will be mapped on the selected list of CPUs. Example: 0-2,5, mapping all VCPUs (no matter how many) onto physical CPUs 0, 1, 2 and 5.</p>
<p>The last form is used for explicit control of VCPU-CPU pinnings. In this form, the list of VCPU mappings is given as a colon (:) separated list, whose elements are the possible values for the second or first form above. In this form, the number of elements in the colon-separated list must_ equal the number of VCPUs of the instance.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre><i># Map the entire instance to CPUs 0-2</i>
gnt-instance modify -H cpu_mask=0-2 my-inst
<i># Map vCPU 0 to physical CPU 1 and vCPU 1 to CPU 3 (assuming 2 vCPUs)</i>
gnt-instance modify -H cpu_mask=1:3 my-inst
<i># Pin vCPU 0 to CPUs 1 or 2, and vCPU 1 to any CPU</i>
gnt-instance modify -H cpu_mask=1-2:all my-inst
<i># Pin vCPU 0 to any CPU, vCPU 1 to CPUs 1, 3, 4 or 5, and CPU 2 to</i>
<i># CPU 0 (backslashes for escaping the comma)</i>
gnt-instance modify -H cpu_mask=all:1\\,3-5:0 my-inst
<i># Pin entire VM to CPU 0</i>
gnt-instance modify -H cpu_mask=0 my-inst
<i># Turn off CPU pinning (default setting)</i>
gnt-instance modify -H cpu_mask=all my-inst
    </pre> </dd>
</dl> <dl> 
<dt>cpu_cap</dt> 
<dd>Valid for the Xen hypervisor.</dd>
</dl> <p>Set the maximum amount of cpu usage by the VM. The value is a percentage between 0 and (100 * number of VCPUs). Default cap is 0: unlimited.</p> <dl> 
<dt>cpu_weight</dt> 
<dd>Valid for the Xen hypervisor.</dd>
</dl> <p>Set the cpu time ratio to be allocated to the VM. Valid values are between 1 and 65535. Default weight is 256.</p> <dl> 
<dt>usb_mouse</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>This option specifies the usb mouse type to be used. It can be &quot;mouse&quot; or &quot;tablet&quot;. When using VNC it's recommended to set it to &quot;tablet&quot;.</p> <dl> 
<dt>keymap</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>This option specifies the keyboard mapping to be used. It is only needed when using the VNC console. For example: &quot;fr&quot; or &quot;en-gb&quot;.</p> <dl> 
<dt>reboot_behavior</dt> 
<dd>Valid for Xen PVM, Xen HVM and KVM hypervisors.</dd>
</dl> <p>Normally if an instance reboots, the hypervisor will restart it. If this option is set to exit, the hypervisor will treat a reboot as a shutdown instead.</p>
<p>It is set to reboot by default.</p> <dl> 
<dt>cpu_cores</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>Number of emulated CPU cores.</p> <dl> 
<dt>cpu_threads</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>Number of emulated CPU threads.</p> <dl> 
<dt>cpu_sockets</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>Number of emulated CPU sockets.</p> <dl> 
<dt>soundhw</dt> 
<dd>Valid for Xen PVM, Xen HVM and KVM hypervisors.</dd>
</dl> <p>The soundcard to emulate inside your instance. Please consult Qemu (-audio model=help) for a list of valid soundcard models. hda or ac97 are probably the most useful ones.</p> <dl> 
<dt>cpuid</dt> 
<dd>Valid for the XEN hypervisor.</dd>
</dl> <p>Modify the values returned by <a href="http://en.wikipedia.org/wiki/CPUID">CPUID</a> instructions run within instances.</p>
<p>This allows you to enable migration between nodes with different CPU attributes like cores, threads, hyperthreading or SS4 support by hiding the extra features where needed.</p>
<p>See the XEN documentation for syntax and more information.</p> <dl> 
<dt>usb_devices</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>Space separated list of usb devices. These can be emulated devices or passthrough ones, and each one gets passed to kvm with its own -usbdevice option. See the <b><a href="/docs/linux/man/1-qemu/">qemu</a></b>(1) manpage for the syntax of the possible components. Note that values set with this parameter are split on a space character and currently don't support quoting. For backwards compatibility reasons, the RAPI interface keeps accepting comma separated lists too.</p> <dl> 
<dt>vga</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>Emulated vga mode, passed the the kvm -vga option.</p> <dl> 
<dt>kvm_extra</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>Any other option to the KVM hypervisor, useful tweaking anything that Ganeti doesn't support. Values with a space in the parameter must be be double quoted.</p> <dl> 
<dt>machine_version</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>Use in case an instance must be booted with an exact type of machine version (due to e.g. outdated drivers). In case it's not set the default version supported by your version of kvm is used. Ganeti currently only supports the pc types properly. However, you should not set it to pc but rather to a specific version, e.g. pc-i440fx-9.2 if you plan to use live migration. You can obtain the default machine version by running:</p>
<dl> 
 
<dd> <pre>kvm -M ?
    </pre> </dd>
</dl>
<p>Look for the line containing (default). Setting it just to pc will cause problems during rolling cluster upgrades, because your instance will live-migrate into a different kvm version which has a different understanding of what exactly &quot;pc&quot; is.</p> <dl> 
<dt>migration_caps</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>Enable specific migration capabilities by providing a &quot;:&quot; separated list of supported capabilities. QEMU version 1.7.0 defines x-rdma-pin-all, auto-converge, zero-blocks, and xbzrle.</p>
<p>QEMU version 2.5 defines x-postcopy-ram and 2.6 renames this to postcopy-ram. If x-postcopy-ram or postcopy-ram are enabled, Ganeti will automatically move a migration to postcopy mode after a dirty_sync_count of 2. Other than normal live migration, that can recover from dying destination node, it is not possible to recover from dying source node during active postcopy migration.</p>
<p>Please note that while a combination of xbzrle and auto-converge might speed up the migration process significantly, the first may cause BSOD on Windows8r2 instances running on drbd.</p> <dl> 
<dt>kvm_path</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>Path to the userspace KVM (or qemu) program.</p> <dl> 
<dt>vhost_net</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>This boolean option determines whether the tap devices used by the KVM paravirtual nics (virtio-net) will use accelerated data plane, passing network packets directly between host and guest kernel, without going through userspace emulation layer (qemu).</p>
<p>Historically it is set to false by default. New Clusters created with Ganeti-3.1 and newer defaults to true. Everyone is encouraged to enable it.</p> <dl> 
<dt>vnet_hdr</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>This boolean option determines whether the tap devices used by the KVM paravirtual nics (virtio-net) will get created with VNET_HDR (IFF_VNET_HDR) support.</p>
<p>If set to false, it effectively disables offloading on the virio-net interfaces, which prevents host kernel tainting and log flooding, when dealing with broken or malicious virtio-net drivers.</p>
<p>It is set to true by default.</p> <dl> 
<dt>virtio_net_queues</dt> 
<dd>Valid for the KVM hypervisor.</dd>
</dl> <p>Set a number of queues (file descriptors) for tap device to parallelize packets sending or receiving. Tap devices will be created with MULTI_QUEUE (IFF_MULTI_QUEUE) support. This only works with KVM paravirtual nics (virtio-net) and the maximum number of queues is limited to 8. Technically this is an extension of vnet_hdr which must be enabled for multiqueue support.</p>
<p>If set to 1 queue, it effectively disables multiqueue support on the tap and virio-net devices.</p>
<p>For instances it is necessary to manually set number of queues (on Linux using: ethtool -L ethX combined $queues).</p>
<p>It is set to 1 by default.</p> <dl> 
<dt>startup_timeout</dt> 
<dd>Valid for the LXC hypervisor.</dd>
</dl> <p>This integer option specifies the number of seconds to wait for the state of an LXC container changes to &quot;RUNNING&quot; after startup, as reported by lxc-wait. Otherwise we assume an error has occurred and report it.</p>
<p>It is set to 30 by default.</p> <dl> 
<dt>extra_cgroups</dt> 
<dd>Valid for the LXC hypervisor.</dd>
</dl> <p>This option specifies the list of cgroup subsystems that will be mounted alongside the needed ones before starting LXC containers.</p>
<p>Since LXC version &gt;= 1.0.0, LXC strictly requires all cgroup subsystems to be mounted before starting a container. Users can control the list of desired cgroup subsystems for LXC containers by specifying the lxc.cgroup.use parameter in the LXC system configuration file(see: <b><a href="/docs/linux/man/5-lxc-system-conf/">lxc.system.conf</a></b>(5)). Its default value is &quot;@kernel&quot; which means all cgroup kernel subsystems.</p>
<p>The LXC hypervisor of Ganeti ensures that all cgroup subsystems needed to start an LXC container are mounted, as well as the subsystems specified in this parameter. The needed subsystems are currently cpuset, memory, devices, and cpuacct.</p>
<p>The value of this parameter should be a list of cgroup subsystems separated by a comma(e.g., &quot;net_cls,perf_event,blkio&quot;).</p>
<p>If this parameter is not specified, a list of subsystems will be taken from /proc/cgroups instead.</p> <dl> 
<dt>drop_capabilities</dt> 
<dd>Valid for the LXC hypervisor.</dd>
</dl> <p>This option specifies the list of capabilities which should be dropped for a LXC container. Each value of this option must be in the same form as the lxc.cap.drop configuration parameter of <b><a href="/docs/linux/man/5-lxc-container-conf/">lxc.container.conf</a></b>(5). It is the lower case of the capability name without the &quot;CAP_&quot; prefix (e.g., &quot;sys_module,sys_time&quot;). See <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7) for more details about Linux capabilities. Note that some capabilities are required by the LXC container (see: <b><a href="/docs/linux/man/5-lxc-container-conf/">lxc.container.conf</a></b>(5)). Also note that the CAP_SYS_BOOT is required(should not be dropped) to perform the soft reboot for the LXC container.</p>
<p>The default value is mac_override,sys_boot,sys_module,sys_time.</p> <dl> 
<dt>devices</dt> 
<dd>Valid for the LXC hypervisor.</dd>
</dl> <p>This option specifies the list of devices that can be accessed from inside of the LXC container. Each value of this option must have the same form as the lxc.cgroup.devices.allow configuration parameter of <b><a href="/docs/linux/man/5-lxc-container-conf/">lxc.container.conf</a></b>(5). It consists of the type(a: all, b: block, c: character), the major-minor pair, and the access type sequence(r: read, w: write, m: mknod), e.g. &quot;c 1:3 rw&quot;. If you'd like to allow the LXC container to access /dev/null and /dev/zero with read-write access, you can set this parameter to: &quot;c 1:3 rw,c 1:5 rw&quot;. The LXC hypervisor drops all direct device access by default, so if you want to allow the LXC container to access an additional device which is not included in the default value of this parameter, you have to set this parameter manually.</p>
<p>By default, this parameter contains (/dev/null, /dev/zero, /dev/full, /dev/random, /dev/urandom, /dev/aio, /dev/tty, /dev/console, /dev/ptmx and first block of Unix98 PTY slaves) with read-write(rw) access.</p> <dl> 
<dt>extra_config</dt> 
<dd>Valid for the LXC hypervisor.</dd>
</dl> <p>This option specifies the list of extra config parameters which are not supported by the Ganeti LXC hypervisor natively. Each value of this option must be a valid line of the LXC container config file(see: <b><a href="/docs/linux/man/5-lxc-container-conf/">lxc.container.conf</a></b>(5)).</p>
<p>This parameter is not set by default.</p> <dl> 
<dt>num_ttys</dt> 
<dd>Valid for the LXC hypervisor.</dd>
</dl> <p>This option specifies the number of ttys(actually ptys) that should be allocated for the LXC container. You can disable pty devices allocation for the LXC container by setting this parameter to 0, but you can't use <b>gnt-instance</b> <b>console</b> in this case.</p>
<p>It is set to 6 by default.</p> <p>The -O (--os-parameters) option allows customisation of the OS parameters. The actual parameter names and values depend on the OS being used, but the syntax is the same key=value. For example, setting a hypothetical dhcp parameter to yes can be achieved by:</p>
<dl> 
 
<dd> <pre>gnt-instance add -O dhcp=yes ...
    </pre> </dd>
</dl>
<p>You can also specify OS parameters that should not be logged but reused at the next reinstall with --os-parameters-private and OS parameters that should not be logged or saved to configuration with --os-parameters-secret. Bear in mind that:</p> <ul> <li>Launching the daemons in debug mode will cause debug logging to happen, which leaks private and secret parameters to the log files. Do not use the debug mode in production. Daemons will emit a warning on startup if they are in debug mode.</li> <li>You will have to pass again all --os-parameters-secret parameters should you want to reinstall this instance.</li>
</ul> <p>The -I (--iallocator) option specifies the instance allocator plugin to use (. means the default allocator). If you pass in this option the allocator will select nodes for this instance automatically, so you don't need to pass them with the -n option. For more information please refer to the instance allocator documentation.</p>
<p>The -g (--node-group) option can be used to create the instance in a particular node group, specified by name.</p>
<p>The -t (--disk-template) options specifies the disk layout type for the instance. If no disk template is specified, the default disk template is used. The default disk template is the first in the list of enabled disk templates, which can be adjusted cluster-wide with gnt-cluster modify. The available choices for disk templates are:</p>
<dl> 
<dt>diskless</dt> 
<dd>This creates an instance with no disks. Its useful for testing only (or other special cases).</dd> 
<dt>file</dt> 
<dd>Disk devices will be regular files.</dd> 
<dt>sharedfile</dt> 
<dd>Disk devices will be regular files on a shared directory.</dd> 
<dt>plain</dt> 
<dd>Disk devices will be logical volumes.</dd> 
<dt>drbd</dt> 
<dd>Disk devices will be drbd (version 8.x) on top of lvm volumes.</dd> 
<dt>rbd</dt> 
<dd>Disk devices will be rbd volumes residing inside a RADOS cluster.</dd> 
<dt>blockdev</dt> 
<dd>Disk devices will be adopted pre-existent block devices.</dd> 
<dt>ext</dt> 
<dd>Disk devices will be provided by external shared storage, through the ExtStorage Interface using ExtStorage providers.</dd>
</dl>
<p>The optional second value of the -n (--node) is used for the drbd template type and specifies the remote node.</p>
<p>If you do not want gnt-instance to wait for the disk mirror to be synced, use the --no-wait-for-sync option.</p>
<p>The --file-storage-dir specifies the relative path under the cluster-wide file storage directory to store file-based disks. It is useful for having different subdirectories for different instances. The full path of the directory where the disk files are stored will consist of cluster-wide file storage directory + optional subdirectory + instance name. This option is only relevant for instances using the file storage backend.</p>
<p>The --file-driver specifies the driver to use for file-based disks. Note that currently these drivers work with the xen hypervisor only. This option is only relevant for instances using the file storage backend. The available choices are:</p>
<dl> 
<dt>loop</dt> 
<dd>Kernel loopback driver. This driver uses loopback devices to access the filesystem within the file. However, running I/O intensive applications in your instance using the loop driver might result in slowdowns. Furthermore, if you use the loopback driver consider increasing the maximum amount of loopback devices (on most systems it's 8) using the max_loop param.</dd> 
<dt>blktap</dt> 
<dd>The blktap driver (for Xen hypervisors). In order to be able to use the blktap driver you should check if the 'blktapctrl' user space disk agent is running (usually automatically started via xend). This user-level disk I/O interface has the advantage of better performance. Especially if you use a network file system (e.g. NFS) to store your instances this is the recommended choice.</dd> 
<dt>blktap2</dt> 
<dd>Analogous to the blktap driver, but used by newer versions of Xen.</dd>
</dl>
<p>If --ignore-ipolicy is given any instance policy violations occurring during this operation are ignored.</p>
<p>The -c and --communication specify whether to enable/disable instance communication, which is a communication mechanism between the instance and the host.</p>
<p>The --tags allows tags to be applied to the instance, typically to influence the allocator. Multiple tags can be separated with commas.</p>
<p>See <b>ganeti</b>(7) for a description of --submit and other common options.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre># gnt-instance add -t file --disk 0:size=30g -B maxmem=512 -o debian-etch \
  -n node1.example.com --file-storage-dir=mysubdir instance1.example.com
# gnt-instance add -t plain --disk 0:size=30g -B maxmem=1024,minmem=512 \
  -o debian-etch -n node1.example.com instance1.example.com
# gnt-instance add -t plain --disk 0:size=30g --disk 1:size=100g,vg=san \
  -B maxmem=512 -o debian-etch -n node1.example.com instance1.example.com
# gnt-instance add -t drbd --disk 0:size=30g -B maxmem=512 -o debian-etch \
  -n node1.example.com:node2.example.com instance2.example.com
# gnt-instance add -t rbd --disk 0:size=30g -B maxmem=512 -o debian-etch \
  -n node1.example.com instance1.example.com
# gnt-instance add -t ext --disk 0:size=30g,provider=pvdr1 -B maxmem=512 \
  -o debian-etch -n node1.example.com instance1.example.com
# gnt-instance add -t ext --disk 0:size=30g,provider=pvdr1,param1=val1 \
  --disk 1:size=40g,provider=pvdr2,param2=val2,param3=val3 -B maxmem=512 \
  -o debian-etch -n node1.example.com instance1.example.com
    </pre> </dd>
</dl> <h3>BATCH-CREATE</h3>
<p><b>batch-create</b></p>
<p>[{-I|--iallocator} <i>instance allocator</i>]</p>
<p>{instances_file.json}</p>
<p>This command (similar to the Ganeti 1.2 <b>batcher</b> tool) submits multiple instance creation jobs based on a definition file. This file can contain all options which are valid when adding an instance with the exception of the iallocator field. The IAllocator is, for optimization purposes, only allowed to be set for the whole batch operation using the --iallocator parameter.</p>
<p>The instance file must be a valid-formed JSON file, containing an array of dictionaries with instance creation parameters. All parameters (except iallocator) which are valid for the instance creation OP code are allowed. The most important ones are:</p>
<dl> 
<dt>instance_name</dt> 
<dd>The FQDN of the new instance.</dd> 
<dt>disk_template</dt> 
<dd>The disk template to use for the instance, the same as in the <b>add</b> command.</dd> 
<dt>disks</dt> 
<dd>Array of disk specifications. Each entry describes one disk as a dictionary of disk parameters.</dd> 
<dt>beparams</dt> 
<dd>A dictionary of backend parameters.</dd> 
<dt>hypervisor</dt> 
<dd>The hypervisor for the instance.</dd> 
<dt>hvparams</dt> 
<dd>A dictionary with the hypervisor options. If not passed, the default hypervisor options will be inherited.</dd> 
<dt>nics</dt> 
<dd>List of NICs that will be created for the instance. Each entry should be a dict, with mac, ip, mode and link as possible keys. Please don't provide the &quot;mac, ip, mode, link&quot; parent keys if you use this method for specifying NICs.</dd> 
<dt>pnode, snode</dt> 
<dd>The primary and optionally the secondary node to use for the instance (in case an iallocator script is not used). If those parameters are given, they have to be given consistently for all instances in the batch operation.</dd> 
<dt>start</dt> 
<dd>whether to start the instance</dd> 
<dt>ip_check</dt> 
<dd>Skip the check for already-in-use instance; see the description in the <b>add</b> command for details.</dd> 
<dt>name_check</dt> 
<dd>Skip the name check for instances; see the description in the <b>add</b> command for details.</dd> 
<dt>file_storage_dir, file_driver</dt> 
<dd>Configuration for the file disk type, see the <b>add</b> command for details.</dd>
</dl>
<p>A simple definition for one instance can be (with most of the parameters taken from the cluster defaults):</p>
<dl> 
 
<dd> <pre>[
  {
    &quot;mode&quot;: &quot;create&quot;,
    &quot;instance_name&quot;: &quot;instance1.example.com&quot;,
    &quot;disk_template&quot;: &quot;drbd&quot;,
    &quot;os_type&quot;: &quot;debootstrap&quot;,
    &quot;disks&quot;: [{&quot;size&quot;:&quot;1024&quot;}],
    &quot;nics&quot;: [{}],
    &quot;hypervisor&quot;: &quot;xen-pvm&quot;
  },
  {
    &quot;mode&quot;: &quot;create&quot;,
    &quot;instance_name&quot;: &quot;instance2.example.com&quot;,
    &quot;disk_template&quot;: &quot;drbd&quot;,
    &quot;os_type&quot;: &quot;debootstrap&quot;,
    &quot;disks&quot;: [{&quot;size&quot;:&quot;4096&quot;, &quot;mode&quot;: &quot;rw&quot;, &quot;vg&quot;: &quot;xenvg&quot;}],
    &quot;nics&quot;: [{}],
    &quot;hypervisor&quot;: &quot;xen-hvm&quot;,
    &quot;hvparams&quot;: {&quot;acpi&quot;: true},
    &quot;beparams&quot;: {&quot;maxmem&quot;: 512, &quot;minmem&quot;: 256}
  }
]
    </pre> </dd>
</dl>
<p>The command will display the job id for each submitted instance, as follows:</p>
<dl> 
 
<dd> <pre># gnt-instance batch-create instances.json
Submitted jobs 37, 38
    </pre> </dd>
</dl>
<p>Note: If the allocator is used for computing suitable nodes for the instances, it will only take into account disk information for the default disk template. That means, even if other disk templates are specified for the instances, storage space information of these disk templates will not be considered in the allocation computation.</p> <h3>REMOVE</h3>
<p><b>remove</b> [--ignore-failures] [--shutdown-timeout=*N*] [--submit]</p>
<p>[--print-jobid] [--force] {<i>instance-name</i>}</p>
<p>Remove an instance. This will remove all data from the instance and there is <i>no way</i> <i>back</i>. If you are not sure if you use an instance again, use <b>shutdown</b> first and leave it in the shutdown state for a while.</p>
<p>The --ignore-failures option will cause the removal to proceed even in the presence of errors during the removal of the instance (e.g. during the shutdown or the disk removal). If this option is not given, the command will stop at the first error.</p>
<p>The --shutdown-timeout is used to specify how much time (in seconds) to wait before forcing the shutdown (e.g. xl destroy in Xen, killing the kvm process for KVM, etc.). By default two minutes are given to each instance to stop.</p>
<p>The --force option is used to skip the interactive confirmation.</p>
<p>See <b>ganeti</b>(7) for a description of --submit and other common options.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre># gnt-instance remove instance1.example.com
    </pre> </dd>
</dl> <h3>LIST</h3>
<p><b>list</b></p>
<p>[--no-headers] [--separator=*SEPARATOR*] [--units=*UNITS*] [-v]</p>
<p>[{-o|--output} <i>[+]FIELD,...</i>] [--filter] [<i>instance-name</i>...]</p>
<p>Shows the currently configured instances with memory usage, disk usage, the node they are running on, and their run status.</p>
<p>The --no-headers option will skip the initial header line. The --separator option takes an argument which denotes what will be used between the output fields. Both these options are to help scripting.</p>
<p>The units used to display the numeric values in the output varies, depending on the options given. By default, the values will be formatted in the most appropriate unit. If the --separator option is given, then the values are shown in mebibytes to allow parsing by scripts. In both cases, the --units option can be used to enforce a given output unit.</p>
<p>The -v option activates verbose mode, which changes the display of special field states (see <b>ganeti</b>(7)).</p>
<p>The -o (--output) option takes a comma-separated list of output fields. The available fields and their meaning are:</p>
<dl> 
<dt>admin_state</dt> 
<dd>Desired state of the instance</dd> 
<dt>admin_state_source</dt> 
<dd>Who last changed the desired state of the instance</dd> 
<dt>admin_up</dt> 
<dd>Desired state of the instance</dd> 
<dt>be/always_failover</dt> 
<dd>The &quot;always_failover&quot; backend parameter</dd> 
<dt>be/auto_balance</dt> 
<dd>The &quot;auto_balance&quot; backend parameter</dd> 
<dt>be/maxmem</dt> 
<dd>The &quot;maxmem&quot; backend parameter</dd> 
<dt>be/memory</dt> 
<dd>The &quot;maxmem&quot; backend parameter</dd> 
<dt>be/minmem</dt> 
<dd>The &quot;minmem&quot; backend parameter</dd> 
<dt>be/spindle_use</dt> 
<dd>The &quot;spindle_use&quot; backend parameter</dd> 
<dt>be/vcpus</dt> 
<dd>The &quot;vcpus&quot; backend parameter</dd> 
<dt>beparams</dt> 
<dd>Backend parameters (merged)</dd> 
<dt>bridge</dt> 
<dd>Bridge of 1st network interface</dd> 
<dt>console</dt> 
<dd>Instance console information</dd> 
<dt>ctime</dt> 
<dd>Creation timestamp</dd> 
<dt>custom_beparams</dt> 
<dd>Custom backend parameters</dd> 
<dt>custom_hvparams</dt> 
<dd>Custom hypervisor parameters</dd> 
<dt>custom_nicparams</dt> 
<dd>Custom network interface parameters</dd> 
<dt>custom_osparams</dt> 
<dd>Custom operating system parameters</dd> 
<dt>disk.count</dt> 
<dd>Number of disks</dd> 
<dt>disk.name/0</dt> 
<dd>Name of 1st disk</dd> 
<dt>disk.name/1</dt> 
<dd>Name of 2nd disk</dd> 
<dt>disk.name/2</dt> 
<dd>Name of 3rd disk</dd> 
<dt>disk.name/3</dt> 
<dd>Name of 4th disk</dd> 
<dt>disk.name/4</dt> 
<dd>Name of 5th disk</dd> 
<dt>disk.name/5</dt> 
<dd>Name of 6th disk</dd> 
<dt>disk.name/6</dt> 
<dd>Name of 7th disk</dd> 
<dt>disk.name/7</dt> 
<dd>Name of 8th disk</dd> 
<dt>disk.name/8</dt> 
<dd>Name of 9th disk</dd> 
<dt>disk.name/9</dt> 
<dd>Name of 10th disk</dd> 
<dt>disk.name/10</dt> 
<dd>Name of 11th disk</dd> 
<dt>disk.name/11</dt> 
<dd>Name of 12th disk</dd> 
<dt>disk.name/12</dt> 
<dd>Name of 13th disk</dd> 
<dt>disk.name/13</dt> 
<dd>Name of 14th disk</dd> 
<dt>disk.name/14</dt> 
<dd>Name of 15th disk</dd> 
<dt>disk.name/15</dt> 
<dd>Name of 16th disk</dd> 
<dt>disk.names</dt> 
<dd>List of disk names</dd> 
<dt>disk.size/0</dt> 
<dd>Disk size of 1st disk</dd> 
<dt>disk.size/1</dt> 
<dd>Disk size of 2nd disk</dd> 
<dt>disk.size/2</dt> 
<dd>Disk size of 3rd disk</dd> 
<dt>disk.size/3</dt> 
<dd>Disk size of 4th disk</dd> 
<dt>disk.size/4</dt> 
<dd>Disk size of 5th disk</dd> 
<dt>disk.size/5</dt> 
<dd>Disk size of 6th disk</dd> 
<dt>disk.size/6</dt> 
<dd>Disk size of 7th disk</dd> 
<dt>disk.size/7</dt> 
<dd>Disk size of 8th disk</dd> 
<dt>disk.size/8</dt> 
<dd>Disk size of 9th disk</dd> 
<dt>disk.size/9</dt> 
<dd>Disk size of 10th disk</dd> 
<dt>disk.size/10</dt> 
<dd>Disk size of 11th disk</dd> 
<dt>disk.size/11</dt> 
<dd>Disk size of 12th disk</dd> 
<dt>disk.size/12</dt> 
<dd>Disk size of 13th disk</dd> 
<dt>disk.size/13</dt> 
<dd>Disk size of 14th disk</dd> 
<dt>disk.size/14</dt> 
<dd>Disk size of 15th disk</dd> 
<dt>disk.size/15</dt> 
<dd>Disk size of 16th disk</dd> 
<dt>disk.sizes</dt> 
<dd>List of disk sizes</dd> 
<dt>disk.spindles</dt> 
<dd>List of disk spindles</dd> 
<dt>disk.spindles/0</dt> 
<dd>Spindles of 1st disk</dd> 
<dt>disk.spindles/1</dt> 
<dd>Spindles of 2nd disk</dd> 
<dt>disk.spindles/2</dt> 
<dd>Spindles of 3rd disk</dd> 
<dt>disk.spindles/3</dt> 
<dd>Spindles of 4th disk</dd> 
<dt>disk.spindles/4</dt> 
<dd>Spindles of 5th disk</dd> 
<dt>disk.spindles/5</dt> 
<dd>Spindles of 6th disk</dd> 
<dt>disk.spindles/6</dt> 
<dd>Spindles of 7th disk</dd> 
<dt>disk.spindles/7</dt> 
<dd>Spindles of 8th disk</dd> 
<dt>disk.spindles/8</dt> 
<dd>Spindles of 9th disk</dd> 
<dt>disk.spindles/9</dt> 
<dd>Spindles of 10th disk</dd> 
<dt>disk.spindles/10</dt> 
<dd>Spindles of 11th disk</dd> 
<dt>disk.spindles/11</dt> 
<dd>Spindles of 12th disk</dd> 
<dt>disk.spindles/12</dt> 
<dd>Spindles of 13th disk</dd> 
<dt>disk.spindles/13</dt> 
<dd>Spindles of 14th disk</dd> 
<dt>disk.spindles/14</dt> 
<dd>Spindles of 15th disk</dd> 
<dt>disk.spindles/15</dt> 
<dd>Spindles of 16th disk</dd> 
<dt>disk.uuid/0</dt> 
<dd>UUID of 1st disk</dd> 
<dt>disk.uuid/1</dt> 
<dd>UUID of 2nd disk</dd> 
<dt>disk.uuid/2</dt> 
<dd>UUID of 3rd disk</dd> 
<dt>disk.uuid/3</dt> 
<dd>UUID of 4th disk</dd> 
<dt>disk.uuid/4</dt> 
<dd>UUID of 5th disk</dd> 
<dt>disk.uuid/5</dt> 
<dd>UUID of 6th disk</dd> 
<dt>disk.uuid/6</dt> 
<dd>UUID of 7th disk</dd> 
<dt>disk.uuid/7</dt> 
<dd>UUID of 8th disk</dd> 
<dt>disk.uuid/8</dt> 
<dd>UUID of 9th disk</dd> 
<dt>disk.uuid/9</dt> 
<dd>UUID of 10th disk</dd> 
<dt>disk.uuid/10</dt> 
<dd>UUID of 11th disk</dd> 
<dt>disk.uuid/11</dt> 
<dd>UUID of 12th disk</dd> 
<dt>disk.uuid/12</dt> 
<dd>UUID of 13th disk</dd> 
<dt>disk.uuid/13</dt> 
<dd>UUID of 14th disk</dd> 
<dt>disk.uuid/14</dt> 
<dd>UUID of 15th disk</dd> 
<dt>disk.uuid/15</dt> 
<dd>UUID of 16th disk</dd> 
<dt>disk.uuids</dt> 
<dd>List of disk UUIDs</dd> 
<dt>disk_template</dt> 
<dd>Instance disk template</dd> 
<dt>disk_usage</dt> 
<dd>Total disk space used by instance on each of its nodes; this is not the disk size visible to the instance, but the usage on the node</dd> 
<dt>disks_active</dt> 
<dd>Desired state of the instance disks</dd> 
<dt>forthcoming</dt> 
<dd>Whether the Instance is forthcoming</dd> 
<dt>hv/acpi</dt> 
<dd>The &quot;acpi&quot; hypervisor parameter</dd> 
<dt>hv/blockdev_prefix</dt> 
<dd>The &quot;blockdev_prefix&quot; hypervisor parameter</dd> 
<dt>hv/boot_order</dt> 
<dd>The &quot;boot_order&quot; hypervisor parameter</dd> 
<dt>hv/bootloader_args</dt> 
<dd>The &quot;bootloader_args&quot; hypervisor parameter</dd> 
<dt>hv/bootloader_path</dt> 
<dd>The &quot;bootloader_path&quot; hypervisor parameter</dd> 
<dt>hv/cdrom2_image_path</dt> 
<dd>The &quot;cdrom2_image_path&quot; hypervisor parameter</dd> 
<dt>hv/cdrom_disk_type</dt> 
<dd>The &quot;cdrom_disk_type&quot; hypervisor parameter</dd> 
<dt>hv/cdrom_image_path</dt> 
<dd>The &quot;cdrom_image_path&quot; hypervisor parameter</dd> 
<dt>hv/cpu_cap</dt> 
<dd>The &quot;cpu_cap&quot; hypervisor parameter</dd> 
<dt>hv/cpu_cores</dt> 
<dd>The &quot;cpu_cores&quot; hypervisor parameter</dd> 
<dt>hv/cpu_mask</dt> 
<dd>The &quot;cpu_mask&quot; hypervisor parameter</dd> 
<dt>hv/cpu_sockets</dt> 
<dd>The &quot;cpu_sockets&quot; hypervisor parameter</dd> 
<dt>hv/cpu_threads</dt> 
<dd>The &quot;cpu_threads&quot; hypervisor parameter</dd> 
<dt>hv/cpu_type</dt> 
<dd>The &quot;cpu_type&quot; hypervisor parameter</dd> 
<dt>hv/cpu_weight</dt> 
<dd>The &quot;cpu_weight&quot; hypervisor parameter</dd> 
<dt>hv/cpuid</dt> 
<dd>The &quot;cpuid&quot; hypervisor parameter</dd> 
<dt>hv/device_model</dt> 
<dd>The &quot;device_model&quot; hypervisor parameter</dd> 
<dt>hv/devices</dt> 
<dd>The &quot;devices&quot; hypervisor parameter</dd> 
<dt>hv/disk_aio</dt> 
<dd>The &quot;disk_aio&quot; hypervisor parameter</dd> 
<dt>hv/disk_cache</dt> 
<dd>The &quot;disk_cache&quot; hypervisor parameter</dd> 
<dt>hv/disk_discard</dt> 
<dd>The &quot;disk_discard&quot; hypervisor parameter</dd> 
<dt>hv/disk_type</dt> 
<dd>The &quot;disk_type&quot; hypervisor parameter</dd> 
<dt>hv/drop_capabilities</dt> 
<dd>The &quot;drop_capabilities&quot; hypervisor parameter</dd> 
<dt>hv/extra_cgroups</dt> 
<dd>The &quot;extra_cgroups&quot; hypervisor parameter</dd> 
<dt>hv/extra_config</dt> 
<dd>The &quot;extra_config&quot; hypervisor parameter</dd> 
<dt>hv/floppy_image_path</dt> 
<dd>The &quot;floppy_image_path&quot; hypervisor parameter</dd> 
<dt>hv/init_script</dt> 
<dd>The &quot;init_script&quot; hypervisor parameter</dd> 
<dt>hv/initrd_path</dt> 
<dd>The &quot;initrd_path&quot; hypervisor parameter</dd> 
<dt>hv/kernel_args</dt> 
<dd>The &quot;kernel_args&quot; hypervisor parameter</dd> 
<dt>hv/kernel_path</dt> 
<dd>The &quot;kernel_path&quot; hypervisor parameter</dd> 
<dt>hv/keymap</dt> 
<dd>The &quot;keymap&quot; hypervisor parameter</dd> 
<dt>hv/kvm_extra</dt> 
<dd>The &quot;kvm_extra&quot; hypervisor parameter</dd> 
<dt>hv/kvm_flag</dt> 
<dd>The &quot;kvm_flag&quot; hypervisor parameter</dd> 
<dt>hv/kvm_path</dt> 
<dd>The &quot;kvm_path&quot; hypervisor parameter</dd> 
<dt>hv/kvm_pci_reservations</dt> 
<dd>The &quot;kvm_pci_reservations&quot; hypervisor parameter</dd> 
<dt>hv/machine_version</dt> 
<dd>The &quot;machine_version&quot; hypervisor parameter</dd> 
<dt>hv/mem_path</dt> 
<dd>The &quot;mem_path&quot; hypervisor parameter</dd> 
<dt>hv/migration_caps</dt> 
<dd>The &quot;migration_caps&quot; hypervisor parameter</dd> 
<dt>hv/migration_downtime</dt> 
<dd>The &quot;migration_downtime&quot; hypervisor parameter</dd> 
<dt>hv/nic_type</dt> 
<dd>The &quot;nic_type&quot; hypervisor parameter</dd> 
<dt>hv/num_ttys</dt> 
<dd>The &quot;num_ttys&quot; hypervisor parameter</dd> 
<dt>hv/pae</dt> 
<dd>The &quot;pae&quot; hypervisor parameter</dd> 
<dt>hv/pci_pass</dt> 
<dd>The &quot;pci_pass&quot; hypervisor parameter</dd> 
<dt>hv/reboot_behavior</dt> 
<dd>The &quot;reboot_behavior&quot; hypervisor parameter</dd> 
<dt>hv/root_path</dt> 
<dd>The &quot;root_path&quot; hypervisor parameter</dd> 
<dt>hv/scsi_controller_type</dt> 
<dd>The &quot;scsi_controller_type&quot; hypervisor parameter</dd> 
<dt>hv/security_domain</dt> 
<dd>The &quot;security_domain&quot; hypervisor parameter</dd> 
<dt>hv/security_model</dt> 
<dd>The &quot;security_model&quot; hypervisor parameter</dd> 
<dt>hv/serial_console</dt> 
<dd>The &quot;serial_console&quot; hypervisor parameter</dd> 
<dt>hv/serial_speed</dt> 
<dd>The &quot;serial_speed&quot; hypervisor parameter</dd> 
<dt>hv/soundhw</dt> 
<dd>The &quot;soundhw&quot; hypervisor parameter</dd> 
<dt>hv/spice_bind</dt> 
<dd>The &quot;spice_bind&quot; hypervisor parameter</dd> 
<dt>hv/spice_image_compression</dt> 
<dd>The &quot;spice_image_compression&quot; hypervisor parameter</dd> 
<dt>hv/spice_ip_version</dt> 
<dd>The &quot;spice_ip_version&quot; hypervisor parameter</dd> 
<dt>hv/spice_jpeg_wan_compression</dt> 
<dd>The &quot;spice_jpeg_wan_compression&quot; hypervisor parameter</dd> 
<dt>hv/spice_password_file</dt> 
<dd>The &quot;spice_password_file&quot; hypervisor parameter</dd> 
<dt>hv/spice_playback_compression</dt> 
<dd>The &quot;spice_playback_compression&quot; hypervisor parameter</dd> 
<dt>hv/spice_streaming_video</dt> 
<dd>The &quot;spice_streaming_video&quot; hypervisor parameter</dd> 
<dt>hv/spice_tls_ciphers</dt> 
<dd>The &quot;spice_tls_ciphers&quot; hypervisor parameter</dd> 
<dt>hv/spice_use_tls</dt> 
<dd>The &quot;spice_use_tls&quot; hypervisor parameter</dd> 
<dt>hv/spice_use_vdagent</dt> 
<dd>The &quot;spice_use_vdagent&quot; hypervisor parameter</dd> 
<dt>hv/spice_zlib_glz_wan_compression</dt> 
<dd>The &quot;spice_zlib_glz_wan_compression&quot; hypervisor parameter</dd> 
<dt>hv/startup_timeout</dt> 
<dd>The &quot;startup_timeout&quot; hypervisor parameter</dd> 
<dt>hv/usb_devices</dt> 
<dd>The &quot;usb_devices&quot; hypervisor parameter</dd> 
<dt>hv/usb_mouse</dt> 
<dd>The &quot;usb_mouse&quot; hypervisor parameter</dd> 
<dt>hv/use_bootloader</dt> 
<dd>The &quot;use_bootloader&quot; hypervisor parameter</dd> 
<dt>hv/use_chroot</dt> 
<dd>The &quot;use_chroot&quot; hypervisor parameter</dd> 
<dt>hv/use_guest_agent</dt> 
<dd>The &quot;use_guest_agent&quot; hypervisor parameter</dd> 
<dt>hv/use_localtime</dt> 
<dd>The &quot;use_localtime&quot; hypervisor parameter</dd> 
<dt>hv/user_shutdown</dt> 
<dd>The &quot;user_shutdown&quot; hypervisor parameter</dd> 
<dt>hv/vga</dt> 
<dd>The &quot;vga&quot; hypervisor parameter</dd> 
<dt>hv/vhost_net</dt> 
<dd>The &quot;vhost_net&quot; hypervisor parameter</dd> 
<dt>hv/vif_script</dt> 
<dd>The &quot;vif_script&quot; hypervisor parameter</dd> 
<dt>hv/vif_type</dt> 
<dd>The &quot;vif_type&quot; hypervisor parameter</dd> 
<dt>hv/viridian</dt> 
<dd>The &quot;viridian&quot; hypervisor parameter</dd> 
<dt>hv/virtio_net_queues</dt> 
<dd>The &quot;virtio_net_queues&quot; hypervisor parameter</dd> 
<dt>hv/vnc_bind_address</dt> 
<dd>The &quot;vnc_bind_address&quot; hypervisor parameter</dd> 
<dt>hv/vnc_password_file</dt> 
<dd>The &quot;vnc_password_file&quot; hypervisor parameter</dd> 
<dt>hv/vnc_tls</dt> 
<dd>The &quot;vnc_tls&quot; hypervisor parameter</dd> 
<dt>hv/vnc_x509_path</dt> 
<dd>The &quot;vnc_x509_path&quot; hypervisor parameter</dd> 
<dt>hv/vnc_x509_verify</dt> 
<dd>The &quot;vnc_x509_verify&quot; hypervisor parameter</dd> 
<dt>hv/vnet_hdr</dt> 
<dd>The &quot;vnet_hdr&quot; hypervisor parameter</dd> 
<dt>hvparams</dt> 
<dd>Hypervisor parameters (merged)</dd> 
<dt>hypervisor</dt> 
<dd>Hypervisor name</dd> 
<dt>ip</dt> 
<dd>IP address of 1st network interface</dd> 
<dt>mac</dt> 
<dd>MAC address of 1st network interface</dd> 
<dt>mtime</dt> 
<dd>Modification timestamp</dd> 
<dt>name</dt> 
<dd>Instance name</dd> 
<dt>network_port</dt> 
<dd>Instance network port if available (e.g. for VNC console)</dd> 
<dt>nic.bridge/0</dt> 
<dd>Bridge of 1st network interface</dd> 
<dt>nic.bridge/1</dt> 
<dd>Bridge of 2nd network interface</dd> 
<dt>nic.bridge/2</dt> 
<dd>Bridge of 3rd network interface</dd> 
<dt>nic.bridge/3</dt> 
<dd>Bridge of 4th network interface</dd> 
<dt>nic.bridge/4</dt> 
<dd>Bridge of 5th network interface</dd> 
<dt>nic.bridge/5</dt> 
<dd>Bridge of 6th network interface</dd> 
<dt>nic.bridge/6</dt> 
<dd>Bridge of 7th network interface</dd> 
<dt>nic.bridge/7</dt> 
<dd>Bridge of 8th network interface</dd> 
<dt>nic.bridges</dt> 
<dd>List containing each network interface's bridge</dd> 
<dt>nic.count</dt> 
<dd>Number of network interfaces</dd> 
<dt>nic.ip/0</dt> 
<dd>IP address of 1st network interface</dd> 
<dt>nic.ip/1</dt> 
<dd>IP address of 2nd network interface</dd> 
<dt>nic.ip/2</dt> 
<dd>IP address of 3rd network interface</dd> 
<dt>nic.ip/3</dt> 
<dd>IP address of 4th network interface</dd> 
<dt>nic.ip/4</dt> 
<dd>IP address of 5th network interface</dd> 
<dt>nic.ip/5</dt> 
<dd>IP address of 6th network interface</dd> 
<dt>nic.ip/6</dt> 
<dd>IP address of 7th network interface</dd> 
<dt>nic.ip/7</dt> 
<dd>IP address of 8th network interface</dd> 
<dt>nic.ips</dt> 
<dd>List containing each network interface's IP address</dd> 
<dt>nic.link/0</dt> 
<dd>Link of 1st network interface</dd> 
<dt>nic.link/1</dt> 
<dd>Link of 2nd network interface</dd> 
<dt>nic.link/2</dt> 
<dd>Link of 3rd network interface</dd> 
<dt>nic.link/3</dt> 
<dd>Link of 4th network interface</dd> 
<dt>nic.link/4</dt> 
<dd>Link of 5th network interface</dd> 
<dt>nic.link/5</dt> 
<dd>Link of 6th network interface</dd> 
<dt>nic.link/6</dt> 
<dd>Link of 7th network interface</dd> 
<dt>nic.link/7</dt> 
<dd>Link of 8th network interface</dd> 
<dt>nic.links</dt> 
<dd>List containing each network interface's link</dd> 
<dt>nic.mac/0</dt> 
<dd>MAC address of 1st network interface</dd> 
<dt>nic.mac/1</dt> 
<dd>MAC address of 2nd network interface</dd> 
<dt>nic.mac/2</dt> 
<dd>MAC address of 3rd network interface</dd> 
<dt>nic.mac/3</dt> 
<dd>MAC address of 4th network interface</dd> 
<dt>nic.mac/4</dt> 
<dd>MAC address of 5th network interface</dd> 
<dt>nic.mac/5</dt> 
<dd>MAC address of 6th network interface</dd> 
<dt>nic.mac/6</dt> 
<dd>MAC address of 7th network interface</dd> 
<dt>nic.mac/7</dt> 
<dd>MAC address of 8th network interface</dd> 
<dt>nic.macs</dt> 
<dd>List containing each network interface's MAC address</dd> 
<dt>nic.mode/0</dt> 
<dd>Mode of 1st network interface</dd> 
<dt>nic.mode/1</dt> 
<dd>Mode of 2nd network interface</dd> 
<dt>nic.mode/2</dt> 
<dd>Mode of 3rd network interface</dd> 
<dt>nic.mode/3</dt> 
<dd>Mode of 4th network interface</dd> 
<dt>nic.mode/4</dt> 
<dd>Mode of 5th network interface</dd> 
<dt>nic.mode/5</dt> 
<dd>Mode of 6th network interface</dd> 
<dt>nic.mode/6</dt> 
<dd>Mode of 7th network interface</dd> 
<dt>nic.mode/7</dt> 
<dd>Mode of 8th network interface</dd> 
<dt>nic.modes</dt> 
<dd>List containing each network interface's mode</dd> 
<dt>nic.name/0</dt> 
<dd>Name address of 1st network interface</dd> 
<dt>nic.name/1</dt> 
<dd>Name address of 2nd network interface</dd> 
<dt>nic.name/2</dt> 
<dd>Name address of 3rd network interface</dd> 
<dt>nic.name/3</dt> 
<dd>Name address of 4th network interface</dd> 
<dt>nic.name/4</dt> 
<dd>Name address of 5th network interface</dd> 
<dt>nic.name/5</dt> 
<dd>Name address of 6th network interface</dd> 
<dt>nic.name/6</dt> 
<dd>Name address of 7th network interface</dd> 
<dt>nic.name/7</dt> 
<dd>Name address of 8th network interface</dd> 
<dt>nic.names</dt> 
<dd>List containing each network interface's name</dd> 
<dt>nic.network.name/0</dt> 
<dd>Network name of 1st network interface</dd> 
<dt>nic.network.name/1</dt> 
<dd>Network name of 2nd network interface</dd> 
<dt>nic.network.name/2</dt> 
<dd>Network name of 3rd network interface</dd> 
<dt>nic.network.name/3</dt> 
<dd>Network name of 4th network interface</dd> 
<dt>nic.network.name/4</dt> 
<dd>Network name of 5th network interface</dd> 
<dt>nic.network.name/5</dt> 
<dd>Network name of 6th network interface</dd> 
<dt>nic.network.name/6</dt> 
<dd>Network name of 7th network interface</dd> 
<dt>nic.network.name/7</dt> 
<dd>Network name of 8th network interface</dd> 
<dt>nic.network/0</dt> 
<dd>Network of 1st network interface</dd> 
<dt>nic.network/1</dt> 
<dd>Network of 2nd network interface</dd> 
<dt>nic.network/2</dt> 
<dd>Network of 3rd network interface</dd> 
<dt>nic.network/3</dt> 
<dd>Network of 4th network interface</dd> 
<dt>nic.network/4</dt> 
<dd>Network of 5th network interface</dd> 
<dt>nic.network/5</dt> 
<dd>Network of 6th network interface</dd> 
<dt>nic.network/6</dt> 
<dd>Network of 7th network interface</dd> 
<dt>nic.network/7</dt> 
<dd>Network of 8th network interface</dd> 
<dt>nic.networks</dt> 
<dd>List containing each interface's network</dd> 
<dt>nic.networks.names</dt> 
<dd>List containing each interface's network</dd> 
<dt>nic.uuid/0</dt> 
<dd>UUID address of 1st network interface</dd> 
<dt>nic.uuid/1</dt> 
<dd>UUID address of 2nd network interface</dd> 
<dt>nic.uuid/2</dt> 
<dd>UUID address of 3rd network interface</dd> 
<dt>nic.uuid/3</dt> 
<dd>UUID address of 4th network interface</dd> 
<dt>nic.uuid/4</dt> 
<dd>UUID address of 5th network interface</dd> 
<dt>nic.uuid/5</dt> 
<dd>UUID address of 6th network interface</dd> 
<dt>nic.uuid/6</dt> 
<dd>UUID address of 7th network interface</dd> 
<dt>nic.uuid/7</dt> 
<dd>UUID address of 8th network interface</dd> 
<dt>nic.uuids</dt> 
<dd>List containing each network interface's UUID</dd> 
<dt>nic.vlan/0</dt> 
<dd>VLAN of 1st network interface</dd> 
<dt>nic.vlan/1</dt> 
<dd>VLAN of 2nd network interface</dd> 
<dt>nic.vlan/2</dt> 
<dd>VLAN of 3rd network interface</dd> 
<dt>nic.vlan/3</dt> 
<dd>VLAN of 4th network interface</dd> 
<dt>nic.vlan/4</dt> 
<dd>VLAN of 5th network interface</dd> 
<dt>nic.vlan/5</dt> 
<dd>VLAN of 6th network interface</dd> 
<dt>nic.vlan/6</dt> 
<dd>VLAN of 7th network interface</dd> 
<dt>nic.vlan/7</dt> 
<dd>VLAN of 8th network interface</dd> 
<dt>nic.vlans</dt> 
<dd>List containing each network interface's VLAN</dd> 
<dt>nic_link</dt> 
<dd>Link of 1st network interface</dd> 
<dt>nic_mode</dt> 
<dd>Mode of 1st network interface</dd> 
<dt>nic_network</dt> 
<dd>Network of 1st network interface</dd> 
<dt>oper_ram</dt> 
<dd>Actual memory usage as seen by hypervisor</dd> 
<dt>oper_state</dt> 
<dd>Actual state of instance</dd> 
<dt>oper_vcpus</dt> 
<dd>Actual number of VCPUs as seen by hypervisor</dd> 
<dt>os</dt> 
<dd>Operating system</dd> 
<dt>osparams</dt> 
<dd>Operating system parameters (merged)</dd> 
<dt>pnode</dt> 
<dd>Primary node</dd> 
<dt>pnode.group</dt> 
<dd>Primary node's group</dd> 
<dt>pnode.group.uuid</dt> 
<dd>Primary node's group UUID</dd> 
<dt>sda_size</dt> 
<dd>Disk size of 1st disk</dd> 
<dt>sdb_size</dt> 
<dd>Disk size of 2nd disk</dd> 
<dt>serial_no</dt> 
<dd>Instance object serial number, incremented on each modification</dd> 
<dt>snodes</dt> 
<dd>Secondary nodes; usually this will just be one node</dd> 
<dt>snodes.group</dt> 
<dd>Node groups of secondary nodes</dd> 
<dt>snodes.group.uuid</dt> 
<dd>Node group UUIDs of secondary nodes</dd> 
<dt>status</dt> 
<dd>Instance status; &quot;running&quot; if instance is set to be running and actually is, &quot;ADMIN_down&quot; if instance is stopped and is not running, &quot;ERROR_wrongnode&quot; if instance running, but not on its designated primary node, &quot;ERROR_up&quot; if instance should be stopped, but is actually running, &quot;ERROR_down&quot; if instance should run, but doesn't, &quot;ERROR_nodedown&quot; if instance's primary node is down, &quot;ERROR_nodeoffline&quot; if instance's primary node is marked offline, &quot;ADMIN_offline&quot; if instance is offline and does not use dynamic, &quot;USER_down&quot; if the user shutdown the instance resources</dd> 
<dt>tags</dt> 
<dd>Tags</dd> 
<dt>uuid</dt> 
<dd>Instance UUID</dd> 
<dt>vcpus</dt> 
<dd>The &quot;vcpus&quot; backend parameter</dd>
</dl>
<p>If the value of the option starts with the character +, the new field(s) will be added to the default list. This allows one to quickly see the default list plus a few other fields, instead of retyping the entire list of fields.</p>
<p>There is a subtle grouping about the available output fields: all fields except for oper_state, oper_ram, oper_vcpus and status are configuration value and not run-time values. So if you don't select any of the these fields, the query will be satisfied instantly from the cluster configuration, without having to ask the remote nodes for the data. This can be helpful for big clusters when you only want some data and it makes sense to specify a reduced set of output fields.</p>
<p>If exactly one argument is given and it appears to be a query filter (see <b>ganeti</b>(7)), the query result is filtered accordingly. For ambiguous cases (e.g. a single field name as a filter) the --filter (-F) option forces the argument to be treated as a filter (e.g. gnt-instance list -F admin_state).</p>
<p>The default output field list is: name, os, pnode, admin_state, oper_state, oper_ram.</p> <h3>LIST-FIELDS</h3>
<p><b>list-fields</b> [field...]</p>
<p>Lists available fields for instances.</p> <h3>INFO</h3>
<p><b>info</b> [-s | --static] [--roman] {--all | <i>instance-name</i>}</p>
<p>Show detailed information about the given instance(s). This is different from <b>list</b> as it shows detailed data about the instance's disks (especially useful for the drbd disk template).</p>
<p>If the option -s is used, only information available in the configuration file is returned, without querying nodes, making the operation faster.</p>
<p>Use the --all to get info about all instances, rather than explicitly passing the ones you're interested in.</p>
<p>The --roman option can be used to cause envy among people who like ancient cultures, but are stuck with non-latin-friendly cluster virtualization technologies.</p> <h3>MODIFY</h3>
<p><b>modify</b></p>
<p>[{-H|--hypervisor-parameters} <i>HYPERVISOR_PARAMETERS</i>]</p>
<p>[{-B|--backend-parameters} <i>BACKEND_PARAMETERS</i>]</p>
<p>[{-m|--runtime-memory} <i>SIZE</i>]</p>
<p>[--net add[:options...] |</p>
<p> --net [<i>N</i>:]add[,options...] |</p>
<p> --net [<i>ID</i>:]remove |</p>
<p> --net <i>ID</i>:modify[,options...]]</p>
<p>[--disk add:size=*SIZE*[,options...] |</p>
<p> --disk <i>N</i>:add,size=*SIZE*[,options...] |</p>
<p> --disk <i>N</i>:add,size=*SIZE*,provider=*PROVIDER*[,options...][,param=*value*... ] |</p>
<p> --disk <i>N</i>:attach,{name=*NAME* | uuid=*UUID*}|</p>
<p> --disk <i>ID</i>:modify[,options...]</p>
<p> --disk [<i>ID</i>:]remove]</p>
<p> --disk [<i>ID</i>:]detach]</p>
<p>[{-t|\--disk-template} { plain | rbd } |</p>
<p> {-t|--disk-template} drbd -n <i>new_secondary</i>] [--no-wait-for-sync] |</p>
<p> {-t|\--disk-template} ext {-e|--ext-params} {provider=*PROVIDER*}[,param=*value*... ] |</p>
<p> {-t|\--disk-template} { file | sharedfile | gluster }</p>
<p> | [--file-storage-dir dir_path] [--file-driver {loop | blktap | blktap2}]</p>
<p>[--new-primary=*node*]</p>
<p>[--os-type=*OS* [--force-variant]]</p>
<p>[{-O|--os-parameters} <i>param</i>=*value*... ]</p>
<p>[--os-parameters-private <i>param</i>=*value*... ]</p>
<p>[--offline | --online]</p>
<p>[--submit] [--print-jobid]</p>
<p>[--ignore-ipolicy]</p>
<p>[--no-hotplug]</p>
<p>{<i>instance-name</i>}</p>
<p>Modifies the memory size, number of vcpus, ip address, MAC address and/or NIC parameters for an instance. It can also add and remove disks and NICs to/from the instance. Note that you need to give at least one of the arguments, otherwise the command complains.</p>
<p>The -H (--hypervisor-parameters), -B (--backend-parameters) and -O (--os-parameters) options specifies hypervisor, backend and OS parameter options in the form of name=value[,...]. For details which options can be specified, see the <b>add</b> command.</p>
<p>The -t (--disk-template) option will change the disk template of the instance. Currently, conversions between all the available templates are supported, except the diskless and the blockdev templates. For the blockdev disk template, only partial support is provided and acts only as a source template. Since these volumes are adopted pre-existent block devices, conversions targeting this template are not supported. Also, there is no support for conversions to or from the diskless template. The instance must be stopped before attempting the conversion. When changing from the plain to the drbd disk template, a new secondary node must be specified via the -n option. The option --no-wait-for-sync can be used when converting to the drbd template in order to make the instance available for startup before DRBD has finished resyncing. When changing to a file-based disk template, i.e., file, sharedfile and gluster, the file storage directory and the file driver can be specified via the --file-storage-dir and --file-driver options, respectively. For more details on these options please refer to the <b>add</b> command section. When changing to an ext template, the provider's name must be specified. Also, arbitrary parameters can be passed, as additional comma separated options. Those parameters along with the ExtStorage provider must be passed using either the --ext-params or -e option. It is not allowed specifying existing disk parameters such as the size, mode, name, access, adopt, vg, metavg, provider, or spindles options.</p>
<p>The -m (--runtime-memory) option will change an instance's runtime memory to the given size (in MB if a different suffix is not specified), by ballooning it up or down to the new value.</p>
<p>The --disk add:size=*SIZE*,[options..] option adds a disk to the instance, and --disk *N*:add,size=*SIZE*,[options..] will add a disk to the instance at a specific index. The available options are the same as in the <b>add</b> command (spindles, mode, name, vg, metavg and access). By default, gnt-instance waits for the disk mirror to sync. If you do not want this behavior, use the --no-wait-for-sync option. When adding an ExtStorage disk, the provider=*PROVIDER* option is also mandatory and specifies the ExtStorage provider. Also, for ExtStorage disks arbitrary parameters can be passed as additional comma separated options, same as in the <b>add</b> command. The --disk attach:name=*NAME* option attaches an existing disk to the instance at the last disk index and --disk *N*:attach,name=*NAME* will attach a disk to the instance at a specific index. The accepted disk identifiers are its name or uuid. The --disk remove option will remove the last disk of the instance. Use --disk <i>ID</i>:remove to remove a disk by its identifier. <i>ID</i> can be the index of the disk, the disks's name or the disks's UUID. The above apply also to the --disk detach option, which removes a disk from an instance but keeps it in the configuration and doesn't destroy it. The --disk *ID*:modify[,options...] will change the options of the disk. Available options are:</p>
<dl> 
<dt>mode</dt> 
<dd>The access mode. Either ro (read-only) or the default rw (read-write).</dd> 
<dt>name</dt> 
<dd>This option specifies a name for the disk, which can be used as a disk identifier. An instance can not have two disks with the same name.</dd>
</dl>
<p>The --net *N*:add[,options..] will add a new network interface to the instance. The available options are the same as in the <b>add</b> command (mac, ip, link, mode, network). The --net *ID*,remove will remove the instances' NIC with <i>ID</i> identifier, which can be the index of the NIC, the NIC's name or the NIC's UUID. The --net *ID*:modify[,options..] option will change the parameters of the instance network interface with the <i>ID</i> identifier.</p>
<p>The option -o (--os-type) will change the OS name for the instance (without reinstallation). In case an OS variant is specified that is not found, then by default the modification is refused, unless --force-variant is passed. An invalid OS will also be refused, unless the --force option is given.</p>
<p>The option --new-primary will set the new primary node of an instance assuming the disks have already been moved manually. Unless the --force option is given, it is verified that the instance is no longer running on its current primary node.</p>
<p>The --online and --offline options are used to transition an instance into and out of the offline state. An instance can be turned offline only if it was previously down. The --online option fails if the instance was not in the offline state, otherwise it changes instance's state to down. These modifications take effect immediately.</p>
<p>If --ignore-ipolicy is given any instance policy violations occurring during this operation are ignored.</p>
<p>If --no-hotplug is given any disk and NIC modifications will not be hot-plugged. The change will take place after the reboot.</p>
<p>Without the --no-hotplug parameter, Ganeti attempts to perform the operation hot if possible. Hotplug is currently supported only for disk and NIC modifications in the KVM hypervisor. If hotplug fails (for any reason) a warning is printed but execution is continued. For existing NIC modification interactive verification is needed unless --force option is passed.</p>
<p>See <b>ganeti</b>(7) for a description of --submit and other common options.</p>
<p>Most of the changes take effect at the next restart. If the instance is running, there is no effect on the instance.</p> <h3>REINSTALL</h3>
<p><b>reinstall</b> [{-o|--os-type} <i>os-type</i>] [--select-os] [-f <i>force</i>]</p>
<p>[--force-multiple]</p>
<p>[--instance | --node | --primary | --secondary | --all]</p>
<p>[{-O|--os-parameters} <i>OS_PARAMETERS</i>]</p>
<p>[--os-parameters-private} <i>OS_PARAMETERS</i>]</p>
<p>[--os-parameters-secret} <i>OS_PARAMETERS</i>]</p>
<p>[--submit] [--print-jobid]</p>
<p>{<i>instance</i>...}</p>
<p>Reinstalls the operating system on the given instance(s). The instance(s) must be stopped when running this command. If the -o (--os-type) is specified, the operating system is changed.</p>
<p>The --select-os option switches to an interactive OS reinstall. The user is prompted to select the OS template from the list of available OS templates. OS parameters can be overridden using -O (--os-parameters) (more documentation for this option under the <b>add</b> command).</p>
<p>Since this is a potentially dangerous command, the user will be required to confirm this action, unless the -f flag is passed. When multiple instances are selected (either by passing multiple arguments or by using the --node, --primary, --secondary or --all options), the user must pass the --force-multiple options to skip the interactive confirmation.</p>
<p>See <b>ganeti</b>(7) for a description of --submit and other common options.</p> <h3>RENAME</h3>
<p><b>rename</b> [--ip-check] [--name-check]</p>
<p>[--submit] [--print-jobid]</p>
<p>{<i>instance</i>} {<i>new_name</i>}</p>
<p>Renames the given instance. The instance must be stopped when running this command. The --name-check checks for the new instance name via the resolver (e.g. in DNS or /etc/hosts, depending on your setup) and that the resolved name matches the new name. In addition the --ip-check can be used to prevent duplicate IPs, by checking that the new name's IP is not already alive (i.e. reachable from the master node).</p>
<p>Note that you can rename an instance to its same name, to force re-executing the os-specific rename script for that instance, if needed.</p>
<p>See <b>ganeti</b>(7) for a description of --submit and other common options.</p> <h3>Starting/stopping/connecting to console</h3> <h3>STARTUP</h3>
<p><b>startup</b></p>
<p>[--force] [--ignore-offline]</p>
<p>[--force-multiple] [--no-remember]</p>
<p>[--instance | --node | --primary | --secondary | --all |</p>
<p>--tags | --node-tags | --pri-node-tags | --sec-node-tags]</p>
<p>[{-H|--hypervisor-parameters} key=value...]</p>
<p>[{-B|--backend-parameters} key=value...]</p>
<p>[--submit] [--print-jobid] [--paused]</p>
<p>{<i>instance</i>...}</p>
<p>Starts one or more instances, depending on the following options. The four available modes are:</p>
<dl> 
<dt>--instance</dt> 
<dd>will start the instances given as arguments (at least one argument required); this is the default selection</dd> 
<dt>--node</dt> 
<dd>will start the instances who have the given node as either primary or secondary</dd> 
<dt>--primary</dt> 
<dd>will start all instances whose primary node is in the list of nodes passed as arguments (at least one node required)</dd> 
<dt>--secondary</dt> 
<dd>will start all instances whose secondary node is in the list of nodes passed as arguments (at least one node required)</dd> 
<dt>--all</dt> 
<dd>will start all instances in the cluster (no arguments accepted)</dd> 
<dt>--tags</dt> 
<dd>will start all instances in the cluster with the tags given as arguments</dd> 
<dt>--node-tags</dt> 
<dd>will start all instances in the cluster on nodes with the tags given as arguments</dd> 
<dt>--pri-node-tags</dt> 
<dd>will start all instances in the cluster on primary nodes with the tags given as arguments</dd> 
<dt>--sec-node-tags</dt> 
<dd>will start all instances in the cluster on secondary nodes with the tags given as arguments</dd>
</dl>
<p>Note that although you can pass more than one selection option, the last one wins, so in order to guarantee the desired result, don't pass more than one such option.</p>
<p>Use --force to start even if secondary disks are failing. --ignore-offline can be used to ignore offline primary nodes and mark the instance as started even if the primary is not available.</p>
<p>The --force-multiple will skip the interactive confirmation in the case the more than one instance will be affected.</p>
<p>The --no-remember option will perform the startup but not change the state of the instance in the configuration file (if it was stopped before, Ganeti will still think it needs to be stopped). This can be used for testing, or for a one shot-start where you don't want the watcher to restart the instance if it crashes.</p>
<p>The -H (--hypervisor-parameters) and -B (--backend-parameters) options specify temporary hypervisor and backend parameters that can be used to start an instance with modified parameters. They can be useful for quick testing without having to modify an instance back and forth, e.g.:</p>
<dl> 
 
<dd> <pre># gnt-instance start -H kernel_args=&quot;single&quot; instance1
# gnt-instance start -B maxmem=2048 instance2
    </pre> </dd>
</dl>
<p>The first form will start the instance instance1 in single-user mode, and the instance instance2 with 2GB of RAM (this time only, unless that is the actual instance memory size already). Note that the values override the instance parameters (and not extend them): an instance with &quot;kernel_args=ro&quot; when started with -H kernel_args=single will result in &quot;single&quot;, not &quot;ro single&quot;.</p>
<p>The --paused option is only valid for Xen and kvm hypervisors. This pauses the instance at the start of bootup, awaiting gnt-instance console to unpause it, allowing the entire boot process to be monitored for debugging.</p>
<p>See <b>ganeti</b>(7) for a description of --submit and other common options.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre># gnt-instance start instance1.example.com
# gnt-instance start --node node1.example.com node2.example.com
# gnt-instance start --all
    </pre> </dd>
</dl> <h3>SHUTDOWN</h3>
<p><b>shutdown</b></p>
<p>[--timeout=*N*]</p>
<p>[--force] [--force-multiple] [--ignore-offline] [--no-remember]</p>
<p>[--instance | --node | --primary | --secondary | --all |</p>
<p>--tags | --node-tags | --pri-node-tags | --sec-node-tags]</p>
<p>[--submit] [--print-jobid]</p>
<p>{<i>instance</i>...}</p>
<p>Stops one or more instances. If the instance cannot be cleanly stopped during a hardcoded interval (currently 2 minutes), it will forcibly stop the instance (equivalent to switching off the power on a physical machine).</p>
<p>The --timeout is used to specify how much time (in seconds) to wait before forcing the shutdown (e.g. xl destroy in Xen, killing the kvm process for KVM, etc.). By default two minutes are given to each instance to stop.</p>
<p>The --instance, --node, --primary, --secondary, --all, --tags, --node-tags, --pri-node-tags and --sec-node-tags options are similar as for the <b>startup</b> command and they influence the actual instances being shutdown.</p>
<p>--ignore-offline can be used to ignore offline primary nodes and force the instance to be marked as stopped. This option should be used with care as it can lead to an inconsistent cluster state.</p>
<p>Use --force to be able to shutdown an instance even when it's marked as offline. This is useful if an offline instance ends up in the ERROR_up state, for example.</p>
<p>The --no-remember option will perform the shutdown but not change the state of the instance in the configuration file (if it was running before, Ganeti will still thinks it needs to be running). This can be useful for a cluster-wide shutdown, where some instances are marked as up and some as down, and you don't want to change the running state: you just need to disable the watcher, shutdown all instances with --no-remember, and when the watcher is activated again it will restore the correct runtime state for all instances.</p>
<p>See <b>ganeti</b>(7) for a description of --submit and other common options.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre># gnt-instance shutdown instance1.example.com
# gnt-instance shutdown --all
    </pre> </dd>
</dl> <h3>REBOOT</h3>
<p><b>reboot</b></p>
<p>[{-t|--type} <i>REBOOT-TYPE</i>]</p>
<p>[--ignore-secondaries]</p>
<p>[--shutdown-timeout=*N*]</p>
<p>[--force-multiple]</p>
<p>[--instance | --node | --primary | --secondary | --all |</p>
<p>--tags | --node-tags | --pri-node-tags | --sec-node-tags]</p>
<p>[--submit] [--print-jobid]</p>
<p>[<i>instance</i>...]</p>
<p>Reboots one or more instances. The type of reboot depends on the value of -t (--type). A soft reboot does a hypervisor reboot, a hard reboot does a instance stop, recreates the hypervisor config for the instance and starts the instance. A full reboot does the equivalent of <b>gnt-instance shutdown &amp;&amp;</b> <b>gnt-instance startup</b>. The default is hard reboot.</p>
<p>For the hard reboot the option --ignore-secondaries ignores errors for the secondary node while re-assembling the instance disks.</p>
<p>The --instance, --node, --primary, --secondary, --all, --tags, --node-tags, --pri-node-tags and --sec-node-tags options are similar as for the <b>startup</b> command and they influence the actual instances being rebooted.</p>
<p>The --shutdown-timeout is used to specify how much time (in seconds) to wait before forcing the shutdown (xl destroy in xen, killing the kvm process, for kvm). By default two minutes are given to each instance to stop.</p>
<p>The --force-multiple will skip the interactive confirmation in the case the more than one instance will be affected.</p>
<p>See <b>ganeti</b>(7) for a description of --submit and other common options.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre># gnt-instance reboot instance1.example.com
# gnt-instance reboot --type=full instance1.example.com
    </pre> </dd>
</dl> <h3>CONSOLE</h3>
<p><b>console</b> [--show-cmd] {<i>instance</i>}</p>
<p>Connects to the console of the given instance. If the instance is not up, an error is returned. Use the --show-cmd option to display the command instead of executing it.</p>
<p>For HVM instances, this will attempt to connect to the serial console of the instance. To connect to the virtualized &quot;physical&quot; console of a HVM instance, use a VNC client with the connection info from the <b>info</b> command.</p>
<p>For Xen/kvm instances, if the instance is paused, this attempts to unpause the instance after waiting a few seconds for the connection to the console to be made.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre># gnt-instance console instance1.example.com
    </pre> </dd>
</dl> <h3>Disk management</h3> <h3>REPLACE-DISKS</h3>
<p><b>replace-disks</b> [--submit] [--print-jobid] [--early-release]</p>
<p>[--ignore-ipolicy] {-p} [--disks <i>idx</i>] {<i>instance-name</i>}</p>
<p><b>replace-disks</b> [--submit] [--print-jobid] [--early-release]</p>
<p>[--ignore-ipolicy] {-s} [--disks <i>idx</i>] {<i>instance-name</i>}</p>
<p><b>replace-disks</b> [--submit] [--print-jobid] [--early-release]</p>
<p>[--ignore-ipolicy]</p>
<p>{{-I|--iallocator} <i>name</i> | {{-n|--new-secondary} <i>node</i> }</p>
<p>{<i>instance-name</i>}</p>
<p><b>replace-disks</b> [--submit] [--print-jobid] [--early-release]</p>
<p>[--ignore-ipolicy] {-a|--auto} {<i>instance-name</i>}</p>
<p>This command is a generalized form for replacing disks. It is currently only valid for the mirrored (DRBD) disk template.</p>
<p>The first form (when passing the -p option) will replace the disks on the primary, while the second form (when passing the -s option will replace the disks on the secondary node. For these two cases (as the node doesn't change), it is possible to only run the replace for a subset of the disks, using the option --disks which takes a list of comma-delimited disk indices (zero-based), e.g. 0,2 to replace only the first and third disks.</p>
<p>The third form (when passing either the --iallocator or the --new-secondary option) is designed to change secondary node of the instance. Specifying --iallocator makes the new secondary be selected automatically by the specified allocator plugin (use . to indicate the default allocator), otherwise the new secondary node will be the one chosen manually via the --new-secondary option.</p>
<p>Note that it is not possible to select an offline or drained node as a new secondary.</p>
<p>The fourth form (when using --auto) will automatically determine which disks of an instance are faulty and replace them within the same node. The --auto option works only when an instance has only faulty disks on either the primary or secondary node; it doesn't work when both sides have faulty disks.</p>
<p>The --early-release changes the code so that the old storage on secondary node(s) is removed early (before the resync is completed) and the internal Ganeti locks for the current (and new, if any) secondary node are also released, thus allowing more parallelism in the cluster operation. This should be used only when recovering from a disk failure on the current secondary (thus the old storage is already broken) or when the storage on the primary node is known to be fine (thus we won't need the old storage for potential recovery).</p>
<p>The --ignore-ipolicy let the command ignore instance policy violations if replace-disks changes groups and the instance would violate the new groups instance policy.</p>
<p>See <b>ganeti</b>(7) for a description of --submit and other common options.</p> <h3>ACTIVATE-DISKS</h3>
<p><b>activate-disks</b> [--submit] [--print-jobid] [--ignore-size]</p>
<p>[--wait-for-sync] {<i>instance-name</i>}</p>
<p>Activates the block devices of the given instance. If successful, the command will show the location and name of the block devices:</p>
<dl> 
 
<dd> <pre>node1.example.com:disk/0:/dev/drbd0
node1.example.com:disk/1:/dev/drbd1
    </pre> </dd>
</dl>
<p>In this example, <i>node1.example.com</i> is the name of the node on which the devices have been activated. The <i>disk/0</i> and <i>disk/1</i> are the Ganeti-names of the instance disks; how they are visible inside the instance is hypervisor-specific. <i>/dev/drbd0</i> and <i>/dev/drbd1</i> are the actual block devices as visible on the node.</p>
<p>The --ignore-size option can be used to activate disks ignoring the currently configured size in Ganeti. This can be used in cases where the configuration has gotten out of sync with the real-world (e.g. after a partially-failed grow-disk operation or due to rounding in LVM devices). This should not be used in normal cases, but only when activate-disks fails without it.</p>
<p>The --wait-for-sync option will ensure that the command returns only after the instance's disks are synchronised (mostly for DRBD); this can be useful to ensure consistency, as otherwise there are no commands that can wait until synchronisation is done. However when passing this option, the command will have additional output, making it harder to parse the disk information.</p>
<p>Note that it is safe to run this command while the instance is already running.</p>
<p>See <b>ganeti</b>(7) for a description of --submit and other common options.</p> <h3>DEACTIVATE-DISKS</h3>
<p><b>deactivate-disks</b> [-f] [--submit] [--print-jobid] {<i>instance-name</i>}</p>
<p>De-activates the block devices of the given instance. Note that if you run this command for an instance with a drbd disk template, while it is running, it will not be able to shutdown the block devices on the primary node, but it will shutdown the block devices on the secondary nodes, thus breaking the replication.</p>
<p>The -f/--force option will skip checks that the instance is down; in case the hypervisor is confused and we can't talk to it, normally Ganeti will refuse to deactivate the disks, but with this option passed it will skip this check and directly try to deactivate the disks. This can still fail due to the instance actually running or other issues.</p>
<p>See <b>ganeti</b>(7) for a description of --submit and other common options.</p> <h3>GROW-DISK</h3>
<p><b>grow-disk</b> [--no-wait-for-sync] [--submit] [--print-jobid]</p>
<p>[--absolute]</p>
<p>{<i>instance-name</i>} {<i>disk</i>} {<i>amount</i>}</p>
<p>Grows an instance's disk. This is only possible for instances having a plain, drbd, file, sharedfile, rbd or ext disk template. For the ext template to work, the ExtStorage provider should also support growing. This means having a grow script that actually grows the volume of the external shared storage.</p>
<p>Note that this command only change the block device size; it will not grow the actual filesystems, partitions, etc. that live on that disk. Usually, you will need to:</p>
<dl> 
<dt>1.</dt> 
<dd>use <b>gnt-instance grow-disk</b></dd> 
<dt>2.</dt> 
<dd>reboot the instance (later, at a convenient time)</dd> 
<dt>3.</dt> 
<dd>use a filesystem resizer, such as <b>ext2online</b>(8) or <b><a href="/docs/linux/man/8-xfs_growfs/">xfs_growfs</a></b>(8) to resize the filesystem, or use <b><a href="/docs/linux/man/8-fdisk/">fdisk</a></b>(8) to change the partition table on the disk</dd>
</dl>
<p>The <i>disk</i> argument is the index of the instance disk to grow. The <i>amount</i> argument is given as a number which can have a suffix (like the disk size in instance create); if the suffix is missing, the value will be interpreted as mebibytes.</p>
<p>By default, the <i>amount</i> value represents the desired increase in the disk size (e.g. an amount of 1G will take a disk of size 3G to 4G). If the optional --absolute parameter is passed, then the <i>amount</i> argument doesn't represent the delta, but instead the desired final disk size (e.g. an amount of 8G will take a disk of size 4G to 8G).</p>
<p>For instances with a drbd template, note that the disk grow operation might complete on one node but fail on the other; this will leave the instance with different-sized LVs on the two nodes, but this will not create problems (except for unused space).</p>
<p>If you do not want gnt-instance to wait for the new disk region to be synced, use the --no-wait-for-sync option.</p>
<p>See <b>ganeti</b>(7) for a description of --submit and other common options.</p>
<p>Example (increase the first disk for instance1 by 16GiB):</p>
<dl> 
 
<dd> <pre># gnt-instance grow-disk instance1.example.com 0 16g
    </pre> </dd>
</dl>
<p>Example for increasing the disk size to a certain size:</p>
<dl> 
 
<dd> <pre># gnt-instance grow-disk --absolute instance1.example.com 0 32g
    </pre> </dd>
</dl>
<p>Also note that disk shrinking is not supported; use <b>gnt-backup</b> <b>export</b> and then <b>gnt-backup import</b> to reduce the disk size of an instance.</p> <h3>RECREATE-DISKS</h3>
<p><b>recreate-disks</b> [--submit] [--print-jobid]</p>
<p>[{-n node1:[node2] | {-I|--iallocator <i>name</i>}}]</p>
<p>[--disk=*N*[:[size=*VAL*][,spindles=*VAL*][,mode=*ro|rw*]]]</p>
<p>{<i>instance-name</i>}</p>
<p>Recreates all or a subset of disks of the given instance.</p>
<p>Note that this functionality should only be used for missing disks; if any of the given disks already exists, the operation will fail. While this is suboptimal, recreate-disks should hopefully not be needed in normal operation and as such the impact of this is low.</p>
<p>If only a subset should be recreated, any number of disk options can be specified. It expects a disk index and an optional list of disk parameters to change. Only size, spindles, and mode can be changed while recreating disks. To recreate all disks while changing parameters on a subset only, a --disk option must be given for every disk of the instance.</p>
<p>Optionally the instance's disks can be recreated on different nodes. This can be useful if, for example, the original nodes of the instance have gone down (and are marked offline), so we can't recreate on the same nodes. To do this, pass the new node(s) via -n option, with a syntax similar to the <b>add</b> command. The number of nodes passed must equal the number of nodes that the instance currently has. Note that changing nodes is only allowed when all disks are replaced, e.g. when no --disk option is passed.</p>
<p>Another method of choosing which nodes to place the instance on is by using the specified iallocator, passing the --iallocator option. The primary and secondary nodes will be chosen by the specified iallocator plugin, or by the default allocator if . is specified.</p>
<p>See <b>ganeti</b>(7) for a description of --submit and other common options.</p> <h3>Recovery/moving</h3> <h3>FAILOVER</h3>
<p><b>failover</b> [-f] [--ignore-consistency] [--ignore-ipolicy]</p>
<p>[--shutdown-timeout=*N*]</p>
<p>[{-n|\--target-node} *node* \| {-I|--iallocator} <i>name</i>]</p>
<p>[--cleanup]</p>
<p>[--submit] [--print-jobid]</p>
<p>{<i>instance-name</i>}</p>
<p>Failover will stop the instance (if running), change its primary node, and if it was originally running it will start it again (on the new primary). This works for instances with drbd template (in which case you can only fail to the secondary node) and for externally mirrored templates (sharedfile, blockdev, rbd and ext) (in which case you can fail to any other node).</p>
<p>If the instance's disk template is of type sharedfile, blockdev, rbd or ext, then you can explicitly specify the target node (which can be any node) using the -n or --target-node option, or specify an iallocator plugin using the -I or --iallocator option. If you omit both, the default iallocator will be used to specify the target node.</p>
<p>If the instance's disk template is of type drbd, the target node is automatically selected as the drbd's secondary node. Changing the secondary node is possible with a replace-disks operation.</p>
<p>Normally the failover will check the consistency of the disks before failing over the instance. If you are trying to migrate instances off a dead node, this will fail. Use the --ignore-consistency option for this purpose. Note that this option can be dangerous as errors in shutting down the instance will be ignored, resulting in possibly having the instance running on two machines in parallel (on disconnected DRBD drives). This flag requires the source node to be marked offline first to succeed.</p>
<p>The --shutdown-timeout is used to specify how much time (in seconds) to wait before forcing the shutdown (xl destroy in xen, killing the kvm process, for kvm). By default two minutes are given to each instance to stop.</p>
<p>If --ignore-ipolicy is given any instance policy violations occurring during this operation are ignored.</p>
<p>If the --cleanup option is passed, the operation changes from performing a failover to attempting recovery from a failed previous failover. In this mode, Ganeti checks if the instance runs on the correct node (and updates its configuration if not) and ensures the instance's disks are configured correctly.</p>
<p>See <b>ganeti</b>(7) for a description of --submit and other common options.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre># gnt-instance failover instance1.example.com
    </pre> </dd>
</dl>
<p>For externally mirrored templates also -n is available:</p>
<dl> 
 
<dd> <pre># gnt-instance failover -n node3.example.com instance1.example.com
    </pre> </dd>
</dl> <h3>MIGRATE</h3>
<p><b>migrate</b> [-f] [--allow-failover] [--non-live]</p>
<p>[--migration-mode=live|non-live] [--ignore-ipolicy] [--ignore-hvversions]</p>
<p>[--no-runtime-changes] [--submit] [--print-jobid]</p>
<p>[{-n|\--target-node} *node* \| {-I|--iallocator} <i>name</i>] {<i>instance-name</i>}</p>
<p><b>migrate</b> [-f] --cleanup [--submit] [--print-jobid] {<i>instance-name</i>}</p>
<p>Migrate will move the instance to its secondary node without shutdown. As with failover, it works for instances having the drbd disk template or an externally mirrored disk template type such as sharedfile, blockdev, rbd or ext.</p>
<p>If the instance's disk template is of type sharedfile, blockdev, rbd or ext, then you can explicitly specify the target node (which can be any node) using the -n or --target-node option, or specify an iallocator plugin using the -I or --iallocator option. If you omit both, the default iallocator will be used to specify the target node. Alternatively, the default iallocator can be requested by specifying . as the name of the plugin.</p>
<p>If the instance's disk template is of type drbd, the target node is automatically selected as the drbd's secondary node. Changing the secondary node is possible with a replace-disks operation.</p>
<p>The migration command needs a perfectly healthy instance for drbd instances, as we rely on the dual-master capability of drbd8 and the disks of the instance are not allowed to be degraded.</p>
<p>The --non-live and --migration-mode=non-live options will switch (for the hypervisors that support it) between a &quot;fully live&quot; (i.e. the interruption is as minimal as possible) migration and one in which the instance is frozen, its state saved and transported to the remote node, and then resumed there. This all depends on the hypervisor support for two different methods. In any case, it is not an error to pass this parameter (it will just be ignored if the hypervisor doesn't support it). The option --migration-mode=live option will request a fully-live migration. The default, when neither option is passed, depends on the hypervisor parameters (and can be viewed with the <b>gnt-cluster info</b> command).</p>
<p>If the --cleanup option is passed, the operation changes from migration to attempting recovery from a failed previous migration. In this mode, Ganeti checks if the instance runs on the correct node (and updates its configuration if not) and ensures the instances' disks are configured correctly. In this mode, the --non-live option is ignored.</p>
<p>The option -f will skip the prompting for confirmation.</p>
<p>If --allow-failover is specified it tries to fallback to failover if it already can determine that a migration won't work (e.g. if the instance is shut down). Please note that the fallback will not happen during execution. If a migration fails during execution it still fails.</p>
<p>If --ignore-ipolicy is given any instance policy violations occurring during this operation are ignored.</p>
<p>Normally, Ganeti will verify that the hypervisor versions on source and target are compatible and error out if they are not. If --ignore-hvversions is given, Ganeti will only warn in this case.</p>
<p>The --no-runtime-changes option forbids migrate to alter an instance's runtime before migrating it (eg. ballooning an instance down because the target node doesn't have enough available memory).</p>
<p>If an instance has the backend parameter always_failover set to true, then the migration is automatically converted into a failover.</p>
<p>See <b>ganeti</b>(7) for a description of --submit and other common options.</p>
<p>Example (and expected output):</p>
<dl> 
 
<dd> <pre># gnt-instance migrate instance1
Instance instance1 will be migrated. Note that migration
might impact the instance if anything goes wrong (e.g. due to bugs in
the hypervisor). Continue?
y/[n]/?: y
Migrating instance instance1.example.com
* checking disk consistency between source and target
* switching node node2.example.com to secondary mode
* changing into standalone mode
* changing disks into dual-master mode
* wait until resync is done
* preparing node2.example.com to accept the instance
* migrating instance to node2.example.com
* switching node node1.example.com to secondary mode
* wait until resync is done
* changing into standalone mode
* changing disks into single-master mode
* wait until resync is done
* done
#
    </pre> </dd>
</dl> <h3>MOVE</h3>
<p><b>move</b> [-f] [--ignore-consistency]</p>
<p>[-n <i>node</i>] [--compress=*compression-mode*] [--shutdown-timeout=*N*]</p>
<p>[--submit] [--print-jobid] [--ignore-ipolicy]</p>
<p>{<i>instance-name</i>}</p>
<p>Move will move the instance to an arbitrary node in the cluster. This works only for instances having a plain or file disk template.</p>
<p>Note that since this operation is done via data copy, it will take a long time for big disks (similar to replace-disks for a drbd instance).</p>
<p>The --compress option is used to specify which compression mode is used during the move. Valid values are 'none' (the default) and any values specified in the 'compression_tools' cluster parameter.</p>
<p>The --shutdown-timeout is used to specify how much time (in seconds) to wait before forcing the shutdown (e.g. xl destroy in XEN, killing the kvm process for KVM, etc.). By default two minutes are given to each instance to stop.</p>
<p>The --ignore-consistency option will make Ganeti ignore any errors in trying to shutdown the instance on its node; useful if the hypervisor is broken and you want to recover the data.</p>
<p>If --ignore-ipolicy is given any instance policy violations occurring during this operation are ignored.</p>
<p>See <b>ganeti</b>(7) for a description of --submit and other common options.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre># gnt-instance move -n node3.example.com instance1.example.com
    </pre> </dd>
</dl> <h3>CHANGE-GROUP</h3>
<p><b>change-group</b> [--submit] [--print-jobid]</p>
<p>[--iallocator <i>name</i>] [--to <i>group</i>...] {<i>instance-name</i>}</p>
<p>This command moves an instance to another node group. The move is calculated by an iallocator, either given on the command line or as a cluster default. Note that the iallocator does only consider disk information of the default disk template, even if the instances' disk templates differ from that.</p>
<p>If no specific destination groups are specified using --to, all groups except the one containing the instance are considered.</p>
<p>See <b>ganeti</b>(7) for a description of --submit and other common options.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre># gnt-instance change-group -I hail --to rack2 inst1.example.com
    </pre> </dd>
</dl> <h3>Tags</h3> <h3>ADD-TAGS</h3>
<p><b>add-tags</b> [--from <i>file</i>] {<i>instance-name</i>} {<i>tag</i>...}</p>
<p>Add tags to the given instance. If any of the tags contains invalid characters, the entire operation will abort.</p>
<p>If the --from option is given, the list of tags will be extended with the contents of that file (each line becomes a tag). In this case, there is not need to pass tags on the command line (if you do, both sources will be used). A file name of - will be interpreted as stdin.</p> <h3>LIST-TAGS</h3>
<p><b>list-tags</b> {<i>instance-name</i>}</p>
<p>List the tags of the given instance.</p> <h3>REMOVE-TAGS</h3>
<p><b>remove-tags</b> [--from <i>file</i>] {<i>instance-name</i>} {<i>tag</i>...}</p>
<p>Remove tags from the given instance. If any of the tags are not existing on the node, the entire operation will abort.</p>
<p>If the --from option is given, the list of tags to be removed will be extended with the contents of that file (each line becomes a tag). In this case, there is not need to pass tags on the command line (if you do, tags from both sources will be removed). A file name of - will be interpreted as stdin.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the <a href="https://github.com/ganeti/ganeti/issues">project's issue tracker</a> or contact the developers using the Ganeti mailing list.</p> <h2>SEE ALSO</h2>
<p>Ganeti overview and specifications: <b>ganeti</b>(7) (general overview), <b>ganeti-os-interface</b>(7) (guest OS definitions), <b>ganeti-extstorage-interface</b>(7) (external storage providers).</p>
<p>Ganeti commands: <b>gnt-cluster</b>(8) (cluster-wide commands), <b>gnt-job</b>(8) (job-related commands), <b>gnt-node</b>(8) (node-related commands), <b>gnt-instance</b>(8) (instance commands), <b>gnt-os</b>(8) (guest OS commands), <b>gnt-storage</b>(8) (storage commands), <b>gnt-group</b>(8) (node group commands), <b>gnt-backup</b>(8) (instance import/export commands), <b>gnt-debug</b>(8) (debug commands).</p>
<p>Ganeti daemons: <b>ganeti-watcher</b>(8) (automatic instance restarter), <b>ganeti-cleaner</b>(8) (job queue cleaner), <b>ganeti-noded</b>(8) (node daemon), <b>ganeti-rapi</b>(8) (remote API daemon).</p>
<p>Ganeti htools: <b>htools</b>(1) (generic binary), <b>hbal</b>(1) (cluster balancer), <b>hspace</b>(1) (capacity calculation), <b>hail</b>(1) (IAllocator plugin), <b>hscan</b>(1) (data gatherer from remote clusters), <b>hinfo</b>(1) (cluster information printer), <b>mon-collector</b>(7) (data collectors interface).</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006-2015 Google Inc. All rights reserved.</p>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<p>1. Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</p>
<p>2. Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</p>
<p>THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS &quot;AS IS&quot; AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>

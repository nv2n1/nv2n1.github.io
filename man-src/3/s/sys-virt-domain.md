---
title: "Sys::Virt::Domain(3)"
name: "sys-virt-domain"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-virt-domain/"
description: "Sys::Virt::Domain – Represent & manage a libvirt guest domain"
---

<p>Sys::Virt::Domain – Represent &amp; manage a libvirt guest domain</p> <h2>DESCRIPTION</h2>
<p>The &quot;Sys::Virt::Domain&quot; module represents a guest domain managed by the virtual machine monitor.</p> <h2>METHODS</h2>
<dl> 
<dt>my $id = $dom-&gt;<b>get_id()</b></dt> 
<dd>Returns an integer with a locally unique identifier for the domain.</dd> 
<dt>my $uuid = $dom-&gt;<b>get_uuid()</b></dt> 
<dd>Returns a 16 byte long string containing the raw globally unique identifier (UUID) for the domain.</dd> 
<dt>my $uuid = $dom-&gt;<b>get_uuid_string()</b></dt> 
<dd>Returns a printable string representation of the raw UUID, in the format 'XXXXXXXX-XXXX-XXXX-XXXX-XXXXXXXXXXXX'.</dd> 
<dt>my $name = $dom-&gt;<b>get_name()</b></dt> 
<dd>Returns a string with a locally unique name of the domain</dd> 
<dt>my $hostname = $dom-&gt;get_hostname($flags=0)</dt> 
<dd>Returns a string representing the hostname of the guest. $flags can be zero or more of</dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::GET_HOSTNAME_AGENT</dt> 
<dd>Report the guest agent hostname</dd> 
<dt>Sys::Virt::Domain::GET_HOSTNAME_LEASE</dt> 
<dd>Report the DHCP lease hostname</dd>
</dl> 
<dl> 
<dt>my $str = $dom-&gt;get_metadata($type, $uri, $flags =0)</dt> 
<dd>Returns the metadata element of type $type associated with the domain. If $type is &quot;Sys::Virt::Domain::METADATA_ELEMENT&quot; then the $uri parameter specifies the XML namespace to retrieve, otherwise $uri should be &quot;undef&quot;. The optional $flags parameter defaults to zero.</dd> 
<dt>$dom-&gt;set_metadata($type, $val, $key, $uri, $flags=0)</dt> 
<dd>Sets the metadata element of type $type to hold the value $val. If $type is &quot;Sys::Virt::Domain::METADATA_ELEMENT&quot; then the $key and $uri elements specify an XML namespace to use, otherwise they should both be &quot;undef&quot;. The optional $flags parameter defaults to zero.</dd> 
<dt>$dom-&gt;<b>is_active()</b></dt> 
<dd>Returns a true value if the domain is currently running</dd> 
<dt>$dom-&gt;<b>is_persistent()</b></dt> 
<dd>Returns a true value if the domain has a persistent configuration file defined</dd> 
<dt>$dom-&gt;<b>is_updated()</b></dt> 
<dd>Returns a true value if the domain is running and has a persistent configuration file defined that is out of date compared to the current live config.</dd> 
<dt>my $xml = $dom-&gt;get_xml_description($flags=0)</dt> 
<dd>Returns an XML document containing a complete description of the domain's configuration. The optional $flags parameter controls generation of the XML document, defaulting to 0 if omitted. It can be one or more of the XML DUMP constants listed later in this document.</dd> 
<dt>my $type = $dom-&gt;<b>get_os_type()</b></dt> 
<dd>Returns a string containing the name of the OS type running within the domain.</dd> 
<dt>$dom-&gt;create($flags)</dt> 
<dd>Start a domain whose configuration was previously defined using the &quot;define_domain&quot; method in Sys::Virt. The $flags parameter accepts one of the DOMAIN CREATION constants documented later, and defaults to 0 if omitted.</dd> 
<dt>$dom-&gt;create_with_files($fds, $flags)</dt> 
<dd>Start a domain whose configuration was previously defined using the &quot;define_domain&quot; method in Sys::Virt. The $fds parameter is an array of UNIX file descriptors which will be passed to the init process of the container. This is only supported with container based virtualization.The $flags parameter accepts one of the DOMAIN CREATION constants documented later, and defaults to 0 if omitted.</dd> 
<dt>$dom-&gt;<b>undefine()</b></dt> 
<dd>Remove the configuration associated with a domain previously defined with the &quot;define_domain&quot; method in Sys::Virt. If the domain is running, you probably want to use the &quot;shutdown&quot; or &quot;destroy&quot; methods instead.</dd> 
<dt>$dom-&gt;<b>suspend()</b></dt> 
<dd>Temporarily stop execution of the domain, allowing later continuation by calling the &quot;resume&quot; method.</dd> 
<dt>$dom-&gt;<b>resume()</b></dt> 
<dd>Resume execution of a domain previously halted with the &quot;suspend&quot; method.</dd> 
<dt>$dom-&gt;<b>pm_wakeup()</b></dt> 
<dd>Wakeup the guest from power management suspend state</dd> 
<dt>$dom-&gt;pm_suspend_for_duration($target, $duration, $flags=0)</dt> 
<dd>Tells the guest OS to enter the power management suspend state identified by $target. The $target parameter should be one of the NODE SUSPEND CONSTANTS listed in &quot;Sys::Virt&quot;. The $duration specifies when the guest should automatically wakeup. The $flags parameter is optional and defaults to zero.</dd> 
<dt>$dom-&gt;save($filename, $dxml=undef, $params=undef, $flags=0)</dt> 
<dd>Take a snapshot of the domain's state and save the information to the file named in the $filename parameter. The domain can later be restored from this file with the &quot;restore_domain&quot; method on the Sys::Virt object. The optional $dxml parameter can be used to alter portions of the domain XML that will be used when performing restore. The $params parameter is a hash reference whose keys is a subset of the SAVE / RESTORE PARAMETER CONSTANTS. The $flags parameter accepts one of the SAVE / RESTORE FLAG CONSTANTS described later and defaults to zero.</dd> 
<dt>$dom-&gt;managed_save($flags=0)</dt> 
<dd>Take a snapshot of the domain's state and save the information to a managed save location. The domain will be automatically restored with this state when it is next started. The $flags parameter is unused and defaults to zero.</dd> 
<dt>$bool = $dom-&gt;has_managed_save_image($flags=0)</dt> 
<dd>Return a non-zero value if the domain has a managed save image that will be used at next start. The $flags parameter is unused and defaults to zero.</dd> 
<dt>$dom-&gt;managed_save_remove($flags=0)</dt> 
<dd>Remove the current managed save image, causing the guest to perform a full boot next time it is started. The $flags parameter is unused and defaults to zero.</dd> 
<dt>$dom-&gt;managed_save_define_xml($xml, $flags=0)</dt> 
<dd>Update the XML of the managed save image to $xml. The $flags parameter is unused and defaults to zero.</dd> 
<dt>$xml = $dom-&gt;managed_save_get_xml_description($flags=0)</dt> 
<dd>Get the XML in the managed save image. The $flags parameter accepts the following constants</dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::SAVE_IMAGE_XML_SECURE</dt> 
<dd>Include security sensitive information in the XML dump, such as passwords.</dd>
</dl> 
<dl> 
<dt>$dom-&gt;core_dump($filename[, $flags])</dt> 
<dd>Trigger a core dump of the guest virtual machine, saving its memory image to $filename so it can be analysed by tools such as &quot;crash&quot;. The optional $flags flags parameter is currently unused and if omitted will default to 0.</dd> 
<dt>$dom-&gt;core_dump_format($filename, $format, [, $flags])</dt> 
<dd>Trigger a core dump of the guest virtual machine, saving its memory image to $filename so it can be analysed by tools such as &quot;crash&quot;. The $format parameter is one of the core dump format constants. The optional $flags flags parameter is currently unused and if omitted will default to 0.</dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::CORE_DUMP_FORMAT_RAW</dt> 
<dd>The raw ELF format</dd> 
<dt>Sys::Virt::Domain::CORE_DUMP_FORMAT_KDUMP_ZLIB</dt> 
<dd>The zlib compressed ELF format</dd> 
<dt>Sys::Virt::Domain::CORE_DUMP_FORMAT_KDUMP_SNAPPY</dt> 
<dd>The snappy compressed ELF format</dd> 
<dt>Sys::Virt::Domain::CORE_DUMP_FORMAT_KDUMP_LZO</dt> 
<dd>The lzo compressed ELF format</dd> 
<dt>Sys::Virt::Domain::CORE_DUMP_FORMAT_WIN_DMP</dt> 
<dd>The Windows dump format</dd>
</dl> 
<dl> 
<dt>$dom-&gt;<b>destroy()</b></dt> 
<dd>Immediately poweroff the machine. This is equivalent to removing the power plug. The guest OS is given no time to cleanup / save state. For a clean poweroff sequence, use the &quot;shutdown&quot; method instead.</dd> 
<dt>my $info = $dom-&gt;<b>get_info()</b></dt> 
<dd>Returns a hash reference summarising the execution state of the domain. The elements of the hash are as follows:</dd>
</dl> <dl> 
<dt>maxMem</dt> 
<dd>The maximum memory allowed for this domain, in kilobytes</dd> 
<dt>memory</dt> 
<dd>The current memory allocated to the domain in kilobytes</dd> 
<dt>cpuTime</dt> 
<dd>The amount of CPU time used by the domain</dd> 
<dt>nrVirtCpu</dt> 
<dd>The current number of virtual CPUs enabled in the domain</dd> 
<dt>state</dt> 
<dd>The execution state of the machine, which will be one of the constants &amp;Sys::Virt::Domain::STATE_*.</dd>
</dl> 
<dl> 
<dt>my ($state, $reason) = $dom-&gt;<b>get_state()</b></dt> 
<dd>Returns an array whose values specify the current state of the guest, and the reason for it being in that state. The $state values are the same as for the &quot;get_info&quot; API, and the $reason values come from:</dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::STATE_CRASHED_UNKNOWN</dt> 
<dd>It is not known why the domain has crashed</dd> 
<dt>Sys::Virt::Domain::STATE_CRASHED_PANICKED</dt> 
<dd>The domain has crashed due to a kernel panic</dd> 
<dt>Sys::Virt::Domain::STATE_NOSTATE_UNKNOWN</dt> 
<dd>It is not known why the domain has no state</dd> 
<dt>Sys::Virt::Domain::STATE_PAUSED_DUMP</dt> 
<dd>The guest is paused due to a core dump operation</dd> 
<dt>Sys::Virt::Domain::STATE_PAUSED_FROM_SNAPSHOT</dt> 
<dd>The guest is paused due to a snapshot</dd> 
<dt>Sys::Virt::Domain::STATE_PAUSED_IOERROR</dt> 
<dd>The guest is paused due to an I/O error</dd> 
<dt>Sys::Virt::Domain::STATE_PAUSED_MIGRATION</dt> 
<dd>The guest is paused due to migration</dd> 
<dt>Sys::Virt::Domain::STATE_PAUSED_SAVE</dt> 
<dd>The guest is paused due to a save operation</dd> 
<dt>Sys::Virt::Domain::STATE_PAUSED_UNKNOWN</dt> 
<dd>It is not known why the domain has paused</dd> 
<dt>Sys::Virt::Domain::STATE_PAUSED_USER</dt> 
<dd>The guest is paused at admin request</dd> 
<dt>Sys::Virt::Domain::STATE_PAUSED_WATCHDOG</dt> 
<dd>The guest is paused due to the watchdog</dd> 
<dt>Sys::Virt::Domain::STATE_PAUSED_SHUTTING_DOWN</dt> 
<dd>The guest is paused while domain shutdown takes place</dd> 
<dt>Sys::Virt::Domain::STATE_PAUSED_SNAPSHOT</dt> 
<dd>The guest is paused while a snapshot takes place</dd> 
<dt>Sys::Virt::Domain::STATE_PAUSED_CRASHED</dt> 
<dd>The guest is paused due to a kernel panic</dd> 
<dt>Sys::Virt::Domain::STATE_PAUSED_STARTING_UP</dt> 
<dd>The guest is paused as it is being started up.</dd> 
<dt>Sys::Virt::Domain::STATE_PAUSED_POSTCOPY</dt> 
<dd>The guest is paused as post-copy migration is taking place</dd> 
<dt>Sys::Virt::Domain::STATE_PAUSED_POSTCOPY_FAILED</dt> 
<dd>The guest is paused as post-copy migration failed</dd> 
<dt>Sys::Virt::Domain::STATE_PAUSED_API_ERROR</dt> 
<dd>The guest is paused as a result of failed resume operation at the end of some APIs which internally suspend guests.</dd> 
<dt>Sys::Virt::Domain::STATE_RUNNING_BOOTED</dt> 
<dd>The guest is running after being booted</dd> 
<dt>Sys::Virt::Domain::STATE_RUNNING_FROM_SNAPSHOT</dt> 
<dd>The guest is running after restore from snapshot</dd> 
<dt>Sys::Virt::Domain::STATE_RUNNING_MIGRATED</dt> 
<dd>The guest is running after migration</dd> 
<dt>Sys::Virt::Domain::STATE_RUNNING_MIGRATION_CANCELED</dt> 
<dd>The guest is running after migration abort</dd> 
<dt>Sys::Virt::Domain::STATE_RUNNING_RESTORED</dt> 
<dd>The guest is running after restore from file</dd> 
<dt>Sys::Virt::Domain::STATE_RUNNING_SAVE_CANCELED</dt> 
<dd>The guest is running after save cancel</dd> 
<dt>Sys::Virt::Domain::STATE_RUNNING_UNKNOWN</dt> 
<dd>It is not known why the domain has started</dd> 
<dt>Sys::Virt::Domain::STATE_RUNNING_UNPAUSED</dt> 
<dd>The guest is running after a resume</dd> 
<dt>Sys::Virt::Domain::STATE_RUNNING_WAKEUP</dt> 
<dd>The guest is running after wakeup from power management suspend</dd> 
<dt>Sys::Virt::Domain::STATE_RUNNING_CRASHED</dt> 
<dd>The guest was restarted after crashing</dd> 
<dt>Sys::Virt::Domain::STATE_RUNNING_POSTCOPY</dt> 
<dd>The guest is running but post-copy is taking place</dd> 
<dt>Sys::Virt::Domain::STATE_RUNNING_POSTCOPY_FAILED</dt> 
<dd>The guest is running, but migration failed in post-copy</dd> 
<dt>Sys::Virt::Domain::STATE_BLOCKED_UNKNOWN</dt> 
<dd>The guest is blocked for an unknown reason</dd> 
<dt>Sys::Virt::Domain::STATE_SHUTDOWN_UNKNOWN</dt> 
<dd>It is not known why the domain has shutdown</dd> 
<dt>Sys::Virt::Domain::STATE_SHUTDOWN_USER</dt> 
<dd>The guest is shutdown due to admin request</dd> 
<dt>Sys::Virt::Domain::STATE_SHUTOFF_CRASHED</dt> 
<dd>The guest is shutoff after a crash</dd> 
<dt>Sys::Virt::Domain::STATE_SHUTOFF_DESTROYED</dt> 
<dd>The guest is shutoff after being destroyed</dd> 
<dt>Sys::Virt::Domain::STATE_SHUTOFF_FAILED</dt> 
<dd>The guest is shutoff due to a virtualization failure</dd> 
<dt>Sys::Virt::Domain::STATE_SHUTOFF_FROM_SNAPSHOT</dt> 
<dd>The guest is shutoff after a snapshot</dd> 
<dt>Sys::Virt::Domain::STATE_SHUTOFF_MIGRATED</dt> 
<dd>The guest is shutoff after migration</dd> 
<dt>Sys::Virt::Domain::STATE_SHUTOFF_SAVED</dt> 
<dd>The guest is shutoff after a save</dd> 
<dt>Sys::Virt::Domain::STATE_SHUTOFF_SHUTDOWN</dt> 
<dd>The guest is shutoff due to controlled shutdown</dd> 
<dt>Sys::Virt::Domain::STATE_SHUTOFF_UNKNOWN</dt> 
<dd>It is not known why the domain has shutoff</dd> 
<dt>Sys::Virt::Domain::STATE_SHUTOFF_DAEMON</dt> 
<dd>The daemon stopped the guest due to a failure</dd> 
<dt>Sys::Virt::Domain::STATE_PMSUSPENDED_UNKNOWN</dt> 
<dd>It is not known why the domain was suspended to RAM</dd> 
<dt>Sys::Virt::Domain::STATE_PMSUSPENDED_DISK_UNKNOWN</dt> 
<dd>It is not known why the domain was suspended to disk</dd>
</dl> 
<dl> 
<dt>my $info = $dom-&gt;get_control_info($flags=0)</dt> 
<dd>Returns a hash reference providing information about the control channel. The returned keys in the hash are</dd>
</dl> <dl> 
<dt>&quot;state&quot;</dt> 
<dd>One of the CONTROL INFO constants listed later</dd> 
<dt>&quot;details&quot;</dt> 
<dd>Currently unused, always 0.</dd> 
<dt>&quot;stateTime&quot;</dt> 
<dd>The elapsed time since the control channel entered the current state.</dd>
</dl> 
<dl> 
<dt>my $time = $dom-&gt;get_time($flags=0);</dt> 
<dd>Get the current time of the guest, in seconds and nanoseconds. The $flags parameter is currently unused and defaults to zero. The return value is an array ref with two elements, the first contains the time in seconds, the second contains the remaining nanoseconds.</dd> 
<dt>$dom-&gt;set_time($secs, $nsecs, $flags=0);</dt> 
<dd>Set the current time of the guest, in seconds and nanoseconds. The $flags parameter accepts one of</dd>
</dl> <dl> 
<dt>&quot;Sys::Virt::Domain::TIME_SYNC&quot;</dt> 
<dd>Re-sync domain time from domain's RTC.</dd>
</dl> 
<dl> 
<dt>$dom-&gt;set_user_password($username, $password, $flags=0);</dt> 
<dd>Update the password for account $username to be $password. $password is the clear-text password string unless the PASSWORD_ENCRYPTED flag is set.</dd>
</dl> <dl> 
<dt>&quot;Sys::Virt::Domain::PASSWORD_ENCRYPTED&quot;</dt> 
<dd>The $password is encrypted with the password scheme required by the guest OS.</dd>
</dl> 
<dl> 
<dt>$dom-&gt;rename($newname, $flags=0)</dt> 
<dd>Change the name of an inactive guest to be $newname. The $flags parameter is currently unused and defaults to zero.</dd> 
<dt>my @errs = $dom-&gt;get_disk_errors($flags=0)</dt> 
<dd>Returns a list of all disk errors that have occurred on the backing store for the guest's virtual disks. The returned array elements are hash references, containing two keys</dd>
</dl> <dl> 
<dt>&quot;path&quot;</dt> 
<dd>The path of the disk with an error</dd> 
<dt>&quot;error&quot;</dt> 
<dd>The error type</dd>
</dl> 
<dl> 
<dt>$dom-&gt;send_key($keycodeset, $holdtime, \@keycodes, $flags=0)</dt> 
<dd>Sends a sequence of keycodes to the guest domain. The $keycodeset should be one of the constants listed later in the KEYCODE SET section. $holdtiem is the duration, in milliseconds, to keep the key pressed before releasing it and sending the next keycode. @keycodes is an array reference containing the list of keycodes to send to the guest. The elements in the array should be keycode values from the specified keycode set. $flags is currently unused.</dd> 
<dt>my $info = $dom-&gt;get_block_info($dev, $flags=0)</dt> 
<dd>Returns a hash reference summarising the disk usage of the host backing store for a guest block device. The $dev parameter should be the path to the backing store on the host. $flags is currently unused and defaults to 0 if omitted. The returned hash contains the following elements</dd>
</dl> <dl> 
<dt>capacity</dt> 
<dd>Logical size in bytes of the block device backing image *</dd> 
<dt>allocation</dt> 
<dd>Highest allocated extent in bytes of the block device backing image</dd> 
<dt>physical</dt> 
<dd>Physical size in bytes of the container of the backing image</dd>
</dl> 
<dl> 
<dt>$dom-&gt;set_max_memory($mem)</dt> 
<dd>Set the maximum memory for the domain to the value $mem. The value of the $mem parameter is specified in kilobytes.</dd> 
<dt>$mem = $dom-&gt;<b>get_max_memory()</b></dt> 
<dd>Returns the current maximum memory allowed for this domain in kilobytes.</dd> 
<dt>$dom-&gt;set_memory($mem, $flags)</dt> 
<dd>Set the current memory for the domain to the value $mem. The value of the $mem parameter is specified in kilobytes. This must be less than, or equal to the domain's max memory limit. The $flags parameter can control whether the update affects the live guest, or inactive config, defaulting to modifying the current state.</dd> 
<dt>$dom-&gt;set_memory_stats_period($period, $flags)</dt> 
<dd>Set the period on which guests memory stats are refreshed, with $period being a value in seconds. The $flags parameter is currently unused.</dd> 
<dt>$dom-&gt;shutdown([$flags])</dt> 
<dd>Request that the guest OS perform a graceful shutdown and poweroff. This usually requires some form of cooperation from the guest operating system, such as responding to an ACPI signal, or a guest agent process. For an immediate, forceful poweroff, use the &quot;destroy&quot; method instead. The optional $flags parameter specifies the shutdown mechanism, see &quot;SHUTDOWN CONSTANTS&quot;. If not specified, driver's defaults are used.</dd> 
<dt>$dom-&gt;reboot([$flags])</dt> 
<dd>Request that the guest OS perform a graceful shutdown and optionally restart. The optional $flags parameter specifies the reboot mechanism, see &quot;REBOOT CONSTANTS&quot;. If not specified, driver's defaults are used.</dd> 
<dt>$dom-&gt;reset([$flags])</dt> 
<dd>Perform a hardware reset of the virtual machine. The guest OS is given no opportunity to shutdown gracefully. The optional $flags parameter is currently unused and if omitted defaults to zero.</dd> 
<dt>$dom-&gt;<b>get_max_vcpus()</b></dt> 
<dd>Return the maximum number of vcpus that are configured for the domain</dd> 
<dt>$dom-&gt;attach_device($xml[, $flags])</dt> 
<dd>Hotplug a new device whose configuration is given by $xml, to the running guest. The optional &lt;$flags&gt; parameter defaults to 0, but can accept one of the device hotplug flags described later.</dd> 
<dt>$dom-&gt;detach_device($xml[, $flags])</dt> 
<dd>Hotunplug an existing device whose configuration is given by $xml, from the running guest. The optional &lt;$flags&gt; parameter defaults to 0, but can accept one of the device hotplug flags described later.</dd> 
<dt>$dom-&gt;detach_device_alias($alias[, $flags])</dt> 
<dd>Hotunplug an existing device which is identified by $alias. The optional &lt;$flags&gt; parameter defaults to 0, but can accept one of the device hotplug flags described later.</dd> 
<dt>$dom-&gt;update_device($xml[, $flags])</dt> 
<dd>Update the configuration of an existing device. The new configuration is given by $xml. The optional &lt;$flags&gt; parameter defaults to 0 but can accept one of the device hotplug flags described later.</dd> 
<dt>$data = $dom-&gt;block_peek($path, $offset, $size[, $flags])</dt> 
<dd>Peek into the guest disk $path, at byte $offset capturing $size bytes of data. The returned scalar may contain embedded NULLs. The optional $flags parameter is currently unused and if omitted defaults to zero.</dd> 
<dt>$data = $dom-&gt;memory_peek($offset, $size[, $flags])</dt> 
<dd>Peek into the guest memory at byte $offset virtual address, capturing $size bytes of memory. The return scalar may contain embedded NULLs. The optional $flags parameter is currently unused and if omitted defaults to zero.</dd> 
<dt>$flag = $dom-&gt;<b>get_autostart()</b>;</dt> 
<dd>Return a true value if the guest domain is configured to automatically start upon boot. Return false, otherwise</dd> 
<dt>$dom-&gt;set_autostart($flag)</dt> 
<dd>Set the state of the autostart flag, which determines whether the guest will automatically start upon boot of the host OS</dd> 
<dt>$flag = $dom-&gt;<b>get_autostart_once()</b>;</dt> 
<dd>Provides a boolean value indicating whether the domain is configured to be automatically started the next time the host machine boots only.</dd> 
<dt>$dom-&gt;set_autostart_once($flag)</dt> 
<dd>Configure the domain to be automatically started the next time the host machine boots only.</dd> 
<dt>$dom-&gt;set_vcpus($count, [$flags])</dt> 
<dd>Set the number of virtual CPUs in the guest VM to $count. The optional $flags parameter can be used to control whether the setting changes the live config or inactive config.</dd> 
<dt>$dom-&gt;set_vcpu($cpumap, $state, [$flags=0])</dt> 
<dd>Set the state of the CPUs in $cpumap to $state. The $flags parameter accepts one or more the SETVCPU OPTIONS constants documented later, and defaults to 0 if omitted.</dd> 
<dt>$count = $dom-&gt;get_vcpus([$flags])</dt> 
<dd>Get the number of virtual CPUs in the guest VM. The optional $flags parameter can be used to control whether to query the setting of the live config or inactive config.</dd> 
<dt>$dom-&gt;set_guest_vcpus($cpumap, $state, [$flags=0])</dt> 
<dd>Set the online status of the guest OS CPUs. The $cpumap parameter describes the set of CPUs to modify (e.g. &quot;0-3,^1&quot;). $state is either <b>1</b> to set the CPUs online, or <b>0</b> to set them offline. The $flags parameter is currently unused and defaults to 0.</dd> 
<dt>$info $dom-&gt;get_guest_vcpus([$flags=0])</dt> 
<dd>Query information about the guest OS CPUs. The returned data is a hash reference with the following keys.</dd>
</dl> <dl> 
<dt><b>vcpus</b></dt> 
<dd>String containing bitmap representing CPU ids reported currently known to the guest.</dd> 
<dt><b>online</b></dt> 
<dd>String containing bitmap representing CPU ids that are currently online in the guest.</dd> 
<dt><b>offlinable</b></dt> 
<dd>String containing bitmap representing CPU ids that can be offlined in the guest.</dd>
</dl> <p>The $flags parameter is currently unused and defaults to 0.</p> <dl> 
<dt>$type = $dom-&gt;<b>get_scheduler_type()</b></dt> 
<dd>Return the scheduler type for the guest domain</dd> 
<dt>$stats = $dom-&gt;block_stats($path)</dt> 
<dd>Fetch the current I/O statistics for the block device given by $path. The returned hash reference contains keys for</dd>
</dl> <dl> 
<dt>&quot;rd_req&quot;</dt> 
<dd>Number of read requests</dd> 
<dt>&quot;rd_bytes&quot;</dt> 
<dd>Number of bytes read</dd> 
<dt>&quot;wr_req&quot;</dt> 
<dd>Number of write requests</dd> 
<dt>&quot;wr_bytes&quot;</dt> 
<dd>Number of bytes written</dd> 
<dt>&quot;errs&quot;</dt> 
<dd>Some kind of error count</dd>
</dl> 
<dl> 
<dt>my $params = $dom-&gt;get_scheduler_parameters($flags=0)</dt> 
<dd>Return the set of scheduler tunable parameters for the guest, as a hash reference. The precise set of keys in the hash are specific to the hypervisor.</dd> 
<dt>$dom-&gt;set_scheduler_parameters($params, $flags=0)</dt> 
<dd>Update the set of scheduler tunable parameters. The value names for tunables vary, and can be discovered using the &quot;get_scheduler_params&quot; call</dd> 
<dt>my $params = $dom-&gt;get_memory_parameters($flags=0)</dt> 
<dd>Return a hash reference containing the set of memory tunable parameters for the guest. The keys in the hash are one of the constants MEMORY PARAMETERS described later. The $flags parameter accepts one or more the CONFIG OPTION constants documented later, and defaults to 0 if omitted.</dd> 
<dt>$dom-&gt;set_memory_parameters($params, $flags=0)</dt> 
<dd>Update the memory tunable parameters for the guest. The $params should be a hash reference whose keys are one of the MEMORY PARAMETERS constants. The $flags parameter accepts one or more the CONFIG OPTION constants documented later, and defaults to 0 if omitted.</dd> 
<dt>my $params = $dom-&gt;get_blkio_parameters($flags=0)</dt> 
<dd>Return a hash reference containing the set of blkio tunable parameters for the guest. The keys in the hash are one of the constants BLKIO PARAMETERS described later. The $flags parameter accepts one or more the CONFIG OPTION constants documented later, and defaults to 0 if omitted.</dd> 
<dt>$dom-&gt;set_blkio_parameters($params, $flags=0)</dt> 
<dd>Update the blkio tunable parameters for the guest. The $params should be a hash reference whose keys are one of the BLKIO PARAMETERS constants. The $flags parameter accepts one or more the CONFIG OPTION constants documented later, and defaults to 0 if omitted.</dd> 
<dt>$stats = $dom-&gt;get_block_iotune($disk, $flags=0)</dt> 
<dd>Return a hash reference containing the set of blkio tunable parameters for the guest disk $disk. The keys in the hash are one of the constants BLOCK IOTUNE PARAMETERS described later.</dd> 
<dt>$dom-&gt;set_block_iotune($disk, $params, $flags=0);</dt> 
<dd>Update the blkio tunable parameters for the guest disk $disk. The $params should be a hash reference whose keys are one of the BLOCK IOTUNE PARAMETERS constants.</dd> 
<dt>my $params = $dom-&gt;get_interface_parameters($intf, $flags=0)</dt> 
<dd>Return a hash reference containing the set of interface tunable parameters for the guest. The keys in the hash are one of the constants INTERFACE PARAMETERS described later.</dd> 
<dt>$dom-&gt;set_interface_parameters($intf, $params, $flags=0)</dt> 
<dd>Update the interface tunable parameters for the guest. The $params should be a hash reference whose keys are one of the INTERFACE PARAMETERS constants.</dd> 
<dt>my $params = $dom-&gt;get_numa_parameters($flags=0)</dt> 
<dd>Return a hash reference containing the set of numa tunable parameters for the guest. The keys in the hash are one of the constants NUMA PARAMETERS described later. The $flags parameter accepts one or more the CONFIG OPTION constants documented later, and defaults to 0 if omitted.</dd> 
<dt>$dom-&gt;set_numa_parameters($params, $flags=0)</dt> 
<dd>Update the numa tunable parameters for the guest. The $params should be a hash reference whose keys are one of the NUMA PARAMETERS constants. The $flags parameter accepts one or more the CONFIG OPTION constants documented later, and defaults to 0 if omitted.</dd> 
<dt>my $params = $dom-&gt;get_perf_events($flags=0)</dt> 
<dd>Return a hash reference containing the set of performance events that are available for the guest. The keys in the hash are one of the constants PERF EVENTS described later. The $flags parameter accepts one or more the CONFIG OPTION constants documented later, and defaults to 0 if omitted.</dd> 
<dt>$dom-&gt;set_perf_events($params, $flags=0)</dt> 
<dd>Update the enabled state for performance events for the guest. The $params should be a hash reference whose keys are one of the PERF EVENTS constants. The $flags parameter accepts one or more the CONFIG OPTION constants documented later, and defaults to 0 if omitted.</dd> 
<dt>$dom-&gt;block_resize($disk, $newsize, $flags=0)</dt> 
<dd>Resize the disk $disk to have new size $newsize KB. If the disk is backed by a special image format, the actual resize is done by the hypervisor. If the disk is backed by a raw file, or block device, the resize must be done prior to invoking this API call, and it merely updates the hypervisor's view of the disk size. The following flags may be used</dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::BLOCK_RESIZE_BYTES</dt> 
<dd>Treat $newsize as if it were in bytes, rather than KB.</dd> 
<dt>Sys::Virt::Domain::BLOCK_RESIZE_CAPACITY</dt> 
<dd>Resize to full the capacity of the source</dd> 
<dt>Sys::Virt::Domain::BLOCK_RESIZE_EXTEND</dt> 
<dd>Disallow shrinking of the disk in size.</dd>
</dl> 
<dl> 
<dt>$dom-&gt;interface_stats($path)</dt> 
<dd>Fetch the current I/O statistics for the block device given by $path. The returned hash contains keys for</dd>
</dl> <dl> 
<dt>&quot;rx_bytes&quot;</dt> 
<dd>Total bytes received</dd> 
<dt>&quot;rx_packets&quot;</dt> 
<dd>Total packets received</dd> 
<dt>&quot;rx_errs&quot;</dt> 
<dd>Total packets received with errors</dd> 
<dt>&quot;rx_drop&quot;</dt> 
<dd>Total packets drop at reception</dd> 
<dt>&quot;tx_bytes&quot;</dt> 
<dd>Total bytes transmitted</dd> 
<dt>&quot;tx_packets&quot;</dt> 
<dd>Total packets transmitted</dd> 
<dt>&quot;tx_errs&quot;</dt> 
<dd>Total packets transmitted with errors</dd> 
<dt>&quot;tx_drop&quot;</dt> 
<dd>Total packets dropped at transmission.</dd>
</dl> 
<dl> 
<dt>$dom-&gt;memory_stats($flags=0)</dt> 
<dd>Fetch the current memory statistics for the guest domain. The $flags parameter is currently unused and can be omitted. The returned hash contains keys for</dd>
</dl> <dl> 
<dt>&quot;swap_in&quot;</dt> 
<dd>Data read from swap space</dd> 
<dt>&quot;swap_out&quot;</dt> 
<dd>Data written to swap space</dd> 
<dt>&quot;major_fault&quot;</dt> 
<dd>Page fault involving disk I/O</dd> 
<dt>&quot;minor_fault&quot;</dt> 
<dd>Page fault not involving disk I/O</dd> 
<dt>&quot;unused&quot;</dt> 
<dd>Memory not used by the system</dd> 
<dt>&quot;available&quot;</dt> 
<dd>Total memory seen by guest</dd> 
<dt>&quot;rss&quot;</dt> 
<dd>Resident set size. Size of memory resident in host RAM.</dd>
</dl> 
<dl> 
<dt>$info = $dom-&gt;<b>get_security_label()</b></dt> 
<dd>Fetch information about the security label assigned to the guest domain. The returned hash reference has two keys, &quot;model&quot; gives the name of the security model in effect (e.g. &quot;selinux&quot;), while &quot;label&quot; provides the name of the security label applied to the domain. This method only returns information about the first security label. To retrieve all labels, use &quot;get_security_label_list&quot;.</dd> 
<dt>@info = $dom-&gt;<b>get_security_label_list()</b></dt> 
<dd>Fetches information about all security labels assigned to the guest domain. The elements in the returned array are all hash references, whose keys are as described for &quot;get_security_label&quot;.</dd> 
<dt>$ddom = $dom-&gt;migrate(destcon, \%params, flags=0)</dt> 
<dd>Migrate a domain to an alternative host. The &quot;destcon&quot; parameter should be a &quot;Sys::Virt&quot; connection to the remote target host. The &quot;flags&quot; parameter takes one or more of the &quot;Sys::Virt::Domain::MIGRATE_XXX&quot; constants described later in this document. The %params parameter is a hash reference used to set various parameters for the migration operation, with the following valid keys.</dd>
</dl> <dl> 
<dt>&quot;Sys::Virt::Domain::MIGRATE_PARAM_URI&quot;</dt> 
<dd>The URI to use for initializing the domain migration. It takes a hypervisor specific format. The uri_transports element of the hypervisor capabilities XML includes details of the supported URI schemes. When omitted libvirt will auto-generate suitable default URI. It is typically only necessary to specify this URI if the destination host has multiple interfaces and a specific interface is required to transmit migration data.</dd> 
<dt>&quot;Sys::Virt::Domain::MIGRATE_PARAM_DEST_NAME&quot;</dt> 
<dd>The name to be used for the domain on the destination host. Omitting this parameter keeps the domain name the same. This field is only allowed to be used with hypervisors that support domain renaming during migration.</dd> 
<dt>&quot;Sys::Virt::Domain::MIGRATE_PARAM_DEST_XML&quot;</dt> 
<dd>The new configuration to be used for the domain on the destination host. The configuration must include an identical set of virtual devices, to ensure a stable guest ABI across migration. Only parameters related to host side configuration can be changed in the XML. Hypervisors which support this field will forbid migration if the provided XML would cause a change in the guest ABI. This field cannot be used to rename the domain during migration (use VIR_MIGRATE_PARAM_DEST_NAME field for that purpose). Domain name in the destination XML must match the original domain name. <p>Omitting this parameter keeps the original domain configuration. Using this field with hypervisors that do not support changing domain configuration during migration will result in a failure.</p> </dd> 
<dt>&quot;Sys::Virt::Domain::MIGRATE_PARAM_GRAPHICS_URI&quot;</dt> 
<dd>URI to use for migrating client's connection to domain's graphical console as VIR_TYPED_PARAM_STRING. If specified, the client will be asked to automatically reconnect using these parameters instead of the automatically computed ones. This can be useful if, e.g., the client does not have a direct access to the network virtualization hosts are connected to and needs to connect through a proxy. The URI is formed as follows:  <pre>      protocol://hostname[:port]/[?parameters]
    </pre> <p>where protocol is either &quot;spice&quot; or &quot;vnc&quot; and parameters is a list of protocol specific parameters separated by '&amp;'. Currently recognized parameters are &quot;tlsPort&quot; and &quot;tlsSubject&quot;. For example,</p>  <pre>      spice://target.host.com:1234/?tlsPort=4567
    </pre> </dd> 
<dt>&quot;Sys::Virt::Domain::MIGRATE_PARAM_BANDWIDTH&quot;</dt> 
<dd>The maximum bandwidth (in MiB/s) that will be used for migration. If set to 0 or omitted, libvirt will choose a suitable default. Some hypervisors do not support this feature and will return an error if this field is used and is not 0.</dd> 
<dt>&quot;Sys::Virt::Domain::MIGRATE_PARAM_BANDWIDTH_POSTCOPY&quot;</dt> 
<dd>The maximum bandwidth (in MiB/s) that will be used for migration during post-copy phase. If set to 0 or omitted, libvirt will choose a suitable default. Some hypervisors do not support this feature and return an error if this field is used and is not 0.</dd> 
<dt>&quot;Sys::Virt::Domain::MIGRATE_PARAM_LISTEN_ADDRESS&quot;</dt> 
<dd>The address on which to listen for incoming migration connections. If omitted, libvirt will listen on the wildcard address (0.0.0.0 or ::). This default may be a security risk if guests, or other untrusted users have the ability to connect to the virtualization host, thus use of an explicit restricted listen address is recommended.</dd> 
<dt>&quot;Sys::Virt::Domain::MIGRATE_PARAM_DISK_PORT&quot;</dt> 
<dd>Port that destination server should use for incoming disks migration. Type is VIR_TYPED_PARAM_INT. If set to 0 or omitted, libvirt will choose a suitable default. At the moment this is only supported by the QEMU driver.</dd> 
<dt>&quot;Sys::Virt::Domain::MIGRATE_PARAM_MIGRATE_DISKS&quot;</dt> 
<dd>The list of disks to migrate when doing block storage migration. In contrast to other parameters whose values are plain strings, the parameter value should be an array reference, whose elements are in turn strings representing the disk target names.</dd> 
<dt>&quot;Sys::Virt::Domain::MIGRATE_PARAM_COMPRESSION&quot;</dt> 
<dd>The type of compression method use use, either &quot;xbzrle&quot; or &quot;mt&quot;.</dd> 
<dt>&quot;Sys::Virt::Domain::MIGRATE_PARAM_COMPRESSION_MT_THREADS&quot;</dt> 
<dd>The number of compression threads to use</dd> 
<dt>&quot;Sys::Virt::Domain::MIGRATE_PARAM_COMPRESSION_MT_DTHREADS&quot;</dt> 
<dd>The number of decompression threads</dd> 
<dt>&quot;Sys::Virt::Domain::MIGRATE_PARAM_COMPRESSION_MT_LEVEL&quot;</dt> 
<dd>The compression level from 0 (no compression) to 9 (maximum compression)</dd> 
<dt>&quot;Sys::Virt::Domain::MIGRATE_PARAM_COMPRESSION_XBZRLE_CACHE&quot;</dt> 
<dd>The size of the cache for xbzrle compression</dd> 
<dt>&quot;Sys::Virt::Domain::MIGRATE_PARAM_PERSIST_XML&quot;</dt> 
<dd>The alternative persistent XML config to copy</dd> 
<dt>&quot;Sys::Virt::Domain::MIGRATE_PARAM_AUTO_CONVERGE_INITIAL&quot;</dt> 
<dd>The initial percentage to throttle guest vCPUs</dd> 
<dt>&quot;Sys::Virt::Domain::MIGRATE_PARAM_AUTO_CONVERGE_INCREMENT&quot;</dt> 
<dd>The additional percentage step size to throttle guest vCPUs if progress is not made</dd> 
<dt>&quot;Sys::Virt::Domain::MIGRATE_PARAM_PARALLEL_CONNECTIONS&quot;</dt> 
<dd>The number of connections used during parallel migration.</dd> 
<dt>&quot;Sys::Virt::Domain::MIGRATE_PARAM_TLS_DESTINATION&quot;</dt> 
<dd>Override the destination host name used for TLS verification. Normally the TLS certificate from the destination host must match the host's name for TLS verification to succeed. When the certificate does not match the destination hostname and the expected certificate's hostname is known, this parameter can be used to pass this expected hostname when starting the migration.</dd> 
<dt>&quot;Sys::Virt::Domain::MIGRATE_PARAM_DISKS_URI&quot;</dt> 
<dd>The URI to use for initializing the domain migration for storage. It takes a hypervisor specific format. The uri_transports element of the hypervisor capabilities XML includes details of the supported URI schemes. When omitted libvirt will auto-generate suitable default URI. It is typically only necessary to specify this URI if the destination host has multiple interfaces and a specific interface is required to transmit storage data.</dd> 
<dt>&quot;Sys::Virt::Domain::MIGRATE_PARAM_ZLIB_LEVEL&quot;</dt> 
<dd>The level of compression for zlib. Accepted values are in range 0-9. 0 is no compression, 1 is maximum speed and 9 is maximum compression.</dd> 
<dt>&quot;Sys::Virt::Domain::MIGRATE_PARAM_ZSTD_LEVEL&quot;</dt> 
<dd>The level of compression for zstd. Accepted values are in range 0-20. 0 is no compression, 1 is maximum speed and 20 is maximum compression.</dd> 
<dt>&quot;Sys::Virt::Domain::MIGRATE_PARAM_DISKS_DETECT_ZEROES&quot;</dt> 
<dd>Enable zero detection on list of disks to avoid transferring zero blocks. Users must ensure that any pre-created storage source on the destination will be cleared and thus read all-zeroes before using this feature, otherwise the destination image may become corrupted. In contrast to other parameters whose values are plain strings, the parameter value should be an array reference, whose elements are in turn strings representing the disk target names.</dd> 
<dt>&quot;Sys::Virt::Domain::MIGRATE_PARAM_BANDWIDTH_AVAIL_SWITCHOVER&quot;</dt> 
<dd>The maximum bandwidth (in MiB/s) that will be used for migration during the switchover phase. If set to 0 or omitted, QEMU will estimate a suitable default.</dd> 
<dt>&quot;Sys::Virt::Domain::MIGRATE_PARAM_MIGRATE_DISKS_TARGET_ZERO&quot;</dt> 
<dd>List of target disks that can be assumed to be initialized to all zeros.</dd>
</dl> 
<dl> 
<dt>$ddom = $dom-&gt;migrate(destcon, flags=0, dname=undef, uri=undef, bandwidth=0)</dt> 
<dd>Migrate a domain to an alternative host. Use of positional parameters with &quot;migrate&quot; is deprecated in favour of passing a hash reference as described above.</dd> 
<dt>$ddom = $dom-&gt;migrate2(destcon, dxml, flags, dname, uri, bandwidth)</dt> 
<dd>Migrate a domain to an alternative host. This method is deprecated in favour of passing a hash ref to &quot;migrate&quot;.</dd> 
<dt>$ddom = $dom-&gt;migrate_to_uri(desturi, \%params, flags=0)</dt> 
<dd>Migrate a domain to an alternative host. The &quot;desturi&quot; parameter should be a valid libvirt connection URI for the remote target host. The &quot;flags&quot; parameter takes one or more of the &quot;Sys::Virt::Domain::MIGRATE_XXX&quot; constants described later in this document. The %params parameter is a hash reference used to set various parameters for the migration operation, with the same keys described for the &quot;migrate&quot; API.</dd> 
<dt>$dom-&gt;migrate_to_uri(desturi, flags, dname, bandwidth)</dt> 
<dd>Migrate a domain to an alternative host. Use of positional parameters with &quot;migrate_to_uri&quot; is deprecated in favour of passing a hash reference as described above.</dd> 
<dt>$dom-&gt;migrate_to_uri2(dconnuri, miguri, dxml, flags, dname, bandwidth)</dt> 
<dd>Migrate a domain to an alternative host. This method is deprecated in favour of passing a hash ref to &quot;migrate_to_uri&quot;.</dd> 
<dt>$dom-&gt;migrate_set_max_downtime($downtime, $flags=0)</dt> 
<dd>Set the maximum allowed downtime during migration of the guest. A longer downtime makes it more likely that migration will complete, at the cost of longer time blackout for the guest OS at the switch over point. The &quot;downtime&quot; parameter is measured in milliseconds. The $flags parameter is currently unused and defaults to zero.</dd> 
<dt>$downtime = $dom-&gt;migrate_get_max_downtime($flags=0)</dt> 
<dd>Get the current value of the maximum downtime allowed during a migration of a guest. The returned &lt;downtime&gt; value is measured in milliseconds. The $flags parameter is currently unused and defaults to zero.</dd> 
<dt>$dom-&gt;migrate_set_max_speed($bandwidth, $flags=0)</dt> 
<dd>Set the maximum allowed bandwidth during migration of the guest. The &quot;bandwidth&quot; parameter is measured in MB/second. The $flags parameter takes zero or more of the constants:</dd>
</dl> <dl> 
<dt>$Sys::Virt::Domain::MIGRATE_MAX_SPEED_POSTCOPY</dt> 
<dd>Set the post-copy speed instead of the pre-copy speed.</dd>
</dl> 
<dl> 
<dt>$bandwidth = $dom-&gt;migrate_get_max_speed($flags=0)</dt> 
<dd>Get the maximum allowed bandwidth during migration of the guest. The returned &lt;bandwidth&gt; value is measured in MB/second. The $flags parameter is accepts the same constants as &quot;migrate_set_max_speed&quot;.</dd> 
<dt>$dom-&gt;migrate_set_compression_cache($cacheSize, $flags=0)</dt> 
<dd>Set the maximum allowed compression cache size during migration of the guest. The &quot;cacheSize&quot; parameter is measured in bytes. The $flags parameter is currently unused and defaults to zero.</dd> 
<dt>$cacheSize = $dom-&gt;migrate_get_compression_cache($flags=0)</dt> 
<dd>Get the maximum allowed compression cache size during migration of the guest. The returned &lt;bandwidth&gt; value is measured in bytes. The $flags parameter is currently unused and defaults to zero.</dd> 
<dt>$dom-&gt;migrate_start_post_copy($flags=0)</dt> 
<dd>Switch the domain from pre-copy to post-copy mode. This requires that the original migrate command had the &quot;Sys::Virt::Domain::MIGRATE_POST_COPY&quot; flag specified.</dd> 
<dt>$dom-&gt;inject_nmi($flags)</dt> 
<dd>Trigger an NMI in the guest virtual machine. The $flags parameter is currently unused and defaults to 0.</dd> 
<dt>$dom-&gt;open_console($st, $devname, $flags)</dt> 
<dd>Open the text console for a serial, parallel or paravirt console device identified by $devname, connecting it to the stream $st. If $devname is undefined, the default console will be opened. $st must be a &quot;Sys::Virt::Stream&quot; object used for bi-directional communication with the console. $flags is currently unused, defaulting to 0.</dd> 
<dt>$dom-&gt;open_channel($st, $devname, $flags)</dt> 
<dd>Open the text console for a data channel device identified by $devname, connecting it to the stream $st. $st must be a &quot;Sys::Virt::Stream&quot; object used for bi-directional communication with the channel. $flags is currently unused, defaulting to 0.</dd> 
<dt>$dom-&gt;open_graphics($idx, $fd, $flags)</dt> 
<dd>Open the graphics console for a guest, identified by $idx, counting from 0. The $fd should be a file descriptor for an anonymous socket pair. The $flags argument should be one of the constants listed at the end of this document, and defaults to 0.</dd> 
<dt>$fd = $dom-&gt;open_graphics_fd($idx, $flags)</dt> 
<dd>Open the graphics console for a guest, identified by $idx, counting from 0. The $flags argument should be one of the constants listed at the end of this document, and defaults to 0. The return value will be a file descriptor connected to the console which must be closed when no longer needed. This method is preferred over &quot;open_graphics&quot; since it will work correctly under sVirt mandatory access control policies.</dd> 
<dt>my $mimetype = $dom-&gt;screenshot($st, $screen, $flags)</dt> 
<dd>Capture a screenshot of the virtual machine's monitor. The $screen parameter controls which monitor is captured when using a multi-head or multi-card configuration. $st must be a &quot;Sys::Virt::Stream&quot; object from which the data can be read. $flags is currently unused and defaults to 0. The mimetype of the screenshot is returned</dd> 
<dt>@vcpuinfo = $dom-&gt;get_vcpu_info($flags=0)</dt> 
<dd>Obtain information about the state of all virtual CPUs in a running guest domain. The returned list will have one element for each vCPU, where each elements contains a hash reference. The keys in the hash are, &quot;number&quot; the vCPU number, &quot;cpu&quot; the physical CPU on which the vCPU is currently scheduled, &quot;cpuTime&quot; the cumulative execution time of the vCPU, &quot;state&quot; the running state and &quot;affinity&quot; giving the allowed scheduler placement. The value for &quot;affinity&quot; is a string representing a bitmask against physical CPUs, 8 cpus per character. To extract the bits use the &quot;unpack&quot; function with the &quot;b*&quot; template. NB The &quot;state&quot;, &quot;cpuTime&quot;, &quot;cpu&quot; values are only available if using $flags value of 0, and the domain is currently running; otherwise they will all be set to zero.</dd> 
<dt>$dom-&gt;pin_vcpu($vcpu, $mask)</dt> 
<dd>Pin the virtual CPU given by index $vcpu to physical CPUs given by $mask. The $mask is a string representing a bitmask against physical CPUs, 8 cpus per character.</dd> 
<dt>$mask = $dom-&gt;<b>get_emulator_pin_info()</b></dt> 
<dd>Obtain information about the CPU affinity of the emulator process. The returned $mask is a bitstring against physical CPUs, 8 cpus per character. To extract the bits use the &quot;unpack&quot; function with the &quot;b*&quot; template.</dd> 
<dt>$dom-&gt;pin_emulator($newmask, $flags=0)</dt> 
<dd>Pin the emulator threads to the physical CPUs identified by the affinity in $newmask. The $newmask is a bitstring against the physical CPUa, 8 cpus per character. To create a suitable bitstring, use the &quot;vec&quot; function with a value of 1 for the &quot;BITS&quot; parameter.</dd> 
<dt>@iothreadinfo = $dom-&gt;get_iothread_info($flags=0)</dt> 
<dd>Obtain information about the state of all IOThreads in a running guest domain. The returned list will have one element for each IOThread, where each elements contains a hash reference. The keys in the hash are, &quot;number&quot; the IOThread number and &quot;affinity&quot; giving the allowed scheduler placement. The value for &quot;affinity&quot; is a string representing a bitmask against physical CPUs, 8 cpus per character. To extract the bits use the &quot;unpack&quot; function with the &quot;b*&quot; template.</dd> 
<dt>$dom-&gt;pin_iothread($iothread, $mask)</dt> 
<dd>Pin the IOThread given by index $iothread to physical CPUs given by $mask. The $mask is a string representing a bitmask against physical CPUs, 8 cpus per character.</dd> 
<dt>$dom-&gt;add_iothread($iothread, $flags=0)</dt> 
<dd>Add a new IOThread by the $iothread value to the guest domain. The $flags parameter accepts one or more the CONFIG OPTION constants documented later, and defaults to 0 if omitted.</dd> 
<dt>$dom-&gt;del_iothread($iothread, $flags=0)</dt> 
<dd>Delete an existing IOThread by the $iothread value from the guest domain. The $flags parameter accepts one or more the CONFIG OPTION constants documented later, and defaults to 0 if omitted.</dd> 
<dt>$dom-&gt;set_iothread($iothread, $params, $flags=0)</dt> 
<dd>Set parameters for the IOThread by the $iothread value on the guest domain. The $params parameter is a hash reference whose keys are the &quot;IOTHREAD STATS&quot; constants documented later. The $flags parameter accepts one or more the CONFIG OPTION constants documented later, and defaults to 0 if omitted.</dd> 
<dt>my @stats = $dom-&gt;get_cpu_stats($startCpu, $numCpus, $flags=0)</dt> 
<dd>Requests the guests host physical CPU usage statistics, starting from host CPU &lt;$startCpu&gt; counting up to $numCpus. If $startCpu is -1 and $numCpus is 1, then the utilization across all CPUs is returned. Returns an array of hash references, each element containing stats for one CPU.</dd> 
<dt>my $info = $dom-&gt;<b>get_job_info()</b></dt> 
<dd>Returns a hash reference summarising the execution state of the background job. The elements of the hash are as follows:</dd>
</dl> <dl> 
<dt>type</dt> 
<dd>The type of job, one of the JOB TYPE constants listed later in this document.</dd> 
<dt>timeElapsed</dt> 
<dd>The elapsed time in milliseconds</dd> 
<dt>timeRemaining</dt> 
<dd>The expected remaining time in milliseconds. Only set if the &quot;type&quot; is JOB_UNBOUNDED.</dd> 
<dt>dataTotal</dt> 
<dd>The total amount of data expected to be processed by the job, in bytes.</dd> 
<dt>dataProcessed</dt> 
<dd>The current amount of data processed by the job, in bytes.</dd> 
<dt>dataRemaining</dt> 
<dd>The expected amount of data remaining to be processed by the job, in bytes.</dd> 
<dt>memTotal</dt> 
<dd>The total amount of memory expected to be processed by the job, in bytes.</dd> 
<dt>memProcessed</dt> 
<dd>The current amount of memory processed by the job, in bytes.</dd> 
<dt>memRemaining</dt> 
<dd>The expected amount of memory remaining to be processed by the job, in bytes.</dd> 
<dt>fileTotal</dt> 
<dd>The total amount of file expected to be processed by the job, in bytes.</dd> 
<dt>fileProcessed</dt> 
<dd>The current amount of file processed by the job, in bytes.</dd> 
<dt>fileRemaining</dt> 
<dd>The expected amount of file remaining to be processed by the job, in bytes.</dd>
</dl> 
<dl> 
<dt>my ($type, $stats) = $dom-&gt;get_job_stats($flags=0)</dt> 
<dd>Returns an array summarising the execution state of the background job. The $type value is one of the JOB TYPE constants listed later in this document. The $stats value is a hash reference, whose elements are one of the following constants.</dd>
</dl> <dl> 
<dt>type</dt> 
<dd>The type of job, one of the JOB TYPE constants listed later in this document. <p>The $flags parameter defaults to zero and can take one of the following constants.</p> </dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::JOB_STATS_COMPLETED</dt> 
<dd>Return the stats of the most recently completed job.</dd> 
<dt>Sys::Virt::Domain::JOB_STATS_KEEP_COMPLETED</dt> 
<dd>Don't clear the completed stats after reading them.</dd>
</dl> 
<dl> 
<dt>Sys::Virt::Domain::JOB_TIME_ELAPSED</dt> 
<dd>The elapsed time in milliseconds</dd> 
<dt>Sys::Virt::Domain::JOB_TIME_ELAPSED_NET</dt> 
<dd>Time in milliseconds since the beginning of the migration job NOT including the time required to transfer control flow from the source host to the destination host.</dd> 
<dt>Sys::Virt::Domain::JOB_TIME_REMAINING</dt> 
<dd>The expected remaining time in milliseconds. Only set if the &quot;type&quot; is JOB_UNBOUNDED.</dd> 
<dt>Sys::Virt::Domain::JOB_DATA_TOTAL</dt> 
<dd>The total amount of data expected to be processed by the job, in bytes.</dd> 
<dt>Sys::Virt::Domain::JOB_DATA_PROCESSED</dt> 
<dd>The current amount of data processed by the job, in bytes.</dd> 
<dt>Sys::Virt::Domain::JOB_DATA_REMAINING</dt> 
<dd>The expected amount of data remaining to be processed by the job, in bytes.</dd> 
<dt>Sys::Virt::Domain::JOB_MEMORY_TOTAL</dt> 
<dd>The total amount of memory expected to be processed by the job, in bytes.</dd> 
<dt>Sys::Virt::Domain::JOB_MEMORY_PROCESSED</dt> 
<dd>The current amount of memory processed by the job, in bytes.</dd> 
<dt>Sys::Virt::Domain::JOB_MEMORY_REMAINING</dt> 
<dd>The expected amount of memory remaining to be processed by the job, in bytes.</dd> 
<dt>Sys::Virt::Domain::JOB_MEMORY_CONSTANT</dt> 
<dd>The number of pages filled with a constant byte which have been transferred</dd> 
<dt>Sys::Virt::Domain::JOB_MEMORY_NORMAL</dt> 
<dd>The number of pages transferred without any compression</dd> 
<dt>Sys::Virt::Domain::JOB_MEMORY_NORMAL_BYTES</dt> 
<dd>The number of bytes transferred without any compression</dd> 
<dt>Sys::Virt::Domain::JOB_MEMORY_BPS</dt> 
<dd>The bytes per second transferred</dd> 
<dt>Sys::Virt::Domain::JOB_MEMORY_DIRTY_RATE</dt> 
<dd>The number of memory pages dirtied per second</dd> 
<dt>Sys::Virt::Domain::JOB_MEMORY_PAGE_SIZE</dt> 
<dd>The memory page size in bytes</dd> 
<dt>Sys::Virt::Domain::JOB_MEMORY_ITERATION</dt> 
<dd>The total number of iterations over guest memory</dd> 
<dt>Sys::Virt::Domain::JOB_MEMORY_POSTCOPY_REQS</dt> 
<dd>The number of page requests received from the destination host during post-copy migration.</dd> 
<dt>Sys::Virt::Domain::JOB_DISK_TOTAL</dt> 
<dd>The total amount of file expected to be processed by the job, in bytes.</dd> 
<dt>Sys::Virt::Domain::JOB_DISK_PROCESSED</dt> 
<dd>The current amount of file processed by the job, in bytes.</dd> 
<dt>Sys::Virt::Domain::JOB_DISK_REMAINING</dt> 
<dd>The expected amount of file remaining to be processed by the job, in bytes.</dd> 
<dt>Sys::Virt::Domain::JOB_DISK_BPS</dt> 
<dd>The bytes per second transferred</dd> 
<dt>Sys::Virt::Domain::JOB_AUTO_CONVERGE_THROTTLE</dt> 
<dd>The percentage by which vCPUs are currently throttled</dd> 
<dt>Sys::Virt::Domain::JOB_COMPRESSION_CACHE</dt> 
<dd>The size of the compression cache in bytes</dd> 
<dt>Sys::Virt::Domain::JOB_COMPRESSION_BYTES</dt> 
<dd>The number of compressed bytes transferred</dd> 
<dt>Sys::Virt::Domain::JOB_COMPRESSION_PAGES</dt> 
<dd>The number of compressed pages transferred</dd> 
<dt>Sys::Virt::Domain::JOB_COMPRESSION_CACHE_MISSES</dt> 
<dd>The number of changing pages not in compression cache</dd> 
<dt>Sys::Virt::Domain::JOB_COMPRESSION_OVERFLOW</dt> 
<dd>The number of changing pages in the compression cache but sent uncompressed since the compressed page was larger than the non-compressed page.</dd> 
<dt>Sys::Virt::Domain::JOB_DOWNTIME</dt> 
<dd>The number of milliseconds of downtime expected during migration switchover.</dd> 
<dt>Sys::Virt::Domain::JOB_DOWNTIME_NET</dt> 
<dd>Real measured downtime (ms) NOT including the time required to transfer control flow from the source host to the destination host.</dd> 
<dt>Sys::Virt::Domain::JOB_SETUP_TIME</dt> 
<dd>The number of milliseconds of time doing setup of the job</dd> 
<dt>Sys::Virt::Domain::JOB_OPERATION</dt> 
<dd>The type of operation associated with the job</dd> 
<dt>Sys::Virt::Domain::JOB_SUCCESS</dt> 
<dd>Whether the job was successfully completed.</dd> 
<dt>Sys::Virt::Domain::JOB_DISK_TEMP_TOTAL</dt> 
<dd>Possible total temporary disk space for the job in bytes</dd> 
<dt>Sys::Virt::Domain::JOB_DISK_TEMP_USED</dt> 
<dd>Current total temporary disk space for the job in bytes</dd> 
<dt>Sys::Virt::Domain::JOB_ERRMSG</dt> 
<dd>The error message from a failed job</dd> 
<dt>Sys::Virt::Domain::JOB_VFIO_DATA_TRANSFERRED</dt> 
<dd>Total data transferred for VFIO devices</dd>
</dl> <p>The values for the Sys::Virt::Domain::JOB_OPERATION field are</p>
<dl> 
<dt>Sys::Virt::Domain::JOB_OPERATION_UNKNOWN</dt> 
<dd>No known job type</dd> 
<dt>Sys::Virt::Domain::JOB_OPERATION_START</dt> 
<dd>The guest is starting</dd> 
<dt>Sys::Virt::Domain::JOB_OPERATION_SAVE</dt> 
<dd>The guest is saving to disk</dd> 
<dt>Sys::Virt::Domain::JOB_OPERATION_RESTORE</dt> 
<dd>The guest is restoring from disk</dd> 
<dt>Sys::Virt::Domain::JOB_OPERATION_MIGRATION_IN</dt> 
<dd>The guest is migrating in from another host</dd> 
<dt>Sys::Virt::Domain::JOB_OPERATION_MIGRATION_OUT</dt> 
<dd>The guest is migrating out to another host</dd> 
<dt>Sys::Virt::Domain::JOB_OPERATION_SNAPSHOT</dt> 
<dd>The guest is saving a snapshot</dd> 
<dt>Sys::Virt::Domain::JOB_OPERATION_SNAPSHOT_REVERT</dt> 
<dd>The guest is reverting to a snapshot</dd> 
<dt>Sys::Virt::Domain::JOB_OPERATION_DUMP</dt> 
<dd>The guest is saving a crash dump</dd> 
<dt>Sys::Virt::Domain::JOB_OPERATION_BACKUP</dt> 
<dd>The guest is performing a block backup</dd> 
<dt>Sys::Virt::Domain::JOB_OPERATION_SNAPSHOT_DELETE</dt> 
<dd>The guest is deleting a snapshot</dd>
</dl> 
<dl> 
<dt>$dom-&gt;abort_job($flags=0)</dt> 
<dd>Aborts the currently executing job. Valid $flags include:</dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::DOMAIN_ABORT_JOB_POSTCOPY</dt> 
<dd>Interrupt post-copy migration. It can later be resumed using migrate APIs with &quot;MIGRATE_POSTCOPY_RESUME&quot; flag.</dd>
</dl> 
<dl> 
<dt>my $info = $dom-&gt;get_block_job_info($path, $flags=0)</dt> 
<dd>Returns a hash reference summarising the execution state of the block job. The $path parameter should be the fully qualified path of the block device being changed. Valid $flags include:</dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::BLOCK_JOB_INFO_BANDWIDTH_BYTES</dt> 
<dd>Treat bandwidth value as bytes instead of MiB.</dd>
</dl> 
<dl> 
<dt>$dom-&gt;set_block_job_speed($path, $bandwidth, $flags=0)</dt> 
<dd>Change the maximum I/O bandwidth used by the block job that is currently executing for $path. The $bandwidth argument is specified in MB/s. The $flags parameter can take the bitwise union of the values:</dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::BLOCK_JOB_SPEED_BANDWIDTH_BYTES</dt> 
<dd>The $bandwidth parameter value is measured in bytes/s instead of MB/s.</dd>
</dl> 
<dl> 
<dt>$dom-&gt;abort_block_job($path, $flags=0)</dt> 
<dd>Abort the current job that is executing for the block device associated with $path</dd> 
<dt>$dom-&gt;block_pull($path, $bandwidth, $flags=0)</dt> 
<dd>Merge the backing files associated with $path into the top level file. The $bandwidth parameter specifies the maximum I/O rate to allow in MB/s. The $flags parameter can take the bitwise union of the values:</dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::BLOCK_PULL_BANDWIDTH_BYTES</dt> 
<dd>The $bandwidth parameter value is measured in bytes/s instead of MB/s.</dd>
</dl> 
<dl> 
<dt>$dom-&gt;block_rebase($path, $base, $bandwidth, $flags=0)</dt> 
<dd>Switch the backing path associated with $path to instead use $base. The $bandwidth parameter specifies the maximum I/O rate to allow in MB/s. The $flags parameter can take the bitwise union of the values:</dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::BLOCK_REBASE_BANDWIDTH_BYTES</dt> 
<dd>The $bandwidth parameter value is measured in bytes/s instead of MB/s.</dd>
</dl> 
<dl> 
<dt>$dom-&gt;block_copy($path, $destxml, $params, $flags=0)</dt> 
<dd>Copy contents of a disk image &lt;$path&gt; into the target volume described by $destxml which follows the schema of the &lt;disk&gt; element in the domain XML. The $params parameter is a hash of optional parameters to control the process</dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::BLOCK_COPY_BANDWIDTH</dt> 
<dd>The maximum bandwidth in bytes per second.</dd> 
<dt>Sys::Virt::Domain::BLOCK_COPY_GRANULARITY</dt> 
<dd>The granularity in bytes of the copy process</dd> 
<dt>Sys::Virt::Domain::BLOCK_COPY_BUF_SIZE</dt> 
<dd>The maximum amount of data in flight in bytes.</dd>
</dl> 
<dl> 
<dt>$dom-&gt;block_commit($path, $base, $top, $bandwidth, $flags=0)</dt> 
<dd>Commit changes there were made to the temporary top level file $top. Takes all the differences between $top and $base and merge them into $base. The $bandwidth parameter specifies the maximum I/O rate to allow in MB/s. The $flags parameter can take the bitwise union of the values:</dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::BLOCK_COMMIT_BANDWIDTH_BYTES</dt> 
<dd>The $bandwidth parameter value is measured in bytes instead of MB/s.</dd>
</dl> 
<dl> 
<dt>$count = $dom-&gt;<b>num_of_snapshots()</b></dt> 
<dd>Return the number of saved snapshots of the domain</dd> 
<dt>@names = $dom-&gt;<b>list_snapshot_names()</b></dt> 
<dd>List the names of all saved snapshots. The names can be used with the &quot;lookup_snapshot_by_name&quot;</dd> 
<dt>@snapshots = $dom-&gt;<b>list_snapshots()</b></dt> 
<dd>Return a list of all snapshots currently known to the domain. The elements in the returned list are instances of the Sys::Virt::DomainSnapshot class. This method requires O(n) RPC calls, so the &quot;list_all_snapshots&quot; method is recommended as a more efficient alternative.</dd> 
<dt>my @snapshots = $dom-&gt;list_all_snapshots($flags)</dt> 
<dd>Return a list of all domain snapshots associated with this domain. The elements in the returned list are instances of the Sys::Virt::DomainSnapshot class. The $flags parameter can be used to filter the list of return domain snapshots.</dd> 
<dt>my $snapshot = $dom-&gt;get_snapshot_by_name($name)</dt> 
<dd>Return the domain snapshot with a name of $name. The returned object is an instance of the Sys::Virt::DomainSnapshot class.</dd> 
<dt>$dom-&gt;<b>has_current_snapshot()</b></dt> 
<dd>Returns a true value if the domain has a currently active snapshot</dd> 
<dt>$snapshot = $dom-&gt;<b>current_snapshot()</b></dt> 
<dd>Returns the currently active snapshot for the domain.</dd> 
<dt>$snapshot = $dom-&gt;create_snapshot($xml[, $flags])</dt> 
<dd>Create a new snapshot from the $xml. The $flags parameter accepts the <b>SNAPSHOT CREATION</b> constants listed in &quot;Sys::Virt::DomainSnapshots&quot;.</dd> 
<dt>my @checkpoints = $dom-&gt;list_all_checkpoints($flags)</dt> 
<dd>Return a list of all domain checkpoints associated with this domain. The elements in the returned list are instances of the Sys::Virt::DomainCheckpoint class. The $flags parameter can be used to filter the list of return domain checkpoints.</dd> 
<dt>my $checkpoint = $dom-&gt;get_checkpoint_by_name($name)</dt> 
<dd>Return the domain checkpoint with a name of $name. The returned object is an instance of the Sys::Virt::DomainCheckpoint class.</dd> 
<dt>$checkpoint = $dom-&gt;create_checkpoint($xml[, $flags])</dt> 
<dd>Create a new checkpoint from the $xml. The $flags parameter accepts the <b>CHECKPOINT CREATION</b> constants listed in &quot;Sys::Virt::DomainCheckpoints&quot;.</dd> 
<dt>$dom-&gt;backup_begin($backupxml, $checkpointxml=undef, $flags=0);</dt> 
<dd>Start a point-in-time backup job for the specified disks of a running domain. The $backupxml parameter describes the backup operation, including which disks to use. The optional $checkpointxml parameter can be used to create a checkpoint covering to the same point in time as the backup. The optional $flags parameter can be one of the following constants:</dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::BACKUP_BEGIN_REUSE_EXTERNAL</dt> 
<dd>Assume that the output/temporary files for the backup have been precreated by the caller with the correct size and format.</dd> 
<dt>Sys::Virt::Domain::BACKUP_BEGIN_PRESERVE_SHUTDOWN_DOMAIN</dt> 
<dd>Preserve the domain if the guest OS shuts down while the backup is running.</dd>
</dl> 
<dl> 
<dt>$xml = $dom-&gt;backup_get_xml_description($flags=0);</dt> 
<dd>Get the XML description of the currently executing backup job. If there is no backup job then an error is raised.</dd> 
<dt>$dom-&gt;fs_trim($mountPoint, $minimum, $flags=0);</dt> 
<dd>Issue an FS_TRIM command to the device at $mountPoint to remove chunks of unused space that are at least $minimum bytes in length. $flags is currently unused and defaults to zero.</dd> 
<dt>$dom-&gt;fs_freeze(\@mountPoints, $flags=0);</dt> 
<dd>Freeze all the filesystems associated with the @mountPoints array reference. If &lt;@mountPoints&gt; is an empty list, then all filesystems will be frozen. $flags is currently unused and defaults to zero.</dd> 
<dt>$dom-&gt;fs_thaw(\@mountPoints, $flags=0);</dt> 
<dd>Thaw all the filesystems associated with the @mountPoints array reference. If &lt;@mountPoints&gt; is an empty list, then all filesystems will be thawed. $flags is currently unused and defaults to zero.</dd> 
<dt>@fslist = $dom-&gt;get_fs_info($flags=0);</dt> 
<dd>Obtain a list of all guest filesystems. The returned list will contain one element for each filesystem, whose value will be a hash reference with the following keys</dd>
</dl> <dl> 
<dt>name</dt> 
<dd>The name of the guest device that is mounted</dd> 
<dt>fstype</dt> 
<dd>The filesystem type (e.g. 'ext4', 'fat', 'ntfs', etc)</dd> 
<dt>mountpoint</dt> 
<dd>The location in the filesystem tree of the mount</dd> 
<dt>devalias</dt> 
<dd>An array reference containing list of device aliases associated with the guest device. The device aliases correspond to disk target names in the guest XML configuration</dd>
</dl> 
<dl> 
<dt>@nics = $dom-&gt;get_interface_addresses($src, $flags=0);</dt> 
<dd>Obtain a list of all guest network interfaces. The $src parameter is one of the constants</dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::INTERFACE_ADDRESSES_SRC_LEASE</dt> 
<dd>Extract the DHCP server lease information</dd> 
<dt>Sys::Virt::Domain::INTERFACE_ADDRESSES_SRC_AGENT</dt> 
<dd>Query the guest OS via an agent</dd> 
<dt>Sys::Virt::Domain::INTERFACE_ADDRESSES_SRC_ARP</dt> 
<dd>Extract from the local ARP tables</dd>
</dl> <p>The returned list will contain one element for each interface. The values in the list will be a hash reference with the following keys</p>
<dl> 
<dt>name</dt> 
<dd>The name of the guest interface that is mounted</dd> 
<dt>hwaddr</dt> 
<dd>The hardware address, aka MAC, if available.</dd> 
<dt>addrs</dt> 
<dd>An array reference containing list of IP addresses associated with the guest NIC. Each element in the array is a further hash containing</dd>
</dl> <dl> 
<dt>addr</dt> 
<dd>The IP address string</dd> 
<dt>prefix</dt> 
<dd>The IP address network prefix</dd> 
<dt>type</dt> 
<dd>The IP address type (IPv4 vs IPv6)</dd>
</dl>  
<dl> 
<dt>$dom-&gt;send_process_signal($pid, $signum, $flags=0);</dt> 
<dd>Send the process $pid the signal $signum. The $signum value must be one of the constants listed later, not a POSIX or Linux signal value. $flags is currently unused and defaults to zero.</dd> 
<dt>$dom-&gt;set_block_threshold($dev, $threshold, $flags=0);</dt> 
<dd>Set the threshold level for delivering the EVENT_ID_BLOCK_THRESHOLD if the device or backing chain element described by $dev is written beyond the set $threshold level. The threshold level is unset once the event fires. The event might not be delivered at all if libvirtd was not running at the moment when the threshold was reached.</dd> 
<dt>$dom-&gt;set_lifecycle_action($type, $action, $flags=0)</dt> 
<dd>Changes the actions of lifecycle events for domain represented as &lt;on_$type&gt;$action&lt;/on_$type&gt; in the domain XML.</dd> 
<dt>$info = $dom-&gt;get_launch_security_info($flags=0)</dt> 
<dd>Get information about the domain launch security policy. $flags is currently unused and defaults to zero. The returned hash may contain the following keys</dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::LAUNCH_SECURITY_SEV_MEASUREMENT</dt> 
<dd>The AMD SEV launch measurement</dd> 
<dt>Sys::Virt::Domain::LAUNCH_SECURITY_SEV_API_MAJOR</dt> 
<dd>The host SEV API major version</dd> 
<dt>Sys::Virt::Domain::LAUNCH_SECURITY_SEV_API_MINOR</dt> 
<dd>The host SEV API minor version</dd> 
<dt>Sys::Virt::Domain::LAUNCH_SECURITY_SEV_BUILD_ID</dt> 
<dd>The host SEV firmware build ID</dd> 
<dt>Sys::Virt::Domain::LAUNCH_SECURITY_SEV_POLICY</dt> 
<dd>The guest SEV policy</dd> 
<dt>Sys::Virt::Domain::LAUNCH_SECURITY_SEV_SNP_POLICY</dt> 
<dd>The guest SEV-SNP policy</dd>
</dl> 
<dl> 
<dt>$dom-&gt;set_launch_security_state(\%params, $flags=0)</dt> 
<dd>Set information about the domain launch security state. $flags is currently unused and defaults to zero. The provided hash may contain the following keys</dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::LAUNCH_SECURITY_SEV_SECRET</dt> 
<dd>The SEV secret string to inject</dd> 
<dt>Sys::Virt::Domain::LAUNCH_SECURITY_SEV_SECRET_HEADER</dt> 
<dd>The SEV secret header string to inject</dd> 
<dt>Sys::Virt::Domain::LAUNCH_SECURITY_SEV_SECRET_SET_ADDRESS</dt> 
<dd>The address at which to inject the SEV secret. If omitted it can be automatically determined from the firmware</dd>
</dl> 
<dl> 
<dt>$info = $dom-&gt;get_guest_info($types, $flags=0)</dt> 
<dd>Get information about the domain guest configuration. The $types parameter determines what pieces of information are returned and should be the bitwise or of the following constants:</dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::GUEST_INFO_USERS</dt> 
<dd>Active user information. <p>The following keys will be used for the returned parameters</p> </dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::GUEST_INFO_USER_COUNT</dt> 
<dd>The number of active users on this domain as an unsigned int.</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_USER_PREFIX</dt> 
<dd>The parameter name prefix to access each user entry. Concatenate the prefix, the entry number formatted as an unsigned integer and one of the user suffix parameters to form a complete parameter name.</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_USER_SUFFIX_NAME</dt> 
<dd>Username of the user as a string.</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_USER_SUFFIX_DOMAIN</dt> 
<dd>Domain of the user as a string (may only be present on certain guest types).</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_USER_SUFFIX_LOGIN_TIME</dt> 
<dd>The login time of a user in milliseconds since the epoch as unsigned long long.</dd>
</dl> 
<dl> 
<dt>Sys::Virt::Domain::GUEST_INFO_OS</dt> 
<dd>Misc operating system information. <p>The following keys will be used for the returned parameters</p> </dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::GUEST_INFO_OS_ID</dt> 
<dd>A string identifying the operating system.</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_OS_NAME</dt> 
<dd>The name of the operating system, suitable for presentation to a user, as a string.</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_OS_PRETTY_NAME</dt> 
<dd>A pretty name for the operating system, suitable for presentation to a user, as a string.</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_OS_VERSION</dt> 
<dd>The version of the operating system suitable for presentation to a user, as a string.</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_OS_VERSION_ID</dt> 
<dd>The version id of the operating system suitable for processing by scripts, as a string.</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_OS_KERNEL_RELEASE</dt> 
<dd>The release of the operating system kernel, as a string.</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_OS_KERNEL_VERSION</dt> 
<dd>The version of the operating system kernel, as a string.</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_OS_MACHINE</dt> 
<dd>The machine hardware name as a string.</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_OS_VARIANT</dt> 
<dd>A specific variant or edition of the operating system suitable for presentation to a user, as a string.</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_OS_VARIANT_ID</dt> 
<dd>The id for a specific variant or edition of the operating system, as a string.</dd>
</dl> 
<dl> 
<dt>Sys::Virt::Domain::GUEST_INFO_TIMEZONE</dt> 
<dd>The guest timezone. <p>The following keys will be used for the returned parameters</p> </dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::GUEST_INFO_TIMEZONE_NAME</dt> 
<dd>The name of the timezone as a string.</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_TIMEZONE_OFFSET</dt> 
<dd>The offset to UTC in seconds as an int.</dd>
</dl> 
<dl> 
<dt>Sys::Virt::Domain::GUEST_INFO_HOSTNAME</dt> 
<dd>The guest hostname. <p>The following keys will be used for the returned parameters</p> </dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::GUEST_INFO_HOSTNAME_HOSTNAME</dt> 
<dd>The hostname of the domain as a string.</dd>
</dl> 
<dl> 
<dt>Sys::Virt::Domain::GUEST_INFO_FILESYSTEM</dt> 
<dd>Filesystem mount information. <p>The following keys will be used for the returned parameters</p> </dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::GUEST_INFO_FS_COUNT</dt> 
<dd>The number of filesystems defined on this domain as an unsigned int.</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_FS_PREFIX</dt> 
<dd>The parameter name prefix to access each filesystem entry. Concatenate the prefix, the entry number formatted as an unsigned integer and one of the filesystem suffix parameters to form a complete parameter name.</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_FS_SUFFIX_MOUNTPOINT</dt> 
<dd>The path to the mount point for the filesystem as a string.</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_FS_SUFFIX_NAME</dt> 
<dd>Device name in the guest (e.g. &quot;sda1&quot;) as a string.</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_FS_SUFFIX_FSTYPE</dt> 
<dd>The type of filesystem as a string.</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_FS_SUFFIX_TOTAL_BYTES</dt> 
<dd>The total size of the filesystem as an unsigned long long.</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_FS_SUFFIX_USED_BYTES</dt> 
<dd>The number of bytes used in the filesystem as an unsigned long long.</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_FS_SUFFIX_DISK_COUNT</dt> 
<dd>The number of disks targeted by this filesystem as an int.</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_FS_SUFFIX_DISK_PREFIX</dt> 
<dd>The parameter name prefix to access each disk entry. Concatenate the filesystem prefix, the filesystem entry number formatted as an unsigned integer, the disk prefix, the disk entry number formatted as an unsigned integer and one of the disk suffix parameters to form a complete parameter name.</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_FS_SUFFIX_DISK_SUFFIX_ALIAS</dt> 
<dd>The device alias of the disk (e.g. sda) as a string.</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_FS_SUFFIX_DISK_SUFFIX_SERIAL</dt> 
<dd>The serial number of the disk as a string.</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_FS_SUFFIX_DISK_SUFFIX_DEVICE</dt> 
<dd>The device node of the disk as a string.</dd>
</dl> 
<dl> 
<dt>Sys::Virt::Domain::GUEST_INFO_DISKS</dt> 
<dd>Block device information. <p>The following keys will be used for the returned parameters</p> </dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::GUEST_INFO_DISK_COUNT</dt> 
<dd>The number of disks defined on this domain as an unsigned int.</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_DISK_PREFIX</dt> 
<dd>The parameter name prefix to access each disk entry. Concatenate the prefix, the entry number formatted as an unsigned integer and one of the disk suffix parameters to form a complete parameter name.</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_DISK_SUFFIX_NAME</dt> 
<dd>Device node (Linux) or device UNC (Windows) as a string.</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_DISK_SUFFIX_PARTITION</dt> 
<dd>Whether this is a partition (true) or disk (false) as a boolean.</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_DISK_SUFFIX_DEPENDENCY_COUNT</dt> 
<dd>e.g. for LVs of the LVM this will hold the list of PVs, for LUKS encrypted volume this will contain the disk where the volume is placed. (Linux).</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_DISK_SUFFIX_DEPENDENCY_PREFIX</dt> 
<dd>The parameter name prefix to access each dependency entry. Concatenate the disk prefix, the disk entry number formatted as an unsigned integer, the dependency prefix, the dependency entry number formatted as an unsigned integer and one of the dependency suffix parameters to form a complete parameter name.</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_DISK_SUFFIX_DEPENDENCY_SUFFIX_NAME</dt> 
<dd>A dependency name as a string.</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_DISK_SUFFIX_SERIAL</dt> 
<dd>Optional disk serial number as a string.</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_DISK_SUFFIX_ALIAS</dt> 
<dd>The device alias of the disk (e.g. sda) as a string.</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_DISK_SUFFIX_GUEST_ALIAS</dt> 
<dd>Optional alias assigned to the disk, on Linux this is a name assigned by device mapper, as a string.</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_DISK_SUFFIX_GUEST_BUS</dt> 
<dd>Disk bus as reported by the guest OS.</dd>
</dl> 
<dl> 
<dt>Sys::Virt::Domain::GUEST_INFO_INTERFACES</dt> 
<dd>Network interfaces information. <p>The following keys will be used for the returned parameters</p> </dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::GUEST_INFO_IF_COUNT</dt> 
<dd>The number of interfaces defined on this domain as an unsigned int.</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_IF_PREFIX</dt> 
<dd>The parameter name prefix to access each interface entry. Concatenate the prefix, the entry number formatted as an unsigned integer and one of the interface suffix parameters to form a complete parameter name.</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_IF_SUFFIX_NAME</dt> 
<dd>Name in the guest (e.g. ``eth0``) for the interface as a string.</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_IF_SUFFIX_HWADDR</dt> 
<dd>Hardware address in the guest of the interface as a string.</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_IF_SUFFIX_ADDR_COUNT</dt> 
<dd>The number of IP addresses of interface as an unsigned int.</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_IF_SUFFIX_ADDR_PREFIX</dt> 
<dd>The parameter name prefix to access each address entry. Concatenate the interface prefix, the interface entry number formatted as an unsigned integer, the address prefix, the address entry number formatted as an unsigned integer and one of the address suffix parameters to form a complete parameter name.</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_IF_SUFFIX_ADDR_SUFFIX_TYPE</dt> 
<dd>The IP address type (e.g. ipv4) as a string.</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_IF_SUFFIX_ADDR_SUFFIX_ADDR</dt> 
<dd>The IP address as a string.</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_IF_SUFFIX_ADDR_SUFFIX_PREFIX</dt> 
<dd>The prefix of IP address as an unsigned int.</dd>
</dl> 
<dl> 
<dt>Sys::Virt::Domain::GUEST_INFO_LOAD</dt> 
<dd>System load information. <p>The following keys will be used for the returned parameters</p> </dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::GUEST_INFO_LOAD_1M</dt> 
<dd>The guest load averaged over 1 minute as a double</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_LOAD_5M</dt> 
<dd>The guest load averaged over 5 minutes as a double</dd> 
<dt>Sys::Virt::Domain::GUEST_INFO_LOAD_15M</dt> 
<dd>The guest load averaged over 15 minutes as a double</dd>
</dl>  <p>$flags is currently unused and defaults to zero.</p> <dl> 
<dt>$dom-&gt;set_agent_response_timeout($timeout, $flags=0)</dt> 
<dd>Set the amount of time to wait for the agent to respond to a command. $timeout is a positive integer representing the number of seconds to wait, or one of the constants:</dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::AGENT_RESPONSE_TIMEOUT_BLOCK</dt> 
<dd>Wait forever with no timeout</dd> 
<dt>Sys::Virt::Domain::AGENT_RESPONSE_TIMEOUT_NOWAIT</dt> 
<dd>Don't want at all, return immediately</dd> 
<dt>Sys::Virt::Domain::AGENT_RESPONSE_TIMEOUT_DEFAULT</dt> 
<dd>Use the hypervisor driver's default timeout</dd>
</dl> <p>The $flags parameter is currently unused and defaults to zero.</p> <dl> 
<dt>my @keys = $dom-&gt;authorized_ssh_keys_get($user, $flags=0)</dt> 
<dd>Retrieve the list of authorized SSH keys for the user account $user. The $flags parameter is currently unused and defaults to zero.</dd> 
<dt>$dom-&gt;authorized_ssh_keys_set($user, \@keys, $flags=0)</dt> 
<dd>Update the list of authorized SSH keys for the user account $user. The @keys parameter should be an array reference containing the new keys, if any. The default behaviour is to set the authorized SSH keys to the exact set specified in @keys. This can be modified via the $flags parameter which takes the following constants</dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::AUTHORIZED_SSH_KEYS_SET_APPEND</dt> 
<dd>Append @keys to the current set of keys, rather than replacing the existing keys.</dd> 
<dt>Sys::Virt::Domain::AUTHORIZED_SSH_KEYS_SET_REMOVE</dt> 
<dd>Remove @keys from the current set of keys, rather than replacing the existing keys. It is not an error if the keys do not exist.</dd>
</dl> 
<dl> 
<dt>my @msgs = $dom-&gt;get_messages($flags=0)</dt> 
<dd>Retrieve a list of messages associated with the domain. The optional $flags parameter can accept zero or more of</dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::MESSAGE_DEPRECATION</dt> 
<dd>Warnings about use of deprecated features</dd> 
<dt>Sys::Virt::Domain::MESSAGE_TAINTING</dt> 
<dd>Warnings about actions that have tainting the domain</dd> 
<dt>Sys::Virt::Domain::MESSAGE_IOERRORS</dt> 
<dd>Warnings about I/O errors that have occurred on the domain</dd>
</dl> 
<dl> 
<dt>$dom-&gt;start_dirty_rate_calc($dom, $secs, $flags=0)</dt> 
<dd>Request calculation of the domain's memory dirty rate over the next $secs seconds. $flags accepts one or more of</dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::DIRTYRATE_MODE_PAGE_SAMPLING</dt> 
<dd>Page sampling mode</dd> 
<dt>Sys::Virt::Domain::DIRTYRATE_MODE_DIRTY_BITMAP</dt> 
<dd>Dirty bitmap mode</dd> 
<dt>Sys::Virt::Domain::DIRTYRATE_MODE_DIRTY_RING</dt> 
<dd>Dirty ring mode</dd>
</dl> 
<dl> 
<dt>$dom-&gt;fd_associate($name, \@fds, $flags=0)</dt> 
<dd>Associate a set of file descriptors in @fds with the domain, giving them the name $name. If $flags is non-zero, it can take one or more of:</dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::FD_ASSOCIATE_SECLABEL_RESTORE</dt> 
<dd>Attempt to restore the label when shutting down</dd> 
<dt>Sys::Virt::Domain::FD_ASSOCIATE_SECLABEL_WRITABLE</dt> 
<dd>Label the FD to permit the guest to write to it.</dd>
</dl> 
<dl> 
<dt>$dom-&gt;graphics_reload($type, $flags=0)</dt> 
<dd>Request a reload of graphics backend state. The $type parameter specifies what type of graphics backend to reload if there are multiple present. It takes one of the constants:</dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::GRAPHICS_RELOAD_TYPE_ANY</dt> 
<dd>Reload state for any graphics backend type</dd> 
<dt>Sys::Virt::Domain::GRAPHICS_RELOAD_TYPE_VNC</dt> 
<dd>Reload state for only VNC graphics backends</dd>
</dl> <p>The $flags parameter is currently unused and defaults to zero.</p> <dl> 
<dt>$dom-&gt;del_throttle_group($group, $flags=0)</dt> 
<dd>Delete an throttlegroup from the domain. The $group to be deleted must not have a throttlefilter associated with it and can be any of the current valid group.</dd> 
<dt>$dom-&gt;set_throttle_group($group, $params, $flags=0)</dt> 
<dd>Add throttlegroup or change all of the throttlegroup options within specific domain. The $params should be a hash reference whose keys are one of the BLKIO TUNING PARAMETERS constants.</dd> 
<dt>$dom-&gt;announce_interface($device, $params, $flags=0)</dt> 
<dd>Cause this domain to &quot;announce&quot; its network interfaces by injecting a series of &quot;gratuitous ARP&quot; packets into the outgoing data stream for the interface matching $device (or all interfaces). This should cause local switches to direct traffic for that MAC address correctly after a topology change. The $params should be a hash reference whose keys are one of the INTERFACE ANNOUNCE PARAMETERS constants.</dd>
</dl> <h2>CONSTANTS</h2>
<p>A number of the APIs take a &quot;flags&quot; parameter. In most cases passing a value of zero will be satisfactory. Some APIs, however, accept named constants to alter their behaviour. This section documents the current known constants.</p> <h3>DOMAIN STATE</h3>
<p>The domain state constants are useful in interpreting the &quot;state&quot; key in the hash returned by the &quot;get_info&quot; method.</p>
<dl> 
<dt>Sys::Virt::Domain::STATE_NOSTATE</dt> 
<dd>The domain is active, but is not running / blocked (e.g. idle)</dd> 
<dt>Sys::Virt::Domain::STATE_RUNNING</dt> 
<dd>The domain is active and running</dd> 
<dt>Sys::Virt::Domain::STATE_BLOCKED</dt> 
<dd>The domain is active, but execution is blocked</dd> 
<dt>Sys::Virt::Domain::STATE_PAUSED</dt> 
<dd>The domain is active, but execution has been paused</dd> 
<dt>Sys::Virt::Domain::STATE_SHUTDOWN</dt> 
<dd>The domain is active, but in the shutdown phase</dd> 
<dt>Sys::Virt::Domain::STATE_SHUTOFF</dt> 
<dd>The domain is inactive, and shut down.</dd> 
<dt>Sys::Virt::Domain::STATE_CRASHED</dt> 
<dd>The domain is inactive, and crashed.</dd> 
<dt>Sys::Virt::Domain::STATE_PMSUSPENDED</dt> 
<dd>The domain is active, but in power management suspend state</dd>
</dl> <h3>CONTROL INFO</h3>
<p>The following constants can be used to determine what the guest domain control channel status is</p>
<dl> 
<dt>Sys::Virt::Domain::CONTROL_ERROR</dt> 
<dd>The control channel has a fatal error</dd> 
<dt>Sys::Virt::Domain::CONTROL_OK</dt> 
<dd>The control channel is ready for jobs</dd> 
<dt>Sys::Virt::Domain::CONTROL_OCCUPIED</dt> 
<dd>The control channel is busy</dd> 
<dt>Sys::Virt::Domain::CONTROL_JOB</dt> 
<dd>The control channel is busy with a job</dd>
</dl>
<p>If the status is &quot;Sys::Virt::Domain::CONTROL_ERROR&quot;, then one of the following constants describes the reason</p>
<dl> 
<dt>Sys::Virt::Domain::CONTROL_ERROR_REASON_NONE</dt> 
<dd>There is no reason for the error available</dd> 
<dt>Sys::Virt::Domain::CONTROL_ERROR_REASON_UNKNOWN</dt> 
<dd>The reason for the error is unknown</dd> 
<dt>Sys::Virt::Domain::CONTROL_ERROR_REASON_INTERNAL</dt> 
<dd>There was an internal error in libvirt</dd> 
<dt>Sys::Virt::Domain::CONTROL_ERROR_REASON_MONITOR</dt> 
<dd>There was an error speaking to the monitor</dd>
</dl> <h3>DOMAIN CREATION</h3>
<p>The following constants can be used to control the behaviour of domain creation</p>
<dl> 
<dt>Sys::Virt::Domain::START_PAUSED</dt> 
<dd>Keep the guest vCPUs paused after starting the guest</dd> 
<dt>Sys::Virt::Domain::START_AUTODESTROY</dt> 
<dd>Automatically destroy the guest when the connection is closed (or fails)</dd> 
<dt>Sys::Virt::Domain::START_BYPASS_CACHE</dt> 
<dd>Do not use OS I/O cache if starting a domain with a saved state image</dd> 
<dt>Sys::Virt::Domain::START_FORCE_BOOT</dt> 
<dd>Boot the guest, even if there was a saved snapshot</dd> 
<dt>Sys::Virt::Domain::START_VALIDATE</dt> 
<dd>Validate the XML document against the XML schema</dd> 
<dt>Sys::Virt::Domain::START_RESET_NVRAM</dt> 
<dd>Reset the firmware NVRAM state from its original template</dd>
</dl> <h3>DOMAIN DEFINE</h3>
<p>The following constants can be used to control the behaviour of domain define operations</p>
<dl> 
<dt>Sys::Virt::Domain::DEFINE_VALIDATE</dt> 
<dd>Validate the XML document against the XML schema</dd>
</dl> <h3>KEYCODE SETS</h3>
<p>The following constants define the set of supported keycode sets</p>
<dl> 
<dt>Sys::Virt::Domain::KEYCODE_SET_LINUX</dt> 
<dd>The Linux event subsystem keycodes</dd> 
<dt>Sys::Virt::Domain::KEYCODE_SET_XT</dt> 
<dd>The original XT keycodes</dd> 
<dt>Sys::Virt::Domain::KEYCODE_SET_ATSET1</dt> 
<dd>The AT Set1 keycodes (aka XT)</dd> 
<dt>Sys::Virt::Domain::KEYCODE_SET_ATSET2</dt> 
<dd>The AT Set2 keycodes (aka AT)</dd> 
<dt>Sys::Virt::Domain::KEYCODE_SET_ATSET3</dt> 
<dd>The AT Set3 keycodes (aka PS2)</dd> 
<dt>Sys::Virt::Domain::KEYCODE_SET_OSX</dt> 
<dd>The OS-X keycodes</dd> 
<dt>Sys::Virt::Domain::KEYCODE_SET_XT_KBD</dt> 
<dd>The XT keycodes from the Linux Keyboard driver</dd> 
<dt>Sys::Virt::Domain::KEYCODE_SET_USB</dt> 
<dd>The USB HID keycode set</dd> 
<dt>Sys::Virt::Domain::KEYCODE_SET_WIN32</dt> 
<dd>The Windows keycode set</dd> 
<dt>Sys::Virt::Domain::KEYCODE_SET_QNUM</dt> 
<dd>The XT keycode set, with the extended scancodes using the high bit of the first byte, instead of the low bit of the second byte.</dd> 
<dt>Sys::Virt::Domain::KEYCODE_SET_RFB</dt> 
<dd>A deprecated alias for &quot;Sys::Virt::Domain::KEYCODE_SET_QNUM&quot;</dd>
</dl> <h3>MEMORY PEEK</h3>
<p>The following constants can be used with the &quot;memory_peek&quot; method's flags parameter</p>
<dl> 
<dt>Sys::Virt::Domain::MEMORY_VIRTUAL</dt> 
<dd>Indicates that the offset is using virtual memory addressing.</dd> 
<dt>Sys::Virt::Domain::MEMORY_PHYSICAL</dt> 
<dd>Indicates that the offset is using physical memory addressing.</dd>
</dl> <h3>VCPU STATE</h3>
<p>The following constants are useful when interpreting the virtual CPU run state</p>
<dl> 
<dt>Sys::Virt::Domain::VCPU_OFFLINE</dt> 
<dd>The virtual CPU is not online</dd> 
<dt>Sys::Virt::Domain::VCPU_RUNNING</dt> 
<dd>The virtual CPU is executing code</dd> 
<dt>Sys::Virt::Domain::VCPU_BLOCKED</dt> 
<dd>The virtual CPU is waiting to be scheduled</dd>
</dl> <h3>VCPU HOST PLACEMENT STATE</h3>
<p>The following constants are useful when interpreting the virtual CPU host placement</p>
<dl> 
<dt>Sys::Virt::Domain::VCPU_INFO_CPU_OFFLINE</dt> 
<dd>The virtual CPU is not online</dd> 
<dt>Sys::Virt::Domain::VCPU_INFO_CPU_UNAVAILABLE</dt> 
<dd>The virtual CPU placement is not available from this hypervisor</dd>
</dl> <h3>OPEN GRAPHICS CONSTANTS</h3>
<p>The following constants are used when opening a connection to the guest graphics server</p>
<dl> 
<dt>Sys::Virt::Domain::OPEN_GRAPHICS_SKIPAUTH</dt> 
<dd>Skip authentication of the client</dd>
</dl> <h3>OPEN CONSOLE CONSTANTS</h3>
<p>The following constants are used when opening a connection to the guest console</p>
<dl> 
<dt>Sys::Virt::Domain::OPEN_CONSOLE_FORCE</dt> 
<dd>Force opening of the console, disconnecting any other open session</dd> 
<dt>Sys::Virt::Domain::OPEN_CONSOLE_SAFE</dt> 
<dd>Check if the console driver supports safe operations</dd>
</dl> <h3>OPEN CHANNEL CONSTANTS</h3>
<p>The following constants are used when opening a connection to the guest channel</p>
<dl> 
<dt>Sys::Virt::Domain::OPEN_CHANNEL_FORCE</dt> 
<dd>Force opening of the channel, disconnecting any other open session</dd>
</dl> <h3>XML DUMP OPTIONS</h3>
<p>The following constants are used to control the information included in the XML configuration dump</p>
<dl> 
<dt>Sys::Virt::Domain::XML_INACTIVE</dt> 
<dd>Report the persistent inactive configuration for the guest, even if it is currently running.</dd> 
<dt>Sys::Virt::Domain::XML_SECURE</dt> 
<dd>Include security sensitive information in the XML dump, such as passwords.</dd> 
<dt>Sys::Virt::Domain::XML_UPDATE_CPU</dt> 
<dd>Update the CPU model definition to match the current executing state.</dd> 
<dt>Sys::Virt::Domain::XML_MIGRATABLE</dt> 
<dd>Update the XML to allow migration to older versions of libvirt</dd>
</dl> <h3>DEVICE HOTPLUG OPTIONS</h3>
<p>The following constants are used to control device hotplug operations</p>
<dl> 
<dt>Sys::Virt::Domain::DEVICE_MODIFY_CURRENT</dt> 
<dd>Modify the domain in its current state</dd> 
<dt>Sys::Virt::Domain::DEVICE_MODIFY_LIVE</dt> 
<dd>Modify only the live state of the domain</dd> 
<dt>Sys::Virt::Domain::DEVICE_MODIFY_CONFIG</dt> 
<dd>Modify only the persistent config of the domain</dd> 
<dt>Sys::Virt::Domain::DEVICE_MODIFY_FORCE</dt> 
<dd>Force the device to be modified</dd>
</dl> <h3>MEMORY OPTIONS</h3>
<p>The following constants are used to control memory change operations</p>
<dl> 
<dt>Sys::Virt::Domain::MEM_CURRENT</dt> 
<dd>Modify the current state</dd> 
<dt>Sys::Virt::Domain::MEM_LIVE</dt> 
<dd>Modify only the live state of the domain</dd> 
<dt>Sys::Virt::Domain::MEM_CONFIG</dt> 
<dd>Modify only the persistent config of the domain</dd> 
<dt>Sys::Virt::Domain::MEM_MAXIMUM</dt> 
<dd>Modify the maximum memory value</dd>
</dl> <h3>CONFIG OPTIONS</h3>
<p>The following constants are used to control what configuration a domain update changes</p>
<dl> 
<dt>Sys::Virt::Domain::AFFECT_CURRENT</dt> 
<dd>Modify the current state</dd> 
<dt>Sys::Virt::Domain::AFFECT_LIVE</dt> 
<dd>Modify only the live state of the domain</dd> 
<dt>Sys::Virt::Domain::AFFECT_CONFIG</dt> 
<dd>Modify only the persistent config of the domain</dd>
</dl> <h3>SETVCPU OPTIONS</h3>
<p>The following constants are used to control what setting vCPUs changes.</p>
<dl> 
<dt>Sys::Virt::Domain::SETVCPU_AFFECT_CURRENT</dt> 
<dd>Modify the current state</dd> 
<dt>Sys::Virt::Domain::SETVCPU_AFFECT_LIVE</dt> 
<dd>Modify only the live state of the domain</dd> 
<dt>Sys::Virt::Domain::SETVCPU_AFFECT_CONFIG</dt> 
<dd>Modify only the persistent config of the domain</dd> 
<dt>Sys::Virt::Domain::SETVCPU_ASYNC_UNPLUG</dt> 
<dd>Do not wait for the guest to comply with the request</dd>
</dl> <h3>MIGRATE OPTIONS</h3>
<p>The following constants are used to control how migration is performed</p>
<dl> 
<dt>Sys::Virt::Domain::MIGRATE_LIVE</dt> 
<dd>Migrate the guest without interrupting its execution on the source host.</dd> 
<dt>Sys::Virt::Domain::MIGRATE_PEER2PEER</dt> 
<dd>Manage the migration process over a direct peer-2-peer connection between the source and destination host libvirtd daemons.</dd> 
<dt>Sys::Virt::Domain::MIGRATE_TUNNELLED</dt> 
<dd>Tunnel the migration data over the libvirt daemon connection, rather than the native hypervisor data transport. Requires PEER2PEER flag to be set.</dd> 
<dt>Sys::Virt::Domain::MIGRATE_PERSIST_DEST</dt> 
<dd>Make the domain persistent on the destination host, defining its configuration file upon completion of migration.</dd> 
<dt>Sys::Virt::Domain::MIGRATE_UNDEFINE_SOURCE</dt> 
<dd>Remove the domain's persistent configuration after migration completes successfully.</dd> 
<dt>Sys::Virt::Domain::MIGRATE_PAUSED</dt> 
<dd>Do not re-start execution of the guest CPUs on the destination host after migration completes.</dd> 
<dt>Sys::Virt::Domain::MIGRATE_NON_SHARED_DISK</dt> 
<dd>Copy the complete contents of the disk images during migration</dd> 
<dt>Sys::Virt::Domain::MIGRATE_NON_SHARED_INC</dt> 
<dd>Copy the incrementally changed contents of the disk images during migration</dd> 
<dt>Sys::Virt::Domain::MIGRATE_CHANGE_PROTECTION</dt> 
<dd>Do not allow changes to the virtual domain configuration while migration is taking place. This option is automatically implied if doing a peer-2-peer migration.</dd> 
<dt>Sys::Virt::Domain::MIGRATE_UNSAFE</dt> 
<dd>Migrate even if the compatibility check indicates the migration will be unsafe to the guest.</dd> 
<dt>Sys::Virt::Domain::MIGRATE_OFFLINE</dt> 
<dd>Migrate the guest config if the guest is not currently running</dd> 
<dt>Sys::Virt::Domain::MIGRATE_COMPRESSED</dt> 
<dd>Enable compression of the migration data stream</dd> 
<dt>Sys::Virt::Domain::MIGRATE_ABORT_ON_ERROR</dt> 
<dd>Abort if an I/O error occurs on the disk</dd> 
<dt>Sys::Virt::Domain::MIGRATE_AUTO_CONVERGE</dt> 
<dd>Force convergence of the migration operation by throttling guest runtime</dd> 
<dt>Sys::Virt::Domain::MIGRATE_RDMA_PIN_ALL</dt> 
<dd>Pin memory for RDMA transfer</dd> 
<dt>Sys::Virt::Domain::MIGRATE_POSTCOPY</dt> 
<dd>Enable support for post-copy migration</dd> 
<dt>Sys::Virt::Domain::MIGRATE_TLS</dt> 
<dd>Setting this flag will cause the migration to attempt to use the TLS environment configured by the hypervisor in order to perform the migration. If incorrectly configured on either source or destination, the migration will fail.</dd> 
<dt>Sys::Virt::Domain::MIGRATE_PARALLEL</dt> 
<dd>Send memory pages to the destination host through several network connections. See &quot;Sys::Virt::Domain::MIGRATE_PARAM_PARALLEL_*&quot; parameters for configuring the parallel migration.</dd> 
<dt>Sys::Virt::Domain::MIGRATE_NON_SHARED_SYNCHRONOUS_WRITES</dt> 
<dd>Force the guest writes which happen when copying disk images for non-shared storage migration to be synchronously written to the destination. This ensures the storage migration converges for VMs doing heavy I/O on fast local storage and slow mirror.</dd> 
<dt>Sys::Virt::Domain::MIGRATE_POSTCOPY_RESUME</dt> 
<dd>Resume migration which failed in post-copy phase.</dd> 
<dt>Sys::Virt::Domain::MIGRATE_ZEROCOPY</dt> 
<dd>Attempt to avoid copying data. This is a request, not a guarantee and may apply to either one or both directions of data transfer at discretion of the hypervisor implementation.</dd>
</dl> <h3>UNDEFINE CONSTANTS</h3>
<p>The following constants can be used when undefining virtual domain configurations</p>
<dl> 
<dt>Sys::Virt::Domain::UNDEFINE_MANAGED_SAVE</dt> 
<dd>Also remove any managed save image when undefining the virtual domain</dd> 
<dt>Sys::Virt::Domain::UNDEFINE_SNAPSHOTS_METADATA</dt> 
<dd>Also remove any snapshot metadata when undefining the virtual domain.</dd> 
<dt>Sys::Virt::Domain::UNDEFINE_NVRAM</dt> 
<dd>Also remove any NVRAM state file when undefining the virtual domain.</dd> 
<dt>Sys::Virt::Domain::UNDEFINE_KEEP_NVRAM</dt> 
<dd>keep NVRAM state file when undefining the virtual domain.</dd> 
<dt>Sys::Virt::Domain::UNDEFINE_CHECKPOINTS_METADATA</dt> 
<dd>Also remove any checkpoint metadata when undefining the virtual domain.</dd> 
<dt>Sys::Virt::Domain::UNDEFINE_TPM</dt> 
<dd>Also remove any TPM state when undefining the virtual domain.</dd> 
<dt>Sys::Virt::Domain::UNDEFINE_KEEP_TPM</dt> 
<dd>Keep TPM state when undefining the virtual domain.</dd>
</dl> <h3>JOB TYPES</h3>
<p>The following constants describe the different background job types.</p>
<dl> 
<dt>Sys::Virt::Domain::JOB_NONE</dt> 
<dd>No job is active</dd> 
<dt>Sys::Virt::Domain::JOB_BOUNDED</dt> 
<dd>A job with a finite completion time is active</dd> 
<dt>Sys::Virt::Domain::JOB_UNBOUNDED</dt> 
<dd>A job with an unbounded completion time is active</dd> 
<dt>Sys::Virt::Domain::JOB_COMPLETED</dt> 
<dd>The job has finished, but isn't cleaned up</dd> 
<dt>Sys::Virt::Domain::JOB_FAILED</dt> 
<dd>The job has hit an error, but isn't cleaned up</dd> 
<dt>Sys::Virt::Domain::JOB_CANCELLED</dt> 
<dd>The job was aborted at user request, but isn't cleaned up</dd>
</dl> <h3>MEMORY PARAMETERS</h3>
<p>The following constants are useful when getting/setting memory parameters for guests</p>
<dl> 
<dt>Sys::Virt::Domain::MEMORY_HARD_LIMIT</dt> 
<dd>The maximum memory the guest can use.</dd> 
<dt>Sys::Virt::Domain::MEMORY_SOFT_LIMIT</dt> 
<dd>The memory upper limit enforced during memory contention.</dd> 
<dt>Sys::Virt::Domain::MEMORY_MIN_GUARANTEE</dt> 
<dd>The minimum memory guaranteed to be reserved for the guest.</dd> 
<dt>Sys::Virt::Domain::MEMORY_SWAP_HARD_LIMIT</dt> 
<dd>The maximum swap the guest can use.</dd> 
<dt>Sys::Virt::Domain::MEMORY_PARAM_UNLIMITED</dt> 
<dd>The value of an unlimited memory parameter</dd>
</dl> <h3>BLKIO PARAMETERS</h3>
<p>The following parameters control I/O tuning for the domain as a whole</p>
<dl> 
<dt>Sys::Virt::Domain::BLKIO_WEIGHT</dt> 
<dd>The I/O weight parameter</dd> 
<dt>Sys::Virt::Domain::BLKIO_DEVICE_WEIGHT</dt> 
<dd>The per-device I/O weight parameter</dd> 
<dt>Sys::Virt::Domain::BLKIO_DEVICE_READ_BPS</dt> 
<dd>The per-device I/O bytes read per second</dd> 
<dt>Sys::Virt::Domain::BLKIO_DEVICE_READ_IOPS</dt> 
<dd>The per-device I/O operations read per second</dd> 
<dt>Sys::Virt::Domain::BLKIO_DEVICE_WRITE_BPS</dt> 
<dd>The per-device I/O bytes write per second</dd> 
<dt>Sys::Virt::Domain::BLKIO_DEVICE_WRITE_IOPS</dt> 
<dd>The per-device I/O operations write per second</dd>
</dl> <h3>BLKIO TUNING PARAMETERS</h3>
<p>The following parameters control I/O tuning for an individual guest disk.</p>
<dl> 
<dt>Sys::Virt::Domain::BLOCK_IOTUNE_TOTAL_BYTES_SEC</dt> 
<dd>The total bytes processed per second.</dd> 
<dt>Sys::Virt::Domain::BLOCK_IOTUNE_READ_BYTES_SEC</dt> 
<dd>The bytes read per second.</dd> 
<dt>Sys::Virt::Domain::BLOCK_IOTUNE_WRITE_BYTES_SEC</dt> 
<dd>The bytes written per second.</dd> 
<dt>Sys::Virt::Domain::BLOCK_IOTUNE_TOTAL_IOPS_SEC</dt> 
<dd>The total I/O operations processed per second.</dd> 
<dt>Sys::Virt::Domain::BLOCK_IOTUNE_READ_IOPS_SEC</dt> 
<dd>The I/O operations read per second.</dd> 
<dt>Sys::Virt::Domain::BLOCK_IOTUNE_WRITE_IOPS_SEC</dt> 
<dd>The I/O operations written per second.</dd> 
<dt>Sys::Virt::Domain::BLOCK_IOTUNE_TOTAL_BYTES_SEC_MAX</dt> 
<dd>The maximum total bytes processed per second.</dd> 
<dt>Sys::Virt::Domain::BLOCK_IOTUNE_READ_BYTES_SEC_MAX</dt> 
<dd>The maximum bytes read per second.</dd> 
<dt>Sys::Virt::Domain::BLOCK_IOTUNE_WRITE_BYTES_SEC_MAX</dt> 
<dd>The maximum bytes written per second.</dd> 
<dt>Sys::Virt::Domain::BLOCK_IOTUNE_TOTAL_IOPS_SEC_MAX</dt> 
<dd>The maximum total I/O operations processed per second.</dd> 
<dt>Sys::Virt::Domain::BLOCK_IOTUNE_READ_IOPS_SEC_MAX</dt> 
<dd>The maximum I/O operations read per second.</dd> 
<dt>Sys::Virt::Domain::BLOCK_IOTUNE_WRITE_IOPS_SEC_MAX</dt> 
<dd>The maximum I/O operations written per second.</dd> 
<dt>Sys::Virt::Domain::BLOCK_IOTUNE_SIZE_IOPS_SEC</dt> 
<dd>The maximum I/O operations per second</dd> 
<dt>Sys::Virt::Domain::BLOCK_IOTUNE_GROUP_NAME</dt> 
<dd>A string representing a group name to allow sharing of I/O throttling quota between multiple drives</dd> 
<dt>Sys::Virt::Domain::BLOCK_IOTUNE_TOTAL_BYTES_SEC_MAX_LENGTH</dt> 
<dd>The duration in seconds allowed for maximum total bytes processed per second.</dd> 
<dt>Sys::Virt::Domain::BLOCK_IOTUNE_READ_BYTES_SEC_MAX_LENGTH</dt> 
<dd>The duration in seconds allowed for maximum bytes read per second.</dd> 
<dt>Sys::Virt::Domain::BLOCK_IOTUNE_WRITE_BYTES_SEC_MAX_LENGTH</dt> 
<dd>The duration in seconds allowed for maximum bytes written per second.</dd> 
<dt>Sys::Virt::Domain::BLOCK_IOTUNE_TOTAL_IOPS_SEC_MAX_LENGTH</dt> 
<dd>The duration in seconds allowed for maximum total I/O operations processed per second.</dd> 
<dt>Sys::Virt::Domain::BLOCK_IOTUNE_READ_IOPS_SEC_MAX_LENGTH</dt> 
<dd>The duration in seconds allowed for maximum I/O operations read per second.</dd> 
<dt>Sys::Virt::Domain::BLOCK_IOTUNE_WRITE_IOPS_SEC_MAX_LENGTH</dt> 
<dd>The duration in seconds allowed for maximum I/O operations written per second.</dd>
</dl> <h3>SCHEDULER CONSTANTS</h3>
<dl> 
<dt>Sys::Virt::Domain::SCHEDULER_CAP</dt> 
<dd>The VM cap tunable</dd> 
<dt>Sys::Virt::Domain::SCHEDULER_CPU_SHARES</dt> 
<dd>The CPU shares tunable</dd> 
<dt>Sys::Virt::Domain::SCHEDULER_LIMIT</dt> 
<dd>The VM limit tunable</dd> 
<dt>Sys::Virt::Domain::SCHEDULER_RESERVATION</dt> 
<dd>The VM reservation tunable</dd> 
<dt>Sys::Virt::Domain::SCHEDULER_SHARES</dt> 
<dd>The VM shares tunable</dd> 
<dt>Sys::Virt::Domain::SCHEDULER_VCPU_PERIOD</dt> 
<dd>The VCPU period tunable</dd> 
<dt>Sys::Virt::Domain::SCHEDULER_VCPU_QUOTA</dt> 
<dd>The VCPU quota tunable</dd> 
<dt>Sys::Virt::Domain::SCHEDULER_GLOBAL_PERIOD</dt> 
<dd>The VM global period tunable</dd> 
<dt>Sys::Virt::Domain::SCHEDULER_GLOBAL_QUOTA</dt> 
<dd>The VM global quota tunable</dd> 
<dt>Sys::Virt::Domain::SCHEDULER_WEIGHT</dt> 
<dd>The VM weight tunable</dd>
</dl> <h3>NUMA PARAMETERS</h3>
<p>The following constants are useful when getting/setting the guest NUMA memory policy</p>
<dl> 
<dt>Sys::Virt::Domain::NUMA_MODE</dt> 
<dd>The NUMA policy mode</dd> 
<dt>Sys::Virt::Domain::NUMA_NODESET</dt> 
<dd>The NUMA nodeset mask</dd>
</dl>
<p>The following constants are useful when interpreting the &quot;Sys::Virt::Domain::NUMA_MODE&quot; parameter value</p>
<dl> 
<dt>Sys::Virt::Domain::NUMATUNE_MEM_STRICT</dt> 
<dd>Allocation is mandatory from the mask nodes</dd> 
<dt>Sys::Virt::Domain::NUMATUNE_MEM_PREFERRED</dt> 
<dd>Allocation is preferred from the masked nodes</dd> 
<dt>Sys::Virt::Domain::NUMATUNE_MEM_INTERLEAVE</dt> 
<dd>Allocation is interleaved across all masked nodes</dd> 
<dt>Sys::Virt::Domain::NUMATUNE_MEM_RESTRICTIVE</dt> 
<dd>Allocation is determined by the host using the masked nodes.</dd>
</dl> <h3>INTERFACE PARAMETERS</h3>
<p>The following constants are useful when getting/setting the per network interface tunable parameters</p>
<dl> 
<dt>Sys::Virt::Domain::BANDWIDTH_IN_AVERAGE</dt> 
<dd>The average inbound bandwidth</dd> 
<dt>Sys::Virt::Domain::BANDWIDTH_IN_PEAK</dt> 
<dd>The peak inbound bandwidth</dd> 
<dt>Sys::Virt::Domain::BANDWIDTH_IN_BURST</dt> 
<dd>The burstable inbound bandwidth</dd> 
<dt>Sys::Virt::Domain::BANDWIDTH_IN_FLOOR</dt> 
<dd>The minimum inbound bandwidth</dd> 
<dt>Sys::Virt::Domain::BANDWIDTH_OUT_AVERAGE</dt> 
<dd>The average outbound bandwidth</dd> 
<dt>Sys::Virt::Domain::BANDWIDTH_OUT_PEAK</dt> 
<dd>The peak outbound bandwidth</dd> 
<dt>Sys::Virt::Domain::BANDWIDTH_OUT_BURST</dt> 
<dd>The burstable outbound bandwidth</dd>
</dl> <h3>INTERFACE ANNOUNCE PARAMETERS</h3>
<p>The following constants are useful when calling the &quot;Sys::Virt::Domain::announce_interface&quot; function.</p>
<dl> 
<dt>Sys::Virt::Domain::ANNOUNCE_INTERFACE_INITIAL</dt> 
<dd>Initial delay in milliseconds before the first announce packet is sent.</dd> 
<dt>Sys::Virt::Domain::ANNOUNCE_INTERFACE_MAX</dt> 
<dd>Maximum delay in milliseconds between packets.</dd> 
<dt>Sys::Virt::Domain::ANNOUNCE_INTERFACE_ROUNDS</dt> 
<dd>The number of packets to send.</dd> 
<dt>Sys::Virt::Domain::ANNOUNCE_INTERFACE_STEP</dt> 
<dd>Increment added to the delay (in milliseconds) after each packet is sent.</dd>
</dl> <h3>PERF EVENTS</h3>
<p>The following constants defined performance events which can be monitored for a guest</p>
<dl> 
<dt>Sys::Virt::Domain::PERF_PARAM_CMT</dt> 
<dd>The CMT event counter which can be used to measure the usage of cache (bytes) by applications running on the platform. It corresponds to the &quot;perf.cmt&quot; field in the *Stats APIs.</dd> 
<dt>Sys::Virt::Domain::PERF_PARAM_MBML</dt> 
<dd>The MBML event counter which can be used to monitor the amount of data (bytes/s) sent through the memory controller on the socket. It corresponds to the &quot;perf.mbml&quot; field in the *Stats APIs.</dd> 
<dt>Sys::Virt::Domain::PERF_PARAM_MBMT</dt> 
<dd>The MBMT event counter which can be used to monitor total system bandwidth (bytes/s) from one level of cache to another. It corresponds to the &quot;perf.mbmt&quot; field in the *Stats APIs.</dd> 
<dt>Sys::Virt::Domain::PERF_PARAM_CACHE_MISSES</dt> 
<dd>The cache_misses perf event counter which can be used to measure the count of cache misses by applications running on the platform. It corresponds to the &quot;perf.cache_misses&quot; field in the *Stats APIs.</dd> 
<dt>Sys::Virt::Domain::PERF_PARAM_CACHE_REFERENCES</dt> 
<dd>The cache_references perf event counter which can be used to measure the count of cache hits by applications running on the platform. It corresponds to the &quot;perf.cache_references&quot; field in the *Stats APIs.</dd> 
<dt>Sys::Virt::Domain::PERF_PARAM_CPU_CYCLES</dt> 
<dd>The cpu_cycles perf event counter which can be used to measure how many cpu cycles one instruction needs. It corresponds to the &quot;perf.cpu_cycles&quot; field in the *Stats APIs.</dd> 
<dt>Sys::Virt::Domain::PERF_PARAM_INSTRUCTIONS</dt> 
<dd>The instructions perf event counter which can be used to measure the count of instructions by applications running on the platform. It corresponds to the &quot;perf.instructions&quot; field in the *Stats APIs.</dd> 
<dt>Sys::Virt::Domain::PERF_PARAM_BRANCH_INSTRUCTIONS</dt> 
<dd>The branch_instructions perf event counter which can be used to measure the count of instructions by applications running on the platform. It corresponds to the &quot;perf.branch_instructions&quot; field in the *Stats APIs.</dd> 
<dt>Sys::Virt::Domain::PERF_PARAM_BRANCH_MISSES</dt> 
<dd>The branch_misses perf event which can be used to measure the count of branch misses by applications running on the platform. It corresponds to the &quot;perf.branch_misses&quot; field in the *Stats APIs.</dd> 
<dt>Sys::Virt::Domain::PERF_PARAM_BUS_CYCLES</dt> 
<dd>The bus_cycles perf event counter which can be used to measure the count of bus cycles by applications running on the platform. It corresponds to the &quot;perf.bus_cycles&quot; field in the *Stats APIs.</dd> 
<dt>Sys::Virt::Domain::PERF_PARAM_STALLED_CYCLES_FRONTEND</dt> 
<dd>The stalled_cycles_frontend perf event counter which can be used to measure the count of stalled cpu cycles in the frontend of the instruction processor pipeline by applications running on the platform. It corresponds to the &quot;perf.stalled_cycles_frontend&quot; field in the *Stats APIs.</dd> 
<dt>Sys::Virt::Domain::PERF_PARAM_STALLED_CYCLES_BACKEND</dt> 
<dd>The stalled_cycles_backend perf event counter which can be used to measure the count of stalled cpu cycles in the backend of the instruction processor pipeline by application running on the platform. It corresponds to the &quot;perf.stalled_cycles_backend&quot; field in the *Stats APIs.</dd> 
<dt>Sys::Virt::Domain::PERF_PARAM_REF_CPU_CYCLES</dt> 
<dd>The ref_cpu_cycles perf event counter which can be used to measure the count of total cpu cycles not affected by CPU frequency scaling by applications running on the platform. It corresponds to the &quot;perf.ref_cpu_cycles&quot; field in the *Stats APIs.</dd> 
<dt>Sys::Virt::Domain::PERF_PARAM_CPU_CLOCK</dt> 
<dd>The cpu_clock perf event counter which can be used to measure the count of cpu clock time by applications running on the platform. It corresponds to the &quot;perf.cpu_clock&quot; field in the *Stats APIs.</dd> 
<dt>Sys::Virt::Domain::PERF_PARAM_TASK_CLOCK</dt> 
<dd>The task_clock perf event counter which can be used to measure the count of task clock time by applications running on the platform. It corresponds to the &quot;perf.task_clock&quot; field in the *Stats APIs.</dd> 
<dt>Sys::Virt::Domain::PERF_PARAM_PAGE_FAULTS</dt> 
<dd>The page_faults perf event counter which can be used to measure the count of page faults by applications running on the platform. It corresponds to the &quot;perf.page_faults&quot; field in the *Stats APIs.</dd> 
<dt>Sys::Virt::Domain::PERF_PARAM_CONTEXT_SWITCHES</dt> 
<dd>The context_switches perf event counter which can be used to measure the count of context switches by applications running on the platform. It corresponds to the &quot;perf.context_switches&quot; field in the *Stats APIs.</dd> 
<dt>Sys::Virt::Domain::PERF_PARAM_CPU_MIGRATIONS</dt> 
<dd>The cpu_migrations perf event counter which can be used to measure the count of cpu migrations by applications running on the platform. It corresponds to the &quot;perf.cpu_migrations&quot; field in the *Stats APIs.</dd> 
<dt>Sys::Virt::Domain::PERF_PARAM_PAGE_FAULTS_MIN</dt> 
<dd>The page_faults_min perf event counter which can be used to measure the count of minor page faults by applications running on the platform. It corresponds to the &quot;perf.page_faults_min&quot; field in the *Stats APIs.</dd> 
<dt>Sys::Virt::Domain::PERF_PARAM_PAGE_FAULTS_MAJ</dt> 
<dd>The page_faults_maj perf event counter which can be used to measure the count of major page faults by applications running on the platform. It corresponds to the &quot;perf.page_faults_maj&quot; field in the *Stats APIs.</dd> 
<dt>Sys::Virt::Domain::PERF_PARAM_ALIGNMENT_FAULTS</dt> 
<dd>The alignment_faults perf event counter which can be used to measure the count of alignment faults by applications running on the platform. It corresponds to the &quot;perf.alignment_faults&quot; field in the *Stats APIs.</dd> 
<dt>Sys::Virt::Domain::PERF_PARAM_EMULATION_FAULTS</dt> 
<dd>The emulation_faults perf event counter which can be used to measure the count of emulation faults by applications running on the platform. It corresponds to the &quot;perf.emulation_faults&quot; field in the *Stats APIs.</dd>
</dl> <h3>IOTHREAD STATS</h3>
<p>The following constants defined IOThread statistics which can be monitored for a guest</p>
<dl> 
<dt>Sys::Virt::Domain::IOTHREAD_PARAM_POLL_MAX_NS</dt> 
<dd>The maximum polling time that can be used by polling algorithm in ns. The polling time starts at 0 (zero) and is the time spent by the guest to process IOThread data before returning the CPU to the host. The polling time will be dynamically modified over time based on the poll_grow and poll_shrink parameters provided.</dd> 
<dt>Sys::Virt::Domain::IOTHREAD_PARAM_POLL_GROW</dt> 
<dd>This provides a value for the dynamic polling adjustment algorithm to use to grow its polling interval up to the poll_max_ns value.</dd> 
<dt>Sys::Virt::Domain::IOTHREAD_PARAM_POLL_SHRINK</dt> 
<dd>This provides a value for the dynamic polling adjustment algorithm to use to shrink its polling interval when the polling interval exceeds the poll_max_ns value.</dd> 
<dt>Sys::Virt::Domain::IOTHREAD_PARAM_THREAD_POOL_MIN</dt> 
<dd>Sets the lower bound for thread pool size. A value of -1 disables this bound leaving hypervisor use its default value, though this value is not accepted for running domains. Due to internal implementation it's recommended to set lower and upper bounds separately.</dd> 
<dt>Sys::Virt::Domain::IOTHREAD_PARAM_THREAD_POOL_MAX</dt> 
<dd>Sets the upper bound for thread pool size. A value of -1 disables this bound leaving hypervisor use its default value, though this value is not accepted for running domains. Since the upper band has to be equal to or greater than lower bound value of 0 is not accepted. Due to internal implementation it's recommended to set lower and upper bounds separately.</dd>
</dl> <h3>VCPU FLAGS</h3>
<p>The following constants are useful when getting/setting the VCPU count for a guest</p>
<dl> 
<dt>Sys::Virt::Domain::VCPU_LIVE</dt> 
<dd>Flag to request the live value</dd> 
<dt>Sys::Virt::Domain::VCPU_CONFIG</dt> 
<dd>Flag to request the persistent config value</dd> 
<dt>Sys::Virt::Domain::VCPU_CURRENT</dt> 
<dd>Flag to request the current config value</dd> 
<dt>Sys::Virt::Domain::VCPU_MAXIMUM</dt> 
<dd>Flag to request adjustment of the maximum vCPU value</dd> 
<dt>Sys::Virt::Domain::VCPU_GUEST</dt> 
<dd>Flag to request the guest VCPU mask</dd> 
<dt>Sys::Virt::Domain::VCPU_HOTPLUGGABLE</dt> 
<dd>Flag to make vcpus added hot(un)pluggable</dd> 
<dt>Sys::Virt::Domain::VCPU_ASYNC_UNPLUG</dt> 
<dd>Flag to not wait for the guest to comply with unplug request(s)</dd>
</dl> <h3>STATE CHANGE EVENTS</h3>
<p>The following constants allow domain state change events to be interpreted. The events contain both a state change, and a reason.</p>
<dl> 
<dt>Sys::Virt::Domain::EVENT_DEFINED</dt> 
<dd>Indicates that a persistent configuration has been defined for the domain.</dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::EVENT_DEFINED_ADDED</dt> 
<dd>The defined configuration is newly added</dd> 
<dt>Sys::Virt::Domain::EVENT_DEFINED_UPDATED</dt> 
<dd>The defined configuration is an update to an existing configuration</dd> 
<dt>Sys::Virt::Domain::EVENT_DEFINED_RENAMED</dt> 
<dd>The defined configuration is a rename of an existing configuration</dd> 
<dt>Sys::Virt::Domain::EVENT_DEFINED_FROM_SNAPSHOT</dt> 
<dd>The defined configuration was restored from a snapshot</dd>
</dl> 
<dl> 
<dt>Sys::Virt::Domain::EVENT_RESUMED</dt> 
<dd>The domain has resumed execution</dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::EVENT_RESUMED_MIGRATED</dt> 
<dd>The domain resumed because migration has completed. This is emitted on the destination host.</dd> 
<dt>Sys::Virt::Domain::EVENT_RESUMED_UNPAUSED</dt> 
<dd>The domain resumed because the admin unpaused it.</dd> 
<dt>Sys::Virt::Domain::EVENT_RESUMED_FROM_SNAPSHOT</dt> 
<dd>The domain resumed because it was restored from a snapshot</dd> 
<dt>Sys::Virt::Domain::EVENT_RESUMED_POSTCOPY</dt> 
<dd>The domain resumed but post-copy is running in background</dd> 
<dt>Sys::Virt::Domain::EVENT_RESUMED_POSTCOPY_FAILED</dt> 
<dd>The domain is running, but migration failed in post-copy.</dd>
</dl> 
<dl> 
<dt>Sys::Virt::Domain::EVENT_STARTED</dt> 
<dd>The domain has started running</dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::EVENT_STARTED_BOOTED</dt> 
<dd>The domain was booted from shutoff state</dd> 
<dt>Sys::Virt::Domain::EVENT_STARTED_MIGRATED</dt> 
<dd>The domain started due to an incoming migration</dd> 
<dt>Sys::Virt::Domain::EVENT_STARTED_RESTORED</dt> 
<dd>The domain was restored from saved state file</dd> 
<dt>Sys::Virt::Domain::EVENT_STARTED_FROM_SNAPSHOT</dt> 
<dd>The domain was restored from a snapshot</dd> 
<dt>Sys::Virt::Domain::EVENT_STARTED_WAKEUP</dt> 
<dd>The domain was woken up from suspend</dd> 
<dt>Sys::Virt::Domain::EVENT_STARTED_RECREATED</dt> 
<dd>The secure domain started after being recreated for a reboot</dd>
</dl> 
<dl> 
<dt>Sys::Virt::Domain::EVENT_STOPPED</dt> 
<dd>The domain has stopped running</dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::EVENT_STOPPED_CRASHED</dt> 
<dd>The domain stopped because guest operating system has crashed</dd> 
<dt>Sys::Virt::Domain::EVENT_STOPPED_DESTROYED</dt> 
<dd>The domain stopped because administrator issued a destroy command.</dd> 
<dt>Sys::Virt::Domain::EVENT_STOPPED_FAILED</dt> 
<dd>The domain stopped because of a fault in the host virtualization environment.</dd> 
<dt>Sys::Virt::Domain::EVENT_STOPPED_MIGRATED</dt> 
<dd>The domain stopped because it was migrated to another machine.</dd> 
<dt>Sys::Virt::Domain::EVENT_STOPPED_SAVED</dt> 
<dd>The domain was saved to a state file</dd> 
<dt>Sys::Virt::Domain::EVENT_STOPPED_SHUTDOWN</dt> 
<dd>The domain stopped due to graceful shutdown of the guest.</dd> 
<dt>Sys::Virt::Domain::EVENT_STOPPED_FROM_SNAPSHOT</dt> 
<dd>The domain was stopped due to a snapshot</dd> 
<dt>Sys::Virt::Domain::EVENT_STOPPED_RECREATED</dt> 
<dd>The secure domain stopped to be recreated for a reboot</dd>
</dl> 
<dl> 
<dt>Sys::Virt::Domain::EVENT_SHUTDOWN</dt> 
<dd>The domain has shutdown but is not yet stopped</dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::EVENT_SHUTDOWN_FINISHED</dt> 
<dd>The domain finished shutting down</dd> 
<dt>Sys::Virt::Domain::EVENT_SHUTDOWN_HOST</dt> 
<dd>The domain shutdown due to host trigger</dd> 
<dt>Sys::Virt::Domain::EVENT_SHUTDOWN_GUEST</dt> 
<dd>The domain shutdown due to guest trigger</dd>
</dl> 
<dl> 
<dt>Sys::Virt::Domain::EVENT_SUSPENDED</dt> 
<dd>The domain has stopped executing, but still exists</dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::EVENT_SUSPENDED_MIGRATED</dt> 
<dd>The domain has been suspended due to offline migration</dd> 
<dt>Sys::Virt::Domain::EVENT_SUSPENDED_PAUSED</dt> 
<dd>The domain has been suspended due to administrator pause request.</dd> 
<dt>Sys::Virt::Domain::EVENT_SUSPENDED_IOERROR</dt> 
<dd>The domain has been suspended due to a block device I/O error.</dd> 
<dt>Sys::Virt::Domain::EVENT_SUSPENDED_FROM_SNAPSHOT</dt> 
<dd>The domain has been suspended due to resume from snapshot</dd> 
<dt>Sys::Virt::Domain::EVENT_SUSPENDED_WATCHDOG</dt> 
<dd>The domain has been suspended due to the watchdog triggering</dd> 
<dt>Sys::Virt::Domain::EVENT_SUSPENDED_RESTORED</dt> 
<dd>The domain has been suspended due to restore from saved state</dd> 
<dt>Sys::Virt::Domain::EVENT_SUSPENDED_API_ERROR</dt> 
<dd>The domain has been suspended due to an API error</dd> 
<dt>Sys::Virt::Domain::EVENT_SUSPENDED_POSTCOPY</dt> 
<dd>The domain has been suspended for post-copy migration</dd> 
<dt>Sys::Virt::Domain::EVENT_SUSPENDED_POSTCOPY_FAILED</dt> 
<dd>The domain has been suspended due post-copy migration failing</dd> 
<dt>Sys::Virt::Domain::EVENT_SUSPENDED_GUEST_SHUTDOWN</dt> 
<dd>The domain has been suspended after guest os shut-down (a long running job is preserving the VM until completion)</dd>
</dl> 
<dl> 
<dt>Sys::Virt::Domain::EVENT_UNDEFINED</dt> 
<dd>The persistent configuration has gone away</dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::EVENT_UNDEFINED_REMOVED</dt> 
<dd>The domain configuration has gone away due to it being removed by administrator.</dd> 
<dt>Sys::Virt::Domain::EVENT_UNDEFINED_RENAMED</dt> 
<dd>The undefined configuration is a rename of an existing configuration</dd>
</dl> 
<dl> 
<dt>Sys::Virt::Domain::EVENT_PMSUSPENDED</dt> 
<dd>The domain has stopped running</dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::EVENT_PMSUSPENDED_MEMORY</dt> 
<dd>The domain has suspend to RAM.</dd> 
<dt>Sys::Virt::Domain::EVENT_PMSUSPENDED_DISK</dt> 
<dd>The domain has suspend to Disk.</dd>
</dl> 
<dl> 
<dt>Sys::Virt::Domain::EVENT_CRASHED</dt> 
<dd>The domain has crashed</dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::EVENT_CRASHED_PANICKED</dt> 
<dd>The domain has crashed due to a kernel panic</dd> 
<dt>Sys::Virt::Domain::EVENT_CRASHED_CRASHLOADED</dt> 
<dd>The domain has crashed and reloaded itself</dd>
</dl>  <h3>EVENT ID CONSTANTS</h3>
<dl> 
<dt>Sys::Virt::Domain::EVENT_ID_LIFECYCLE</dt> 
<dd>Domain lifecycle events</dd> 
<dt>Sys::Virt::Domain::EVENT_ID_REBOOT</dt> 
<dd>Soft / warm reboot events</dd> 
<dt>Sys::Virt::Domain::EVENT_ID_RTC_CHANGE</dt> 
<dd>RTC clock adjustments</dd> 
<dt>Sys::Virt::Domain::EVENT_ID_IO_ERROR</dt> 
<dd>File IO errors, typically from disks</dd> 
<dt>Sys::Virt::Domain::EVENT_ID_WATCHDOG</dt> 
<dd>Watchdog device triggering</dd> 
<dt>Sys::Virt::Domain::EVENT_ID_GRAPHICS</dt> 
<dd>Graphics client connections.</dd> 
<dt>Sys::Virt::Domain::EVENT_ID_IO_ERROR_REASON</dt> 
<dd>File IO errors, typically from disks, with a root cause</dd> 
<dt>Sys::Virt::Domain::EVENT_ID_CONTROL_ERROR</dt> 
<dd>Errors from the virtualization control channel</dd> 
<dt>Sys::Virt::Domain::EVENT_ID_BLOCK_JOB</dt> 
<dd>Completion status of asynchronous block jobs, identified by source file name.</dd> 
<dt>Sys::Virt::Domain::EVENT_ID_BLOCK_JOB_2</dt> 
<dd>Completion status of asynchronous block jobs, identified by target device name.</dd> 
<dt>Sys::Virt::Domain::EVENT_ID_DISK_CHANGE</dt> 
<dd>Changes in disk media</dd> 
<dt>Sys::Virt::Domain::EVENT_ID_TRAY_CHANGE</dt> 
<dd>CDROM media tray state</dd> 
<dt>Sys::Virt::Domain::EVENT_ID_PMSUSPEND</dt> 
<dd>Power management initiated suspend to RAM</dd> 
<dt>Sys::Virt::Domain::EVENT_ID_PMSUSPEND_DISK</dt> 
<dd>Power management initiated suspend to Disk</dd> 
<dt>Sys::Virt::Domain::EVENT_ID_PMWAKEUP</dt> 
<dd>Power management initiated wakeup</dd> 
<dt>Sys::Virt::Domain::EVENT_ID_BALLOON_CHANGE</dt> 
<dd>Balloon target changes</dd> 
<dt>Sys::Virt::Domain::EVENT_ID_DEVICE_ADDED</dt> 
<dd>Asynchronous guest device addition</dd> 
<dt>Sys::Virt::Domain::EVENT_ID_DEVICE_REMOVED</dt> 
<dd>Asynchronous guest device removal</dd> 
<dt>Sys::Virt::Domain::EVENT_ID_TUNABLE</dt> 
<dd>Changes of any domain tuning parameters. The callback will be provided with a hash listing all changed parameters. The later DOMAIN TUNABLE constants can be useful when accessing the hash keys</dd> 
<dt>Sys::Virt::Domain::EVENT_ID_AGENT_LIFECYCLE</dt> 
<dd>Domain guest agent lifecycle events. The &quot;state&quot; parameter to the callback will match one of the constants</dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::EVENT_AGENT_LIFECYCLE_STATE_CONNECTED</dt> 
<dd>The agent is now connected</dd> 
<dt>Sys::Virt::Domain::EVENT_AGENT_LIFECYCLE_STATE_DISCONNECTED</dt> 
<dd>The agent is now disconnected</dd>
</dl> <p>The second parameter, &quot;reason&quot;, matches one of the following constants</p>
<dl> 
<dt>Sys::Virt::Domain::EVENT_AGENT_LIFECYCLE_REASON_UNKNOWN</dt> 
<dd>The reason is unknown</dd> 
<dt>Sys::Virt::Domain::EVENT_AGENT_LIFECYCLE_REASON_DOMAIN_STARTED</dt> 
<dd>The domain was initially booted</dd> 
<dt>Sys::Virt::Domain::EVENT_AGENT_LIFECYCLE_REASON_CHANNEL</dt> 
<dd>The channel on a running guest changed state</dd>
</dl> 
<dl> 
<dt>Sys::Virt::Domain::EVENT_ID_MIGRATION_ITERATION</dt> 
<dd>Domain migration progress iteration. The &quot;iteration&quot; parameter to the callback will specify the number of iterations migration has made over guest RAM.</dd> 
<dt>Sys::Virt::Domain::EVENT_ID_JOB_COMPLETED</dt> 
<dd>Domain background job completion notification. The callback provides a hash containing the job stats. The keys in the hash are the same as those used with the Sys::Virt::Domain::get_job_stats() method.</dd> 
<dt>Sys::Virt::Domain::EVENT_ID_DEVICE_REMOVAL_FAILED</dt> 
<dd>Guest device removal has failed.</dd> 
<dt>Sys::Virt::Domain::EVENT_ID_METADATA_CHANGE</dt> 
<dd>The domain metadata has changed</dd> 
<dt>Sys::Virt::Domain::EVENT_ID_BLOCK_THRESHOLD</dt> 
<dd>The event occurs when the hypervisor detects that the given storage element was written beyond the point specified by threshold. The event is useful for thin-provisioned storage.</dd> 
<dt>Sys::Virt::Domain::EVENT_ID_MEMORY_FAILURE</dt> 
<dd>The event occurs when the hypervisor detects hardware memory corruption.</dd> 
<dt>Sys::Virt::Domain::EVENT_ID_MEMORY_DEVICE_SIZE_CHANGE</dt> 
<dd>The event occurs when the guest accepts a request to change the memory device size.</dd> 
<dt>Sys::Virt::Domain::EVENT_ID_NIC_MAC_CHANGE</dt> 
<dd>The event occurs when the guest changes MAC address on one of its virtual network interfaces.</dd> 
<dt>Sys::Virt::Domain::EVENT_ID_VCPU_REMOVED</dt> 
<dd>This event occurs when a vCPU is removed from the domain.</dd> 
<dt>Sys::Virt::Domain::EVENT_ID_CHANNEL_LIFECYCLE</dt> 
<dd>Domain channel lifecycle events. The &quot;state&quot; parameter to the callback will match one of the constants</dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::EVENT_CHANNEL_LIFECYCLE_STATE_CONNECTED</dt> 
<dd>The channel is now connected</dd> 
<dt>Sys::Virt::Domain::EVENT_CHANNEL_LIFECYCLE_STATE_DISCONNECTED</dt> 
<dd>The channel is now disconnected</dd>
</dl> <p>The second parameter, &quot;reason&quot;, matches one of the following constants</p>
<dl> 
<dt>Sys::Virt::Domain::EVENT_CHANNEL_LIFECYCLE_REASON_UNKNOWN</dt> 
<dd>The reason is unknown</dd> 
<dt>Sys::Virt::Domain::EVENT_CHANNEL_LIFECYCLE_REASON_DOMAIN_STARTED</dt> 
<dd>The domain was initially booted</dd> 
<dt>Sys::Virt::Domain::EVENT_CHANNEL_LIFECYCLE_REASON_CHANNEL</dt> 
<dd>The channel on a running guest changed state</dd>
</dl>  <h3>IO ERROR EVENT CONSTANTS</h3>
<p>These constants describe what action was taken due to the IO error.</p>
<dl> 
<dt>Sys::Virt::Domain::EVENT_IO_ERROR_NONE</dt> 
<dd>No action was taken, the error was ignored &amp; reported as success to guest</dd> 
<dt>Sys::Virt::Domain::EVENT_IO_ERROR_PAUSE</dt> 
<dd>The guest is paused since the error occurred</dd> 
<dt>Sys::Virt::Domain::EVENT_IO_ERROR_REPORT</dt> 
<dd>The error has been reported to the guest OS</dd>
</dl> <h3>WATCHDOG EVENT CONSTANTS</h3>
<p>These constants describe what action was taken due to the watchdog firing</p>
<dl> 
<dt>Sys::Virt::Domain::EVENT_WATCHDOG_NONE</dt> 
<dd>No action was taken, the watchdog was ignored</dd> 
<dt>Sys::Virt::Domain::EVENT_WATCHDOG_PAUSE</dt> 
<dd>The guest is paused since the watchdog fired</dd> 
<dt>Sys::Virt::Domain::EVENT_WATCHDOG_POWEROFF</dt> 
<dd>The guest is powered off after the watchdog fired</dd> 
<dt>Sys::Virt::Domain::EVENT_WATCHDOG_RESET</dt> 
<dd>The guest is reset after the watchdog fired</dd> 
<dt>Sys::Virt::Domain::EVENT_WATCHDOG_SHUTDOWN</dt> 
<dd>The guest attempted to gracefully shutdown after the watchdog fired</dd> 
<dt>Sys::Virt::Domain::EVENT_WATCHDOG_DEBUG</dt> 
<dd>No action was taken, the watchdog was logged</dd> 
<dt>Sys::Virt::Domain::EVENT_WATCHDOG_INJECTNMI</dt> 
<dd>An NMI was injected into the guest after the watchdog fired</dd>
</dl> <h3>GRAPHICS EVENT PHASE CONSTANTS</h3>
<p>These constants describe the phase of the graphics connection</p>
<dl> 
<dt>Sys::Virt::Domain::EVENT_GRAPHICS_CONNECT</dt> 
<dd>The initial client connection</dd> 
<dt>Sys::Virt::Domain::EVENT_GRAPHICS_INITIALIZE</dt> 
<dd>The client has been authenticated &amp; the connection is running</dd> 
<dt>Sys::Virt::Domain::EVENT_GRAPHICS_DISCONNECT</dt> 
<dd>The client has disconnected</dd>
</dl> <h3>GRAPHICS EVENT ADDRESS CONSTANTS</h3>
<p>These constants describe the format of the address</p>
<dl> 
<dt>Sys::Virt::Domain::EVENT_GRAPHICS_ADDRESS_IPV4</dt> 
<dd>An IPv4 address</dd> 
<dt>Sys::Virt::Domain::EVENT_GRAPHICS_ADDRESS_IPV6</dt> 
<dd>An IPv6 address</dd> 
<dt>Sys::Virt::Domain::EVENT_GRAPHICS_ADDRESS_UNIX</dt> 
<dd>An UNIX socket path address</dd>
</dl> <h3>DISK CHANGE EVENT CONSTANTS</h3>
<p>These constants describe the reason for a disk change event</p>
<dl> 
<dt>Sys::Virt::Domain::EVENT_DISK_CHANGE_MISSING_ON_START</dt> 
<dd>The disk media was cleared, as its source was missing when attempting to start the guest</dd> 
<dt>Sys::Virt::Domain::EVENT_DISK_DROP_MISSING_ON_START</dt> 
<dd>The disk device was dropped, as its source was missing when attempting to start the guest</dd>
</dl> <h3>TRAY CHANGE CONSTANTS</h3>
<p>These constants describe the reason for a tray change event</p>
<dl> 
<dt>Sys::Virt::Domain::EVENT_TRAY_CHANGE_CLOSE</dt> 
<dd>The tray was closed</dd> 
<dt>Sys::Virt::Domain::EVENT_TRAY_CHANGE_OPEN</dt> 
<dd>The tray was opened</dd>
</dl> <h3>DOMAIN BLOCK JOB TYPE CONSTANTS</h3>
<p>The following constants identify the different types of domain block jobs</p>
<dl> 
<dt>Sys::Virt::Domain::BLOCK_JOB_TYPE_UNKNOWN</dt> 
<dd>An unknown block job type</dd> 
<dt>Sys::Virt::Domain::BLOCK_JOB_TYPE_PULL</dt> 
<dd>The block pull job type</dd> 
<dt>Sys::Virt::Domain::BLOCK_JOB_TYPE_COPY</dt> 
<dd>The block copy job type</dd> 
<dt>Sys::Virt::Domain::BLOCK_JOB_TYPE_COMMIT</dt> 
<dd>The block commit job type</dd> 
<dt>Sys::Virt::Domain::BLOCK_JOB_TYPE_ACTIVE_COMMIT</dt> 
<dd>The block active commit job type</dd> 
<dt>Sys::Virt::Domain::BLOCK_JOB_TYPE_BACKUP</dt> 
<dd>The block backup job type</dd>
</dl> <h3>DOMAIN BLOCK JOB COMPLETION CONSTANTS</h3>
<p>The following constants can be used to determine the completion status of a block job</p>
<dl> 
<dt>Sys::Virt::Domain::BLOCK_JOB_COMPLETED</dt> 
<dd>A successfully completed block job</dd> 
<dt>Sys::Virt::Domain::BLOCK_JOB_FAILED</dt> 
<dd>An unsuccessful block job</dd> 
<dt>Sys::Virt::Domain::BLOCK_JOB_CANCELED</dt> 
<dd>A block job canceled by the user</dd> 
<dt>Sys::Virt::Domain::BLOCK_JOB_READY</dt> 
<dd>A block job is running</dd>
</dl> <h3>DOMAIN BLOCK REBASE CONSTANTS</h3>
<p>The following constants are useful when rebasing block devices</p>
<dl> 
<dt>Sys::Virt::Domain::BLOCK_REBASE_SHALLOW</dt> 
<dd>Limit copy to top of source backing chain</dd> 
<dt>Sys::Virt::Domain::BLOCK_REBASE_REUSE_EXT</dt> 
<dd>Reuse existing external file for copy</dd> 
<dt>Sys::Virt::Domain::BLOCK_REBASE_COPY_RAW</dt> 
<dd>Make destination file raw</dd> 
<dt>Sys::Virt::Domain::BLOCK_REBASE_COPY</dt> 
<dd>Start a copy job</dd> 
<dt>Sys::Virt::Domain::BLOCK_REBASE_COPY_DEV</dt> 
<dd>Treat destination as a block device instead of file</dd> 
<dt>Sys::Virt::Domain::BLOCK_REBASE_RELATIVE</dt> 
<dd>Keep backing chain referenced using relative names</dd>
</dl> <h3>DOMAIN BLOCK COPY CONSTANTS</h3>
<p>The following constants are useful when copying block devices</p>
<dl> 
<dt>Sys::Virt::Domain::BLOCK_COPY_SHALLOW</dt> 
<dd>Limit copy to top of source backing chain</dd> 
<dt>Sys::Virt::Domain::BLOCK_COPY_REUSE_EXT</dt> 
<dd>Reuse existing external file for copy</dd> 
<dt>Sys::Virt::Domain::BLOCK_COPY_TRANSIENT_JOB</dt> 
<dd>Don't force usage of recoverable job for the copy operation</dd> 
<dt>Sys::Virt::Domain::BLOCK_COPY_SYNCHRONOUS_WRITES</dt> 
<dd>Force the copy job to synchronously propagate guest writes into the destination image, so that the copy is guaranteed to converge</dd> 
<dt>Sys::Virt::Domain::BLOCK_COPY_TARGET_ZEROED</dt> 
<dd>The target image is guaranteed to be pre-zeroed so all reads will return zeros.</dd>
</dl> <h3>DOMAIN BLOCK JOB ABORT CONSTANTS</h3>
<p>The following constants are useful when aborting job copy jobs</p>
<dl> 
<dt>Sys::Virt::Domain::BLOCK_JOB_ABORT_ASYNC</dt> 
<dd>Request only, do not wait for completion</dd> 
<dt>Sys::Virt::Domain::BLOCK_JOB_ABORT_PIVOT</dt> 
<dd>Pivot to mirror when ending a copy job</dd>
</dl> <h3>DOMAIN BLOCK COMMIT JOB CONSTANTS</h3>
<p>The following constants are useful with block commit job types</p>
<dl> 
<dt>Sys::Virt::Domain::BLOCK_COMMIT_DELETE</dt> 
<dd>Delete any files that are invalid after commit</dd> 
<dt>Sys::Virt::Domain::BLOCK_COMMIT_SHALLOW</dt> 
<dd>NULL base means next backing file, not whole chain</dd> 
<dt>Sys::Virt::Domain::BLOCK_COMMIT_ACTIVE</dt> 
<dd>Allow two phase commit when top is active layer</dd> 
<dt>Sys::Virt::Domain::BLOCK_COMMIT_RELATIVE</dt> 
<dd>Keep backing chain referenced using relative names</dd>
</dl> <h3>DOMAIN SAVE / RESTORE FLAG CONSTANTS</h3>
<p>The following constants can be used when saving or restoring virtual machines</p>
<dl> 
<dt>Sys::Virt::Domain::SAVE_BYPASS_CACHE</dt> 
<dd>Do not use OS I/O cache when saving state.</dd> 
<dt>Sys::Virt::Domain::SAVE_PAUSED</dt> 
<dd>Mark the saved state as paused to prevent the guest CPUs starting upon restore.</dd> 
<dt>Sys::Virt::Domain::SAVE_RUNNING</dt> 
<dd>Mark the saved state as running to allow the guest CPUs to start upon restore.</dd> 
<dt>Sys::Virt::Domain::SAVE_RESET_NVRAM</dt> 
<dd>Reset the firmware NVRAM state from its original template</dd>
</dl> <h3>SAVE / RESTORE PARAMETER CONSTANTS</h3>
<dl> 
<dt>Sys::Virt::Domain::SAVE_PARAM_FILE</dt> 
<dd>Specify the save state file to save to or restore from.</dd> 
<dt>Sys::Virt::Domain::SAVE_PARAM_DXML</dt> 
<dd>Used to adjust guest xml on restore, e.g. to alter a device while domain is stopped.</dd> 
<dt>Sys::Virt::Domain::SAVE_PARAM_IMAGE_FORMAT</dt> 
<dd>Specify the save state image format. This can be one of the following constant values</dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::SAVE_PARAM_IMAGE_FORMAT_RAW</dt> 
<dd>Uncompressed raw image</dd> 
<dt>Sys::Virt::Domain::SAVE_PARAM_IMAGE_FORMAT_GZIP</dt> 
<dd>Image compressed with gzip</dd> 
<dt>Sys::Virt::Domain::SAVE_PARAM_IMAGE_FORMAT_BZIP2</dt> 
<dd>Image compressed with bzip2</dd> 
<dt>Sys::Virt::Domain::SAVE_PARAM_IMAGE_FORMAT_XZ</dt> 
<dd>Image compressed with xz</dd> 
<dt>Sys::Virt::Domain::SAVE_PARAM_IMAGE_FORMAT_LZOP</dt> 
<dd>Image compressed with lzop</dd> 
<dt>Sys::Virt::Domain::SAVE_PARAM_IMAGE_FORMAT_ZSTD</dt> 
<dd>Image compressed with zstd</dd> 
<dt>Sys::Virt::Domain::SAVE_PARAM_IMAGE_FORMAT_SPARSE</dt> 
<dd>Uncompressed sparse image</dd>
</dl> 
<dl> 
<dt>Sys::Virt::Domain::SAVE_PARAM_PARALLEL_CHANNELS</dt> 
<dd>Specify the number of IO channels to use during parallel save or restore.</dd>
</dl> <h3>DOMAIN CORE DUMP CONSTANTS</h3>
<p>The following constants can be used when triggering domain core dumps</p>
<dl> 
<dt>Sys::Virt::Domain::DUMP_LIVE</dt> 
<dd>Do not pause execution while dumping the guest</dd> 
<dt>Sys::Virt::Domain::DUMP_CRASH</dt> 
<dd>Crash the guest after completing the core dump</dd> 
<dt>Sys::Virt::Domain::DUMP_BYPASS_CACHE</dt> 
<dd>Do not use OS I/O cache when writing core dump</dd> 
<dt>Sys::Virt::Domain::DUMP_RESET</dt> 
<dd>Reset the virtual machine after finishing the dump</dd> 
<dt>Sys::Virt::Domain::DUMP_MEMORY_ONLY</dt> 
<dd>Only include guest RAM in the dump, not the device state</dd>
</dl> <h3>DESTROY CONSTANTS</h3>
<p>The following constants are useful when terminating guests using the &quot;destroy&quot; API.</p>
<dl> 
<dt>Sys::Virt::Domain::DESTROY_DEFAULT</dt> 
<dd>Destroy the guest using the default approach</dd> 
<dt>Sys::Virt::Domain::DESTROY_GRACEFUL</dt> 
<dd>Destroy the guest in a graceful manner</dd> 
<dt>Sys::Virt::Domain::DESTROY_REMOVE_LOGS</dt> 
<dd>Delete log files associated with the guest</dd>
</dl> <h3>SHUTDOWN CONSTANTS</h3>
<p>The following constants are useful when requesting that a guest terminate using the &quot;shutdown&quot; API</p>
<dl> 
<dt>Sys::Virt::Domain::SHUTDOWN_DEFAULT</dt> 
<dd>Shutdown using the hypervisor's default mechanism</dd> 
<dt>Sys::Virt::Domain::SHUTDOWN_GUEST_AGENT</dt> 
<dd>Shutdown by issuing a command to a guest agent</dd> 
<dt>Sys::Virt::Domain::SHUTDOWN_ACPI_POWER_BTN</dt> 
<dd>Shutdown by injecting an ACPI power button press</dd> 
<dt>Sys::Virt::Domain::SHUTDOWN_INITCTL</dt> 
<dd>Shutdown by talking to initctl (containers only)</dd> 
<dt>Sys::Virt::Domain::SHUTDOWN_SIGNAL</dt> 
<dd>Shutdown by sending SIGTERM to the init process</dd> 
<dt>Sys::Virt::Domain::SHUTDOWN_PARAVIRT</dt> 
<dd>Shutdown by issuing a paravirt power control command</dd>
</dl> <h3>REBOOT CONSTANTS</h3>
<p>The following constants are useful when requesting that a guest terminate using the &quot;reboot&quot; API</p>
<dl> 
<dt>Sys::Virt::Domain::REBOOT_DEFAULT</dt> 
<dd>Reboot using the hypervisor's default mechanism</dd> 
<dt>Sys::Virt::Domain::REBOOT_GUEST_AGENT</dt> 
<dd>Reboot by issuing a command to a guest agent</dd> 
<dt>Sys::Virt::Domain::REBOOT_ACPI_POWER_BTN</dt> 
<dd>Reboot by injecting an ACPI power button press</dd> 
<dt>Sys::Virt::Domain::REBOOT_INITCTL</dt> 
<dd>Reboot by talking to initctl (containers only)</dd> 
<dt>Sys::Virt::Domain::REBOOT_SIGNAL</dt> 
<dd>Reboot by sending SIGHUP to the init process</dd> 
<dt>Sys::Virt::Domain::REBOOT_PARAVIRT</dt> 
<dd>Reboot by issuing a paravirt power control command</dd>
</dl> <h3>METADATA CONSTANTS</h3>
<p>The following constants are useful when reading/writing metadata about a guest</p>
<dl> 
<dt>Sys::Virt::Domain::METADATA_TITLE</dt> 
<dd>The short human friendly title of the guest</dd> 
<dt>Sys::Virt::Domain::METADATA_DESCRIPTION</dt> 
<dd>The long free text description of the guest</dd> 
<dt>Sys::Virt::Domain::METADATA_ELEMENT</dt> 
<dd>The structured metadata elements for the guest</dd>
</dl> <h3>DISK ERROR CONSTANTS</h3>
<p>The following constants are useful when interpreting disk error codes</p>
<dl> 
<dt>Sys::Virt::Domain::DISK_ERROR_NONE</dt> 
<dd>No error</dd> 
<dt>Sys::Virt::Domain::DISK_ERROR_NO_SPACE</dt> 
<dd>The host storage has run out of free space</dd> 
<dt>Sys::Virt::Domain::DISK_ERROR_UNSPEC</dt> 
<dd>An unspecified error has occurred.</dd>
</dl> <h3>MEMORY STATISTIC CONSTANTS</h3>
<dl> 
<dt>Sys::Virt::Domain::MEMORY_STAT_SWAP_IN</dt> 
<dd>Swap in</dd> 
<dt>Sys::Virt::Domain::MEMORY_STAT_SWAP_OUT</dt> 
<dd>Swap out</dd> 
<dt>Sys::Virt::Domain::MEMORY_STAT_MINOR_FAULT</dt> 
<dd>Minor faults</dd> 
<dt>Sys::Virt::Domain::MEMORY_STAT_MAJOR_FAULT</dt> 
<dd>Major faults</dd> 
<dt>Sys::Virt::Domain::MEMORY_STAT_RSS</dt> 
<dd>Resident memory</dd> 
<dt>Sys::Virt::Domain::MEMORY_STAT_UNUSED</dt> 
<dd>Unused memory</dd> 
<dt>Sys::Virt::Domain::MEMORY_STAT_AVAILABLE</dt> 
<dd>Available memory</dd> 
<dt>Sys::Virt::Domain::MEMORY_STAT_ACTUAL_BALLOON</dt> 
<dd>Actual balloon limit</dd> 
<dt>Sys::Virt::Domain::MEMORY_STAT_USABLE</dt> 
<dd>Amount of usable memory</dd> 
<dt>Sys::Virt::Domain::MEMORY_STAT_LAST_UPDATE</dt> 
<dd>Time of last stats refresh from guest</dd> 
<dt>Sys::Virt::Domain::MEMORY_STAT_DISK_CACHES</dt> 
<dd>Disk cache size</dd> 
<dt>Sys::Virt::Domain::MEMORY_STAT_HUGETLB_PGALLOC</dt> 
<dd>The amount of successful huge page allocations</dd> 
<dt>Sys::Virt::Domain::MEMORY_STAT_HUGETLB_PGFAIL</dt> 
<dd>The amount of failed huge page allocations</dd>
</dl> <h3>DOMAIN LIST CONSTANTS</h3>
<p>The following constants can be used when listing domains</p>
<dl> 
<dt>Sys::Virt::Domain::LIST_ACTIVE</dt> 
<dd>Only list domains that are currently active (running, or paused)</dd> 
<dt>Sys::Virt::Domain::LIST_AUTOSTART</dt> 
<dd>Only list domains that are set to automatically start on boot</dd> 
<dt>Sys::Virt::Domain::LIST_HAS_SNAPSHOT</dt> 
<dd>Only list domains that have a stored snapshot</dd> 
<dt>Sys::Virt::Domain::LIST_INACTIVE</dt> 
<dd>Only list domains that are currently inactive (shutoff, saved)</dd> 
<dt>Sys::Virt::Domain::LIST_MANAGEDSAVE</dt> 
<dd>Only list domains that have current managed save state</dd> 
<dt>Sys::Virt::Domain::LIST_NO_AUTOSTART</dt> 
<dd>Only list domains that are not set to automatically start on boto</dd> 
<dt>Sys::Virt::Domain::LIST_NO_MANAGEDSAVE</dt> 
<dd>Only list domains that do not have any managed save state</dd> 
<dt>Sys::Virt::Domain::LIST_NO_SNAPSHOT</dt> 
<dd>Only list domains that do not have a stored snapshot</dd> 
<dt>Sys::Virt::Domain::LIST_OTHER</dt> 
<dd>Only list domains that are not running, paused or shutoff</dd> 
<dt>Sys::Virt::Domain::LIST_PAUSED</dt> 
<dd>Only list domains that are paused</dd> 
<dt>Sys::Virt::Domain::LIST_PERSISTENT</dt> 
<dd>Only list domains which have a persistent config</dd> 
<dt>Sys::Virt::Domain::LIST_RUNNING</dt> 
<dd>Only list domains that are currently running</dd> 
<dt>Sys::Virt::Domain::LIST_SHUTOFF</dt> 
<dd>Only list domains that are currently shutoff</dd> 
<dt>Sys::Virt::Domain::LIST_TRANSIENT</dt> 
<dd>Only list domains that do not have a persistent config</dd> 
<dt>Sys::Virt::Domain::LIST_HAS_CHECKPOINT</dt> 
<dd>Only list domains that have a stored checkpoint</dd> 
<dt>Sys::Virt::Domain::LIST_NO_CHECKPOINT</dt> 
<dd>Only list domains that do not have a stored checkpoint</dd>
</dl> <h3>SEND KEY CONSTANTS</h3>
<p>The following constants are to be used with the &quot;send_key&quot; API</p>
<dl> 
<dt>Sys::Virt::Domain::SEND_KEY_MAX_KEYS</dt> 
<dd>The maximum number of keys that can be sent in a single call to &quot;send_key&quot;</dd>
</dl> <h3>BLOCK STATS CONSTANTS</h3>
<p>The following constants provide the names of well known block stats fields</p>
<dl> 
<dt>Sys::Virt::Domain::BLOCK_STATS_ERRS</dt> 
<dd>The number of I/O errors</dd> 
<dt>Sys::Virt::Domain::BLOCK_STATS_FLUSH_REQ</dt> 
<dd>The number of flush requests</dd> 
<dt>Sys::Virt::Domain::BLOCK_STATS_FLUSH_TOTAL_TIMES</dt> 
<dd>The time spent processing flush requests</dd> 
<dt>Sys::Virt::Domain::BLOCK_STATS_READ_BYTES</dt> 
<dd>The amount of data read</dd> 
<dt>Sys::Virt::Domain::BLOCK_STATS_READ_REQ</dt> 
<dd>The number of read requests</dd> 
<dt>Sys::Virt::Domain::BLOCK_STATS_READ_TOTAL_TIMES</dt> 
<dd>The time spent processing read requests</dd> 
<dt>Sys::Virt::Domain::BLOCK_STATS_WRITE_BYTES</dt> 
<dd>The amount of data written</dd> 
<dt>Sys::Virt::Domain::BLOCK_STATS_WRITE_REQ</dt> 
<dd>The number of write requests</dd> 
<dt>Sys::Virt::Domain::BLOCK_STATS_WRITE_TOTAL_TIMES</dt> 
<dd>The time spent processing write requests</dd>
</dl> <h3>CPU STATS CONSTANTS</h3>
<p>The following constants provide the names of well known cpu stats fields</p>
<dl> 
<dt>Sys::Virt::Domain::CPU_STATS_CPUTIME</dt> 
<dd>The total CPU time, including both hypervisor and vCPU time.</dd> 
<dt>Sys::Virt::Domain::CPU_STATS_USERTIME</dt> 
<dd>THe total time in kernel</dd> 
<dt>Sys::Virt::Domain::CPU_STATS_SYSTEMTIME</dt> 
<dd>The total time in userspace</dd> 
<dt>Sys::Virt::Domain::CPU_STATS_VCPUTIME</dt> 
<dd>The total vCPU time.</dd>
</dl> <h3>CPU STATS CONSTANTS</h3>
<p>The following constants provide the names of well known schedular parameters</p>
<dl> 
<dt>Sys::Virt::SCHEDULER_EMULATOR_PERIOD</dt> 
<dd>The duration of the time period for scheduling the emulator</dd> 
<dt>Sys::Virt::SCHEDULER_EMULATOR_QUOTA</dt> 
<dd>The quota for the emulator in one schedular time period</dd> 
<dt>Sys::Virt::SCHEDULER_IOTHREAD_PERIOD</dt> 
<dd>The duration of the time period for scheduling the iothread</dd> 
<dt>Sys::Virt::SCHEDULER_IOTHREAD_QUOTA</dt> 
<dd>The quota for the iothread in one schedular time period</dd>
</dl> <h3>DOMAIN STATS FLAG CONSTANTS</h3>
<p>The following constants are used as flags when requesting bulk domain stats from &quot;Sys::Virt::get_all_domain_stats&quot;.</p>
<dl> 
<dt>Sys::Virt::Domain::GET_ALL_STATS_ACTIVE</dt> 
<dd>Include stats for active domains</dd> 
<dt>Sys::Virt::Domain::GET_ALL_STATS_INACTIVE</dt> 
<dd>Include stats for inactive domains</dd> 
<dt>Sys::Virt::Domain::GET_ALL_STATS_OTHER</dt> 
<dd>Include stats for other domains</dd> 
<dt>Sys::Virt::Domain::GET_ALL_STATS_PAUSED</dt> 
<dd>Include stats for paused domains</dd> 
<dt>Sys::Virt::Domain::GET_ALL_STATS_PERSISTENT</dt> 
<dd>Include stats for persistent domains</dd> 
<dt>Sys::Virt::Domain::GET_ALL_STATS_RUNNING</dt> 
<dd>Include stats for running domains</dd> 
<dt>Sys::Virt::Domain::GET_ALL_STATS_SHUTOFF</dt> 
<dd>Include stats for shutoff domains</dd> 
<dt>Sys::Virt::Domain::GET_ALL_STATS_TRANSIENT</dt> 
<dd>Include stats for transient domains</dd> 
<dt>Sys::Virt::Domain::GET_ALL_STATS_ENFORCE_STATS</dt> 
<dd>Require that all requested stats fields are returned</dd> 
<dt>Sys::Virt::Domain::GET_ALL_STATS_BACKING</dt> 
<dd>Get stats for image backing files too</dd> 
<dt>Sys::Virt::Domain::GET_ALL_STATS_NOWAIT</dt> 
<dd>Skip stats if they can't be acquired without waiting</dd>
</dl> <h3>DOMAIN STATS FIELD CONSTANTS</h3>
<p>The following constants are used to control which fields are returned for stats queries.</p>
<dl> 
<dt>Sys::Virt::Domain::STATS_BALLOON</dt> 
<dd>Balloon statistics. <p>The following keys will be used for the returned parameters</p> </dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::STATS_BALLOON_CURRENT</dt> 
<dd>The memory in kiB currently used as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BALLOON_MAXIMUM</dt> 
<dd>The maximum memory in kiB allowed as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BALLOON_SWAP_IN</dt> 
<dd>The amount of data read from swap space (in KiB) as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BALLOON_SWAP_OUT</dt> 
<dd>The amount of memory written out to swap space (in KiB) as unsigned long</dd> 
<dt>Sys::Virt::Domain::STATS_BALLOON_MAJOR_FAULT</dt> 
<dd>The number of page faults when disk IO was required as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BALLOON_MINOR_FAULT</dt> 
<dd>The number of other page faults as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BALLOON_UNUSED</dt> 
<dd>The amount of memory left unused by the system (in KiB) as unsigned long</dd> 
<dt>Sys::Virt::Domain::STATS_BALLOON_AVAILABLE</dt> 
<dd>The amount of usable memory as seen by the domain (in KiB) as unsigned long</dd> 
<dt>Sys::Virt::Domain::STATS_BALLOON_RSS</dt> 
<dd>Resident Set Size of running domain's process (in KiB) as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BALLOON_USABLE</dt> 
<dd>The amount of memory which can be reclaimed by balloon without causing host swapping (in KiB) as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BALLOON_LAST_UPDATE</dt> 
<dd>Timestamp of the last update of statistics (in seconds) as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BALLOON_DISK_CACHES</dt> 
<dd>The amount of memory that can be reclaimed without additional I/O, typically disk (in KiB) as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BALLOON_HUGETLB_PGALLOC</dt> 
<dd>The number of successful huge page allocations from inside the domain via virtio balloon as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BALLOON_HUGETLB_PGFAIL</dt> 
<dd>The number of failed huge page allocations from inside the domain via virtio balloon as unsigned long long.</dd>
</dl> 
<dl> 
<dt>Sys::Virt::Domain::STATS_BLOCK</dt> 
<dd>Block device info. <p>The following keys will be used for the returned parameters</p> </dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::STATS_BLOCK_COUNT</dt> 
<dd>Number of block devices in the subsequent list, as unsigned int.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_PREFIX</dt> 
<dd>The parameter name prefix to access each disk entry. Concatenate the prefix, the entry number formatted as an unsigned integer and one of the block suffix parameters to form a complete parameter name.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_NAME</dt> 
<dd>Name of the block device as string. Matches the target name (vda/sda/hda) of the block device. If the backing chain is listed, this name is the same for all host resources tied to the same guest device.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_BACKINGINDEX</dt> 
<dd>The &lt;backingStore&gt; index as unsigned int, only used when backing images are listed.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_PATH</dt> 
<dd>Source of the block device as a string, if it is a file or block device (omitted for network sources and drives with no media inserted).</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_RD_REQS</dt> 
<dd>Number of read requests as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_RD_BYTES</dt> 
<dd>Number of read bytes as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_RD_TIMES</dt> 
<dd>Total time (ns) spent on reads as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_WR_REQS</dt> 
<dd>Number of write requests as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_WR_BYTES</dt> 
<dd>Number of written bytes as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_WR_TIMES</dt> 
<dd>Total time (ns) spent on writes as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_FL_REQS</dt> 
<dd>Total flush requests as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_FL_TIMES</dt> 
<dd>Total time (ns) spent on cache flushing as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_ERRORS</dt> 
<dd>Xen only: the 'oo_req' value as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_ALLOCATION</dt> 
<dd>Offset of the highest written sector as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_CAPACITY</dt> 
<dd>Logical size in bytes of the block device backing image as unsigned long</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_PHYSICAL</dt> 
<dd>Physical size in bytes of the container of the backing image as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_THRESHOLD</dt> 
<dd>Current threshold for delivering the VIR_DOMAIN_EVENT_ID_BLOCK_THRESHOLD event in bytes as unsigned long long. See virDomainSetBlockThreshold.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_LIMITS_DISCARD_ALIGNMENT</dt> 
<dd>Alignment for discard requests in bytes, as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_LIMITS_DISCARD_MAX</dt> 
<dd>Alignment for discard requests in bytes, as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_LIMITS_IOV_HW_MAX</dt> 
<dd>Maximal number of scatter/gather elements of requests bypassing kernel IO scheduler, as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_LIMITS_IOV_MAX</dt> 
<dd>Maximum number of scatter/gather elements, as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_LIMITS_MEMORY_ALIGNMENT_MINIMAL</dt> 
<dd>Memory alignment in bytes so that no bounce buffer is needed, as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_LIMITS_MEMORY_ALIGNMENT_OPTIMAL</dt> 
<dd>Memory alignment in bytes that is used for bounce buffers, as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_LIMITS_REQUEST_ALIGNMENT</dt> 
<dd>Alignment requirement, in bytes, for offset/length of I/O requests, as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_LIMITS_TRANSFER_HW_MAX</dt> 
<dd>Maximal hardware transfer length of requests bypassing kernel IO scheduler in bytes, as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_LIMITS_TRANSFER_MAX</dt> 
<dd>Maximal transfer length in bytes, as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_LIMITS_TRANSFER_OPTIMAL</dt> 
<dd>Optimal transfer length in bytes, as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_LIMITS_WRITE_ZEROES_ALIGNMENT</dt> 
<dd>Optimal alignment for write_zeroes requests in bytes, as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_LIMITS_WRITE_ZEROES_MAX</dt> 
<dd>Maximum number of bytes that can be zeroed out at once, as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_TIMED_GROUP_COUNT</dt> 
<dd>Number of groups of statistics accounted in a configured time intervals as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_TIMED_GROUP_PREFIX</dt> 
<dd>The parameter name prefix to access each group of timed stats. Concatenate the prefix, the entry number formatted as an unsigned integer and one of the timed group suffix parameters to form a complete paramter name.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_TIMED_GROUP_SUFFIX_FLUSH_LATENCY_AVG</dt> 
<dd>Average latency of flush operations in the defined interval, in nanoseconds as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_TIMED_GROUP_SUFFIX_FLUSH_LATENCY_MAX</dt> 
<dd>Maximum latency of flush operations in the defined interval, in nanoseconds as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_TIMED_GROUP_SUFFIX_FLUSH_LATENCY_MIN</dt> 
<dd>Minimum latency of flush operations in the defined interval, in nanoseconds as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_TIMED_GROUP_SUFFIX_INTERVAL</dt> 
<dd>The time interval in seconds as unsigned long long for which the statistics in this group were collected.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_TIMED_GROUP_SUFFIX_RD_LATENCY_AVG</dt> 
<dd>Average latency of read operations in the defined interval, in nanoseconds as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_TIMED_GROUP_SUFFIX_RD_LATENCY_MAX</dt> 
<dd>Maximum latency of read operations in the defined interval, in nanoseconds as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_TIMED_GROUP_SUFFIX_RD_LATENCY_MIN</dt> 
<dd>Minimum latency of read operations in the defined interval, in nanoseconds as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_TIMED_GROUP_SUFFIX_RD_QUEUE_DEPTH_AVG</dt> 
<dd>Average number of pending read operations in the defined interval as double.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_TIMED_GROUP_SUFFIX_WR_LATENCY_AVG</dt> 
<dd>Average latency of write operations in the defined interval, in nanoseconds as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_TIMED_GROUP_SUFFIX_WR_LATENCY_MAX</dt> 
<dd>Maximum latency of write operations in the defined interval, in nanoseconds as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_TIMED_GROUP_SUFFIX_WR_LATENCY_MIN</dt> 
<dd>Minimum latency of write operations in the defined interval, in nanoseconds as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_TIMED_GROUP_SUFFIX_WR_QUEUE_DEPTH_AVG</dt> 
<dd>Average number of pending write operations in the defined interval as double.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_TIMED_GROUP_SUFFIX_ZONE_APPEND_LATENCY_AVG</dt> 
<dd>Average latency of zone append operations in the defined interval, in nanoseconds as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_TIMED_GROUP_SUFFIX_ZONE_APPEND_LATENCY_MAX</dt> 
<dd>Maximum latency of zone append operations in the defined interval, in nanoseconds as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_TIMED_GROUP_SUFFIX_ZONE_APPEND_LATENCY_MIN</dt> 
<dd>Minimum latency of zone append operations in the defined interval, in nanoseconds as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_TIMED_GROUP_SUFFIX_ZONE_APPEND_QUEUE_DEPTH_AVG</dt> 
<dd>Average number of pending zone append operations in the defined interval as double.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_LATENCY_HISTOGRAM_FLUSH_PREFIX</dt> 
<dd>The parameter name prefix to access 'flush' latency histograms.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_LATENCY_HISTOGRAM_READ_PREFIX</dt> 
<dd>The parameter name prefix to access 'read' latency histograms.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_LATENCY_HISTOGRAM_WRITE_PREFIX</dt> 
<dd>The parameter name prefix to access 'write' latency histograms.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_LATENCY_HISTOGRAM_ZONE_APPEND_PREFIX</dt> 
<dd>The parameter name prefix to access 'zone_append' latency histograms.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_LATENCY_HISTOGRAM_SUFFIX_BIN_COUNT</dt> 
<dd>The parameter name suffix to access number of bins in the histogram stats.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_LATENCY_HISTOGRAM_SUFFIX_BIN_PREFIX</dt> 
<dd>The parameter name suffix to access a latency histogram bin.</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_LATENCY_HISTOGRAM_SUFFIX_BIN_SUFFIX_START</dt> 
<dd>Start of the current latency histogram bin in nanoseconds</dd> 
<dt>Sys::Virt::Domain::STATS_BLOCK_SUFFIX_LATENCY_HISTOGRAM_SUFFIX_BIN_SUFFIX_VALUE</dt> 
<dd>Current value of the number of occurences of the latency within this bin</dd>
</dl> 
<dl> 
<dt>Sys::Virt::Domain::STATS_CPU_TOTAL</dt> 
<dd>CPU usage info. <p>The following keys will be used for the returned parameters</p> </dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::STATS_CPU_TIME</dt> 
<dd>Total cpu time spent for this domain in nanoseconds as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_CPU_USER</dt> 
<dd>User cpu time spent in nanoseconds as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_CPU_SYSTEM</dt> 
<dd>System cpu time spent in nanoseconds as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_CPU_HALTPOLL_SUCCESS_TIME</dt> 
<dd>Halt-polling cpu usage about the VCPU polled until a virtual interrupt was delivered in nanoseconds as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_CPU_HALTPOLL_FAIL_TIME</dt> 
<dd>Halt-polling cpu usage about the VCPU had to schedule out (either because the maximum poll time was reached or it needed to yield the CPU) in nanoseconds as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_CPU_CACHE_MONITOR_COUNT</dt> 
<dd>The number of cache monitors for this domain as an unsigned int.</dd> 
<dt>Sys::Virt::Domain::STATS_CPU_CACHE_MONITOR_PREFIX</dt> 
<dd>The parameter name prefix to access each cache monitor entry. Concatenate the prefix, the entry number formatted as an unsigned integer and one of the cache monitor suffix parameters to form a complete parameter name.</dd> 
<dt>Sys::Virt::Domain::STATS_CPU_CACHE_MONITOR_SUFFIX_NAME</dt> 
<dd>The name of cache monitor as a string.</dd> 
<dt>Sys::Virt::Domain::STATS_CPU_CACHE_MONITOR_SUFFIX_VCPUS</dt> 
<dd>Vcpu list of cache monitor as a string.</dd> 
<dt>Sys::Virt::Domain::STATS_CPU_CACHE_MONITOR_SUFFIX_BANK_COUNT</dt> 
<dd>The number of cache banks in cache monitor as an unsigned int.</dd> 
<dt>Sys::Virt::Domain::STATS_CPU_CACHE_MONITOR_SUFFIX_BANK_PREFIX</dt> 
<dd>The parameter name prefix to access each cache monitor bank entry. Concatenate the cache monitor prefix, the cache monitor entry number formatted as an unsigned integer, the bank prefix, the bank entry number formatted as an unsigned integer and one of the cache monitor bank suffix parameters to form a complete parameter name.</dd> 
<dt>Sys::Virt::Domain::STATS_CPU_CACHE_MONITOR_SUFFIX_BANK_SUFFIX_ID</dt> 
<dd>Host allocated cache id for the bank as an unsigned int.</dd> 
<dt>Sys::Virt::Domain::STATS_CPU_CACHE_MONITOR_SUFFIX_BANK_SUFFIX_BYTES</dt> 
<dd>The number of bytes of last level cache that the domain is using as an unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_CPU_ENERGY_MONITOR_COUNT</dt> 
<dd>The number of energy monitors for this domain, as an unsigned int.</dd> 
<dt>Sys::Virt::Domain::STATS_CPU_ENERGY_MONITOR_PREFIX</dt> 
<dd>Prefix for an individual energy monitor group. Concatenate with the monitor index and one of the &quot;cpu.energy.monitor.&lt;i&gt;.&quot; suffix constants below to form a full parameter name.</dd> 
<dt>Sys::Virt::Domain::STATS_CPU_ENERGY_MONITOR_SUFFIX_NAME</dt> 
<dd>Name of the monitor group as a string.</dd> 
<dt>Sys::Virt::Domain::STATS_CPU_ENERGY_MONITOR_SUFFIX_VCPUS</dt> 
<dd>vCPU set covered by the monitor group as a string.</dd> 
<dt>Sys::Virt::Domain::STATS_CPU_ENERGY_MONITOR_SUFFIX_PKG_COUNT</dt> 
<dd>Number of PERF_PKG nodes the monitor group exposes, as an unsigned int.</dd> 
<dt>Sys::Virt::Domain::STATS_CPU_ENERGY_MONITOR_SUFFIX_PKG_PREFIX</dt> 
<dd>Prefix for a single mon_PERF_PKG node inside a monitor group.</dd> 
<dt>Sys::Virt::Domain::STATS_CPU_ENERGY_MONITOR_SUFFIX_PKG_SUFFIX_ID</dt> 
<dd>Kernel-assigned mon_PERF_PKG node id, as an unsigned int.</dd>
</dl> 
<dl> 
<dt>Sys::Virt::Domain::STATS_INTERFACE</dt> 
<dd>Network interface info. <p>The following keys will be used for the returned parameters</p> </dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::STATS_NET_COUNT</dt> 
<dd>Number of network interfaces on this domain as unsigned int.</dd> 
<dt>Sys::Virt::Domain::STATS_NET_PREFIX</dt> 
<dd>The parameter name prefix to access each interface entry. Concatenate the prefix, the entry number formatted as an unsigned integer and one of the network suffix parameters to form a complete parameter name.</dd> 
<dt>Sys::Virt::Domain::STATS_NET_SUFFIX_NAME</dt> 
<dd>Name of the interface as string.</dd> 
<dt>Sys::Virt::Domain::STATS_NET_SUFFIX_RX_BYTES</dt> 
<dd>Bytes received as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_NET_SUFFIX_RX_PKTS</dt> 
<dd>Packets received as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_NET_SUFFIX_RX_ERRS</dt> 
<dd>Receive errors as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_NET_SUFFIX_RX_DROP</dt> 
<dd>Receive packets dropped as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_NET_SUFFIX_TX_BYTES</dt> 
<dd>Bytes transmitted as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_NET_SUFFIX_TX_PKTS</dt> 
<dd>Packets transmitted as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_NET_SUFFIX_TX_ERRS</dt> 
<dd>Transmission errors as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_NET_SUFFIX_TX_DROP</dt> 
<dd>Transmit packets dropped as unsigned long long.</dd>
</dl> 
<dl> 
<dt>Sys::Virt::Domain::STATS_STATE</dt> 
<dd>General lifecycle state. <p>The following keys will be used for the returned parameters</p> </dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::STATS_STATE_STATE</dt> 
<dd>State of the VM, returned as int from virDomainState enum.</dd> 
<dt>Sys::Virt::Domain::STATS_STATE_REASON</dt> 
<dd>Reason for entering given state, returned as int from virDomain*Reason enum corresponding to given state.</dd>
</dl> 
<dl> 
<dt>Sys::Virt::Domain::STATS_VCPU</dt> 
<dd>Virtual CPU info. <p>The following keys will be used for the returned parameters</p> </dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::STATS_VCPU_CURRENT</dt> 
<dd>Current number of online virtual CPUs as unsigned int.</dd> 
<dt>Sys::Virt::Domain::STATS_VCPU_MAXIMUM</dt> 
<dd>Maximum number of online virtual CPUs as unsigned int.</dd> 
<dt>Sys::Virt::Domain::STATS_VCPU_PREFIX</dt> 
<dd>The parameter name prefix to access each vCPU entry. Concatenate the prefix, the entry number formatted as an unsigned integer and one of the vCPU suffix parameters to form a complete parameter name. <p>Due to VCPU hotplug, the array could be sparse. The actual number of entries present corresponds to VIR_DOMAIN_STATS_VCPU_CURRENT, while the array size will never exceed VIR_DOMAIN_STATS_VCPU_MAXIMUM.</p> </dd> 
<dt>Sys::Virt::Domain::STATS_VCPU_SUFFIX_STATE</dt> 
<dd>State of the virtual CPU &lt;num&gt;, as int from virVcpuState enum.</dd> 
<dt>Sys::Virt::Domain::STATS_VCPU_SUFFIX_TIME</dt> 
<dd>Virtual cpu time spent by virtual CPU as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_VCPU_SUFFIX_WAIT</dt> 
<dd>Time the vCPU wants to run, but the host scheduler has something else running ahead of it as unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_VCPU_SUFFIX_HALTED</dt> 
<dd>Virtual CPU is halted as a boolean, may indicate the processor is idle or even disabled, depending on the architecture.</dd> 
<dt>Sys::Virt::Domain::STATS_VCPU_SUFFIX_DELAY</dt> 
<dd>Time the vCPU thread was enqueued by the host scheduler, but was waiting in the queue instead of running. Exposed to the VM as a steal time. In nanoseconds as unsigned long long.</dd>
</dl> 
<dl> 
<dt>Sys::Virt::Domain::STATS_PERF</dt> 
<dd>Performance event counter values. <p>The following keys will be used for the returned parameters</p> </dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::STATS_PERF_CMT</dt> 
<dd>The usage of l3 cache (bytes) by applications running on the platform as unsigned long long. It is produced by the cmt perf event.</dd> 
<dt>Sys::Virt::Domain::STATS_PERF_MBMT</dt> 
<dd>The total system bandwidth (bytes/s) from one level of cache to another as unsigned long long. It is produced by the mbmt perf event.</dd> 
<dt>Sys::Virt::Domain::STATS_PERF_MBML</dt> 
<dd>The amount of data (bytes/s) sent through the memory controller on the socket as unsigned long long. It is produced by the mbml perf event.</dd> 
<dt>Sys::Virt::Domain::STATS_PERF_CACHE_MISSES</dt> 
<dd>The count of cache misses as unsigned long long. It is produced by the cache_misses perf event.</dd> 
<dt>Sys::Virt::Domain::STATS_PERF_CACHE_REFERENCES</dt> 
<dd>The count of cache hits as unsigned long long. It is produced by the cache_references perf event.</dd> 
<dt>Sys::Virt::Domain::STATS_PERF_INSTRUCTIONS</dt> 
<dd>The count of instructions as unsigned long long. It is produced by the instructions perf event.</dd> 
<dt>Sys::Virt::Domain::STATS_PERF_CPU_CYCLES</dt> 
<dd>The count of cpu cycles (total/elapsed) as an unsigned long long. It is produced by the cpu_cycles perf event.</dd> 
<dt>Sys::Virt::Domain::STATS_PERF_BRANCH_INSTRUCTIONS</dt> 
<dd>The count of branch instructions as unsigned long long. It is produced by the branch_instructions perf event.</dd> 
<dt>Sys::Virt::Domain::STATS_PERF_BRANCH_MISSES</dt> 
<dd>The count of branch misses as unsigned long long. It is produced by the branch_misses perf event.</dd> 
<dt>Sys::Virt::Domain::STATS_PERF_BUS_CYCLES</dt> 
<dd>The count of bus cycles as unsigned long long. It is produced by the bus_cycles perf event.</dd> 
<dt>Sys::Virt::Domain::STATS_PERF_STALLED_CYCLES_FRONTEND</dt> 
<dd>The count of stalled cpu cycles in the frontend of the instruction processor pipeline as unsigned long long. It is produced by the stalled_cycles_frontend perf event.</dd> 
<dt>Sys::Virt::Domain::STATS_PERF_STALLED_CYCLES_BACKEND</dt> 
<dd>The count of stalled cpu cycles in the backend of the instruction processor pipeline as unsigned long long. It is produced by the stalled_cycles_backend perf event.</dd> 
<dt>Sys::Virt::Domain::STATS_PERF_REF_CPU_CYCLES</dt> 
<dd>The count of total cpu cycles not affected by CPU frequency scaling by applications running as unsigned long long. It is produced by the ref_cpu_cycles perf event.</dd> 
<dt>Sys::Virt::Domain::STATS_PERF_CPU_CLOCK</dt> 
<dd>The count of cpu clock time as unsigned long long. It is produced by the cpu_clock perf event.</dd> 
<dt>Sys::Virt::Domain::STATS_PERF_TASK_CLOCK</dt> 
<dd>The count of task clock time as unsigned long long. It is produced by the task_clock perf event.</dd> 
<dt>Sys::Virt::Domain::STATS_PERF_PAGE_FAULTS</dt> 
<dd>The count of page faults as unsigned long long. It is produced by the page_faults perf event</dd> 
<dt>Sys::Virt::Domain::STATS_PERF_CONTEXT_SWITCHES</dt> 
<dd>The count of context switches as unsigned long long. It is produced by the context_switches perf event.</dd> 
<dt>Sys::Virt::Domain::STATS_PERF_CPU_MIGRATIONS</dt> 
<dd>The count of cpu migrations, from one logical processor to another, as unsigned long long. It is produced by the cpu_migrations perf event.</dd> 
<dt>Sys::Virt::Domain::STATS_PERF_PAGE_FAULTS_MIN</dt> 
<dd>The count of minor page faults as unsigned long long. It is produced by the page_faults_min perf event.</dd> 
<dt>Sys::Virt::Domain::STATS_PERF_PAGE_FAULTS_MAJ</dt> 
<dd>The count of major page faults as unsigned long long. It is produced by the page_faults_maj perf event.</dd> 
<dt>Sys::Virt::Domain::STATS_PERF_ALIGNMENT_FAULTS</dt> 
<dd>The count of alignment faults as unsigned long long. It is produced by the alignment_faults perf event</dd> 
<dt>Sys::Virt::Domain::STATS_PERF_EMULATION_FAULTS</dt> 
<dd>The count of emulation faults as unsigned long long. It is produced by the emulation_faults perf event</dd>
</dl> 
<dl> 
<dt>Sys::Virt::Domain::STATS_IOTHREAD</dt> 
<dd>IOThread performance statistics values. <p>The following keys will be used for the returned parameters</p> </dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::STATS_IOTHREAD_COUNT</dt> 
<dd>Maximum number of IOThreads in the subsequent list as unsigned int. Each IOThread in the list will will use it's iothread_id value as the array index. There may be fewer array entries than the iothread.count value if the polling values are not supported.</dd> 
<dt>Sys::Virt::Domain::STATS_IOTHREAD_PREFIX</dt> 
<dd>The parameter name prefix to access each iothread entry. Concatenate the prefix, the entry number formatted as an unsigned integer and one of the iothread suffix parameters to form a complete parameter name.</dd> 
<dt>Sys::Virt::Domain::STATS_IOTHREAD_SUFFIX_POLL_MAX_NS</dt> 
<dd>Maximum polling time in ns as an unsigned long long. A 0 (zero) means polling is disabled.</dd> 
<dt>Sys::Virt::Domain::STATS_IOTHREAD_SUFFIX_POLL_GROW</dt> 
<dd>Polling time factor as an unsigned int or unsigned long long if exceeding range of unsigned int. A 0 (zero) indicates to allow the underlying hypervisor to choose how to grow the polling time.</dd> 
<dt>Sys::Virt::Domain::STATS_IOTHREAD_SUFFIX_POLL_SHRINK</dt> 
<dd>Polling time divisor as an unsigned int or unsigned long long if exceeding range of unsigned int. A 0 (zero) indicates to allow the underlying hypervisor to choose how to shrink the polling time.</dd>
</dl> 
<dl> 
<dt>Sys::Virt::Domain::STATS_MEMORY</dt> 
<dd>Memory bandwidth statistics values. <p>The following keys will be used for the returned parameters</p> </dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::STATS_MEMORY_BANDWIDTH_MONITOR_COUNT</dt> 
<dd>The number of memory bandwidth monitors for this domain as an unsigned int.</dd> 
<dt>Sys::Virt::Domain::STATS_MEMORY_BANDWIDTH_MONITOR_PREFIX</dt> 
<dd>The parameter name prefix to access each bandwith monitor entry. Concatenate the prefix, the entry number formatted as an unsigned integer and one of the memory bandwith suffix parameters to form a complete parameter name.</dd> 
<dt>Sys::Virt::Domain::STATS_MEMORY_BANDWIDTH_MONITOR_SUFFIX_NAME</dt> 
<dd>The name of the bandwidth monitor as a string.</dd> 
<dt>Sys::Virt::Domain::STATS_MEMORY_BANDWIDTH_MONITOR_SUFFIX_VCPUS</dt> 
<dd>The vcpu list of the bandwidth monitor as a string.</dd> 
<dt>Sys::Virt::Domain::STATS_MEMORY_BANDWIDTH_MONITOR_SUFFIX_NODE_COUNT</dt> 
<dd>The number of memory controllers in the bandwidth monitor.</dd> 
<dt>Sys::Virt::Domain::STATS_MEMORY_BANDWIDTH_MONITOR_SUFFIX_NODE_PREFIX</dt> 
<dd>The parameter name prefix to access each controller entry. Concatenate the bandwidth monitor prefix, the monitor entry number formatted as an unsigned integer, the controller prefix, the controller entry number formatted as an unsigned integer and one of the controller suffix parameters to form a complete parameter name.</dd> 
<dt>Sys::Virt::Domain::STATS_MEMORY_BANDWIDTH_MONITOR_SUFFIX_NODE_SUFFIX_ID</dt> 
<dd>Host allocated memory controller id for the controller as an unsigned int.</dd> 
<dt>Sys::Virt::Domain::STATS_MEMORY_BANDWIDTH_MONITOR_SUFFIX_NODE_SUFFIX_BYTES_LOCAL</dt> 
<dd>The accumulative bytes consumed by vcpus passing through the memory controller in the same processor that the scheduled host CPU belongs to as an unsigned long long.</dd> 
<dt>Sys::Virt::Domain::STATS_MEMORY_BANDWIDTH_MONITOR_SUFFIX_NODE_SUFFIX_BYTES_TOTAL</dt> 
<dd>The accumulative bytes consumed by vcpus passing through all memory controllers, either local or remote, as an unsigned long long.</dd>
</dl> 
<dl> 
<dt>Sys::Virt::Domain::STATS_DIRTYRATE</dt> 
<dd>Memory dirty rate statistics. <p>The following keys will be used for the returned parameters</p> </dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::STATS_DIRTYRATE_CALC_STATUS</dt> 
<dd>The status of last memory dirty rate calculation as an int from the virDomainDirtyRateStatus enum.</dd> 
<dt>Sys::Virt::Domain::STATS_DIRTYRATE_CALC_START_TIME</dt> 
<dd>The start time in seconds of the last memory dirty rate calculation as long long.</dd> 
<dt>Sys::Virt::Domain::STATS_DIRTYRATE_CALC_PERIOD</dt> 
<dd>The period in seconds of last memory dirty rate calculation as int.</dd> 
<dt>Sys::Virt::Domain::STATS_DIRTYRATE_MEGABYTES_PER_SECOND</dt> 
<dd>The calculated memory dirty rate in MiB/s as long long. It is produced only if the calc_status is measured.</dd> 
<dt>Sys::Virt::Domain::STATS_DIRTYRATE_CALC_MODE</dt> 
<dd>The calculation mode used last measurement as string, either of these 'page-sampling', 'dirty-bitmap' or 'dirty-ring' values returned.</dd> 
<dt>Sys::Virt::Domain::STATS_DIRTYRATE_VCPU_PREFIX</dt> 
<dd>The parameter name prefix to access each VCPU entry. Concatenate the prefix, the entry number formatted as an unsigned integer and one of the VCPU suffix parameters to form a complete parameter name.</dd> 
<dt>Sys::Virt::Domain::STATS_DIRTYRATE_VCPU_SUFFIX_MEGABYTES_PER_SECOND</dt> 
<dd>The calculated memory dirty rate for a virtual cpu as unsigned long long.</dd>
</dl> 
<dl> 
<dt>Sys::Virt::Domain::STATS_VM</dt> 
<dd>Hypervisor-specific stats fields for given VM. <p>The following keys will be used for the returned parameters</p> </dd>
</dl> <dl> 
<dt>Sys::Virt::Domain::STATS_VM_PREFIX</dt> 
<dd>Concatenate the prefix, a hypervisor specific custom stats name and one of the VIR_DOMAIN_STATS_CUSTOM_TYPE_* constants to form a complete parameter name</dd>
</dl> <p>The &quot;STATS_VM&quot; and &quot;STATS_VCPU&quot; types also use the following parameters for hypervisor specific statistics:</p>
<dl> 
<dt>Sys::Virt::Domain::STATS_CUSTOM_SUFFIX_TYPE_CUR</dt> 
<dd>Hypervisor specific custom data type for current instant value <p>The complete parameter name is formed by concatenating the field prefix, the array index formatted as an unsigned integer, a hypervisor specific parameter name, and this data type suffix.</p> </dd> 
<dt>Sys::Virt::Domain::STATS_CUSTOM_SUFFIX_TYPE_MAX</dt> 
<dd>Hypervisor specific custom data type for aggregate value <p>The complete parameter name is formed by concatenating the field prefix, the array index formatted as an unsigned integer, a hypervisor specific parameter name, and this data type suffix.</p> </dd> 
<dt>Sys::Virt::Domain::STATS_CUSTOM_SUFFIX_TYPE_SUM</dt> 
<dd>Hypervisor specific custom data type for peak value. <p>The complete parameter name is formed by concatenating the field prefix, the array index formatted as an unsigned integer, a hypervisor specific parameter name, and this data type suffix.</p> </dd>
</dl>  <h3>PROCESS SIGNALS</h3>
<p>The following constants provide the names of signals which can be sent to guest processes. They mostly correspond to POSIX signal names.</p>
<dl> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_NOP</dt> 
<dd>SIGNOP</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_HUP</dt> 
<dd>SIGHUP</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_INT</dt> 
<dd>SIGINT</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_QUIT</dt> 
<dd>SIGQUIT</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_ILL</dt> 
<dd>SIGILL</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_TRAP</dt> 
<dd>SIGTRAP</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_ABRT</dt> 
<dd>SIGABRT</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_BUS</dt> 
<dd>SIGBUS</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_FPE</dt> 
<dd>SIGFPE</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_KILL</dt> 
<dd>SIGKILL</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_USR1</dt> 
<dd>SIGUSR1</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_SEGV</dt> 
<dd>SIGSEGV</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_USR2</dt> 
<dd>SIGUSR2</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_PIPE</dt> 
<dd>SIGPIPE</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_ALRM</dt> 
<dd>SIGALRM</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_TERM</dt> 
<dd>SIGTERM</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_STKFLT</dt> 
<dd>SIGSTKFLT</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_CHLD</dt> 
<dd>SIGCHLD</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_CONT</dt> 
<dd>SIGCONT</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_STOP</dt> 
<dd>SIGSTOP</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_TSTP</dt> 
<dd>SIGTSTP</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_TTIN</dt> 
<dd>SIGTTIN</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_TTOU</dt> 
<dd>SIGTTOU</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_URG</dt> 
<dd>SIGURG</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_XCPU</dt> 
<dd>SIGXCPU</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_XFSZ</dt> 
<dd>SIGXFSZ</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_VTALRM</dt> 
<dd>SIGVTALRM</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_PROF</dt> 
<dd>SIGPROF</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_WINCH</dt> 
<dd>SIGWINCH</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_POLL</dt> 
<dd>SIGPOLL</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_PWR</dt> 
<dd>SIGPWR</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_SYS</dt> 
<dd>SIGSYS</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_RT0</dt> 
<dd>SIGRT0</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_RT1</dt> 
<dd>SIGRT1</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_RT2</dt> 
<dd>SIGRT2</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_RT3</dt> 
<dd>SIGRT3</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_RT4</dt> 
<dd>SIGRT4</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_RT5</dt> 
<dd>SIGRT5</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_RT6</dt> 
<dd>SIGRT6</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_RT7</dt> 
<dd>SIGRT7</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_RT8</dt> 
<dd>SIGRT8</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_RT9</dt> 
<dd>SIGRT9</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_RT10</dt> 
<dd>SIGRT10</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_RT11</dt> 
<dd>SIGRT11</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_RT12</dt> 
<dd>SIGRT12</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_RT13</dt> 
<dd>SIGRT13</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_RT14</dt> 
<dd>SIGRT14</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_RT15</dt> 
<dd>SIGRT15</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_RT16</dt> 
<dd>SIGRT16</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_RT17</dt> 
<dd>SIGRT17</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_RT18</dt> 
<dd>SIGRT18</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_RT19</dt> 
<dd>SIGRT19</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_RT20</dt> 
<dd>SIGRT20</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_RT21</dt> 
<dd>SIGRT21</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_RT22</dt> 
<dd>SIGRT22</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_RT23</dt> 
<dd>SIGRT23</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_RT24</dt> 
<dd>SIGRT24</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_RT25</dt> 
<dd>SIGRT25</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_RT26</dt> 
<dd>SIGRT26</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_RT27</dt> 
<dd>SIGRT27</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_RT28</dt> 
<dd>SIGRT28</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_RT29</dt> 
<dd>SIGRT29</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_RT30</dt> 
<dd>SIGRT30</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_RT31</dt> 
<dd>SIGRT31</dd> 
<dt>Sys::Virt::Domain::PROCESS_SIGNAL_RT32</dt> 
<dd>SIGRT32</dd>
</dl> <h3>DOMAIN TUNABLE CONSTANTS</h3>
<p>The following constants are useful when accessing domain tuning parameters in APIs and events</p>
<dl> 
<dt>Sys::Virt::Domain::TUNABLE_CPU_CPU_SHARES</dt> 
<dd>Proportional CPU weight</dd> 
<dt>Sys::Virt::Domain::TUNABLE_CPU_EMULATORPIN</dt> 
<dd>Emulator thread CPU pinning mask</dd> 
<dt>Sys::Virt::Domain::TUNABLE_CPU_EMULATOR_PERIOD</dt> 
<dd>Emulator thread CPU period</dd> 
<dt>Sys::Virt::Domain::TUNABLE_CPU_EMULATOR_QUOTA</dt> 
<dd>Emulator thread CPU quota</dd> 
<dt>Sys::Virt::Domain::TUNABLE_CPU_IOTHREAD_PERIOD</dt> 
<dd>Iothread thread CPU period</dd> 
<dt>Sys::Virt::Domain::TUNABLE_CPU_IOTHREAD_QUOTA</dt> 
<dd>Iothread thread CPU quota</dd> 
<dt>Sys::Virt::Domain::TUNABLE_CPU_VCPUPIN</dt> 
<dd>VCPU thread pinning mask</dd> 
<dt>Sys::Virt::Domain::TUNABLE_CPU_VCPU_PERIOD</dt> 
<dd>VCPU thread period</dd> 
<dt>Sys::Virt::Domain::TUNABLE_CPU_VCPU_QUOTA</dt> 
<dd>VCPU thread quota</dd> 
<dt>Sys::Virt::Domain::TUNABLE_CPU_GLOBAL_PERIOD</dt> 
<dd>VM global period</dd> 
<dt>Sys::Virt::Domain::TUNABLE_CPU_GLOBAL_QUOTA</dt> 
<dd>VM global quota</dd> 
<dt>Sys::Virt::Domain::TUNABLE_BLKDEV_DISK</dt> 
<dd>The name of guest disks</dd> 
<dt>Sys::Virt::Domain::TUNABLE_BLKDEV_READ_BYTES_SEC</dt> 
<dd>Read throughput in bytes per sec</dd> 
<dt>Sys::Virt::Domain::TUNABLE_BLKDEV_READ_IOPS_SEC</dt> 
<dd>Read throughput in I/O operations per sec</dd> 
<dt>Sys::Virt::Domain::TUNABLE_BLKDEV_TOTAL_BYTES_SEC</dt> 
<dd>Total throughput in bytes per sec</dd> 
<dt>Sys::Virt::Domain::TUNABLE_BLKDEV_TOTAL_IOPS_SEC</dt> 
<dd>Total throughput in I/O operations per sec</dd> 
<dt>Sys::Virt::Domain::TUNABLE_BLKDEV_WRITE_BYTES_SEC</dt> 
<dd>Write throughput in bytes per sec</dd> 
<dt>Sys::Virt::Domain::TUNABLE_BLKDEV_WRITE_IOPS_SEC</dt> 
<dd>Write throughput in I/O operations per sec</dd> 
<dt>Sys::Virt::Domain::TUNABLE_BLKDEV_READ_BYTES_SEC_MAX</dt> 
<dd>Maximum read throughput in bytes per sec</dd> 
<dt>Sys::Virt::Domain::TUNABLE_BLKDEV_READ_IOPS_SEC_MAX</dt> 
<dd>Maximum read throughput in I/O operations per sec</dd> 
<dt>Sys::Virt::Domain::TUNABLE_BLKDEV_TOTAL_BYTES_SEC_MAX</dt> 
<dd>Maximum total throughput in bytes per sec</dd> 
<dt>Sys::Virt::Domain::TUNABLE_BLKDEV_TOTAL_IOPS_SEC_MAX</dt> 
<dd>Maximum total throughput in I/O operations per sec</dd> 
<dt>Sys::Virt::Domain::TUNABLE_BLKDEV_WRITE_BYTES_SEC_MAX</dt> 
<dd>Maximum write throughput in bytes per sec</dd> 
<dt>Sys::Virt::Domain::TUNABLE_BLKDEV_WRITE_IOPS_SEC_MAX</dt> 
<dd>Maximum write throughput in I/O operations per sec</dd> 
<dt>Sys::Virt::Domain::TUNABLE_BLKDEV_SIZE_IOPS_SEC</dt> 
<dd>The maximum I/O operations per second</dd> 
<dt>Sys::Virt::Domain::TUNABLE_BLKDEV_TOTAL_BYTES_SEC_MAX_LENGTH</dt> 
<dd>The duration in seconds allowed for maximum total bytes processed per second.</dd> 
<dt>Sys::Virt::Domain::TUNABLE_BLKDEV_READ_BYTES_SEC_MAX_LENGTH</dt> 
<dd>The duration in seconds allowed for maximum bytes read per second.</dd> 
<dt>Sys::Virt::Domain::TUNABLE_BLKDEV_WRITE_BYTES_SEC_MAX_LENGTH</dt> 
<dd>The duration in seconds allowed for maximum bytes written per second.</dd> 
<dt>Sys::Virt::Domain::TUNABLE_BLKDEV_TOTAL_IOPS_SEC_MAX_LENGTH</dt> 
<dd>The duration in seconds allowed for maximum total I/O operations processed per second.</dd> 
<dt>Sys::Virt::Domain::TUNABLE_BLKDEV_READ_IOPS_SEC_MAX_LENGTH</dt> 
<dd>The duration in seconds allowed for maximum I/O operations read per second.</dd> 
<dt>Sys::Virt::Domain::TUNABLE_BLKDEV_WRITE_IOPS_SEC_MAX_LENGTH</dt> 
<dd>The duration in seconds allowed for maximum I/O operations written per second.</dd> 
<dt>Sys::Virt::Domain::TUNABLE_BLKDEV_GROUP_NAME</dt> 
<dd>The name of the blkdev group</dd> 
<dt>Sys::Virt::Domain::TUNABLE_IOTHREADSPIN</dt> 
<dd>The I/O threads pinning</dd>
</dl> <h3>DOMAIN LIFECYCLE CONSTANTS</h3>
<p>The following constants are useful when setting action for lifecycle events.</p>
<dl> 
<dt>Sys::Virt::Domain::LIFECYCLE_POWEROFF</dt> 
<dd>The poweroff lifecycle event type</dd> 
<dt>Sys::Virt::Domain::LIFECYCLE_REBOOT</dt> 
<dd>The reboot lifecycle event type</dd> 
<dt>Sys::Virt::Domain::LIFECYCLE_CRASH</dt> 
<dd>The crash lifecycle event type</dd>
</dl> <h3>DOMAIN LIFECYCLE ACTION CONSTANTS</h3>
<dl> 
<dt>Sys::Virt::Domain::LIFECYCLE_ACTION_DESTROY</dt> 
<dd>The destroy lifecycle action</dd> 
<dt>Sys::Virt::Domain::LIFECYCLE_ACTION_RESTART</dt> 
<dd>The restart lifecycle action</dd> 
<dt>Sys::Virt::Domain::LIFECYCLE_ACTION_RESTART_RENAME</dt> 
<dd>The restart-rename lifecycle action</dd> 
<dt>Sys::Virt::Domain::LIFECYCLE_ACTION_PRESERVE</dt> 
<dd>The preserve lifecycle action</dd> 
<dt>Sys::Virt::Domain::LIFECYCLE_ACTION_COREDUMP_DESTROY</dt> 
<dd>The coredump-destroy lifecycle action</dd> 
<dt>Sys::Virt::Domain::LIFECYCLE_ACTION_COREDUMP_RESTART</dt> 
<dd>The coredump-restart lifecycle action</dd> 
<dt>Sys::Virt::Domain::LIFECYCLE_ACTION_PRESERVE_RUNNING</dt> 
<dd>The preserve-running lifecycle action</dd>
</dl> <h3>MEMORY FAILURE ACTION CONSTANTS</h3>
<dl> 
<dt>Sys::Virt::Domain::EVENT_MEMORY_FAILURE_ACTION_IGNORE</dt> 
<dd>The failure could be ignored</dd> 
<dt>Sys::Virt::Domain::EVENT_MEMORY_FAILURE_ACTION_INJECT</dt> 
<dd>An MCE was injected to the guest</dd> 
<dt>Sys::Virt::Domain::EVENT_MEMORY_FAILURE_ACTION_FATAL</dt> 
<dd>The failure is non-recoverable and the hypervisor was not able to handle it</dd> 
<dt>Sys::Virt::Domain::EVENT_MEMORY_FAILURE_ACTION_RESET</dt> 
<dd>The failure is non-recoverable and the guest was not able to handle it.</dd>
</dl> <h3>MEMORY FAILURE RECIPIENT CONSTANTS</h3>
<dl> 
<dt>Sys::Virt::Domain::EVENT_MEMORY_FAILURE_RECIPIENT_HYPERVISOR</dt> 
<dd>The memory failure was in hypervisor address space</dd> 
<dt>Sys::Virt::Domain::EVENT_MEMORY_FAILURE_RECIPIENT_GUEST</dt> 
<dd>The memory failure was in guest address space</dd>
</dl> <h3>MEMORY FAILURE FLAG CONSTANTS</h3>
<dl> 
<dt>Sys::Virt::Domain::MEMORY_FAILURE_ACTION_REQUIRED</dt> 
<dd>Whether the flag is action-required or action-optional</dd> 
<dt>Sys::Virt::Domain::MEMORY_FAILURE_RECURSIVE</dt> 
<dd>The failure occurred while the previous fault was being handled.</dd>
</dl> <h3>MEMORY DIRTY RATE STATUS CONSTANTS</h3>
<dl> 
<dt>Sys::Virt::Domain::DIRTYRATE_UNSTARTED</dt> 
<dd>The dirty rate is not being measured currently.</dd> 
<dt>Sys::Virt::Domain::DIRTYRATE_MEASURING</dt> 
<dd>The dity rate is in the process of being measured</dd> 
<dt>Sys::Virt::Domain::DIRTYRATE_MEASURED</dt> 
<dd>The dirty rate has been measured</dd>
</dl> <h2>AUTHORS</h2>
<p>Daniel P. Berrange &lt;berrange@redhat.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006 Red Hat Copyright (C) 2006-2007 Daniel P. Berrange</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either the GNU General Public License as published by the Free Software Foundation (either version 2 of the License, or at your option any later version), or, the Artistic License, as specified in the Perl README file.</p> <h2>SEE ALSO</h2>
<p>Sys::Virt, Sys::Virt::Error, &quot;http://libvirt.org&quot;</p>

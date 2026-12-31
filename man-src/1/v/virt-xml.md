---

title: "virt-xml(1)"
name: "virt-xml"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-xml/"
description: "virt-xml – Edit libvirt XML using command line options."
---

<p>virt-xml - Edit libvirt XML using command line options.</p> <h2>SYNOPSIS</h2>
<pre><code>virt-xml DOMAIN XML-ACTION XML-OPTION [OUTPUT-OPTION] [MISC-OPTIONS] ...</code></pre><h2>DESCRIPTION</h2>
<p><b>virt-xml</b> is a command line tool for editing libvirt XML using explicit command line options. See the EXAMPLES section at the end of this document to jump right in.</p>
<p>Each <b>virt-xml</b> invocation requires 3 things: name of an existing domain to alter (or XML passed on stdin), an action to on the XML, and an XML change to make. actions are one of:</p> <ul> <li><b>--add-device</b>: Append a new device definition to the XML</li> <li><b>--remove-device</b>: Remove an existing device definition</li> <li><b>--edit</b>: Edit an existing XML block</li> <li><b>--build-xml</b>: Just build the requested XML block and print it. No domain or input are required here, but it's recommended to provide them, so virt-xml can fill in optimal defaults.</li>
</ul><p>An XML change is one instance of any of the XML options provided by virt-xml, for example --disk or --boot.</p>
<p><b>virt-xml</b> only allows one action and XML pair per invocation. If you need to make multiple edits, invoke the command multiple times.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>-c</b> <b>--connect</b> URI</b></dt> 
<dd>Connect to a non-default hypervisor. See <a href="/docs/linux/man/1-virt-install/">virt-install</a>(1) for details</dd> 
<dt><b><b>domain</b></b></dt> 
<dd>domain is the name, UUID, or ID of the existing VM. This can be omitted if using --build-xml, or if XML is passed on stdin. <p>When a domain is specified, the default output action is --define, even if the VM is running. To update the running VM configuration, add the --update option (but not all options/devices support updating the running VM configuration).</p> <p>If XML is passed on stdin, the default output is --print-xml.</p> </dd>
</dl><h2>XML ACTIONS</h2> <dl> 
<dt><b><b>--edit</b> [EDIT-OPTIONS]</b></dt> 
<dd>Edit the specified XML block. EDIT-OPTIONS tell <b>virt-xml</b> which block to edit. The type of XML that we are editing is decided by XML option that is passed to <b>virt-xml</b> . So if --disk is passed, EDIT-OPTIONS select which &lt;disk&gt; block to edit. <p>Certain XML options only ever map to a single XML block, like --cpu, --security, --boot, --clock, and a few others. In those cases, <b>virt-xml</b> will not complain if a corresponding XML block does not already exist, it will create it for you.</p> <p>Most XML options support a special value 'clearxml=yes'. When combined with --edit, it will completely blank out the XML block being edited before applying the requested changes. This allows completely rebuilding an XML block. See EXAMPLES for some usage.</p> <p>EDIT-OPTIONS examples:</p> </dd>
</dl> <dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b><b>--edit</b></b></dt> 
<dd>--edit without any options implies 'edit the first block'. So '--edit --disk DISK-OPTIONS' means 'edit the first &lt;disk&gt;'. <p>For the single XML block options mentioned above, plain '--edit' without any options is what you always want to use.</p> </dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b><b>--edit</b> #</b></dt> 
<dd>Select the specified XML block number. So '--edit 2 --disk DISK-OPTS' means 'edit the second &lt;disk&gt;'. This option only really applies for device XML.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b><b>--edit</b> all</b></dt> 
<dd>Modify every XML block of the XML option type. So '--edit all --disk DISK-OPTS' means 'edit ever &lt;disk&gt; block'. This option only really applies for device XML.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b><b>--edit</b> DEVICE-OPTIONS</b></dt> 
<dd>Modify every XML block that matches the passed device options. The device options are in the same format as would be passed to the XML option.</dd>
</dl>
<p>So <i>--edit path=/tmp/foo --disk DISK-OPTS</i> means 'edit every &lt;disk&gt; with path /tmp/foo'. This option only really applies for device XML.</p>
<dl> 
<dt><b><b>--add-device</b></b></dt> 
<dd>Append the specified XML options to the XML &lt;devices&gt; list. Example: '--add-device --disk DISK-OPTIONS' will create a new &lt;disk&gt; block and add it to the XML. <p>This option will error if specified with a non-device XML option (see --edit section for a partial list).</p> </dd> 
<dt><b><b>--remove-device</b></b></dt> 
<dd>Remove the specified device from the XML. The device to remove is chosen by the XML option, which takes arguments in the same format as --edit. Examples:</dd>
</dl> <dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b><b>--remove-device --disk 2</b></b></dt> 
<dd>Remove the second disk device</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b><b>--remove-device --network all</b></b></dt> 
<dd>Remove all network devices</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b><b>--remove-device --sound pcspk</b></b></dt> 
<dd>Remove all sound devices with model='pcspk'</dd>
</dl>
<p>This option will error if specified with a non-device XML option (see --edit isection for a partial list).</p>
<dl> 
<dt><b><b>--build-xml</b></b></dt> 
<dd>Just build the specified XML, and print it to stdout. No input domain or input XML is required. Example: '--build-xml --disk DISK-OPTIONS' will just print the new &lt;disk&gt; device. <p>However if the generated XML is targeted for a specific domain, it's recommended to pass it to virt-xml, so the tool can set optimal defaults.</p> <p>This option will error if specified with an XML option that does not map cleanly to a specific XML block, like --vcpus or --memory.</p> </dd>
</dl><h2>OUTPUT OPTIONS</h2>
<p>These options decide what action to take after altering the XML. In the common case these do not need to be specified, as 'XML actions' will imply a default output action, described in detail above. These are only needed if you want to modify the default output.</p> <dl> 
<dt><b><b>--update</b></b></dt> 
<dd>If the specified domain is running, attempt to alter the running VM configuration. If combined with --edit, this is an update operation. If combined with --add-device, this is a device hotplug. If combined with --remove-device, this is a device hotunplug. <p>Keep in mind, most XML properties and devices do not support live update operations, so don't expect it to succeed in all cases.</p> <p>By default this also implies <b>--define</b>.</p> </dd> 
<dt><b><b>--define</b></b></dt> 
<dd>Define the requested XML change. This is typically the default if no output option is specified, but if a --print option is specified, --define is required to force the change.</dd> 
<dt><b><b>--no-define</b></b></dt> 
<dd>Explicitly do not define the XML. For example if you only want to alter the runtime state of a VM, combine this with <b>--update</b>.</dd> 
<dt><b><b>--start</b></b></dt> 
<dd>Start the VM after performing the requested changes. If combined with --no-define, this will create transient VM boot with the requested changes.</dd> 
<dt><b><b>--print-diff</b></b></dt> 
<dd>Print the generated XML change in unified diff format. If only this output option is specified, all other output options are disabled and no persistent change is made.</dd> 
<dt><b><b>--print-xml</b></b></dt> 
<dd>Print the generated XML in its entirety. If only this output option is specified, all other output options are disabled and no persistent change is made.</dd> 
<dt><b><b>--confirm</b></b></dt> 
<dd>Before defining or updating the domain, show the generated XML diff and interactively request confirmation.</dd>
</dl><h2>GUEST OS OPTIONS</h2> <dl> 
<dt><b><b>--osinfo</b>, <b>--os-variant</b> OS_VARIANT</b></dt> 
<dd>Optimize the guest configuration for a specific operating system (ex. 'fedora29', 'rhel7', 'win10'). While not required, specifying this options is HIGHLY RECOMMENDED, as it can greatly increase performance by specifying virtio among other guest tweaks. <p>If the guest has been installed using virt-manager version 2.0.0 or newer, providing this information should not be necessary, as the OS variant will have been stored in the guest configuration during installation and virt-xml will retrieve it from there automatically.</p> <p>Use the command <b>virt-xml --osinfo list</b> to get the list of the accepted OS variants. See <b>osinfo-query os</b> for even more output.</p> <p>See <a href="/docs/linux/man/1-virt-install/">virt-install</a>(1) documentation for more details about <b>--osinfo/--os-variant</b></p> </dd>
</dl><h2>CONVERSION OPTIONS</h2> <h3><b>--convert-to-q35</b></h3>
<p><b>Syntax:</b> <b>--convert-to-q35</b> [OPTIONS]</p>
<p>Convert an existing VM config from PC/i440FX to Q35 machine type. This largely consists of:</p> <ul> <li>Convert device topology from PCI to PCIe</li> <li>Convert any IDE storage to SATA</li>
</ul><p>You may need to make config changes inside the VM to handle this as well. For example, Windows 10 may not find the boot device after IDE to SATA conversion. But booting into safe mode once may fix it.</p>
<p>Sub options are:</p> <dl> 
<dt><b><b>num_pcie_root_ports=NUM</b></b></dt> 
<dd>Control the number of default <b>pcie-root-port</b> controller devices we add to the VM by default.</dd>
</dl><h3><b>--convert-to-vnc</b></h3>
<p><b>Syntax:</b> <b>--convert-to-vnc</b> [OPTIONS]</p>
<p>Convert an existing VM to exclusively use a single VNC graphics device.</p>
<p>It will attempt to remove all references to any non-VNC graphics config, like Spice. For example:</p> <ul> <li><b>qxl</b> devices will be replaced</li> <li>all <b>spicevmc</b> and <b>spiceport</b> devices will be removed</li> <li>spice GL will be converted to <b>egl-headless</b></li>
</ul><p>Sub options are:</p> <dl> 
<dt><b><b>qemu-vdagent=on|off</b></b></dt> 
<dd>Add a <b>qemu-vdagent</b> device if one is not already configured. This replaces some functionality of the spice vdagent. This defaults to <b>off</b> but that could change in the future.</dd>
</dl><h2>XML OPTIONS</h2> <ul> <li><b>--disk</b></li> <li><b>--network</b></li> <li><b>--graphics</b></li> <li><b>--metadata</b></li> <li><b>--memory</b></li> <li><b>--vcpus</b></li> <li><b>--cpu</b></li> <li><b>--iothreads</b></li> <li><b>--seclabel</b></li> <li><b>--keywrap</b></li> <li><b>--cputune</b></li> <li><b>--numatune</b></li> <li><b>--memtune</b></li> <li><b>--blkiotune</b></li> <li><b>--memorybacking</b></li> <li><b>--features</b></li> <li><b>--clock</b></li> <li><b>--pm</b></li> <li><b>--events</b></li> <li><b>--resources</b></li> <li><b>--sysinfo</b></li> <li><b>--xml</b></li> <li><b>--qemu-commandline</b></li> <li><b>--launchSecurity</b></li> <li><b>--boot</b></li> <li><b>--idmap</b></li> <li><b>--controller</b></li> <li><b>--input</b></li> <li><b>--serial</b></li> <li><b>--parallel</b></li> <li><b>--channel</b></li> <li><b>--console</b></li> <li><b>--hostdev</b></li> <li><b>--filesystem</b></li> <li><b>--sound</b></li> <li><b>--audio</b></li> <li><b>--watchdog</b></li> <li><b>--video</b></li> <li><b>--smartcard</b></li> <li><b>--redirdev</b></li> <li><b>--memballoon</b></li> <li><b>--tpm</b></li> <li><b>--rng</b></li> <li><b>--panic</b></li> <li><b>--shmem</b></li> <li><b>--memdev</b></li>
</ul><p>These options alter the XML for a single class of XML elements. More complete documentation is found in <a href="/docs/linux/man/1-virt-install/">virt-install</a>(1).</p>
<p>Generally these options map pretty straightforwardly to the libvirt XML, documented at &lt;https://libvirt.org/formatdomain.html&gt;</p>
<p>Option strings are in the format of: --option opt=val,opt2=val2,... example: --disk path=/tmp/foo,shareable=on. Properties can be used with '--option opt=,', so to clear a disks cache setting you could use '--disk cache=,'</p>
<p>For any option, use --option=? to see a list of all available sub options, example: --disk=? or --boot=?</p>
<p>--help output also lists a few general examples. See the EXAMPLES section below for some common examples.</p>
<p>virt-xml specifically has some operations that don't really apply to virt-install Examples:</p> <dl> 
<dt><b><b>--boot refresh-machine-type=yes</b></b></dt> 
<dd>Refresh the XML <b>&lt;os&gt;&lt;type machine=X&gt;&lt;/os&gt;</b> value to the latest one that qemu provides. For example, if your VM has a machine type value <b>pc-q35-4.0</b>, this will reset the value to <b>q35</b>, and works similarly with other versioned machine types. Occasionally this is necessary to get enable qemu bug fixes, or when qemu deprecates and removes old machine type values.</dd>
</dl><h2>MISCELLANEOUS OPTIONS</h2> <dl> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Show the help message and exit</dd> 
<dt><b><b>--version</b></b></dt> 
<dd>Show program's version number and exit</dd> 
<dt><b><b>-q</b>, <b>--quiet</b></b></dt> 
<dd>Avoid verbose output.</dd> 
<dt><b><b>-d</b>, <b>--debug</b></b></dt> 
<dd>Print debugging information</dd>
</dl><h2>EXAMPLES</h2>
<p>See a list of all suboptions that --disk and --network take</p> 
<pre># virt-xml --disk=? --network=?
</pre>
<p>Change the &lt;description&gt; of domain 'EXAMPLE':</p> 
<pre># virt-xml EXAMPLE --edit --metadata description=&quot;my new description&quot;
</pre>
<p># Enable the boot device menu for domain 'EXAMPLE':</p> 
<pre># virt-xml EXAMPLE --edit --boot menu=on
</pre>
<p>Clear the previous &lt;cpu&gt; definition of domain 'winxp', change it to 'host-model', but interactively confirm the diff before saving:</p> 
<pre># virt-xml winxp --edit --cpu host-model,clearxml=yes --confirm
</pre>
<p>Change the second sound card to model=ich6 on 'fedora19', but only output the diff:</p> 
<pre># virt-xml fedora19 --edit 2 --sound model=ich6 --print-diff
</pre>
<p>Update the every graphics device password to 'foo' of the running VM 'rhel6':</p> 
<pre># virt-xml rhel6 --edit all --graphics password=foo --update
</pre>
<p>Remove the disk path from disk device hdc:</p> 
<pre># virt-xml rhel6 --edit target=hdc --disk path=
</pre>
<p>Change all disk devices of type 'disk' to use cache=none, using XML from stdin, printing the new XML to stdout.</p> 
<pre># cat &lt;xmlfile&gt; | virt-xml --edit device=disk --disk cache=none
</pre>
<p>Change disk 'hda' IO to native and use startup policy as 'optional'.</p> 
<pre># virt-xml fedora20 --edit target=hda \
           --disk io=native,startup_policy=optional
</pre>
<p>Change all host devices to use driver_name=vfio for VM 'fedora20' on the remote connection</p> 
<pre># virt-xml --connect qemu+ssh://remotehost/system \
           fedora20 --edit all --hostdev driver_name=vfio
</pre>
<p>Hotplug host USB device 001.003 to running domain 'fedora19':</p> 
<pre># virt-xml fedora19 --update --add-device --hostdev 001.003
</pre>
<p>Add a spicevmc channel to the domain 'winxp', that will be available after the next VM shutdown.</p> 
<pre># virt-xml winxp --add-device --channel spicevmc
</pre>
<p>Create a 10G qcow2 disk image and attach it to 'fedora18' for the next VM startup:</p> 
<pre># virt-xml fedora18 --add-device \
  --disk /var/lib/libvirt/images/newimage.qcow2,format=qcow2,size=10
</pre>
<p>Same as above, but ensure the disk is attached to the most appropriate bus for the guest OS by providing information about it on the command line:</p> 
<pre># virt-xml fedora18 --osinfo fedora18 --add-device \
  --disk /var/lib/libvirt/images/newimage.qcow2,format=qcow2,size=10
</pre>
<p>Hotunplug the disk vdb from the running domain 'rhel7':</p> 
<pre># virt-xml rhel7 --update --remove-device --disk target=vdb
</pre>
<p>Remove all graphics devices from the VM 'rhel7' after the next shutdown:</p> 
<pre># virt-xml rhel7 --remove-device --graphics all
</pre>
<p>Generate XML for a virtio console device and print it to stdout:</p> 
<pre># virt-xml --build-xml --console pty,target_type=virtio
</pre>
<p>Add qemu command line passthrough:</p> 
<pre># virt-xml f25 --edit --confirm --qemu-commandline=&quot;-device FOO&quot;
</pre>
<p>Use boot device 'network' for a single transient boot:</p> 
<pre># virt-xml myvm --no-define --start --edit --boot network
</pre>
<h2>CAVEATS</h2>
<p>Virtualization hosts supported by libvirt may not permit all changes that might seem possible. Some edits made to a VM's definition may be ignored. For instance, QEMU does not allow the removal of certain devices once they've been defined.</p> <h2>BUGS</h2>
<p>Please see &lt;https://virt-manager.org/bugs&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) Red Hat, Inc, and various contributors. This is free software. You may redistribute copies of it under the terms of the GNU General Public License &lt;https://www.gnu.org/licenses/gpl.html&gt;. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-virt-install/">virt-install</a>(1), the project website &lt;https://virt-manager.org&gt;</p>

---

title: "vboxmanage(1)"
name: "vboxmanage"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vboxmanage/"
description: "VBoxManage – x86 virtualization solution"
---

<p> VBoxManage &#8211; x86 virtualization solution </p>
<h2>DESCRIPTION</h2>
<p> Oracle VM VirtualBox Command Line Management Interface (C) 2005-2019 Oracle Corporation All rights reserved. </p>
<p> Usage:</p>
<dl>
<dd> VBoxManage [&lt;general option&gt;] &lt;command&gt;</dd></dl>
<p> General Options:</p>
<dl>
<dt>[-v|&#8211;version]</dt>
<dd> print version number and exit</dd>
<dt>[-q|&#8211;nologo]</dt>
<dd> suppress the logo</dd>
<dt>[--settingspw &lt;pw&gt;]</dt>
<dd> provide the settings password</dd>
<dd> [--settingspwfile &lt;file&gt;] provide a file containing the settings password [@&lt;response-file&gt;] load arguments from the given response file (bourne style)</dd></dl>
<p> Commands:</p>
<dl>
<dt>list [--long|-l] [--sorted|-s]</dt>
<dd> vms|runningvms|ostypes|hostdvds|hostfloppies|</dd>
<dt>intnets|bridgedifs|hostonlyifs|natnets|dhcpservers|</dt>
<dd> hostinfo|hostcpuids|hddbackends|hdds|dvds|floppies| usbhost|usbfilters|systemproperties|extpacks| groups|webcams|screenshotformats|cloudproviders| cloudprofiles</dd>
<dt>showvminfo</dt>
<dd> &lt;uuid|vmname&gt; [--details] [--machinereadable]</dd>
<dt>showvminfo</dt>
<dd> &lt;uuid|vmname&gt; <code>--log</code> &lt;idx&gt;</dd>
<dt>registervm</dt>
<dd> &lt;filename&gt;</dd>
<dt>unregistervm</dt>
<dd> &lt;uuid|vmname&gt; [--delete]</dd>
<dt>createvm</dt>
<dd> <code>--name</code> &lt;name&gt; [--groups &lt;group&gt;, &#8230;] [--ostype &lt;ostype&gt;] [--register] [--basefolder &lt;path&gt;] [--uuid &lt;uuid&gt;] [--default]</dd>
<dt>modifyvm</dt>
<dd> &lt;uuid|vmname&gt; [--name &lt;name&gt;] [--groups &lt;group&gt;, &#8230;] [--description &lt;desc&gt;] [--ostype &lt;ostype&gt;] [--iconfile &lt;filename&gt;] [--memory &lt;memorysize in MB&gt;] [--pagefusion on|off] [--vram &lt;vramsize in MB&gt;] [--acpi on|off] [--pciattach 03:04.0] [--pciattach 03:04.0@02:01.0] [--pcidetach 03:04.0] [--ioapic on|off] [--hpet on|off] [--triplefaultreset on|off] [--apic on|off] [--x2apic on|off] [--paravirtprovider none|default|legacy|minimal|</dd>
<dt>hyperv|kvm]</dt>
<dd> [--paravirtdebug &lt;key=value&gt; [,&lt;key=value&gt; &#8230;]] [--hwvirtex on|off] [--nestedpaging on|off] [--largepages on|off] [--vtxvpid on|off] [--vtxux on|off] [--pae on|off] [--longmode on|off] [--ibpb-on-vm-exit on|off] [--ibpb-on-vm-entry on|off] [--spec-ctrl on|off] [--l1d-flush-on-sched on|off] [--l1d-flush-on-vm-entry on|off] [--nested-hw-virt on|off] [--cpu-profile &quot;host|Intel 80[86|286|386]&quot;] [--cpuid-portability-level &lt;0..3&gt; [--cpuid-set &lt;leaf[:subleaf]&gt; &lt;eax&gt; &lt;ebx&gt; &lt;ecx&gt; &lt;edx&gt;] [--cpuid-remove &lt;leaf[:subleaf]&gt;] [--cpuidremoveall] [--hardwareuuid &lt;uuid&gt;] [--cpus &lt;number&gt;] [--cpuhotplug on|off] [--plugcpu &lt;id&gt;] [--unplugcpu &lt;id&gt;] [--cpuexecutioncap &lt;1-100&gt;] [--rtcuseutc on|off] [--graphicscontroller none|vboxvga|vmsvga|vboxsvga] [--monitorcount &lt;number&gt;] [--accelerate3d on|off] [--accelerate2dvideo on|off] [--firmware bios|efi|efi32|efi64] [--chipset ich9|piix3] [--bioslogofadein on|off] [--bioslogofadeout on|off] [--bioslogodisplaytime &lt;msec&gt;] [--bioslogoimagepath &lt;imagepath&gt;] [--biosbootmenu disabled|menuonly|messageandmenu] [--biosapic disabled|apic|x2apic] [--biossystemtimeoffset &lt;msec&gt;] [--biospxedebug on|off] [--boot&lt;1-4&gt; none|floppy|dvd|disk|net&gt;] [--nic&lt;1-N&gt; none|null|nat|bridged|intnet|hostonly|</dd>
<dt>generic|natnetwork]</dt>
<dd> [--nictype&lt;1-N&gt; Am79C970A|Am79C973|</dd>
<dt>82540EM|82543GC|82545EM|</dt>
<dd> virtio]</dd>
<dt>[--cableconnected&lt;1-N&gt; on|off]</dt>
<dd> [--nictrace&lt;1-N&gt; on|off] [--nictracefile&lt;1-N&gt; &lt;filename&gt;] [--nicproperty&lt;1-N&gt; name=[value]] [--nicspeed&lt;1-N&gt; &lt;kbps&gt;] [--nicbootprio&lt;1-N&gt; &lt;priority&gt;] [--nicpromisc&lt;1-N&gt; deny|allow-vms|allow-all] [--nicbandwidthgroup&lt;1-N&gt; none|&lt;name&gt;] [--bridgeadapter&lt;1-N&gt; none|&lt;devicename&gt;] [--hostonlyadapter&lt;1-N&gt; none|&lt;devicename&gt;] [--intnet&lt;1-N&gt; &lt;network name&gt;] [--nat-network&lt;1-N&gt; &lt;network name&gt;] [--nicgenericdrv&lt;1-N&gt; &lt;driver&gt; [--natnet&lt;1-N&gt; &lt;network&gt;|default] [--natsettings&lt;1-N&gt; [&lt;mtu&gt;],[&lt;socksnd&gt;],</dd>
<dt>[&lt;sockrcv&gt;],[&lt;tcpsnd&gt;],</dt>
<dd> [&lt;tcprcv&gt;]]</dd>
<dt>[--natpf&lt;1-N&gt; [&lt;rulename&gt;],tcp|udp,[&lt;hostip&gt;],</dt>
<dd> &lt;hostport&gt;,[&lt;guestip&gt;],&lt;guestport&gt;]</dd>
<dt>[--natpf&lt;1-N&gt; delete &lt;rulename&gt;]</dt>
<dd> [--nattftpprefix&lt;1-N&gt; &lt;prefix&gt;] [--nattftpfile&lt;1-N&gt; &lt;file&gt;] [--nattftpserver&lt;1-N&gt; &lt;ip&gt;] [--natbindip&lt;1-N&gt; &lt;ip&gt; [--natdnspassdomain&lt;1-N&gt; on|off] [--natdnsproxy&lt;1-N&gt; on|off] [--natdnshostresolver&lt;1-N&gt; on|off] [--nataliasmode&lt;1-N&gt; default|[log],[proxyonly],</dd>
<dt>[sameports]]</dt>
<dd> [--macaddress&lt;1-N&gt; auto|&lt;mac&gt;] [--mouse ps2|usb|usbtablet|usbmultitouch] [--keyboard ps2|usb [--uart&lt;1-N&gt; off|&lt;I/O base&gt; &lt;IRQ&gt;] [--uartmode&lt;1-N&gt; disconnected|</dd>
<dt>server &lt;pipe&gt;|</dt>
<dd> client &lt;pipe&gt;| tcpserver &lt;port&gt;| tcpclient &lt;hostname:port&gt;| file &lt;file&gt;| &lt;devicename&gt;]</dd>
<dt>[--uarttype&lt;1-N&gt; 16450|16550A|16750</dt>
<dd> [--lpt&lt;1-N&gt; off|&lt;I/O base&gt; &lt;IRQ&gt;] [--lptmode&lt;1-N&gt; &lt;devicename&gt;] [--guestmemoryballoon &lt;balloonsize in MB&gt;] [--audio none|null|oss|alsa|pulse] [--audioin on|off] [--audioout on|off] [--audiocontroller ac97|hda|sb16] [--audiocodec stac9700|ad1980|stac9221|sb16] [--clipboard disabled|hosttoguest|guesttohost|</dd>
<dt>bidirectional]</dt>
<dd> [--draganddrop disabled|hosttoguest|guesttohost|</dd>
<dt>bidirectional]</dt>
<dd> [--vrde on|off] [--vrdeextpack default|&lt;name&gt; [--vrdeproperty &lt;name=[value]&gt;] [--vrdeport &lt;hostport&gt;] [--vrdeaddress &lt;hostip&gt;] [--vrdeauthtype null|external|guest] [--vrdeauthlibrary default|&lt;name&gt; [--vrdemulticon on|off] [--vrdereusecon on|off] [--vrdevideochannel on|off] [--vrdevideochannelquality &lt;percent&gt;] [--usbohci on|off] [--usbehci on|off] [--usbxhci on|off] [--usbrename &lt;oldname&gt; &lt;newname&gt;] [--snapshotfolder default|&lt;path&gt;] [--teleporter on|off] [--teleporterport &lt;port&gt;] [--teleporteraddress &lt;address|empty&gt; [--teleporterpassword &lt;password&gt;] [--teleporterpasswordfile &lt;file&gt;|stdin] [--tracing-enabled on|off] [--tracing-config &lt;config-string&gt;] [--tracing-allow-vm-access on|off] [--usbcardreader on|off] [--autostart-enabled on|off] [--autostart-delay &lt;seconds&gt;] [--recording on|off] [--recording screens all|&lt;screen ID&gt; [&lt;screen ID&gt; &#8230;]] [--recording filename &lt;filename&gt;] [--recording videores &lt;width&gt; &lt;height&gt;] [--recording videorate &lt;rate&gt;] [--recording videofps &lt;fps&gt;] [--recording maxtime &lt;s&gt;] [--recording maxfilesize &lt;MB&gt;] [--recording opts &lt;key=value&gt; [,&lt;key=value&gt; &#8230;]] [--defaultfrontend default|&lt;name&gt;]</dd>
<dt>clonevm</dt>
<dd> &lt;uuid|vmname&gt; [--snapshot &lt;uuid&gt;|&lt;name&gt;] [--mode machine|machineandchildren|all] [--options link|keepallmacs|keepnatmacs|</dd>
<dt>keepdisknames|keephwuuids]</dt>
<dd> [--name &lt;name&gt;] [--groups &lt;group&gt;, &#8230;] [--basefolder &lt;basefolder&gt;] [--uuid &lt;uuid&gt;] [--register]</dd>
<dt>movevm</dt>
<dd> &lt;uuid|vmname&gt; <code>--type</code> basic [--folder &lt;path&gt;]</dd>
<dt>import</dt>
<dd> &lt;ovfname/ovaname&gt; [--dry-run|-n] [--options keepallmacs|keepnatmacs|importtovdi] [more options] (run with <code>-n</code> to have options displayed</dd>
<dd> for a particular OVF)</dd>
<dt>export</dt>
<dd> &lt;machines&gt; <code>--output</code>|-o &lt;name&gt;.&lt;ovf/ova/tar.gz&gt; [--legacy09|&#8211;ovf09|&#8211;ovf10|&#8211;ovf20|&#8211;opc10] [--manifest] [--iso] [--options manifest|iso|nomacs|nomacsbutnat] [--vsys &lt;number of virtual system&gt;]</dd>
<dt>[--vmname &lt;name&gt;]</dt>
<dd> [--product &lt;product name&gt;] [--producturl &lt;product url&gt;] [--vendor &lt;vendor name&gt;] [--vendorurl &lt;vendor url&gt;] [--version &lt;version info&gt;] [--description &lt;description info&gt;] [--eula &lt;license text&gt;] [--eulafile &lt;filename&gt;]</dd>
<dt>[--cloud &lt;number of virtual system&gt;]</dt>
<dd> [--vmname &lt;name&gt;] [--cloudprofile &lt;cloud profile name&gt;] [--cloudshape &lt;shape&gt;] [--clouddomain &lt;domain&gt;] [--clouddisksize &lt;disk size in GB&gt;] [--cloudbucket &lt;bucket name&gt;] [--cloudocivcn &lt;OCI vcn id&gt;] [--cloudocisubnet &lt;OCI subnet id&gt;] [--cloudkeepobject &lt;true/false&gt;] [--cloudlaunchinstance &lt;true/false&gt;] [--cloudpublicip &lt;true/false&gt;]</dd>
<dt>startvm</dt>
<dd> &lt;uuid|vmname&gt;&#8230; [--type gui|sdl|headless|separate] [-E|&#8211;putenv &lt;NAME&gt;[=&lt;VALUE&gt;]]</dd>
<dt>controlvm</dt>
<dd> &lt;uuid|vmname&gt; pause|resume|reset|poweroff|savestate| acpipowerbutton|acpisleepbutton| keyboardputscancode &lt;hex&gt; [&lt;hex&gt; &#8230;]| keyboardputstring &lt;string1&gt; [&lt;string2&gt; &#8230;]| keyboardputfile &lt;filename&gt;| setlinkstate&lt;1-N&gt; on|off | nic&lt;1-N&gt; null|nat|bridged|intnet|hostonly|generic|</dd>
<dt>natnetwork [&lt;devicename&gt;] |</dt>
<dd> nictrace&lt;1-N&gt; on|off | nictracefile&lt;1-N&gt; &lt;filename&gt; | nicproperty&lt;1-N&gt; name=[value] | nicpromisc&lt;1-N&gt; deny|allow-vms|allow-all | natpf&lt;1-N&gt; [&lt;rulename&gt;],tcp|udp,[&lt;hostip&gt;],</dd>
<dt>&lt;hostport&gt;,[&lt;guestip&gt;],&lt;guestport&gt; |</dt>
<dd> natpf&lt;1-N&gt; delete &lt;rulename&gt; | guestmemoryballoon &lt;balloonsize in MB&gt; | usbattach &lt;uuid&gt;|&lt;address&gt;</dd>
<dt>[--capturefile &lt;filename&gt;] |</dt>
<dd> usbdetach &lt;uuid&gt;|&lt;address&gt; | audioin on|off | audioout on|off | clipboard disabled|hosttoguest|guesttohost|</dd>
<dt>bidirectional |</dt>
<dd> draganddrop disabled|hosttoguest|guesttohost|</dd>
<dt>bidirectional |</dt>
<dd> vrde on|off | vrdeport &lt;port&gt; | vrdeproperty &lt;name=[value]&gt; | vrdevideochannelquality &lt;percent&gt; | setvideomodehint &lt;xres&gt; &lt;yres&gt; &lt;bpp&gt;</dd>
<dt>[[&lt;display&gt;] [&lt;enabled:yes|no&gt; |</dt>
<dd> [&lt;xorigin&gt; &lt;yorigin&gt;]]] |</dd>
<dt>setscreenlayout &lt;display&gt; on|primary &lt;xorigin&gt; &lt;yorigin&gt; &lt;xres&gt; &lt;yres&gt; &lt;bpp&gt; | off</dt>
<dd> screenshotpng &lt;file&gt; [display] | recording on|off | recording screens all|none|&lt;screen&gt;,[&lt;screen&gt;&#8230;] | recording filename &lt;file&gt; | recording videores &lt;width&gt;x&lt;height&gt; | recording videorate &lt;rate&gt; | recording videofps &lt;fps&gt; | recording maxtime &lt;s&gt; | recording maxfilesize &lt;MB&gt; | setcredentials &lt;username&gt;</dd>
<dt><code>--passwordfile</code> &lt;file&gt; | &lt;password&gt;</dt>
<dd> &lt;domain&gt; [--allowlocallogon &lt;yes|no&gt;] |</dd>
<dt>teleport <code>--host</code> &lt;name&gt; <code>--port</code> &lt;port&gt;</dt>
<dd> [--maxdowntime &lt;msec&gt;] [--passwordfile &lt;file&gt; |</dd>
<dt><code>--password</code> &lt;password&gt;] |</dt>
<dd> plugcpu &lt;id&gt; | unplugcpu &lt;id&gt; | cpuexecutioncap &lt;1-100&gt; webcam &lt;attach [path [settings]]&gt; | &lt;detach [path]&gt; | &lt;list&gt; addencpassword &lt;id&gt;</dd>
<dt>&lt;password file&gt;|-</dt>
<dd> [--removeonsuspend &lt;yes|no&gt;]</dd>
<dt>removeencpassword &lt;id&gt;</dt>
<dd> removeallencpasswords changeuartmode&lt;1-N&gt; disconnected|</dd>
<dt>server &lt;pipe&gt;|</dt>
<dd> client &lt;pipe&gt;| tcpserver &lt;port&gt;| tcpclient &lt;hostname:port&gt;| file &lt;file&gt;| &lt;devicename&gt;]</dd>
<dt>discardstate</dt>
<dd> &lt;uuid|vmname&gt;</dd>
<dt>adoptstate</dt>
<dd> &lt;uuid|vmname&gt; &lt;state_file&gt;</dd>
<dt>snapshot</dt>
<dd> &lt;uuid|vmname&gt; take &lt;name&gt; [--description &lt;desc&gt;] [--live]</dd>
<dt>[--uniquename Number,Timestamp,Space,Force] |</dt>
<dd> delete &lt;uuid|snapname&gt; | restore &lt;uuid|snapname&gt; | restorecurrent | edit &lt;uuid|snapname&gt;|&#8211;current</dd>
<dt>[--name &lt;name&gt;]</dt>
<dd> [--description &lt;desc&gt;] |</dd>
<dt>list [--details|&#8211;machinereadable] |</dt>
<dd> showvminfo &lt;uuid|snapname&gt;</dd>
<dt>closemedium</dt>
<dd> [disk|dvd|floppy] &lt;uuid|filename&gt; [--delete]</dd>
<dt>storageattach</dt>
<dd> &lt;uuid|vmname&gt; <code>--storagectl</code> &lt;name&gt; [--port &lt;number&gt;] [--device &lt;number&gt;] [--type dvddrive|hdd|fdd] [--medium none|emptydrive|additions|</dd>
<dt>&lt;uuid|filename&gt;|host:&lt;drive&gt;|iscsi]</dt>
<dd> [--mtype normal|writethrough|immutable|shareable|</dd>
<dt>readonly|multiattach]</dt>
<dd> [--comment &lt;text&gt;] [--setuuid &lt;uuid&gt;] [--setparentuuid &lt;uuid&gt;] [--passthrough on|off] [--tempeject on|off] [--nonrotational on|off] [--discard on|off] [--hotpluggable on|off] [--bandwidthgroup &lt;name&gt;] [--forceunmount] [--server &lt;name&gt;|&lt;ip&gt;] [--target &lt;target&gt;] [--tport &lt;port&gt;] [--lun &lt;lun&gt;] [--encodedlun &lt;lun&gt;] [--username &lt;username&gt;] [--password &lt;password&gt;] [--passwordfile &lt;file&gt;] [--initiator &lt;initiator&gt;] [--intnet]</dd>
<dt>storagectl</dt>
<dd> &lt;uuid|vmname&gt; <code>--name</code> &lt;name&gt; [--add ide|sata|scsi|floppy|sas|usb|pcie] [--controller LSILogic|LSILogicSAS|BusLogic|</dd>
<dt>IntelAHCI|PIIX3|PIIX4|ICH6|I82078|</dt>
<dd> [ USB|NVMe] [--portcount &lt;1-n&gt;] [--hostiocache on|off] [--bootable on|off] [--rename &lt;name&gt;] [--remove]</dd>
<dt>bandwidthctl</dt>
<dd> &lt;uuid|vmname&gt; add &lt;name&gt; <code>--type</code> disk|network</dd>
<dt><code>--limit</code> &lt;megabytes per second&gt;[k|m|g|K|M|G] |</dt>
<dd> set &lt;name&gt;</dd>
<dt><code>--limit</code> &lt;megabytes per second&gt;[k|m|g|K|M|G] |</dt>
<dd> remove &lt;name&gt; | list [--machinereadable] (limit units: k=kilobit, m=megabit, g=gigabit,</dd>
<dd> K=kilobyte, M=megabyte, G=gigabyte)</dd>
<dt>showmediuminfo</dt>
<dd> [disk|dvd|floppy] &lt;uuid|filename&gt;</dd>
<dt>createmedium</dt>
<dd> [disk|dvd|floppy] <code>--filename</code> &lt;filename&gt; [--size &lt;megabytes&gt;|&#8211;sizebyte &lt;bytes&gt;] [--diffparent &lt;uuid&gt;|&lt;filename&gt; [--format VDI|VMDK|VHD] (default: VDI) [--variant Standard,Fixed,Split2G,Stream,ESX,</dd>
<dd> Formatted]</dd>
<dt>modifymedium</dt>
<dd> [disk|dvd|floppy] &lt;uuid|filename&gt; [--type normal|writethrough|immutable|shareable|</dd>
<dt>readonly|multiattach]</dt>
<dd> [--autoreset on|off] [--property &lt;name=[value]&gt;] [--compact] [--resize &lt;megabytes&gt;|&#8211;resizebyte &lt;bytes&gt;] [--move &lt;path&gt;] [--setlocation &lt;path&gt;] [--description &lt;description string&gt;]</dd>
<dt>clonemedium</dt>
<dd> [disk|dvd|floppy] &lt;uuid|inputfile&gt; &lt;uuid|outputfile&gt; [--format VDI|VMDK|VHD|RAW|&lt;other&gt;] [--variant Standard,Fixed,Split2G,Stream,ESX] [--existing]</dd>
<dt>mediumproperty</dt>
<dd> [disk|dvd|floppy] set &lt;uuid|filename&gt; &lt;property&gt; &lt;value&gt;</dd>
<dt>[disk|dvd|floppy] get &lt;uuid|filename&gt;</dt>
<dd> &lt;property&gt;</dd>
<dt>[disk|dvd|floppy] delete &lt;uuid|filename&gt;</dt>
<dd> &lt;property&gt;</dd>
<dt>encryptmedium</dt>
<dd> &lt;uuid|filename&gt; [--newpassword &lt;file&gt;|-] [--oldpassword &lt;file&gt;|-] [--cipher &lt;cipher identifier&gt;] [--newpasswordid &lt;password identifier&gt;]</dd>
<dt>checkmediumpwd</dt>
<dd> &lt;uuid|filename&gt; &lt;pwd file&gt;|-</dd>
<dt>convertfromraw</dt>
<dd> &lt;filename&gt; &lt;outputfile&gt; [--format VDI|VMDK|VHD] [--variant Standard,Fixed,Split2G,Stream,ESX] [--uuid &lt;uuid&gt;]</dd>
<dt>convertfromraw</dt>
<dd> stdin &lt;outputfile&gt; &lt;bytes&gt; [--format VDI|VMDK|VHD] [--variant Standard,Fixed,Split2G,Stream,ESX] [--uuid &lt;uuid&gt;]</dd>
<dt>getextradata</dt>
<dd> global|&lt;uuid|vmname&gt; &lt;key&gt;|[enumerate]</dd>
<dt>setextradata</dt>
<dd> global|&lt;uuid|vmname&gt; &lt;key&gt; [&lt;value&gt;] (no value deletes key)</dd>
<dt>setproperty</dt>
<dd> machinefolder default|&lt;folder&gt; | hwvirtexclusive on|off | vrdeauthlibrary default|&lt;library&gt; | websrvauthlibrary default|null|&lt;library&gt; | vrdeextpack null|&lt;library&gt; | autostartdbpath null|&lt;folder&gt; | loghistorycount &lt;value&gt; defaultfrontend default|&lt;name&gt; logginglevel &lt;log setting&gt; proxymode system|noproxy|manual proxyurl &lt;url&gt;</dd>
<dt>usbfilter</dt>
<dd> add &lt;index,0-N&gt; <code>--target</code> &lt;uuid|vmname&gt;|global <code>--name</code> &lt;string&gt; <code>--action</code> ignore|hold (global filters only) [--active yes|no] (yes) [--vendorid &lt;XXXX&gt;] (null) [--productid &lt;XXXX&gt;] (null) [--revision &lt;IIFF&gt;] (null) [--manufacturer &lt;string&gt;] (null) [--product &lt;string&gt;] (null) [--remote yes|no] (null, VM filters only) [--serialnumber &lt;string&gt;] (null) [--maskedinterfaces &lt;XXXXXXXX&gt;]</dd>
<dt>usbfilter</dt>
<dd> modify &lt;index,0-N&gt; <code>--target</code> &lt;uuid|vmname&gt;|global [--name &lt;string&gt;] [--action ignore|hold] (global filters only) [--active yes|no] [--vendorid &lt;XXXX&gt;|&quot;&quot;] [--productid &lt;XXXX&gt;|&quot;&quot;] [--revision &lt;IIFF&gt;|&quot;&quot;] [--manufacturer &lt;string&gt;|&quot;&quot;] [--product &lt;string&gt;|&quot;&quot;] [--remote yes|no] (null, VM filters only) [--serialnumber &lt;string&gt;|&quot;&quot;] [--maskedinterfaces &lt;XXXXXXXX&gt;]</dd>
<dt>usbfilter</dt>
<dd> remove &lt;index,0-N&gt; <code>--target</code> &lt;uuid|vmname&gt;|global</dd>
<dt>sharedfolder</dt>
<dd> add &lt;uuid|vmname&gt; <code>--name</code> &lt;name&gt; <code>--hostpath</code> &lt;hostpath&gt; [--transient] [--readonly] [--automount]</dd>
<dt>sharedfolder</dt>
<dd> remove &lt;uuid|vmname&gt; <code>--name</code> &lt;name&gt; [--transient]</dd>
<dt>guestproperty</dt>
<dd> get &lt;uuid|vmname&gt; &lt;property&gt; [--verbose]</dd>
<dt>guestproperty</dt>
<dd> set &lt;uuid|vmname&gt; &lt;property&gt; [&lt;value&gt; [--flags &lt;flags&gt;]]</dd>
<dt>guestproperty</dt>
<dd> delete|unset &lt;uuid|vmname&gt; &lt;property&gt;</dd>
<dt>guestproperty</dt>
<dd> enumerate &lt;uuid|vmname&gt; [--patterns &lt;patterns&gt;]</dd>
<dt>guestproperty</dt>
<dd> wait &lt;uuid|vmname&gt; &lt;patterns&gt; [--timeout &lt;msec&gt;] [--fail-on-timeout]</dd>
<dt>guestcontrol</dt>
<dd> &lt;uuid|vmname&gt; [--verbose|-v] [--quiet|-q]</dd>
<dt>[--username &lt;name&gt;] [--domain &lt;domain&gt;]</dt>
<dd> [--passwordfile &lt;file&gt; | <code>--password</code> &lt;password&gt;]</dd>
<dt>run [common-options]</dt>
<dd> [--exe &lt;path to executable&gt;] [--timeout &lt;msec&gt;] [-E|&#8211;putenv &lt;NAME&gt;[=&lt;VALUE&gt;]] [--unquoted-args] [--ignore-operhaned-processes] [--profile] [--no-wait-stdout|&#8211;wait-stdout] [--no-wait-stderr|&#8211;wait-stderr] [--dos2unix] [--unix2dos] <code>&#8212;</code> &lt;program/arg0&gt; [argument1] &#8230; [argumentN]]</dd>
<dt>start [common-options]</dt>
<dd> [--exe &lt;path to executable&gt;] [--timeout &lt;msec&gt;] [-E|&#8211;putenv &lt;NAME&gt;[=&lt;VALUE&gt;]] [--unquoted-args] [--ignore-operhaned-processes] [--profile] <code>&#8212;</code> &lt;program/arg0&gt; [argument1] &#8230; [argumentN]]</dd>
<dt>copyfrom [common-options]</dt>
<dd> [--follow] [-R|&#8211;recursive] &lt;guest-src0&gt; [guest-src1 [&#8230;]] &lt;host-dst&gt;</dd>
<dt>copyfrom [common-options]</dt>
<dd> [--follow] [-R|&#8211;recursive] [--target-directory &lt;host-dst-dir&gt;] &lt;guest-src0&gt; [guest-src1 [&#8230;]]</dd>
<dt>copyto [common-options]</dt>
<dd> [--follow] [-R|&#8211;recursive] &lt;host-src0&gt; [host-src1 [&#8230;]] &lt;guest-dst&gt;</dd>
<dt>copyto [common-options]</dt>
<dd> [--follow] [-R|&#8211;recursive] [--target-directory &lt;guest-dst&gt;] &lt;host-src0&gt; [host-src1 [&#8230;]]</dd>
<dt>mkdir|createdir[ectory] [common-options]</dt>
<dd> [--parents] [--mode &lt;mode&gt;] &lt;guest directory&gt; [&#8230;]</dd>
<dt>rmdir|removedir[ectory] [common-options]</dt>
<dd> [-R|&#8211;recursive] &lt;guest directory&gt; [&#8230;]</dd>
<dt>removefile|rm [common-options] [-f|&#8211;force]</dt>
<dd> &lt;guest file&gt; [&#8230;]</dd>
<dt>mv|move|ren[ame] [common-options]</dt>
<dd> &lt;source&gt; [source1 [&#8230;]] &lt;dest&gt;</dd>
<dt>mktemp|createtemp[orary] [common-options]</dt>
<dd> [--secure] [--mode &lt;mode&gt;] [--tmpdir &lt;directory&gt;] &lt;template&gt;</dd>
<dt>stat [common-options]</dt>
<dd> &lt;file&gt; [&#8230;]</dd>
<dt>guestcontrol</dt>
<dd> &lt;uuid|vmname&gt; [--verbose|-v] [--quiet|-q]</dd>
<dd> list &lt;all|sessions|processes|files&gt; [common-opts]</dd>
<dt>closeprocess [common-options]</dt>
<dd> &lt; <code>--session-id</code> &lt;ID&gt;</dd>
<dt>| <code>--session-name</code> &lt;name or pattern&gt;</dt>
<dd> &lt;PID1&gt; [PID1 [&#8230;]]</dd>
<dt>closesession [common-options]</dt>
<dd> &lt; <code>--all</code> | <code>--session-id</code> &lt;ID&gt;</dd>
<dd> | <code>--session-name</code> &lt;name or pattern&gt; &gt;</dd>
<dt>updatega|updateguestadditions|updateadditions</dt>
<dd> [--source &lt;guest additions .ISO&gt;] [--wait-start] [common-options] [&#8211; [&lt;argument1&gt;] &#8230; [&lt;argumentN&gt;]]</dd>
<dd> watch [common-options]</dd>
<dt>metrics</dt>
<dd> list [*|host|&lt;vmname&gt; [&lt;metric_list&gt;]]</dd>
<dd> (comma-separated)</dd>
<dt>metrics</dt>
<dd> setup [--period &lt;seconds&gt;] (default: 1) [--samples &lt;count&gt;] (default: 1) [--list] [*|host|&lt;vmname&gt; [&lt;metric_list&gt;]]</dd>
<dt>metrics</dt>
<dd> query [*|host|&lt;vmname&gt; [&lt;metric_list&gt;]]</dd>
<dt>metrics</dt>
<dd> enable [--list] [*|host|&lt;vmname&gt; [&lt;metric_list&gt;]]</dd>
<dt>metrics</dt>
<dd> disable [--list] [*|host|&lt;vmname&gt; [&lt;metric_list&gt;]]</dd>
<dt>metrics</dt>
<dd> collect [--period &lt;seconds&gt;] (default: 1) [--samples &lt;count&gt;] (default: 1) [--list] [--detach] [*|host|&lt;vmname&gt; [&lt;metric_list&gt;]]</dd>
<dt>natnetwork</dt>
<dd> add <code>--netname</code> &lt;name&gt; <code>--network</code> &lt;network&gt; [--enable|&#8211;disable] [--dhcp on|off] [--port-forward-4 &lt;rule&gt;] [--loopback-4 &lt;rule&gt;] [--ipv6 on|off] [--port-forward-6 &lt;rule&gt;] [--loopback-6 &lt;rule&gt;]</dd>
<dt>natnetwork</dt>
<dd> remove <code>--netname</code> &lt;name&gt;</dd>
<dt>natnetwork</dt>
<dd> modify <code>--netname</code> &lt;name&gt; [--network &lt;network&gt;] [--enable|&#8211;disable] [--dhcp on|off] [--port-forward-4 &lt;rule&gt;] [--loopback-4 &lt;rule&gt;] [--ipv6 on|off] [--port-forward-6 &lt;rule&gt;] [--loopback-6 &lt;rule&gt;]</dd>
<dt>natnetwork</dt>
<dd> start <code>--netname</code> &lt;name&gt;</dd>
<dt>natnetwork</dt>
<dd> stop <code>--netname</code> &lt;name&gt;</dd>
<dt>natnetwork</dt>
<dd> list [&lt;pattern&gt;]</dd>
<dt>hostonlyif</dt>
<dd> ipconfig &lt;name&gt; [--dhcp | <code>--ip</code>&lt;ipv4&gt; [--netmask&lt;ipv4&gt; (def: 255.255.255.0)] | <code>--ipv6</code>&lt;ipv6&gt; [--netmasklengthv6&lt;length&gt; (def: 64)]] create | remove &lt;name&gt;</dd>
<dt>dhcpserver</dt>
<dd> add|modify <code>--netname</code> &lt;network_name&gt; |</dd>
<dt><code>--ifname</code> &lt;hostonly_if_name&gt;</dt>
<dd> [--ip &lt;ip_address&gt; <code>--netmask</code> &lt;network_mask&gt; <code>--lowerip</code> &lt;lower_ip&gt; <code>--upperip</code> &lt;upper_ip&gt;] [--enable | <code>--disable]</code> [--options [--vm &lt;name&gt; <code>--nic</code> &lt;1-N&gt;]</dd>
<dt><code>--id</code> &lt;number&gt; [--value &lt;string&gt; | <code>--remove]]</code></dt>
<dd> (multiple options allowed after <code>--options</code>)</dd>
<dt>dhcpserver</dt>
<dd> remove <code>--netname</code> &lt;network_name&gt; |</dd>
<dd> <code>--ifname</code> &lt;hostonly_if_name&gt;</dd>
<dt>usbdevsource</dt>
<dd> add &lt;source name&gt; <code>--backend</code> &lt;backend&gt; <code>--address</code> &lt;address&gt;</dd>
<dt>usbdevsource</dt>
<dd> remove &lt;source name&gt;</dd>
<dd> Medium content access:</dd>
<dd> VBoxManage mediumio &lt;[--disk=uuid|filename] | [--dvd=uuid|filename] | [--floppy=uuid|filename]&gt; [--password-file-|filename] formatfat [--quick]</dd>
<dd> VBoxManage mediumio &lt;[--disk=uuid|filename] | [--dvd=uuid|filename] | [--floppy=uuid|filename]&gt; [--password-file-|filename] cat [--hex] [--offset=byte-offset] [--size=bytes] [--output=-|filename]</dd>
<dd> VBoxManage mediumio &lt;[--disk=uuid|filename] | [--dvd=uuid|filename] | [--floppy=uuid|filename]&gt; [--password-file-|filename] stream [--format=image-format] [--variant=image-variant] [--output=-|filename]</dd>
<dd> Introspection and guest debugging:</dd>
<dd> VBoxManage debugvm &lt;uuid|vmname&gt; dumpvmcore [--filename=name]</dd>
<dd> VBoxManage debugvm &lt;uuid|vmname&gt; info &lt;item&gt; [args&#8230;]</dd>
<dd> VBoxManage debugvm &lt;uuid|vmname&gt; injectnmi</dd>
<dd> VBoxManage debugvm &lt;uuid|vmname&gt; log [[--release] | [--debug]] [group-settings&#8230;]</dd>
<dd> VBoxManage debugvm &lt;uuid|vmname&gt; logdest [[--release] | [--debug]] [destinations&#8230;]</dd>
<dd> VBoxManage debugvm &lt;uuid|vmname&gt; logflags [[--release] | [--debug]] [flags&#8230;]</dd>
<dd> VBoxManage debugvm &lt;uuid|vmname&gt; osdetect</dd>
<dd> VBoxManage debugvm &lt;uuid|vmname&gt; osinfo</dd>
<dd> VBoxManage debugvm &lt;uuid|vmname&gt; osdmesg [--lines=lines]</dd>
<dd> VBoxManage debugvm &lt;uuid|vmname&gt; getregisters [--cpu=id] [reg-set.reg-name&#8230;]</dd>
<dd> VBoxManage debugvm &lt;uuid|vmname&gt; setregisters [--cpu=id] [reg-set.reg-name=value&#8230;]</dd>
<dd> VBoxManage debugvm &lt;uuid|vmname&gt; show [[--human-readable] | [--sh-export] | [--sh-eval] | [--cmd-set]] [settings-item&#8230;]</dd>
<dd> VBoxManage debugvm &lt;uuid|vmname&gt; stack [--cpu=id]</dd>
<dd> VBoxManage debugvm &lt;uuid|vmname&gt; statistics [--reset] [--descriptions] [--pattern=pattern]</dd>
<dd> Extension package management:</dd>
<dd> VBoxManage extpack install [--replace] &lt;tarball&gt;</dd>
<dd> VBoxManage extpack uninstall [--force] &lt;name&gt;</dd>
<dd> VBoxManage extpack cleanup</dd>
<dd> Unattended guest OS installation:</dd>
<dd> VBoxManage unattended detect &lt;&#8211;iso=install-iso&gt; [--machine-readable]</dd>
<dd> VBoxManage unattended install &lt;uuid|vmname&gt; &lt;&#8211;iso=install-iso&gt; [--user=login] [--password=password] [--password-file=file] [--full-user-name=name] [--key=product-key] [--install-additions]</dd>
<dd> [--no-install-additions] [--additions-iso=add-iso] [--install-txs] [--no-install-txs] [--validation-kit-iso=testing-iso] [--locale=ll_CC] [--country=CC] [--time-zone=tz] [--hostname=fqdn] [--package-selection-adjustment=keyword] [--dry-run] [--auxiliary-base-path=path] [--image-index=number] [--script-template=file] [--post-install-template=file] [--post-install-command=command] [--extra-install-kernel-parameters=params] [--language=lang] [--start-vm=session-type] </dd>
</dl>

---

title: "virt-p2v(1)"
name: "virt-p2v"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-p2v/"
description: "virt-p2v – Convert a physical machine to use KVM"
---

<p>virt-p2v – Convert a physical machine to use KVM</p> <h2>SYNOPSIS</h2>
<pre><code> virt-p2v
 virt-p2v.iso</code></pre><h2>DESCRIPTION</h2>
<p>Virt-p2v converts a physical machine to run virtualized on KVM, managed by libvirt, OpenStack, oVirt, Red Hat Virtualisation (RHV), or one of the other targets supported by <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1).</p>
<p>Normally you don’t run the virt-p2v program directly. Instead you have to boot the physical machine using the bootable CD-ROM, ISO or PXE image. This bootable image contains the virt-p2v binary and runs it automatically. Booting from a CD-ROM/etc is required because the disks which are being converted must be quiescent. It is not safe to try to convert a running physical machine where other programs may be modifying the disk content at the same time.</p>
<p>This manual page documents running the virt-p2v program. To create the bootable image you should look at <b><a href="/docs/linux/man/1-virt-p2v-make-disk/">virt-p2v-make-disk</a></b>(1) or <b><a href="/docs/linux/man/1-virt-p2v-make-kickstart/">virt-p2v-make-kickstart</a></b>(1).</p> <h2>NETWORK SETUP</h2>
<p>Virt-p2v runs on the physical machine which you want to convert. It has to talk to another server called the &quot;conversion server&quot; which must have <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1) installed on it. It always talks to the conversion server over SSH:</p>

<pre> ┌──────────────┐                  ┌─────────────────┐
 │ virt-p2v     │                  │ virt-v2v        │
 │ (physical    │  ssh connection  │ (conversion     │
 │  server)   ╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍▶ server)       │
 └──────────────┘                  └─────────────────┘
</pre>
<p>The virt-v2v program on the conversion server does the actual conversion (physical to virtual, and virtual to virtual conversions are sufficiently similar that we use the same program to do both).</p>
<p>The SSH connection is always initiated from the physical server. All data is transferred over the SSH connection. In terms of firewall and network configuration, you only need to ensure that the physical server has access to a port (usually TCP port 22) on the conversion server. Note that the physical machine may reconnect several times during the conversion process.</p>
<p>The reverse port forwarding feature of ssh (ie. &quot;ssh -R&quot;) is required by virt-p2v, and it will not work if this is disabled on the conversion server. (&quot;AllowTcpForwarding&quot; must be &quot;yes&quot; in the <b><a href="/docs/linux/man/5-sshd_config/">sshd_config</a></b>(5) file on the conversion server).</p>
<p>The scp (secure copy) feature of ssh is required by virt-p2v so it can send over small files (this is <i>not</i> the method by which disks are copied).</p>
<p>The conversion server does not need to be a physical machine. It could be a virtual machine, as long as it has sufficient memory and disk space to do the conversion, and as long as the physical machine can connect directly to its SSH port. (See also &quot;Resource requirements&quot; in <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1)).</p>
<p>Because all of the data on the physical server’s hard drive(s) has to be copied over the network, the speed of conversion is largely determined by the speed of the network between the two machines.</p> <h2>GUI INTERACTIVE CONFIGURATION</h2>
<p>When you start virt-p2v, you'll see a graphical configuration dialog that walks you through connection to the conversion server, asks for the password, which local hard disks you want to convert, and other things like the name of the guest to create and the number of virtual CPUs to give it.</p> <h3>SSH CONFIGURATION DIALOG</h3>
<p>When virt-p2v starts up in GUI mode, the first dialog looks like this:</p>

<pre> ┌─────────────────────────────────────────────────────────────┐
 │                           virt-p2v                          │
 │                                                             │
 │ Conversion server: [____________________________] : [22___] │
 │                                                             │
 │         User name: [root__________________________________] │
 │                                                             │
 │          Password: [______________________________________] │
 │                                                             │
 │  SSH Identity URL: [______________________________________] │
 │                                                             │
</pre>
<p>In the fields above, you must enter the details of the conversion server: the hostname, SSH port number, remote user name, and either the password or SSH identity (private key) URL. The conversion server must have an up to date version of virt-v2v.</p>
<p>Normally you must log in to the conversion server as root, but if you check the following box:</p>

<pre> │                                                             │
 │                    [ ] Use sudo when running virt-v2v       │
 │                                                             │
</pre>
<p>then you can log in as another user, and virt-p2v will use the <b><a href="/docs/linux/man/8-sudo/">sudo</a></b>(8) command to elevate privileges to root. Note that sudo must not require a password.</p>
<p>It is also possible to run virt-v2v on the conversion server entirely as non-root, but output modes may be limited. Consult the <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1) manual page for details.</p>
<p>At the bottom of the dialog are these buttons:</p>

<pre> │                                                             │
 │                     [ Test connection ]                     │
 │                                                             │
 │ [ Configure network ] [ XTerm ] [ About virt-p2v ] [ Next ] │
 │                                                             │
 └─────────────────────────────────────────────────────────────┘
</pre>
<p>You must press the &quot;Test connection&quot; button first to test the SSH connection to the conversion server. If that is successful (ie. you have supplied the correct server name, user name, password, etc., and a suitable version of virt-v2v is available remotely) then press the &quot;Next&quot; button to move to the next dialog.</p>
<p>You can use the &quot;Configure network&quot; button if you need to assign a static IP address to the physical machine, or use Wifi, bonding or other network features.</p>
<p>The &quot;XTerm&quot; button opens a shell which can be used for diagnostics, manual network configuration, and so on.</p> <h3>DISK AND NETWORK CONFIGURATION DIALOG</h3>
<p>The second configuration dialog lets you configure the details of conversion, including what to convert and where to send the guest.</p>
<p>In the left hand column, starting at the top, the target properties let you select the name of the guest (ie. after conversion) and how many virtual CPUs and how much RAM to give it. The defaults come from the physical machine, and you can usually leave them unchanged:</p>

<pre> ┌─────────────────────────────────────── ─ ─ ─ ─
 │ Target properties:
 │
 │        Name: [hostname______________]
 │
 │     # vCPUs: [4_____________________]
 │
 │ Memory (MB): [16384_________________]
 │
</pre>
<p>The second panel on the left controls the virt-v2v output options. To understand these options it is a really good idea to read the <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1) manual page. You can leave the options at the default to create a guest as a disk image plus libvirt XML file located in <i>/var/tmp</i> on the conversion host. This is a good idea if you are a first-time virt-p2v user.</p>

<pre> │
 │ Virt-v2v output options:
 │
 │          Output to (-o): [local             ▼]
 │
 │      Output conn. (-oc): [___________________]
 │
 │    Output storage (-os): [/var/tmp___________]
 │
 │     Output format (-of): [___________________]
 │
 │ Output allocation (-oa): [sparse            ▼]
 │
 │     Misc. options (-oo): [___________________]
 │
</pre>
<p>All output options and paths are relative to the conversion server (<i>not</i> to the physical server).</p>
<p>Note that the &quot;Misc. options&quot; text entry behaves differently from the other text entries -- its format is identical to that of the &quot;p2v.output.misc&quot; kernel command line option. Namely, the text entry contains a comma-separated list of miscellaneous, output-specific options. (Do not put spaces around the commas!) Each element in the list is of the form &quot;OPTION=VALUE&quot;, and each element is passed to virt-v2v as a standalone <i>-oo OPTION=VALUE</i> option.</p>
<p>Finally in the left hand column is an information box giving the version of virt-p2v (on the physical server) and virt-v2v (on the conversion server). You should supply this information when reporting bugs.</p>
<p>In the right hand column are three panels which control what hard disks, removable media devices, and network interfaces, will be created in the output guest. Normally leaving these at the default settings is fine.</p>

<pre> ─ ─ ──────────────────────────────────────────────────┐
     Fixed hard disks                                  │
                                                       │
     Convert  Device                                   │
     [✔]      sda                                      │
              1024G HITACHI                            │
              s/n 12345                                │
     [✔]      sdb                                      │
              119G HITACHI                             │
              s/n 12346                                │
                                                       │
</pre>
<p>Normally you would want to convert all hard disks. If you want virt-p2v to completely ignore a local hard disk, uncheck it. The hard disk that contains the operating system must be selected. If a hard disk is part of a RAID array or LVM volume group (VG), then either all hard disks in that array/VG must be selected, or none of them.</p>

<pre>                                                       │
     Removable media                                   │
                                                       │
     Convert  Device                                   │
     [✔]      sr0                                      │
                                                       │
</pre>
<p>If the physical machine has CD or DVD drives, then you can use the Removable media panel to create corresponding drives on the guest after conversion. Note that any data CDs/DVDs which are mounted in the drives are <i>not</i> copied over.</p>
<p>At the bottom of the dialog, the &quot;Refresh disks&quot; button instructs virt-p2v to re-enumerate the fixed hard disks and the removable media drives. (Note that the button will also reset the currently active selections in both of those panels.) This button is useful in combination with the &quot;XTerm&quot; button on the &quot;SSH CONFIGURATION DIALOG&quot;: in the XTerm window, you can expose further block devices to the kernel (such as LUNs from iSCSI targets), and the &quot;Refresh disks&quot; button allows virt-p2v to learn about all the block devices again.</p>

<pre>                                                       │
     Network interfaces                                │
                                                       │
     Convert  Device Connect to virtual network        │
     [✔]      em1    [default________________________] │
     [ ]      wlp3s0 [default________________________] │
                                                       │
</pre>
<p>In the Network interfaces panel, select the network interfaces that should be created in the guest after conversion. You can also connect these to target hypervisor networks (for further information about this feature, see &quot;Networks and bridges&quot; in <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1)).</p>
<p>On supported hardware, left-clicking on the device name (eg. &quot;em1&quot;) causes a light to start flashing on the physical interface, allowing the interface to be identified by the operator.</p>
<p>When you are ready to begin the conversion, press the &quot;Start conversion&quot; button:</p>

<pre>                                                       │
     [ Back ]  [ Refresh disks ]  [ Start conversion ] │
                                                       │
 ─ ─ ──────────────────────────────────────────────────┘
</pre> <h3>CONVERSION RUNNING DIALOG</h3>
<p>When conversion is running you will see this dialog:</p>

<pre> ┌────────────────────────────────────────────────────────┐
 │                      virt-p2v                          │
 │                                                        │
 │  ┌──────────────────────────────────────────────────┐  │
 │  │                                                 ▲│  │
 │  │                                                  │  │
 │  │                                                  │  │
 ∼  ∼                                                  ∼  ∼
 │  │                                                  │  │
 │  │                                                  │  │
 │  │                                                 ▼│  │
 │  └──────────────────────────────────────────────────┘  │
 │                                                        │
 │ Log files ... to /tmp/virt-p2v-xxx                     │
 │                                                        │
 │ Doing conversion ...                                   │
 │                                                        │
 │                                 [ Cancel conversion ]  │
 │                                                        │
 └────────────────────────────────────────────────────────┘
</pre>
<p>In the main scrolling area you will see messages from the virt-v2v process.</p>
<p>Below the main area, virt-p2v shows you the location of the directory on the conversion server that contains log files and other debugging information. Below that is the current status and a button for cancelling conversion.</p>
<p>Once conversion has finished, you should shut down the physical machine. If conversion is successful, you should never reboot it.</p> <h2>KERNEL COMMAND LINE CONFIGURATION</h2>
<p>If you don’t want to configure things using the graphical UI, an alternative is to configure through the kernel command line. This is especially convenient if you are converting a lot of physical machines which are booted using PXE.</p>
<p>Where exactly you set command line arguments depends on your PXE implementation, but for pxelinux you put them in the &quot;APPEND&quot; field in the <i>pxelinux.cfg</i> file. For example:</p>

<pre> DEFAULT p2v
 TIMEOUT 20
 PROMPT 0
 LABEL p2v
   KERNEL vmlinuz0
   APPEND initrd=initrd0.img [....] p2v.server=conv.example.com p2v.password=secret p2v.o=libvirt
</pre>
<p>You have to set some or all of the following command line arguments:</p>
<dl> 
<dt><b>p2v.remote.server=SERVER</b></dt> 
 
<dt><b>p2v.server=SERVER</b></dt> 
<dd>The name or IP address of the conversion server. <p>This is always required if you are using the kernel configuration method. If virt-p2v does not find this on the kernel command line then it switches to the GUI (interactive) configuration method.</p> </dd> 
<dt><b>p2v.remote.port=PORT</b></dt> 
 
<dt><b>p2v.port=PORT</b></dt> 
<dd>The SSH port number on the conversion server (default: 22).</dd> 
<dt><b>p2v.auth.username=USERNAME</b></dt> 
 
<dt><b>p2v.username=USERNAME</b></dt> 
<dd>The SSH username that we log in as on the conversion server (default: &quot;root&quot;).</dd> 
<dt><b>p2v.auth.password=PASSWORD</b></dt> 
 
<dt><b>p2v.password=PASSWORD</b></dt> 
<dd>The SSH password that we use to log in to the conversion server. <p>The default is to try with no password. If this fails then virt-p2v will ask the user to type the password (probably several times during conversion).</p> <p>This setting is ignored if &quot;p2v.auth.identity.url&quot; is present.</p> </dd> 
<dt><b>p2v.auth.identity.url=URL</b></dt> 
 
<dt><b>p2v.identity=URL</b></dt> 
<dd>Provide a URL pointing to an SSH identity (private key) file. The URL is interpreted by <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1) so any URL that curl supports can be used here, including &quot;https://&quot; and &quot;file://&quot;. For more information on using SSH identities, see &quot;SSH IDENTITIES&quot; below. <p>If &quot;p2v.auth.identity.url&quot; is present, it overrides &quot;p2v.auth.password&quot;. There is no fallback.</p> </dd> 
<dt><b>p2v.auth.sudo</b></dt> 
 
<dt><b>p2v.sudo</b></dt> 
<dd>Use &quot;p2v.sudo&quot; to tell virt-p2v to use <b><a href="/docs/linux/man/8-sudo/">sudo</a></b>(8) to gain root privileges on the conversion server after logging in as a non-root user (default: do not use sudo).</dd> 
<dt><b>p2v.guestname=GUESTNAME</b></dt> 
 
<dt><b>p2v.name=GUESTNAME</b></dt> 
<dd>The name of the guest that is created. The default is to try to derive a name from the physical machine’s hostname (if possible) else use a randomly generated name.</dd> 
<dt><b>p2v.vcpu.phys_topo</b></dt> 
<dd>Copy the physical machine's complete CPU topology (sockets, cores and threads) to the guest. Disabled by default. If disabled, the &quot;p2v.vcpu.cores&quot; setting takes effect.</dd> 
<dt><b>p2v.vcpu.cores=N</b></dt> 
<dd>This setting is ignored if &quot;p2v.vcpu.phys_topo&quot; is enabled. Otherwise, it specifies the flat number of vCPU cores to give to the guest (placing all of those cores into a single socket, and exposing one thread per core). The default value is the number of online logical processors on the physical machine.</dd> 
<dt><b>p2v.memory=n(M|G)</b></dt> 
<dd>The size of the guest memory. You must specify the unit such as megabytes or gigabytes by using for example &quot;p2v.memory=1024M&quot; or &quot;p2v.memory=1G&quot;. <p>The default is to use the same amount of RAM as on the physical machine.</p> </dd> 
<dt><b>p2v.cpu.vendor=VENDOR</b></dt> 
<dd>The vCPU vendor, eg. &quot;Intel&quot; or &quot;AMD&quot;. The default is to use the same CPU vendor as the physical machine.</dd> 
<dt><b>p2v.cpu.model=MODEL</b></dt> 
<dd>The vCPU model, eg. &quot;IvyBridge&quot;. The default is to use the same CPU model as the physical machine.</dd> 
<dt><b>p2v.cpu.acpi</b></dt> 
<dd>Whether to enable ACPI in the remote virtual machine. The default is to use the same as the physical machine.</dd> 
<dt><b>p2v.cpu.apic</b></dt> 
<dd>Whether to enable APIC in the remote virtual machine. The default is to use the same as the physical machine.</dd> 
<dt><b>p2v.cpu.pae</b></dt> 
<dd>Whether to enable PAE in the remote virtual machine. The default is to use the same as the physical machine.</dd> 
<dt><b>p2v.rtc.basis=(unknown|utc|localtime)</b></dt> 
<dd>Set the basis of the Real Time Clock in the virtual machine. The default is to try to detect this setting from the physical machine.</dd> 
<dt><b>p2v.rtc.offset=[+|-]HOURS</b></dt> 
<dd>The offset of the Real Time Clock from UTC. The default is to try to detect this setting from the physical machine.</dd> 
<dt><b>p2v.disks=sda,sdb,...</b></dt> 
<dd>A list of physical hard disks to convert, for example:  <pre> p2v.disks=sda,sdc
    </pre> <p>The default is to convert all local hard disks that are found.</p> </dd> 
<dt><b>p2v.removable=sra,srb,...</b></dt> 
<dd>A list of removable media to convert. The default is to create virtual removable devices for every physical removable device found. Note that the content of removable media is never copied over.</dd> 
<dt><b>p2v.interfaces=em1,...</b></dt> 
<dd>A list of network interfaces to convert. The default is to create virtual network interfaces for every physical network interface found.</dd> 
<dt><b>p2v.network_map=interface:target,...</b></dt> 
 
<dt><b>p2v.network=interface:target,...</b></dt> 
<dd>Controls how network interfaces are connected to virtual networks on the target hypervisor. The default is to connect all network interfaces to the target &quot;default&quot; network. <p>You give a comma-separated list of &quot;interface:target&quot; pairs, plus optionally a default target. For example:</p>  <pre> p2v.network=em1:ovirtmgmt
    </pre> <p>maps interface &quot;em1&quot; to target network &quot;ovirtmgmt&quot;.</p>  <pre> p2v.network=em1:ovirtmgmt,em2:management,other
    </pre> <p>maps interface &quot;em1&quot; to &quot;ovirtmgmt&quot;, and &quot;em2&quot; to &quot;management&quot;, and any other interface that is found to &quot;other&quot;.</p> </dd> 
<dt><b>p2v.output.type=(libvirt|local|...)</b></dt> 
 
<dt><b>p2v.o=(libvirt|local|...)</b></dt> 
<dd>Set the output mode. This is the same as the virt-v2v <i>-o</i> option. See &quot;OPTIONS&quot; in <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1). <p>If not specified, the default is &quot;local&quot;, and the converted guest is written to <i>/var/tmp</i>.</p> </dd> 
<dt><b>p2v.output.allocation=(none|sparse|preallocated)</b></dt> 
 
<dt><b>p2v.oa=(none|sparse|preallocated)</b></dt> 
<dd>Set the output allocation mode. This is the same as the virt-v2v <i>-oa</i> option. See &quot;OPTIONS&quot; in <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1).</dd> 
<dt><b>p2v.output.connection=URI</b></dt> 
 
<dt><b>p2v.oc=URI</b></dt> 
<dd>Set the output connection libvirt URI. This is the same as the virt-v2v <i>-oc</i> option. See &quot;OPTIONS&quot; in <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1) and http://libvirt.org/uri.html</dd> 
<dt><b>p2v.output.format=(raw|qcow2|...)</b></dt> 
 
<dt><b>p2v.of=(raw|qcow2|...)</b></dt> 
<dd>Set the output format. This is the same as the virt-v2v <i>-of</i> option. See &quot;OPTIONS&quot; in <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1).</dd> 
<dt><b>p2v.output.storage=STORAGE</b></dt> 
 
<dt><b>p2v.os=STORAGE</b></dt> 
<dd>Set the output storage. This is the same as the virt-v2v <i>-os</i> option. See &quot;OPTIONS&quot; in <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1). <p>If not specified, the default is <i>/var/tmp</i> (on the conversion server).</p> </dd> 
<dt><b>p2v.output.misc=OPTION=VALUE,...</b></dt> 
 
<dt><b>p2v.oo=OPTION=VALUE,...</b></dt> 
<dd>Set miscellaneous output option(s) related to the selected output mode. This is the same as the virt-v2v <i>-oo</i> option; each &quot;OPTION=VALUE&quot; element in the list will be turned into a separate <i>-oo OPTION=VALUE</i> option on the virt-v2v command line. See &quot;OPTIONS&quot; in <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1).</dd> 
<dt><b>p2v.pre=COMMAND</b></dt> 
 
<dt><b>p2v.pre=&quot;COMMAND ARG ...&quot;</b></dt> 
<dd>Select a pre-conversion command to run. Any command or script can be specified here. If the command contains spaces, you must quote the whole command with double quotes. The default is not to run any command.</dd> 
<dt><b>p2v.post=poweroff</b></dt> 
 
<dt><b>p2v.post=reboot</b></dt> 
 
<dt><b>p2v.post=COMMAND</b></dt> 
 
<dt><b>p2v.post=&quot;COMMAND ARG ...&quot;</b></dt> 
<dd>Select a post-conversion command to run if conversion is successful. This can be any command or script. If the command contains spaces, you must quote the whole command with double quotes. <p><i>If</i> virt-p2v is running as root, <i>and</i> the command line was set from <i>/proc/cmdline</i> (not <i>--cmdline</i>), then the default is to run the <b><a href="/docs/linux/man/8-poweroff/">poweroff</a></b>(8) command. Otherwise the default is not to run any command.</p> </dd> 
<dt><b>p2v.fail=COMMAND</b></dt> 
 
<dt><b>p2v.fail=&quot;COMMAND ARG ...&quot;</b></dt> 
<dd>Select a post-conversion command to run if conversion fails. Any command or script can be specified here. If the command contains spaces, you must quote the whole command with double quotes. The default is not to run any command.</dd> 
<dt><b>ip=dhcp</b></dt> 
<dd>Use DHCP for configuring the network interface (this is the default).</dd>
</dl> <h2>SSH IDENTITIES</h2>
<p>As a somewhat more secure alternative to password authentication, you can use an SSH identity (private key) for authentication.</p>
<p>First create a key pair. It must have an empty passphrase:</p>

<pre> ssh-keygen -t rsa -N '' -f id_rsa
</pre>
<p>This creates a private key (&quot;id_rsa&quot;) and a public key (&quot;id_rsa.pub&quot;) pair.</p>
<p>The public key should be appended to the &quot;authorized_keys&quot; file on the virt-v2v conversion server (usually to &quot;/root/.ssh/authorized_keys&quot;).</p>
<p>For distributing the private key, there are four scenarios from least secure to most secure:</p>
<dl> 
<dt>1.</dt> 
<dd>Not using SSH identities at all, ie. password authentication. <p>Anyone who can sniff the PXE boot parameters from the network or observe the password some other way can log in to the virt-v2v conversion server.</p> </dd> 
<dt>2.</dt> 
<dd>SSH identity embedded in the virt-p2v ISO or disk image. In the GUI, use:  <pre> │          Password: [    &lt;leave this field blank&gt;       ] │
 │                                                          │
 │  SSH Identity URL: [file:///var/tmp/id_rsa_____________] │
    </pre> <p>or on the kernel command line:</p>  <pre> p2v.identity=file:///var/tmp/id_rsa
    </pre> <p>The SSH private key can still be sniffed from the network if using standard PXE.</p> </dd> 
<dt>3.</dt> 
<dd>SSH identity downloaded from a website. In the GUI, use:  <pre> │          Password: [    &lt;leave this field blank&gt;       ] │
 │                                                          │
 │  SSH Identity URL: [https://internal.example.com/id_rsa] │
    </pre> <p>or on the kernel command line:</p>  <pre> p2v.identity=https://internal.example.com/id_rsa
    </pre> <p>Anyone could still download the private key and use it to log in to the virt-v2v conversion server, but you could provide some extra security by configuring the web server to only allow connections from P2V machines.</p> <p>Note that <b><a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a></b>(1) creates the &quot;id_rsa&quot; (private key) file with mode 0600. If you simply copy the file to a webserver, the webserver will not serve it. It will reply with &quot;403 Forbidden&quot; errors. You will need to change the mode of the file to make it publicly readable, for example by using:</p>  <pre> chmod 0644 id_rsa
    </pre> </dd> 
<dt>4.</dt> 
<dd>SSH identity embedded in the virt-p2v ISO or disk image (like 2.), <i>and</i> use of secure PXE, PXE over separate physical network, or sneakernet to distribute virt-p2v to the physical machine.</dd>
</dl>
<p>Both <b><a href="/docs/linux/man/1-virt-p2v-make-disk/">virt-p2v-make-disk</a></b>(1) and <b><a href="/docs/linux/man/1-virt-p2v-make-kickstart/">virt-p2v-make-kickstart</a></b>(1) have the same option <i>--inject-ssh-identity</i> for injecting the private key into the virt-p2v disk image / ISO. See also the following manual sections:</p>
<p>&quot;ADDING AN SSH IDENTITY&quot; in <b><a href="/docs/linux/man/1-virt-p2v-make-disk/">virt-p2v-make-disk</a></b>(1)</p>
<p>&quot;ADDING AN SSH IDENTITY&quot; in <b><a href="/docs/linux/man/1-virt-p2v-make-kickstart/">virt-p2v-make-kickstart</a></b>(1)</p> <h2>ACCESSING ISCSI DEVICES</h2>
<p>In case the disk that contains the operating system, or other disks that you want to convert, are LUNs of remote iSCSI targets, follow the steps below so that virt-p2v can learn about said disks. Note that this procedure depends on the use of the GUI.</p>
<p>The guide below is roughly based on the RHEL9 product documentation.</p>
<dl> 
<dt>1.</dt> 
<dd>Open a shell in an XTerm window, using the &quot;XTerm&quot; button of the &quot;SSH CONFIGURATION DIALOG&quot;. <p>(Note that the XTerm window(s) persist while you advance to further dialogs in virt-p2v, therefore it's unnecessary to jump back and forth between virt-p2v dialogs just for entering additional shell commands in the XTerm window(s).)</p> </dd> 
<dt>2.</dt> 
<dd>Using &quot;vi&quot; or another text editor, set the iSCSI initiator name in <i>/etc/iscsi/initiatorname.iscsi</i>, for example:  <pre> InitiatorName=iqn.1994-05.com.redhat:846e82c634
    </pre> <p>If the file does not exist, create it. (Remember that this file is part of the virt-p2v Live environment, therefore saving it does not modify any hard disks.)</p> </dd> 
<dt>3.</dt> 
<dd>Configure any further iSCSI initiator details <i>completely</i> that are required by the iSCSI target that you intend to log in to; that is, before you issue the first &quot;iscsiadm&quot; command below. This includes the CHAP user name and password if the target authenticates the initiator with CHAP, and the reverse direction CHAP user name and password too, if you want to ascertain the identity of the target on the initiator as well (this is called &quot;mutual authentication&quot;). <p>Completing the configuration at this stage is important because the first &quot;iscsiadm&quot; command will start up the &quot;iscsid&quot; service, and configuration changes with that service already running will not (or may not) take effect until/unless you restart the service using &quot;systemctl&quot;.</p> </dd> 
<dt>4.</dt> 
<dd>Discover the iSCSI targets offered by the desired host:  <pre> iscsiadm -m discovery -t st -p IP_ADDRESS
    </pre> <p>The command should respond with a two-column list of targets. The symbolic target names are in the right hand side column, for example:</p>  <pre>     10.64.24.179:3260,1 iqn.2006-04.example:444
    </pre> </dd> 
<dt>5.</dt> 
<dd>Picking an appropriate target from the right hand side column of the previous step's output, log in to the target:  <pre> iscsiadm -m node -T TARGET -l
    </pre> <p>This command will inform you whether the login attempt was successful.</p> </dd> 
<dt>6.</dt> 
<dd>In case the login succeeds, a scan for LUNs on the iSCSI target will commence at once. There are two pitfalls here. One, dependent on network characteristics, the scan may take several (tens of) seconds. Two, even if the login succeeds, ACLs on the target may <i>silently</i> prevent the initiator from seeing particular LUNs -- meaning that no new <i>/dev/sdX</i> nodes will appear. This is why it is important to get the initiator name (and, potentially, CHAP authentication) correct at the very beginning of this procedure. <p>Verify the results of the target scan with the &quot;dmesg&quot; command, and/or with</p>  <pre> ls -l /dev/disk/by-path/ip-*-iscsi-*-lun-*
    </pre> <p>If these symlinks exist, containing the &quot;IP_ADDRESS&quot; from step 4 and the &quot;TARGET&quot; name from step 5 in their filenames, then the target scan has successfully found the corresponding LUNs.</p> </dd> 
<dt>7.</dt> 
<dd>Once the remote LUNs have been successfully enumerated, click the &quot;Refresh disks&quot; button in the &quot;DISK AND NETWORK CONFIGURATION DIALOG&quot;.</dd>
</dl> <h2>COMMON PROBLEMS</h2> <h3>Timeouts</h3>
<p>As described below (see &quot;HOW VIRT-P2V WORKS&quot;) virt-p2v makes several long-lived ssh connections to the conversion server. If these connections time out then virt-p2v will fail.</p>
<p>To test if a timeout might be causing problems, open an XTerm on the virt-p2v machine, &quot;ssh root@<i>conversion-server</i>&quot;, and leave it for at least an hour. If the session disconnects without you doing anything, then there is a timeout which you should turn off.</p>
<p>Timeouts happen because:</p>
<dl> 
<dt>&quot;TIMEOUT&quot; or &quot;TMOUT&quot; environment variable</dt> 
<dd>Check if one of these environment variables is set in the root shell on the conversion server.</dd> 
<dt>sshd &quot;ClientAlive*&quot; setting</dt> 
<dd>Check for &quot;ClientAlive*&quot; settings in &quot;/etc/ssh/sshd_config&quot; on the conversion server.</dd> 
<dt>Firewall or NAT settings</dt> 
<dd>Check if there is a firewall or NAT box between virt-p2v and the conversion server, and if this firewall drops idle connections after a too-short time. <p>virt-p2v ≥ 1.36 attempts to work around firewall timeouts by sending ssh keepalive messages every 5 minutes.</p> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display help.</dd> 
<dt><b>--cmdline=CMDLINE</b></dt> 
<dd>This is used for debugging. Instead of parsing the kernel command line from <i>/proc/cmdline</i>, parse the string parameter &quot;CMDLINE&quot;.</dd> 
<dt><b>--colors</b></dt> 
 
<dt><b>--colours</b></dt> 
<dd>Use ANSI colour sequences to colourize messages. This is the default when the output is a tty. If the output of the program is redirected to a file, ANSI colour sequences are disabled unless you use this option.</dd> 
<dt><b>--iso</b></dt> 
<dd>This flag is passed to virt-p2v when it is launched inside the virt-p2v ISO environment, ie. when it is running on a real physical machine (and thus not when testing). It enables various dangerous features such as the Shutdown popup button.</dd> 
<dt><b>--test-disk=/PATH/TO/DISK.IMG</b></dt> 
<dd>For testing or debugging purposes, replace <i>/dev/sda</i> with a local file. You must use an absolute path. Note that the &quot;Refresh disks&quot; button will be disabled in the &quot;DISK AND NETWORK CONFIGURATION DIALOG&quot; of the GUI.</dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>In libguestfs ≥ 1.33.41, debugging is always enabled on the conversion server, and this option does nothing.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Display version number and exit.</dd>
</dl> <h2>HOW VIRT-P2V WORKS</h2>
<p><b>Note this section is not normative.</b> We may change how virt-p2v works at any time in the future.</p>
<p>As described above, virt-p2v runs on a physical machine, interrogates the user or the kernel command line for configuration, and then establishes one or more ssh connections to the virt-v2v conversion server. The ssh connections are interactive shell sessions to the remote host, but the commands sent are generated entirely by virt-p2v itself, not by the user. For data transfer, virt-p2v will use the reverse port forward feature of ssh (ie. &quot;ssh -R&quot;).</p>
<p>It will first make one or more test connections, which are used to query the remote version of virt-v2v and its features. The test connections are closed before conversion begins.</p>

<pre> ┌──────────────┐                      ┌─────────────────┐
 │ virt-p2v     │                      │ virt-v2v        │
 │ (physical    │  control connection  │ (conversion     │
 │  server)   ╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍▶ server)       │
 └──────────────┘                      └─────────────────┘
</pre>
<p>Once virt-p2v is ready to start conversion, it will open a single ssh control connection. It first sends a mkdir command to create a temporary directory on the conversion server. The directory name is randomly chosen and is displayed in the GUI. It has the form:</p>

<pre> /tmp/virt-p2v-YYYYMMDD-XXXXXXXX
</pre>
<p>where &quot;YYYYMMDD&quot; is the current date, and the ‘X’s are random characters.</p>
<p>Into this directory are written various files which include:</p>
<dl> 
<dt><i>dmesg</i></dt> 
 
<dt><i>lscpu</i></dt> 
 
<dt><i>lspci</i></dt> 
 
<dt><i>lsscsi</i></dt> 
 
<dt><i>lsusb</i></dt> 
<dd><i>(before conversion)</i> <p>The output of the corresponding commands (ie <b><a href="/docs/linux/man/1-dmesg/">dmesg</a></b>(1), <b><a href="/docs/linux/man/1-lscpu/">lscpu</a></b>(1) etc) on the physical machine.</p> <p>The dmesg output is useful for detecting problems such as missing device drivers or firmware on the virt-p2v ISO. The others are useful for debugging novel hardware configurations.</p> </dd> 
<dt><i>environment</i></dt> 
<dd><i>(before conversion)</i> <p>The content of the environment where <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1) will run.</p> </dd> 
<dt><i>name</i></dt> 
<dd><i>(before conversion)</i> <p>The name (usually the hostname) of the physical machine.</p> </dd> 
<dt><i>physical.xml</i></dt> 
<dd><i>(before conversion)</i> <p>Libvirt XML describing the physical machine. It is used to pass data about the physical source host to <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1) via the <i>-i libvirtxml</i> option.</p> <p>Note this is not &quot;real&quot; libvirt XML (and must <b>never</b> be loaded into libvirt, which would reject it anyhow). Also it is not the same as the libvirt XML which virt-v2v generates in certain output modes.</p> </dd> 
<dt><i>p2v-version</i></dt> 
 
<dt><i>v2v-version</i></dt> 
<dd><i>(before conversion)</i> <p>The versions of virt-p2v and virt-v2v respectively.</p> </dd> 
<dt><i>status</i></dt> 
<dd><i>(after conversion)</i> <p>The final status of the conversion. 0 if the conversion was successful. Non-zero if the conversion failed.</p> </dd> 
<dt><i>time</i></dt> 
<dd><i>(before conversion)</i> <p>The start date/time of conversion.</p> </dd> 
<dt><i>virt-v2v-conversion-log.txt</i></dt> 
<dd><i>(during/after conversion)</i> <p>The conversion log. This is just the output of the virt-v2v command on the conversion server. If conversion fails, you should examine this log file, and you may be asked to supply the <b>complete</b>, <b>unedited</b> log file in any bug reports or support tickets.</p> </dd> 
<dt><i>virt-v2v-wrapper.sh</i></dt> 
<dd><i>(before conversion)</i> <p>This is the wrapper script which is used when running virt-v2v. For interest only, do not attempt to run this script yourself.</p> </dd>
</dl>
<p>Before conversion actually begins, virt-p2v then makes one or more further ssh connections to the server for data transfer.</p>
<p>The transfer protocol used currently is NBD (Network Block Device), which is proxied over ssh. The NBD server is <b>nbdkit</b>(1), with <b>nbdkit-file-plugin</b>(1) and socket activation.</p>
<p>There is one ssh connection per physical hard disk on the source machine (the common case — a single hard disk — is shown below):</p>

<pre> ┌──────────────┐                      ┌─────────────────┐
 │ virt-p2v     │                      │ virt-v2v        │
 │ (physical    │  control connection  │ (conversion     │
 │  server)   ╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍▶ server)       │
 │              │                      │                 │
 │              │  data connection     │                 │
 │            ╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍▶               │
 │ nbdkit  ← ─┘ │                      │└─ ← NBD         │
 │ /dev/sda     │                      │     requests    │
 ∼              ∼                      ∼                 ∼
 └──────────────┘                      └─────────────────┘
</pre>
<p>Although the ssh data connection is originated from the physical server and terminates on the conversion server, in fact NBD requests flow in the opposite direction. This is because the reverse port forward feature of ssh (&quot;ssh -R&quot;) is used to open a port on the loopback interface of the conversion server which is proxied back by ssh to nbdkit running on the physical machine. The effect is that virt-v2v via libguestfs can open nbd connections which directly read the hard disk(s) of the physical server.</p>
<p>Two layers of protection are used to ensure that there are no writes to the hard disks: Firstly, the nbdkit <i>-r</i> (readonly) option is used. Secondly libguestfs creates an overlay on top of the NBD connection which stores writes in a temporary file on the conversion file.</p>
<p>The long &quot;virt-v2v -i libvirtxml physical.xml ...&quot; command is wrapped inside a wrapper script and uploaded to the conversion server. The final step is to run this wrapper script, in turn running the virt-v2v command. The virt-v2v command references the <i>physical.xml</i> file (see above), which in turn references the NBD listening port(s) of the data connection(s).</p>
<p>Output from the virt-v2v command (messages, debugging etc) is saved in the log file on the conversion server. Only informational messages are sent back over the control connection to be displayed in the graphical UI.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-virt-p2v-make-disk/">virt-p2v-make-disk</a></b>(1), <b><a href="/docs/linux/man/1-virt-p2v-make-kickstart/">virt-p2v-make-kickstart</a></b>(1), <b>virt-p2v-make-kiwi</b>(1), <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1), <b>nbdkit</b>(1), <b>nbdkit-file-plugin</b>(1), <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1), <b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8), <b><a href="/docs/linux/man/5-sshd_config/">sshd_config</a></b>(5), http://libguestfs.org/.</p> <h2>AUTHORS</h2>
<p>Matthew Booth</p>
<p>John Eckersberg</p>
<p>Richard W.M. Jones http://people.redhat.com/~rjones/</p>
<p>Mike Latimer</p>
<p>Pino Toscano</p>
<p>Tingting Zheng</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009-2019 Red Hat Inc.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>BUGS</h2>
<p>To get a list of bugs against libguestfs (which include virt-p2v), use this link: https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>To report a new bug against libguestfs, use this link: https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>When reporting a bug, please supply:</p>
<ul> <li>The version of virt-p2v.</li> <li>Where you got virt-p2v (eg. which Linux distro, compiled from source, etc)</li> <li>Describe the bug accurately and give a way to reproduce it.</li>
</ul>

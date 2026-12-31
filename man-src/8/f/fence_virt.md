---
title: "fence_virt(8)"
name: "fence_virt"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fence_virt/"
description: "fence_virt – Fence agent for virtual machines"
---

<p>fence_virt – Fence agent for virtual machines</p> <h2>DESCRIPTION</h2>
<p>fence_virt is a Power Fencing agent which can be used with virtual machines.</p>
<p>NOTE: reboot-action does not power on nodes that are powered off.</p>
<p>The fence agent accepts options on the command line as well as from stdin. Fenced sends parameters through stdin when it execs the agent. The agent can be run by itself with command line options. This is useful for testing and for turning outlets on or off from scripts.</p>
<p>Vendor URL: https://libvirt.org</p> <h2>PARAMETERS</h2>

<dl> 
<dt><b>-d</b></dt> 
<dd>Specify (stdin) or increment (command line) debug level 	</dd> 
<dt><b>-D</b></dt> 
<dd>Serial device (default=/dev/ttyS1) (Default Value: /dev/ttyS1) 	</dd> 
<dt><b>-P</b></dt> 
<dd>Serial Parameters (default=115200,8N1) (Default Value: 115200,8N1) 	</dd> 
<dt><b>-A</b></dt> 
<dd>VM Channel IP address (default=10.0.2.179) (Default Value: 10.0.2.179) </dd> 
<dt><b>-p</b></dt> 
<dd>TCP, Multicast, VMChannel, or VM socket port (default=1229) (Default Value: 1229) 	</dd> 
<dt><b>-n</b></dt> 
<dd>Virtual Machine (domain name) to fence This parameter is always required. </dd> 
<dt><b>-o</b></dt> 
<dd>Fencing action (null, off, on, [reboot], status, list, list-status, monitor, validate-all, metadata) (Default Value: reboot) 	</dd> 
<dt><b>-t</b></dt> 
<dd>Fencing timeout (in seconds; default=30) (Default Value: 30) 	</dd> 
<dt><b>-T</b></dt> 
<dd>IP address to connect to in TCP mode (default=127.0.0.1 / ::1) (Default Value: 127.0.0.1) 	</dd> 
<dt><b>-S</b></dt> 
<dd>vm socket CID to connect to in vsock mode (Default Value: 2) 	</dd> 
<dt><b>-C</b></dt> 
<dd>Authentication (none, sha1, [sha256], sha512) (Default Value: sha256) </dd> 
<dt><b>-c</b></dt> 
<dd>Packet hash strength (none, sha1, [sha256], sha512) (Default Value: sha256) 	</dd> 
<dt><b>-k</b></dt> 
<dd>Shared key file (default=/etc/cluster/fence_xvm.key) (Default Value: /etc/cluster/fence_xvm.key) 	</dd> 
<dt><b>-w</b></dt> 
<dd>Fencing delay (in seconds; default=0) (Default Value: 0) 	  </dd>
</dl> <h2>ACTIONS</h2>

<dl> 
<dt><b>null </b></dt> 
<dd>The operational behavior of this is not known. 	</dd> 
<dt><b>on </b></dt> 
<dd>Power on machine. 	</dd> 
<dt><b>off </b></dt> 
<dd>Power off machine. 	</dd> 
<dt><b>reboot </b></dt> 
<dd>Reboot machine. 	</dd> 
<dt><b>metadata </b></dt> 
<dd>Display the XML metadata describing this resource. 	</dd> 
<dt><b>status </b></dt> 
<dd>This returns the status of the plug/virtual machine. 	</dd> 
<dt><b>monitor </b></dt> 
<dd>Check the health of fence device 	</dd> 
<dt><b>list </b></dt> 
<dd>List available plugs with aliases/virtual machines if there is support for more then one device. Returns N/A otherwise. 	</dd> 
<dt><b>list-status </b></dt> 
<dd>List available plugs with aliases/virtual machines and their power state if it can be obtained without additional commands. 	</dd> 
<dt><b>validate-all </b></dt> 
<dd>Validate if all required parameters are entered.  </dd>
</dl> <h2>STDIN PARAMETERS</h2>

<dl> 
<dt><b>debug</b></dt> 
<dd>Specify (stdin) or increment (command line) debug level 	</dd> 
<dt><b>serial_device</b></dt> 
<dd>Serial device (default=/dev/ttyS1) (Default Value: /dev/ttyS1) 	</dd> 
<dt><b>serial_params</b></dt> 
<dd>Serial Parameters (default=115200,8N1) (Default Value: 115200,8N1) 	</dd> 
<dt><b>channel_address</b></dt> 
<dd>VM Channel IP address (default=10.0.2.179) (Default Value: 10.0.2.179) </dd> 
<dt><b>ipport</b></dt> 
<dd>TCP, Multicast, VMChannel, or VM socket port (default=1229) (Default Value: 1229) 	</dd> 
<dt><b>plug</b></dt> 
<dd>Virtual Machine (domain name) to fence This parameter is always required. Obsoletes: port 	 	</dd> 
<dt><b>action</b></dt> 
<dd>Fencing action (null, off, on, [reboot], status, list, list-status, monitor, validate-all, metadata) (Default Value: reboot) 	</dd> 
<dt><b>timeout</b></dt> 
<dd>Fencing timeout (in seconds; default=30) (Default Value: 30) 	</dd> 
<dt><b>ipaddr</b></dt> 
<dd>IP address to connect to in TCP mode (default=127.0.0.1 / ::1) (Default Value: 127.0.0.1) 	</dd> 
<dt><b>vsock</b></dt> 
<dd>vm socket CID to connect to in vsock mode (Default Value: 2) 	</dd> 
<dt><b>auth</b></dt> 
<dd>Authentication (none, sha1, [sha256], sha512) (Default Value: sha256) </dd> 
<dt><b>hash</b></dt> 
<dd>Packet hash strength (none, sha1, [sha256], sha512) (Default Value: sha256) 	</dd> 
<dt><b>key_file</b></dt> 
<dd>Shared key file (default=/etc/cluster/fence_xvm.key) (Default Value: /etc/cluster/fence_xvm.key) 	</dd> 
<dt><b>delay</b></dt> 
<dd>Fencing delay (in seconds; default=0) (Default Value: 0) 	</dd>
</dl>

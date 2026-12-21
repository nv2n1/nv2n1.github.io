---
title: "vdpa-dev(8)"
name: "vdpa-dev"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vdpa-dev/"
description: "vdpa-dev – vdpa device configuration"
---

<p>vdpa-dev – vdpa device configuration</p> <h2>SYNOPSIS</h2>
<p>vdpa dev [ OPTIONS ] { COMMAND| help }</p><p>OPTIONS := { -V[ersion] }</p><p>vdpa dev show [ DEV ]</p><p>vdpa dev help</p><p>vdpa dev add name NAME mgmtdev MGMTDEV [ device_features DEVICE_FEATURES ] [ mac MACADDR ] [ mtu MTU ] [ max_vqp MAX_VQ_PAIRS ]</p><p>vdpa dev del DEV</p><p>vdpa dev config show [ DEV ]</p><p>vdpa dev vstats show DEV qidx QUEUE_INDEX</p><p>vdpa dev set name NAME mac [ MACADDR ]</p><h2>DESCRIPTION</h2> <h3>vdpa dev show - display vdpa device attributes</h3>
<p><i>DEV</i> - specifies the vdpa device to show. If this argument is omitted all devices are listed.</p>
<p> <br/> Format is: <br/> VDPA_DEVICE_NAME</p>
 <h3>vdpa dev add - add a new vdpa device.</h3>
<dl> 
<dt><b>name</b><i> NAME</i></dt> 
<dd>Name of the new vdpa device to add.  </dd> 
<dt><b>mgmtdev</b><i> MGMTDEV</i></dt> 
<dd>Name of the management device to use for device addition.  </dd>
</dl>
<p><b>device_features</b><i> DEVICE_FEATURES</i> Specifies the virtio device features bit-mask that is provisioned for the new vdpa device.</p>
<p>The bits can be found under include/uapi/linux/virtio*.h.</p>
<p>See macros such as VIRTIO_F_ and VIRTIO_XXX (e.g., NET)_F_ for specific bit values.</p>
<p>This is optional.</p>
<p><b>mac</b><i> MACADDR</i> - specifies the mac address for the new vdpa device. This is applicable only for the network type of vdpa device. This is optional.</p>
<p><b>mtu</b><i> MTU</i> - specifies the mtu for the new vdpa device. This is applicable only for the network type of vdpa device. This is optional.</p>
 <h3>vdpa dev del - Delete the vdpa device.</h3>
<p><i>DEV</i> - specifies the vdpa device to delete.</p>
 <h3>vdpa dev config show - Show configuration of specific device or all devices.</h3>
<p><i>DEV</i> - specifies the vdpa device to show its configuration. If this argument is omitted all devices configuration is listed.</p>
<p> <br/> Format is: <br/> VDPA_DEVICE_NAME</p>
 <h3>vdpa dev vstats show - show vendor specific statistics</h3>
<p>Shows vendor specific statistics for the given device and virtqueue index. The information is presented as name-value pairs where name is the name of the field and value is a numeric value for it.</p>

<dl> 
<dt><b>DEV</b></dt> 
<dd>- specifies the vdpa device to query  </dd> 
<dt><b>qidx</b><i> QUEUE_INDEX</i></dt> 
<dd>- specifies the virtqueue index to query  </dd>
</dl> <h3>vdpa dev set - set the configuration to the vdpa device.</h3>
<p><b>name</b><i> NAME</i> - Name of the vdpa device to configure.</p>
<p><b>mac</b><i> MACADDR</i> - specifies the mac address for the vdpa device. This is applicable only for the network type of vdpa device.</p>
 <h2>EXAMPLES</h2>
<p>vdpa dev show</p>
<p>Shows all vdpa devices on the system.</p>
<p>vdpa dev show foo</p>
<p>Shows the specified vdpa device.</p>
<p>vdpa dev add name foo mgmtdev vdpa_sim_net</p>
<p>Add the vdpa device named foo on the management device vdpa_sim_net.</p>
<p>vdpa dev add name foo mgmtdev vdpa_sim_net device_features 0x300020000</p>
<p>Add the vdpa device named foo on the management device vdpa_sim_net with device_features of 0x300020000.</p>
<p>vdpa dev add name foo mgmtdev vdpa_sim_net mac 00:11:22:33:44:55</p>
<p>Add the vdpa device named foo on the management device vdpa_sim_net with mac address of 00:11:22:33:44:55.</p>
<p>vdpa dev add name foo mgmtdev vdpa_sim_net mac 00:11:22:33:44:55 mtu 9000</p>
<p>Add the vdpa device named foo on the management device vdpa_sim_net with mac address of 00:11:22:33:44:55 and mtu of 9000 bytes.</p>
<p>vdpa dev add name foo mgmtdev auxiliary/mlx5_core.sf.1 mac 00:11:22:33:44:55 max_vqp 8</p>
<p>Add the vdpa device named foo on the management device auxiliary/mlx5_core.sf.1 with mac address of 00:11:22:33:44:55 and max 8 virtqueue pairs.</p>
<p>vdpa dev del foo</p>
<p>Delete the vdpa device named foo which was previously created.</p>
<p>vdpa dev config show foo</p>
<p>Shows the vdpa device configuration of device named foo.</p>
<p>vdpa dev vstats show vdpa0 qidx 1</p>
<p>Shows vendor specific statistics information for vdpa device vdpa0 and virtqueue index 1</p>
<p>vdpa dev set name vdpa0 mac 00:11:22:33:44:55</p>
<p>Set a specific MAC address to vdpa device vdpa0</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-vdpa/">vdpa</a></b>(8), <b><a href="/docs/linux/man/8-vdpa-mgmtdev/">vdpa-mgmtdev</a></b>(8),</p>
 <h2>AUTHOR</h2>
<p>Parav Pandit &lt;parav@nvidia.com&gt;</p>

---
title: "devlink-port(8)"
name: "devlink-port"
section: "8"
letter: "d"
url: "/docs/linux/man/8-devlink-port/"
description: "devlink-port – devlink port configuration"
---

<p>devlink-port – devlink port configuration</p> <h2>SYNOPSIS</h2>
<p>devlink [ OPTIONS ] port { COMMAND | help }</p><p>OPTIONS := { -V[ersion] | -n[no-nice-names] }</p><p>devlink port set DEV/PORT_INDEX [ type { eth | ib | auto } ]</p><p>devlink port split DEV/PORT_INDEX count COUNT</p><p>devlink port unsplit DEV/PORT_INDEX</p><p>devlink port show [ DEV/PORT_INDEX ]</p><p>devlink port health { show | recover | diagnose | dump | set }</p><p>devlink port add { DEV | DEV/PORT_INDEX } [ flavour FLAVOUR ] [ pfnum PFNUMBER ] [ sfnum SFNUMBER ] [ controller CNUM ]</p><p>devlink port del DEV/PORT_INDEX</p><p>devlink port function set DEV/PORT_INDEX [ hw_addr ADDR ] [ state { active | inactive } ] [ roce { enable | disable } ] [ migratable { enable | disable } ] [ ipsec_crypto { enable | disable } ] [ ipsec_packet { enable | disable } ] [ max_io_eqs EQS ]</p><p>devlink port function rate { show | set | add | del | help }</p><p>devlink dev param set DEV/PORT_INDEX name PARAMETER value VALUE cmode { runtime | driverinit | permanent }</p><p>devlink dev param show [ DEV/PORT_INDEX name PARAMETER ]</p><p>devlink port help</p><h2>DESCRIPTION</h2> <h3>devlink port set - change devlink port attributes</h3>
<p><i>DEV/PORT_INDEX</i> - specifies the devlink port to operate on.</p>
<p> <br/> Format is: <br/> BUS_NAME/BUS_ADDRESS/PORT_INDEX</p>

<dl> 
<dt><b>type</b> { <b>eth</b> | <b>ib</b> | <b>auto</b> } </dt> 
<dd>Set port type. <p><i>eth</i> - Ethernet</p> <p><i>ib</i> - Infiniband</p> <p><i>auto</i> - autoselect</p>  </dd>
</dl> <h3>devlink port split - split devlink port into more</h3>
<p><i>DEV/PORT_INDEX</i> - specifies the devlink port to operate on.</p>

<dl> 
<dt><b>count</b><i> COUNT</i></dt> 
<dd>Number of ports to split into.  </dd>
</dl> <h3>devlink port unsplit - unsplit previously split devlink port</h3>
<p>Could be performed on any split port of the same split group.</p>

<p><i>DEV/PORT_INDEX</i> - specifies the devlink port to operate on.</p>
 <h3>devlink port show - display devlink port attributes</h3>
<p><i>DEV/PORT_INDEX</i> - specifies the devlink port to show. If this argument is omitted all ports are listed.</p>
 <h3>devlink port health - devlink health reporting and recovery</h3>
<p>Is an alias for <b><a href="/docs/linux/man/8-devlink-health/">devlink-health</a></b>(8).</p>
 <h3>devlink port add - add a devlink port</h3>
<p><i>DEV</i> - specifies the devlink device to operate on, or</p>

<p><i>DEV/PORT_INDEX</i> - specifies the devlink port index to use for the requested new port. This is optional. When omitted, driver allocates unique port index.</p>

<dl> 
<dt><b>flavour</b> { <b>pcipf</b> | <b>pcisf</b> } </dt> 
<dd>set port flavour <p><i>pcipf</i> - PCI PF port</p> <p><i>pcisf</i> - PCI SF port</p>  </dd> 
<dt><b>pfnum</b><i> PFNUMBER </i></dt> 
<dd>Specifies the PCI PF number on which to create an SF device.  </dd> 
<dt><b>sfnum</b><i> SFNUMBER </i></dt> 
<dd>Specifies sfnumber to assign to the device of the SF. This field is optional for those devices which support auto assignment of the SF number.  </dd> 
<dt><b>controller</b><i> CNUM </i></dt> 
<dd>Specifies controller number for which the SF port is created. This field is optional. It is used only when SF port is created for the external controller.  </dd>
</dl> <h3>devlink port function set - Set the port function attribute(s).</h3>
<p><i>DEV/PORT_INDEX</i> - specifies the devlink port to operate on.</p>

<dl> 
<dt><b>hw_addr</b><i> ADDR</i></dt> 
<dd>Hardware address of the function to set. This is an Ethernet MAC address when port type is Ethernet.  </dd> 
<dt><b>state</b> { <b>active</b> | <b>inactive</b> } </dt> 
<dd>New state of the function to change to. <p><i>active</i> - Once configuration of the function is done, activate the function.</p> <p><i>inactive</i> - To inactivate the function and its device(s), set to inactive.</p>  </dd> 
<dt><b>roce</b> { <b>enable</b> | <b>disable</b> } </dt> 
<dd>Set the RoCE capability of the function.  </dd> 
<dt><b>migratable</b> { <b>enable</b> | <b>disable</b> } </dt> 
<dd>Set the migratable capability of the function.  </dd> 
<dt><b>ipsec_crypto</b> { <b>enable</b> | <b>disable</b> } </dt> 
<dd>Set the IPsec crypto offload capability of the function. Controls XFRM state crypto operation (Encrypt/Decrypt) offload.  </dd> 
<dt><b>ipsec_packet</b> { <b>enable</b> | <b>disable</b> } </dt> 
<dd>Set the IPsec packet offload capability of the function. Controls XFRM state and policy offload (Encrypt/Decrypt operation and IPsec encapsulation).  </dd> 
<dt><b>max_io_eqs</b> EQS</dt> 
<dd>Set the maximum number of IO event queues of the function.  </dd>
</dl> <h3>devlink port del - delete a devlink port</h3>
<p><i>DEV/PORT_INDEX</i> - specifies the devlink port to delete.</p>
 <h3>devlink port param set - set new value to devlink port configuration parameter</h3>
<p><i>DEV/PORT_INDEX</i> - specifies the devlink port to operate on.</p>

<dl> 
<dt><b>name</b><i> PARAMETER</i></dt> 
<dd>Specify parameter name to set.  </dd> 
<dt><b>value</b><i> VALUE</i></dt> 
<dd>New value to set.  </dd> 
<dt><b>cmode</b> { <b>runtime</b> | <b>driverinit</b> | <b>permanent</b> } </dt> 
<dd>Configuration mode in which the new value is set. <p><i>runtime</i> - Set new value while driver is running. This configuration mode doesn't require any reset to apply the new value.</p> <p><i>driverinit</i> - Set new value which will be applied during driver initialization. This configuration mode requires restarting the driver by devlink reload command to apply the new value.</p> <p><i>permanent</i> - New value is written to device's non-volatile memory. This configuration mode requires hard reset to apply the new value.</p>  </dd>
</dl> <h3>devlink port param show - display devlink port supported configuration parameters attributes</h3>
<p><i>DEV/PORT_INDEX</i> - specifies the devlink port to operate on.</p>
<p><b>name</b> <i>PARAMETER</i> Specify parameter name to show. If this argument, as well as port index, are omitted - all parameters supported by devlink device ports are listed.</p>
 <h3>devlink port function rate - manage devlink rate objects</h3>
<p>Is an alias for <b><a href="/docs/linux/man/8-devlink-rate/">devlink-rate</a></b>(8).</p>
 <h2>EXAMPLES</h2>
<p>devlink port show</p>
<p>Shows the state of all devlink ports on the system.</p>
<p>devlink port show pci/0000:01:00.0/1</p>
<p>Shows the state of specified devlink port.</p>
<p>devlink port set pci/0000:01:00.0/1 type eth</p>
<p>Set type of specified devlink port to Ethernet.</p>
<p>devlink port split pci/0000:01:00.0/1 count 4</p>
<p>Split the specified devlink port into four ports.</p>
<p>devlink port unsplit pci/0000:01:00.0/1</p>
<p>Unsplit the specified previously split devlink port.</p>
<p>devlink port health show</p>
<p>Shows status and configuration of all supported reporters registered on all devlink ports.</p>
<p>devlink port health show pci/0000:01:00.0/1 reporter tx</p>
<p>Shows status and configuration of tx reporter registered on pci/0000:01:00.0/1 devlink port.</p>
<p>devlink port add pci/0000:06:00.0 flavour pcisf pfnum 0 sfnum 88</p>
<p>Add a devlink port of flavour PCI SF on PCI PF having number 0 with SF number 88. To make use of the function an example sequence is to add a port, configure the function attribute and activate the function. Once function usage is completed, inactivate the function and finally delete the port. When there is desire to reuse the port without deletion, it can be reconfigured and activated again when function is in inactive state and function's operational state is detached.</p>
<p>devlink port del pci/0000:06:00.0/1</p>
<p>Delete previously created devlink port. It is recommended to first deactivate the function if the function supports state management.</p>
<p>devlink port function set pci/0000:01:00.0/1 hw_addr 00:00:00:11:22:33</p>
<p>Configure hardware address of the PCI function represented by devlink port. If the port supports change in function state, hardware address must be configured before activating the function.</p>
<p>devlink port function set pci/0000:01:00.0/1 state active</p>
<p>Activate the function. This will initiate the function enumeration and driver loading.</p>
<p>devlink port function set pci/0000:01:00.0/1 state inactive</p>
<p>Deactivate the function. This will initiate the function teardown which results in driver unload and device removal.</p>
<p>devlink port function set pci/0000:01:00.0/1 roce enable</p>
<p>This will enable the RoCE functionality of the function.</p>
<p>devlink port function set pci/0000:01:00.0/1 migratable enable</p>
<p>This will enable the migratable functionality of the function.</p>
<p>devlink port function set pci/0000:01:00.0/1 ipsec_crypto enable</p>
<p>This will enable the IPsec crypto offload functionality of the function.</p>
<p>devlink port function set pci/0000:01:00.0/1 ipsec_packet enable</p>
<p>This will enable the IPsec packet offload functionality of the function.</p>
<p>devlink port function set pci/0000:01:00.0/1 max_io_eqs 4</p>
<p>This will set the maximum number of IO event queues of the function to 4.</p>
<p>devlink port function set pci/0000:01:00.0/1 hw_addr 00:00:00:11:22:33 state active</p>
<p>Configure hardware address and also activate the function. When a function is activated together with other configuration in a single command, all the configuration is applied first before changing the state to active.</p>
<p>devlink dev param show</p>
<p>Shows (dumps) all the port parameters across all the devices registered in the devlink.</p>
<p>devlink dev param set pci/0000:01:00.0/1 name internal_error_reset value true cmode runtime</p>
<p>Sets the parameter internal_error_reset of specified devlink port (#1) to true.</p>
<p>devlink port add pci/0000:06:00.0 flavour pcisf pfnum 0 sfnum 88 controller 1</p>
<p>Add a devlink port of flavour PCI SF on controller 1 which has PCI PF of number 0 with SF number 88. To make use of the function an example sequence is to add a port, configure the function attribute and activate the function. Once the function usage is completed, deactivate the function and finally delete the port. When there is desire to reuse the port without deletion, it can be reconfigured and activated again when function is in inactive state and function's operational state is detached.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-devlink/">devlink</a></b>(8), <b><a href="/docs/linux/man/8-devlink-dev/">devlink-dev</a></b>(8), <b><a href="/docs/linux/man/8-devlink-sb/">devlink-sb</a></b>(8), <b><a href="/docs/linux/man/8-devlink-monitor/">devlink-monitor</a></b>(8), <b><a href="/docs/linux/man/8-devlink-health/">devlink-health</a></b>(8),</p>
 <h2>AUTHOR</h2>
<p>Jiri Pirko &lt;jiri@mellanox.com&gt;</p>

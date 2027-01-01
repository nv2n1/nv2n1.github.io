---
title: "Sys::Virt(3)"
name: "sys-virt"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-virt/"
description: "Sys::Virt – Represent and manage a libvirt hypervisor connection"
---

<p>Sys::Virt – Represent and manage a libvirt hypervisor connection</p> <h2>SYNOPSIS</h2>
<pre><code>  my $conn = Sys::Virt-&gt;new(uri =&gt; $uri);
  my @domains = $conn-&gt;list_domains();
  foreach my $dom (@domains) {
    print "Domain ", $dom-&gt;get_id, " ", $dom-&gt;get_name, "\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>The Sys::Virt module provides a Perl XS binding to the libvirt virtual machine management APIs. This allows machines running within arbitrary virtualization containers to be managed with a consistent API.</p> <h2>CALLBACK HANDLING</h2>
<p>Each callback registration routine returns a $callbackID (except for &quot;domain_event_register&quot; and &quot;register_close_callback&quot;). This return value must be retained and used for callback deregistration.</p>
<p><b>IMPORTANT:</b> All callbacks must be deregistered (including the ones registered using &quot;domain_event_register&quot; and &quot;register_close_callback&quot;); failing to do so prevents the &quot;Sys::Virt&quot; object from being garbage collected and the connection to &quot;libvirtd&quot; from being closed.</p> <h2>ERROR HANDLING</h2>
<p>Any operations in the Sys::Virt API which have failure scenarios will result in an instance of the Sys::Virt::Error module being thrown. To catch these errors, simply wrap the method in an eval block:</p>

<pre>  eval { my $conn = Sys::Virt-&gt;new(uri =&gt; $uri); };
  if ($@) {
    print STDERR &quot;Unable to open connection to $addr&quot; . $@-&gt;message . &quot;\n&quot;;
  }
</pre>
<p>For details of the information contained in the error objects, consult the Sys::Virt::Error manual page.</p> <h2>METHODS</h2>
<dl> 
<dt>my $conn = Sys::Virt-&gt;new(uri =&gt; $uri, readonly =&gt; $ro, flags =&gt; $flags);</dt> 
<dd>Attach to the virtualization host identified by &quot;uri&quot;. The &quot;uri&quot; parameter may be omitted, in which case the default connection made will be to the local Xen hypervisor. Some example URIs include:</dd>
</dl> <dl> 
<dt>xen:///</dt> 
<dd>Xen on the local machine</dd> 
<dt>test:///default</dt> 
<dd>Dummy &quot;in memory&quot; driver for test suites</dd> 
<dt>qemu:///system</dt> 
<dd>System-wide driver for QEMU / KVM virtualization</dd> 
<dt>qemu:///session</dt> 
<dd>Per-user driver for QEMU virtualization</dd> 
<dt>qemu+tls://somehost/system</dt> 
<dd>System-wide QEMU driver on &quot;somehost&quot; using TLS security</dd> 
<dt>xen+tcp://somehost/</dt> 
<dd>Xen driver on &quot;somehost&quot; using TCP / SASL security</dd>
</dl> <p>For further details consult &quot;http://libvirt.org/uri.html&quot;</p>
<p>If the optional &quot;readonly&quot; parameter is supplied, then an unprivileged connection to the hypervisor will be attempted. If it is not supplied, then it defaults to making a fully privileged connection to the hypervisor. If the calling application is not running as root, it may be necessary to provide authentication callbacks.</p>
<p>If the optional &quot;auth&quot; parameter is set to a non-zero value, authentication will be enabled during connection, using the default set of credential gathering callbacks. The default callbacks prompt for credentials on the console, so are not suitable for graphical applications. For such apps a custom implementation should be supplied. The &quot;credlist&quot; parameter should be an array reference listing the set of credential types that will be supported. The credential constants in this module can be used as values in this list. The &quot;callback&quot; parameter should be a subroutine reference containing the code necessary to gather the credentials. When invoked it will be supplied with a single parameter, an array reference of requested credentials. The elements of the array are hash references, with keys &quot;type&quot; giving the type of credential, &quot;prompt&quot; giving a user descriptive user prompt, &quot;challenge&quot; giving name of the credential required. The answer should be collected from the user, and returned by setting the &quot;result&quot; key. This key may already be set with a default result if applicable</p>
<p>As a simple example returning hardcoded credentials</p>

<pre>    my $uri  = &quot;qemu+tcp://192.168.122.1/system&quot;;
    my $username = &quot;test&quot;;
    my $password = &quot;123456&quot;;
    my $con = Sys::Virt-&gt;new(uri =&gt; $uri,
                             auth =&gt; 1,
                             credlist =&gt; [
                               Sys::Virt::CRED_AUTHNAME,
                               Sys::Virt::CRED_PASSPHRASE,
                             ],
                             callback =&gt;
         sub {
               my $creds = shift;
               foreach my $cred (@{$creds}) {
                  if ($cred-&gt;{type} == Sys::Virt::CRED_AUTHNAME) {
                      $cred-&gt;{result} = $username;
                  }
                  if ($cred-&gt;{type} == Sys::Virt::CRED_PASSPHRASE) {
                      $cred-&gt;{result} = $password;
                  }
               }
               return 0;
         });
</pre>
<p>For backwards compatibility with earlier releases, the &quot;address&quot; parameter is accepted as a synonym for the &quot;uri&quot; parameter. The use of &quot;uri&quot; is recommended for all newly written code.</p> <dl> 
<dt>$conn-&gt;set_identity($identity, $flags=0)</dt> 
<dd>Change the identity that is used for access control over the connection. Normally the remote daemon will use the identity associated with the UNIX domain socket that the app opens. Only a privileged client is usually able to override this. The $identity should be a hash reference whose keys are one of the IDENTITY constants. The $flags parameter is currently unused, and defaults to 0 if omitted.</dd> 
<dt>my $st = $conn-&gt;new_stream($flags)</dt> 
<dd>Create a new stream, with the given flags</dd> 
<dt>my $dom = $conn-&gt;create_domain($xml, $flags=0);</dt> 
<dd>Create a new domain based on the XML description passed into the $xml parameter. The returned object is an instance of the Sys::Virt::Domain class. This method is not available with unprivileged connections to the hypervisor. The $flags parameter accepts one of the DOMAIN CREATION constants documented in Sys::Virt::Domain, and defaults to 0 if omitted.</dd> 
<dt>my $dom = $conn-&gt;create_domain_with_files($xml, $fds, $flags=0);</dt> 
<dd>Create a new domain based on the XML description passed into the $xml parameter. The returned object is an instance of the Sys::Virt::Domain class. This method is not available with unprivileged connections to the hypervisor. The $fds parameter is an array of UNIX file descriptors which will be passed to the init process of the container. This is only supported with container based virtualization. The $flags parameter accepts one of the DOMAIN CREATION constants documented in Sys::Virt::Domain, and defaults to 0 if omitted.</dd> 
<dt>my $dom = $conn-&gt;define_domain($xml, $flags=0);</dt> 
<dd>Defines, but does not start, a new domain based on the XML description passed into the $xml parameter. The returned object is an instance of the Sys::Virt::Domain class. This method is not available with unprivileged connections to the hypervisor. The defined domain can be later started by calling the &quot;create&quot; method on the returned &quot;Sys::Virt::Domain&quot; object. The $flags parameter accepts one of the DOMAIN DEFINE constants documented in Sys::Virt::Domain, and defaults to 0 if omitted.</dd> 
<dt>my $net = $conn-&gt;create_network($xml, $flags=0);</dt> 
<dd>Create a new network based on the XML description passed into the $xml parameter. The returned object is an instance of the Sys::Virt::Network class. This method is not available with unprivileged connections to the hypervisor. The $flags parameter accepts one of the NETWORK CREATION constants documented in Sys::Virt::Network, and defaults to 0 if omitted.</dd> 
<dt>my $net = $conn-&gt;define_network($xml, $flags=0);</dt> 
<dd>Defines, but does not start, a new network based on the XML description passed into the $xml parameter. The returned object is an instance of the Sys::Virt::Network class. This method is not available with unprivileged connections to the hypervisor. The defined network can be later started by calling the &quot;create&quot; method on the returned &quot;Sys::Virt::Network&quot; object. The $flags parameter accepts one of the NETWORK DEFINE constants documented in Sys::Virt::Network, and defaults to 0 if omitted.</dd> 
<dt>my $nwfilter = $conn-&gt;define_nwfilter($xml, $flags=0);</dt> 
<dd>Defines a new network filter based on the XML description passed into the $xml parameter. The returned object is an instance of the Sys::Virt::NWFilter class. This method is not available with unprivileged connections to the hypervisor. The $flags parameter accepts one of the NWFILTER DEFINE constants documented in Sys::Virt::NWFilter, and defaults to 0 if omitted.</dd> 
<dt>my $binding = $conn-&gt;create_nwfilter_binding($xml, $flags=0);</dt> 
<dd>Create a new network filter binding based on the XML description passed into the $xml parameter. The returned object is an instance of the Sys::Virt::NWFilterBinding class. The $flags parameter accepts one of the NETWORK FILTER BINDING CREATION constants documented in Sys::Virt::NWFilterBinding, and defaults to 0 if omitted.</dd> 
<dt>my $secret = $conn-&gt;define_secret($xml, $flags=0);</dt> 
<dd>Defines a new secret based on the XML description passed into the $xml parameter. The returned object is an instance of the Sys::Virt::Secret class. This method is not available with unprivileged connections to the hypervisor. The $flags parameter accepts one of the SECRET DEFINE constants documented in Sys::Virt::Secret, and defaults to 0 if omitted.</dd> 
<dt>my $pool = $conn-&gt;create_storage_pool($xml);</dt> 
<dd>Create a new storage pool based on the XML description passed into the $xml parameter. The returned object is an instance of the Sys::Virt::StoragePool class. This method is not available with unprivileged connections to the hypervisor.</dd> 
<dt>my $pool = $conn-&gt;define_storage_pool($xml, $flags=0);</dt> 
<dd>Defines, but does not start, a new storage pol based on the XML description passed into the $xml parameter. The returned object is an instance of the Sys::Virt::StoragePool class. This method is not available with unprivileged connections to the hypervisor. The defined pool can be later started by calling the &quot;create&quot; method on the returned &quot;Sys::Virt::StoragePool&quot; object. The $flags parameter accepts one of the STORAGE POOL DEFINE constants documented in Sys::Virt::StoragePool, and defaults to 0 if omitted.</dd> 
<dt>my $pool = $conn-&gt;create_interface($xml);</dt> 
<dd>Create a new interface based on the XML description passed into the $xml parameter. The returned object is an instance of the Sys::Virt::Interface class. This method is not available with unprivileged connections to the hypervisor.</dd> 
<dt>my $iface = $conn-&gt;define_interface($xml, $flags=0);</dt> 
<dd>Defines, but does not start, a new interface based on the XML description passed into the $xml parameter. The returned object is an instance of the Sys::Virt::Interface class. This method is not available with unprivileged connections to the hypervisor. The defined interface can be later started by calling the &quot;create&quot; method on the returned &quot;Sys::Virt::Interface&quot; object. The $flags parameter accepts one of the INTERFACE DEFINE constants documented in Sys::Virt::Interface, and defaults to 0 if omitted.</dd> 
<dt>my $dev = $conn-&gt;create_node_device($xml, $flags=0);</dt> 
<dd>Create a new virtual node device based on the XML description passed into the $xml parameter. The returned object is an instance of the Sys::Virt::NodeDevice class. This method is not available with unprivileged connections to the hypervisor. The $flags parameter accepts one of the NODE DEVICE CREATION constants documented in Sys::Virt::NodeDevice, and defaults to 0 if omitted.</dd> 
<dt>my $dev = $conn-&gt;define_node_device($xml, $flags=0);</dt> 
<dd>Defines, but does not start, a new node dev based on the XML description passed into the $xml parameter. The returned object is an instance of the Sys::Virt::NodeDevice class. This method is not available with unprivileged connections to the hypervisor. The defined node device can be later started by calling the &quot;create&quot; method on the returned &quot;Sys::Virt::NodeDevice&quot; object. The $flags parameter accepts one of the NODE DEVICE DEFINE constants documented in Sys::Virt::NodeDevice, and defaults to 0 if omitted.</dd> 
<dt>my @doms = $conn-&gt;<b>list_domains()</b></dt> 
<dd>Return a list of all running domains currently known to the hypervisor. The elements in the returned list are instances of the Sys::Virt::Domain class. This method requires O(n) RPC calls, so the &quot;list_all_domains&quot; method is recommended as a more efficient alternative.</dd> 
<dt>my $nids = $conn-&gt;<b>num_of_domains()</b></dt> 
<dd>Return the number of running domains known to the hypervisor. This can be used as the &quot;maxids&quot; parameter to &quot;list_domain_ids&quot;.</dd> 
<dt>my @domIDs = $conn-&gt;list_domain_ids($maxids)</dt> 
<dd>Return a list of all domain IDs currently known to the hypervisor. The IDs can be used with the &quot;get_domain_by_id&quot; method.</dd> 
<dt>my @doms = $conn-&gt;<b>list_defined_domains()</b></dt> 
<dd>Return a list of all domains defined, but not currently running, on the hypervisor. The elements in the returned list are instances of the Sys::Virt::Domain class. This method requires O(n) RPC calls, so the &quot;list_all_domains&quot; method is recommended as a more efficient alternative.</dd> 
<dt>my $ndoms = $conn-&gt;<b>num_of_defined_domains()</b></dt> 
<dd>Return the number of running domains known to the hypervisor. This can be used as the &quot;maxnames&quot; parameter to &quot;list_defined_domain_names&quot;.</dd> 
<dt>my @names = $conn-&gt;list_defined_domain_names($maxnames)</dt> 
<dd>Return a list of names of all domains defined, but not currently running, on the hypervisor. The names can be used with the &quot;get_domain_by_name&quot; method.</dd> 
<dt>my @doms = $conn-&gt;list_all_domains($flags)</dt> 
<dd>Return a list of all domains currently known to the hypervisor, whether running or shutoff. The elements in the returned list are instances of the Sys::Virt::Domain class. The $flags parameter can be used to filter the list of returned domains.</dd> 
<dt>my @nets = $conn-&gt;<b>list_networks()</b></dt> 
<dd>Return a list of all networks currently known to the hypervisor. The elements in the returned list are instances of the Sys::Virt::Network class. This method requires O(n) RPC calls, so the &quot;list_all_networks&quot; method is recommended as a more efficient alternative.</dd> 
<dt>my $nnets = $conn-&gt;<b>num_of_networks()</b></dt> 
<dd>Return the number of running networks known to the hypervisor. This can be used as the &quot;maxids&quot; parameter to &quot;list_network_ids&quot;.</dd> 
<dt>my @netNames = $conn-&gt;list_network_names($maxnames)</dt> 
<dd>Return a list of all network names currently known to the hypervisor. The names can be used with the &quot;get_network_by_name&quot; method.</dd> 
<dt>my @nets = $conn-&gt;<b>list_defined_networks()</b></dt> 
<dd>Return a list of all networks defined, but not currently running, on the hypervisor. The elements in the returned list are instances of the Sys::Virt::Network class. This method requires O(n) RPC calls, so the &quot;list_all_networks&quot; method is recommended as a more efficient alternative.</dd> 
<dt>my $nnets = $conn-&gt;<b>num_of_defined_networks()</b></dt> 
<dd>Return the number of running networks known to the host. This can be used as the &quot;maxnames&quot; parameter to &quot;list_defined_network_names&quot;.</dd> 
<dt>my @names = $conn-&gt;list_defined_network_names($maxnames)</dt> 
<dd>Return a list of names of all networks defined, but not currently running, on the host. The names can be used with the &quot;get_network_by_name&quot; method.</dd> 
<dt>my @nets = $conn-&gt;list_all_networks($flags)</dt> 
<dd>Return a list of all networks currently known to the hypervisor, whether running or shutoff. The elements in the returned list are instances of the Sys::Virt::Network class. The $flags parameter can be used to filter the list of returned networks.</dd> 
<dt>my @pools = $conn-&gt;<b>list_storage_pools()</b></dt> 
<dd>Return a list of all storage pools currently known to the host. The elements in the returned list are instances of the Sys::Virt::StoragePool class. This method requires O(n) RPC calls, so the &quot;list_all_storage_pools&quot; method is recommended as a more efficient alternative.</dd> 
<dt>my $npools = $conn-&gt;<b>num_of_storage_pools()</b></dt> 
<dd>Return the number of running storage pools known to the hypervisor. This can be used as the &quot;maxids&quot; parameter to &quot;list_storage_pool_names&quot;.</dd> 
<dt>my @poolNames = $conn-&gt;list_storage_pool_names($maxnames)</dt> 
<dd>Return a list of all storage pool names currently known to the hypervisor. The IDs can be used with the &quot;get_network_by_id&quot; method.</dd> 
<dt>my @pools = $conn-&gt;<b>list_defined_storage_pools()</b></dt> 
<dd>Return a list of all storage pools defined, but not currently running, on the host. The elements in the returned list are instances of the Sys::Virt::StoragePool class. This method requires O(n) RPC calls, so the &quot;list_all_storage_pools&quot; method is recommended as a more efficient alternative.</dd> 
<dt>my $npools = $conn-&gt;<b>num_of_defined_storage_pools()</b></dt> 
<dd>Return the number of running networks known to the host. This can be used as the &quot;maxnames&quot; parameter to &quot;list_defined_storage_pool_names&quot;.</dd> 
<dt>my @names = $conn-&gt;list_defined_storage_pool_names($maxnames)</dt> 
<dd>Return a list of names of all storage pools defined, but not currently running, on the host. The names can be used with the &quot;get_storage_pool_by_name&quot; method.</dd> 
<dt>my @pools = $conn-&gt;list_all_storage_pools($flags)</dt> 
<dd>Return a list of all storage pools currently known to the hypervisor, whether running or shutoff. The elements in the returned list are instances of the Sys::Virt::StoragePool class. The $flags parameter can be used to filter the list of returned pools.</dd> 
<dt>my @devs = $conn-&gt;list_node_devices($capability)</dt> 
<dd>Return a list of all devices currently known to the host OS. The elements in the returned list are instances of the Sys::Virt::NodeDevice class. The optional &quot;capability&quot; parameter allows the list to be restricted to only devices with a particular capability type. This method requires O(n) RPC calls, so the &quot;list_all_node_devices&quot; method is recommended as a more efficient alternative.</dd> 
<dt>my $ndevs = $conn-&gt;num_of_node_devices($capability[, $flags])</dt> 
<dd>Return the number of host devices known to the hypervisor. This can be used as the &quot;maxids&quot; parameter to &quot;list_node_device_names&quot;. The &quot;capability&quot; parameter allows the list to be restricted to only devices with a particular capability type, and should be left as &quot;undef&quot; if the full list is required. The optional &lt;flags&gt; parameter is currently unused and defaults to 0 if omitted.</dd> 
<dt>my @devNames = $conn-&gt;list_node_device_names($capability, $maxnames[, $flags])</dt> 
<dd>Return a list of all host device names currently known to the hypervisor. The names can be used with the &quot;get_node_device_by_name&quot; method. The &quot;capability&quot; parameter allows the list to be restricted to only devices with a particular capability type, and should be left as &quot;undef&quot; if the full list is required. The optional &lt;flags&gt; parameter is currently unused and defaults to 0 if omitted.</dd> 
<dt>my @devs = $conn-&gt;list_all_node_devices($flags)</dt> 
<dd>Return a list of all node devices currently known to the hypervisor. The elements in the returned list are instances of the Sys::Virt::NodeDevice class. The $flags parameter can be used to filter the list of returned devices.</dd> 
<dt>my @ifaces = $conn-&gt;<b>list_interfaces()</b></dt> 
<dd>Return a list of all network interfaces currently known to the hypervisor. The elements in the returned list are instances of the Sys::Virt::Interface class. This method requires O(n) RPC calls, so the &quot;list_all_interfaces&quot; method is recommended as a more efficient alternative.</dd> 
<dt>my $nifaces = $conn-&gt;<b>num_of_interfaces()</b></dt> 
<dd>Return the number of running interfaces known to the hypervisor. This can be used as the &quot;maxnames&quot; parameter to &quot;list_interface_names&quot;.</dd> 
<dt>my @names = $conn-&gt;list_interface_names($maxnames)</dt> 
<dd>Return a list of all interface names currently known to the hypervisor. The names can be used with the &quot;get_interface_by_name&quot; method.</dd> 
<dt>my @ifaces = $conn-&gt;<b>list_defined_interfaces()</b></dt> 
<dd>Return a list of all network interfaces currently known to the hypervisor. The elements in the returned list are instances of the Sys::Virt::Interface class. This method requires O(n) RPC calls, so the &quot;list_all_interfaces&quot; method is recommended as a more efficient alternative.</dd> 
<dt>my $nifaces = $conn-&gt;<b>num_of_defined_interfaces()</b></dt> 
<dd>Return the number of inactive interfaces known to the hypervisor. This can be used as the &quot;maxnames&quot; parameter to &quot;list_defined_interface_names&quot;.</dd> 
<dt>my @names = $conn-&gt;list_defined_interface_names($maxnames)</dt> 
<dd>Return a list of inactive interface names currently known to the hypervisor. The names can be used with the &quot;get_interface_by_name&quot; method.</dd> 
<dt>my @ifaces = $conn-&gt;list_all_interfaces($flags)</dt> 
<dd>Return a list of all interfaces currently known to the hypervisor, whether running or shutoff. The elements in the returned list are instances of the Sys::Virt::Interface class. The $flags parameter can be used to filter the list of returned interfaces.</dd> 
<dt>my @ifaces = $conn-&gt;<b>list_secrets()</b></dt> 
<dd>Return a list of all secrets currently known to the hypervisor. The elements in the returned list are instances of the Sys::Virt::Secret class. This method requires O(n) RPC calls, so the &quot;list_all_secrets&quot; method is recommended as a more efficient alternative.</dd> 
<dt>my $nuuids = $conn-&gt;<b>num_of_secrets()</b></dt> 
<dd>Return the number of secrets known to the hypervisor. This can be used as the &quot;maxuuids&quot; parameter to &quot;list_secrets&quot;.</dd> 
<dt>my @uuids = $conn-&gt;list_secret_uuids($maxuuids)</dt> 
<dd>Return a list of all secret uuids currently known to the hypervisor. The uuids can be used with the &quot;get_secret_by_uuid&quot; method.</dd> 
<dt>my @secrets = $conn-&gt;list_all_secrets($flags)</dt> 
<dd>Return a list of all secrets currently known to the hypervisor. The elements in the returned list are instances of the Sys::Virt::Network class. The $flags parameter can be used to filter the list of returned secrets.</dd> 
<dt>my @nwfilters = $conn-&gt;<b>list_nwfilters()</b></dt> 
<dd>Return a list of all nwfilters currently known to the hypervisor. The elements in the returned list are instances of the Sys::Virt::NWFilter class. This method requires O(n) RPC calls, so the &quot;list_all_nwfilters&quot; method is recommended as a more efficient alternative.</dd> 
<dt>my $nnwfilters = $conn-&gt;<b>num_of_nwfilters()</b></dt> 
<dd>Return the number of running nwfilters known to the hypervisor. This can be used as the &quot;maxids&quot; parameter to &quot;list_nwfilter_names&quot;.</dd> 
<dt>my @filterNames = $conn-&gt;list_nwfilter_names($maxnames)</dt> 
<dd>Return a list of all nwfilter names currently known to the hypervisor. The names can be used with the &quot;get_nwfilter_by_name&quot; method.</dd> 
<dt>my @nwfilters = $conn-&gt;list_all_nwfilters($flags)</dt> 
<dd>Return a list of all nwfilters currently known to the hypervisor. The elements in the returned list are instances of the Sys::Virt::NWFilter class. The $flags parameter is currently unused and defaults to zero.</dd> 
<dt>my @bindings = $conn-&gt;list_all_nwfilter_bindings($flags)</dt> 
<dd>Return a list of all nwfilter bindings currently known to the hypervisor. The elements in the returned list are instances of the Sys::Virt::NWFilterBinding class. The $flags parameter is currently unused and defaults to zero.</dd> 
<dt>$conn-&gt;define_save_image_xml($file, $dxml, $flags=0)</dt> 
<dd>Update the XML associated with a virtual machine's save image. The $file parameter is the fully qualified path to the save image XML, while $dxml is the new XML document to write. The $flags parameter is currently unused and defaults to zero.</dd> 
<dt>$xml = $conn-&gt;get_save_image_xml_description($file, $flags=1)</dt> 
<dd>Retrieve the current XML configuration associated with the virtual machine's save image identified by $file. The $flags parameter accepts the same constants as &quot;Sys::Virt::Domain::managed_save_get_xml_description&quot;.</dd> 
<dt>my $dom = $conn-&gt;get_domain_by_name($name)</dt> 
<dd>Return the domain with a name of $name. The returned object is an instance of the Sys::Virt::Domain class.</dd> 
<dt>my $dom = $conn-&gt;get_domain_by_id($id)</dt> 
<dd>Return the domain with a local id of $id. The returned object is an instance of the Sys::Virt::Domain class.</dd> 
<dt>my $dom = $conn-&gt;get_domain_by_uuid($uuid)</dt> 
<dd>Return the domain with a globally unique id of $uuid. The returned object is an instance of the Sys::Virt::Domain class.</dd> 
<dt>my $net = $conn-&gt;get_network_by_name($name)</dt> 
<dd>Return the network with a name of $name. The returned object is an instance of the Sys::Virt::Network class.</dd> 
<dt>my $net = $conn-&gt;get_network_by_uuid($uuid)</dt> 
<dd>Return the network with a globally unique id of $uuid. The returned object is an instance of the Sys::Virt::Network class.</dd> 
<dt>my $pool = $conn-&gt;get_storage_pool_by_name($name)</dt> 
<dd>Return the storage pool with a name of $name. The returned object is an instance of the Sys::Virt::StoragePool class.</dd> 
<dt>my $pool = $conn-&gt;get_storage_pool_by_uuid($uuid)</dt> 
<dd>Return the storage pool with a globally unique id of $uuid. The returned object is an instance of the Sys::Virt::StoragePool class.</dd> 
<dt>my $pool = $conn-&gt;get_storage_pool_by_volume($vol)</dt> 
<dd>Return the storage pool with a storage volume $vol. The $vol parameter must be an instance of the Sys::Virt::StorageVol class. The returned object is an instance of the Sys::Virt::StoragePool class.</dd> 
<dt>my $pool = $conn-&gt;get_storage_pool_by_target_path($path)</dt> 
<dd>Return the storage pool with a target path of $path. The returned object is an instance of the Sys::Virt::StoragePool class.</dd> 
<dt>my $vol = $conn-&gt;get_storage_volume_by_path($path)</dt> 
<dd>Return the storage volume with a location of $path. The returned object is an instance of the Sys::Virt::StorageVol class.</dd> 
<dt>my $vol = $conn-&gt;get_storage_volume_by_key($key)</dt> 
<dd>Return the storage volume with a globally unique id of $key. The returned object is an instance of the Sys::Virt::StorageVol class.</dd> 
<dt>my $dev = $conn-&gt;get_node_device_by_name($name)</dt> 
<dd>Return the node device with a name of $name. The returned object is an instance of the Sys::Virt::NodeDevice class.</dd> 
<dt>my $dev = $conn-&gt;get_node_device_scsihost_by_wwn($wwnn, $wwpn, $flags=0)</dt> 
<dd>Return the node device which is a SCSI host identified by $wwnn and $wwpn. The $flags parameter is unused and defaults to zero. The returned object is an instance of the Sys::Virt::NodeDevice class.</dd> 
<dt>my $iface = $conn-&gt;get_interface_by_name($name)</dt> 
<dd>Return the interface with a name of $name. The returned object is an instance of the Sys::Virt::Interface class.</dd> 
<dt>my $iface = $conn-&gt;get_interface_by_mac($mac)</dt> 
<dd>Return the interface with a MAC address of $mac. The returned object is an instance of the Sys::Virt::Interface class.</dd> 
<dt>my $sec = $conn-&gt;get_secret_by_uuid($uuid)</dt> 
<dd>Return the secret with a globally unique id of $uuid. The returned object is an instance of the Sys::Virt::Secret class.</dd> 
<dt>my $sec = $conn-&gt;get_secret_by_usage($usageType, $usageID)</dt> 
<dd>Return the secret with a usage type of $usageType, identified by $usageID. The returned object is an instance of the Sys::Virt::Secret class.</dd> 
<dt>my $nwfilter = $conn-&gt;get_nwfilter_by_name($name)</dt> 
<dd>Return the domain with a name of $name. The returned object is an instance of the Sys::Virt::NWFilter class.</dd> 
<dt>my $nwfilter = $conn-&gt;get_nwfilter_by_uuid($uuid)</dt> 
<dd>Return the nwfilter with a globally unique id of $uuid. The returned object is an instance of the Sys::Virt::NWFilter class.</dd> 
<dt>my $binding = $conn-&gt;get_nwfilter_binding_by_port_dev($name)</dt> 
<dd>Return the network filter binding for the port device $name. The returned object is an instance of the Sys::Virt::NWFilterBinding class.</dd> 
<dt>my $xml = $conn-&gt;find_storage_pool_sources($type, $srcspec[, $flags])</dt> 
<dd>Probe for available storage pool sources for the pool of type $type. The $srcspec parameter can be &quot;undef&quot;, or a parameter to refine the discovery process, for example a server hostname for NFS discovery. The $flags parameter is optional, and if omitted defaults to zero. The returned scalar is an XML document describing the discovered storage pool sources.</dd> 
<dt>my @stats = $conn-&gt;get_all_domain_stats($stats, \@doms=undef, $flags=0);</dt> 
<dd>Get a list of all statistics for domains known to the hypervisor. The $stats parameter controls which data fields to return and should be a combination of the DOMAIN STATS FIELD CONSTANTS. <p>The optional @doms parameter is a list of Sys::Virt::Domain objects to return stats for. If this is undefined, then all domains will be returned. The $flags method can be used to filter the list of returned domains.</p> <p>The return data for the method is a list, one element for each domain. The element will be a hash with two keys, &quot;dom&quot; pointing to an instance of &quot;Sys::Virt::Domain&quot; and &quot;data&quot; pointing to another hash reference containing the actual statistics.</p> </dd> 
<dt>$conn-&gt;interface_change_begin($flags)</dt> 
<dd>Begin a transaction for changing the configuration of one or more network interfaces</dd> 
<dt>$conn-&gt;interface_change_commit($flags)</dt> 
<dd>Complete a transaction for changing the configuration of one or more network interfaces</dd> 
<dt>$conn-&gt;interface_change_rollback($flags)</dt> 
<dd>Abort a transaction for changing the configuration of one or more network interfaces</dd> 
<dt>$conn-&gt;restore_domain($savefile, $dxml=undef, $params=undef, $flags=0)</dt> 
<dd>Recreate a domain from the saved state file given in the $savefile parameter. The optional $dxml parameter can be used to alter portions of the domain XML. The $params parameter is a hash reference whose keys is a subset of the SAVE / RESTORE PARAMETER CONSTANTS. The $flags parameter accepts one of the SAVE / RESTORE FLAG CONSTANTS described later and defaults to zero.</dd> 
<dt>$conn-&gt;get_max_vcpus($domtype)</dt> 
<dd>Return the maximum number of vcpus that can be configured for a domain of type $domtype</dd> 
<dt>my $hostname = $conn-&gt;<b>get_hostname()</b></dt> 
<dd>Return the name of the host with which this connection is associated.</dd> 
<dt>my $uri = $conn-&gt;<b>get_uri()</b></dt> 
<dd>Return the URI associated with the open connection. This may be different from the URI used when initially connecting to libvirt, when 'auto-probing' or drivers occurs.</dd> 
<dt>my $xml = $conn-&gt;<b>get_sysinfo()</b></dt> 
<dd>Return an XML documenting representing the host system information, typically obtained from SMBIOS tables.</dd> 
<dt>my $type = $conn-&gt;<b>get_type()</b></dt> 
<dd>Return the type of virtualization backend accessed by this hypervisor object. Currently the only supported type is &quot;Xen&quot;.</dd> 
<dt>my $xml = $conn-&gt;domain_xml_from_native($format, $config);</dt> 
<dd>Convert the native hypervisor configuration $config which is in format &lt;$format&gt; into libvirrt domain XML. Valid values of $format vary between hypervisor drivers.</dd> 
<dt>my $config = $conn-&gt;domain_xml_to_native($format, $xml)</dt> 
<dd>Convert the libvirt domain XML configuration $xml to a native hypervisor configuration in format $format</dd> 
<dt>my $ver = $conn-&gt;<b>get_version()</b></dt> 
<dd>Return the complete version number as a string encoded in the formula &quot;(major * 1000000) + (minor * 1000) + micro&quot;.</dd> 
<dt>my $ver = $conn-&gt;get_major_version</dt> 
<dd>Return the major version number of the libvirt library.</dd> 
<dt>my $ver = $conn-&gt;get_minor_version</dt> 
<dd>Return the minor version number of the libvirt library.</dd> 
<dt>my $ver = $conn-&gt;get_micro_version</dt> 
<dd>Return the micro version number of the libvirt library.</dd> 
<dt>my $ver = $conn-&gt;get_library_version</dt> 
<dd>Return the version number of the API associated with the active connection. This differs from &quot;get_version&quot; in that if the connection is to a remote libvirtd daemon, it will return the API version of the remote libvirt, rather than the local client.</dd> 
<dt>$conn-&gt;<b>is_secure()</b></dt> 
<dd>Returns a true value if the current connection is secure against network interception. This implies either use of UNIX sockets, or encryption with a TCP stream.</dd> 
<dt>$conn-&gt;<b>is_encrypted()</b></dt> 
<dd>Returns a true value if the current connection data stream is encrypted.</dd> 
<dt>$conn-&gt;<b>is_alive()</b></dt> 
<dd>Returns a true value if the connection is alive, as determined by keep-alive packets or other recent RPC traffic.</dd> 
<dt>$conn-&gt;set_keep_alive($interval, $count)</dt> 
<dd>Change the operation of the keep alive protocol to send $count packets spaced $interval seconds apart before considering the connection dead.</dd> 
<dt>my $info = $con-&gt;<b>get_node_info()</b></dt> 
<dd>Returns a hash reference summarising the capabilities of the host node. The elements of the hash are as follows:</dd>
</dl> <dl> 
<dt>memory</dt> 
<dd>The amount of physical memory in the host</dd> 
<dt>model</dt> 
<dd>The model of the CPU, eg x86_64</dd> 
<dt>cpus</dt> 
<dd>The total number of logical CPUs.</dd> 
<dt>mhz</dt> 
<dd>The peak MHZ of the CPU</dd> 
<dt>nodes</dt> 
<dd>The number of NUMA cells</dd> 
<dt>sockets</dt> 
<dd>The number of CPU sockets</dd> 
<dt>cores</dt> 
<dd>The number of cores per socket</dd> 
<dt>threads</dt> 
<dd>The number of threads per core</dd>
</dl> <p>NB, more accurate information about the total number of CPUs and those online can be obtained using the &quot;get_node_cpu_map&quot; method.</p> <dl> 
<dt>my ($totcpus, $onlinemap, $totonline) = $con-&gt;<b>get_node_cpu_map()</b>;</dt> 
<dd>Returns an array containing information about the CPUs available on the host. The first element, &quot;totcpus&quot;, specifies the total number of CPUs available to the host regardless of their online stat. The second element, &quot;onlinemap&quot;, provides a bitmap detailing which CPUs are currently online. The third element, &quot;totonline&quot;, specifies the total number of online CPUs. The values in the bitmap can be extracted using the &quot;unpack&quot; method as follows:  <pre>  my @onlinemap = split(//, unpack(&quot;b*&quot;, $onlinemap));
    </pre> </dd> 
<dt>my $info = $con-&gt;get_node_cpu_stats($cpuNum=-1, $flags=0)</dt> 
<dd>Returns a hash reference providing information about the host CPU statistics. If &lt;$cpuNum&gt; is omitted, it defaults to &quot;Sys::Virt::NODE_CPU_STATS_ALL_CPUS&quot; which causes it to return cumulative information for all CPUs in the host. If $cpuNum is zero or larger, it returns information just for the specified number. The $flags parameter is currently unused and defaults to zero. The fields in the returned hash reference are</dd>
</dl> <dl> 
<dt>kernel</dt> 
<dd>The time spent in kernelspace</dd> 
<dt>user</dt> 
<dd>The time spent in userspace</dd> 
<dt>idle</dt> 
<dd>The idle time</dd> 
<dt>iowait</dt> 
<dd>The I/O wait time</dd> 
<dt>utilization</dt> 
<dd>The overall percentage utilization.</dd>
</dl> 
<dl> 
<dt>my $info = $con-&gt;get_node_memory_stats($cellNum=-1, $flags=0)</dt> 
<dd>Returns a hash reference providing information about the host memory statistics. If &lt;$cellNum&gt; is omitted, it defaults to &quot;Sys::Virt::NODE_MEMORY_STATS_ALL_CELLS&quot; which causes it to return cumulative information for all NUMA cells in the host. If $cellNum is zero or larger, it returns information just for the specified number. The $flags parameter is currently unused and defaults to zero. The fields in the returned hash reference are</dd>
</dl> <dl> 
<dt>total</dt> 
<dd>The total memory</dd> 
<dt>free</dt> 
<dd>The free memory</dd> 
<dt>buffers</dt> 
<dd>The memory consumed by buffers</dd> 
<dt>cached</dt> 
<dd>The memory consumed for cache</dd>
</dl> 
<dl> 
<dt>my $params = $conn-&gt;get_node_memory_parameters($flags=0)</dt> 
<dd>Return a hash reference containing the set of memory tunable parameters for the node. The keys in the hash are one of the constants MEMORY PARAMETERS described later. The $flags parameter is currently unused, and defaults to 0 if omitted.</dd> 
<dt>$conn-&gt;set_node_memory_parameters($params, $flags=0)</dt> 
<dd>Update the memory tunable parameters for the node. The $params should be a hash reference whose keys are one of the MEMORY PARAMETERS constants. The $flags parameter is currently unused, and defaults to 0 if omitted.</dd> 
<dt>$info = $conn-&gt;get_node_sev_info($flags=0)</dt> 
<dd>Get the AMD SEV information for the host. $flags is currently unused and defaults to 0 if omitted. The returned hash contains the following keys:</dd>
</dl> <dl> 
<dt>Sys::Virt::SEV_CBITPOS</dt> 
<dd>The CBit position</dd> 
<dt>Sys::Virt::SEV_CERT_CHAIN</dt> 
<dd>The certificate chain</dd> 
<dt>Sys::Virt::SEV_PDH</dt> 
<dd>Platform diffie-hellman key</dd> 
<dt>Sys::Virt::SEV_REDUCED_PHYS_BITS</dt> 
<dd>The number of physical address bits used by SEV</dd> 
<dt>Sys::Virt::SEV_MAX_GUESTS</dt> 
<dd>Maximum number of SEV guests that can be launched</dd> 
<dt>Sys::Virt::SEV_MAX_ES_GUESTS</dt> 
<dd>Maximum number of SEV-ES guests that can be launched</dd> 
<dt>Sys::Virt::SEV_CPU0_ID</dt> 
<dd>The SEV firmware ID for CPU 0</dd>
</dl> 
<dl> 
<dt>$conn-&gt;node_suspend_for_duration($target, $duration, $flags=0)</dt> 
<dd>Suspend the the host, using mode $target which is one of the NODE SUSPEND constants listed later. The $duration parameter controls how long the node is suspended for before waking up.</dd> 
<dt>$conn-&gt;domain_event_register($callback)</dt> 
<dd>Register a callback to received notifications of domain state change events. Only a single callback can be registered with each connection instance. The callback will be invoked with four parameters, an instance of &quot;Sys::Virt&quot; for the connection, an instance of &quot;Sys::Virt::Domain&quot; for the domain changing state, and a &quot;event&quot; and &quot;detail&quot; arguments, corresponding to the event constants defined in the &quot;Sys::Virt::Domain&quot; module. Before discarding the connection object, the callback must be deregistered, otherwise the connection object memory will never be released in garbage collection.</dd> 
<dt>$conn-&gt;<b>domain_event_deregister()</b></dt> 
<dd>Unregister a callback, allowing the connection object to be garbage collected.</dd> 
<dt>$callbackID = $conn-&gt;domain_event_register_any($dom, $eventID, $callback)</dt> 
<dd>Register a callback to received notifications of domain events. The $dom parameter can be &quot;undef&quot; to request events on all known domains, or a specific &quot;Sys::Virt::Domain&quot; object to filter events. The $eventID parameter is one of the EVENT ID constants described later in this document. The $callback is a subroutine reference that will receive the events. <p>All callbacks receive a &quot;Sys::Virt&quot; connection as the first parameter and a &quot;Sys::Virt::Domain&quot; object indicating the domain on which the event occurred as the second parameter. Subsequent parameters vary according to the event type</p> </dd>
</dl> <dl> 
<dt>EVENT_ID_LIFECYCLE</dt> 
<dd>Extra &quot;event&quot; and &quot;detail&quot; parameters defining the lifecycle transition that occurred.</dd> 
<dt>EVENT_ID_REBOOT</dt> 
<dd>No extra parameters</dd> 
<dt>EVENT_ID_RTC_CHANGE</dt> 
<dd>The &quot;utcoffset&quot; gives the offset from UTC in seconds</dd> 
<dt>EVENT_ID_WATCHDOG</dt> 
<dd>The &quot;action&quot; defines the action that is taken as a result of the watchdog triggering. One of the WATCHDOG constants described later</dd> 
<dt>EVENT_ID_IO_ERROR</dt> 
<dd>The &quot;srcPath&quot; is the file on the host which had the error. The &quot;devAlias&quot; is the unique device alias from the guest configuration associated with &quot;srcPath&quot;. The &quot;action&quot; is the action taken as a result of the error, one of the IO ERROR constants described later</dd> 
<dt>EVENT_ID_GRAPHICS</dt> 
<dd>The &quot;phase&quot; is the stage of the connection, one of the GRAPHICS PHASE constants described later. The &quot;local&quot; and &quot;remote&quot; parameters follow with the details of the local and remote network addresses. The &quot;authScheme&quot; describes how the user was authenticated (if at all). Finally &quot;identities&quot; is an array ref containing authenticated identities for the user, if any.</dd>
</dl> <p>The return value is a unique callback ID that must be used when unregistering the event.</p> <dl> 
<dt>$conn-&gt;domain_event_deregister_any($callbackID)</dt> 
<dd>Unregister a callback, associated with the $callbackID previously obtained from &quot;domain_event_register_any&quot;.</dd> 
<dt>$callbackID = $conn-&gt;network_event_register_any($net, $eventID, $callback)</dt> 
<dd>Register a callback to received notifications of network events. The $net parameter can be &quot;undef&quot; to request events on all known networks, or a specific &quot;Sys::Virt::Network&quot; object to filter events. The $eventID parameter is one of the EVENT ID constants described later in this document. The $callback is a subroutine reference that will receive the events. <p>All callbacks receive a &quot;Sys::Virt&quot; connection as the first parameter and a &quot;Sys::Virt::Network&quot; object indicating the network on which the event occurred as the second parameter. Subsequent parameters vary according to the event type</p> </dd>
</dl> <dl> 
<dt>EVENT_ID_LIFECYCLE</dt> 
<dd>Extra &quot;event&quot; and &quot;detail&quot; parameters defining the lifecycle transition that occurred.</dd>
</dl> <p>The return value is a unique callback ID that must be used when unregistering the event.</p> <dl> 
<dt>$conn-&gt;network_event_deregister_any($callbackID)</dt> 
<dd>Unregister a callback, associated with the $callbackID previously obtained from &quot;network_event_register_any&quot;.</dd> 
<dt>$callbackID = $conn-&gt;storage_pool_event_register_any($pool, $eventID, $callback)</dt> 
<dd>Register a callback to received notifications of storage pool events. The $pool parameter can be &quot;undef&quot; to request events on all known storage pools, or a specific &quot;Sys::Virt::StoragePool&quot; object to filter events. The $eventID parameter is one of the EVENT ID constants described later in this document. The $callback is a subroutine reference that will receive the events. <p>All callbacks receive a &quot;Sys::Virt&quot; connection as the first parameter and a &quot;Sys::Virt::StoragePool&quot; object indicating the storage pool on which the event occurred as the second parameter. Subsequent parameters vary according to the event type</p> </dd>
</dl> <dl> 
<dt>EVENT_ID_LIFECYCLE</dt> 
<dd>Extra &quot;event&quot; and &quot;detail&quot; parameters defining the lifecycle transition that occurred.</dd> 
<dt>EVENT_ID_REFRESH</dt> 
<dd>No extra parameters.</dd>
</dl> <p>The return value is a unique callback ID that must be used when unregistering the event.</p> <dl> 
<dt>$conn-&gt;storage_pool_event_deregister_any($callbackID)</dt> 
<dd>Unregister a callback, associated with the $callbackID previously obtained from &quot;storage_pool_event_register_any&quot;.</dd> 
<dt>$callbackID = $conn-&gt;node_device_event_register_any($dev, $eventID, $callback)</dt> 
<dd>Register a callback to received notifications of node device events. The $dev parameter can be &quot;undef&quot; to request events on all known node devices, or a specific &quot;Sys::Virt::NodeDevice&quot; object to filter events. The $eventID parameter is one of the EVENT ID constants described later in this document. The $callback is a subroutine reference that will receive the events. <p>All callbacks receive a &quot;Sys::Virt&quot; connection as the first parameter and a &quot;Sys::Virt::NodeDevice&quot; object indicating the node device on which the event occurred as the second parameter. Subsequent parameters vary according to the event type</p> </dd>
</dl> <dl> 
<dt>EVENT_ID_LIFECYCLE</dt> 
<dd>Extra &quot;event&quot; and &quot;detail&quot; parameters defining the lifecycle transition that occurred.</dd>
</dl> <p>The return value is a unique callback ID that must be used when unregistering the event.</p> <dl> 
<dt>$conn-&gt;node_device_event_deregister_any($callbackID)</dt> 
<dd>Unregister a callback, associated with the $callbackID previously obtained from &quot;node_device_event_register_any&quot;.</dd> 
<dt>$callbackID = $conn-&gt;secret_event_register_any($secret, $eventID, $callback)</dt> 
<dd>Register a callback to received notifications of secret events. The $secret parameter can be &quot;undef&quot; to request events on all known secrets, or a specific &quot;Sys::Virt::Secret&quot; object to filter events. The $eventID parameter is one of the EVENT ID constants described later in this document. The $callback is a subroutine reference that will receive the events. <p>All callbacks receive a &quot;Sys::Virt&quot; connection as the first parameter and a &quot;Sys::Virt::Secret&quot; object indicating the secret on which the event occurred as the second parameter. Subsequent parameters vary according to the event type</p> </dd>
</dl> <dl> 
<dt>EVENT_ID_LIFECYCLE</dt> 
<dd>Extra &quot;event&quot; and &quot;detail&quot; parameters defining the lifecycle transition that occurred.</dd> 
<dt>EVENT_ID_VALUE_CHANGED</dt> 
<dd>No extra parameters.</dd>
</dl> <p>The return value is a unique callback ID that must be used when unregistering the event.</p> <dl> 
<dt>$conn-&gt;secret_event_deregister_any($callbackID)</dt> 
<dd>Unregister a callback, associated with the $callbackID previously obtained from &quot;secret_event_register_any&quot;.</dd> 
<dt>$conn-&gt;register_close_callback($coderef);</dt> 
<dd>Register a callback to be invoked when the connection is closed. The callback will be invoked with two parameters, the $conn it was registered against, and the reason for the close event. The reason value will be one of the &quot;CLOSE REASON CONSTANTS&quot; listed later in this document.</dd> 
<dt>$conn-&gt;<b>unregister_close_callback()</b>;</dt> 
<dd>Remove the previously registered close callback.</dd> 
<dt>my $xml = $con-&gt;baseline_cpu(\@xml, $flags=0)</dt> 
<dd>Given an array ref whose elements are XML documents describing host CPUs, compute the baseline CPU model that is operable across all hosts. The XML for the baseline CPU model is returned. The optional $flags parameter can take one of</dd>
</dl> <dl> 
<dt>Sys::Virt::BASELINE_CPU_EXPAND_FEATURES</dt> 
<dd>Expand the CPU definition to list all feature flags, even those implied by the model name.</dd> 
<dt>Sys::Virt::BASELINE_CPU_MIGRATABLE</dt> 
<dd>Only include features which can be live migrated.</dd> 
<dt>Sys::Virt::BASELINE_CPU_IGNORE_HOST</dt> 
<dd>When multiple CPU definitions are available, do not make the result dependent on the current host CPU.</dd>
</dl> 
<dl> 
<dt>my $xml = $con-&gt;baseline_hypervisor_cpu($emulator, $arch, $machine, $virttype, \@xml, $flags=0)</dt> 
<dd>Given an array ref whose elements are XML documents describing host CPUs, compute the baseline CPU model that is operable across all hosts. The XML for the baseline CPU model is returned. Either $emulator or $arch must be a valid string referring to an emulator binary or an architecture name respectively. The $machine parameter is an optional name of a guest machine, and $virttype is an optional name of the virtualization type. The optional $flags parameter accepts the same values as &quot;baseline_cpu&quot;.</dd> 
<dt>@names = $con-&gt;get_cpu_model_names($arch, $flags=0)</dt> 
<dd>Get a list of valid CPU models names for the architecture given by $arch. The $arch value should be one of the architectures listed in the capabilities XML document. The $flags parameter is currently unused and defaults to 0.</dd> 
<dt>my $info = $con-&gt;<b>get_node_security_model()</b></dt> 
<dd>Returns a hash reference summarising the security model of the host node. There are two keys in the hash, &quot;model&quot; specifying the name of the security model (eg 'selinux') and &quot;doi&quot; specifying the 'domain of interpretation' for security labels.</dd> 
<dt>my $xml = $con-&gt;<b>get_capabilities()</b>;</dt> 
<dd>Returns an XML document describing the hypervisor capabilities</dd> 
<dt>my $xml = $con-&gt;get_domain_capabilities($emulator, $arch, $machine, $virttype, flags=0);</dt> 
<dd>Returns an XML document describing the capabilities of the requested guest configuration. Either $emulator or $arch must be a valid string referring to an emulator binary or an architecture name respectively. The $machine parameter is an optional name of a guest machine, and $virttype is an optional name of the virtualization type. $flags defaults to zero, and accepts one or more of the following constants:</dd>
</dl> <dl> 
<dt>$Sys::Virt::DOMAIN_CAPABILITIES_DISABLE_DEPRECATED_FEATURES</dt> 
<dd>Disable deprecated features when reporting CPU model information.</dd> 
<dt>$Sys::Virt::DOMAIN_CAPABILITIES_EXPAND_CPU_FEATURES</dt> 
<dd>Expand base CPU features implied by the model name.</dd> 
<dt>$Sys::Virt::DOMAIN_CAPABILITIES_SUPPORTED_CPU_FEATURES</dt> 
<dd>Report all CPU features supported on the host, even those that will not be enabled by host-model CPU mode.</dd>
</dl> 
<dl> 
<dt>my $xml = $con-&gt;get_storage_pool_capabilities($flags=0);</dt> 
<dd>Returns an XML document describing the storage pool driver capabilities (e.g. which storage pool types are supported and so on). $flags is currently unused and defaults to zero.</dd> 
<dt>my $result = $con-&gt;compare_cpu($xml, $flags=0);</dt> 
<dd>Checks whether the CPU definition in $xml is compatible with the current hypervisor connection. This can be used to determine whether it is safe to migrate a guest to this host. The returned result is one of the constants listed later The optional $flags parameter can take one of the following constants</dd>
</dl> <dl> 
<dt>Sys::Virt::COMPARE_CPU_FAIL_INCOMPATIBLE</dt> 
<dd>Raise a fatal error if the CPUs are not compatible, instead of just returning a special error code.</dd> 
<dt>Sys::Virt::COMPARE_CPU_VALIDATE_XML</dt> 
<dd>Validate input XML document against the RNG schema.</dd>
</dl> 
<dl> 
<dt>my $result = $con-&gt;compare_hypervisor_cpu($emulator, $arch, $machine, $virttype, $xml, $flags=0);</dt> 
<dd>Checks whether the CPU definition in $xml is compatible with the current hypervisor connection. This can be used to determine whether it is safe to migrate a guest to this host. Either $emulator or $arch must be a valid string referring to an emulator binary or an architecture name respectively. The $machine parameter is an optional name of a guest machine, and $virttype is an optional name of the virtualization type. The returned result is one of the constants listed later The optional $flags parameter can take the same values as the &quot;compare_cpu&quot; method.</dd> 
<dt>$mem = $con-&gt;<b>get_node_free_memory()</b>;</dt> 
<dd>Returns the current free memory on the host</dd> 
<dt>@mem = $con-&gt;get_node_cells_free_memory($start, $end);</dt> 
<dd>Returns the free memory on each NUMA cell between $start and $end.</dd> 
<dt>@pages = $con-&gt;get_node_free_pages(\@pagesizes, $start, $end);</dt> 
<dd>Returns information about the number of pages free on each NUMA cell between $start and $end inclusive. The @pagesizes parameter should be an arrayref specifying which pages sizes information should be returned for. Information about supported page sizes is available in the capabilities XML. The returned array has an element for each NUMA cell requested. The elements are hash references with two keys, 'cell' specifies the NUMA cell number and 'pages' specifies the free page information for that cell. The 'pages' value is another hash reference where the keys are the page sizes and the values are the free count for that size.</dd> 
<dt>$con-&gt;node_alloc_pages(\@pages, $start, $end, $flags=0)</dt> 
<dd>Allocate further huge pages for the reserved dev. The &quot;\@pages&quot; parameter is an array reference with one entry per page size to allocate for. Each entry is a further array reference where the first element is the page size and the second element is the page count. The same number of pages will be allocated on each NUMA node in the range $start to $end inclusive. The $flags parameter accepts two constants</dd>
</dl> <dl> 
<dt>Sys::Virt::NODE_ALLOC_PAGES_ADD</dt> 
<dd>The requested number of pages will be added to the existing huge page reservation.</dd> 
<dt>Sys::Virt::NODE_ALLOC_PAGES_SET</dt> 
<dd>The huge page reservation will be set to exactly the requested number</dd>
</dl>  <h2>CONSTANTS</h2>
<p>The following sets of constants are useful when dealing with APIs in this package</p> <h3>CONNECTION</h3>
<p>When opening a connection the following constants can be used:</p>
<dl> 
<dt>Sys::Virt::CONNECT_RO</dt> 
<dd>Request a read-only connection</dd> 
<dt>Sys::Virt::CONNECT_NO_ALIASES</dt> 
<dd>Prevent the resolution of URI aliases</dd>
</dl> <h3>CREDENTIAL TYPES</h3>
<p>When providing authentication callbacks, the following constants indicate the type of credential being requested</p>
<dl> 
<dt>Sys::Virt::CRED_AUTHNAME</dt> 
<dd>Identity to act as</dd> 
<dt>Sys::Virt::CRED_USERNAME</dt> 
<dd>Identity to authorize as</dd> 
<dt>Sys::Virt::CRED_CNONCE</dt> 
<dd>Client supplies a nonce</dd> 
<dt>Sys::Virt::CRED_REALM</dt> 
<dd>Authentication realm</dd> 
<dt>Sys::Virt::CRED_ECHOPROMPT</dt> 
<dd>Challenge response non-secret</dd> 
<dt>Sys::Virt::CRED_NOECHOPROMPT</dt> 
<dd>Challenge response secret</dd> 
<dt>Sys::Virt::CRED_PASSPHRASE</dt> 
<dd>Passphrase secret</dd> 
<dt>Sys::Virt::CRED_LANGUAGE</dt> 
<dd>RFC 1766 language code</dd> 
<dt>Sys::Virt::CRED_EXTERNAL</dt> 
<dd>Externally provided credential</dd>
</dl> <h3>IDENTITY CONSTANTS</h3>
<p>The following constants are useful to change the connection identity</p>
<dl> 
<dt>Sys::Virt::IDENTITY_USER_NAME</dt> 
<dd>The process user name</dd> 
<dt>Sys::Virt::IDENTITY_UNIX_USER_ID</dt> 
<dd>The process UNIX user ID</dd> 
<dt>Sys::Virt::IDENTITY_GROUP_NAME</dt> 
<dd>The process group name</dd> 
<dt>Sys::Virt::IDENTITY_UNIX_GROUP_ID</dt> 
<dd>The process UNIX group ID</dd> 
<dt>Sys::Virt::IDENTITY_PROCESS_ID</dt> 
<dd>The process ID.</dd> 
<dt>Sys::Virt::IDENTITY_PROCESS_TIME</dt> 
<dd>The process start time.</dd> 
<dt>Sys::Virt::IDENTITY_SASL_USER_NAME</dt> 
<dd>The SASL authenticated user name</dd> 
<dt>Sys::Virt::IDENTITY_X509_DISTINGUISHED_NAME</dt> 
<dd>The X509 certificate distinguished name for the TLS connection</dd> 
<dt>Sys::Virt::IDENTITY_SELINUX_CONTEXT</dt> 
<dd>The SELinux process context</dd>
</dl> <h3>CPU COMPARISON CONSTANTS</h3>
<dl> 
<dt>Sys::Virt::CPU_COMPARE_INCOMPATIBLE</dt> 
<dd>This host is missing one or more CPU features in the CPU description</dd> 
<dt>Sys::Virt::CPU_COMPARE_IDENTICAL</dt> 
<dd>The host has an identical CPU description</dd> 
<dt>Sys::Virt::CPU_COMPARE_SUPERSET</dt> 
<dd>The host offers a superset of the CPU descriptoon</dd>
</dl> <h3>NODE SUSPEND CONSTANTS</h3>
<dl> 
<dt>Sys::Virt::NODE_SUSPEND_TARGET_MEM</dt> 
<dd>Suspends to memory (equivalent of S3 on x86 architectures)</dd> 
<dt>Sys::Virt::NODE_SUSPEND_TARGET_DISK</dt> 
<dd>Suspends to disk (equivalent of S5 on x86 architectures)</dd> 
<dt>Sys::Virt::NODE_SUSPEND_TARGET_HYBRID</dt> 
<dd>Suspends to memory and disk (equivalent of S3+S5 on x86 architectures)</dd>
</dl> <h3>NODE VCPU CONSTANTS</h3>
<dl> 
<dt>Sys::Virt::NODE_CPU_STATS_ALL_CPUS</dt> 
<dd>Request statistics for all CPUs</dd>
</dl> <h3>NODE MEMORY CONSTANTS</h3>
<dl> 
<dt>Sys::Virt::NODE_MEMORY_STATS_ALL_CELLS</dt> 
<dd>Request statistics for all memory cells</dd>
</dl> <h3>MEMORY PARAMETERS</h3>
<p>The following constants are used to name memory parameters of the node</p>
<dl> 
<dt>Sys::Virt::NODE_MEMORY_SHARED_FULL_SCANS</dt> 
<dd>How many times all mergeable areas have been scanned.</dd> 
<dt>Sys::Virt::NODE_MEMORY_SHARED_PAGES_SHARED</dt> 
<dd>How many the shared memory pages are being used.</dd> 
<dt>Sys::Virt::NODE_MEMORY_SHARED_PAGES_SHARING</dt> 
<dd>How many sites are sharing the pages</dd> 
<dt>Sys::Virt::NODE_MEMORY_SHARED_PAGES_TO_SCAN</dt> 
<dd>How many present pages to scan before the shared memory service goes to sleep</dd> 
<dt>Sys::Virt::NODE_MEMORY_SHARED_PAGES_UNSHARED</dt> 
<dd>How many pages unique but repeatedly checked for merging.</dd> 
<dt>Sys::Virt::NODE_MEMORY_SHARED_PAGES_VOLATILE</dt> 
<dd>How many pages changing too fast to be placed in a tree.</dd> 
<dt>Sys::Virt::NODE_MEMORY_SHARED_SLEEP_MILLISECS</dt> 
<dd>How many milliseconds the shared memory service should sleep before next scan.</dd> 
<dt>Sys::Virt::NODE_MEMORY_SHARED_MERGE_ACROSS_NODES</dt> 
<dd>Whether pages can be merged across NUMA nodes</dd>
</dl> <h3>CLOSE REASON CONSTANTS</h3>
<p>The following constants related to the connection close callback, describe the reason for the closing of the connection.</p>
<dl> 
<dt>Sys::Virt::CLOSE_REASON_CLIENT</dt> 
<dd>The client application requested the connection be closed</dd> 
<dt>Sys::Virt::CLOSE_REASON_EOF</dt> 
<dd>End-of-file was encountered reading data from the connection</dd> 
<dt>Sys::Virt::CLOSE_REASON_ERROR</dt> 
<dd>An I/O error was encountered reading/writing data from/to the connection</dd> 
<dt>Sys::Virt::CLOSE_REASON_KEEPALIVE</dt> 
<dd>The connection keepalive timer triggered due to lack of response from the server</dd>
</dl> <h3>CPU STATS CONSTANTS</h3>
<p>The following constants provide the names of known CPU stats fields</p>
<dl> 
<dt>Sys::Virt::NODE_CPU_STATS_IDLE</dt> 
<dd>Time spent idle</dd> 
<dt>Sys::Virt::NODE_CPU_STATS_IOWAIT</dt> 
<dd>Time spent waiting for I/O to complete</dd> 
<dt>Sys::Virt::NODE_CPU_STATS_KERNEL</dt> 
<dd>Time spent executing kernel code</dd> 
<dt>Sys::Virt::NODE_CPU_STATS_USER</dt> 
<dd>Time spent executing user code</dd> 
<dt>Sys::Virt::NODE_CPU_STATS_INTR</dt> 
<dd>Time spent processing interrupts</dd> 
<dt>Sys::Virt::NODE_CPU_STATS_UTILIZATION</dt> 
<dd>Percentage utilization of the CPU.</dd> 
<dt>Sys::Virt::NODE_CPU_STATS_GUEST</dt> 
<dd>Time spent running guest virtual CPUs</dd>
</dl> <h3>MEMORY STAS CONSTANTS</h3>
<p>The following constants provide the names of known memory stats fields</p>
<dl> 
<dt>Sys::Virt::NODE_MEMORY_STATS_AVAILABLE</dt> 
<dd>The amount of memory available. It is only returned in case $cellNum parameter of &quot;get_node_memory_stats&quot; equals NODE_MEMORY_STATS_ALL_CELLS.</dd> 
<dt>Sys::Virt::NODE_MEMORY_STATS_BUFFERS</dt> 
<dd>The amount of memory consumed by I/O buffers</dd> 
<dt>Sys::Virt::NODE_MEMORY_STATS_CACHED</dt> 
<dd>The amount of memory consumed by disk cache</dd> 
<dt>Sys::Virt::NODE_MEMORY_STATS_FREE</dt> 
<dd>The amount of free memory</dd> 
<dt>Sys::Virt::NODE_MEMORY_STATS_TOTAL</dt> 
<dd>The total amount of memory</dd>
</dl> <h3>IP address constants</h3>
<p>The following constants are used to interpret IP address types</p>
<dl> 
<dt>Sys::Virt::IP_ADDR_TYPE_IPV4</dt> 
<dd>An IPv4 address type</dd> 
<dt>Sys::Virt::IP_ADDR_TYPE_IPV6</dt> 
<dd>An IPv6 address type</dd>
</dl> <h2>BUGS</h2>
<p>Hopefully none, but the XS code needs to be audited to ensure it is not leaking memory.</p> <h2>AUTHORS</h2>
<p>Daniel P. Berrange &lt;berrange@redhat.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006-2009 Red Hat Copyright (C) 2006-2009 Daniel P. Berrange</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either the GNU General Public License as published by the Free Software Foundation (either version 2 of the License, or at your option any later version), or, the Artistic License, as specified in the Perl README file.</p> <h2>SEE ALSO</h2>
<p>Sys::Virt::Domain, Sys::Virt::Network, Sys::Virt::StoragePool, Sys::Virt::StorageVol, Sys::Virt::Error, &quot;http://libvirt.org&quot;</p>

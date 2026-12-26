---

title: "docker-network-create(1)"
name: "docker-network-create"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-network-create/"
description: "docker-network-create – Create a network"
---

<p>docker-network-create – Create a network</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker network create [OPTIONS] NETWORK</code></pre><h2>DESCRIPTION</h2>
<p>Creates a new network. The <b>DRIVER</b> accepts <b>bridge</b> or <b>overlay</b> which are the built-in network drivers. If you have installed a third party or your own custom network driver you can specify that <b>DRIVER</b> here also. If you don't specify the <b>--driver</b> option, the command automatically creates a <b>bridge</b> network for you. When you install Docker Engine it creates a <b>bridge</b> network automatically. This network corresponds to the <b>docker0</b> bridge that Engine has traditionally relied on. When you launch a new container with <b>docker run</b> it automatically connects to this bridge network. You cannot remove this default bridge network, but you can create new ones using the <b>network create</b> command.</p>

<pre>$ docker network create -d bridge my-bridge-network
</pre>

<p>Bridge networks are isolated networks on a single Engine installation. If you want to create a network that spans multiple Docker hosts each running an Engine, you must enable Swarm mode, and create an <b>overlay</b> network. To read more about overlay networks with Swarm mode, see &quot; ⟨https://docs.docker.com/network/overlay/⟩.</p>

<p>Once you have enabled swarm mode, you can create a swarm-scoped overlay network:</p>

<pre>$ docker network create --scope=swarm --attachable -d overlay my-multihost-network
</pre>

<p>By default, swarm-scoped networks do not allow manually started containers to be attached. This restriction is added to prevent someone that has access to a non-manager node in the swarm cluster from running a container that is able to access the network stack of a swarm service.</p>

<p>The <b>--attachable</b> option used in the example above disables this restriction, and allows for both swarm services and manually started containers to attach to the overlay network.</p>

<p>Network names must be unique. The Docker daemon attempts to identify naming conflicts but this is not guaranteed. It is the user's responsibility to avoid name conflicts.</p>
 <h3>Overlay network limitations</h3>
<p>You should create overlay networks with <b>/24</b> blocks (the default), which limits you to 256 IP addresses, when you create networks using the default VIP-based endpoint-mode. This recommendation addresses limitations with swarm mode ⟨https://github.com/moby/moby/issues/30820⟩. If you need more than 256 IP addresses, do not increase the IP block size. You can either use <b>dnsrr</b> endpoint mode with an external load balancer, or use multiple smaller overlay networks. See Configure service discovery ⟨https://docs.docker.com/engine/swarm/networking/#configure-service-discovery⟩ for more information about different endpoint modes.</p>
 <h2>Connect containers</h2>
<p>When you start a container, use the <b>--network</b> flag to connect it to a network. This example adds the <b>busybox</b> container to the <b>mynet</b> network:</p>

<pre>$ docker run -itd --network=mynet busybox
</pre>

<p>If you want to add a container to a network after the container is already running, use the <b>docker network connect</b> subcommand.</p>

<p>You can connect multiple containers to the same network. Once connected, the containers can communicate using only another container's IP address or name. For <b>overlay</b> networks or custom plugins that support multi-host connectivity, containers connected to the same multi-host network but launched from different Engines can also communicate in this way.</p>

<p>You can disconnect a container from a network using the <b>docker network</b> <b>disconnect</b> command.</p>
 <h3>Specify advanced options</h3>
<p>When you create a network, Engine creates a non-overlapping subnetwork for the network by default. This subnetwork is not a subdivision of an existing network. It is purely for ip-addressing purposes. You can override this default and specify subnetwork values directly using the <b>--subnet</b> option. On a <b>bridge</b> network you can only create a single subnet:</p>

<pre>$ docker network create --driver=bridge --subnet=192.168.0.0/16 br0
</pre>

<p>Additionally, you also specify the <b>--gateway</b> <b>--ip-range</b> and <b>--aux-address</b> options.</p>

<pre>$ docker network create \
  --driver=bridge \
  --subnet=172.28.0.0/16 \
  --ip-range=172.28.5.0/24 \
  --gateway=172.28.5.254 \
  br0
</pre>

<p>If you omit the <b>--gateway</b> flag the Engine selects one for you from inside a preferred pool. For <b>overlay</b> networks and for network driver plugins that support it you can create multiple subnetworks. This example uses two <b>/25</b> subnet mask to adhere to the current guidance of not having more than 256 IPs in a single overlay network. Each of the subnetworks has 126 usable addresses.</p>

<pre>$ docker network create -d overlay \
  --subnet=192.168.10.0/25 \
  --subnet=192.168.20.0/25 \
  --gateway=192.168.10.100 \
  --gateway=192.168.20.100 \
  --aux-address=&quot;my-router=192.168.10.5&quot; --aux-address=&quot;my-switch=192.168.10.6&quot; \
  --aux-address=&quot;my-printer=192.168.20.5&quot; --aux-address=&quot;my-nas=192.168.20.6&quot; \
  my-multihost-network
</pre>

<p>Be sure that your subnetworks do not overlap. If they do, the network create fails and Engine returns an error.</p>
 <h3>Bridge driver options</h3>
<p>When creating a custom network, the default network driver (i.e. <b>bridge</b>) has additional options that can be passed. The following are those options and the equivalent docker daemon flags used for docker0 bridge:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Option</b></td> <td><b>Equivalent</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>com.docker.network.bridge.name</b></td> <td>-</td> <td>Bridge name to be used when creating the Linux bridge</td> </tr> <tr> <td><b>com.docker.network.bridge.enable_ip_masquerade</b></td> <td><b>--ip-masq</b></td> <td>Enable IP masquerading</td> </tr> <tr> <td><b>com.docker.network.bridge.enable_icc</b></td> <td><b>--icc</b></td> <td>Enable or Disable Inter Container Connectivity</td> </tr> <tr> <td><b>com.docker.network.bridge.host_binding_ipv4</b></td> <td><b>--ip</b></td> <td>Default IP when binding container ports</td> </tr> <tr> <td><b>com.docker.network.driver.mtu</b></td> <td><b>--mtu</b></td> <td>Set the containers network MTU</td> </tr> <tr> <td><b>com.docker.network.container_iface_prefix</b></td> <td>-</td> <td>Set a custom prefix for container interfaces</td> </tr>
</table>

<p>The following arguments can be passed to <b>docker network create</b> for any network driver, again with their approximate equivalents to <b>docker daemon</b>.</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Argument</b></td> <td><b>Equivalent</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>--gateway</b></td> <td>-</td> <td>IPv4 or IPv6 Gateway for the master subnet</td> </tr> <tr> <td><b>--ip-range</b></td> <td><b>--fixed-cidr</b></td> <td>Allocate IPs from a range</td> </tr> <tr> <td><b>--internal</b></td> <td>-</td> <td>Restrict external access to the network</td> </tr> <tr> <td><b>--ipv6</b></td> <td><b>--ipv6</b></td> <td>Enable IPv6 networking</td> </tr> <tr> <td><b>--subnet</b></td> <td><b>--bip</b></td> <td>Subnet for network</td> </tr>
</table>

<p>For example, let's use <b>-o</b> or <b>--opt</b> options to specify an IP address binding when publishing ports:</p>

<pre>$ docker network create \
    -o &quot;com.docker.network.bridge.host_binding_ipv4&quot;=&quot;172.19.0.1&quot; \
    simple-network
</pre>
 <h3>Network internal mode</h3>
<p>By default, when you connect a container to an <b>overlay</b> network, Docker also connects a bridge network to it to provide external connectivity. If you want to create an externally isolated <b>overlay</b> network, you can specify the <b>--internal</b> option.</p>
 <h3>Network ingress mode</h3>
<p>You can create the network which will be used to provide the routing-mesh in the swarm cluster. You do so by specifying <b>--ingress</b> when creating the network. Only one ingress network can be created at the time. The network can be removed only if no services depend on it. Any option available when creating an overlay network is also available when creating the ingress network, besides the <b>--attachable</b> option.</p>

<pre>$ docker network create -d overlay \
  --subnet=10.11.0.0/16 \
  --ingress \
  --opt com.docker.network.driver.mtu=9216 \
  --opt encrypted=true \
  my-ingress-network
</pre>
 <h3>Run services on predefined networks</h3>
<p>You can create services on the predefined docker networks <b>bridge</b> and <b>host</b>.</p>

<pre>$ docker service create --name my-service \
  --network host \
  --replicas 2 \
  busybox top
</pre>
 <h3>Swarm networks with local scope drivers</h3>
<p>You can create a swarm network with local scope network drivers. You do so by promoting the network scope to <b>swarm</b> during the creation of the network. You will then be able to use this network when creating services.</p>

<pre>$ docker network create -d bridge \
  --scope swarm \
  --attachable \
  swarm-network
</pre>

<p>For network drivers which provide connectivity across hosts (ex. macvlan), if node specific configurations are needed in order to plumb the network on each host, you will supply that configuration via a configuration only network. When you create the swarm scoped network, you will then specify the name of the network which contains the configuration.</p>

<pre>node1$ docker network create --config-only --subnet 192.168.100.0/24 --gateway 192.168.100.115 mv-config
node2$ docker network create --config-only --subnet 192.168.200.0/24 --gateway 192.168.200.202 mv-config
node1$ docker network create -d macvlan --scope swarm --config-from mv-config --attachable swarm-network
</pre>

 <h2>OPTIONS</h2>
<p><b>--attachable</b>[=false] 	Enable manual container attachment</p>

<p><b>--aux-address</b>=map[] 	Auxiliary IPv4 or IPv6 addresses used by Network driver</p>

<p><b>--config-from</b>=&quot;&quot; 	The network from which to copy the configuration</p>

<p><b>--config-only</b>[=false] 	Create a configuration only network</p>

<p><b>-d</b>, <b>--driver</b>=&quot;bridge&quot; 	Driver to manage the Network</p>

<p><b>--gateway</b>=[] 	IPv4 or IPv6 Gateway for the master subnet</p>

<p><b>--ingress</b>[=false] 	Create swarm routing-mesh network</p>

<p><b>--internal</b>[=false] 	Restrict external access to the network</p>

<p><b>--ip-range</b>=[] 	Allocate container ip from a sub-range</p>

<p><b>--ipam-driver</b>=&quot;default&quot; 	IP Address Management Driver</p>

<p><b>--ipam-opt</b>=map[] 	Set IPAM driver specific options</p>

<p><b>--ipv4</b>[=true] 	Enable or disable IPv4 address assignment</p>

<p><b>--ipv6</b>[=false] 	Enable or disable IPv6 address assignment</p>

<p><b>--label</b>= 	Set metadata on a network</p>

<p><b>-o</b>, <b>--opt</b>=map[] 	Set driver specific options</p>

<p><b>--scope</b>=&quot;&quot; 	Control the network's scope</p>

<p><b>--subnet</b>=[] 	Subnet in CIDR format that represents a network segment</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-network/">docker-network</a>(1)</b></p>

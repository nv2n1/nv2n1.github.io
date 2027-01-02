---
title: "Config::Model::models::Ssh::PortForward(3)"
name: "config-model-models-ssh-portforward"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-models-ssh-portforward/"
description: "Config::Model::models::Ssh::PortForward – Configuration class Ssh::PortForward"
---

<p>Config::Model::models::Ssh::PortForward – Configuration class Ssh::PortForward</p> <h2>DESCRIPTION</h2>
<p>Configuration classes used by Config::Model</p>
<p>Configuration class that represents the parameters required to specify port forwarding in a ssh configuration.</p> <h2>Elements</h2> <h3>ipv6</h3>
<p>Specify if the forward is specified iwth IPv6 or IPv4. <i> Optional. Type boolean. </i></p> <h3>bind_address - bind address to listen to</h3>
<p>Specify the address that the port will listen to. By default, only connections coming from localhost (127.0.0.1) will be forwarded.</p>
<p>By default, the local port is bound in accordance with the GatewayPorts setting. However, an explicit bind_address may be used to bind the connection to a specific address.</p>
<p>The bind_address of 'localhost' indicates that the listening port be bound for local use only, while an empty address or '*' indicates that the port should be available from all interfaces. <i> Optional. Type uniline. </i></p> <h3>port</h3>
<p>Listening port. Connection made to this port will be forwarded to the other side of the tunnel. <i> Mandatory. Type uniline. </i></p> <h3>host - host name or address</h3>
<p><i> Mandatory. Type uniline. </i></p> <h3>hostport - destination port</h3>
<p>Port number to connect the tunnel to. <i> Mandatory. Type uniline. </i></p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>cme</dd>
</dl> <h2>AUTHOR</h2>
<dl> 
<dt>Dominique Dumont</dt> 

</dl> <h2>COPYRIGHT</h2>
<dl> 
<dt>2009-2018 Dominique Dumont</dt> 

</dl> <h2>LICENSE</h2>
<dl> 
<dt>LGPL2</dt> 

</dl>

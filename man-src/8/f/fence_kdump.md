---
title: "fence_kdump(8)"
name: "fence_kdump"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fence_kdump/"
description: "fence_kdump – fencing agent for use with kdump crash recovery service"
---

<p>fence_kdump – fencing agent for use with kdump crash recovery service</p> <h2>DESCRIPTION</h2>
<p>fence_kdump is an I/O fencing agent to be used with the kdump crash recovery service. When the fence_kdump agent is invoked, it will listen for a message from the failed node that acknowledges that the failed node is executing the kdump crash kernel. Note that fence_kdump is not a replacement for traditional fencing methods. The fence_kdump agent can only detect that a node has entered the kdump crash recovery service. This allows the kdump crash recovery service complete without being preempted by traditional power fencing methods.</p>
<p>Note: the &quot;off&quot; action listen for message from failed node that acknowledges node has entered kdump crash recovery service. If a valid message is received from the failed node, the node is considered to be fenced and the agent returns success. Failure to receive a valid message from the failed node in the given timeout period results in fencing failure. When multiple node names/IP addresses are specified a single valid message is sufficient for success. This is useful when single node can send message via several different IP addresses.</p>

<p>The fence agent accepts options on the command line as well as from stdin. Fenced sends parameters through stdin when it execs the agent. The agent can be run by itself with command line options. This is useful for testing and for turning outlets on or off from scripts.</p>
<p>Vendor URL: http://www.kernel.org/pub/linux/utils/kernel/kexec/</p> <h2>PARAMETERS</h2>

<dl> 
<dt><b>-n, --nodename=NODE[,NODE...]</b></dt> 
<dd>List of names or IP addresses of node to be fenced. This option is required for the &quot;off&quot; action. Multiple values separated by commas can be specified. All values must be of same IP network family. </dd> 
<dt><b>-p, --ipport=PORT</b></dt> 
<dd>IP port number that the fence_kdump agent will use to listen for messages. (Default Value: 7410) 	</dd> 
<dt><b>-f, --family=FAMILY</b></dt> 
<dd>IP network family. Force the fence_kdump agent to use a specific family. The value for FAMILY can be &quot;auto&quot;, &quot;ipv4&quot;, or &quot;ipv6&quot;. (Default Value: auto) 	</dd> 
<dt><b>-o, --action=ACTION</b></dt> 
<dd>Fencing action to perform. The value for ACTION can be either &quot;off&quot; or &quot;metadata&quot;. (Default Value: off) 	</dd> 
<dt><b>-t, --timeout=TIMEOUT</b></dt> 
<dd>Number of seconds to wait for message from failed node. If no message is received within TIMEOUT seconds, the fence_kdump agent returns failure. (Default Value: 60) 	</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Print verbose output 	</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print version 	</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print usage  </dd>
</dl> <h2>ACTIONS</h2>

<dl> 
<dt><b>off </b></dt> 
<dd>Power off machine. 	</dd> 
<dt><b>monitor </b></dt> 
<dd>Check the health of fence device 	</dd> 
<dt><b>metadata </b></dt> 
<dd>Display the XML metadata describing this resource. 	</dd> 
<dt><b>validate-all </b></dt> 
<dd>Validate if all required parameters are entered.  </dd>
</dl> <h2>STDIN PARAMETERS</h2>

<dl> 
<dt><b>nodename</b></dt> 
<dd>List of names or IP addresses of node to be fenced. This option is required for the &quot;off&quot; action. Multiple values separated by commas can be specified. All values must be of same IP network family. </dd> 
<dt><b>ipport</b></dt> 
<dd>IP port number that the fence_kdump agent will use to listen for messages. (Default Value: 7410) 	</dd> 
<dt><b>family</b></dt> 
<dd>IP network family. Force the fence_kdump agent to use a specific family. The value for FAMILY can be &quot;auto&quot;, &quot;ipv4&quot;, or &quot;ipv6&quot;. (Default Value: auto) 	</dd> 
<dt><b>action</b></dt> 
<dd>Fencing action to perform. The value for ACTION can be either &quot;off&quot; or &quot;metadata&quot;. (Default Value: off) 	</dd> 
<dt><b>timeout</b></dt> 
<dd>Number of seconds to wait for message from failed node. If no message is received within TIMEOUT seconds, the fence_kdump agent returns failure. (Default Value: 60) 	</dd> 
<dt><b>verbose</b></dt> 
<dd>Print verbose output 	</dd> 
<dt><b>version</b></dt> 
<dd>Print version 	</dd> 
<dt><b>usage</b></dt> 
<dd>Print usage</dd>
</dl>

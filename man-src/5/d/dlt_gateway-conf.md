---
title: "dlt_gateway.conf(5)"
name: "dlt_gateway-conf"
section: "5"
letter: "d"
url: "/docs/linux/man/5-dlt_gateway-conf/"
description: "dlt_gateway.conf – DLT configuration file for gateway"
---

<p><b>dlt_gateway.conf</b> - DLT configuration file for gateway</p> <h2>DESCRIPTION</h2>
<p>The configuration file dlt_gateway.conf allows one to configure the different runtime behaviour of gateway in Multinode feature.</p>
<p>The configuration file is written in an INI file format and contains information about different connected passive nodes.</p>
<p>If Multinode feature is enabled, dlt-daemon loads by default the configuration file /etc/dlt_gateway.conf.</p>
<p>An alternative configuration file can be loaded by changing GatewayConfigFile in dlt.conf(5).</p> <h2>GENERAL SECTION</h2> <h3>Interval</h3>
<p>Time interval for reconnection to passive Node in second.</p>
<dl> 
 
<dd> <pre>Default: 1
    </pre> </dd>
</dl> <h2>PASSIVENODE SECTION</h2>
<p>Each passive node’s connection parameters are specified in a unique numbered separate section</p>
<p>([PassiveNode{1,2, ...N}]).</p>
<dl> 
 
<dd> <pre>Example: [PassiveNode1]
    </pre> </dd>
</dl> <h3>IPaddress</h3>
<p>Because TCP is the only supported communication channel,</p>
<p>the IPaddress and Port of the Passive DLT Daemon has to be specified.</p>
<p>IP Address of passive node. Mandatory</p> <h3>Port</h3>
<p>TCP port. Default 3490 is used if no port is specified.</p>
<dl> 
 
<dd> <pre>Default: 3490
    </pre> </dd>
</dl> <h3>EcuID</h3>
<p>ECU identifier of passive node. Mandatory.</p> <h3>Connect</h3>
<p>With the Connect property it is possible to specify when the Gateway DLT Daemon shall connect to the passive node.</p>
<dl> 
 
<dd> <pre>Default: OnStartUp
    </pre> </dd>
</dl>
<p>The following values are allowed:</p>
<dl> 
 
<dd> <pre>OnStartup   The Gateway DLT Daemon tries to connect to the Passive DLT Daemon
            immediately after the Gateway DLT Daemon is started.
OnDemand    The Gateway DLT Daemon tries to connect to the Passive DLT Daemon
            when it receives a connection request.
    </pre> </dd>
</dl> <h3>Timeout</h3>
<p>Stop connecting to passive node, if not successful after 10 retries.</p>
<p>After of retries, the connection to passive Node is marked as DISABLED.</p>
<p>It means there is no any retry anymore.</p>
<p>Set to 0 for endless retry.</p>
<dl> 
 
<dd> <pre>Default: 10
    </pre> </dd>
</dl> <h3>SendControl</h3>
<p>Send following control messages after connection is established. Optional.</p>
<dl> 
 
<dd> <pre>Default: disabled
    </pre> </dd>
</dl>
<p>Supported Control messages:</p>
<dl> 
 
<dd> <pre>DLT_SERVICE_ID_GET_LOG_INFO                    0x03
DLT_SERVICE_ID_GET_DEFAULT_LOG_LEVEL           0x04
DLT_SERVICE_ID_GET_SOFTWARE_VERSION            0x13
    </pre> </dd>
</dl> <h3>SendSerialHeader</h3>
<p>Send Serial Header with control messages. Value in dlt.conf(5) is used as default if not specified.</p>
<dl> 
 
<dd> <pre>Default: disabled
    </pre> </dd>
</dl> <h3>SendPeriodicControl</h3>
<p>Send following control messages periodically.</p>
<dl> 
 
<dd> <pre>Default: disabled
    </pre> </dd>
</dl>
<p>Format:</p>
<dl> 
 
<dd> <pre>control:interval[in seconds]
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Thanh Bui Nguyen Quoc (thanh.buinguyenquoc (at) vn (dot) bosch (dot) vn)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2020 Advanced Driver Information Technology, Bosch and DENSO. License MPL-2.0: Mozilla Public License version 2.0 http://mozilla.org/MPL/2.0/.</p> <h2>BUGS</h2>
<p>See Github issue: <a href="https://github.com/COVESA/dlt-daemon/issues">https://github.com/COVESA/dlt-daemon/issues</a></p> <h2>SEE ALSO</h2>
<p><b>dlt.conf(5)</b>, <b>dlt-daemon(1)</b></p>

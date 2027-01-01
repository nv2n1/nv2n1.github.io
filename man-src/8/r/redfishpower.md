---
title: "redfishpower(8)"
name: "redfishpower"
section: "8"
letter: "r"
url: "/docs/linux/man/8-redfishpower/"
description: "redfishpower – communicate with redfish service processors in parallel"
---

<p>redfishpower – communicate with redfish service processors in parallel</p> <h2>SYNOPSIS</h2>
<pre><code>redfishpower &lt;--hostname hostname(s) | --hostsfile file&gt; [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>redfishpower</b> is a helper program for <b>powerman</b> which enables it to communicate with redfish service processors in parallel. It is run interactively by the powerman daemon.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-h, --hostname hostname(s)</i></dt> 
<dd>Set legal hostnames that redfishpower can communicate with. Host ranges are acceptable. Note that the maximum number of hosts that can be set simultaneously is limited by the file descriptor limit of the <b><a href="/docs/linux/man/2-select/">select</a>(2)</b> system call.</dd> 
<dt><i>-H, --header string</i></dt> 
<dd>Set extra HEADER to use. Typically is Content-Type:application/json.</dd> 
<dt><i>-A, --auth user:pass</i></dt> 
<dd>Authenticate with the specified user and password, specified in the form &quot;user:pass&quot;. If specified on the command line, it cannot be set at the prompt with the &quot;auth&quot; command.</dd> 
<dt><i>-S, --statpath string</i></dt> 
<dd>Set Redfish path for obtaining power status. Typically is redfish/v1/Systems/1.</dd> 
<dt><i>-O, --onpath string</i></dt> 
<dd>Set default Redfish path for performing power on. Typically is redfish/v1/Systems/1/Actions/ComputerSystem.Reset.</dd> 
<dt><i>-F, --offpath string</i></dt> 
<dd>Set default Redfish path for performing power off. Typically is redfish/v1/Systems/1/Actions/ComputerSystem.Reset.</dd> 
<dt><i>-P, --onpostdata string</i></dt> 
<dd>Set default Redfish postdata for performing power on. Typically is {&quot;ResetType&quot;:&quot;On&quot;}</dd> 
<dt><i>-G, --offpostdata string</i></dt> 
<dd>Set default Redfish postdata for performing power off. Typically is {&quot;ResetType&quot;:&quot;ForceOff&quot;}</dd> 
<dt><i>-m, --message-timeout seconds</i></dt> 
<dd>Set message timeout, the timeout most notably associated with connection timeouts or name resolution timeouts. Default is 10 seconds. Note that this different than the command timeout specified by <b>settimeout</b> below. The latter is the total command timeout, which may involve multiple messages and a polling of power status.</dd> 
<dt><i>-o, --resolve-hosts</i></dt> 
<dd>Resolve host and pass IP address to libcurl instead of hostname. This works around a DNS race in libcurl versions less than 7.66. Users hitting the DNS race may see &quot;Timeout was reached&quot; errors. Note that all resolved host lookups will be permanently cached, it is assumed the IP address of hosts will never change.</dd> 
<dt><i>-v, --verbose</i></dt> 
<dd>Increase output verbosity. Can be specified multiple times.</dd>
</dl> <h2>INTERACTIVE COMMANDS</h2>
<p>The following commands are accepted at the redfishpower&gt; prompt:</p>
<dl> 
<dt><i>auth user:pass</i></dt> 
<dd>Authenticate to the base URL with specified user and password, using ``basic'' HTTP authentication which sends the user and password over the network in plain text.</dd> 
<dt><i>setheader [string data]</i></dt> 
<dd>Set extra HEADER to use. Do not specify data to clear.</dd> 
<dt><i>setstatpath &lt;path&gt;</i></dt> 
<dd>Set default path to obtain power status.</dd> 
<dt><i>setonpath &lt;path&gt; [postdata]</i></dt> 
<dd>Set default path and optional post data to turn on plug.</dd> 
<dt><i>setoffpath &lt;path&gt; [postdata]</i></dt> 
<dd>Set default path and optional post data to turn off plug.</dd> 
<dt><i>setplugs plugnames hostindices [parentplug]</i></dt> 
<dd>Associate a plug name with one of the hostnames specified on the command line, referred to by its zero origin index. Optionally set a parent to the plug, which must have its power status queried first. See HIERARCHY CONFIGURATION below for more details. Can be called multiple times to configure all possible plugs. In most cases the number of plugs should equal the number of indices. Multiple plugs can be mapped to a single host index, which is typically used along with plug substitution (see &quot;setpath&quot; command below).</dd> 
<dt><i>setpath &lt;plugnames&gt; &lt;cmd&gt; &lt;path&gt; [postdata]</i></dt> 
<dd>Set path for specific plug power command (&quot;stat&quot;, &quot;on&quot;, &quot;off&quot;) and optional post data. The plug name can be substituted into the URI path by specifying &quot;{{plug}}&quot; in the path.</dd> 
<dt><i>settimeout &lt;seconds&gt;</i></dt> 
<dd>Set command timeout in seconds.</dd> 
<dt><i>stat [plugs]</i></dt> 
<dd>Get power status of all plugs or specified subset of plugs.</dd> 
<dt><i>on [plugs]</i></dt> 
<dd>Turn on all plugs or specified subset of plugs. Will return &quot;ok&quot; after confirmation &quot;on&quot; has completed.</dd> 
<dt><i>off [plugs]</i></dt> 
<dd>Turn off all plugs or specified subset of plugs. Will return &quot;ok&quot; after confirmation &quot;off&quot; has completed.  </dd>
</dl> <h2>UPDATING REDFISHPOWER DEVICE FILES</h2>
<p>Users may often need to modify <b>redfishpower</b> device files for other systems, as URI paths may be slightly different.</p>
<p>To find the URI paths on your system, a good starting point is to use <b><a href="/docs/linux/man/1-curl/">curl</a>(1)</b> to discover the correct paths at the following standard location. Note that the output can be easier to read if piped to <b><a href="/docs/linux/man/1-jq/">jq</a>(1),</b> but that is optional.</p>
<p><b># curl -s -u USER:PASS -k -X GET https://&lt;node&gt;/redfish/v1/Systems | jq</b></p>
<p>Information in the response will point you on how to dig further. Several paths the authors have seen include:</p>
<p><b># curl -s -u USER:PASS -k -X GET https://&lt;node&gt;/redfish/v1/Systems/1</b></p>
<p><b># curl -s -u USER:PASS -k -X GET https://&lt;node&gt;/redfish/v1/Systems/Node0</b></p>
<p><b># curl -s -u USER:PASS -k -X GET https://&lt;node&gt;/redfish/v1/Systems/Self</b></p>
<p>Internally within <b>redfishpower,</b> an <i>on</i> or <i>off</i> command will not return until the <i>on</i>/<i>off</i> is confirmed to complete. i.e. <i>stat</i> returns the expected status.</p>
<p>This can sometimes take awhile and on some systems may push the timeout limit specified in the device file (typically 60 seconds). If necessary, it should be increased at the top of the specification file (via <i>timeout</i>) and the login section of device file (via <i>settimeout</i>).</p>
<p>Note that the <b>powerman</b> timeout should account for the combined time of an <i>off</i> and <i>on</i> for the <i>cycle</i> operation.</p>
 <h2>HIERARCHY CONFIGURATION</h2>
<p>Users of <b>redfishpower</b> can configure power control dependencies within the hosts specified on the command line. This is typically necessary for bladed environments where a chassis must be powered on before any power control operations can be done on a blade. <b>For example, assume a chassis that has two blades, and each blade has two</b> nodes underneath it. These hosts might be configured via the <i>--hostnames</i> option like <b>--hostnames chassis,blades[0-1],nodes[0-3] .</b></p>
<p>The power control dependency hierarchy could be configured in <b>redfishpower</b> via:</p>

<pre>      script login {
              send &quot;setplugs Root 0\n&quot;
              expect &quot;redfishpower&gt; &quot;
              send &quot;setplugs Parent[0-1] [1-2] Root\n&quot;
              expect &quot;redfishpower&gt; &quot;
              send &quot;setplugs Leaf[0-1] [3-4] Parent0\n&quot;
              expect &quot;redfishpower&gt; &quot;
              send &quot;setplugs Leaf[2-3] [5-6] Parent1\n&quot;
              expect &quot;redfishpower&gt; &quot;
      }</pre>
<p>In the above example the plugname &quot;Root&quot; is used for the root node (index 0 of configured hosts), &quot;Parent[0-1]&quot; is used for the blades (the indexes 1-2), the nodes are assigned the plugnames &quot;Leaf[0-3]&quot; (index 3-6). &quot;Root&quot; is assigned no parent, &quot;Parent[0-1]&quot; are assigned parent &quot;Root&quot;, and leaves are assigned parents of &quot;Parent0&quot; or &quot;Parent1&quot; depending on the node.</p>
<p><b>Redfishpower will handle the following when dealing with power control</b> dependencies:</p>
<p>When checking power status, the status of a parents/ancestors will always be checked first. If an ancestor is &quot;off&quot;, &quot;unknown&quot;, or &quot;error&quot;, all descendants will be defined as &quot;off&quot;, &quot;unknown&quot;, or &quot;error&quot; respectively. If all ancestors are &quot;on&quot;, the power status of the targeted children can be checked accordingly.</p>
<p>When powering on, the status of parents/ancestors will be checked first. If an ancestor is not &quot;on&quot;, descendants cannot be powered on and an appropriate message is output as a result. If all ancestors are &quot;on&quot;, the power on to the child can be completed.</p>
<p>When powering off, the status of parents/ancestors will be checked first. If all ancestors are &quot;on&quot;, the power off to the child can be completed. If any ancestor is &quot;off&quot;, the power off is assumed to be successful.</p>
<p>Note that <b>redfishpower</b> does not allow both parents and children to be powered on at the same time. This &quot;phased&quot; power on is highly dependent on hardware implementation and has shown itself to be unreliable. However both parents and children can be powered off. When the ancestor completes its power off, it is assumed all children ared powered off as well.</p>
 <h2>FILES</h2>
<p>/usr/sbin/redfishpower <br/> /etc/powerman/powerman.conf</p>
 <h2>ORIGIN</h2>
<p>PowerMan was originally developed by Andrew Uselton on LLNL's Linux clusters. This software is open source and distributed under the terms of the GNU GPL.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-powerman/">powerman</a></b>(1), <b><a href="/docs/linux/man/8-powermand/">powermand</a></b>(8), <b><a href="/docs/linux/man/8-plmpower/">plmpower</a></b>(8), <b><a href="/docs/linux/man/8-vpcd/">vpcd</a></b>(8), <b><a href="/docs/linux/man/5-powerman-conf/">powerman.conf</a></b>(5), <b><a href="/docs/linux/man/5-powerman-dev/">powerman.dev</a></b>(5).</p>
<p><b>http://github.com/chaos/powerman</b></p>

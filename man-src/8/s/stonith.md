---
title: "stonith(8)"
name: "stonith"
section: "8"
letter: "s"
url: "/docs/linux/man/8-stonith/"
description: "stonith – extensible interface for remotely powering down a node in the cluster"
---

<p>stonith – extensible interface for remotely powering down a node in the cluster</p> <h2>SYNOPSIS</h2>
<p>stonith -h</p><p>stonith [-s] [-h] -L</p><p>stonith [-s] [-h] -t stonith-device-type -n</p><p>stonith [-s] [-h] -t stonith-device-type {name=value... | -p stonith-device-parameters | -E | -F stonith-device-parameters-file} [-c count] [-l] [-S]</p><p>stonith [-s] [-h] -t stonith-device-type {name=value... | -p stonith-device-parameters | -E | -F stonith-device-parameters-file} [-c count] [-T {reset | on | off}] [nodename]</p><h2>DESCRIPTION</h2>
<p>The STONITH module provides an extensible interface for remotely powering down a node in the cluster (STONITH = Shoot The Other Node In The Head). The idea is quite simple: when the software running on one machine wants to make sure another machine in the cluster is not using a resource, pull the plug on the other machine. It's simple and reliable, albeit admittedly brutal.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<p><b>-c</b> <i>count</i></p>
<p>Perform any actions identified by the <b>-l</b>, <b>-S</b> and <b>-T</b> options <i>count</i> times.</p>
<p><b>-F</b> <i>stonith-device-parameters-file</i></p>
<p>Path of file specifying parameters for a stonith device. To determine the syntax of the parameters file for a given device type run:</p> <pre># <b>stonith -t stonith-device-type -n</b></pre> <p>All of the listed parameters need to appear in order on a single line in the parameters file and be delimited by whitespace.</p> <p><b>-E</b></p>
<p>Read the configuration from the environment. The environment variable names are the same as the parameter names.</p>
<p><b>-h</b></p>
<p>Display detailed information about a stonith device including description, configuration information, parameters and any other related information. When specified without a stonith-device-type, detailed information on all stonith devices is displayed.</p><p>If you don't yet own a stonith device and want to know more about the ones we support, this information is likely to be helpful.</p> <p><b>-L</b></p>
<p>List the valid stonith device types, suitable for passing as an argument to the <b>-t</b> option.</p>
<p><b>-l</b></p>
<p>List the hosts controlled by the stonith device.</p>
<p><b>-n</b></p>
<p>Output the parameter names of the stonith device.</p>
<p><i>name</i>=<i>value</i></p>
<p>Parameter, in the form of a name/value pair, to pass directly to the stonith device. To determine the syntax of the parameters for a given device type run:</p> <pre># <b>stonith -t stonith-device-type -n</b></pre> <p>All of the listed parameter names need to be passed with their corresponding values.</p> <p><b>-p</b> <i>stonith-device-parameters</i></p>
<p>Parameters to pass directly to the stonith device. To determine the syntax of the parameters for a given device type run:</p> <pre># <b>stonith -t stonith-device-type -n</b></pre> <p>All of the listed parameter names need to appear in order and be delimited by whitespace.</p> <p><b>-S</b></p>
<p>Show the status of the stonith device.</p>
<p><b>-s</b></p>
<p>Silent operation. Suppress logging of error messages to standard error.</p>
<p><b>-T</b> <i>action</i></p>
<p>The stonith action to perform on the node identified by nodename. Chosen from reset, on, and off.</p>
<p><br/>
<b>Note</b>
<br/>
If a nodename is specified without the <b>-T</b> option, the stonith action defaults to reset.</p> <p><b>-t</b> <i>stonith-device-type</i></p>
<p>The type of the stonith device to be used to effect stonith. A list of supported devices for an installation may be obtained using the <b>-L</b> option.</p>
<p><b>-v</b></p>
<p>Ignored.</p> <h2>EXAMPLES</h2>
<p>To determine which stonith devices are available on your installation, use the <b>-L</b> option:</p>
 <pre># <b>stonith -L</b></pre> <p>All of the supported devices will be displayed one per line. Choose one from this list that is best for your environment - let's use wti_nps for the rest of this example. To get detailed information about this device, use the <b>-h</b> option:</p>
 <pre># <b>stonith -t wti_nps -h</b></pre> <p>Included in the output is the list of valid parameter names for wti_nps. To get <i>just</i> the list of valid parameter names, use the <b>-n</b> option instead:</p>
 <pre># <b>stonith -t wti_nps -n</b></pre> <p>All of the required parameter names will be displayed one per line. For wti_nps the output is:</p>
 <pre>ipaddr
password</pre> <p>There are three ways to pass these parameters to the device. The first (and preferred) way is by passing name/value pairs on the <b>stonith</b> command line:</p>
 <pre># <b>stonith -t wti_nps ipaddr=my-dev-ip password=my-dev-pw ...</b></pre> <p>The second way, which is maintained only for backward compatibility with legacy clusters, is passing the values <i>in order</i> on the <b>stonith</b> command line with the <b>-p</b> option:</p>
 <pre># <b>stonith -t wti_nps -p &quot;my-dev-ip my-dev-pw&quot; ...</b></pre> <p>The third way, which is also maintained only for backward compatibility with legacy clusters, is placing the values <i>in order</i> on a single line in a config file:</p>
 <pre>my-dev-ip my-dev-pw</pre> <p>... and passing the name of the file on the stonith command line with the <b>-F</b> option:</p>
 <pre># <b>stonith -t wti_nps -F ~/my-wtinps-config ...</b></pre> <p>To make sure you have the configuration set up correctly and that the device is available for stonith operations, use the <b>-S</b> option:</p>
 <pre># <b>stonith -t wti_nps ipaddr=my-dev-ip password=my-dev-pw -S</b></pre> <p>If all is well at this point, you should see something similar to:</p>
 <pre>stonith: wti_nps device OK.</pre> <p>If you don't, some debugging may be necessary to determine if the config info is correct, the device is powered on, etc. The <b>-d</b> option can come in handy here - you can add it to any <b>stonith</b> command to cause it to generate debug output.</p>
<p>To get the list of hosts controlled by the device, use the <b>-l</b> option:</p>
 <pre># <b>stonith -t wti_nps ipaddr=my-dev-ip password=my-dev-pw -l</b></pre> <p>All of the hosts controlled by the device will be displayed one per line. For wti_nps the output could be:</p>
 <pre>node1
    node2
    node3</pre> <p>To power off one of these hosts, use the <b>-T</b> option:</p>
 <pre># <b>stonith -t wti_nps ipaddr=my-dev-ip password=my-dev-pw -T off </b><b></b><i>node</i></pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-heartbeat/">heartbeat</a></b>(8), <b><a href="/docs/linux/man/8-meatclient/">meatclient</a></b>(8)</p> <h2>AUTHORS</h2>
<p><b>Alan Robertson</b> &lt;alanr@unix.sh&gt;</p>
<p>stonith</p>
<p><b>Simon Horman</b> &lt;horms@vergenet.net&gt;</p>
<p>man page</p>
<p><b>Florian Haas</b> &lt;florian.haas@linbit.com&gt;</p>
<p>man page</p>

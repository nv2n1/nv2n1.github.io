---
title: "vbmcd(1)"
name: "vbmcd"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vbmcd/"
description: "virtualbmc – virtualbmc 3.3.0"
---

<p>virtualbmc – virtualbmc 3.3.0</p>
<p>The VirtualBMC tool simulates a Baseboard Management Controller &lt;https://en.wikipedia.org/wiki/Intelligent_Platform_Management_Interface#Baseboard_management_controller&gt; (BMC) by exposing IPMI &lt;https://en.wikipedia.org/wiki/Intelligent_Platform_Management_Interface&gt; responder to the network and talking to libvirt &lt;https://en.wikipedia.org/wiki/Libvirt&gt; at the host vBMC is running at to manipulate virtual machines which pretend to be bare metal servers.</p>
<p>Contents:</p> <h2>INSTALLATION</h2>
<p>At the command line:</p> 
<pre>$ pip install virtualbmc
</pre>
<p>Or, if you have virtualenvwrapper installed:</p> 
<pre>$ mkvirtualenv virtualbmc
$ pip install virtualbmc
</pre>
<h2>HOW TO USE VIRTUALBMC</h2>
<p>For the VirtualBMC tool to operate you first need to create libvirt domain(s) for example, via <b>virsh</b>.</p>
<p>The VirtualBMC tool is a client-server system where <b>vbmcd</b> server does all the heavy-lifting (speaks IPMI, calls libvirt) while <b>vbmc</b> client is merely a command-line tool sending commands to the server and rendering responses to the user.</p>
<p>Both tools can make use of an optional configuration file, which is looked for in the following locations (in this order):</p> <ul> <li><b>VIRTUALBMC_CONFIG</b> environment variable pointing to a file</li> <li><b>$HOME/.vbmc/virtualbmc.conf</b> file</li> <li><b>/etc/virtualbmc/virtualbmc.conf</b> file</li>
</ul><p>If no configuration file has been found, the internal defaults apply.</p>
<p>You should set up your systemd to launch the <b>vbmcd</b> server on system start up or you can just run <b>vbmcd</b> from command line if you do not need the tool running persistently on the system. Once the server is up and running, you can use the <b>vbmc</b> tool to configure your libvirt domains as if they were physical hardware servers.</p>
<p>The <b>vbmc</b> client can only communicate with <b>vbmcd</b> server if both are running on the same host. However <b>vbmcd</b> can manage libvirt domains remotely.</p>
<p>By this moment you should be able to have the <b>ipmitool</b> managing VirtualBMC instances over the network.</p> <h3>Configuring virtual servers</h3>
<p>Use the <b>vbmc</b> command-line tool to create, delete, list, start and stop virtual BMCs for the virtual machines being managed over IPMI.</p> <dl> 
<dt>•</dt> 
<dd>In order to see all command options supported by the <b>vbmc</b> tool do:</dd>
</dl> 
<pre>$ vbmc --help
</pre>
<p>It's also possible to list the options from a specific command. For example, in order to know what can be provided as part of the <b>add</b> command do:</p> 
<pre>$ vbmc add --help
</pre>
<dl> 
<dt>•</dt> 
<dd>Adding a new virtual BMC to control libvirt domain called <b>node-0</b>:</dd>
</dl> 
<pre>$ vbmc add node-0
</pre>
<dl> 
<dt>•</dt> 
<dd>Adding a new virtual BMC to control libvirt domain called <b>node-1</b> that will listen for IPMI commands on port <b>6230</b>:</dd>
</dl> 
<pre>$ vbmc add node-1 --port 6230
</pre>
<p>Alternatively, libvirt can be configured to ssh into a remote machine and manage libvirt domain through ssh connection:</p> 
<pre>$ vbmc add node-1 --port 6230 \
    --libvirt-uri qemu+ssh://username@192.168.122.1/system
</pre>
<p><b>Note:</b></p> <p>Binding a network port number below 1025 is restricted and only users with privilege will be able to start a virtual BMC on those ports.</p><dl> 
<dt>•</dt> 
<dd>Starting the virtual BMC to control libvirt domain <b>node-0</b>:</dd>
</dl> 
<pre>$ vbmc start node-0
</pre>
<dl> 
<dt>•</dt> 
<dd>Stopping the virtual BMC that controls libvirt domain <b>node-0</b>:</dd>
</dl> 
<pre>$ vbmc stop node-0
</pre>
<dl> 
<dt>•</dt> 
<dd>Getting the list of virtual BMCs including their libvirt domains and IPMI network endpoints they are reachable at:</dd>
</dl> 
<pre>$ vbmc list
+-------------+---------+---------+------+
| Domain name |  Status | Address | Port |
+-------------+---------+---------+------+
|    node-0   | running |    ::   | 623  |
|    node-1   | running |    ::   | 6230 |
+-------------+---------+---------+------+
</pre>
<dl> 
<dt>•</dt> 
<dd>To view configuration information for a specific virtual BMC:</dd>
</dl> 
<pre>$ vbmc show node-0
+-----------------------+----------------+
|        Property       |     Value      |
+-----------------------+----------------+
|        address        |       ::       |
|      domain_name      |     node-0     |
| libvirt_sasl_password |      ***       |
| libvirt_sasl_username |      None      |
|      libvirt_uri      | qemu:///system |
|        password       |      ***       |
|          port         |      623       |
|         status        |    running     |
|        username       |     admin      |
+-----------------------+----------------+
</pre>
<h3>Server simulation</h3>
<p>Once the virtual BMC for a specific domain has been created and started you can then issue IPMI commands against the address and port of that virtual BMC to control the libvirt domain. For example:</p> <dl> 
<dt>•</dt> 
<dd>To power on the virtual machine:</dd>
</dl> 
<pre>$ ipmitool -I lanplus -U admin -P password -H 127.0.0.1 -p 6230 power on
</pre>
<dl> 
<dt>•</dt> 
<dd>To check its power status:</dd>
</dl> 
<pre>$ ipmitool -I lanplus -U admin -P password -H 127.0.0.1 -p 6230 power status
</pre>
<dl> 
<dt>•</dt> 
<dd>To set the boot device to disk:</dd>
</dl> 
<pre>$ ipmitool -I lanplus -U admin -P password -H 127.0.0.1 -p 6230 chassis bootdev disk
</pre>
<dl> 
<dt>•</dt> 
<dd>To get the current boot device:</dd>
</dl> 
<pre>$ ipmitool -I lanplus -U admin -P password -H 127.0.0.1 -p 6230 chassis bootparam get 5
</pre>
<h3>Backward compatible behaviour</h3>
<p>In the past the <b>vbmc</b> tool was the only part of the vBMC system. To help users keeping their existing server-less workflows, the <b>vbmc</b> tool attempts to spawn the <b>vbmcd</b> piece whenever it figures server is not running.</p>
<p><b>Warning:</b></p> <p>The backward compabible behaviour will be removed in two-cycle time past Queens.</p><h2>CONTRIBUTING</h2>
<p>If you would like to contribute to the development of OpenStack, you must follow the steps in this page:</p> <p>&lt;http://docs.openstack.org/infra/manual/developers.html&gt;</p><p>If you already have a good understanding of how the system works and your OpenStack accounts are set up, you can skip to the development workflow section of this documentation to learn how changes to OpenStack should be submitted for review via the Gerrit tool:</p> <p>&lt;http://docs.openstack.org/infra/manual/developers.html#development-workflow&gt;</p><p>Pull requests submitted through GitHub will be ignored.</p>
<p>Bugs should be filed in Launchpad, not GitHub:</p> <p>&lt;https://bugs.launchpad.net/virtualbmc&gt;</p><h2>Author</h2>
<p>Author name not set</p> <h2>Copyright</h2>
<p>2016, OpenStack Foundation</p>

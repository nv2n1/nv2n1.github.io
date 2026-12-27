---
title: "ocf_heartbeat_kamailio(7)"
name: "ocf_heartbeat_kamailio"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_kamailio/"
description: "ocf_heartbeat_kamailio – Resource agent for Kamailio"
---

<p>ocf_heartbeat_kamailio – Resource agent for Kamailio</p> <h2>SYNOPSIS</h2>
<pre><code>kamailio [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Resource agent for the Kamailio SIP proxy/registrar. Multiple instances are possible when using following parameter combinations:</p>
<p>Parameters for Kamailio instance 1: listen_address=192.168.159.128 monitoring_ip=192.168.159.128 proto=udptcp port=5060</p>
<p>Parameters for Kamailio instance 2: listen_address=192.168.159.128 monitoring_ip=192.168.159.128 proto=udp port=5070 conffile=/etc/kamailio/kamailio2.cfg kamctlrc=&quot;&quot;</p>
<p>Only one instance can be monitored via the command &quot;kamctl monitor&quot; because the kamctl tool of kamailio 4.x is not designed for multiple instances. Therefore, the provided kamctrlrc file path needs to be empty for instance 2, 3 ...</p>
<p>Parameters for a third Kamailio instance: listen_address=192.168.159.128 monitoring_ip=192.168.159.128 proto=tcp port=5080 conffile=/etc/kamailio/kamailio3.cfg kamctlrc=&quot;&quot;</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>binary</b></p>
<p>The kamailio binary</p><p>(optional, string, default &quot;/usr/sbin/kamailio&quot;)</p> <p><b>conffile</b></p>
<p>The kamailio configuration file name with full path. For example, &quot;/etc/kamailio/kamailio.cfg&quot; , which is the default value. Make sure to use unique names in case of having multiple instances.</p><p>(optional, string, default &quot;/etc/kamailio/kamailio.cfg&quot;)</p> <p><b>pidfile</b></p>
<p>The kamailio PID file. The directory used must be writable by kamailio process user. Be sure to use unique name for running more than one instance. Try to use absolute path names. If empty, resource agent create a unique directory from the resource instance name for the PID file and assign it to the process user.</p><p>(optional, string, default &quot;/var/run/kamailio_RESOURCE_ID/kamailio.pid&quot;)</p> <p><b>monitoring_ip</b></p>
<p>SIP IP Address of the kamailio instance used for SIP OPTIONS polling monitoring. Usually the same IP address value as for parameter listen_address should be provided.</p><p>In order to respond with a 200 OK response to the SIP OOPTION requests, the kamailio.cfg file needs to contain following section: Note: The following &quot;kamailio.cfg&quot; code snippet is part of an XML section. Therefore it contains two &amp; characters, which need to be replaced with two ampersand characters within &quot;kamailio.cfg&quot;:</p>
<p>if (is_method(&quot;OPTIONS&quot;) &amp;&amp; (=~&quot;sip:monitor@.*&quot;)) { ## ## If the method is an OPTIONS we are simply going to respond ## with a 200 OK. # xlog(&quot;L_INFO&quot;, &quot;Method is an OPTIONS, probably just monitoring\n&quot;); sl_send_reply(&quot;200&quot;, &quot;Kamailio is alive&quot;); exit; }</p>
<p>(optional, string, default &quot;127.0.0.1&quot;)</p> <p><b>listen_address</b></p>
<p>SIP IP address the kamailio will listen on.</p><p>(required, string, no default)</p> <p><b>port</b></p>
<p>SIP port for the kamailio instance.</p><p>(optional, string, default &quot;5060&quot;)</p> <p><b>extra_options</b></p>
<p>Extra options to add to kamailio start.</p><p>(optional, string, no default)</p> <p><b>proto</b></p>
<p>The protocol used for SIP proto = udp|tcp|udptcp|conf_udp|conf_tcp|conf_udptcp. Using the options &quot;conf_*&quot; does not add any &quot;-l&quot; parameters to the kamailio command, the &quot;listen&quot; parameters from kamailio.conf are used instead. The sipsak checks are performed depending what protocol is defined after the underscore.</p><p>(optional, string, default &quot;udptcp&quot;)</p> <p><b>sipsak</b></p>
<p>The installation path of the sipsak tool, which is used for monitoring Kamailio via SIP OPTIONS polling.</p><p>(optional, string, default &quot;/usr/bin/sipsak&quot;)</p> <p><b>kamctl</b></p>
<p>The installation path of the &quot;kamctl&quot; control tool.</p><p>(optional, string, default &quot;/usr/bin/kamctl&quot;)</p> <p><b>kamctlrc</b></p>
<p>The location of the &quot;kamctlrc&quot; file for the Kamailio instance. The file &quot;kamctlrc&quot; is the Kamailio configuration file for its &quot;kamctl&quot; control tool.</p><p>This parameter only needs to be provided in case of using multiple Kamailio server instances on a single cluster node:</p>
<p>In case that the parameter &quot;kamctlrc&quot; is not empty, this resource agent monitors the health state of the Kamailio server via the command &quot;kamctl monitor 1&quot;. This setting is recommended in case of using a single Kamailio server instance.</p>
<p>In case that the parameter &quot;kamctlrc&quot; is empty, the resource agent does not monitor the health state of the Kamailio server instance via the &quot;kamctl&quot; command.</p>
<p>Please note that the &quot;kamctl&quot; control command of Kamailio 4.x does not support running multiple Kamailio instances on one host. Nevertheless this resource agent does allow multiple Kamailio instances per host. The result of the &quot;kamctl&quot; limitation in terms of number of Kamailio server instances is that the health check via &quot;kamctl monitor 1&quot; can be configured for a single Kamailio instance only.</p>
<p>Please refer to the long description of this resource agent for an example of parameter combinations in case that multiple instances are to be configured per cluster node.</p>
<p>(optional, string, default &quot;/etc/kamailio/kamctlrc&quot;)</p> <p><b>kamuser</b></p>
<p>The user account for kamailio process to run with. Uses the current user, if not specified or empty. There is no check, if running kamailio with the specified user account is possible.</p><p>(optional, string, no default)</p> <p><b>kamgroup</b></p>
<p>The group for kamailio process to run with. Uses the current group, if not specified or empty.</p><p>(optional, string, no default)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 60s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 30s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 30s. Suggested interval: 10s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 30s. Suggested interval: 10s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p>
<p><b>notify</b></p>
<p>Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a kamailio resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_kamailio ocf:heartbeat:kamailio \
  params \
    listen_address=<i>string</i> \
  op monitor timeout=&quot;30s&quot; interval=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a kamailio resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_kamailio ocf:heartbeat:kamailio \
  listen_address=<i>string</i> \
  op monitor timeout=&quot;30s&quot; interval=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>

---
title: "ocf_heartbeat_sapinstance(7)"
name: "ocf_heartbeat_sapinstance"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_sapinstance/"
description: "ocf_heartbeat_SAPInstance – Manages a SAP instance as an HA resource."
---

<p>ocf_heartbeat_SAPInstance – Manages a SAP instance as an HA resource.</p> <h2>SYNOPSIS</h2>
<pre><code>SAPInstance [start | stop | status | monitor | promote | demote | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Usually a SAP system consists of one database and at least one or more SAP instances (sometimes called application servers). One SAP Instance is defined by having exactly one instance profile. The instance profiles can usually be found in the directory /sapmnt/SID/profile. Each instance must be configured as it's own resource in the cluster configuration. The resource agent supports the following SAP versions:</p>
<p>- SAP WebAS ABAP Release 6.20 - 7.40</p>
<p>- SAP WebAS Java Release 6.40 - 7.40</p>
<p>- SAP WebAS ABAP + Java Add-In Release 6.20 - 7.40 (Java is not monitored by the cluster in that case) When using a SAP Kernel 6.40 please check and implement the actions from the section &quot;Manual postprocessing&quot; from SAP note 995116 (http://sdn.sap.com). Other versions may also work with this agent, but have not been verified.</p>
<p>All operations of the SAPInstance resource agent are done by using the startup framework called SAP Management Console or sapstartsrv that was introduced with SAP kernel release 6.40. Find more information about the SAP Management Console in SAP note 1014480. Using this framework defines a clear interface for the Heartbeat cluster, how it sees the SAP system. The options for monitoring the SAP system are also much better than other methods like just watching the ps command for running processes or doing some pings to the application. sapstartsrv uses SOAP messages to request the status of running SAP processes. Therefore it can actually ask a process itself what it's status is, independent from other problems that might exist at the same time.</p>
<p>sapstartsrv knows 4 status colours:</p>
<p>- GREEN = everything is fine</p>
<p>- YELLOW = something is wrong, but the service is still working</p>
<p>- RED = the service does not work</p>
<p>- GRAY = the service has not been started</p>
<p>The SAPInstance resource agent will interpret GREEN and YELLOW as OK. That means that minor problems will not be reported to the Heartbeat cluster. This prevents the cluster from doing an unwanted failover. The statuses RED and GRAY are reported as NOT_RUNNING to the cluster. Depending on the status the cluster expects from the resource, it will do a restart, failover or just nothing.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>InstanceName</b></p>
<p>The full qualified SAP instance name. e.g. P01_DVEBMGS00_sapp01ci. Usually this is the name of the SAP instance profile.</p><p>(unique, required, string, no default)</p> <p><b>DIR_EXECUTABLE</b></p>
<p>The full qualified path where to find sapstartsrv and sapcontrol. Specify this parameter, if you have changed the SAP kernel directory location after the default SAP installation.</p><p>(optional, string, no default)</p> <p><b>DIR_PROFILE</b></p>
<p>The full qualified path where to find the SAP START profile. Specify this parameter, if you have changed the SAP profile directory location after the default SAP installation.</p><p>(optional, string, no default)</p> <p><b>START_PROFILE</b></p>
<p>The name of the SAP START profile. Specify this parameter, if you have changed the name of the SAP START profile after the default SAP installation. As SAP release 7.10 does not have a START profile anymore, you need to specify the Instance Profile than.</p><p>(unique, optional, string, no default)</p> <p><b>START_WAITTIME</b></p>
<p>After that time in seconds a monitor operation is executed by the resource agent. Does the monitor return SUCCESS, the start ishandled as SUCCESS. This is useful to resolve timing problems with e.g. the J2EE-Addin instance.Usually the resource agent waits until all services are started and the SAP Management Console reports a GREEN status. A double stack installation (ABAP + Java AddIn) consists of an ABAP dispatcher and a JAVA instance. Normally the start of the JAVA instance takes much longer than the start of the ABAP instance. For a JAVA Instance you may need to configure a much higher timeout for the start operation of the resource in Heartbeat. The disadvantage here is, that the discovery of a failed start by the cluster takes longer. Somebody might say: For me it is important, that the ABAP instance is up and running. A failure of the JAVA instance shall not cause a failover of the SAP instance. Actually the SAP MC reports a YELLOW status, if the JAVA instance of a double stack system fails. From the resource agent point of view YELLOW means:everything is OK. Setting START_WAITTIME to a lower value determines the resource agent to check the status of the instance during a start operation after that time. As it would wait normally for a GREEN status, now it reports SUCCESS to the cluster in case of a YELLOW status already after the specified time.</p><p>That is only useful for double stack systems.</p>
<p>(optional, string, default &quot;3600&quot;)</p> <p><b>AUTOMATIC_RECOVER</b></p>
<p>The SAPInstance resource agent tries to recover a failed start attempt automatically one time. This is done by killing running instance processes, removing the kill.sap file and executing cleanipc. Sometimes a crashed SAP instance leaves some processes and/or shared memory segments behind. Setting this option to true will try to remove those leftovers during a start operation. That is to reduce manual work for the administrator.</p><p>(optional, boolean, default false)</p> <p><b>MONITOR_SERVICES</b></p>
<p>Within a SAP instance there can be several services. Usually you will find the defined services in the START profile of the related instance (Attention: with SAP Release 7.10 the START profile content was moved to the instance profile). Not all of those services are worth to monitor by the cluster. For example you properly do not like to failover your SAP instance, if the central syslog collector daemon fails. Those services are monitored within the SAPInstance resource agent:</p><p>- disp+work</p>
<p>- msg_server</p>
<p>- enserver (ENSA1)</p>
<p>- enq_server (ENSA2)</p>
<p>- enrepserver (ENSA1)</p>
<p>- enq_replicator (ENSA2)</p>
<p>- jcontrol</p>
<p>- jstart</p>
<p>Some other services could be monitored as well. They have to be given with the parameter MONITOR_SERVICES, e.g.:</p>
<p>- sapwebdisp - TREXDaemon.x</p>
<p>That names match the strings used in the output of the command 'sapcontrol -nr [Instance-Nr] -function GetProcessList'. The default should fit most cases where you want to manage a SAP Instance from the cluster. You may change this with this parameter, if you like to monitor more/less or other services that sapstartsrv supports. You may specify multiple services separated by a | (pipe) sign in this parameter: disp+work|msg_server|enserver</p>
<p>(optional, string, default &quot;disp+work|msg_server|enserver|enrepserver|jcontrol|jstart|enq_server|enq_replicator&quot;)</p> <p><b>SHUTDOWN_METHOD</b></p>
<p>Usually a SAP Instance is stopped by the command 'sapcontrol -nr InstanceNr -function Stop'. SHUTDOWN_METHOD=KILL means to kill the SAP Instance using OS commands. SAP processes of the instance are terminated with 'kill -9', shared memory is deleted with 'cleanipc' and the 'kill.sap' file will be deleted. That method is much faster than the graceful stop, but the instance does not have the chance to say goodbye to other SAPinstances in the same system. USE AT YOUR OWN RISK !!</p><p>(optional, string, default &quot;normal&quot;)</p> <p><b>ERS_InstanceName</b></p>
<p>Only used in a Promotable resource configuration: The full qualified SAP enqueue replication instance name. e.g. P01_ERS02_sapp01ers. Usually this is the name of the SAP instance profile. The enqueue replication instance must be installed, before you want to configure a promotable cluster resource.</p><p>The promotable configuration in the cluster must use this properties: clone_max = 2 clone_node_max = 1 master_node_max = 1 master_max = 1</p>
<p>(unique, optional, string, no default)</p> <p><b>ERS_START_PROFILE</b></p>
<p>Only used in a Promotable resource configuration: The parameter ERS_InstanceName must also be set in this configuration. The name of the SAP START profile. Specify this parameter, if you have changed the name of the SAP START profile after the default SAP installation. As SAP release 7.10 does not have a START profile anymore, you need to specify the Instance Profile than.</p><p>(unique, optional, string, no default)</p> <p><b>PRE_START_USEREXIT</b></p>
<p>The full qualified path where to find a script or program which should be executed before this resource gets started.</p><p>(optional, string, no default)</p> <p><b>POST_START_USEREXIT</b></p>
<p>The full qualified path where to find a script or program which should be executed after this resource got started.</p><p>(optional, string, no default)</p> <p><b>PRE_STOP_USEREXIT</b></p>
<p>The full qualified path where to find a script or program which should be executed before this resource gets stopped.</p><p>(optional, string, no default)</p> <p><b>POST_STOP_USEREXIT</b></p>
<p>The full qualified path where to find a script or program which should be executed after this resource got stopped.</p><p>(optional, string, no default)</p> <p><b>IS_ERS</b></p>
<p>Only used for ASCS/ERS SAP Netweaver installations without implementing a promotable resource to allow the ASCS to 'find' the ERS running on another cluster node after a resource failure. This parameter should be set to true 'only' for the ERS instance for implementations following the SAP NetWeaver 7.40 HA certification (NW-HA-CLU-740). This includes also systems for NetWeaver less than 7.40, if you like to implement the NW-HA-CLU-740 scenario.</p><p>(optional, boolean, default false)</p> <p><b>MINIMAL_PROBE</b></p>
<p>Setting MINIMAL_PROBE=true forces the resource agent to do only minimal check during a probe. This is needed for special file system setups. The MINIMAL_PROBE=true is only supported, if requested either by your vendor's support or if described in an architecture document from your HA vendor.</p><p>(optional, boolean, default false)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 180s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 240s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 60s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 60s. Suggested interval: 120s.</p>
<p><b>monitor (Unpromoted role)</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 60s. Suggested interval: 121s.</p>
<p><b>monitor (Promoted role)</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 60s. Suggested interval: 119s.</p>
<p><b>promote</b></p>
<p>Promotes the resource to the Master role. Suggested minimum timeout: 320s.</p>
<p><b>demote</b></p>
<p>Demotes the resource to the Slave role. Suggested minimum timeout: 320s.</p>
<p><b>reload</b></p>
<p>Suggested minimum timeout: 320s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>methods</b></p>
<p>Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a SAPInstance resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_SAPInstance ocf:heartbeat:SAPInstance \
  params \
    InstanceName=<i>string</i> \
  op monitor depth=&quot;0&quot; timeout=&quot;60s&quot; interval=&quot;120s&quot; \
  op monitor depth=&quot;0&quot; timeout=&quot;60s&quot; interval=&quot;121s&quot; role=&quot;Unpromoted&quot; \
  op monitor depth=&quot;0&quot; timeout=&quot;60s&quot; interval=&quot;119s&quot; role=&quot;Promoted&quot; </pre>  <pre>ms ms_SAPInstance p_SAPInstance \
  meta notify=&quot;true&quot; interleave=&quot;true&quot;</pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a SAPInstance resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_SAPInstance ocf:heartbeat:SAPInstance \
  InstanceName=<i>string</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;60s&quot; interval=&quot;120s&quot; \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;60s&quot; interval=&quot;121s&quot; role=&quot;Unpromoted&quot; \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;60s&quot; interval=&quot;119s&quot; role=&quot;Promoted&quot; promotable</pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>

---
title: "acct_gather.conf(5)"
name: "acct_gather-conf"
section: "5"
letter: "a"
url: "/docs/linux/man/5-acct_gather-conf/"
description: "acct_gather.conf – Slurm configuration file for the acct_gather plugins"
---

<p><b>acct_gather.conf</b> - Slurm configuration file for the acct_gather plugins</p>
 <h2>DESCRIPTION</h2>
<p><b>acct_gather.conf</b> is a UTF8 formatted file which defines parameters used by Slurm's acct_gather related plugins. The file will always be located in the same directory as the <b>slurm.conf</b>.</p>
<p>Parameter names are case insensitive but parameter values are case sensitive. Any text following a &quot;#&quot; in the configuration file is treated as a comment through the end of that line. The size of each line in the file is limited to 1024 characters.</p>
<p>Changes to the configuration file take effect upon restart of the Slurm daemons.</p>

<p>The following <b>acct_gather.conf</b> parameters are defined to control the general behavior of various plugins in Slurm.</p>

<p>The <b>acct_gather.conf</b> file is different than other Slurm .conf files. Each plugin defines which options are available. Each plugin to be loaded must be specified in the <b>slurm.conf</b> under the following configuration entries:</p>
<p>• AcctGatherEnergyType (plugin type=<i>acct_gather_energy</i>) <br/> • AcctGatherInterconnectType (plugin type=<i>acct_gather_interconnect</i>) <br/> • AcctGatherFilesystemType (plugin type=<i>acct_gather_filesystem</i>) <br/> • AcctGatherProfileType (plugin type=<i>acct_gather_profile</i>)</p>

<p>If the respective plugin for an option is not loaded then that option will be unknown to Slurm, causing the daemon to fatal on initialization. If you decide to change plugin types in <b>slurm.conf</b>, also make sure to change the related options in <b>acct_gather.conf</b>.</p>
 <h2>acct_gather_energy/gpu</h2>
<p>Required entry in slurm.conf:</p> <pre>AcctGatherEnergyType=acct_gather_energy/gpu</pre><p>This plugin doesn't read any options from <b>acct_gather.conf</b>.
<br/>
Dataset provided by the plugin is: Energy.</p><dl> 
 

</dl> <h2>acct_gather_energy/IPMI</h2>
<p>Required entry in slurm.conf:</p> <pre>AcctGatherEnergyType=acct_gather_energy/ipmi</pre> <p>Options used for acct_gather_energy/ipmi are as follows:</p>
 <dl> 
<dt><b>EnergyIPMIFrequency</b>=&lt;number&gt;</dt> 
<dd>This parameter is the number of seconds between BMC access samples. Ideally it should be higher or equal to <b>JobAcctGatherFrequency</b>, otherwise the JobAcctGather plugin will get repeated values in successive polls.</dd>
</dl>
<dl> 
<dt><b>EnergyIPMICalcAdjustment</b>=&lt;yes|no&gt;</dt> 
<dd>If set to &quot;yes&quot;, the consumption between the last BMC access sample and a step consumption update is approximated to get more accurate task consumption. The adjustment is made at the step start and each time the consumption is updated, including the step end. The approximations are not accumulated, only the first and last adjustments are used to calculated the consumption. The default is &quot;no&quot;.</dd>
</dl>
<dl> 
<dt><b>EnergyIPMIPowerSensors</b>=&lt;key=values&gt;</dt> 
<dd>Optionally specify the ids of the sensors to used. Multiple &lt;key=values&gt; can be set with &quot;;&quot; separators. The key &quot;Node&quot; is mandatory and is used to know the consumed energy for nodes (scontrol show node) and jobs (sacct). Other keys are optional and are named by administrator. These keys are useful only when profile is activated for energy to store power (in watt) of each key. &lt;values&gt; are integers except when using DCMI. Multiple values can be set with &quot;,&quot; separators. The sum of the listed sensors is used for each key. EnergyIPMIPowerSensors is optional, default value is &quot;Node=&lt;value&gt;&quot; where &quot;&lt;value&gt;&quot; is the id of the first power sensor returned by ipmi-sensors. <br/> i.e. <br/> EnergyIPMIPowerSensors=Node=16,19,23,26;Socket0=16,23;Socket1=19,26;SSUP=23,26;KNC=16,19 <br/> EnergyIPMIPowerSensors=Node=29,32;SSUP0=29;SSUP1=32 <br/> EnergyIPMIPowerSensors=Node=1280 <p>Data Center Manageability Interface - acct_gather_energy/ipmi supports gathering power data through DCMI IPMI extension commands. When configured, the ipmi plugin will query the DCMI using the &quot;System Power mode&quot; or the &quot;Enhanced System Power Statistics mode&quot; flags depending on the configuration.</p> <p>To configure one or the other, the special sensor values DCMI or DCMI_ENHANCED can be used, for example: <br/> EnergyIPMIPowerSensors=Node=DCMI <br/> EnergyIPMIPowerSensors=Node=DCMI_ENHANCED</p>  </dd>
</dl>
<p>The following <b>acct_gather.conf</b> parameters are defined to control the IPMI config default values for libipmiconsole.</p>

<dl> 
<dt><b>EnergyIPMIUsername</b>=<i>USERNAME</i></dt> 
<dd>Specify BMC Username.</dd>
</dl>
<dl> 
<dt><b>EnergyIPMIPassword</b>=<i>PASSWORD</i></dt> 
<dd>Specify BMC Password.</dd>
</dl><p>Datasets provided by the plugin have name: &lt;IPMI_SENSOR_LABEL&gt;Power.</p><dl> 
 

</dl> <h3>NOTES:</h3>
<p>This plugin requires the freeipmi development files to be installed and linkable at configure time. The plugin will not build otherwise. When building the RPM, <i>rpmbuild ... --with freeipmi</i> can be specified to explicitly check for these dependencies.</p>
 <h2>acct_gather_energy/rapl</h2>
<p>Required entry in slurm.conf:</p> <pre>AcctGatherEnergyType=acct_gather_energy/rapl</pre><p>This plugin doesn't read any options from <b>acct_gather.conf</b>.
<br/>
Dataset provided by the plugin is: Power.</p><dl> 
 

</dl> <h2>acct_gather_energy/XCC</h2>
<p>Required entry in slurm.conf:</p> <pre>AcctGatherEnergyType=acct_gather_energy/xcc</pre> <p>Options used for acct_gather_energy/xcc include only in-band communications with XClarity Controller, thus a reduced set of configurations is supported:</p>
 <dl> 
<dt><b>EnergyIPMIFrequency</b>=&lt;number&gt;</dt> 
<dd>This parameter is the number of seconds between XCC access samples. Default is 30 seconds.</dd>
</dl>
<dl> 
<dt><b>EnergyIPMITimeout</b>=&lt;number&gt;</dt> 
<dd>Timeout, in seconds, for initializing the IPMI XCC context for a new gathering thread. Default is 10 seconds.</dd>
</dl><p>Datasets provided by the plugin are: Energy, CurrPower.</p><dl> 
 

</dl> <h2>acct_gather_filesystem/lustre</h2>
<p>Required entry in slurm.conf:</p> <pre>AcctGatherFilesystemType=acct_gather_filesystem/lustre</pre><p>This plugin doesn't read any options from <b>acct_gather.conf</b>.
<br/>
Datasets provided by the plugin are: Reads, ReadMB, Writes, WriteMB.</p><dl> 
 

</dl> <h2>acct_gather_profile/HDF5</h2>
<p>Required entry in slurm.conf:</p> <pre>AcctGatherProfileType=acct_gather_profile/hdf5</pre> <p>Options used for acct_gather_profile/hdf5 are as follows:</p>
 <dl> 
<dt><b>ProfileHDF5Dir</b>=&lt;path&gt;</dt> 
<dd>This parameter is the path to the shared folder into which the acct_gather_profile plugin will write detailed data (usually as an HDF5 file). The directory is assumed to be on a file system shared by the controller and all compute nodes. This is a required parameter.</dd>
</dl>
<dl> 
<dt><b>ProfileHDF5Default</b></dt> 
<dd>A comma-delimited list of data types to be collected for each job submission. Allowed values are:</dd>
</dl> <dl> 
<dt><b>All</b></dt> 
<dd>All data types are collected. (Cannot be combined with other values.)</dd>
</dl>
<dl> 
<dt><b>None</b></dt> 
<dd>No data types are collected. This is the default. (Cannot be combined with other values.)</dd>
</dl>
<dl> 
<dt><b>Energy</b></dt> 
<dd>Energy data is collected.</dd>
</dl>
<dl> 
<dt><b>Filesystem</b></dt> 
<dd>File system (Lustre) data is collected.</dd>
</dl>
<dl> 
<dt><b>Network</b></dt> 
<dd>Network (InfiniBand) data is collected.</dd>
</dl>
<dl> 
<dt><b>Task</b></dt> 
<dd>Task (I/O, Memory, ...) data is collected.</dd>
</dl> <h2>acct_gather_profile/InfluxDB</h2>
<p>Required entry in slurm.conf:</p> <pre>AcctGatherProfileType=acct_gather_profile/influxdb</pre> <p>The InfluxDB plugin provides the same information as the HDF5 plugin but will instead send information to the configured InfluxDB server.</p>
<p>The InfluxDB plugin is designed against 1.x protocol of InfluxDB. Any site running a v2.x InfluxDB server will need to configure a v1.x compatibility endpoint along with the correct user and password authorization. Token authentication is not currently supported.</p> <h3>Options:</h3>
<dl> 
<dt><b>ProfileInfluxDBDatabase</b></dt> 
<dd>InfluxDB v1.x database name where profiling information is to be written. InfluxDB v2.x bucket name where profiling information is to be written.</dd>
</dl>
<dl> 
<dt><b>ProfileInfluxDBDefault</b></dt> 
<dd>A comma-delimited list of data types to be collected for each job submission. Allowed values are:</dd>
</dl> <dl> 
<dt><b>All</b></dt> 
<dd>All data types are collected. Cannot be combined with other values.</dd>
</dl>
<dl> 
<dt><b>None</b></dt> 
<dd>No data types are collected. This is the default. Cannot be combined with other values.</dd>
</dl>
<dl> 
<dt><b>Energy</b></dt> 
<dd>Energy data is collected.</dd>
</dl>
<dl> 
<dt><b>Filesystem</b></dt> 
<dd>File system (Lustre) data is collected.</dd>
</dl>
<dl> 
<dt><b>Network</b></dt> 
<dd>Network (InfiniBand) data is collected.</dd>
</dl>
<dl> 
<dt><b>Task</b></dt> 
<dd>Task (I/O, Memory, ...) data is collected.</dd>
</dl>
<dl> 
<dt><b>ProfileInfluxDBExtraTags</b>=&lt;tags&gt;</dt> 
<dd>A comma-delimited list of additional tags to attach to every InfluxDB measurement. Requires <b>ProfileInfluxDBFlags=grouped_fields</b>. Valid tags are:</dd>
</dl> <dl> 
<dt><b>cluster</b></dt> 
<dd>The Slurm cluster name.</dd>
</dl>
<dl> 
<dt><b>sluid</b></dt> 
<dd>The SLUID of the job.</dd>
</dl>
<dl> 
<dt><b>uid</b></dt> 
<dd>The user ID of the user who ran the job.</dd>
</dl>
<dl> 
<dt><b>user</b></dt> 
<dd>The user name of the user who ran the job.</dd>
</dl> 
<dl> 
<dt><b>ProfileInfluxDBFlags</b>=&lt;flags&gt;</dt> 
<dd>A comma-delimited list of flags that tune the InfluxDB plugin behavior. Valid flags are:</dd>
</dl> <dl> 
<dt><b>grouped_fields</b></dt> 
<dd>Emit all fields from a single sample as one InfluxDB measurement line, with the dataset name (e.g., &quot;task&quot;, &quot;network&quot;, &quot;filesystem&quot;, &quot;energy&quot;) as the measurement, rather than one measurement per field. This reduces InfluxDB series cardinality and removes ambiguity caused by identical field names coming from different plugins.</dd>
</dl> 
<dl> 
<dt><b>ProfileInfluxDBFrequency</b>=&lt;seconds&gt;</dt> 
<dd>How often in seconds data should be sent to the InfluxDB server. Note that in practice, profile data will be sent no more often than every JobAcctGatherFrequency seconds. A value of 0 disables buffering in the plugin so that data is sent to the InfluxDB server as soon it is collected. In all cases, data is sent to InfluxDB whenever the plugin's internal buffer is full and at the end of each job step. Default is 30 seconds.</dd>
</dl>
<dl> 
<dt><b>ProfileInfluxDBHost</b>=&lt;hostname&gt;:&lt;port&gt;</dt> 
<dd>The hostname of the machine where the <i>InfluxDB</i> instance is executed and the port used by the HTTP API. The port used by the HTTP API is the one configured through the bind-address influxdb.conf option in the [http] section. Example: <pre>ProfileInfluxDBHost=myinfluxhost:8086</pre> </dd>
</dl>
<dl> 
<dt><b>ProfileInfluxDBPass</b></dt> 
<dd>Password for username configured in ProfileInfluxDBUser. Required in v2.x and optional in v1.x InfluxDB.</dd>
</dl>
<dl> 
<dt><b>ProfileInfluxDBRTPolicy</b></dt> 
<dd>The InfluxDB v1.x retention policy name for the database configured in ProfileInfluxDBDatabase option. If unset, InfluxDB writes to the default retention policy. <p>For InfluxDB v2.x, this value is passed on the v1-compatibility <b>/write</b> endpoint and, together with ProfileInfluxDBDatabase, selects a DBRP mapping that resolves to a v2 bucket. Recent v2.x releases auto-create a default DBRP mapping per bucket, so leaving this option unset is usually sufficient.</p> </dd>
</dl>
<dl> 
<dt><b>ProfileInfluxDBUser</b></dt> 
<dd>InfluxDB username that should be used to gain access to the database configured in ProfileInfluxDBDatabase. Required in v2.x and optional in v1.x InfluxDB. This is only needed if InfluxDB v1.x is configured with authentication enabled in the [http] config section and a user has been granted at least WRITE access to the database. See also <b>ProfileInfluxDBPass</b>.</dd>
</dl>
<dl> 
<dt><b>ProfileInfluxDBTimeout</b>=&lt;seconds&gt;</dt> 
<dd>The maximum time in seconds that an HTTP query to the InfluxDB server can take. After this timeout the data is discarded. Be aware that a long timeout can drain your nodes if the InfluxDB server is unresponsive and, when terminating the job, the last dataset takes more than UnkillableStepTimeout to be sent. Internally, that option sets CURLOPT_TIMEOUT library option. Default is 10 seconds.</dd>
</dl> <h3>NOTES:</h3>
<p>This plugin requires the libcurl development files to be installed and linkable at configure time. The plugin will not build otherwise.</p>
<p>Information on how to install and configure InfluxDB and manage databases, retention policies and such is available on the official webpage.</p>
<p>Collected information is written from every compute node where a job runs to the <i>InfluxDB</i> instance listening on the ProfileInfluxDBHost. In order to avoid overloading the <i>InfluxDB</i> instance with incoming connection requests, the plugin uses an internal buffer which is filled with samples. Once the buffer is full, a HTTP API write request is performed and the buffer is emptied to hold subsequent samples. A final request is also performed when a task ends even if the buffer isn't full.</p>
<p>Failed HTTP API write requests are silently discarded. This means that collected profile information in the plugin buffer is lost if it can't be written to the <i>InfluxDB</i> database for any reason.</p>
<p>Plugin messages are logged along with the slurmstepd logs to SlurmdLogFile. In order to troubleshoot any issues, it is recommended to temporarily increase the slurmd debug level to debug3 and add Profile to the debug flags. This can be accomplished by setting the slurm.conf SlurmdDebug and DebugFlags respectively or dynamically through scontrol setdebug and setdebugflags.</p>
<p>Grafana can be used to create charts based on the data held by InfluxDB. This kind of tool permits one to create dashboards, tables and other graphics using the stored time series.</p>
 <h2>acct_gather_interconnect/OFED</h2>
<p>Required entry in slurm.conf:</p> <pre>AcctGatherInterconnectType=acct_gather_interconnect/ofed</pre> <p>Options used for acct_gather_interconnect/ofed are as follows:</p>
 <dl> 
<dt><b>InfinibandOFEDPort</b>=&lt;number&gt;</dt> 
<dd>This parameter represents the port number of the local Infiniband card that we are willing to monitor. The default port is 1.</dd>
</dl><p>Datasets provided by the plugin: PacketsIn, PacketsOut, InMB, OutMB</p> <h2>acct_gather_interconnect/sysfs</h2>
<p>Required entry in slurm.conf:</p> <pre>AcctGatherInterconnectType=acct_gather_interconnect/sysfs</pre> <p>Options used for acct_gather_interconnect/sysfs are as follows:</p>
 <dl> 
<dt><b>SysfsInterfaces</b>=&lt;interfaces&gt;</dt> 
<dd>Comma-separated list of interface names to collect statistics from. Usage from all listed interfaces will be summed together, and is not broken down individually.</dd>
</dl><p>Datasets provided by the plugin: PacketsIn, PacketsOut, InMB, OutMB</p> <h2>EXAMPLE</h2>
<pre>###
# Slurm acct_gather configuration file
###
# Parameters for acct_gather_energy/impi plugin
EnergyIPMIFrequency=10
EnergyIPMICalcAdjustment=yes
#
# Parameters for acct_gather_profile/hdf5 plugin
ProfileHDF5Dir=/app/slurm/profile_data
# Parameters for acct_gather_interconnect/ofed plugin
InfinibandOFEDPort=1</pre>
 <h2>COPYING</h2>
<p>Copyright (C) 2012-2013 Bull. Copyright (C) 2012-2022 SchedMD LLC. Produced at Bull (cf, DISCLAIMER).</p>
<p>This file is part of Slurm, a resource management program. For details, see &lt;https://slurm.schedmd.com/&gt;.</p>
<p>Slurm is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Slurm is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
 <h2>SEE ALSO</h2>
<p><b>slurm.conf</b>(5)</p>

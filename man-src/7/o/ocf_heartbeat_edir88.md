---
title: "ocf_heartbeat_edir88(7)"
name: "ocf_heartbeat_edir88"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_edir88/"
description: "ocf_heartbeat_eDir88 – Manages a Novell eDirectory directory server"
---

<p>ocf_heartbeat_eDir88 – Manages a Novell eDirectory directory server</p> <h2>SYNOPSIS</h2>
<pre><code>eDir88 [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Resource script for managing an eDirectory instance. Manages a single instance of eDirectory as an HA resource. The &quot;multiple instances&quot; feature or eDirectory has been added in version 8.8. This script will not work for any version of eDirectory prior to 8.8. This RA can be used to load multiple eDirectory instances on the same host.</p>
<p>It is very strongly recommended to put eDir configuration files (as per the eDir_config_file parameter) on local storage on each node. This is necessary for this RA to be able to handle situations where the shared storage has become unavailable. If the eDir configuration file is not available, this RA will fail, and heartbeat will be unable to manage the resource. Side effects include STONITH actions, unmanageable resources, etc...</p>
<p>Setting a high action timeout value is _very_ _strongly_ recommended. eDir with IDM can take in excess of 10 minutes to start. If heartbeat times out before eDir has had a chance to start properly, mayhem _WILL ENSUE_.</p>
<p>The LDAP module seems to be one of the very last to start. So this script will take even longer to start on installations with IDM and LDAP if the monitoring of IDM and/or LDAP is enabled, as the start command will wait for IDM and LDAP to be available.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>eDir_config_file</b></p>
<p>Path to configuration file for eDirectory instance.</p><p>(unique, optional, string, default &quot;/etc/opt/novell/eDirectory/conf/nds.conf&quot;)</p> <p><b>eDir_monitor_ldap</b></p>
<p>Should we monitor if LDAP is running for the eDirectory instance?</p><p>(optional, boolean, default 0)</p> <p><b>eDir_monitor_idm</b></p>
<p>Should we monitor if IDM is running for the eDirectory instance?</p><p>(optional, boolean, default 0)</p> <p><b>eDir_jvm_initial_heap</b></p>
<p>Value for the DHOST_INITIAL_HEAP java environment variable. If unset, java defaults will be used.</p><p>(optional, integer, no default)</p> <p><b>eDir_jvm_max_heap</b></p>
<p>Value for the DHOST_MAX_HEAP java environment variable. If unset, java defaults will be used.</p><p>(optional, integer, no default)</p> <p><b>eDir_jvm_options</b></p>
<p>Value for the DHOST_OPTIONS java environment variable. If unset, original values will be used.</p><p>(optional, string, no default)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 600s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 600s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 60s. Suggested interval: 30s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a eDir88 resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_eDir88 ocf:heartbeat:eDir88 \
  op monitor timeout=&quot;60s&quot; interval=&quot;30s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a eDir88 resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_eDir88 ocf:heartbeat:eDir88 \
  op monitor timeout=&quot;60s&quot; interval=&quot;30s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>

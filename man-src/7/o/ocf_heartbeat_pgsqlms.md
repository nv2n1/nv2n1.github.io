---
title: "ocf_heartbeat_pgsqlms(7)"
name: "ocf_heartbeat_pgsqlms"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_pgsqlms/"
description: "ocf_heartbeat_pgsqlms – A PostgreSQL multi-state resource agent for Pacemaker"
---

<p>ocf_heartbeat_pgsqlms – A PostgreSQL multi-state resource agent for Pacemaker</p> <h2>SYNOPSIS</h2>
<pre><code>pgsqlms [start | stop | monitor | promote | demote | notify | reload | methods | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Resource script for PostgreSQL in replication. It manages PostgreSQL servers using streaming replication as an HA resource.</p> <h2>SUPPORTED PARAMETERS</h2>
<dl> 
<dt><b>pgdata</b></dt> 
<dd>Location of the PGDATA of your instance <p>(optional, string, default &quot;/var/lib/pgsql/data&quot;)</p> </dd> 
<dt><b>pghost</b></dt> 
<dd>The socket directory or IP address to use to connect to the local instance <p>(optional, string, default &quot;/var/run/postgresql&quot;)</p> </dd> 
<dt><b>pgport</b></dt> 
<dd>The port to connect to the local instance <p>(optional, integer, default &quot;5432&quot;)</p> </dd> 
<dt><b>bindir</b></dt> 
<dd>Location of the PostgreSQL binaries. <p>(optional, string, default &quot;/usr/bin&quot;)</p> </dd> 
<dt><b>system_user</b></dt> 
<dd>The system owner of your instance's process <p>(optional, string, default &quot;postgres&quot;)</p> </dd> 
<dt><b>recovery_template</b></dt> 
<dd><b>ONLY</b> for PostgreSQL 11 and bellow. <p>The local template that will be copied as the &quot;PGDATA/recovery.conf&quot; file. This template file must exists on all node.</p> <p>With PostgreSQL 12 and higher, the cluster will refuse to start if this parameter is set or a template file is found.</p> <p>(optional, string, default &quot;$PGDATA/recovery.conf.pcmk&quot;)</p> </dd> 
<dt><b>maxlag</b></dt> 
<dd>Maximum lag allowed on a standby before we set a negative master score on it. The calculation is based on the difference between the current xlog location on the master and the write location on the standby. <p>(optional, integer, default &quot;0&quot; disables this feature)</p> </dd> 
<dt><b>datadir</b></dt> 
<dd>Path to the directory set in &quot;data_directory&quot; from your postgresql.conf file. This parameter has same default than PostgreSQL itself: the &quot;pgdata&quot; parameter value. <p>Unless you have a special PostgreSQL setup and you understand this parameter, <b>ignore it</b></p> <p>(optional, string, default to the value of &quot;pgdata&quot;)</p> </dd> 
<dt><b>start_opts</b></dt> 
<dd>Additional arguments given to the postgres process on startup. See &quot;postgres --help&quot; for available options. Useful when the postgresql.conf file is not in the data directory (PGDATA), eg.:  <pre>  -c config_file=/etc/postgresql/9.3/main/postgresql.conf
    </pre> <p>(optinal, string, default &quot;&quot;)</p> </dd>
</dl> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<dl> 
<dt><b>start</b></dt> 
<dd>Starts the resource. Suggested minimum timeout: 60.</dd> 
<dt><b>stop</b></dt> 
<dd>Stops the resource. Suggested minimum timeout: 60.</dd> 
<dt><b>reload</b></dt> 
<dd>Suggested minimum timeout: 20.</dd> 
<dt><b>promote</b></dt> 
<dd>Promotes the resource to the Master role. Suggested minimum timeout: 30.</dd> 
<dt><b>demote</b></dt> 
<dd>Demotes the resource to the Slave role. Suggested minimum timeout: 120.</dd> 
<dt><b>monitor (Master role)</b></dt> 
<dd>Performs a detailed status check. Suggested minimum timeout: 10. Suggested interval: 15.</dd> 
<dt><b>monitor (Slave role)</b></dt> 
<dd>Performs a detailed status check. Suggested minimum timeout: 10. Suggested interval: 16.</dd> 
<dt><b>notify</b></dt> 
<dd>Suggested minimum timeout: 60</dd> 
<dt><b>meta-data</b></dt> 
<dd>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5.</dd> 
<dt><b>methods</b></dt> 
<dd>Suggested minimum timeout: 5.</dd> 
<dt><b>validate-all</b></dt> 
<dd>Performs a validation of the resource configuration. Suggested minimum timeout: 5.</dd>
</dl> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a pgsqlms resource using the <b>crm</b>(8) shell:</p>

<pre>  primitive pgsqld pgsqlms                                                 \
    params pgdata=&quot;/var/lib/postgresql/9.6/main&quot;                           \
      bindir=&quot;/usr/lib/postgresql/9.6/bin&quot;                                 \
      pghost=&quot;/var/run/postgresql&quot;                                         \
      recovery_template=&quot;/etc/postgresql/9.6/main/recovery.conf.pcmk&quot;      \
      start_opts=&quot;-c config_file=/etc/postgresql/9.6/main/postgresql.conf&quot; \
    op start timeout=60s                                                   \
    op stop timeout=60s                                                    \
    op promote timeout=30s                                                 \
    op demote timeout=120s                                                 \
    op monitor interval=15s timeout=10s role=&quot;Master&quot;                      \
    op monitor interval=16s timeout=10s role=&quot;Slave&quot;                       \
    op notify timeout=60s
  ms pgsql-ha pgsqld meta notify=true
</pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a pgsqlms resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8):</p>

<pre>  pcs resource create pgsqld ocf:heartbeat:pgsqlms            \
    bindir=/usr/pgsql-9.6/bin pgdata=/var/lib/pgsql/9.6/data  \
    op start timeout=60s                                      \
    op stop timeout=60s                                       \
    op promote timeout=30s                                    \
    op demote timeout=120s                                    \
    op monitor interval=15s timeout=10s role=&quot;Master&quot;         \
    op monitor interval=16s timeout=10s role=&quot;Slave&quot;          \
    op notify timeout=60s --master notify=true
</pre> <h2>SEE ALSO</h2>
<p>http://clusterlabs.org/</p> <h2>AUTHOR</h2>
<p>Jehan-Guillaume de Rorthais and Mael Rimbault.</p>

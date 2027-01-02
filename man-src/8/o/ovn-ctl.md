---
title: "ovn-ctl(8)"
name: "ovn-ctl"
section: "8"
letter: "o"
url: "/docs/linux/man/8-ovn-ctl/"
description: "ovn-ctl – Open Virtual Network northbound daemon lifecycle utility"
---

<p>ovn-ctl – Open Virtual Network northbound daemon lifecycle utility</p> <h2>SYNOPSIS</h2>
<pre><code>ovn-ctl [options] command [-- extra_args]</code></pre><h2>DESCRIPTION</h2>
<p>This program is intended to be invoked internally by Open Virtual Network startup scripts. System administrators should not normally invoke it directly.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>start_northd</b></dt> 
<dd></dd> 
<dt><b>start_controller</b></dt> 
<dd></dd> 
<dt><b>start_controller_vtep</b></dt> 
<dd></dd> 
<dt><b>start_ic</b></dt> 
<dd></dd> 
<dt><b>stop_northd</b></dt> 
<dd></dd> 
<dt><b>stop_controller</b></dt> 
<dd></dd> 
<dt><b>stop_controller_vtep</b></dt> 
<dd></dd> 
<dt><b>stop_ic</b></dt> 
<dd></dd> 
<dt><b>restart_northd</b></dt> 
<dd></dd> 
<dt><b>restart_controller</b></dt> 
<dd></dd> 
<dt><b>restart_controller_vtep</b></dt> 
<dd></dd> 
<dt><b>restart_ic</b></dt> 
<dd></dd> 
<dt><b>promote_ovnnb</b></dt> 
<dd></dd> 
<dt><b>promote_ovnsb</b></dt> 
<dd></dd> 
<dt><b>demote_ovnnb</b></dt> 
<dd></dd> 
<dt><b>demote_ovnsb</b></dt> 
<dd></dd> 
<dt><b>status_ovnnb</b></dt> 
<dd></dd> 
<dt><b>status_ovnsb</b></dt> 
<dd></dd> 
<dt><b>start_ovsdb</b></dt> 
<dd></dd> 
<dt><b>start_nb_ovsdb</b></dt> 
<dd></dd> 
<dt><b>start_sb_ovsdb</b></dt> 
<dd></dd> 
<dt><b>stop_ovsdb</b></dt> 
<dd></dd> 
<dt><b>stop_nb_ovsdb</b></dt> 
<dd></dd> 
<dt><b>stop_sb_ovsdb</b></dt> 
<dd></dd> 
<dt><b>restart_ovsdb</b></dt> 
<dd></dd> 
<dt><b>run_nb_ovsdb</b></dt> 
<dd></dd> 
<dt><b>run_sb_ovsdb</b></dt> 
<dd></dd> 
<dt><b>promote_ic_nb</b></dt> 
<dd></dd> 
<dt><b>promote_ic_sb</b></dt> 
<dd></dd> 
<dt><b>demote_ic_nb</b></dt> 
<dd></dd> 
<dt><b>demote_ic_sb</b></dt> 
<dd></dd> 
<dt><b>status_ic_nb</b></dt> 
<dd></dd> 
<dt><b>status_ic_sb</b></dt> 
<dd></dd> 
<dt><b>start_ic_ovsdb</b></dt> 
<dd></dd> 
<dt><b>start_ic_nb_ovsdb</b></dt> 
<dd></dd> 
<dt><b>start_ic_sb_ovsdb</b></dt> 
<dd></dd> 
<dt><b>stop_ic_ovsdb</b></dt> 
<dd></dd> 
<dt><b>stop_ic_nb_ovsdb</b></dt> 
<dd></dd> 
<dt><b>stop_ic_sb_ovsdb</b></dt> 
<dd></dd> 
<dt><b>restart_ic_ovsdb</b></dt> 
<dd></dd> 
<dt><b>run_ic_nb_ovsdb</b></dt> 
<dd></dd> 
<dt><b>run_ic_sb_ovsdb</b></dt> 
<dd></dd> 
<dt><b>start_ovnbr_ovsdb</b></dt> 
<dd></dd> 
<dt><b>start_br_controller</b></dt> 
<dd></dd> 
<dt><b>stop_ovnbr_ovsdb</b></dt> 
<dd></dd> 
<dt><b>stop_br_controller</b></dt> 
<dd></dd> 
<dt><b>restart_ovnbr_ovsdb</b></dt> 
<dd></dd> 
<dt><b>restart_br_controller</b></dt> 
<dd></dd> 
<dt><b>status_ovnbr_ovsdb</b></dt> 
<dd></dd> 
<dt><b>status_br_controller</b></dt> 
<dd></dd> 
<dt><b>run_ovnbr_ovsdb</b></dt> 

</dl> <h2>OPTIONS</h2>
<p><b>--ovn-northd-priority=</b><i>NICE</i><b></b></p>
<p><b>--ovn-northd-wrapper=</b><i>WRAPPER</i><b></b></p>
<p><b>--ovn-controller-priority=</b><i>NICE</i><b></b></p>
<p><b>--ovn-controller-wrapper=</b><i>WRAPPER</i><b></b></p>
<p><b>--ovn-ic-priority=</b><i>NICE</i><b></b></p>
<p><b>--ovn-ic-wrapper=</b><i>WRAPPER</i><b></b></p>
<p><b>--ovsdb-nb-wrapper=</b><i>WRAPPER</i><b></b></p>
<p><b>--ovsdb-sb-wrapper=</b><i>WRAPPER</i><b></b></p>
<p><b>--ovn-br-controller-priority=</b><i>NICE</i><b></b></p>
<p><b>--ovn-br-controller-wrapper=</b><i>WRAPPER</i><b></b></p>
<p><b>--ovn-user=</b><i>USER:GROUP</i><b></b></p>
<p><b>-h</b> | <b>--help</b></p> <h2>FILE LOCATION OPTIONS</h2>
<p><b>--db-sock=</b><i>SOCKET</i><b></b></p>
<p><b>--db-nb-file=</b><i>FILE</i><b></b></p>
<p><b>--db-sb-file=</b><i>FILE</i><b></b></p>
<p><b>--db-nb-schema=</b><i>FILE</i><b></b></p>
<p><b>--db-sb-schema=</b><i>FILE</i><b></b></p>
<p><b>--db-sb-create-insecure-remote=</b><i>yes|no</i><b></b></p>
<p><b>--db-nb-create-insecure-remote=</b><i>yes|no</i><b></b></p>
<p><b>--db-ic-nb-file=</b><i>FILE</i><b></b></p>
<p><b>--db-ic-sb-file=</b><i>FILE</i><b></b></p>
<p><b>--db-ic-nb-schema=</b><i>FILE</i><b></b></p>
<p><b>--db-ic-sb-schema=</b><i>FILE</i><b></b></p>
<p><b>--db-ic-sb-create-insecure-remote=</b><i>yes|no</i><b></b></p>
<p><b>--db-ic-nb-create-insecure-remote=</b><i>yes|no</i><b></b></p>
<p><b>--db-nb-config-file=</b><i>FILE</i><b></b></p>
<p><b>--db-sb-config-file=</b><i>FILE</i><b></b></p>
<p><b>--db-ic-nb-config-file=</b><i>FILE</i><b></b></p>
<p><b>--db-ic-sb-config-file=</b><i>FILE</i><b></b></p>
<p><b>--db-sb-relay-config-file=</b><i>FILE</i><b></b></p>
<p><b>--ovn-controller-ssl-key=</b><i>KEY</i><b></b></p>
<p><b>--ovn-controller-ssl-cert=</b><i>CERT</i><b></b></p>
<p><b>--ovn-controller-ssl-ca-cert=</b><i>CERT</i><b></b></p>
<p><b>--ovn-controller-ssl-bootstrap-ca-cert=</b><i>CERT</i><b></b></p>
<p><b>--db-ovnbr-sock=</b><i>SOCKET</i><b></b></p>
<p><b>--db-ovnbr-file=</b><i>FILE</i><b></b></p>
<p><b>--db-ovnbr-schema=</b><i>FILE</i><b></b></p>
<p><b>--db-ovnbr-create-insecure-remote=</b><i>yes|no</i><b></b></p>
<p><b>--db-ovnbr-config-file=</b><i>FILE</i><b></b></p>
<p><b>--ovn-br-controller-ssl-key=</b><i>KEY</i><b></b></p>
<p><b>--ovn-br-controller-ssl-cert=</b><i>CERT</i><b></b></p>
<p><b>--ovn-br-controller-ssl-ca-cert=</b><i>CERT</i><b></b></p>
<p><b>--ovn-br-controller-ssl-bootstrap-ca-cert=</b><i>CERT</i><b></b></p> <h2>PROTOCOL, CIPHER AND CIPHERSUITE OPTIONS</h2>
<p><b>--ovn-controller-ssl-protocols=</b><i>PROTOCOLS</i><b></b></p>
<p><b>--ovn-ic-ssl-protocols=</b><i>PROTOCOLS</i><b></b></p>
<p><b>--ovn-northd-ssl-protocols=</b><i>PROTOCOLS</i><b></b></p>
<p><b>--ovn-nb-db-ssl-protocols=</b><i>PROTOCOLS</i><b></b></p>
<p><b>--ovn-sb-db-ssl-protocols=</b><i>PROTOCOLS</i><b></b></p>
<p><b>--ovn-ic-nb-db-ssl-protocols=</b><i>PROTOCOLS</i><b></b></p>
<p><b>--ovn-ic-sb-db-ssl-protocols=</b><i>PROTOCOLS</i><b></b></p>
<p><b>--ovn-controller-ssl-ciphers=</b><i>CIPHERS</i><b></b></p>
<p><b>--ovn-ic-ssl-ciphers=</b><i>CIPHERS</i><b></b></p>
<p><b>--ovn-northd-ssl-ciphers=</b><i>CIPHERS</i><b></b></p>
<p><b>--ovn-nb-db-ssl-ciphers=</b><i>CIPHERS</i><b></b></p>
<p><b>--ovn-sb-db-ssl-ciphers=</b><i>CIPHERS</i><b></b></p>
<p><b>--ovn-ic-nb-db-ssl-ciphers=</b><i>CIPHERS</i><b></b></p>
<p><b>--ovn-ic-sb-db-ssl-ciphers=</b><i>CIPHERS</i><b></b></p>
<p><b>--ovn-controller-ssl-ciphersuites=</b><i>CIPHERSUITES</i><b></b></p>
<p><b>--ovn-ic-ssl-ciphersuites=</b><i>CIPHERSUITES</i><b></b></p>
<p><b>--ovn-northd-ssl-ciphersuites=</b><i>CIPHERSUITES</i><b></b></p>
<p><b>--ovn-nb-db-ssl-ciphersuites=</b><i>CIPHERSUITES</i><b></b></p>
<p><b>--ovn-sb-db-ssl-ciphersuites=</b><i>CIPHERSUITES</i><b></b></p>
<p><b>--ovn-ic-nb-db-ssl-ciphersuites=</b><i>CIPHERSUITES</i><b></b></p>
<p><b>--ovn-ic-sb-db-ssl-ciphersuites=</b><i>CIPHERSUITES</i><b></b></p>
<p><b>--ovn-br-controller-ssl-protocols=</b><i>PROTOCOLS</i><b></b></p>
<p><b>--ovn-br-db-ssl-protocols=</b><i>PROTOCOLS</i><b></b></p>
<p><b>--ovn-br-controller-ssl-ciphers=</b><i>CIPHERS</i><b></b></p>
<p><b>--ovn-br-db-ssl-ciphers=</b><i>CIPHERS</i><b></b></p>
<p><b>--ovn-br-db-ssl-ciphersuites=</b><i>CIPHERSUITES</i><b></b></p>
<p><b>--ovn-controller-ssl-server-name=</b><i>NAME</i><b></b></p>
<p><b>--ovn-ic-ssl-server-name=</b><i>NAME</i><b></b></p>
<p><b>--ovn-northd-ssl-server-name=</b><i>NAME</i><b></b></p>
<p><b>--ovn-nb-db-ssl-server-name=</b><i>NAME</i><b></b></p>
<p><b>--ovn-sb-db-ssl-server-name=</b><i>NAME</i><b></b></p>
<p><b>--ovn-ic-nb-db-ssl-server-name=</b><i>NAME</i><b></b></p>
<p><b>--ovn-ic-sb-db-ssl-server-name=</b><i>NAME</i><b></b></p>
<p><b>--ovn-sb-relay-db-ssl-server-name=</b><i>NAME</i><b></b></p> <h2>ADDRESS AND PORT OPTIONS</h2>
<p><b>--db-nb-sync-from-addr=</b><i>IP ADDRESS</i><b></b></p>
<p><b>--db-nb-sync-from-port=</b><i>PORT NUMBER</i><b></b></p>
<p><b>--db-nb-sync-from-proto=</b><i>PROTO</i><b></b></p>
<p><b>--db-sb-sync-from-addr=</b><i>IP ADDRESS</i><b></b></p>
<p><b>--db-sb-sync-from-port=</b><i>PORT NUMBER</i><b></b></p>
<p><b>--db-sb-sync-from-proto=</b><i>PROTO</i><b></b></p>
<p><b>--db-ic-nb-sync-from-addr=</b><i>IP ADDRESS</i><b></b></p>
<p><b>--db-ic-nb-sync-from-port=</b><i>PORT NUMBER</i><b></b></p>
<p><b>--db-ic-nb-sync-from-proto=</b><i>PROTO</i><b></b></p>
<p><b>--db-ic-sb-sync-from-addr=</b><i>IP ADDRESS</i><b></b></p>
<p><b>--db-ic-sb-sync-from-port=</b><i>PORT NUMBER</i><b></b></p>
<p><b>--db-ic-sb-sync-from-proto=</b><i>PROTO</i><b></b></p>
<p><b></b> <b>--ovn-northd-nb-db=</b><i>PROTO</i><b>:</b><i>IP ADDRESS</i><b>:</b> <b></b><i>PORT</i><b>..</b> <b></b></p>
<p><b></b> <b>--ovn-northd-sb-db=</b><i>PROTO</i><b>:</b><i>IP ADDRESS</i><b>:</b> <b></b><i>PORT</i><b>..</b> <b></b></p>
<p><b></b> <b>--ovn-ic-nb-db=</b><i>PROTO</i><b>:</b><i>IP ADDRESS</i><b>:</b> <b></b><i>PORT</i><b>..</b> <b></b></p>
<p><b></b> <b>--ovn-ic-sb-db=</b><i>PROTO</i><b>:</b><i>IP ADDRESS</i><b>:</b> <b></b><i>PORT</i><b>..</b> <b></b></p> <h2>CLUSTERING OPTIONS</h2>
<p><b>--db-nb-cluster-local-addr=</b><i>IP ADDRESS</i><b></b></p>
<p><b>--db-nb-cluster-local-port=</b><i>PORT NUMBER</i><b></b></p>
<p><b>--db-nb-cluster-local-proto=</b><i>PROTO (tcp/ssl)</i><b></b></p>
<p><b>--db-nb-cluster-remote-addr=</b><i>IP ADDRESS</i><b></b></p>
<p><b>--db-nb-cluster-remote-port=</b><i>PORT NUMBER</i><b></b></p>
<p><b>--db-nb-cluster-remote-proto=</b><i>PROTO (tcp/ssl)</i><b></b></p>
<p><b>--db-nb-election-timer=</b><i>Timeout in milliseconds</i><b></b></p>
<p><b>--db-sb-cluster-local-addr=</b><i>IP ADDRESS</i><b></b></p>
<p><b>--db-sb-cluster-local-port=</b><i>PORT NUMBER</i><b></b></p>
<p><b>--db-sb-cluster-local-proto=</b><i>PROTO (tcp/ssl)</i><b></b></p>
<p><b>--db-sb-cluster-remote-addr=</b><i>IP ADDRESS</i><b></b></p>
<p><b>--db-sb-cluster-remote-port=</b><i>PORT NUMBER</i><b></b></p>
<p><b>--db-sb-cluster-remote-proto=</b><i>PROTO (tcp/ssl)</i><b></b></p>
<p><b>--db-sb-election-timer=</b><i>Timeout in milliseconds</i><b></b></p>
<p><b>--db-ic-nb-cluster-local-addr=</b><i>IP ADDRESS</i><b></b></p>
<p><b>--db-ic-nb-cluster-local-port=</b><i>PORT NUMBER</i><b></b></p>
<p><b>--db-ic-nb-cluster-local-proto=</b><i>PROTO (tcp/ssl)</i><b></b></p>
<p><b>--db-ic-nb-cluster-remote-addr=</b><i>IP ADDRESS</i><b></b></p>
<p><b>--db-ic-nb-cluster-remote-port=</b><i>PORT NUMBER</i><b></b></p>
<p><b>--db-ic-nb-cluster-remote-proto=</b><i>PROTO (tcp/ssl)</i><b></b></p>
<p><b>--db-ic-sb-cluster-local-addr=</b><i>IP ADDRESS</i><b></b></p>
<p><b>--db-ic-sb-cluster-local-port=</b><i>PORT NUMBER</i><b></b></p>
<p><b>--db-ic-sb-cluster-local-proto=</b><i>PROTO (tcp/ssl)</i><b></b></p>
<p><b>--db-ic-sb-cluster-remote-addr=</b><i>IP ADDRESS</i><b></b></p>
<p><b>--db-ic-sb-cluster-remote-port=</b><i>PORT NUMBER</i><b></b></p>
<p><b>--db-ic-sb-cluster-remote-proto=</b><i>PROTO (tcp/ssl)</i><b></b></p>
<p><b>--db-cluster-schema-upgrade=</b><i>yes|no</i><b></b></p> <h2>PROBE INTERVAL OPTIONS</h2>
<p><b>--db-nb-probe-interval-to-active=</b><i>Time in milliseconds</i><b></b></p>
<p><b>--db-sb-probe-interval-to-active=</b><i>Time in milliseconds</i><b></b></p> <h2>EXTRA OPTIONS</h2>
<p>Any options after ’-’ will be passed on to the binary run by <i>command</i> with the exception of start_northd, which can have options specified in ovn-northd-db-params.conf. Any <i>extra_args</i> passed to start_northd will be passed to the ovsdb-servers if <b>--ovn-manage-ovsdb=yes</b></p> <h2>CONFIGURATION FILES</h2>
<p>Following are the optional configuration files. If present, it should be located in the etc dir</p> <h3>ovnnb-active.conf</h3>
<p>If present, this file should hold the url to connect to the active Northbound DB server</p>
<p><b>tcp:x.x.x.x:6641</b></p> <h3>ovnsb-active.conf</h3>
<p>If present, this file should hold the url to connect to the active Southbound DB server</p>
<p><b>tcp:x.x.x.x:6642</b></p> <h3>ovn-northd-db-params.conf</h3>
<p>If present, start_northd will not start the DB server even if <b>--ovn-manage-ovsdb=yes</b>. This file should hold the database url parameters to be passed to ovn-northd.</p>
<p><b>--ovnnb-db=tcp:x.x.x.x:6641 --ovnsb-db=tcp:x.x.x.x:6642</b></p> <h3>ic-nb-active.conf</h3>
<p>If present, this file should hold the url to connect to the active Interconnection Northbound DB server</p>
<p><b>tcp:x.x.x.x:6645</b></p> <h3>ic-sb-active.conf</h3>
<p>If present, this file should hold the url to connect to the active Interconnection Southbound DB server</p>
<p><b>tcp:x.x.x.x:6646</b></p> <h3>ovn-ic-db-params.conf</h3>
<p>If present, this file should hold the database url parameters to be passed to ovn-ic.</p>
<p><b>--ic-nb-db=tcp:x.x.x.x:6645 --ic-sb-db=tcp:x.x.x.x:6646</b></p> <h2>RUNNING OVN DB SERVERS WITHOUT DETACHING</h2>
<p><b># ovn-ctl run_nb_ovsdb</b></p>
<p>This command runs the OVN nb ovsdb-server without passing the <b>detach</b> option, making it to block until ovsdb-server exits. This command will be useful for starting the OVN nb ovsdb-server in a container.</p>
<p><b># ovn-ctl run_sb_ovsdb</b></p>
<p>This command runs the OVN sb ovsdb-server without passing the <b>detach</b> option, making it to block until ovsdb-server exits. This command will be useful for starting the OVN sb ovsdb-server in a container.</p>
<p><b># ovn-ctl run_ic_nb_ovsdb</b></p>
<p>This command runs the OVN IC-NB ovsdb-server without passing the <b>detach</b> option, making it to block until ovsdb-server exits. This command will be useful for starting the OVN IC-NB ovsdb-server in a container.</p>
<p><b># ovn-ctl run_ic_sb_ovsdb</b></p>
<p>This command runs the OVN IC-SB ovsdb-server without passing the <b>detach</b> option, making it to block until ovsdb-server exits. This command will be useful for starting the OVN IC-SB ovsdb-server in a container.</p>
<p><b># ovn-ctl run_ovnbr_ovsdb</b></p>
<p>This command runs the OVN bridge db ovsdb-server without passing the <b>detach</b> option, making it to block until ovsdb-server exits. This command will be useful for starting the OVN br db ovsdb-server in a container.</p> <h2>EXAMPLE USAGE</h2> <h3>Run ovn-controller on a host already running OVS</h3>
<p><b># ovn-ctl start_controller</b></p> <h3>Run ovn-northd on a host already running OVS</h3>
<p><b># ovn-ctl start_northd</b></p> <h3>All-in-one OVS+OVN for testing</h3>
<p><b># ovs-ctl start --system-id=&quot;random&quot;</b></p>
<p><b># ovn-ctl start_northd</b></p>
<p><b># ovn-ctl start_controller</b></p> <h3>Promote and demote ovsdb servers</h3>
<p><b># ovn-ctl promote_ovnnb</b></p>
<p><b># ovn-ctl promote_ovnsb</b></p>
<p><b># ovn-ctl --db-nb-sync-from-addr=x.x.x.x --db-nb-sync-from-port=6641 --db-nb-probe-interval-to-active=60000 demote_ovnnb</b></p>
<p><b># ovn-ctl --db-sb-sync-from-addr=x.x.x.x --db-sb-sync-from-port=6642 --db-sb-probe-interval-to-active=60000 demote_ovnsb</b></p> <h3>Creating a clustered db on 3 nodes with IPs x.x.x.x, y.y.y.y and z.z.z.z</h3>
<p><i>Starting OVN ovsdb servers and ovn-northd on the node with IP x.x.x.x</i></p>
<p><b></b> <b># ovn-ctl --db-nb-addr=x.x.x.x --db-nb-create-insecure-remote=yes</b> <b>--db-sb-addr=x.x.x.x --db-sb-create-insecure-remote=yes</b> <b>--db-nb-cluster-local-addr=x.x.x.x</b> <b>--db-sb-cluster-local-addr=x.x.x.x</b> <b>--ovn-northd-nb-db=tcp:x.x.x.x:6641,tcp:y.y.y.y:6641,tcp:z.z.z.z:6641</b> <b>--ovn-northd-sb-db=tcp:x.x.x.x:6642,tcp:y.y.y.y:6642,tcp:z.z.z.z:6642</b> <b>start_northd</b> <b></b></p>

<p><i>Starting OVN ovsdb-servers and ovn-northd on the node with IP y.y.y.y and joining the cluster started at x.x.x.x</i></p>
<p><b></b> <b># ovn-ctl --db-nb-addr=y.y.y.y --db-nb-create-insecure-remote=yes</b> <b>--db-sb-addr=y.y.y.y --db-sb-create-insecure-remote=yes</b> <b>--db-nb-cluster-local-addr=y.y.y.y</b> <b>--db-sb-cluster-local-addr=y.y.y.y</b> <b>--db-nb-cluster-remote-addr=x.x.x.x</b> <b>--db-sb-cluster-remote-addr=x.x.x.x</b> <b>--ovn-northd-nb-db=tcp:x.x.x.x:6641,tcp:y.y.y.y:6641,tcp:z.z.z.z:6641</b> <b>--ovn-northd-sb-db=tcp:x.x.x.x:6642,tcp:y.y.y.y:6642,tcp:z.z.z.z:6642</b> <b>start_northd</b> <b></b></p>

<p><i>Starting OVN ovsdb-servers and ovn-northd on the node with IP z.z.z.z and joining the cluster started at x.x.x.x</i></p>
<p><b></b> <b># ovn-ctl --db-nb-addr=z.z.z.z</b> <b>--db-nb-create-insecure-remote=yes</b> <b>--db-nb-cluster-local-addr=z.z.z.z</b> <b>--db-sb-addr=z.z.z.z</b> <b>--db-sb-create-insecure-remote=yes</b> <b>--db-sb-cluster-local-addr=z.z.z.z</b> <b>--db-nb-cluster-remote-addr=x.x.x.x</b> <b>--db-sb-cluster-remote-addr=x.x.x.x</b> <b>--ovn-northd-nb-db=tcp:x.x.x.x:6641,tcp:y.y.y.y:6641,tcp:z.z.z.z:6641</b> <b>--ovn-northd-sb-db=tcp:x.x.x.x:6642,tcp:y.y.y.y:6642,tcp:z.z.z.z:6642</b> <b>start_northd</b> <b></b></p> <h3>Passing ssl keys when starting OVN dbs will supersede the default ssl values in db</h3>
<p><i>Starting standalone ovn db server passing SSL/TLS certificates</i></p>
<p><b></b> <b># ovn-ctl --ovn-nb-db-ssl-key=/etc/ovn/ovnnb-privkey.pem</b> <b>--ovn-nb-db-ssl-cert=/etc/ovn/ovnnb-cert.pem</b> <b>--ovn-nb-db-ssl-ca-cert=/etc/ovn/cacert.pem</b> <b>--ovn-sb-db-ssl-key=/etc/ovn/ovnsb-privkey.pem</b> <b>--ovn-sb-db-ssl-cert=/etc/ovn/ovnsb-cert.pem</b> <b>--ovn-sb-db-ssl-ca-cert=/etc/ovn/cacert.pem</b> <b>start_northd</b> <b></b></p> <h3>Avoiding automatic clustered OVN database schema upgrade</h3>
<p>If you desire more control over clustered DB schema upgrade, you can opt-out of automatic on-start upgrade attempts with <b>--no-db-cluster-schema-upgrade</b>.</p>

<p><i>Start OVN NB and SB clustered databases on host with IP x.x.x.x without schema upgrade</i></p>
<p><b></b> <b># ovn-ctl start_nb_ovsdb --db-nb-cluster-local-addr=x.x.x.x --no-db-cluster-schema-upgrade</b> <b># ovn-ctl start_sb_ovsdb --db-sb-cluster-local-addr=x.x.x.x --no-db-cluster-schema-upgrade</b> <b></b></p>

<p><i>Trigger clustered DB schema upgrade manually</i></p>
<p><b></b> <b># ovsdb-client convert unix:/var/run/ovn/ovnnb_db.sock /usr/local/share/ovn/ovn-nb.ovsschema</b> <b># ovsdb-client convert unix:/var/run/ovn/ovnsb_db.sock /usr/local/share/ovn/ovn-sb.ovsschema</b> <b></b></p> <h3>Run OVN bridge controller services on a host already running OVS</h3>
<p><b># ovn-ctl start_ovnbr_ovsdb</b></p>
<p><b># ovn-ctl start_br_controller</b></p>

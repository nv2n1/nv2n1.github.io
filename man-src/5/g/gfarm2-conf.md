---
title: "gfarm2.conf(5)"
name: "gfarm2-conf"
section: "5"
letter: "g"
url: "/docs/linux/man/5-gfarm2-conf/"
description: "gfarm2.conf – Gfarm configuration file"
---

<p>gfarm2.conf – Gfarm configuration file</p> <h2>DESCRIPTION</h2>
<p>gfarm2.conf is a text file that contains a Gfarm configuration. Gfarm server processes gfmd and gfsd refer to %%SYSCONFDIR%%/gfmd.conf and %%SYSCONFDIR%%/gfarm2.conf, respectively, by default. Since this configuration file is only read at startup, it is necessary to restart servers when the contents of the configuration file are updated.</p>
<p>Application programs, such as gfls and gfhost, refer to both %%SYSCONFDIR%%/gfarm2.conf, and a file specified by an environment variable, GFARM_CONFIG_FILE. If both configuration files exist, the file specified by the environment variable, GFARM_CONFIG_FILE, is read first. Both files have the same grammar. If the environment variable GFARM_CONFIG_FILE doesn't exist, ~/.gfarm2rc in a user's home directory is used instead.</p>
<p>Each line of gfarm2.conf consists of one statement. When the line ends with the character ``\'', the line continues for the next line. A word beginning with ``#'' causes that word and all remaining characters on that line to be ignored.</p> <h2>HOST_SPECIFICATION</h2>
<p><i>Host_specification</i> has the following forms.</p>
<p><i>III.JJJ.KKK.LLL</i></p>
<p>Specifies an IP address with four octets from 0 to 255, separated by &quot;.&quot;.</p>
<p><i>III.JJJ.KKK.LLL</i>/<i>MM</i></p>
<p>Specifies a network address with an IP address and a netmask from 0 to 31 separated by &quot;/&quot;.</p>
<p><i>domain.name</i></p>
<p>Specifies a host name.</p>
<p><i>.domain.name</i></p>
<p>Specifies all hosts which belong to the domain.name.</p>
<p><i>*</i></p>
<p>Specifies all hosts.</p> <h2>STATEMENT</h2>
<p>The following statements are supported.</p>
<p>include <i>pathname</i></p>
<p>The file specified by the pathname parameter will be read as a configuration file.</p><p>For example,</p>
 <pre>	include /etc/gfarm2.common.conf</pre> <p>include_nesting_limit <i>number</i></p>
<p>This directive specifies the upper limit of nesting level of the include statement. The default limit is 20 level.</p><p>For example,</p>
 <pre>	include_nesting_limit 30</pre> <p>spool <i>directory</i></p>
<p>The spool statement specifies a spool directory for a Gfarm filesystem on this filesystem node. This statement can be specified multiple times to specify multiple spool directories up to five.</p><p>For example,</p>
 <pre>	spool /var/spool/gfarm</pre> <p>spool_server_listen_address <i>IP-address</i></p>
<p>The spool_server_listen_address statement specifies the IP address at which the gfsd accepts TCP and UDP requests. The default address is all IP addresses of the host. This option is useful when one wants to invoke multiple gfsd to provide multiple spool directories on the host.</p><p>For example,</p>
 <pre>	spool_server_listen_address 192.168.121.1</pre> <p>spool_server_listen_backlog <i>number</i></p>
<p>This statement specifies the second parameter of the <b><a href="/docs/linux/man/2-listen/">listen</a></b>(2) system call that gfsd invokes. The default value is SOMAXCONN (typically 128, but depends on the OS) on OSes which define this symbol in &lt;sys/socket.h&gt;, or 5 if it's undefined.</p><p>On an environment which has many gfarm clients, it's recommened to increase this value after increasing system limit.</p>
<p>This parameter is only available in gfarm2.conf, and ignored in gfmd.conf.</p>
<p>For example,</p>
 <pre>	spool_server_listen_backlog 128</pre> <p>spool_server_cred_type <i>cred_type</i></p>
<p>This statement specifies the type of credential used by gfsd for GSI authentication. This is ignored when you are using sharedsecret authentication.</p><p>If this statement isn't used on the server side, the server uses a host certificate, if the server is invoked with root privileges. Or, if the server is invoked as a non-privileged user, the server uses the user's certificate.</p>
<p>If this statement isn't used on the client side, the client assumes that the server that the client is going to connect is using a host certificate of the server host. Thus, if the server is not invoked with root privileges, but invoked with user privileges where the user is the same as the user who invoked the client, the client side needs to specify the following one line.</p>
<p>Example:</p>
 <pre>	spool_server_cred_type self</pre> <p>The possible types of <i>cred_type</i> are ``self'', ``host'', ``user'' and ``mechanism-specific''. And those are used with the spool_server_cred_service and spool_server_cred_name statements as follows:</p>
<p>self</p>
<p>This keyword specifies that the certificate that the user currently has is used. You must not use either the spool_server_cred_service or spool_server_cred_name statement, if you are using this type.</p>
<p>host</p>
<p>This keyword specifies that a host certificate or a service certificate is used. To choose a service certificate, the name of the service may be specified by the spool_server_cred_service statement. If ``host'' is specified as the service name, a host certificate in the file ``/etc/grid-security/hostcert.pem'' will be used. If any server name other than ``host'' is specified, a service certificate in the file ``/etc/grid-security/SERVICE/SERVICEcert.pem'' will be used. If the service name is omitted, ``host'' will be used as the service name by default. Only the Common Name field of a certificate will be used to check the server's identity for both a host certificate and a service certificate. And the Common Name field must be in the ``CN=SERVERNAME/HOSTNAME'' format. Also, the hostname must match the canonical name configured by the <b>gfhost</b> command exactly. Alias hostnames are not allowed.</p><p>This feature corresponds to the GSS_C_NT_HOSTBASED_SERVICE feature in GSSAPI (RFC2743/RFC2744).</p>
<p>Example:</p>
 <pre>	spool_server_cred_type host
	spool_server_cred_service host</pre> <p>user</p>
<p>This keyword specifies that a user certificate is used. The account name of the user may be specified by the spool_server_cred_name statement. If the account name is omitted, the user who invoked the command will be used by default. You must not specify a service name using the spool_server_cred_service statement, if you are using a user certificate.</p><p>To map from the account name to a Distinguished Name of a certificate, file ``/etc/grid-security/grid-mapfile'' is used. Thus, if there isn't such a file, or if the user isn't specified in this file, this feature cannot be used.</p>
<p>This feature corresponds to the GSS_C_NT_USER_NAME feature in GSSAPI (RFC2743/RFC2744).</p>
<p>Example:</p>
 <pre>	spool_server_cred_type user
	spool_server_cred_name guest</pre> <p>mechanism-specific</p>
<p>This keyword specifies that spool_server_cred_name is treated as a raw X.509 Distinguished Name serving as a server's certificate. You must not specify a service name using a spool_server_cred_service statement, if you are using this type.</p><p>This feature corresponds to a case where GSS_C_NO_OID is specified as a Name Type in GSSAPI (RFC2743/RFC2744).</p>
<p>Example:</p>
 <pre>	spool_server_cred_type mechanism-specific
	spool_server_cred_name &quot;/O=Grid/O=Globus/OU=example.com/CN=John Smith&quot;</pre> <p>spool_server_cred_service <i>cred_service</i></p>
<p>This statement specifies the service name of a service certificate used by gfsd for GSI authentication, when ``host'' is specified in spool_server_cred_type statement. This is ignored when you are using sharedsecret authentication. Please read the description of the spool_server_cred_type statement for details.</p>
<p>spool_server_cred_name <i>cred_name</i></p>
<p>This statement specifies the setting of a certificate used by gfsd for GSI authentication. What this setting means depends on the type specified in the spool_server_cred_type statement. This is ignored when you are using sharedsecret authentication. Please read the description of the spool_server_cred_type statement for details.</p>
<p>spool_server_back_channel_rcvbuf_limit <i>size_limit</i></p>
<p>This directive specifies the upper limit of SO_RCVBUF for the back channel socket of gfsd. By decreasing this value, the number of outstanding requests from gfmd to gfsd can be limited, and the problem of gfsd back channel disconnection will be mitigated. If disable keyword is specified as the parameter, no limit is applied. The default limit is 4096 bytes.</p><p>This parameter is only available in gfarm2.conf which is referred by gfsd, and ignored clients, and ignored in gfmd.conf.</p>
<p>For example,</p>
 <pre>	spool_server_back_channel_rcvbuf_limit 16384</pre> <p>spool_server_read_only_retry_interval <i>seconds</i></p>
<p>If there are files still opened and modified when Gfarm is changed to a read-only file system, these files cannot be closed until Gfarm is changed to a read-write file system. This directive specifies the interval in second for gfsd to check the gfmd status change.</p><p>The default time is 60 seconds, i.e. one minute.</p>
<p>This parameter is only available in gfarm2.conf which is referred by gfsd, and ignored by clients, and ignored in gfmd.conf.</p>
<p>For example,</p>
 <pre>	spool_server_read_only_retry_interval 600</pre> <p>spool_check_level <i>level</i></p>
<p>This statement enables the consistency check of files stored in the spool directory at start-up of gfsd. The <i>level</i> name corresponds how many -c command-line options are specified to gfsd, i.e. the level &quot;display&quot; means the -c option, &quot;delete&quot; means the -cc option, and &quot;lost_found&quot; means the -ccc option, which is the default. For detail about the -c option, refer to the manual page of gfsd(8). The level &quot;disable&quot; disables the consistency check.</p><p>For example,</p>
 <pre>	spool_check_level disable</pre> <p>spool_check_parallel <i>num-of-parallel</i></p>
<p>This directive specifies number of processes of gfsd spool_check.</p><p>By default, the number of processes is automatically determined by the spool_check_parallel_per_capacity directive.</p>
<p>This directive is only available for gfsd in gfarm2.conf.</p>
<p>For example,</p>
 <pre>	spool_check_parallel 16</pre> <p>spool_check_parallel_max <i>num-of-parallel</i></p>
<p>This directive specifies upper limit of number of processes of gfsd spool_check. This is only effective when the number is automatically determined. If the number is specified by the spool_check_parallel directive, spool_check_parallel_max is ignored.</p><p>The default value is 64.</p>
<p>This directive is only available for gfsd in gfarm2.conf.</p>
<p>For example,</p>
 <pre>	spool_check_parallel_max 128</pre> <p>spool_check_parallel_per_capacity <i>bytes</i></p>
<p>If the number of process of gfsd spool_check is not specified by the spool_check_parallel directive, the number will be total disk capacity of the gfsd spool partition divided by this setting. The bytes value may have a suffix like ``k'' (kibibyte), ``M'' (mebibyte), ``G'' (gibibyte) and ``T'' (tebibyte).</p><p>The default value is 64 tebibytes.</p>
<p>This directive is only available for gfsd in gfarm2.conf.</p>
<p>For example,</p>
 <pre>	spool_check_parallel_per_capacity 10T</pre> <p>spool_check_parallel_step <i>number</i></p>
<p>This directive specifies number of processing unit of each spool_check process. This parameter doesn't have to be configured usually, but if network latency between gfmd is high, increasing this value may make spool_check performance better.</p><p>The default value is 1.</p>
<p>This directive is only available for gfsd in gfarm2.conf.</p>
<p>For example,</p>
 <pre>	spool_check_parallel_step 16</pre> <p>spool_base_load <i>load-average</i></p>
<p>This statement specifies the CPU load adding to the real CPU load. This option is only available for a gfsd node (or a file system node). The default base load is 0.0. This option can be used to pretend to be busy or idle to change the scheduling priority.</p><p>For example,</p>
 <pre>	spool_base_load 1.0</pre> <p>spool_digest_error_check <i>validity</i></p>
<p>When digest calculation is enabled by the digest directive, the digest is calculated when reading a whole replica. If the digest is incorrect, i.e. the replica is damaged, the damaged replica is moved to lost+found directory to automatically fix this problem. This statement is used to disable this feature. When it is disabled, the damaged raplica remains in the spool directory.</p><p>This option is only available for a gfsd node (or a file system node). The default is enable.</p>
<p>For example,</p>
 <pre>	spool_digest_error_check disable</pre> <p>metadb_server_host <i>hostname</i></p>
<p>The metadb_server_host statement specifies the host name on which gfmd is running.</p><p>This statement cannot be omitted.</p>
<p>For example,</p>
 <pre>	metadb_server_host ldap.example.com</pre> <p>metadb_server_port <i>port</i></p>
<p>The metadb_server_port statement specifies the tcp port number the gfmd is listening on. The default port number is 601.</p><p>For example,</p>
 <pre>	metadb_server_port 601</pre> <p>metadb_server_cred_type <i>cred_type</i></p>
<p>This statement specifies the type of credential used by gfmd for GSI authentication. This is ignored when you are using sharedsecret authentication. Please read the description of the spool_server_cred_type statement on the configuration of this statement.</p>
<p>metadb_server_cred_service <i>cred_service</i></p>
<p>This statement specifies the service name of a service certificate used by gfmd for GSI authentication, when ``host'' is specified in metadb_server_cred_type statement. This is ignored when you are using sharedsecret authentication. Please read the description of the spool_server_cred_type statement on the configuration of this statement.</p>
<p>metadb_server_cred_name <i>cred_name</i></p>
<p>This statement specifies the setting of a certificate used by gfmd for GSI authentication. What this setting means depends on the type specified in the metadb_server_cred_type statement. This is ignored when you are using sharedsecret authentication. Please read the description of the spool_server_cred_type statement on the configuration of this statement.</p>
<p>metadb_server_listen_backlog <i>number</i></p>
<p>This statement specifies the second parameter of the <b><a href="/docs/linux/man/2-listen/">listen</a></b>(2) system call that gfmd invokes. The default value is SOMAXCONN (typically 128, but depends on the OS) on OSes which define this symbol in &lt;sys/socket.h&gt;, or 5 if it's undefined.</p><p>This parameter is only available in gfmd.conf, and ignored in gfarm2.conf.</p>
<p>For example,</p>
 <pre>	metadb_server_listen_backlog 128</pre> <p>metadb_server_max_descriptors <i>number</i></p>
<p>This directive specifies the number of file descriptor limit for the gfmd metadata server process. If not specified, the default limit is min(OS's hard limit, 131072). You may have to increase this value on a larger configuration, or decrease on a smaller configuration. See Gfarm FAQ to see how to calculate this value.</p><p>This parameter is only available in gfmd.conf, and ignored in gfarm2.conf.</p>
<p>For example,</p>
 <pre>	metadb_server_max_descriptors 262144</pre> <p>metadb_server_stack_size <i>bytes</i></p>
<p>This directive specifies the size of each thread in the gfmd metadata server process. If not specified, the default size of the OS is used. This parameter is used to cut down the size of virtual memory space used by gfmd.</p><p>For example, the default stack size on CentOS 5/i386 is 10 MiB, thus, you can decrease the size of the virtual memory space of gfmd to 1/40, by specifying 256 KiB as this parameter.</p>
<p>This parameter is only available in gfmd.conf, and ignored in gfarm2.conf.</p>
<p>For example,</p>
 <pre>	metadb_server_stack_size 262144</pre> <p>metadb_server_thread_pool_size <i>size</i></p>
<p>This directive specifies the maximum number of threads in a thread pool in the gfmd. It is effective to specify around the number of CPU cores of the metadata server node. Default is 16.</p><p>This parameter is only available in gfmd.conf, and ignored in gfarm2.conf.</p>
<p>For example,</p>
 <pre>	metadb_server_thread_pool_size 16</pre> <p>metadb_server_job_queue_length <i>length</i></p>
<p>This directive specifies the length of job queue in the gfmd.</p><p>It is effective to specify a value which is greater than the maximum number of clients that access the Gfarm file system at the same time.</p>
<p>Because this value has to be greater than metadb_server_remover_queue_length + (simultaneous_replication_receivers + 1) * (number of filesystem nodes) , you have to configure this setting, if number of filesystem nodes exceeds 754.</p>
<p>Default is 16000.</p>
<p>This parameter is only available in gfmd.conf, and ignored in gfarm2.conf.</p>
<p>For example,</p>
 <pre>	metadb_server_job_queue_length 21664</pre> <p>metadb_server_remover_queue_length <i>length</i></p>
<p>This directive specifies the length of job queue which gfmd uses for sending replica removal requests to gfsd. This value should be less than metadb_server_job_queue_length. Default is 160.</p><p>This parameter is only available in gfmd.conf, and ignored in gfarm2.conf.</p>
<p>For example,</p>
 <pre>	metadb_server_remover_queue_length 40</pre> <p>metadb_server_remove_scan_log_interval <i>seconds</i></p>
<p>This directive specifies the log output interval in seconds about gfmd removal queue processing. Default is 3600 seconds.</p><p>This parameter is only available in gfmd.conf, and ignored in gfarm2.conf.</p>
<p>For example,</p>
 <pre>	metadb_server_remove_scan_log_interval 86400</pre> <p>metadb_server_remove_scan_interval_factor <i>number</i></p>
<p>This directive specifies the parameter about how much CPU time can be used for gfmd removal queue processing. The processing can use 1 / (metadb_server_remove_scan_interval_factor + 1) of the CPU time at most. Default is 5.</p><p>This parameter is only available in gfmd.conf, and ignored in gfarm2.conf.</p>
<p>For example,</p>
 <pre>	metadb_server_remove_scan_interval_factor 2</pre> <p>metadb_server_heartbeat_interval <i>seconds</i></p>
<p>This directive specifies the interval of heartbeat in seconds for gfmd to check availability of each gfsd. Default is 180 seconds.</p><p>Until gfarm-2.3.0, this parameter was only available in gfmd.conf, and ignored in gfarm2.conf. But since gfarm-2.4.0, gfsd also uses this parameter to detect whether gfmd is down or not, this parameter has to be specified in both gfarm2.conf and gfmd.conf.</p>
<p>For example,</p>
 <pre>	metadb_server_heartbeat_interval 180</pre> <p>failover_notify_delay <i>seconds</i></p>
<p>This directive specifies the delay (in seconds) that new master gfmd notifies its start to gfsd processes on each filesystem node. The default of this delay is 5 seconds in gfarm-2.7.17, and 0 second in the newer version.</p><p>This parameter is only available in gfmd.conf, and ignored in gfarm2.conf.</p>
<p>For example,</p>
 <pre>	failover_notify_delay 5</pre> <p>metadb_server_dbq_size <i>size</i></p>
<p>This directive specifies the queue length of metadata updates for a backend database in gfmd. Longer queue length may avoid slow down due to waiting backend database updates in case of frequent metadata operations. Default is 65536.</p><p>This parameter is only available in gfmd.conf, and ignored in gfarm2.conf.</p>
<p>For example,</p>
 <pre>	metadb_server_dbq_size 65536</pre> <p>metadb_server_back_channel_sndbuf_limit <i>size_limit</i></p>
<p>This directive specifies the upper limit of SO_SNDBUF for the socket that the metadata server connects to the gfsd back channel. By decreasing this value, the number of outstanding requests from gfmd to gfsd can be limited, and the problem of gfsd back channel disconnection will be mitigated. If disable keyword is specified as the parameter, no limit is applied. The default limit is 4096 bytes.</p><p>This parameter is only available in gfmd.conf, and ignored in gfarm2.conf.</p>
<p>For example,</p>
 <pre>	metadb_server_back_channel_sndbuf_limit 16384</pre> <p>metadb_server_nfs_root_squash_support <i>validity</i></p>
<p>When gfmd tries to read .gfarm_shared_key file in a home directory, gfmd will use the privilege of the owner of the home directory, if this configuration setting is &quot;enable&quot;. If &quot;disable&quot; is specified, it will use the root privilege to do so.</p><p>If any gfarm users is using sharedsecret authentication, and the user's home directory is shared by NFS which is not using the no_root_squash export option, this setting has to be &quot;enable&quot;. The default is &quot;enable&quot;, but you can slightly decrease the CPU load of gfmd by setting this parameter to &quot;disable&quot; if situation allows.</p>
<p>This parameter is only available in gfmd.conf.</p>
<p>Example:</p>
 <pre>	metadb_server_nfs_root_squash_support disable</pre> <p>ldap_server_host <i>hostname</i></p>
<p>The ldap_server_host statement specifies the host name on which an LDAP server is running. This statement is required when the LDAP server is used for a backend database of gfmd. This statement is used in gfmd.conf not gfarm2.conf.</p><p>For example,</p>
 <pre>	ldap_server_host ldap.example.com</pre> <p>ldap_server_port <i>port</i></p>
<p>The ldap_server_port statement specifies the tcp port number of the LDAP server.</p><p>This statement cannot be omitted if ldap_server_host is specified.</p>
<p>For example,</p>
 <pre>	ldap_server_port 602</pre> <p>ldap_base_dn <i>LDAP_base_distinguished_name</i></p>
<p>The ldap_base_dn statement specifies the base-distinguished name of the LDAP database.</p><p>This statement cannot be omitted if ldap_server_host is specified.</p>
<p>For example,</p>
 <pre>	ldap_base_dn &quot;dc=example, dc=com&quot;</pre> <p>ldap_bind_dn <i>LDAP_bind_distinguished_name</i></p>
<p>The ldap_bind_dn statement specifies the distinguished name for the bind operation which is used for authentication to the LDAP database.</p><p>For example,</p>
 <pre>	ldap_bind_dn &quot;cn=gfarmuser, dc=example, dc=com&quot;</pre> <p>ldap_bind_password <i>password</i></p>
<p>The ldap_bind_password statement specifies the password for the bind operation which is used for authentication to the LDAP database.</p><p>For example,</p>
 <pre>	ldap_bind_password &quot;secret-ldap-password&quot;</pre> <p>postgresql_server_host <i>hostname</i></p>
<p>The postgresql_server_host statement specifies the host name on which a PostgreSQL server is running. This statement is required when the PostgreSQL server is used for a backend database of gfmd. This statement is used in gfmd.conf not gfarm2.conf.</p><p>For example,</p>
 <pre>	postgresql_server_host postgresql.example.com</pre> <p>postgresql_server_port <i>port</i></p>
<p>The postgresql_server_port statement specifies the tcp port number of the PostgreSQL server.</p><p>This statement cannot be omitted if postgresql_server_host is specified.</p>
<p>For example,</p>
 <pre>	postgresql_server_port 602</pre> <p>postgresql_dbname <i>dbname</i></p>
<p>The postgresql_dbname statement specifies the database name of the PostgreSQL database.</p><p>This statement cannot be omitted if postgresql_server_host is specified.</p>
<p>For example,</p>
 <pre>	postgresql_dbname gfarm</pre> <p>postgresql_user <i>user</i></p>
<p>The postgresql_user statement specifies the username used to connect the PostgreSQL database.</p><p>For example,</p>
 <pre>	postgresql_user gfarm</pre> <p>postgresql_password <i>password</i></p>
<p>The postgresql_password statement specifies the password used to connect the PostgreSQL database.</p><p>For example,</p>
 <pre>	postgresql_password gfarm</pre> <p>postgresql_conninfo <i>connection_info</i></p>
<p>The postgresql_conninfo statement specifies the connection option used to connect the PostgreSQL database.</p><p>For example,</p>
 <pre>	postgresql_conninfo &quot;sslmode=require connect_timeout=30&quot;</pre> <p>auth <i>validity</i> <i>method</i> <i>Host_specification</i></p>
<p>This statement specifies the authentication method when communicating with the host(s) specified by the third argument.</p><p>The first argument should be either the enable or disable keyword. The second argument, <i>auth method</i>, should be the gsi, gsi_auth, or sharedsecret keyword. The third argument specifies the host(s) by using <i>Host specification</i>.</p>
<p>The auth statement may be specified any number of times. For each authentication method, it becomes a candidate when the first entry whose host_specification matches the target host has the enable keyword. When there is no corresponding entry, or when the first corresponding entry has the disable keyword, the authentication method does not become a candidate.</p>
<p>This process takes place on both client and server sides. Candidates for authentication method on both sides will be tried.</p>
<p>The order of statements with different authentication methods is not relevant. When there are several candidates for the authentication method for the host, the order of the authentication trial is sharedsecret, gsi_auth, and then gsi.</p>
<p>The GSI methods are available if and only if the --with-globus option is specified at configuration. When the methods are not available, an auth statement with gsi or gsi_auth will be ignored.</p>
<p>This statement cannot be omitted.</p>
<p>For example,</p>
 <pre>	auth disable sharedsecret 192.168.0.100
	auth disable sharedsecret 192.168.0.101
	auth enable sharedsecret 192.168.0.0/24
	auth enable gsi_auth 10.0.0.0/8
	auth enable gsi *</pre> <p>In this example, all hosts which belong to the network address 192.168.0.0/24, except for two hosts, 192.168.0.100 and 192.168.0.101, will be tested for authenticated by both sharedsecret and gsi; all hosts which belong to the network address 10.0.0.0/8 will be tested for authentication by both gsi_auth and gsi; and all other hosts will be authenticated by gsi. Note that two hosts, 192.168.0.100 and 192.168.0.101, will be tested for authentication by gsi only.</p> <p>shared_key_file <i>pathname</i></p>
<p>The shared_key_file statement specifies a pathname of the shared secret key file in sharedsecret authentication.</p>
<p>digest <i>digest_type</i></p>
<p>The digest statement enables the checksum calculation, and specifies the digest type of the checksum. The digest_type parameter is a lower-case name which is supported by the OpenSSL library on the filesystem nodes. For example, &quot;md5&quot;, &quot;sha256&quot;. Or, if client_digest_check is enabled, the digest_type has to be supported on clients as well.</p><p>Specifying &quot;disable&quot; as digest_type disables the checksum calculation.</p>
<p>This directive is only available in gfmd.conf, and ignored in gfarm2.conf.</p>
<p>NOTE: Even if checksum calculation is enabled by this directive, the digest checksum is not calculated when a client accesses a file replica which is managed by a local gfsd. This is because only gfsd calculates the checksum by default, but the client directly reads/writes the file replica in the local access case. To calculate the checksum of local files, You have to either disable the direct access feature by the direct_local_access statement, or enable the client-side checksum calculation feature by the client_digest_check statement.</p>
<p>For example,</p>
 <pre>	digest md5</pre> <p>directory_quota_count_per_user_limit <i>number</i></p>
<p>The directory_quota_count_per_user_limit statement limits maximum number of dirset per user.</p><p>The default limit is 100.</p>
<p>This directive is only available in gfmd.conf, and ignored in gfarm2.conf.</p>
<p>For example,</p>
 <pre>	directory_quota_count_per_user_limit 1000</pre> <p>directory_quota_check_start_delay <i>seconds</i></p>
<p>The directory_quota_check_start_delay statement specifies the delay until starting re-calculation of directory quota, when such re-calculation becomes necessary. This parameter is to reduce number of multiple re-calculation to once during the delay period.</p><p>The default value is 60 seconds.</p>
<p>This directive is only available in gfmd.conf, and ignored in gfarm2.conf.</p>
<p>For example,</p>
 <pre>	directory_quota_check_start_delay 120</pre> <p>directory_quota_check_retry_interval <i>seconds</i></p>
<p>The directory_quota_check_retry_interval statement specifies interval until restarting directory quota re-calculation which was interrupted by a metadata update.</p><p>Because metadata updates usually occur continuously, restarting without interval will make re-calculation interrupted immediately, thus the re-calculation will be wasted. In addition, the wasted re-calculation makes replia_check processing too slow. This parameter mitigates the problem by leaving an interval before restart.</p>
<p>The default value is 60 seconds.</p>
<p>This directive is only available in gfmd.conf, and ignored in gfarm2.conf.</p>
<p>For example,</p>
 <pre>	directory_quota_check_retry_interval 120</pre> <p>quota_check_retry_interval <i>seconds</i></p>
<p>The quota_check_retry_interval statement specifies interval until restarting quota re-calculation which was interrupted by a metadata update.</p><p>Because metadata updates usually occur continuously, restarting without interval will make re-calculation interrupted immediately, thus the re-calculation will be wasted. In addition, the wasted re-calculation makes replia_check processing too slow. This parameter mitigates the problem by leaving an interval before restart.</p>
<p>The default value is 60 seconds.</p>
<p>This directive is only available in gfmd.conf, and ignored in gfarm2.conf.</p>
<p>For example,</p>
 <pre>	quota_check_retry_interval 120</pre> <p>max_directory_depth <i>number</i></p>
<p>The max_directory_depth statement specifies the maximum depth of directories. Note that this setting is not always strict, and some processing allows deeper than this setting.</p><p>The default value is 100.</p>
<p>This directive is only available in gfmd.conf, and ignored in gfarm2.conf.</p>
<p>For example,</p>
 <pre>	max_directory_depth 500</pre> <p>sockopt <i>option</i><i>[=</i><i>value</i><i>] [</i><i>LISTENER</i><i> | </i><i></i><i>Host_specification</i><i>]</i></p>
<p>The sockopt parameter specifies the socket option <i>option</i> via the <a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2) system call.</p><p>When LISTENER (all capital letters) is specified by the second argument, the socket option is applied to any socket on the server side (accepting side).</p>
<p>When the host_specification is specified by the second argument, the socket option is applied to sockets that connect to the specified host(s). If the second argument is &quot;*&quot;, the socket option is applied to any hosts on the client side (connecting side).</p>
<p>If the second argument is omitted, the socket option is applied to every socket.</p>
<p>The following socket options can be specified.</p>
<p>debug. The <b>SO_DEBUG</b> socket option is specified. A <i>value</i> is not necessary.</p>
<p>keepalive. The <b>SO_KEEPALIVE</b> socket option is specified. A <i>value</i> is not necessary.</p>
<p>sndbuf. The <b>SO_SNDBUF</b> socket option is specified with a <i>value</i>.</p>
<p>rcvbuf. The <b>SO_RCVBUF</b> socket option is specified with a <i>value</i>.</p>
<p>tcp_nodelay. The <b>TCP_NODELAY</b> socket option is specified. A <i>value</i> is not necessary.</p>
<p>For example,</p>
 <pre>	sockopt tcp_nodelay 192.168.0.0/24
	sockopt sndbuf=1048576 10.0.0.0/8
	sockopt sndbuf=1048576 LISTENER
	sockopt rcvbuf=1048576 10.0.0.0/8
	sockopt rcvbuf=1048576 LISTENER</pre> <p>known_network <i>Host_specification</i></p>
<p>The known_network statement specifies a network address for file system nodes. It is used to group file system nodes at file systen node scheduling. File system nodes that are not specified in this directive are assumed to be in an IPv4 class C network.</p><p>Multiple networks can be specified as follows.</p>
 <pre>	known_network 192.168.0.0/25
	known_network 192.168.0.128/25</pre> <p>network_receive_timeout <i>seconds</i></p>
<p>The network_receive_timeout directive specifies the time, in seconds, to wait for data reception via network. The default value is 60 seconds. This directive is effective in both gfarm2.conf and gfmd.conf.</p><p>When a Gfarm application program receives no data from a gfsd filesystem server during the timeout period, it aborts the communication with the server, and then it tries to communicate with another server to continue the operation.</p>
<p>When a gfmd metadata server receives no data from a gfsd filesystem server during the timeout period, it aborts the communication with the gfsd server and gfmd considers the gfsd server is down.</p> <p>network_send_timeout <i>seconds</i></p>
<p>The network_send_timeout directive specifies the time, in seconds, to wait until data is ready to send via network. The default value is 0 seconds that means no timeout. This directive is effective in both gfarm2.conf and gfmd.conf.</p><p>When data cannot be sent for more than the send timeout, the network connection is disconnected, and tried to be re-connected.</p> <p>admin_user <i>user</i></p>
<p>This directive specifies an administrator user name, which is specified in gfmd.conf.</p>
<p>admin_user_gsi_dn <i>user_gsi_dn</i></p>
<p>This directive specifies a subject DN of an administrator, which is specified in gfmd.conf.</p>
<p>local_user_map <i>user-map-file</i> [<i>hostname</i>:[<i>port</i>]]</p>
<p>This directive specifies a file name <i>user-map-file</i> for mapping local user names to global user names. This map file is used only for sharedsecret authentication. When this file is not specified, a global user name is assumed to be same as the local user name.</p><p><i>user-map-file</i> is needed when you have to use the sharedsecret authentication method in the case where you have different unix account names on different filesystem nodes. In such a case, the <i>user-map-file</i> on each filesystem node should have an entry from each local user name to a unique global user name.</p>
<p>Example:</p>
 <pre>	local_user_map /etc/gfarm/gfarm-usermap</pre> <p>Each line of the <i>user-map-file</i> consists of two fields separated by spaces; the first field is a global user name, and the second field is a local user name.</p>
<p>Example of the user mapping file:</p>
 <pre>	foobar foo
	quux baz</pre> <p>According to the first line of this mapping file, a global user name, &quot;foobar&quot;, is mapped to a local user name, &quot;foo&quot;, on this node.</p>
<p>When hostname/port of the meta data server is specified, user mapping files different in each server are applied. When the port is omitted, default port (601) is used. local_user_map can be specified two or more times. When the same definitions of local user name exist, the first definition is selected.</p>
<p>Example of multiple user mapping file:</p>
 <pre>	local_user_map /etc/gfarm/gfarm-usermap1-1
	local_user_map /etc/gfarm/gfarm-usermap1-2
	local_user_map /etc/gfarm/gfarm-usermap2-1 server2
	local_user_map /etc/gfarm/gfarm-usermap2-2 server2</pre> <p>In this example, when connecting to server2, it applies in order of gfarm-usermap2-1 and gfarm-usermap2-2. When connecting to excluding server2, it applies in order of gfarm-usermap1-1 and gfarm-usermap1-2.</p> <p>local_group_map <i>group-map-file</i> [<i>hostname</i>:[<i>port</i>]]</p>
<p>This directive specifies a file name <i>group-map-file</i> for mapping global group names to local group names. This map file is used by legacy clients that use local group id such as gfarm2fs and gfarm dsi for Globus GridFTP to display mapped local groups. When this file is not specified, a local group name is assumed to be same as the global group name.</p><p>Example:</p>
 <pre>	local_group_map /etc/gfarm/gfarm-groupmap</pre> <p>Each line of the <i>group-map-file</i> consists of two fields separated by spaces; the first field is a global group name, and the second field is a local group name.</p>
<p>When hostname/port of the meta data server is specified, group mapping files different in each server are applied. The specification method is similar to local_user_map.</p> <p>schedule_cache_timeout <i>seconds</i></p>
<p>This directive specifies the time (in seconds) until the cache used for filesystem node scheduling expires. The cache holds information on each filesystem node, e.g. load average, disk free space, and whether authentication succeeds or not. The default time is 600 seconds, i.e. ten minutes.</p><p>For example,</p>
 <pre>	schedule_cache_timeout 60</pre> <p>schedule_rpc_timeout <i>seconds</i></p>
<p>This directive specifies the timeout value (in seconds) of RPCs for filesystem node scheduling. Increase this value, if some files cannot be accessed due to high load average of filesystem nodes.</p><p>This value is also used for timeout value of the <b>gfhost</b> command when it accesses filesystem nodes concurrently.</p>
<p>The default time is 35 seconds.</p>
<p>For example,</p>
 <pre>	schedule_rpc_timeout 60</pre> <p>schedule_concurrency <i>number</i></p>
<p>This directive specifies the number how many filesystem nodes will be searched concurrently at filesystem scheduling. If this parameter is increased, the scheduling will finish quicker, but the load to filesystem nodes will increase. The default number is 10 nodes.</p><p>For example,</p>
 <pre>	schedule_concurrency 10</pre> <p>schedule_concurrency_per_net <i>number</i></p>
<p>This directive specifies the number how many filesystem nodes will be used in same network at measuring network latency for each network of filesystem nodes. It may be better to increase this parameter, if many filesystem nodes are stopping, or many filesystem nodes are under higher load. If this parameter is increased, it's recommened to increase schedule_concurrency parameter too. The default number is 3.</p><p>For example,</p>
 <pre>	schedule_concurrency_per_net 3</pre> <p>schedule_idle_load_thresh <i>load-average</i></p>
<p>This directive specifies the threshold of CPU load average to be considered idle. The file system nodes whose CPU load average is equal to or below the specified CPU load average are to be scheduled at first. The default load average is 0.1.</p><p>For example,</p>
 <pre>	schedule_idle_load_thresh 0.1</pre> <p>schedule_busy_load_thresh <i>load-average</i></p>
<p>This directive specifies the threshold of CPU load average to be considered busy. The file system nodes whose CPU load average is above the specified CPU load average are to be scheduled lastly. The default load average is 0.5.</p><p>This directive is available for clients and gfmd.</p>
<p>For example,</p>
 <pre>	schedule_busy_load_thresh 0.5</pre> <p>schedule_virtual_load <i>load-average</i></p>
<p>This directive specifies the virtual CPU load average. The virtual CPU load is added when the host is scheduled to avoid scheduling the same host multiple times. The default load average is 0.3.</p><p>For example,</p>
 <pre>	schedule_virtual_load 0.3</pre> <p>schedule_candidates_ratio <i>ratio</i></p>
<p>This parameter specifies the threshold ratio of number of filesystem nodes from number of scheduling nodes, to decide to discontinue to search more filesystem nodes which load averages are less or equal to the schedule_busy_load_thresh parameter. If this parameter is increased, the accuracy of scheduling will be increased, but scheduling process will become slower. The default ratio is 4.0.</p><p>For example,</p>
 <pre>	schedule_candidates_ratio 4.0</pre> <p>schedule_rtt_thresh_diff <i>microseconds</i></p>
<p>This parameter specifies the threshold time of network latency which divides the domains of scheduling priority. If a network latency difference from nearer network is larger than this value, the network's scheduling priority is lowered. There is a similar parameter schedule_rtt_thresh_ratio, and the scheduling priority is lowered if the network latency exceeds one of the parameters. The default is 1000 microseconds. i.e. 1 millisecond.</p><p>For example,</p>
 <pre>	schedule_rtt_thresh_diff 1000</pre> <p>schedule_rtt_thresh_ratio <i>ratio</i></p>
<p>This parameter specifies the threshold ratio of network latency which divides the domains of scheduling priority. If a network latency is larger than this ratio from nearer network, the network's scheduling priority is lowered. There is a similar parameter schedule_rtt_thresh_diff, and the scheduling priority is lowered if the network latency exceeds one of the parameters. The default ratio is 4.0.</p><p>For example,</p>
 <pre>	schedule_rtt_thresh_ratio 4.0</pre> <p>schedule_rtt_thresh <i>ratio</i></p>
<p>This directive is just an alias of the schedule_rtt_thresh_ratio directive since gfarm-2.5.8. Please use that directive instead. This directive remains for compatibility with older versions. The default ratio is 4.0.</p><p>For example,</p>
 <pre>	schedule_rtt_thresh 4.0</pre> <p>write_local_priority <i>validity</i></p>
<p>Gfarm nearly always chooses localhost, when it selects a filesystem node to write a file. By specifyng the disable keyword in this directive, Gfarm handles localhost the same as other filesystem nodes. The default is enable.</p><p>For example,</p>
 <pre>	write_local_priority disable</pre> <p>write_target_domain <i>domain</i></p>
<p>Gfarm tries to choose a filesystem node in the domain specified by this directive, when it selects a node to write a file. If there is no suitable node for writing in this domain, or if this directive is not specified, the filesystem node will be chosen from among all nodes. Note that if you specify this directive more than once, only the first one will be used and the others are ignored.</p><p>For example,</p>
 <pre>	write_target_domain example.org</pre> <p>minimum_free_disk_space <i>bytes</i></p>
<p>This directive specifies free disk space (in bytes) which is required on filesystem nodes. The Gfarm scheduler excludes filesystem nodes which have less free space than this parameter, when it schedules nodes for jobs which may write files. The free space value may have a suffix like ``k'' (kibibyte), ``M'' (mebibyte), ``G'' (gibibyte) and ``T'' (tebibyte). The default size is 512 MiB.</p><p>This directive has to be specified in both gfarm2.conf and gfmd.conf. After restarting the gfmd and the Gfarm client, it is effective.</p>
<p>For example,</p>
 <pre>	minimum_free_disk_space 1G</pre> <p>direct_local_access <i>validity</i></p>
<p>When a Gfarm client accesses a file replica which is stored by the local gfsd, the client bypasses the gfsd and directly accesses the file replica for reading/writing the file contents to reduce the overhead. This directive is used to disable this feature. It is useful to make the local gfsd calculate the checksum of the local file replica. Please see the digest directive for detail.</p><p>The default is enable.</p>
<p>This directive is only available for clients in gfarm2.conf. Both gfsd and gfmd ignore this setting in gfarm2.conf and gfmd.conf.</p>
<p>For example,</p>
 <pre>	direct_local_access disable</pre> <p>replication_at_write_open <i>validity</i></p>
<p>When all file replicas of a file are stored at read-only filesystem nodes, it cannot be updated. When this directive is enabled, it is replicated to a read-write filesystem node before opening in the write mode to make it possible to open in the write mode. The default is enable.</p><p>This directive is only available for clients in gfarm2.conf.</p>
<p>For example,</p>
 <pre>       replication_at_write_open enable</pre> <p>read_only <i>validity</i></p>
<p>This directive makes Gfarm file system read only. The default is disable.</p><p>This directive is only available in gfmd configuration files.</p>
<p>For example,</p>
 <pre>	read_only enable</pre> <p>simultaneous_replication_receivers <i>number</i></p>
<p>This directive specifies maximum number of simultaneous gfmd-initiated replications to same host. The default is 20.</p><p>For example,</p>
 <pre>	simultaneous_replication_receivers 40</pre> <p>replication_busy_host <i>validity</i></p>
<p>This directive specifies whether destination of gfmd-initiated replication includes busy hosts or not. When it is disabled, a file replica is not created to busy hosts. The default is enabled.</p><p>For example,</p>
 <pre>	replication_busy_host disable</pre> <p>gfsd_connection_cache <i>number</i></p>
<p>This directive specifies maximum number of cached gfsd connections. The default is 16.</p><p>For example,</p>
 <pre>	gfsd_connection_cache 32</pre> <p>xmlattr_size_limit <i>bytes</i></p>
<p>This directive specifies maximum size of XML extended attributes. The default is 786432, and numbers greater than 983040 are not allowed.</p><p>This parameter is only available in gfmd.conf, and ignored in gfarm2.conf.</p>
<p>For example,</p>
 <pre>	xmlattr_size_limit 786432</pre> <p>xattr_size_limit <i>bytes</i></p>
<p>This directive specifies maximum size of extended attributes. The default is 65536, and numbers greater than 983040 are not allowed.</p><p>This parameter is only available in gfmd.conf, and ignored in gfarm2.conf.</p>
<p>For example,</p>
 <pre>	xattr_size_limit 65536</pre> <p>attr_cache_limit <i>number</i></p>
<p>This directive specifies maximum number of cached attributes in gfarm library. The default is 40000.</p><p>For example,</p>
 <pre>	attr_cache_limit 100000</pre> <p>attr_cache_timeout <i>milliseconds</i></p>
<p>This directive specifies maximum time until cached attributes expire in milliseconds. The default is 1000, i.e. 1 second.</p><p>For example,</p>
 <pre>	attr_cache_timeout 3600000</pre> <p>page_cache_timeout <i>milliseconds</i></p>
<p>This directive specifies maximum time until cached pages expire in milliseconds only related to linux kernel driver. The default is 1000, i.e. 1 second.</p><p>For example,</p>
 <pre>	page_cache_timeout 3600000</pre> <p>log_file <i>pathname</i></p>
<p>This directive specifies a log file.</p>
<p>log_level <i>priority_level</i></p>
<p>This directive specifies a level of log priority. The log output, which priority is inferior to this level, will not be sent to syslog or standard error. The priority levels are &quot;emerg&quot;, &quot;alert&quot;, &quot;crit&quot;, &quot;err&quot;, &quot;warning&quot;, &quot;notice&quot;, &quot;info&quot; and &quot;debug&quot; in highest first order. The default level is &quot;info&quot;. It's not recommended to specify a level higher or equal to &quot;crit&quot;.</p><p>For example,</p>
 <pre>	log_level debug</pre> <p>log_message_verbose_level <i>level</i></p>
<p>This directive specifies how verbose the log message is. The default value is 0, which outputs the log message id. The level 1 additionally outputs the file name and the line of source code. The level 2 additionally outputs the function name.</p><p>For example,</p>
 <pre>	log_message_verbose_level 1</pre> <p>log_auth_verbose <i>validity</i></p>
<p>When &quot;enable&quot; is specified, verbose messages about authentication are logged.</p><p>Example:</p>
 <pre>	log_auth_verbose enable</pre> <p>file_trace <i>validity</i></p>
<p>When &quot;enable&quot; is specified, an audit log feature for file creation, modification and removal is enabled.</p><p>This directive is available in both gfarm2.conf and gfmd.conf.</p>
<p>Here is an example:</p>
 <pre>	file_trace enable</pre> <p>fatal_action <i>action_name</i></p>
<p>This parameter specifies the behavior at a fatal error. The default action is <i>backtrace_and_abort</i>.</p><p>For example,</p>
 <pre>	fatal_action backtrace_and_abort</pre> <p>The following actions are supported:</p>
<p>backtrace_and_abort</p>
<p>Print a backtrace, and then call <b><a href="/docs/linux/man/3-abort/">abort</a></b>(3) .</p>
<p>backtrace_and_exit</p>
<p>Print a backtrace, and then call <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3) .</p>
<p>abort</p>
<p>Call <b><a href="/docs/linux/man/3-abort/">abort</a></b>(3) .</p>
<p>exit</p>
<p>Call <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3) .</p> <p>debug_command <i>command_line</i></p>
<p>When a Gfarm application program crashes (received SIGSEGV, SIGBUG, etc.), a debug command specified in this directive is executed. For example,</p> <pre>	debug_command env DISPLAY=:0.0 xterm -e gdb %e %p</pre> <p>&quot;%e&quot; and &quot;%p&quot; are expanded to an actual program name and a process ID, respectively. If you'd like to use &quot;%&quot; character itself in the command line, type &quot;%%&quot;.</p>
<p>This directive is available in both gfarm2.conf and gfmd.conf. If this directive is omitted, no debug command is executed.</p> <p>no_file_system_node_timeout <i>seconds</i></p>
<p>If there is no file system node available, Gfarm client library periodically tries to find a file system node. This directive specifies the timeout to try in seconds. The default is 30 seconds.</p><p>For example,</p>
 <pre>	no_file_system_node_timeout 30</pre> <p>gfmd_authentication_timeout <i>seconds</i></p>
<p>After the connection to the metadata server is established, Gfarm client library starts an authentication procedure, but gives up the procedure, if this timeout period is passed without any response from the metadata server. This unit of this directive is second, and the default value is 35.</p><p>For example,</p>
 <pre>	gfmd_authentication_timeout 45</pre> <p>gfmd_reconnection_timeout <i>seconds</i></p>
<p>If the connection to the metadata server is disconnected, Gfarm client library periodically tries to reconnect. This directive specifies the timeout to try in seconds. The default is 30 seconds.</p><p>For example,</p>
 <pre>	gfmd_reconnection_timeout 30</pre> <p>gfsd_connection_timeout <i>seconds</i></p>
<p>This directive specifies the timeout to connect to a gfsd. The default is 30 seconds.</p><p>For example,</p>
 <pre>	gfsd_connection_timeout 30</pre> <p>atime <i>type</i></p>
<p>When &quot;disable&quot; is specified, atime (access time) is not updated. When &quot;relative&quot; is specified, atime is only updated if the previous atime is earlier than the current mtime (modify time) or ctime (change time), or if the previous atime is more than 1 day old. When &quot;strict&quot; is specified, atime is always updated. The default setting is &quot;relative&quot;.</p><p>This parameter is only available in gfmd.conf.</p>
<p>For example,</p>
 <pre>	atime disable</pre> <p>max_open_files <i>num-of-files</i></p>
<p>This directive specifies the maximum number of open files. The default is 1024.</p><p>This parameter is only available in gfmd.conf.</p>
<p>For example,</p>
 <pre>	max_open_files 1024</pre> <p>client_digest_check <i>validity</i></p>
<p>When &quot;enable&quot; is specified, the Gfarm client library (libgfarm) calculates checksum while accessing a whole file sequentially, and verify the result against a value which is set in the metadata of the file. Also, libgfarm sets the calculated checksum to the metadata, if checksum isn't set in the metadata, and the file is opened for writing.</p><p>The default value is disable.</p>
<p>This directive is only available for clients in gfarm2.conf. Both gfsd and gfmd ignore this setting in gfarm2.conf and gfmd.conf.</p>
<p>For example,</p>
 <pre>	client_digest_check enable</pre> <p>client_file_bufsize <i>bytes</i></p>
<p>This directive specifies the file buffer size in bytes used in the Gfarm client library (libgfarm). The default size is 1048576 bytes (= 1MiB). The file buffer size should be less than the default value not for deterioration of remote access performance.</p><p>This directive is only available for clients in gfarm2.conf. Both gfsd and gfmd ignore this setting in gfarm2.conf and gfmd.conf.</p>
<p>For example,</p>
 <pre>	client_file_bufsize 65536</pre> <p>client_parallel_copy <i>num-of-parallel</i></p>
<p>This directive specifies the number of parallel for <b>gfprep</b> and <b>gfpcopy</b> to work in parallel. When this number is not specified, the default number of parallel is 4.</p><p>For example,</p>
 <pre>	client_palallel_copy 10</pre> <p>client_parallel_max <i>num-of-parallel</i></p>
<p>This directive specifies the maximum number of parallel for <b>gfprep</b> and <b>gfpcopy</b> to work in parallel. When this number is not specified, the default maximum number of parallel is 16.</p><p>For example,</p>
 <pre>	client_palallel_max 8</pre> <p>profile <i>validity</i></p>
<p>When &quot;enable&quot; is specified, Gfarm outputs the profile information.</p><p>Example:</p>
 <pre>	profile enable</pre> <p>metadb_server_list <i>gfmd-hostname[:port]</i> <i>...</i></p>
<p>This parameter specifies connection destinations of redundant metadata servers delimited by space. If port is not specified, port will be 601 which is the default value.</p><p>This parameter is only available in gfarm2.conf, and ignored in gfmd.conf.</p>
<p>Example:</p>
 <pre>	metadb_server_list mds1 mds2:701</pre> <p>metadb_replication <i>validity</i></p>
<p>When &quot;enable&quot; is specified, the redundant metadata feature is enabled. The default value is disable.</p><p>This parameter is only available in gfmd.conf.</p>
<p>Example:</p>
 <pre>	metadb_replication enable</pre> <p>synchronous_replication_timeout <i>seconds</i></p>
<p>This parameter specifies timeout for executing synchronous replication in seconds. If the timeout period passed, the connection to the slave gfmd where replicates to will disconnect. The replication process in the master gfmd for the disconnected slave gfmd stops until the slave gfmd connects. The default is 10.</p><p>This parameter is only available in gfmd.conf.</p>
<p>Example:</p>
 <pre>	synchronous_replication_timeout 30</pre> <p>synchronous_journaling <i>validity</i></p>
<p>When &quot;enable&quot; is specified, fdatasync is called after update information is saved to the journal file. The timing of calling fdatasync is after writing the records from transaction-begin to transaction-end in one transaction. The default is &quot;enable&quot;.</p><p>This parameter is only available in gfmd.conf.</p>
<p>Example:</p>
 <pre>	synchronous_journaling disable</pre> <p>metadb_server_force_slave <i>validity</i></p>
<p>When &quot;enable&quot; is specified, even if the gfmd is set to default master, it run as slave gfmd forcedly. The default is &quot;disable&quot;.</p><p>This parameter is only available in gfmd.conf.</p>
<p>Example:</p>
 <pre>	metadb_server_force_slave enable</pre> <p>metadb_server_slave_max_size <i>number</i></p>
<p>This parameter specifies the maximum number of slave gfmds. The default is &quot;32&quot;.</p><p>This parameter is only available in gfmd.conf.</p>
<p>Example:</p>
 <pre>	metadb_server_slave_max_size 40</pre> <p>metadb_server_slave_replication_timeout <i>seconds</i></p>
<p>This parameter specifies timeout in seconds to wait for completion of metadata replication at gfmd shutdown caused by a SIGTERM signal. If the timeout period passed, master gfmd gives up metadata replication to slave gfmd. The default is 120 seconds.</p><p>This parameter is only available in gfmd.conf.</p>
<p>Example:</p>
 <pre>	metadb_server_slave_replication_timeout 180</pre> <p>metadb_journal_dir <i>directory</i></p>
<p>This parameter specifies the directory for the journal file. The value of this parameter is specified at config-gfarm execution . When this parameter is not specified, the gfmd does not start.</p><p>This parameter is only available in gfmd.conf.</p>
<p>Example:</p>
 <pre>	metadb_journal_dir /var/gfarm-metadata/journal</pre> <p>metadb_journal_max_size <i>file_size</i></p>
<p>This parameter specifies the max size of the journal file in bytes. Beware that the larger the size is, the longer it takes time for the gfmd to complete starting. The default is 33554432 (32 MiB).</p><p>This parameter is only available in gfmd.conf.</p>
<p>Example:</p>
 <pre>	metadb_journal_max_size 8388608</pre> <p>metadb_journal_recvq_size <i>size</i></p>
<p>This parameter specifies the maximum number of on-memory records of the journal data that the slave gfmd receives from the master gfmd. If it reaches this value, the slave gfmd gives up and exits, because the gfmd thinks that it's too slow to apply the journal data to the backend database. The default value is 100000.</p><p>This parameter is only available in gfmd.conf.</p>
<p>Example:</p>
 <pre>	metadb_journal_recvq_size 100000</pre> <p>metadb_replica_remover_by_host_sleep_time <i>nanoseconds</i></p>
<p>This statement specifies the sleep time of replica remover, which is invoked by a removal of a filesystem node, in nanoseconds when gfmd is busy. If this value is increased, the processing runs more slowly. The default value is 20000000 nanoseconds (20 milliseconds). The maximum value is 1000000000 nanoseconds (1 second).</p><p>This parameter is only available in gfmd.conf.</p>
<p>Example:</p>
 <pre>	metadb_replica_remover_by_host_sleep_time 20000000</pre> <p>metadb_replica_remover_by_host_inode_step <i>number</i></p>
<p>This statement specifies the number of i-node that replica remover, which is invoked by a removal of a filesystem node, processes in each step. If this value is decreased, the remover runs more slowly. The default value is 1024.</p><p>This parameter is only available in gfmd.conf.</p>
<p>Example:</p>
 <pre>	metadb_replica_remover_by_host_inode_step 1024</pre> <p>replica_check <i>validity</i></p>
<p>A replica check patrols the file system when it is necessary, and creates missing file replicas. The default is enable. This feature can be dynamically enabled or disabled by the <b>gfrepcheck</b> command.</p><p>This parameter is only available in gfmd.conf.</p>
<p>Example:</p>
 <pre>	replica_check disable</pre> <p>replica_check_remove <i>validity</i></p>
<p>This directive is effective when replica_check is enabled. When replica_check_remove is enabled, the replica check removes unnecessary file replicas unless it has two or more link counts. It leaves file replicas for files without replica information such as gfarm.ncopy and gfarm.replicainfo. The default is enable. This feature can be dynamically enabled or disabled by the <b>gfrepcheck remove</b> command.</p><p>This parameter is only available in gfmd.conf.</p>
<p>Example:</p>
 <pre>	replica_check_remove disable</pre> <p>replica_check_remove_grace_used_space_ratio <i>percentage</i></p>
<p>This directive is effective when replica_check_remove is enabled. Unnecessary file replicas are removed only when a percentage of the used capacity is more than the specified percent value. The percentage can be specified by an integer value between 0 and 100. When 100 is specified, unnecessary file replicas are not removed. The default is 0.</p><p>The percentage can be dynamically changed by the gfrepcheck command. The following example changes to 50%.</p>
 <pre>	% gfrepcheck remove_grace_used_space_ratio 50</pre> <p>This parameter is only available in gfmd.conf.</p>
<p>Example:</p>
 <pre>	replica_check_remove_grace_used_space_ratio 70</pre> <p>replica_check_remove_grace_time <i>seconds</i></p>
<p>This directive is effective when replica_check_remove is enabled. Unnecessary file replicas are removed only when it is not accessed for more than the specified seconds. The default is 0.</p><p>The grace time can be dynamically changed by the gfrepcheck command. The following example changes to 1 week (= 604800 seconds).</p>
 <pre>	% gfrepcheck remove_grace_time 604800</pre> <p>This parameter is only available in gfmd.conf.</p>
<p>Example:</p>
 <pre>	replica_check_remove_grace_time 604800</pre> <p>replica_check_reduced_log <i>validity</i></p>
<p>When &quot;enable&quot; is specified, log messages from the replica_check may be reduced. The default value is &quot;enable&quot;. This behavior can be dynamically chagned by the <b>gfrepcheck reduced_log</b> command.</p><p>This parameter is only available in gfmd.conf.</p>
<p>Example:</p>
 <pre>	replica_check_reduced_log disable</pre> <p>replica_check_host_down_thresh <i>seconds</i></p>
<p>This statement specifies an interval to start replica check after a gfsd is down. The default value is 10800 seconds (3 hours). This behavior can be dynamically chagned by the <b>gfrepcheck host_down_thresh</b> command.</p><p>This parameter is only available in gfmd.conf.</p>
<p>Example:</p>
 <pre>	replica_check_host_down_thresh 3600</pre> <p>replica_check_sleep_time <i>nanoseconds</i></p>
<p>This statement specifies the sleep time in nanoseconds during the replica check when gfmd is busy. The default value is 100000 nanoseconds (0.1 millisecond). The maximum value is 1000000000 nanoseconds (1 second). This behavior can be dynamically chagned by the <b>gfrepcheck sleep_time</b> command.</p><p>This parameter is only available in gfmd.conf.</p>
<p>Example:</p>
 <pre>	replica_check_sleep_time 0</pre> <p>replica_check_minimum_interval <i>seconds</i></p>
<p>This statement specifies the minimum interval in seconds, to start the next replica check. The default value is 10 seconds. This behavior can be dynamically chagned by the <b>gfrepcheck minimum_interval</b> command.</p><p>This parameter is only available in gfmd.conf.</p>
<p>Example:</p>
 <pre>	replica_check_minimum_interval 5</pre> <p>replicainfo <i>validity</i></p>
<p>When &quot;enable&quot; is specified, the extended attribute of gfarm.replicainfo is used in automatic file replication. When &quot;disable&quot; is specified, the hostgroups in gfarm.replicainfo is not used, but the total number of replicas in gfarm.replicainfo is used, if the total number is larger than gfarm.ncopy. For detail about the extended attribute of gfarm.replicainfo, refer to the manual page of <b>gfncopy</b>. The default is enable.</p><p>gfstatus -Mm 'replicainfo disable' can disable this temporarily.</p>
<p>This parameter is only available in gfmd.conf.</p>
<p>Example:</p>
 <pre>	replicainfo disable</pre> <p>write_verify <i>validity</i></p>
<p>This statement enables gfsd's write_verify feature that compares file data checksum by re-reading the contents of the file sometime after the file is written. The default is disable.</p><p>This parameter is only available in gfmd.conf, and ignored in gfarm2.conf. gfsd uses this setting at its startup by asking gfmd.</p>
<p>For example,</p>
 <pre>	write_verify enable</pre> <p>write_verify_interval <i>seconds</i></p>
<p>This statement specifies how long to wait before starting the write_verify feature after a file is written. The default value is 21600 seconds (6 hours).</p><p>The write_verify feature uses direct I/O on OSes which have the O_DIRECT flag. But it does not flush caches on disk controllers and kernel metadata. Thus, it's recommended to specify long enough period in this parameter.</p>
<p>This parameter is only available in gfmd.conf, and ignored in gfarm2.conf. gfsd uses this setting at its startup by asking gfmd.</p>
<p>For example,</p>
 <pre>	write_verify_interval 21600</pre> <p>write_verify_retry_interval <i>seconds</i></p>
<p>This statement specifies how long to wait until retring the write_verify feature, if previous try was postponed, because the file was opened for writing at that time.</p><p>It's recommended to keep this value smaller enough than the write_verify_interval setting. The default value is 600 seconds (10 minutes).</p>
<p>This parameter is only available in gfmd.conf, and ignored in gfarm2.conf. gfsd uses this setting at its startup by asking gfmd.</p>
<p>For example,</p>
 <pre>	write_verify_retry_interval 600</pre> <p>write_verify_log_interval <i>seconds</i></p>
<p>This statement specifies interval to record write_verify statistics in log. When this interval passes and then a file is updated on a filesystem node, statistics information will be recorded in the log on the filesystem node.</p><p>The default value is 3600 seconds (1 hour).</p>
<p>This parameter is only available in gfmd.conf, and ignored in gfarm2.conf. gfsd uses this setting at its startup by asking gfmd.</p>
<p>For example,</p>
 <pre>	write_verify_log_interval 3600</pre> <p>ib_rdma <i>validity</i></p>
<p>Specify to disable the RDMA data transfer between client and gfsd.</p><p>Only when --with-infiniband is specified at configure it is valid. The default value is enable.</p>
<p>If the environment variable GFARM_RDMA_DISABLE is set, RDMA is disabled.</p>
<p>For example,</p>
 <pre>	ib_rdma disable</pre> <p>rdma_device <i>device name</i></p>
<p>Specify the device to use the RDMA data transfer between client and gfsd.</p><p>The default device is the first found valid device on ibv_get_device_list().</p>
<p>For example,</p>
 <pre>	rdma_device mlx4_1</pre> <p>rdma_port <i>port</i></p>
<p>Specify the port number of the device to use the RDMA data transfer between client and gfsd.</p><p>The default port is the first found valid port on the device.</p>
<p>For example,</p>
 <pre>	rdma_port 2</pre> <p>rdma_gid_index <i>gid index</i></p>
<p>Specify that the rdma transfer is to be performed using GRH and specify the gid index in that case.</p><p>The default is -1 that means RDMA transfers with lid.</p>
<p>This parameter is only available in gfsd.conf.</p>
<p>For example,</p>
 <pre>	rdma_gid_index 0</pre> <p>rdma_min_size <i>size</i></p>
<p>Specify the minimum data size to select the RDMA data transfer.</p><p>The default size is 65536 bytes.</p>
<p>For example,</p>
 <pre>	rdma_min_size 4096</pre> <p>rdma_mr_reg_mode <i>mode</i></p>
<p>Specify the registration method of the RDMA transfer buffer of the client.</p><p>static mode registers one transfer buffer for every connection with a gfsd.</p>
<p>dynamic mode repeats registration and deregistration at every transfer.</p>
<p>Although the static mode is faster than dynamic mode, memory load becomes higher and may fail in registration because the memories are locked through the connections.</p>
<p>The default mode is static.</p>
<p>For example,</p>
 <pre>	rdma_mr_reg_mode static
	rdma_mr_reg_mode static dynamic</pre> <p>rdma_mr_reg_static_min_size <i>size</i></p>
<p>Specify the initial buffer size when the static mode is selected with rdma_mr_reg_mode.</p><p>The default size is 1 MiB.</p>
<p>For example,</p>
 <pre>	rdma_mr_reg_static_min_size 1048576</pre> <p>rdma_mr_reg_static_max_size <i>size</i></p>
<p>Specify the maximum expansion buffer size when the static mode is selected with rdma_mr_reg_mode.</p><p>The default size is 16 MiB.</p>
<p>For example,</p>
 <pre>	rdma_mr_reg_static_max_size 16777216</pre> <h2>GRAMMAR</h2>
<p>This is a grammar of gfarm2.conf described by the BNF notation.</p>
<p>&lt;statement&gt; ::=</p>  <pre>	&lt;include_statement&gt; |
	&lt;include_nesting_limit_statement&gt; |
	&lt;spool_statement&gt; |
	&lt;spool_server_listen_address_statement&gt; |
	&lt;spool_server_listen_backlog_statement&gt; |
	&lt;spool_server_cred_type_statement&gt; |
	&lt;spool_server_cred_service_statement&gt; |
	&lt;spool_server_cred_name_statement&gt; |
	&lt;spool_server_back_channel_rcvbuf_limit_statement&gt; |
	&lt;spool_server_read_only_retry_interval_statement&gt; |
	&lt;spool_check_level_statement&gt; |
	&lt;spool_check_parallel_statement&gt; |
	&lt;spool_check_parallel_max_statement&gt; |
	&lt;spool_check_parallel_per_capacity_statement&gt; |
	&lt;spool_check_parallel_step_statement&gt; |
	&lt;spool_base_load_statement&gt; |
	&lt;spool_digest_error_check_statement&gt; |
	&lt;metadb_server_host_statement&gt; |
	&lt;metadb_server_port_statement&gt; |
	&lt;metadb_server_cred_type_statement&gt; |
	&lt;metadb_server_cred_service_statement&gt; |
	&lt;metadb_server_cred_name_statement&gt; |
	&lt;metadb_server_listen_backlog_statement&gt; |
	&lt;metadb_server_max_descriptors_statement&gt; |
	&lt;metadb_server_stack_size_statement&gt; |
	&lt;metadb_server_thread_pool_size_statement&gt; |
	&lt;metadb_server_job_queue_length_statement&gt; |
	&lt;metadb_server_remover_queue_length_statement&gt; |
	&lt;metadb_server_remove_scan_log_interval_statement&gt; |
	&lt;metadb_server_remove_scan_interval_factor_statement&gt; |
	&lt;metadb_server_heartbeat_interval_statement&gt; |
	&lt;metadb_server_failover_notify_delay_statement&gt; |
	&lt;metadb_server_dbq_size_statement&gt; |
	&lt;metadb_server_back_channel_sndbuf_limit_statement&gt; |
	&lt;metadb_server_nfs_root_squash_support_statement&gt; |
	&lt;ldap_server_host_statement&gt; |
	&lt;ldap_server_port_statement&gt; |
	&lt;ldap_base_dn_statement&gt; |
	&lt;ldap_bind_dn_statement&gt; |
	&lt;ldap_bind_password_statement&gt; |
	&lt;postgresql_server_host_statement&gt; |
	&lt;postgresql_server_port_statement&gt; |
	&lt;postgresql_dbname_statement&gt; |
	&lt;postgresql_user_statement&gt; |
	&lt;postgresql_password_statement&gt; |
	&lt;postgresql_conninfo_statement&gt; |
	&lt;auth_statement&gt; |
	&lt;shared_key_file_statement&gt; |
	&lt;digest_statement&gt; |
	&lt;directory_quota_count_per_user_limit_statement&gt; |
	&lt;directory_quota_check_start_delay_statement&gt; |
	&lt;directory_quota_check_retry_interval_statement&gt; |
	&lt;quota_check_retry_interval_statement&gt; |
	&lt;max_directory_depth_statement&gt; |
	&lt;sockopt_statement&gt; |
	&lt;known_network_statement&gt; |
	&lt;network_receive_timeout_statement&gt; |
	&lt;network_send_timeout_statement&gt; |
	&lt;admin_user_statement&gt; |
	&lt;admin_user_gsi_dn_statement&gt; |
	&lt;local_user_map_statement&gt; |
	&lt;local_group_map_statement&gt; |
	&lt;schedule_cache_timeout_statement&gt; |
	&lt;schedule_rpc_timeout_statement&gt; |
	&lt;schedule_concurrency_statement&gt; |
	&lt;schedule_concurrency_per_net_statement&gt; |
	&lt;schedule_idle_load_thresh_statement&gt; |
	&lt;schedule_busy_load_thresh_statement&gt; |
	&lt;schedule_virtual_load_statement&gt; |
	&lt;schedule_candidates_ratio_statement&gt; |
	&lt;schedule_rtt_thresh_diff_statement&gt; |
	&lt;schedule_rtt_thresh_ratio_statement&gt; |
	&lt;schedule_rtt_thresh_statement&gt; |
	&lt;write_local_priority_statement&gt; |
	&lt;write_target_domain_statement&gt; |
	&lt;minimum_free_disk_space_statement&gt; |
	&lt;direct_local_access_statement&gt; |
	&lt;replication_at_write_open_statement&gt; |
	&lt;read_only_statement&gt; |
	&lt;simultaneous_replication_receivers_statement&gt; |
	&lt;replication_busy_host_statement&gt; |
	&lt;gfsd_connection_cache_statement&gt; |
	&lt;xmlattr_size_limit_statement&gt; |
	&lt;xattr_size_limit_statement&gt; |
	&lt;attr_cache_limit_statement&gt; |
	&lt;attr_cache_timeout_statement&gt; |
	&lt;page_cache_timeout_statement&gt; |
	&lt;log_file_statement&gt; |
	&lt;log_level_statement&gt; |
	&lt;log_message_verbose_level_statement&gt; |
	&lt;log_auth_verbose_statement&gt; |
	&lt;file_trace_statement&gt; |
	&lt;fatal_action_statement&gt; |
	&lt;debug_command_statement&gt; |
	&lt;no_file_system_node_timeout_statement&gt; |
	&lt;gfmd_authentication_timeout_statement&gt; |
	&lt;gfmd_reconnection_timeout_statement&gt; |
	&lt;gfsd_connection_timeout_statement&gt; |
	&lt;atime_statement&gt; |
	&lt;max_open_files_statement&gt; |
	&lt;client_digest_check_statement&gt; |
	&lt;client_file_bufsize_statement&gt; |
	&lt;client_parallel_copy_statement&gt; |
	&lt;profile_statement&gt; |
	&lt;metadb_server_list_statement&gt; |
	&lt;metadb_replication_statement&gt; |
	&lt;synchronous_replication_timeout_statement&gt; |
	&lt;synchronous_journaling_statement&gt; |
	&lt;metadb_server_force_slave_statement&gt; |
	&lt;metadb_server_slave_max_size_statement&gt; |
	&lt;metadb_server_slave_replication_timeout_statement&gt; |
	&lt;metadb_journal_dir_statement&gt; |
	&lt;metadb_journal_max_size_statement&gt; |
	&lt;metadb_journal_recvq_size_statement&gt; |
	&lt;metadb_replica_remover_by_host_sleep_time_statement&gt; |
	&lt;metadb_replica_remover_by_host_inode_step_statement&gt; |
	&lt;replica_check_statement&gt; |
	&lt;replica_check_remove_statement&gt; |
	&lt;replica_check_remove_grace_used_space_ratio_statement&gt; |
	&lt;replica_check_remove_grace_time_statement&gt; |
	&lt;replica_check_reduced_log_statement&gt; |
	&lt;replica_check_host_down_thresh_statement&gt; |
	&lt;replica_check_sleep_time_statement&gt; |
	&lt;replica_check_minimum_interval_statement&gt; |
	&lt;ib_rdma_statement&gt; |
	&lt;rdma_device_statement&gt; |
	&lt;rdma_port_statement&gt; |
	&lt;rdma_gid_index_statement&gt; |
	&lt;rdma_min_size_statement&gt; |
	&lt;rdma_mr_reg_mode_statement&gt; |
	&lt;rdma_mr_reg_static_min_size_statement&gt; |
	&lt;rdma_mr_reg_static_max_size_statement&gt; |
	&lt;replicainfo_statement&gt; |
	&lt;write_verify_statement&gt; |
	&lt;write_verify_interval_statement&gt; |
	&lt;write_verify_retry_interval_statement&gt; |
	&lt;write_verify_log_interval_statement&gt;</pre> <p>&lt;include_statement&gt; ::=</p>  <pre>&quot;include&quot; &lt;pathname&gt;</pre> <p>&lt;include_nesting_limit_statement&gt; ::=</p>  <pre>&quot;include_nesting_limit&quot; &lt;number&gt;</pre> <p>&lt;spool_statement&gt; ::=</p>  <pre>&quot;spool&quot; &lt;pathname&gt;</pre> <p>&lt;spool_server_listen_address_statement&gt; ::=</p>  <pre>&quot;spool_server_listen_address&quot; &lt;ipv4_address&gt;</pre> <p>&lt;spool_server_listen_backlog_statement&gt; ::=</p>  <pre>&quot;spool_server_listen_backlog&quot; &lt;number&gt;</pre> <p>&lt;spool_server_cred_type_statement&gt; ::=</p>  <pre>&quot;spool_server_cred_type&quot; &lt;cred_type&gt;</pre> <p>&lt;spool_server_cred_service_statement&gt; ::=</p>  <pre>&quot;spool_server_cred_service&quot; &lt;cred_service&gt;</pre> <p>&lt;spool_server_cred_name_statement&gt; ::=</p>  <pre>&quot;spool_server_cred_name&quot; &lt;cred_name&gt;</pre> <p>&lt;spool_server_back_channel_rcvbuf_limit_statement&gt; ::=</p>  <pre>&quot;spool_server_back_channel_rcvbuf_limit&quot; &lt;size_limit&gt;</pre> <p>&lt;spool_server_read_only_retry_interval_statement&gt; ::=</p>  <pre>&quot;spool_server_read_only_retry_interval&quot; &lt;number&gt;</pre> <p>&lt;spool_check_level_statement&gt; ::=</p>  <pre>&quot;spool_check_level&quot; &lt;spck_level&gt;</pre> <p>&lt;spool_check_parallel_statement&gt; ::=</p>  <pre>&quot;spool_check_parallel&quot; &lt;number&gt;</pre> <p>&lt;spool_check_parallel_max_statement&gt; ::=</p>  <pre>&quot;spool_check_parallel_max&quot; &lt;number&gt;</pre> <p>&lt;spool_check_parallel_per_capacity_statement&gt; ::=</p>  <pre>&quot;spool_check_parallel_per_capacity&quot; &lt;size&gt;</pre> <p>&lt;spool_check_parallel_step_statement&gt; ::=</p>  <pre>&quot;spool_check_parallel_step&quot; &lt;number&gt;</pre> <p>&lt;spool_base_load_statement&gt; ::=</p>  <pre>&quot;spool_base_load&quot; &lt;load&gt;</pre> <p>&lt;spool_digest_error_check_statement&gt; ::=</p>  <pre>&quot;spool_digest_error_check&quot; &lt;validity&gt;</pre> <p>&lt;metadb_server_host_statement&gt; ::=</p>  <pre>&quot;metadb_server_host&quot; &lt;hostname&gt;</pre> <p>&lt;metadb_server_port_statement&gt; ::=</p>  <pre>&quot;metadb_server_port&quot; &lt;portnumber&gt;</pre> <p>&lt;metadb_server_cred_type_statement&gt; ::=</p>  <pre>&quot;metadb_server_cred_type&quot; &lt;cred_type&gt;</pre> <p>&lt;metadb_server_cred_service_statement&gt; ::=</p>  <pre>&quot;metadb_server_cred_service&quot; &lt;cred_service&gt;</pre> <p>&lt;metadb_server_cred_name_statement&gt; ::=</p>  <pre>&quot;metadb_server_cred_name&quot; &lt;cred_name&gt;</pre> <p>&lt;metadb_server_listen_backlog_statement&gt; ::=</p>  <pre>&quot;metadb_server_listen_backlog&quot; &lt;number&gt;</pre> <p>&lt;metadb_server_max_descriptors_statement&gt; ::=</p>  <pre>&quot;metadb_server_max_descriptors&quot; &lt;number&gt;</pre> <p>&lt;metadb_server_stack_size_statement&gt; ::=</p>  <pre>&quot;metadb_server_stack_size&quot; &lt;number&gt;</pre> <p>&lt;metadb_server_thread_pool_size_statement&gt; ::=</p>  <pre>&quot;metadb_server_thread_pool_size&quot; &lt;number&gt;</pre> <p>&lt;metadb_server_job_queue_length_statement&gt; ::=</p>  <pre>&quot;metadb_server_job_queue_length&quot; &lt;number&gt;</pre> <p>&lt;metadb_server_remover_queue_length_statement&gt; ::=</p>  <pre>&quot;metadb_server_remover_queue_length&quot; &lt;number&gt;</pre> <p>&lt;metadb_server_remove_scan_log_interval_statement&gt; ::=</p>  <pre>&quot;metadb_server_remove_scan_log_interval&quot; &lt;number&gt;</pre> <p>&lt;metadb_server_remove_scan_interval_factor_statement&gt; ::=</p>  <pre>&quot;metadb_server_remove_scan_interval_factor&quot; &lt;number&gt;</pre> <p>&lt;metadb_server_heartbeat_interval_statement&gt; ::=</p>  <pre>&quot;metadb_server_heartbeat_interval&quot; &lt;number&gt;</pre> <p>&lt;metadb_server_failover_notify_delay_statement&gt; ::=</p>  <pre>&quot;failover_notify_delay&quot; &lt;number&gt;</pre> <p>&lt;metadb_server_dbq_size_statement&gt; ::=</p>  <pre>&quot;metadb_server_dbq_size&quot; &lt;number&gt;</pre> <p>&lt;metadb_server_back_channel_sndbuf_limit_statement&gt; ::=</p>  <pre>&quot;metadb_server_back_channel_sndbuf_limit&quot; &lt;size_limit&gt;</pre> <p>&lt;metadb_server_nfs_root_squash_support_statement&gt; ::=</p>  <pre>&quot;metadb_server_nfs_root_squash_support&quot; &lt;validity&gt;</pre> <p>&lt;ldap_server_host_statement&gt; ::=</p>  <pre>&quot;ldap_server_host&quot; &lt;hostname&gt;</pre> <p>&lt;ldap_server_port_statement&gt; ::=</p>  <pre>&quot;ldap_server_port&quot; &lt;portnumber&gt;</pre> <p>&lt;ldap_base_dn_statement&gt; ::=</p>  <pre>&quot;ldap_base_dn&quot; &lt;string&gt;</pre> <p>&lt;ldap_bind_dn_statement&gt; ::=</p>  <pre>&quot;ldap_bind_dn&quot; &lt;string&gt;</pre> <p>&lt;ldap_bind_password_statement&gt; ::=</p>  <pre>&quot;ldap_bind_password&quot; &lt;string&gt;</pre> <p>&lt;postgresql_server_host_statement&gt; ::=</p>  <pre>&quot;postgresql_server_host&quot; &lt;hostname&gt;</pre> <p>&lt;postgresql_server_port_statement&gt; ::=</p>  <pre>&quot;postgresql_server_port&quot; &lt;portnumber&gt;</pre> <p>&lt;postgresql_dbname_statement&gt; ::=</p>  <pre>&quot;postgresql_dbname&quot; &lt;string&gt;</pre> <p>&lt;postgresql_user_statement&gt; ::=</p>  <pre>&quot;postgresql_user&quot; &lt;string&gt;</pre> <p>&lt;postgresql_password_statement&gt; ::=</p>  <pre>&quot;postgresql_password&quot; &lt;string&gt;</pre> <p>&lt;postgresql_conninfo_statement&gt; ::=</p>  <pre>&quot;postgresql_conninfo&quot; &lt;string&gt;</pre> <p>&lt;auth_statement&gt; ::=</p>  <pre>&quot;auth&quot; &lt;validity&gt; &lt;auth_method&gt; &lt;hostspec&gt;</pre> <p>&lt;auth_command&gt; ::=</p>  <pre>&quot;enable&quot; | &quot;disable&quot;</pre> <p>&lt;auth_method&gt; ::=</p>  <pre>&quot;gsi&quot; | &quot;gsi_auth&quot; | &quot;sharedsecret&quot;</pre> <p>&lt;shared_key_file_statement&gt; ::=</p>  <pre>&quot;shared_key_file&quot; &lt;pathname&gt;</pre> <p>&lt;digest_statement&gt; ::=</p>  <pre>&quot;digest&quot; &lt;digest_type&gt;</pre> <p>&lt;directory_quota_count_per_user_limit_statement&gt; ::=</p>  <pre>&quot;directory_quota_count_per_user_limit&quot; &lt;number&gt;</pre> <p>&lt;directory_quota_check_start_delay_statement&gt; ::=</p>  <pre>&quot;directory_quota_check_start_delay&quot; &lt;number&gt;</pre> <p>&lt;directory_quota_check_retry_interval_statement&gt; ::=</p>  <pre>&quot;directory_quota_check_retry_interval&quot; &lt;number&gt;</pre> <p>&lt;quota_check_retry_interval_statement&gt; ::=</p>  <pre>&quot;quota_check_retry_interval&quot; &lt;number&gt;</pre> <p>&lt;max_directory_depth_statement&gt; ::=</p>  <pre>&quot;max_directory_depth&quot; &lt;number&gt;</pre> <p>&lt;sockopt_statement&gt; ::=</p>  <pre>&quot;sockopt&quot; &lt;socket_option&gt;[=&lt;number&gt;] [&quot;&quot;LISTENER&quot; | &lt;hostspec&gt;]</pre> <p>&lt;socket_option&gt; ::=</p>  <pre>&quot;debug&quot; | &quot;keepalive&quot; | &quot;sndbuf&quot; | &quot;rcvbuf&quot; |
	&quot;tcp_nodelay&quot;</pre> <p>&lt;known_network_statement&gt; ::=</p>  <pre>&quot;known_network&quot; &lt;hostspec&gt;</pre> <p>&lt;network_receive_timeout_statement&gt; ::=</p>  <pre>&quot;network_receive_timeout&quot; &lt;number&gt;</pre> <p>&lt;network_send_timeout_statement&gt; ::=</p>  <pre>&quot;network_send_timeout&quot; &lt;number&gt;</pre> <p>&lt;admin_user_statement&gt; ::=</p>  <pre>&quot;admin_user&quot; &lt;string&gt;</pre> <p>&lt;admin_user_gsi_dn_statement&gt; ::=</p>  <pre>&quot;admin_user_gsi_dn&quot; &lt;string&gt;</pre> <p>&lt;local_user_map_statement&gt; ::=</p>  <pre>&quot;local_user_map&quot; &lt;local_user_and_group_map_spec&gt;</pre> <p>&lt;local_group_map_statement&gt; ::=</p>  <pre>&quot;local_group_map&quot; &lt;local_user_and_group_map_spec&gt;</pre> <p>&lt;local_user_and_group_map_spec&gt; ::=</p>  <pre>&lt;pathname&gt; |
		&lt;pathname&gt; &lt;hostname&gt;|
		&lt;pathname&gt; &lt;hostname&gt; &quot;:&quot; &lt;portnumber&gt;</pre> <p>&lt;schedule_cache_timeout_statement&gt; ::=</p>  <pre>&quot;schedule_cache_timeout&quot; &lt;number&gt;</pre> <p>&lt;schedule_rpc_timeout_statement&gt; ::=</p>  <pre>&quot;schedule_rpc_timeout&quot; &lt;number&gt;</pre> <p>&lt;schedule_concurrency_statement&gt; ::=</p>  <pre>&quot;schedule_concurrency&quot; &lt;number&gt;</pre> <p>&lt;schedule_concurrency_per_net_statement&gt; ::=</p>  <pre>&quot;schedule_concurrency_per_net&quot; &lt;number&gt;</pre> <p>&lt;schedule_idle_load_thresh_statement&gt; ::=</p>  <pre>&quot;schedule_idle_load_thresh&quot; &lt;load&gt;</pre> <p>&lt;schedule_busy_load_thresh_statement&gt; ::=</p>  <pre>&quot;schedule_busy_load_thresh&quot; &lt;load&gt;</pre> <p>&lt;schedule_virtual_load_statement&gt; ::=</p>  <pre>&quot;schedule_virtual_load&quot; &lt;load&gt;</pre> <p>&lt;schedule_candidates_ratio_statement&gt; ::=</p>  <pre>&quot;schedule_candidates_ratio&quot; &lt;floating_point_number&gt;</pre> <p>&lt;schedule_rtt_thresh_diff_statement&gt; ::=</p>  <pre>&quot;schedule_rtt_thresh_diff&quot; &lt;number&gt;</pre> <p>&lt;schedule_rtt_thresh_ratio_statement&gt; ::=</p>  <pre>&quot;schedule_rtt_thresh_ratio&quot; &lt;floating_point_number&gt;</pre> <p>&lt;schedule_rtt_thresh_statement&gt; ::=</p>  <pre>&quot;schedule_rtt_thresh&quot; &lt;floating_point_number&gt;</pre> <p>&lt;write_local_priority_statement&gt; ::=</p>  <pre>&quot;write_local_priority&quot; &lt;validity&gt;</pre> <p>&lt;write_target_domain_statement&gt; ::=</p>  <pre>&quot;write_target_domain&quot; &lt;string&gt;</pre> <p>&lt;minimum_free_disk_space_statement&gt; ::=</p>  <pre>&quot;minimum_free_disk_space&quot; &lt;size&gt;</pre> <p>&lt;direct_local_access_statement&gt; ::=</p>  <pre>&quot;direct_local_access&quot; &lt;validity&gt;</pre> <p>&lt;replication_at_write_open_statement&gt; ::=</p>  <pre>&quot;replication_at_write_open&quot; &lt;validity&gt;</pre> <p>&lt;read_only_statement&gt; ::=</p>  <pre>&quot;read_only&quot; &lt;validity&gt;</pre> <p>&lt;simultaneous_replication_receivers_statement&gt; ::=</p>  <pre>&quot;simultaneous_replication_receivers&quot; &lt;number&gt;</pre> <p>&lt;replication_busy_host_statement&gt; ::=</p>  <pre>&quot;replication_busy_host&quot; &lt;validity&gt;</pre> <p>&lt;gfsd_connection_cache_statement&gt; ::=</p>  <pre>&quot;gfsd_connection_cache&quot; &lt;number&gt;</pre> <p>&lt;xmlattr_size_limit_statement&gt; ::=</p>  <pre>&quot;xmlattr_size_limit&quot; &lt;size&gt;</pre> <p>&lt;xattr_size_limit_statement&gt; ::=</p>  <pre>&quot;xattr_size_limit&quot; &lt;size&gt;</pre> <p>&lt;attr_cache_limit_statement&gt; ::=</p>  <pre>&quot;attr_cache_limit&quot; &lt;number&gt;</pre> <p>&lt;attr_cache_timeout_statement&gt; ::=</p>  <pre>&quot;attr_cache_timeout&quot; &lt;number&gt;</pre> <p>&lt;page_cache_timeout_statement&gt; ::=</p>  <pre>&quot;page_cache_timeout&quot; &lt;number&gt;</pre> <p>&lt;log_file_statement&gt; ::=</p>  <pre>&quot;log_file&quot; &lt;pathname&gt;</pre> <p>&lt;log_level_statement&gt; ::=</p>  <pre>&quot;log_level&quot; &lt;log_priority&gt;</pre> <p>&lt;log_message_verbose_level_statement&gt; ::=</p>  <pre>&quot;log_message_verbose_level&quot; &lt;number&gt;</pre> <p>&lt;log_auth_verbose_statement&gt; ::=</p>  <pre>&quot;log_auth_verbose&quot; &lt;validity&gt;</pre> <p>&lt;file_trace_statement&gt; ::=</p>  <pre>&quot;file_trace&quot; &lt;validity&gt;</pre> <p>&lt;fatal_action_statement&gt; ::=</p>  <pre>&quot;fatal_action&quot; &lt;fatal_action_name&gt;</pre> <p>&lt;debug_command_statement&gt; ::=</p>  <pre>&quot;debug_command&quot; &lt;string_list&gt;</pre> <p>&lt;no_file_system_node_timeout_statement&gt; ::=</p>  <pre>&quot;no_file_system_node_timeout&quot; &lt;number&gt;</pre> <p>&lt;gfmd_authentication_timeout_statement&gt; ::=</p>  <pre>&quot;gfmd_authentication_timeout&quot; &lt;number&gt;</pre> <p>&lt;gfmd_reconnection_timeout_statement&gt; ::=</p>  <pre>&quot;gfmd_reconnection_timeout&quot; &lt;number&gt;</pre> <p>&lt;gfsd_connection_timeout_statement&gt; ::=</p>  <pre>&quot;gfsd_connection_timeout&quot; &lt;number&gt;</pre> <p>&lt;atime_statement&gt; ::=</p>  <pre>&quot;atime&quot; &lt;atime_type&gt;</pre> <p>&lt;max_open_files_statement&gt; ::=</p>  <pre>&quot;max_open_files&quot; &lt;number&gt;</pre> <p>&lt;client_digest_check_statement&gt; ::=</p>  <pre>&quot;client_digest_check&quot; &lt;validity&gt;</pre> <p>&lt;client_file_bufsize_statement&gt; ::=</p>  <pre>&quot;client_file_bufsize&quot; &lt;size&gt;</pre> <p>&lt;client_parallel_copy_statement&gt; ::=</p>  <pre>&quot;client_parallel_copy&quot; &lt;number&gt;</pre> <p>&lt;profile_statement&gt; ::=</p>  <pre>&quot;profile&quot; &lt;validity&gt;</pre> <p>&lt;metadb_server_list_statement&gt; ::=</p>  <pre>&quot;metadb_server_list&quot; &lt;metadb_server_list_spec&gt;</pre> <p>&lt;metadb_server_list_spec&gt; ::=</p>  <pre>&lt;hostname_port_spec&gt; |
	&lt;hostname_port_spec&gt; &lt;metadb_server_list_spec&gt;</pre> <p>&lt;metadb_replication_statement&gt; ::=</p>  <pre>&quot;metadb_replication&quot; &lt;validity&gt;</pre> <p>&lt;synchronous_replication_timeout_statement&gt; ::=</p>  <pre>&quot;synchronous_replication_timeout&quot; &lt;number&gt;</pre> <p>&lt;synchronous_journaling_statement&gt; ::=</p>  <pre>&quot;synchronous_journaling&quot; &lt;validity&gt;</pre> <p>&lt;metadb_server_force_slave_statement&gt; ::=</p>  <pre>&quot;metadb_server_force_slave&quot; &lt;validity&gt;</pre> <p>&lt;metadb_server_slave_max_size_statement&gt; ::=</p>  <pre>&quot;metadb_server_slave_max_size&quot; &lt;number&gt;</pre> <p>&lt;metadb_server_slave_replication_timeout_statement&gt; ::=</p>  <pre>&quot;metadb_server_slave_replication_timeout&quot; &lt;number&gt;</pre> <p>&lt;metadb_journal_dir_statement&gt; ::=</p>  <pre>&quot;metadb_journal_dir&quot; &lt;pathname&gt;</pre> <p>&lt;metadb_journal_max_size_statement&gt; ::=</p>  <pre>&quot;metadb_journal_max_size&quot; &lt;number&gt;</pre> <p>&lt;metadb_journal_recvq_size_statement&gt; ::=</p>  <pre>&quot;metadb_journal_recvq_size&quot; &lt;number&gt;</pre> <p>&lt;metadb_replica_remover_by_host_sleep_time_statement&gt; ::=</p>  <pre>&quot;metadb_replica_remover_by_host_sleep_time&quot; &lt;number&gt;</pre> <p>&lt;metadb_replica_remover_by_host_inode_step_statement&gt; ::=</p>  <pre>&quot;metadb_replica_remover_by_host_inode_step&quot; &lt;number&gt;</pre> <p>&lt;replica_check_statement&gt; ::=</p>  <pre>&quot;replica_check&quot; &lt;validity&gt;</pre> <p>&lt;replica_check_remove_statement&gt; ::=</p>  <pre>&quot;replica_check_remove&quot; &lt;validity&gt;</pre> <p>&lt;replica_check_remove_grace_used_space_ratio_statement&gt; ::=</p>  <pre>&quot;replica_check_remove_grace_used_space_ratio&quot; &lt;number&gt;</pre> <p>&lt;replica_check_remove_grace_time&gt; ::=</p>  <pre>&quot;replica_check_remove_grace_time&quot; &lt;number&gt;</pre> <p>&lt;replica_check_reduced_log_statement&gt; ::=</p>  <pre>&quot;replica_check_reduced_log&quot; &lt;validity&gt;</pre> <p>&lt;replica_check_host_down_thresh_statement&gt; ::=</p>  <pre>&quot;replica_check_host_down_thresh&quot; &lt;number&gt;</pre> <p>&lt;replica_check_sleep_time_statement&gt; ::=</p>  <pre>&quot;replica_check_sleep_time&quot; &lt;number&gt;</pre> <p>&lt;replica_check_minimum_interval_statement&gt; ::=</p>  <pre>&quot;replica_check_minimum_interval&quot; &lt;number&gt;</pre> <p>&lt;string_list&gt; ::=</p>  <pre>&lt;string&gt; |
	&lt;string&gt; &lt;string_list&gt;</pre> <p>&lt;hostspec&gt; ::=</p>  <pre>&lt;ipv4_address&gt; | &lt;ipv4_address&gt; &quot;/&quot; &lt;address_mask&gt; |
	&lt;hostname&gt; | &quot;.&quot; &lt;domain_name&gt; | &quot;*&quot;</pre> <p>&lt;pathname&gt; ::=</p>  <pre>&lt;pathname_character&gt; &lt;pathname_character&gt;*</pre> <p>&lt;pathname_character&gt; ::=</p>  <pre>&lt;hostname_character&gt; | &quot;,&quot; | &quot;/&quot; | &quot;_&quot;</pre> <p>&lt;hostname_port_spec&gt; ::=</p>  <pre>&lt;hostname&gt;|
	&lt;hostname&gt; &quot;:&quot; &lt;portnumber&gt;</pre> <p>&lt;hostname&gt; ::=</p>  <pre>&lt;hostname_character&gt; &lt;hostname_character&gt;*</pre> <p>&lt;hostname_character&gt; ::=</p>  <pre>&lt;alphabet&gt; | &lt;digit&gt; | &quot;-&quot; | &quot;.&quot;</pre> <p>&lt;portnumber&gt; ::=</p>  <pre>&lt;number&gt;</pre> <p>&lt;size&gt; ::=</p>  <pre>&lt;number&gt; [ &quot;k&quot; | &quot;M&quot; | &quot;G&quot; | &quot;T&quot; ]</pre> <p>&lt;number&gt; ::=</p>  <pre>&lt;digit&gt; [&lt;digit&gt;*]</pre> <p>&lt;digit&gt; ::=</p>  <pre>&quot;0&quot; | &quot;1&quot; | &quot;2&quot; | &quot;3&quot; | &quot;4&quot; | &quot;5&quot; | &quot;6&quot; | &quot;7&quot; | &quot;8&quot; | &quot;9&quot;</pre> <p>&lt;size_limit&gt; ::=</p>  <pre>&lt;number&gt; | &quot;disable&quot; </pre> <p>&lt;string&gt; ::=</p>  <pre>&quot;&quot;&quot; &lt;double_quoted_character&gt;* &quot;&quot;&quot;</pre> <p>&lt;double_quoted_character&gt; ::=</p>  <pre>&lt;any_character_except_backslash_and_double_quotation&gt; |
	&quot;\\&quot; | &quot;\&quot;&quot;</pre> <p>&lt;validity&gt; ::=</p>  <pre>&quot;enable&quot; | &quot;disable&quot;</pre> <p>&lt;spck_level&gt; ::=</p>  <pre>&quot;disable&quot; | &quot;display&quot; | &quot;delete&quot; | &quot;lost_found&quot;</pre> <p>&lt;atime_type&gt; ::=</p>  <pre>&quot;disable&quot; | &quot;relative&quot; | &quot;strict&quot;</pre> <p>&lt;log_priority&gt; ::=</p>  <pre>&quot;emerg&quot; | &quot;alert&quot; | &quot;crit&quot; | &quot;err&quot; | &quot;warning&quot; |
	&quot;notice&quot; | &quot;info&quot; | &quot;debug&quot;</pre> <p>&lt;fatal_action_name&gt; ::=</p>  <pre>&quot;backtrace_and_abort&quot; | &quot;backtrace_and_exit&quot; |
	&quot;abort&quot; | &quot;exit&quot;</pre> <p>&lt;ib_rdma_statement&gt; ::=</p>  <pre>&quot;ib_rdma&quot; &lt;validity&gt;</pre> <p>&lt;rdma_device_statement&gt; ::=</p>  <pre>&quot;rdma_device&quot; &lt;string&gt;</pre> <p>&lt;rdma_port_statement&gt; ::=</p>  <pre>&quot;rdma_port&quot; &lt;number&gt;</pre> <p>&lt;rdma_gid_index_statement&gt; ::=</p>  <pre>&quot;rdma_gid_index&quot; &lt;number&gt;</pre> <p>&lt;rdma_min_size_statement&gt; ::=</p>  <pre>&quot;rdma_min_size&quot; &lt;number&gt;</pre> <p>&lt;rdma_mr_reg_mode_statement&gt; ::=</p>  <pre>&quot;rdma_mr_reg_mode&quot; &lt;mr_reg_mode&gt;</pre> <p>&lt;mr_reg_mode&gt; ::=</p>  <pre>&quot;static&quot; | &quot;dynamic&quot; | &quot;static&quot; &quot;dynamic&quot;</pre> <p>&lt;rdma_mr_reg_static_min_size_statement&gt; ::=</p>  <pre>&quot;rdma_mr_reg_static_min_size&quot; &lt;number&gt;</pre> <p>&lt;rdma_mr_reg_static_max_size_statement&gt; ::=</p>  <pre>&quot;rdma_mr_reg_static_max_size&quot; &lt;number&gt;</pre> <p>&lt;replicainfo_statement&gt; ::=</p>  <pre>&quot;replicainfo&quot; &lt;validity&gt;</pre> <p>&lt;write_verify_statement&gt; ::=</p>  <pre>&quot;write_verify&quot; &lt;validity&gt;</pre> <p>&lt;write_verify_interval_statement&gt; ::=</p>  <pre>&quot;write_verify_interval&quot; &lt;number&gt;</pre> <p>&lt;write_verify_retry_interval_statement&gt; ::=</p>  <pre>&quot;write_verify_retry_interval&quot; &lt;number&gt;</pre> <p>&lt;write_verify_log_interval_statement&gt; ::=</p>  <pre>&quot;write_verify_log_interval&quot; &lt;number&gt;</pre> <h2>EXAMPLES</h2>
<p>The following is an example of gfarm2.conf to use sharedsecret authentication.</p>
 <pre>metadb_server_host metadb.example.org
metadb_server_port 601
auth enable sharedsecret *
sockopt keepalive</pre> <p>The following is an example of gfmd.conf to use PostgreSQL to store the metadata, and to allow access from filesystem nodes and clients at IP address 192.168.0.0/24, via sharedsecret authentication.</p>
 <pre>metadb_server_host metadb.example.org
metadb_server_port 601
postgresql_server_host metadb.example.org
postgresql_server_port 5432
postgresql_dbname gfarm
postgresql_user gfarm
postgresql_password &quot;secret-postgresql-password&quot;
auth enable sharedsecret 192.168.0.0/24
admin_user john
sockopt keepalive</pre> <p>The following is an example of gfmd.conf to use LDAP to store the metadata, and to allow access from filesystem nodes and clients at any IP address, via GSI authentication.</p>
 <pre>metadb_server_host metadb.example.com
metadb_server_port 601
ldap_server_host metadb.example.com
ldap_server_port 602
ldap_base_dn &quot;dc=example, dc=com&quot;
ldap_bind_dn &quot;cn=gfarmuser, dc=example, dc=com&quot;
ldap_bind_password &quot;secret-ldap-password&quot;
auth enable gsi *
spool_server_cred_type host
spool_server_cred_service gfsd
admin_user john
admin_user_gsi_dn &quot;/C=JP/ST=Tokyo/L=Chuo-ku/O=Example, Inc./OU=Example Division/CN=John Doe&quot;
sockopt keepalive</pre> <h2>FILES</h2>
<p>%%SYSCONFDIR%%/gfarm2.conf</p>

<p>$HOME/.gfarm2rc</p>
 <h2>SEE ALSO</h2>
<p><b>gfmd</b>(8), <b>gfsd</b>(8), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2)</p>

---
title: "gfservice(1)"
name: "gfservice"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gfservice/"
description: "gfservice – control Gfarm servers from a remote host"
---

<p>gfservice – control Gfarm servers from a remote host</p> <h2>SYNOPSIS</h2>
<pre><code>gfservice [options] sub-command [host-id] [argument ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>gfservice</b> is an utility for Gfarm administrators to operate servers (<b>gfmd</b>, <b>gfsd</b> and PostgreSQL) on remote hosts. OpenLDAP is not supported currently. It can start, stop, set up (execute <b>config-gfarm</b> and <b>config-gfsd</b>) and clean up the servers, for example.</p>
<p>A sample command line of <b>gfservice</b> looks like:</p>
 <pre>	<b>gfservice </b><b></b><i>start-gfmd</i><b> </b><b></b><i>gfmd2</i></pre> <p>where &quot;<i>start-gfmd</i>&quot; is a sub-command and <i>gfmd2</i> is a host-id respectively. Executing the command, <b>gfservice</b> tries to start gfmd on the host named <i>gfmd2</i>. To specify a remote server host, <b>gfservice</b> uses host-id instead of hostname. All host-ids (<i>gfmd1</i>, <i>gfmd2</i>, and so on) are defined in a configuration file of <b>gfservice</b>. Here is an example of the configuration file:</p>
 <pre>	gfmd1=metadb1.example.com
	gfmd1_CONFIG_GFARM_OPTIONS=&quot;-A $LOGNAME -X&quot;
	gfmd2=metadb2.example.com
	gfmd2_CONFIG_GFARM_OPTIONS=&quot;-A $LOGNAME -X&quot;
	gfsd1=spool1.example.com
	gfsd2=spool2.example.com</pre> <p><b>gfservice</b> determines a path of the configuration file to be read with the following procedures:</p>

<p>1.<b>-f</b> <i>file</i> option is specified, read <i>file</i>.</p>

<p>2.Otherwise, the environment variable <i>GFSERVICE_CONF</i> is defined and not empty, read the file.</p>

<p>3.Otherwise, read $HOME/.gfservice.</p>
<p>If <b>gfservice</b> fails to read a configuration file, it prints an error message and exits immediately. Note that the configuration file itself is a Bourne-shell script and <b>gfservice</b> includes (exactly to say, <i>evaluates</i>) the file. See gfservice.conf(5) for more details about the configuration file.</p>
<p><b>gfservice</b> uses SSH (Secure Shell) to connect with a remote host. Since it may execute <b>ssh</b> several times during a sub-command operation, it is recommended to use an SSH agent (e.g. <b>ssh-agent</b> of OpenSSH) or an authentication key with an empty passphrase to avoid typing a passphrase every time.</p>
<p>In addition with SSH, <b>gfservice</b> uses Sudo to get root privilege on the remote host. Please add a line like below to sudoers file (Sudo's configuration file) on each remote host.</p>
 <pre>	<i>user</i> ALL=(root, _gfarmfs, _gfarmmd) NOPASSWD: gfservice-agent</pre> <p>where <i>user</i> is an user name who executes <b>gfservice</b>. The NOPASSWD option is not mandatory, but <b>sudo</b> may ask you a password several times if omitted.</p>
<p>Since <b>gfservice</b> executes an agent command named <b>gfservice-agent</b> on the remote host using SSH and Sudo, <b>gfservice-agent</b> command must have been installed on all hosts you want to operate using <b>gfservice</b>.</p>
<p><b>gfservice</b> has a plug-in system so that user can add new sub-commands. See &quot;PLUG-IN SYSTEM&quot; section of this man page for more details.</p> <h2>OPTIONS</h2>
<p><b>-d</b></p>
<p>Print debug information. <b>gfservice</b> passes this option to <b>gfservice-agent</b> so that also <b>gfservice-agent</b> outputs debug information.</p>
<p><b>-f</b> <i>file</i></p>
<p>Read configuration from <i>file</i> instead of the default.</p>
<p><b>-t</b> <i>time</i></p>
<p>Set operation timeout in <i>time</i> seconds. When <b>gfservice</b> tries to start or stop a server program (gfmd, gfsd or a backend database), it waits until the operation is complete or <i>time</i> interval is elapsed. If &quot;no&quot; is specified as <i>time</i>, timeout never occurs. The default value is &quot;no&quot;.</p>
<p><b>-k</b></p>
<p>When this option is specified with sub-command <b>config-gfarm</b> or <b>config-gfarm-master</b>, <b>gfservice</b> creates a shared secret key files using <b>gfkey</b> command.</p> <h2>SUB-COMMANDS FOR GFMD</h2>
<p>The followings are sub-commands which operate <b>gfmd</b>. The given host-id argument must be &quot;gfmd<i>n</i>&quot; (gfmd1, gfmd2, ...). Otherwise <b>gfservice</b> reports an error and exits immediately.</p>
<p><b>backend-db-status</b> <i>host-id</i></p>
<p>Exit with an exit code 0, if a backend database is currently running. Otherwise exits with 1.</p>
<p><b>gfmd-status</b> <i>host-id</i></p>
<p>Exit with an exit code 0, if <b>gfmd</b> is currently running. Otherwise exits with 1.</p>
<p><b>start-backend-db</b> <i>host-id</i></p>
<p>Start a backend database if it is not running currently.</p>
<p><b>start-gfmd</b> <i>host-id</i></p>
<p>Start <b>gfmd</b> if it is not running currently.</p>
<p><b>start-gfmd-master</b> <i>host-id</i></p>
<p>An alias of &quot;<b>start-gfmd</b>&quot; sub-command.</p>
<p><b>start-gfmd-slave</b> <i>host-id</i></p>
<p>This sub-command is the same as &quot;<b>start-gfmd</b>&quot;, but <b>-S</b> option is added to <b>gfmd</b>.</p>
<p><b>start-gfarm</b> <i>host-id</i></p>
<p>Start a backend database and <b>gfmd</b> if they are not running currently.</p>
<p><b>start-gfarm-master</b> <i>host-id</i></p>
<p>An alias of &quot;<b>start-gfarm</b>&quot; sub-command.</p>
<p><b>start-gfarm-slave</b> <i>host-id</i></p>
<p>This sub-command is the same as &quot;<b>start-gfarm</b>&quot;, but <b>-S</b> option is added to <b>gfmd</b>.</p>
<p><b>stop-backend-db</b> <i>host-id</i></p>
<p>Stop a backend database if it is running currently.</p>
<p><b>stop-gfmd</b> <i>host-id</i></p>
<p>Stop <b>gfmd</b> if it is running currently.</p>
<p><b>stop-gfarm</b> <i>host-id</i></p>
<p>Stop <b>gfmd</b> and a backend database if they are running currently.</p>
<p><b>kill-gfmd</b> <i>host-id</i></p>
<p>Kill <b>gfmd</b> (send SIGKILL) if it is running currently.</p>
<p><b>restart-backend-db</b> <i>host-id</i></p>
<p>Perform &quot;<b>stop-backend-db</b>&quot; and &quot;<b>start-backend-db</b>&quot; sub-commands successively.</p>
<p><b>restart-gfmd</b> <i>host-id</i></p>
<p>Perform &quot;<b>stop-gfmd</b>&quot; and &quot;<b>start-gfmd</b>&quot; sub-commands successively.</p>
<p><b>restart-gfmd-master</b> <i>host-id</i></p>
<p>An alias of &quot;<b>restart-gfmd</b>&quot; sub-command.</p>
<p><b>restart-gfmd-slave</b> <i>host-id</i></p>
<p>Perform &quot;<b>stop-gfmd</b>&quot; and &quot;<b>start-gfmd-slave</b>&quot; sub-commands successively.</p>
<p><b>restart-gfarm</b> <i>host-id</i></p>
<p>Perform &quot;<b>stop-gfarm</b>&quot; and &quot;<b>start-gfarm</b>&quot; sub-commands successively.</p>
<p><b>restart-gfarm-master</b> <i>host-id</i></p>
<p>An alias of &quot;<b>restart-gfarm</b>&quot; sub-command.</p>
<p><b>restart-gfarm-slave</b> <i>host-id</i></p>
<p>Perform &quot;<b>stop-gfarm</b>&quot; and &quot;<b>start-gfarm-slave</b>&quot; sub-commands successively.</p>
<p><b>promote</b> <i>host-id</i></p>
<p>Promote <b>gfmd</b> from a slave to a master.</p>
<p><b>promote-gfmd</b> <i>host-id</i></p>
<p>An alias of &quot;<b>promote</b>&quot; sub-command.</p>
<p><b>set-gfmd-conf</b> <i>host-id</i> <i>directive</i> <i>value</i></p>
<p>Add</p> <pre>	<i>directive</i> <i>value</i></pre> <p>line to gfmd.conf file on the remote host. If gfmd.conf already has a <i>directive</i> line, <b>gfservice</b> deletes it and then add a new line.</p> <p><b>set-gfsd-conf</b> <i>host-id</i> <i>directive</i> <i>value</i></p>
<p>Add</p> <pre>	<i>directive</i> <i>value</i></pre> <p>line to gfsd.conf file on the remote host. If gfsd.conf already has a <i>directive</i> line, <b>gfservice</b> deletes it and then add a new line.</p> <p><b>unset-gfmd-conf</b> <i>host-id</i> <i>directive</i></p>
<p>Delete a <i>directive</i> line in gfmd.conf file on the remote host. If gfmd.conf file doesn't contain <i>directive</i> line, the file is unchanged.</p>
<p><b>unset-gfsd-conf</b> <i>host-id</i> <i>directive</i></p>
<p>Delete a <i>directive</i> line in gfsd.conf file on the remote host. If gfsd.conf file doesn't contain <i>directive</i> line, the file is unchanged.</p>
<p><b>backup-backend-db</b></p>
<p>Backup a backend database on the remote host and output the backup data to standard out.</p>
<p><b>backup-gfmd-conf</b> <i>host-id</i></p>
<p>Output gfmd.conf file on the remote host to standard out.</p>
<p><b>backup-gfsd-conf</b> <i>host-id</i></p>
<p>Output gfsd.conf file on the remote host to standard out. This sub-command can be worked only when the remote host is configured in the private mode.</p>
<p><b>backup-usermap</b> <i>host-id</i></p>
<p>Output usermap file on the remote host to standard out. This sub-command can be worked only when the remote host is configured in the private mode.</p>
<p><b>restore-backend-db</b> <i>host-id</i></p>
<p>Restore a backend database on the remote host. The backup data are read from standard in.</p>
<p><b>restore-gfmd-conf</b> <i>host-id</i></p>
<p>Recover gfmd.conf file on the remote host. <b>gfservice</b> reads a backup of gfmd.conf from standard in.</p>
<p><b>restore-gfsd-conf</b> <i>host-id</i></p>
<p>Recover gfsd.conf file on the remote host. <b>gfservice</b> reads a backup of gfsd.conf from standard in. This sub-command can be worked only when the remote host is configured in the private mode.</p>
<p><b>restore-usermap</b> <i>host-id</i></p>
<p>Recover usermap file on the remote host. <b>gfservice</b> reads a backup of usermap from standard in. This sub-command can be worked only when the remote host is configured in the private mode.</p>
<p><b>config-gfarm</b> <i>host-id</i></p>
<p>Execute <b>config-gfarm</b> command on the remote host. If &quot;gfmd<i>n</i>_CONFIG_GFARM_OPTIONS&quot; variable is declared in the configuration file of <b>gfservice</b>, its value is passed to <b>config-gfarm</b> command as options. Don't use this sub-command when you want to enable replication of gfmd. Instead, use &quot;<b>config-gfarm-master</b>&quot; or &quot;<b>config-gfarm-slave</b>&quot; sub-command in that case. If <b>-k</b> option is specified, <b>gfservice</b> also creates a shared secret key files onto the gfmd host, using <b>gfkey</b> command.</p>
<p><b>config-gfarm-master</b> <i>host-id</i></p>
<p>This sub-command is the same as <b>config-gfarm</b> but gfmd replication is enabled automatically.</p>
<p><b>config-gfarm-slave</b> <i>host-id</i> <i>master-host-id</i></p>
<p>This sub-command is the same as <b>config-gfarm</b> but gfmd replication is enabled automatically and the remote gfmd host is configured as a slave of <i>master-host-id</i>. Then <b>gfservice</b> registers the slave host to a server list using <b>gfmdhost</b> command. <b>gfservice</b> also adds the slave host to <i>metadb_server_list</i> directive in gfarm2.conf file on the master gfmd host and distribute the updated gfarm2.conf file to all hosts defined in the configuration file. It also updates gfsd.conf file and distributes it to all gfmd and gfsd hosts, if &quot;gfmd<i>n</i>_PRIVATE_MODE&quot; variable is set to &quot;true&quot;. If the value of the variable &quot;gfmd<i>n</i>_AUTH_TYPE&quot; is &quot;sharedsecret&quot;, it also copies a shared key file from the maste gfmd to the slave gfmd host.</p>
<p><b>unconfig-gfarm</b> <i>host-id</i></p>
<p>Execute &quot;<b>stop-gfarm</b>&quot; sub-command and then delete all files and directories created by gfmd and a backend database. If you want to unconfigure a slave gfmd, use &quot;<b>unconfig-gfarm-slave</b>&quot; sub-command instead.</p>
<p><b>unconfig-gfarm-master</b> <i>host-id</i></p>
<p>An alias of &quot;<b>unconfig-gfarm</b>&quot; sub-command.</p>
<p><b>unconfig-gfarm-slave</b> <i>host-id</i> <i>master-host-id</i></p>
<p>This sub-command is the same as &quot;<b>unconfig-gfarm</b>&quot;, but <b>gfservice</b> does some additional works. It also deletes the slave host from a server list using <b>gfmdhost</b> command and from <i>metadb_server_list</i> directive in gfarm2.conf file on all hosts defined in the configuration file. It also updates gfsd.conf file and distributes it to all gfmd and gfsd hosts, if &quot;gfmd<i>n</i>_PRIVATE_MODE&quot; variable is set to &quot;true&quot;.</p> <h2>SUB-COMMANDS FOR GFSD</h2>
<p>The followings are sub-commands which operate <b>gfsd</b>. The given host-id argument must be &quot;gfsd<i>n</i>&quot; (gfsd1, gfsd2, ...). Otherwise <b>gfservice</b> reports an error and exits immediately.</p>
<p><b>gfsd-status</b> <i>host-id</i></p>
<p>Exit with an exit code 0, if <b>gfsd</b> is currently running. Otherwise exits with 1.</p>
<p><b>start-gfsd</b></p>
<p>Start <b>gfsd</b> if it is not running currently.</p>
<p><b>stop-gfsd</b></p>
<p>Stop <b>gfsd</b> if it is running currently.</p>
<p><b>restart-gfsd</b> <i>host-id</i></p>
<p>Perform &quot;<b>stop-gfsd</b>&quot; and &quot;<b>start-gfsd</b>&quot; sub-commands successively.</p>
<p><b>set-gfsd-conf</b> <i>host-id</i> <i>directive</i> <i>value</i></p>
<p>Same as <b>set-gfsd-conf</b> sub-command for gfmd.</p>
<p><b>unset-gfsd-conf</b> <i>host-id</i> <i>directive</i></p>
<p>Same as <b>unset-gfsd-conf</b> sub-command for gfmd.</p>
<p><b>backup-gfsd-conf</b> <i>host-id</i></p>
<p>Same as <b>backup-gfsd-conf</b> sub-command for gfmd.</p>
<p><b>backup-usermap</b> <i>host-id</i></p>
<p>Same as <b>backup-usermap</b> sub-command for gfmd.</p>
<p><b>restore-gfsd-conf</b> <i>host-id</i></p>
<p>Same as <b>restore-gfsd-conf</b> sub-command for gfmd.</p>
<p><b>restore-usermap</b> <i>host-id</i></p>
<p>Same as <b>restore-usermap</b> sub-command for gfmd.</p>
<p><b>config-gfsd</b> <i>host-id</i></p>
<p>Execute &quot;<b>config-gfsd</b>&quot; command on the remote host. If &quot;gfsd<i>n</i>_CONFIG_GFSD_OPTIONS&quot; variable is declared in the configuration file of <b>gfservice</b>, its value is passed to <b>config-gfsd</b> command as options. <b>gfservice</b> also registers the configured remote host as a filesystem node using <b>gfhost</b> command. If the value of the variable &quot;gfsd<i>n</i>_AUTH_TYPE&quot; is &quot;sharedsecret&quot;, it also copies a shared key file from gfmd1 to the gfsd host.</p>
<p><b>unconfig-gfsd</b> <i>host-id</i></p>
<p>Execute &quot;<b>stop-gfsd</b>&quot; sub-command and then delete all files and directories created by gfsd.</p> <h2>SUB-COMMANDS FOR CLIENT</h2>
<p>The followings are sub-commands which operate a client. The given host-id argument must be &quot;gfmd<i>n</i>&quot; (gfmd1, gfmd2, ...), &quot;gfsd<i>n</i>&quot; (gfsd1, gfsd2, ...) or &quot;client<i>n</i>&quot; (client1, client2, ...). Otherwise <b>gfservice</b> reports an error and exits immediately.</p>
<p><b>mount</b> <i>host-id</i> <i>directory</i> <i>option...</i></p>
<p>Mount a Gfarm2 filesystem on <i>directory</i> on the remote host. The argument <i>option</i> is an option to <b>gfarm2fs</b> command.</p>
<p><b>unmount</b> <i>host-id</i> <i>directory</i></p>
<p>Unmount a Gfarm2 filesystem on <i>directory</i> on the remote host.</p>
<p><b>umount</b> <i>host-id</i> <i>directory</i></p>
<p>An alias of &quot;<b>unmount</b>&quot; sub-command.</p>
<p><b>set-gfarm-conf</b> <i>host-id</i> <i>directive</i> <i>value</i></p>
<p>Add</p> <pre>	<i>directive</i> <i>value</i></pre> <p>line to gfarm2.conf file on the remote host. If gfarm2.conf already has a <i>directive</i> line, <b>gfservice</b> deletes it and then add a new line.</p> <p><b>unset-gfarm-conf</b> <i>host-id</i> <i>directive</i></p>
<p>Delete a <i>directive</i> line in gfarm2.conf file on the remote host. If gfarm2.conf file doesn't contain <i>directive</i> line, the file is unchanged.</p>
<p><b>backup-gfarm-conf</b> <i>host-id</i></p>
<p>Output gfarm2.conf file on the remote host to standard out.</p>
<p><b>backup-shared-key</b> <i>host-id</i></p>
<p>Output a shared secret key file to standard out.</p>
<p><b>restore-gfarm-conf</b> <i>host-id</i></p>
<p>Recover gfarm2.conf file on the remote host. <b>gfservice</b> reads a backup of gfarm2.conf from standard in.</p>
<p><b>restore-shared-key</b> <i>host-id</i></p>
<p>Recover a shared secret key file on the remote host. <b>gfservice</b> reads a backup of the shared secret key from standard in.</p>
<p><b>config-client</b> <i>host-id</i></p>
<p>Copy gfarm2.conf file from gfmd1 to the client host. If the value of the variable &quot;client<i>n</i>_AUTH_TYPE&quot; is &quot;sharedsecret&quot;, it also copies a shared key file from gfmd1 to the client host.</p>
<p><b>unconfig-client</b> <i>host-id</i></p>
<p>Delete gfarm2.conf file and a shared secret key file on the remote host.</p>
<p><b>gfcmd</b> <i>host-id</i> <i>command-name</i> <i>command-argument ...</i></p>
<p>Execute a Gfarm command on the remote host.</p>
<p><b>gfcmd-root</b> <i>host-id</i> <i>command-name</i> <i>command-argument ...</i></p>
<p>Execute a Gfarm command on the remote host with root privilege.</p>
<p><b>grid-proxy-init</b> <i>host-id</i> <i>command-argument ...</i></p>
<p>Execute <b>grid-proxy-init</b> command on the remote host.</p> <h2>SUB-COMMANDS FOR MULTIPLE HOSTS</h2>
<p>The followings are sub-commands which operate on multiple hosts. The host-id argument must not be specified.</p>
<p><b>start-all</b></p>
<p>Start all backend databases, <b>gfmd</b> servers and <b>gfsd</b> servers.</p>
<p><b>stop-all</b></p>
<p>Stop all <b>gfsd</b> servers, <b>gfmd</b> servers and backend databases,</p>
<p><b>kill-gfmd-all</b></p>
<p>Kill (send SIGKILL) all <b>gfmd</b> servers.</p>
<p><b>restart-all</b></p>
<p>Perform &quot;<b>stop-all</b>&quot; and &quot;<b>start-all</b>&quot; sub-commands successively.</p>
<p><b>config-all</b></p>
<p>Perform &quot;<b>config-gfarm-master</b>&quot; for <i>gfmd1</i> and &quot;<b>config-gfarm-slave</b>&quot; for all other gfmd nodes. Then, perform &quot;<b>config-gfsd</b>&quot; for all gfds nodes. Finally, perform &quot;<b>config-client</b>&quot; for all client nodes.</p>
<p><b>unconfig-all</b></p>
<p>Perform &quot;<b>unconfig-client</b>&quot; for all client nodes. Then, perform &quot;<b>unconfig-gfsd</b>&quot; for all gfds nodes. Finally, perform &quot;<b>unconfig-gfarm</b>&quot; for all gfmd nodes.</p> <h2>PLUG-IN SYSTEM</h2>
<p><b>gfservice</b> has a plug-in system so that user can add new sub-commands. If given sub-command is not provided by <b>gfservice</b>, <b>gfservice</b> refers to a file which has name of sub-command under %%DATADIR%%/gfarm/gfservice directory.</p>
<p>Sub-command file must be written as Bourne shell script. Sub-command file for sub-command &quot;<i>name</i>&quot;, must have shell function named &quot;<b>subcmd_</b><b></b><i>name</i>&quot; which will be executed from <b>gfservice</b>, and &quot;<b>subcmd_</b><b></b><i>name</i><b>_agent</b>&quot; which will be executed from <b>gfservice-agent</b>.</p>
<p>For the case a sub-command depends on a other user provided sub-command, Sub-command file for sub-command &quot;<i>name</i>&quot;, must have shell function named &quot;<b></b><i>name</i><b>_depends</b>&quot; which must return list of sub-commands. List of sub-commands must be a string which is space separated list of sub-command names. If sub-command or it's agent does not have dependencies, return empty string. Similarly, sub-command file must have shell function named &quot;<b></b><i>name</i><b>_agent_depends</b>&quot; which must return list of sub-command's agents.</p>

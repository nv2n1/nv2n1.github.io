---
title: "epmd(1)"
name: "epmd"
section: "1"
letter: "e"
url: "/docs/linux/man/1-epmd/"
description: "epmd – Erlang Port Mapper Daemon"
---

<p>epmd – Erlang Port Mapper Daemon</p> <h2>DESCRIPTION</h2>
<p>The <i>epmd</i> command be used to start the port mapper daemon:</p>

<dl> 
 
<dd> <pre>epmd [-d|-debug] [DbgExtra...] [-address Addresses]
    [-port No] [-daemon] [-relaxed_command_check]
    </pre>  </dd>
</dl>
<p>It can also be used to communicate with a running port mapper daemon:</p>

<dl> 
 
<dd> <pre>epmd [-d|-debug] [-port No] [-names|-kill|-stop Name]
    </pre>  </dd>
</dl>
<p>This daemon acts as a name server on all hosts involved in distributed Erlang computations. When an Erlang node starts, the node has a name and it obtains an address from the host OS kernel. The name and address are sent to the <i>epmd</i> daemon running on the local host. In a TCP/IP environment, the address consists of the IP address and a port number. The node name is an atom of the form <i>Name@Node</i>. The job of the <i>epmd</i> daemon is to keep track of which node name listens on which address. Hence, <i>epmd</i> maps symbolic node names to machine addresses.</p>

<p>The TCP/IP <i>epmd</i> daemon only keeps track of the <i>Name</i> (first) part of an Erlang node name. The <i>Host</i> part (whatever is after the <i>@</i>) is implicit in the node name where the <i>epmd</i> daemon was contacted, as is the IP address where the Erlang node can be reached. Consistent and correct TCP naming services are therefore required for an Erlang network to function correctly.</p>

<p><b>NOTE: </b>On Windows the maximum number of nodes allowed in one epmd instance is 60. This is because of limitations in the current implementation. If you need more nodes, you should look into using and erlang based epmd implementation such as Erlang EPMD.</p>

<p>Starting the port mapper daemon</p>
<p>The daemon is started automatically by command <i>erl(1)</i> if the node is to be distributed and no running instance is present. If automatically launched environment variables must be used to change the behavior of the daemon; see section Environment Variables.</p><p>If argument <i>-daemon</i> is not specified, <i>epmd</i> runs as a normal program with the controlling terminal of the shell in which it is started. Normally, it is to be run as a daemon.</p>

<p>Regular startup options are described in section Regular Options.</p>

<p>The <i>DbgExtra</i> options are described in section DbgExtra Options.</p>

 <p>Communicating with a running port mapper daemon</p>
<p>Communicating with the running <i>epmd</i> daemon by the <i>epmd</i> program is done primarily for debugging purposes.</p><p>The different queries are described in section Interactive options.</p>

  <h3>Regular Options</h3>
<p>These options are available when starting the name server. The name server is normally started automatically by command <i>erl(1)</i> (if not already available), but it can also be started at system startup.</p>
<p>-address List</p>
<p>Lets this instance of <i>epmd</i> listen only on the comma-separated list of IP addresses and on the loopback address (which is implicitly added to the list if it has not been specified). This can also be set using environment variable <i>ERL_EPMD_ADDRESS</i>; see section Environment Variables.</p> <p>-port No</p>
<p>Lets this instance of <i>epmd</i> listen to another TCP port than default 4369. This can also be set using environment variable <i>ERL_EPMD_PORT</i>; see section Environment Variables.</p> <p>-d | -debug</p>
<p>Enables debug output. The more <i>-d</i> flags specified, the more debug output you will get (to a certain limit). This option is most useful when the <i>epmd</i> daemon is not started as a daemon.</p> <p>-daemon</p>
<p>Starts <i>epmd</i> detached from the controlling terminal. Logging ends up in syslog when available and correctly configured. If the <i>epmd</i> daemon is started at boot, this option is definitely to be used. It is also used when command <i>erl</i> automatically starts <i>epmd</i>.</p> <p>-relaxed_command_check</p>
<p>Starts the <i>epmd</i> program with relaxed command checking (mostly for backward compatibility). This affects the following:</p>

<p>•With relaxed command checking, the <i>epmd</i> daemon can be killed from the local host with, for example, command <i>epmd -kill</i> even if active nodes are registered. Normally only daemons with an empty node database can be killed with <i>epmd -kill</i>.</p> 

<p>•Command <i>epmd -stop</i> (and the corresponding messages to <i>epmd</i>, as can be specified using <i>erl_interface:ei(3)</i>) is normally always ignored. This because it can cause a strange situation where two nodes of the same name can be alive at the same time. A node unregisters itself by only closing the connection to <i>epmd</i>, which is why command <i>stop</i> was only intended for use in debugging situations.</p>
<p>With relaxed command checking enabled, you can forcibly unregister live nodes.</p>
 
<p>Relaxed command checking can also be enabled by setting environment variable <i>ERL_EPMD_RELAXED_COMMAND_CHECK</i> before starting <i>epmd</i>.</p>

<p>Use relaxed command checking only on systems with very limited interactive usage.</p>

  <h3>DbgExtra Options</h3>
<p><b>NOTE: </b>These options are only for debugging and testing <i>epmd</i> clients. They are not to be used in normal operation.</p>

<p>-packet_timeout Seconds</p>
<p>Sets the number of seconds a connection can be inactive before <i>epmd</i> times out and closes the connection. Defaults to 60.</p> <p>-delay_accept Seconds</p>
<p>To simulate a busy server, you can insert a delay between when <i>epmd</i> gets notified that a new connection is requested and when the connection gets accepted.</p> <p>-delay_write Seconds</p>
<p>Also a simulation of a busy server. Inserts a delay before a reply is sent.</p>
  <h3>Interactive Options</h3>
<p>These options make <i>epmd</i> run as an interactive command, displaying the results of sending queries to an already running instance of <i>epmd</i>. The <i>epmd</i> contacted is always on the local node, but option <i>-port</i> can be used to select between instances if several are running using different ports on the host.</p>
<p>-port No</p>
<p>Contacts the <i>epmd</i> listening on the specified TCP port number (default 4369). This can also be set using environment variable <i>ERL_EPMD_PORT</i>; see section Environment Variables.</p> <p>-names</p>
<p>Lists names registered with the currently running <i>epmd</i>.</p> <p>-kill</p>
<p>Kills the currently running <i>epmd</i>.</p><p>Killing the running <i>epmd</i> is only allowed if <i>epmd -names</i> shows an empty database or if <i>-relaxed_command_check</i> was specified when the running instance of <i>epmd</i> was started.</p>

<p>Notice that <i>-relaxed_command_check</i> is specified when starting the daemon that is to accept killing when it has live nodes registered. When running <i>epmd</i> interactively, <i>-relaxed_command_check</i> has no effect. A daemon that is started without relaxed command checking must be killed using, for example, signals or some other OS-specific method if it has active clients registered.</p>

 <p>-stop Name</p>
<p>Forcibly unregisters a live node from the <i>epmd</i> database.</p><p>This command can only be used when contacting <i>epmd</i> instances started with flag <i>-relaxed_command_check</i>.</p>

<p>Notice that relaxed command checking must enabled for the <i>epmd</i> daemon contacted. When running <i>epmd</i> interactively, <i>-relaxed_command_check</i> has no effect.</p>

  <h3>Environment Variables</h3>
<p>ERL_EPMD_ADDRESS</p>
<p>Can be set to a comma-separated list of IP addresses, in which case the <i>epmd</i> daemon will listen only on the specified address(es) and on the loopback address (which is implicitly added to the list if it has not been specified). The default behavior is to listen on all available IP addresses.</p> <p>ERL_EPMD_PORT</p>
<p>Can contain the port number <i>epmd</i> will use. The default port will work fine in most cases. A different port can be specified to allow several instances of <i>epmd</i>, representing independent clusters of nodes, to co-exist on the same host. All nodes in a cluster must use the same <i>epmd</i> port number.</p> <p>ERL_EPMD_RELAXED_COMMAND_CHECK</p>
<p>If set before start, the <i>epmd</i> daemon behaves as if option <i>-relaxed_command_check</i> was specified at startup. Consequently, if this option is set before starting the Erlang virtual machine, the automatically started <i>epmd</i> accepts the <i>-kill</i> and <i>-stop</i> commands without restrictions.</p>  <h3>Logging</h3>
<p>On some operating systems <i>syslog</i> will be used for error reporting when <i>epmd</i> runs as a daemon. To enable the error logging, you must edit the /etc/syslog.conf file and add an entry:</p>

<dl> 
 
<dd> <pre>  !epmd
  *.*&lt;TABs&gt;/var/log/epmd.log
    </pre>  </dd>
</dl>
<p>where <i>&lt;TABs&gt;</i> are at least one real tab character. Spaces are silently ignored.</p>
 <h3>Access Restrictions</h3>
<p>The <i>epmd</i> daemon accepts messages from both the local host and remote hosts. However, only the query commands are answered (and acted upon) if the query comes from a remote host. It is always an error to try to register a node name if the client is not a process on the same host as the <i>epmd</i> instance is running on. Such requests are considered hostile and the connection is closed immediately.</p>

<p>The following queries are accepted from remote nodes:</p>

<p>•Port queries, that is, on which port the node with a specified name listens</p> 

<p>•Name listing, that is, gives a list of all names registered on the host</p> 
<p>To restrict access further, firewall software must be used.</p>

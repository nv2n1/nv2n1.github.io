---
title: "ns(1)"
name: "ns"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ns/"
description: "ns – network simulator (version 2)"
---

<p>ns – network simulator (version 2)</p> <h2>SYNOPSIS</h2>
<pre><code>ns [ file [ arg arg ... ] ]</code></pre><h2>DESCRIPTION</h2>
<p><i>ns</i> is an event-driven network simulator. An extensible simulation engine is implemented in C++ that uses MIT's Object Tool Command Language, OTcl (an object oriented version of Tcl) as the command and configuration interface. A previous version of the simulator i.e. ns version 1 used the Tool Command Language, Tcl as the configuration language. The current version still supports simulation scripts written in Tcl meant for the ns version 1 simulator.</p>
<p>This manual page documents some of the interfaces for ns. For much more complete documentation, please see &quot;ns Notes and Documentation&quot; [13], available in the distribution and on the web.</p>
<p>The simulator is invoked via the <i>ns</i> interpreter, an extension of the vanilla <i>otclsh</i> command shell. A simulation is defined by a OTcl script. The scripts use the Simulator Class as the principal interface to the simulation engine. Using the methods defined in this class, a network topology is defined, traffic sources and sinks are configured, the simulation is invoked, and the statistics are collected. By building upon a fully functional language, arbitrary actions can be programmed into the configuration.</p>
<p>The first step in the simulation is to acquire an instance of the Simulator class. Instances of objects in classes are created and destroyed in ns using the <i>new</i> and <i>delete</i> methods. For example, an instance of the Simulator object is created by the following command:</p>
<pre>	e.g. set ns [new Simulator]
</pre><p>A network topology is realized using three primitive building blocks: nodes, links, and agents. The Simulator class has methods to create/ configure each of these building blocks. Nodes are created with the <i>node</i> Simulator method that automatically assigns an unique address to each node. Links are created between nodes to form a network topology with the <i>simplex-link</i> and <i>duplex-link</i> methods that set up unidirectional and bidirectional links respectively. Agents are the objects that actively drive the simulation. <i>Agents</i> can be thought of as the processes and/or transport entities that run on <i>nodes</i> that may be end hosts or routers. Traffic sources and sinks, dynamic routing modules and the various protocol modules are all examples of agents. Agents are created by instantiating objects in the subclass of class Agent i.e., <i>Agent/type</i> where type specifies the nature of the agent. For example, a TCP agent is created using the command:
</p><pre>	set tcp [new Agent/TCP]
</pre>
<p>Once the agents are created, they are attached to nodes with the <i>attach-agent</i> Simulator method. Each agent is automatically assigned a port number unique across all agents on a given node (analogous to a tcp or udp port). Some types of agents may have sources attached to them while others may generate their own data. For example, you can attach ``ftp'' and ``telnet'' sources to ``tcp'' agents but ``constant bit-rate'' agents generate their own data. Applications are attached to agents using the <i>attach-app</i> method.</p>
<p>Each object has some configuration parameters associated with it that can be modified. Configuration parameters are instance variables of the object. These parameters are initialized during startup to default values that can simply be read from the instance variables of the object. For example, <i>$tcp set window_</i> returns the default window size for the tcp object. The default values for that object can be explicitly overridden by simple assignment either before a simulation begins, or dynamically, while the simulation is in progress. For example the window-size for a particular TCP session can be changed in the following manner. <br/>
</p>
<pre>	$tcp set window_ 25
</pre><p>The default values for the configuration parameters of all the class objects subsequently created can also be changed by simple assignment. For example, we can say
</p><pre>	Agent/TCP set window_ 30
</pre><p>to make all future tcp agent creations default to a window size of 30.</p><p>Events are scheduled in ns using the <i>at</i> Simulator method that allows OTcl procedures to be invoked at arbitrary points in simulation time. These OTcl callbacks provide a flexible simulation mechanism -- they can be used to start or stop sources, dump statistics, instantiate link failures, reconfigure the network topology etc. The simulation is started via the <i>run</i> method and continues until there are no more events to be processed. At this time, the original invocation of the <i>run</i> command returns and the Tcl script can exit or invoke another simulation run after possible reconfiguration. Alternatively, the simulation can be prematurely halted by invoking the <i>stop</i> command or by exiting the script with Tcl's standard <i>exit</i> command.</p>
<p>Packets are forwarded along the shortest path route from a source to a destination, where the distance metric is the sum of costs of the links traversed from the source to the destination. The cost of a link is 1 by default; the distance metric is simply the hop count in this case. The cost of a link can be changed with the <i>cost</i> Simulator method. A static topology model is used as the default in ns in which the states of nodes/links do not change during the course of a simulation. Network Dynamics could be specified using methods described in NETWORK DYNAMICS METHODS section. Also static unicast routing is the default in which the routes are pre-computed over the entire topology once prior to starting the simulation. Methods to enable and configure dynamic unicast and multicast routing are described in the UNICAST ROUTING METHODS and MULTICAST ROUTING METHODS sections respectively.</p>

 <h2>NS COMMANDS</h2>
<p>This section describes the basic commands to create the building blocks of the simulation (i.e. the node, link and agent objects) and to run the simulation.</p>
<p>The first step in running a simulation as stated before is to acquire an instance of the Simulator class that has methods to configure and run the simulation. Throughout this section the object variable name $ns is used to imply a Simulator object.</p>
<dl> 
<dt><b>$ns node</b></dt> 
<dd>Create a new node object and return a handle to it.</dd> 
<dt><b>$ns all-nodes-list</b></dt> 
<dd>Returns a list of all the node objects defined in the simulation.</dd> 
<dt><b>$ns simplex-link</b><i> node1 node2 bw delay type</i><b></b></dt> 
<dd>Create a new unidirectional link between <i>node1</i> and <i>node2</i> with bandwidth <i>bw</i> in bits per second and link propagation delay <i>delay</i> in seconds. <i>node1</i> and <i>node2</i> must have already been created with the <i>node</i> method. <i>bw</i> and <i>delay</i> default to 1.5 Mbits/sec and 100 ms respectively. The defaults can be changed by modifying the relevant configuration parameters of the DelayLink Object (see DELAYLINK OBJECTS section). <i>node1</i> and <i>node2</i> must have already been created with the <i>node</i> method. The queuing discipline of the link is specified by <i>type,</i> which may be <b>DropTail,</b> <b>FQ,</b> <b>SFQ,</b> <b>DRR,</b> <b>RED,</b> <b>CBQ,</b> or <b>CBQ/WRR.</b> A DropTail link is a simple FIFO queue which drops the last packet in the queue when the queue overflows. A FQ link is for Fair Queuing (for details see [?]). A SFQ link is for Stochastic Fair Queuing (for details see [?]). A DRR link is for deficit round robin scheduling (for details see [9]). A RED link is a random-early drop queue (for details see [2]). A CBQ link is for class-based queuing using a packet-by-packet round-robin scheduler (for details see [3]). A CBQ/WRR link is for class-based queuing with a weighted round robin scheduler. If multicast routing is used links with interface labels are required. Such links are created by setting Simulator NumberInterfaces_ variable to 1. All the subsequently created links will have interface labels. To disable creation of interfaces simply reset NumberInterfaces_ to 0 (this is the default).</dd> 
<dt><b>$ns duplex-link</b><i> node1 node2 bw delay type</i><b></b></dt> 
<dd>Create a new bidirectional link between <i>node1</i> and <i>node2</i> with bandwidth <i>bw</i> in bits per second and link propagation delay <i>delay</i> in seconds. <i>node1</i> and <i>node2</i> must have already been created with the <i>node</i> method. <i>bw</i> and <i>delay</i> default to 1.5 Mbits/sec and 100 ms respectively. The defaults can be changed by modifying the relevant configuration parameters of the DelayLink Object (see DELAYLINK OBJECTS section). The queuing discipline of the link is specified by <i>type,</i> which may be <b>DropTail,</b> <b>FQ</b> <b>SFQ,</b> <b>DRR,</b> <b>RED,</b> <b>CBQ,</b> or <b>CBQ/WRR.</b> A DropTail link is a simple FIFO queue which drops the last packet in the queue when the queue overflows. A FQ link is for Fair Queuing (for details see [?]). A SFQ link is for Stochastic Fair Queuing (for details see [?]). A DRR link is for deficit round robin scheduling (for details see [9]). A RED link is a random-early drop queue (for details see [2]). A CBQ link is for class-based queuing using a packet-by-packet round-robin scheduler (for details see [3]). A CBQ/WRR link is for class-based queuing with a weighted round robin scheduler. If multicast routing is used links with interface labels are required. Such links are created by setting Simulator NumberInterfaces_ variable to 1. All the subsequently created links will have interface labels. To disable creation of interfaces simply reset NumberInterfaces_ to 0 (this is the default).</dd> 
<dt><b>$ns link</b><i> node1 node2</i><b></b></dt> 
<dd>Returns a reference to the link connecting nodes <i>node1</i> and <i>node2.</i> This is useful for setting link configuration parameters and to invoke tracing methods (see LINK OBJECTS section).</dd> 
<dt><b>$ns queue-limit</b><i> node1 node2 queue-limit</i><b></b></dt> 
<dd>Set the maximum number of packets that can be queued on the link in the direction from <i>node1</i> to <i>node2</i> to <i>queue-limit.</i> The link between node1 and node2 should have already been created.</dd> 
<dt><b>$ns delay</b><i> node1 node2 time-interval</i><b></b></dt> 
<dd>Set the latency of the link in the direction from <i>node1</i> to <i>node2</i> to <i>time-interval</i> seconds. The link between node1 and node2 should have already been created.</dd> 
<dt><b>$ns cost </b><i> node1 node2 cost-val</i><b></b></dt> 
<dd>Assign the cost <i>cost-val</i> to the link between nodes <i>node1</i> and <i>node2.</i> The costs assigned to links are used in unicast route computations. All the links default to a cost of 1.</dd> 
<dt><b>$ns multi-link</b><i> node-list bw delay type</i><b></b></dt> 
<dd>Connects the nodes specified in <i>node-list</i> by a mesh of duplex links (to simulate a broadcast LAN) with bandwidth <i>bw</i> in bits per second and link propagation delay <i>delay</i> in seconds. <i>node-list</i> is a list of node object handles that have already been created with the <i>node</i> method. <i>bw</i> and <i>delay</i> default to 1.5 Mbits/sec and 100 ms respectively. The defaults can be changed by modifying the relevant configuration parameters of the DelayLink Object (see DELAYLINK OBJECTS section). The queuing discipline of the link is specified by <i>type,</i> which may be <b>DropTail,</b> <b>FQ</b> <b>SFQ,</b> <b>DRR,</b> <b>RED,</b> <b>CBQ,</b> or <b>CBQ/WRR.</b> A DropTail link is a simple FIFO queue which drops the last packet in the queue when the queue overflows. A FQ link is for Fair Queuing (for details see [?]). A SFQ link is for Stochastic Fair Queuing (for details see [?]). A DRR link is for deficit round robin scheduling (for details see [9]). A RED link is a random-early drop queue (for details see [2]). A CBQ link is for class-based queuing using a packet-by-packet round-robin scheduler (for details see [3]). A CBQ/WRR link is for class-based queuing with a weighted round robin scheduler.</dd> 
<dt><b>$ns multi-link-of-interfaces</b><i> node-list bw delay type</i><b></b></dt> 
<dd>Connects the nodes specified in <i>node-list</i> by a mesh of duplex links with interfaces (to simulate a broadcast LAN) with bandwidth <i>bw</i> in bits per second and link propagation delay <i>delay</i> in seconds. <i>node-list</i> is a list of node object handles that have already been created with the <i>node</i> method. <i>bw</i> and <i>delay</i> default to 1.5 Mbits/sec and 100 ms respectively. The defaults can be changed by modifying the relevant configuration parameters of the DelayLink Object (see DELAYLINK OBJECTS section). The queuing discipline of the link is specified by <i>type,</i> which may be <b>DropTail,</b> <b>FQ</b> <b>SFQ,</b> <b>DRR,</b> <b>RED,</b> <b>CBQ,</b> or <b>CBQ/WRR.</b> A DropTail link is a simple FIFO queue which drops the last packet in the queue when the queue overflows. A FQ link is for Fair Queuing (for details see [?]). A SFQ link is for Stochastic Fair Queuing (for details see [?]). A DRR link is for deficit round robin scheduling (for details see [9]). A RED link is a random-early drop queue (for details see [2]). A CBQ link is for class-based queuing using a packet-by-packet round-robin scheduler (for details see [3]). A CBQ/WRR link is for class-based queuing with a weighted round robin scheduler.</dd> 
<dt><b>new Agent/</b><i>type</i><b></b></dt> 
<dd>Create an Agent of type <i>type</i> which may be: <pre>  Null                  - Traffic Sink
  LossMonitor           - Traffic Sink that monitors loss parameters
  TCP                   - BSD Tahoe TCP
  TCP/FullTcp           - Full Reno TCP with two-way connections [11]
  TCP/Reno              - BSD Reno TCP
  TCP/Newreno           - a modified version of BSD Reno TCP
  TCP/Vegas             - Vegas TCP (from U. Arizonia via USC)
  TCP/Sack1             - BSD Reno TCP with selective ACKs
  TCP/Fack              - BSD Reno TCP with forward ACKs
  TCPSink               - standard TCP sink
  TCPSink/DelAck        - TCP sink that generates delayed ACKs
  TCPSink/Sack1         - TCP sink that generates selective ACKs
  TCPSink/Sack1/DelAck  - delayed-ack TCP sink with selective ACKs
  UDP                   - UDP Transport
  RTP                   - RTP agent
  Session/RTP           - 
  RTCP                  - RTCP agent
  IVS/Source            - 
  IVS/Receiver          - 
  SRM                   - </pre> The methods, configuration parameters and the relevant state variables associated with these objects are discussed in detail in later sections. Note that some agents e.g. TCP or SRM do not generate their own data. Such agents need sources attached to them to generate data (see attach-source and attach-traffic methods in AGENT OBJECTS section).</dd> 
<dt><b>$ns attach-agent </b><i>node agent</i><b></b></dt> 
<dd>Attach the agent object <i>agent</i> to <i>node.</i> The <i>agent</i> and <i>node</i> objects should have already been created.</dd> 
<dt><b>$ns detach-agent </b><i>node agent</i><b></b></dt> 
<dd>Detach the agent object <i>agent</i> from <i>node.</i></dd> 
<dt><b>$ns connect </b><i>src dst</i><b></b></dt> 
<dd>Establish a two-way connection between the agent <i>src</i> and the agent <i>dst.</i> Returns the handle to <i>src</i> agent. A helper method has been defined to facilitate creating and attaching an agent to each of two nodes and establishing a two-way connection between them. (see BUILTINS section).</dd> 
<dt><b>$ns use-scheduler </b><i>type</i><b></b></dt> 
<dd>Use an event scheduler of type <i>type</i> in the simulations. <i>type</i> is one of List, Heap, Calendar, RealTime. The List scheduler is the default. A Heap scheduler uses a heap for event queueing. A Calendar scheduler uses a calendar queue to keep track of events. RealTime scheduler is used in emulation mode when the simulator interacts with an external agent.</dd> 
<dt><b>$ns at</b><i> time procedure</i><b></b></dt> 
<dd>Evaluate <i>procedure</i> at simulation time <i>time.</i> The procedure could be a globally accessible function (proc) or an object method (instproc). This command can be used to start and stop sources, dynamically reconfigure the simulator, dump statistics at specified intervals, etc. Returns an event id.</dd> 
<dt><b>$ns cancel </b><i>eid</i><b></b></dt> 
<dd>Remove the event specified by the event id <i>eid</i> from the event queue.</dd> 
<dt><b>$ns now</b></dt> 
<dd>Return the current simulation time.</dd> 
<dt><b>$ns gen-map</b></dt> 
<dd>Walks through the simulation topology and lists all the objects that have been created and the way they are hooked up to each other. This is useful to debug simulation scripts.</dd> 
<dt><b>ns-version</b></dt> 
<dd>Return a string identifying the version of ns currently running. This method is executed in the global context by the interpreter.</dd> 
<dt><b>ns-random</b><i> [ seed ]</i><b></b></dt> 
<dd>If <i>seed</i> is not present, return a pseudo-random integer between 0 and 2^31-1. Otherwise, seed the pseudo-random number generator with <i>seed</i> and return the seed used. If <i>seed</i> is 0, choose an initial seed heuristically (which varies on successive invocations). This method is executed in the global context by the interpreter.</dd>
</dl>
<p>Ns has other facilities for random number generation; please see documentation for details [13].</p>
 <h2>OBJECT HIERARCHY</h2>
<p>A brief description of the object hierarchy in <i>ns</i> is presented in this section. This description is not intended to be complete. It has been provided to depict how the methods and configuration parameters associated with the various objects are inherited. For more complete information see &quot;ns notes &amp; documentation&quot; and the automatically generated class library information on the ns web page.</p>
<p>Objects are associated with configuration parameters that can be dynamically set and queried, and state variables that can be queried (usually modified only when the state variables need to be reset for another simulation run).</p>
<p>Configuration parameters represent simulation parameters that are usually fixed during the entire simulation (like a link bandwidth), but can be changed dynamically if desired. State variables represent values that are specific to a given object and that object's implementation.</p>
<p>The following diagram depicts a portion the object hierarchy:</p>
<pre>    Simulator
          MultiSim
    Node
    Link
          SimpleLink
               CBQLink
          DummyLink     
    DelayLink
    Queue
          DropTail
          FQ
          SFQ
          DRR
          RED
          CBQ
          CBQ/WRR
    QueueMonitor
          ED
               Flowmon
               Flow
    rtObject
    RouteLogic
    Agent
          rtProto
               Static
               Session
               DV 
               Direct
          Null
          LossMonitor
          TCP
               FullTcp
               Reno
               Newreno
               Sack1
               Fack
          TCPSink
               DelAck
               Sack1
                   DelAck
          UDP
          RTP
          RTCP
          IVS
               Source
               Receiver
          SRM
          Session
               RTP [how is this diff from Agent/CBR/RTP]
    Appplication 
          FTP
          Telnet
          Traffic
               Expoo
               Pareto
               CBR
               Trace
    Integrator
    Samples</pre>
<p>For a complete, automatically generated, object hierarchy, see the link &quot;class hierarchy&quot; (which points to http://www-sop.inria.fr/rodeo/personnel/Antoine.Clerget/ns/) on the ns web pages. (Thanks to Antoine Clerget for maintaining this!)</p>
<p>For example, any method that is supported by a <i>TCP</i> agent is also supported by a <i>Reno</i> or a <i>Sack1</i> agent. Default configuration parameters are also inherited. For example, <i>$tcp set window_ 20</i> where $tcp is a TCP agent defines the default TCP window size for both <i>TCP</i> and <i>Reno</i> objects.</p>
 <h2>OBJECT METHODS</h2>
<p>The following sections document the methods, configuration parameters and state variables associated with the various objects as well as those to enable Network dynamics, Unicast routing, Multicast routing and Trace and Monitoring support. The object class is specified implicitly by the object variable name in the description. For example, <b>$tcp</b> implies the tcp object class and all of its child classes.</p>
 <h2>NODE OBJECTS</h2>
<p>[NOTE: This section has not been verified to be up-to-date with the release.]</p>
<dl> 
<dt><b>$node id</b></dt> 
<dd>Returns the node id.</dd> 
<dt><b>$node neighbors</b></dt> 
<dd>Returns a list of the neighbour node objects.</dd> 
<dt><b>$node attach </b><i>agent</i><b></b></dt> 
<dd>Attach an agent of type <i>agent</i> to this node.</dd> 
<dt><b>$node detach </b><i>agent</i><b></b></dt> 
<dd>Detach an agent of type <i>agent</i> from this node.</dd> 
<dt><b>$node agent </b><i>port</i><b></b></dt> 
<dd>Return a handle to the agent attached to port <i>port</i> on this node. Returns an empty string if the port is not in use.</dd> 
<dt><b>$node reset</b></dt> 
<dd>Reset all agents attached to this node. This would re-initialize the state variables associated with the various agents at this node.</dd> 
<dt><b>$node rtObject?</b></dt> 
<dd>Returns a handle to rtObject if there exists an instance of the object at that node. Only nodes that take part in a dynamic unicast routing protocol will have this object (see UNICAST ROUTING METHODS and RTOBJECT OBJECTS section).</dd> 
<dt><b>$node join-group </b><i>agent group</i><b></b></dt> 
<dd>Add the agent specified by the object handle <i>agent</i> to the multicast host group identified by the address <i>group.</i> This causes the group membership protocol to arrange for the appropriate multicast traffic to reach this agent. Multicast group address should be in the range 0x8000 - 0xFFFF.</dd> 
<dt><b>$node allocaddr</b></dt> 
<dd>Returns multicast group address in ascending order on each invocation starting from 0x8000 and ending at 0xFFFF.</dd> 
<dt><b>$node shape </b><i>shape</i><b></b></dt> 
<dd>Set the shape of the node to &quot;<i>shape</i>&quot;. When called before the simulator starts to run, it changes the default shape of the node in the nam trace file. The default shape of a node is &quot;&quot;&quot;circle&quot;&quot;&quot;</dd> 
<dt><b>$node color </b><i>color</i><b></b></dt> 
<dd>Set the color of the node to <i>color</i>. It can be called anytime to change the current color of the node in nam trace file, if there is one.</dd> 
<dt><b>$node get-attribute </b><i>name</i><b></b></dt> 
<dd>Get the specified attribute <i>name</i> of the node. Currently a Node object has two attributes: <i>COLOR</i> and <i>SHAPE</i>. Note: these letters must be capital.</dd> 
<dt><b>$node add-mark </b><i>name color shape</i><b></b></dt> 
<dd>Add a mark (in nam trace file) with <i>color</i> and <i>shape</i> around the node. The shape can be &quot;&quot;&quot;circle&quot;&quot;&quot;, &quot;&quot;&quot;hexagon&quot;&quot;&quot; and &quot;&quot;&quot;square&quot;&quot;&quot; (case sensitive). The added mark will be identified by <i>name</i>.</dd> 
<dt><b>$node delete-mark </b><i>name</i><b></b></dt> 
<dd>Delete the mark with <i>name</i> in the given node.  </dd>
</dl>
<p>There are no state variables or configuration parameters specific to the node class.</p>
 <h2>LINK OBJECTS</h2>
<p>[NOTE: This section has not been verified to be up-to-date with the release.]</p>
<dl> 
<dt><b>$link trace-dynamics </b><i>ns fileID</i><b></b></dt> 
<dd>Trace the dynamics of this link and write the output to <i>fileID</i> filehandle. <i>ns</i> is an instance of the Simulator or MultiSim object that was created to invoke the simulation (see TRACE AND MONITORING METHODS section for the output trace format).</dd> 
<dt><b>$link trace-callback </b><i>ns cmd</i><b></b></dt> 
<dd>Trace all packets on the link with the callback <i>cmd</i>. Cmd is invoked for each trace event (enqueue, dequeue, drop) with the text that would be logged as parameters. (See the description of the log file for this information.) A demo of trace callbacks is in the program tcl/ex/callback_demo.tcl in the distribution.</dd> 
<dt><b>$link color </b><i>color</i><b></b></dt> 
<dd>Set the color of the Link object. It can be called anytime to change the current color of the link in nam trace file, if there is one.</dd> 
<dt><b>$link get-attribute </b><i>name</i><b></b></dt> 
<dd>Get the specified attribute <i>name</i> of the Link. Currently a Link object has three attributes: <i>COLOR</i>, <i>ORIENTATION</i>, and <i>QUEUE_POS</i>.</dd>
</dl>
<p>Currently the following two functions should not be directly called. Use <b>$ns duplex-link-op</b> instead. Refer to the corresponding section in this man page.</p>
<dl> 
<dt><b>$link orient </b><i>ori</i><b></b></dt> 
<dd>Set the orientation of the link to <i>ori</i>. When called before the simulator starts to run, it changes the default orientation of the link in nam trace file, if there is one. If orientation is unspecified for any link(s), nam will use automatic layout. The default orientation of a Link object is unspecified.</dd> 
<dt><b>$link queuePos </b><i>pos</i><b></b></dt> 
<dd>Set the queue position of the link to <i>pos</i>. When called before the simulator starts to run, it changes the default queue placement of the simplex link in nam trace file, if there is one. <i>pos</i> specifies the angle between the horizontal line and the line along which queued packets will be displayed.  </dd>
</dl> <h2>SIMPLELINK OBJECTS</h2>
<p>[NOTE: This section has not been verified to be up-to-date with the release.]</p>
<dl> 
<dt><b>$link cost </b><i>cost-val</i><b></b></dt> 
<dd>Make <i>cost-val</i> the cost of this link.</dd> 
<dt><b>$link cost?</b></dt> 
<dd>Return the cost of this link.</dd>
</dl>
<p>Any configuration parameters or state variables?</p>
 <h2>DELAYLINK OBJECTS</h2>
<p>[NOTE: This section has not been verified to be up-to-date with the release.] The DelayLink Objects determine the amount of time required for a packet to traverse a link. This is defined to be size/bw + delay where size is the packet size, bw is the link bandwidth and delay is the link propagation delay. There are no methods or state variables associated with this object.</p>
<p><b>Configuration Parameters <b></b></b></p> <dl> 
<dt><i>bandwidth_</i></dt> 
<dd>Link bandwidth in bits per second.</dd> 
<dt><i>delay_</i></dt> 
<dd>Link propagation delay in seconds.</dd>
</dl>
<p>There are no state variables associated with this object.</p>
 <h2>NETWORK DYNAMICS METHODS</h2>
<p>This section describes methods to make the links and nodes in the topology go up and down according to various distributions. A dynamic routing protocol should generally be used whenever a simulation is to be done with network dynamics. Note that a static topology model is the default in ns.</p>
<dl> 
<dt><b>$ns rtmodel </b><i>model model-params node1 [node2]</i><b></b></dt> 
<dd>Make the link between <i>node1</i> and <i>node2</i> change between up and down states according to the model <i>model.</i> In case only <i>node1</i> is specified all the links incident on the node would be brought up and down according to the specified <i>model.</i> <i>model-params</i> contains the parameters required for the relevant model and is to be specified as a list i.e. the parameters are to be enclosed in curly brackets. <i>model</i> can be one of <i>Deterministic,</i> <i>Exponential,</i> <i>Manual,</i> <i>Trace.</i> Returns a handle to a model object corresponding to the specified <i>model.</i> <p>In the Deterministic model <i>model-params</i> is <i>[start-time] up-interval down-interval [finish-time].</i> Starting from <i>start-time</i> the link is made up for <i>up-interval</i> and down for <i>down-interval</i> till <i>finish-time</i> is reached. The default values for start-time, up-interval, down-interval are 0.5s, 2.0s, 1.0s respectively. finish-time defaults to the end of the simulation. The start-time defaults to 0.5s in order to let the routing protocol computation quiesce.</p> <p>If the Exponential model is used <i>model-params</i> is of the form <i>up-interval down-interval</i> where the link up-time is an exponential distribution around the mean <i>up-interval</i> and the link down-time is an exponential distribution around the mean <i>down-interval.</i> Default values for <i>up-interval</i> and <i>down-interval</i> are 10s and 1s respectively.</p> <p>If the Manual distribution is used <i>model-params</i> is <i>at op</i> where <i>at</i> specifies the time at which the operation <i>op</i> should occur. <i>op</i> is one of <i>up, down.</i> The Manual distribution could be specified alternately using the <i>rtmodel-at</i> method described later in the section.</p> <p>If Trace is specified as the <i>model</i> the link/node dynamics is read from a Tracefile. The <i>model-params</i> argument would in this case be the file-handle of the Tracefile that has the dynamics information. The tracefile format is identical to the trace output generated by the trace-dynamics link method (see TRACE AND MONITORING METHODS SECTION).</p>  </dd> 
<dt><b>$ns rtmodel-delete </b><i>model-handle</i><b></b></dt> 
<dd>Delete the instance of the route model specified by <i>model-handle.</i>  </dd> 
<dt><b>$ns rtmodel-at </b><i>at op node1 [node2]</i><b></b></dt> 
<dd>Used to specify the up and down times of the link between nodes <i>node1</i> and <i>node2.</i> If only <i>node1</i> is given all the links incident on <i>node1</i> will be brought up and down. <i>at</i> is the time at which the operation <i>op</i> that can be either <i>up</i> or <i>down</i> is to be performed on the specified link(s).  </dd>
</dl> <h2>QUEUE OBJECTS</h2>
<p>A queue object is a general class of object capable of holding and possibly marking or discarding packets as they travel through the simulated topology.</p>
<p><b>Configuration Parameters <b></b></b></p> <dl> 
<dt><i>limit_</i></dt> 
<dd>The queue size in packets.</dd> 
<dt><i>blocked_</i></dt> 
<dd>Set to false by default, this is true if the queue is blocked (unable to send a packet to its downstream neighbor).</dd> 
<dt><i>unblock_on_resume_</i></dt> 
<dd>Set to true by default, indicates a queue should unblock itself at the time the last packet packet sent has been transmitted (but not necessarily received).  </dd>
</dl> <h2>DROP-TAIL OBJECTS</h2>
<p>Drop-tail objects are a subclass of Queue objects that implement simple FIFO queue. There are no methods that are specific to drop-tail objects. The only configuration parameter is <i>drop-front_</i>, which when set to true causes the queue to behave as a drop-from-front queueing discipline. This variable is set to false by default.</p>
 <h2>FQ OBJECTS</h2>
<p>FQ objects are a subclass of Queue objects that implement Fair queuing. There are no methods that are specific to FQ objects.</p>
<p><b>Configuration Parameters <i></i></b></p> <dl> 
<dt><i>secsPerByte_</i></dt> 

</dl>
<p>There are no state variables associated with this object.</p>
 <h2>SFQ OBJECTS</h2>
<p>SFQ objects are a subclass of Queue objects that implement Stochastic Fair queuing. There are no methods that are specific to SFQ objects.</p>
<p><b>Configuration Parameters <i></i></b></p> <dl> 
<dt><i>maxqueue_</i></dt> 
 
<dt><i>buckets_</i></dt> 

</dl>
<p>There are no state variables associated with this object.</p>
 <h2>DRR OBJECTS</h2>
<p>DRR objects are a subclass of Queue objects that implement deficit round robin scheduling. These objects implement deficit round robin scheduling amongst different flows ( A particular flow is one which has packets with the same node and port id OR packets which have the same node id alone). Also unlike other multi-queue objects, this queue object implements a single shared buffer space for its different flows.</p>
<p><b>Configuration Parameters <i></i></b></p> <dl> 
<dt><i>buckets_</i></dt> 
<dd>Indicates the total number of buckets to be used for hashing each of the flows.</dd> 
<dt><i>blimit_</i></dt> 
<dd>Indicates the shared buffer size in bytes.</dd> 
<dt><i>quantum_</i></dt> 
<dd>Indicates (in bytes) how much each flow can send during its turn.</dd> 
<dt><i>mask_</i></dt> 
<dd>mask_, when set to 1, means that a particular flow consists of packets having the same node id (and possibly different port ids), otherwise a flow consists of packets having the same node and port ids.   </dd>
</dl> <h2>RED OBJECTS</h2>
<p>RED objects are a subclass of Queue objects that implement random early-detection gateways. The object can be configured to either drop or ``mark'' packets. There are no methods that are specific to RED objects.</p>
<p><b>Configuration Parameters <i></i></b></p> <dl> 
<dt><i>bytes_</i></dt> 
<dd>Set to &quot;true&quot; to enable ``byte-mode'' RED, where the size of arriving packets affect the likelihood of marking (dropping) packets.</dd> 
<dt><i>queue-in-bytes_</i></dt> 
<dd>Set to &quot;true&quot; to measure the average queue size in bytes rather than packets. Enabling this option also causes <i>thresh_</i> and <i>maxthresh_</i> to be automatically scaled by <i>mean_pktsize_</i> (see below).</dd> 
<dt><i>thresh_</i></dt> 
<dd>The minimum threshold for the average queue size in packets.</dd> 
<dt><i>maxthresh_</i></dt> 
<dd>The maximum threshold for the average queue size in packets.</dd> 
<dt><i>mean_pktsize_</i></dt> 
<dd>A rough estimate of the average packet size in bytes. Used in updating the calculated average queue size after an idle period.</dd> 
<dt><i>q_weight_</i></dt> 
<dd>The queue weight, used in the exponential-weighted moving average for calculating the average queue size.</dd> 
<dt><i>wait_</i></dt> 
<dd>Set to true to maintain an interval between dropped packets.</dd> 
<dt><i>linterm_</i></dt> 
<dd>As the average queue size varies between &quot;thresh_&quot; and &quot;maxthresh_&quot;, the packet dropping probability varies between 0 and &quot;1/linterm&quot;.</dd> 
<dt><i>setbit_</i></dt> 
<dd>Set to &quot;true&quot; to mark packets by setting the congestion indication bit in packet headers rather than drop packets.</dd> 
<dt><i>drop-tail_</i></dt> 
<dd>Set to true to use drop-tail rather than random-drop or drop-from-front when the queue overflows or the average queue size exceeds &quot;maxthresh_&quot;. This is the default behavior. For a further explanation of these variables, see [2].</dd> 
<dt><i>drop-rand_</i></dt> 
<dd>Set to true to use random-drop rather than drop-tail or drop-from-front when the queue overflows or the average queue size exceeds &quot;maxthresh_&quot;.</dd> 
<dt><i>drop-front_</i></dt> 
<dd>Set to true to use drop-from-front rather than drop-tail or random drop when the queue overflows or the average queue size exceeds &quot;maxthresh_&quot;.</dd> 
<dt><i>ns1-compat_</i></dt> 
<dd>Set to true to avoid resetting the count since the last packet drop, after a forced packet is dropped. This gives compatibility with previous behavior of RED. The default is set to false.</dd> 
<dt>entle_<i></i></dt> 
<dd>Set to true to increase the packet drop rate slowly from max_p to 1 as the average queue size ranges from maxthresh to twice maxthresh. The default is set to false, and max_p increases abruptly from max_p to 1 when the average queue size exceeds maxthresh.</dd>
</dl>
<p><b>State Variables</b></p>
<p>None of the state variables of the RED implementation are accessible.</p>
 <h2>CBQ OBJECTS</h2>
<p>CBQ objects are a subclass of Queue objects that implement class-based queueing.</p>
<dl> 
<dt><b>$cbq insert $class</b></dt> 
<dd>Insert traffic class <i>class</i> into the link-sharing structure associated with link object <i>cbq.</i></dd> 
<dt><b>$cbq bind $cbqclass $id1 [$id2]</b></dt> 
<dd>Cause packets containing flow id <i>$id1</i> (or those in the range <i>$id1</i> to <i>$id2</i> inclusive) to be associated with the traffic class <i>$cbqclass.</i></dd> 
<dt><b>$cbq algorithm $alg</b></dt> 
<dd>Select the CBQ internal algorithm. <i>$alg</i> may be set to one of: &quot;ancestor-only&quot;, &quot;top-level&quot;, or &quot;formal&quot;.</dd>
</dl> <h2>CBQ/WRR OBJECTS</h2>
<p>CBQ/WRR objects are a subclass of CBQ objects that implement weighted round-robin scheduling among classes of the same priority level. In contrast, CBQ objects implement packet-by-packet round-robin scheduling among classes of the same priority level.</p>
<p><b>Configuration Parameters <b></b></b></p> <dl> 
<dt><i>maxpkt_</i></dt> 
<dd>The maximum size of a packet in bytes. This is used only by CBQ/WRR objects in computing maximum bandwidth allocations for the weighted round-robin scheduler.  </dd>
</dl> <h2>CBQCLASS OBJECTS</h2>
<p>CBQClass objects implement the traffic classes associated with CBQ objects.</p>
<dl> 
<dt><b>$cbqclass setparams </b><i>parent okborrow allot maxidle prio level extradelay</i><b></b></dt> 
<dd>Sets several of the configuration parameters for the CBQ traffic class (see below).</dd> 
<dt><b>$cbqclass parent [$cbqcl|none]</b></dt> 
<dd>specify the parent of this class in the link-sharing tree. The parent may be specified as ``none'' to indicate this class is a root.</dd> 
<dt><b>$cbqclass newallot $a</b></dt> 
<dd>Change the link allocation of this class to the specified amount (in range 0.0 to 1.0). Note that only the specified class is affected.</dd> 
<dt><b>$cbqclass install-queue $q</b></dt> 
<dd>Install a Queue object into the compound CBQ or CBQ/WRR link structure. When a CBQ object is initially created, it includes no internal queue (only a packet classifier and scheduler).</dd>
</dl>
<p><b>Configuration Parameters <b></b></b></p> <dl> 
<dt><b>okborrow_</b></dt> 
<dd>is a boolean indicating the class is permitted to borrow bandwidth from its parent.</dd> 
<dt><b>allot_</b></dt> 
<dd>is the maximum fraction of link bandwidth allocated to the class expressed as a real number between 0.0 and 1.0.</dd> 
<dt><b>maxidle_</b></dt> 
<dd>is the maximum amount of time a class may be required to have its packets queued before they are permitted to be forwarded</dd> 
<dt><b>priority_</b></dt> 
<dd>is the class' priority level with respect to other classes. This value may range from 0 to 10, and more than one class may exist at the same priority. Priority 0 is the highest priority.</dd> 
<dt><b>level_</b></dt> 
<dd>is the level of this class in the link-sharing tree. Leaf nodes in the tree are considered to be at level 1; their parents are at level 2, etc.</dd> 
<dt><b>extradelay_</b></dt> 
<dd>increase the delay experienced by a delayed class by the specified number of seconds.  </dd>
</dl> <h2>QUEUEMONITOR Objects</h2>
<p>QueueMonitor Objects are used to monitor a set of packet and byte arrival, departure and drop counters. It also includes support for aggregate statistics such as average queue size, etc. [see TRACE AND MONITORING METHODS].</p>
<dl> 
<dt><b>$queuemonitor reset</b></dt> 
<dd>reset all the cumulative counters described below (arrivals, departures, and drops) to zero. Also, reset the integrators and delay sampler, if defined.</dd> 
<dt><b>$queuemonitor set-delay-samples </b><i>delaySamp_</i><b></b></dt> 
<dd>Set up the Samples object <i>delaySamp_</i> to record statistics about queue delays. <i>delaySamp_</i> is a handle to a Samples object i.e the Samples object should have already been created.</dd> 
<dt><b>$queuemonitor get-bytes-integrator</b></dt> 
<dd>Returns an Integrator object that can be used to find the integral of the queue size in bytes. (see Integrator Objects section).</dd> 
<dt><b>$queuemonitor get-pkts-integrator </b></dt> 
<dd>Returns an Integrator object that can be used to find the integral of the queue size in packets. (see Integrator Objects section).</dd> 
<dt><b>$queuemonitor get-delay-samples</b></dt> 
<dd>Returns a Samples object <i>delaySamp_</i> to record statistics about queue delays (see Samples Objects section).</dd>
</dl>
<p>There are no configuration parameters specific to this object.</p>
<p><b>State Variables</b></p>
 <dl> 
<dt><i>size_</i></dt> 
<dd>Instantaneous queue size in bytes.</dd> 
<dt><i>pkts_</i></dt> 
<dd>Instantaneous queue size in packets.</dd> 
<dt><i>parrivals_</i></dt> 
<dd>Running total of packets that have arrived.</dd> 
<dt><i>barrivals_</i></dt> 
<dd>Running total of bytes contained in packets that have arrived.</dd> 
<dt><i>pdepartures_</i></dt> 
<dd>Running total of packets that have departed (not dropped).</dd> 
<dt><i>bdepartures_</i></dt> 
<dd>Running total of bytes contained in packets that have departed (not dropped).</dd> 
<dt><i>pdrops_</i></dt> 
<dd>Total number of packets dropped.</dd> 
<dt><i>bdrops_</i></dt> 
<dd>Total number of bytes dropped.</dd> 
<dt><i>bytesInt_</i></dt> 
<dd>Integrator object that computes the integral of the queue size in bytes. The <i>sum_</i> variable of this object has the running sum (integral) of the queue size in bytes.</dd> 
<dt><i>pktsInt_</i></dt> 
<dd>Integrator object that computes the integral of the queue size in packets. The <i>sum_</i> variable of this object has the running sum (integral) of the queue size in packets.</dd>
</dl>  <h2>QUEUEMONITOR/ED Objects</h2>
<p>This derived object is capable of differentiating regular packet drops from <i>early</i> drops. Some queues distinguish regular drops (e.g. drops due to buffer exhaustion) from other drops (e.g. random drops in RED queues). Under some circumstances, it is useful to distinguish these two types of drops.</p>
<p><b>State Variables</b></p>
 <dl> 
<dt><i>epdrops_</i></dt> 
<dd>The number of packets that have been dropped ``early''.</dd> 
<dt><i>ebdrops_</i></dt> 
<dd>The number of bytes comprising packets that have been dropped ``early''</dd>
</dl> <p><b>Note:</b> because this class is a subclass of QueueMonitor, objects of this type also have fields such as pdrops_<b> and</b> <b>bdrops_</b>. These fields describe the <i>total</i> number of dropped packets and bytes, including both early and non-early drops.</p>
 <h2>QUEUEMONITOR/ED/FLOWMON Objects</h2>
<p>These objects may be used in the place of a conventional QueueMonitor object when wishing to collect per-flow counts and statistics in addition to the aggregate counts and statistics provided by the basic QueueMonitor.</p>
<dl> 
<dt><b>$fmon classifier [$cl]</b></dt> 
<dd>insert (read) the specified classifier into (from) the flow monitor object. This is used to map incoming packets to which flows they are associated with.</dd> 
<dt><b>$fmon dump</b></dt> 
<dd>Dump the current per-flow counters and statistics to the I/O channel specified in a previous attach<b> operation.</b></dd> 
<dt><b>$fmon flows</b></dt> 
<dd>Return a character string containing the names of all flow objects known by this flow monitor. Each of these objects are of type QueueMonitor/ED/Flow.</dd> 
<dt><b>$fmon attach $chan</b></dt> 
<dd>Attach a tcl I/O channel to the flow monitor. Flow statistics are written to the channel when the dump<b> operation is executed.</b></dd>
</dl>
<p><b>Configuration Parameters</b></p> <dl> 
<dt><b>enable_in_</b></dt> 
<dd>Set to true by default, indicates that per-flow arrival state should be kept by the flow monitor. If set to false, only the aggregate arrival information is kept.</dd> 
<dt><b>enable_out_</b></dt> 
<dd>Set to true by default, indicates that per-flow departure state should be kept by the flow monitor. If set to false, only the aggregate departure information is kept.</dd> 
<dt><b>enable_drop_</b></dt> 
<dd>Set to true by default, indicates that per-flow drop state should be kept by the flow monitor. If set to false, only the aggregate drop information is kept.</dd> 
<dt><b>enable_edrop_</b></dt> 
<dd>Set to true by default, indicates that per-flow early drop state should be kept by the flow monitor. If set to false, only the aggregate early drop information is kept.  </dd>
</dl> <h2>QUEUEMONITOR/ED/FLOW Objects</h2>
<p>These objects contain per-flow counts and statistics managed by a QUEUEMONITOR/ED/FLOWMON object. They are generally created in an OTcl callback procedure when a flow monitor is given a packet it cannot map on to a known flow. Note that the flow monitor's classifier is responsible for mapping packets to flows in some arbitrary way. Thus, depending on the type of classifier used, not all of the state variables may be relevant (e.g. one may classify packets based only on flow id, in which case the source and destination addresses may not be significant).</p>
<p><b>State Variables</b></p> <dl> 
<dt><b>src_</b></dt> 
<dd>The source address of packets belonging to this flow.</dd> 
<dt><b>dst_</b></dt> 
<dd>The destination address of packets belonging to this flow.</dd> 
<dt><b>flowid_</b></dt> 
<dd>The flow id of packets belonging to this flow.  </dd>
</dl> <h2>UNICAST ROUTING METHODS</h2>
<p>A dynamic unicast routing protocol can be specified to run on a subset of nodes in the topology. Note that a dynamic routing protocol should be generally used whenever a simulation is done with network dynamics.</p>
<dl> 
<dt><b>$ns rtproto </b><i>proto node-list</i><b></b></dt> 
<dd>Specifies the dynamic unicast routing protocol <i>proto</i> to be run on the nodes specified by <i>node-list.</i> Currently <i>proto</i> can be one of Static, Session, DV. Static routing is the default. Session implies that the unicast routes over the entire topology are instantaneously recomputed whenever a link goes up or down. DV implies that a simple distance vector routing protocol is to be simulated. <i>node-list</i> defaults to all the nodes in the topology.</dd> 
<dt><b>$ns compute-routes</b></dt> 
<dd>Compute routes between all the nodes in the topology. This can be used if static routing is done and the routes have to be recomputed as the state of a link has changed. Note that Session routing (see <i>rtproto</i> method above) will recompute routes automatically whenever the state of any link in the topology changes.</dd> 
<dt><b>$ns get-routelogic</b></dt> 
<dd>Returns an handle to a RouteLogic object that has methods for route table lookup etc.  </dd>
</dl> <h2>ROUTELOGIC OBJECTS</h2>
<dl> 
<dt><b>$routelogic lookup </b><i>srcid destid</i><b></b></dt> 
<dd>Returns the id of the node that is the next hop from the node with id <i>srcid</i> to the node with id <i>destid.</i></dd> 
<dt><b>$routelogic dump </b><i>nodeid</i><b></b></dt> 
<dd>Dump the routing tables of all nodes whose id is less than <i>nodeid.</i> Node ids are typically assigned to nodes in ascending fashion starting from 0 by their order of creation.  </dd>
</dl> <h2>RTOBJECT OBJECTS</h2>
<p>Every node that takes part in a dynamic unicast routing protocol will have an instance of rtObject (see NODE OBJECTS section for the method to get an handle to this object at a particular node). Note that nodes will not have an instance of this object if Session routing is done as a detailed routing protocol is not being simulated in this case.</p>
<dl> 
<dt><b>$rtobject dump-routes </b><i>fileID</i><b></b></dt> 
<dd>Dump the routing table to the output channel specified by <i>fileID.</i> <i>fileID</i> must be a file handle returned by the Tcl <i>open</i> command and it must have been opened for writing.</dd> 
<dt><b>$rtobject rtProto? </b><i>proto</i><b></b></dt> 
<dd>Returns a handle to the routing protocol agent specified by <i>proto</i> if it exists at that node. Returns an empty string otherwise.</dd> 
<dt><b>$rtobject nextHop? </b><i>destID</i><b></b></dt> 
<dd>Returns the id of the node that is the next hop to the destination specified by the node id, <i>destID.</i></dd> 
<dt><b>$rtobject rtpref? </b><i>destID</i><b></b></dt> 
 
<dt><b>$rtobject metric? </b><i>destID</i><b></b></dt> 

</dl> <h2>MULTICAST ROUTING METHODS</h2>
<p>Multicast routing is enabled by setting Simulator EnableMcast_ variable to 1 at the beginning of the simulation. Note that this variable must be set before any node, link or agent objects are created in the simulation. Also links must have been created with interface labels (see simplex-link and duplex-link methods in NS COMMANDS section).</p>
<dl> 
<dt><b>$ns mrtproto </b><i>proto node-list</i><b></b></dt> 
<dd>Specifies the multicast routing protocol <i>proto</i> to be run on the nodes specified by <i>node-list.</i> Currently <i>proto</i> can be one of CtrMcast, DM, detailedDM, dynamicDM, pimDM. <i>node-list</i> defaults to all the nodes in the topology. Returns an handle to a protocol-specific object that has methods, configuration parameters specific to that protocol. Note that currently CtrMcastComp object is returned if CtrMcast is used but a null string is returned if DM, detailedDM, dynamicDM or pimDM are used. <p>If proto is 'CtrMcast' a Rendezvous Point (RP) rooted shared tree is built for a multicast group. The actual sending of prune, join messages etc. to set up state at the nodes is not simulated. A centralized computation agent is used to compute the fowarding trees and set up multicast forwarding state, (*,G) at the relevant nodes as new receivers join a group. Data packets from the senders to a group are unicast to the RP. Methods are provided in the CtrMcastComp object (see CTRMCASTCOMP OBJECTS section) that is returned by mrtproto to switch to source-specific trees, choose some nodes as candidate RPs etc. When a node/link on a multicast distribution tree goes down, the tree is instanteously recomputed.</p> <p>If proto is 'DM' DVMRP-like dense mode is simulated. Parent-child lists are used to reduce the number of links over which the data packets are broadcast. Prune messages are sent by nodes to remove branches from the multicast forwarding tree that do not lead to any group members. The prune timeout value is 0.5s by default (see DM OBJECTS section to change the default). This does not adapt to network changes. There is also currently no support for proper functioning in topologies with LANs.</p> <p>If proto is 'detailedDM' a dense mode protocol based on Protocol Independent Multicast - Dense Mode (PIM-DM) is simulated. This is currently the most complete version of the dense mode protocol in the simulator and is recommended for use over the other dense mode protocols. It adapts to network dynamics and functions correctly in topologies with LANs (where LANs are created using the multi-link-of-interfaces method - see NS COMMANDS). In case there are multiple potential forwarders for a LAN, the node with the highest id is chosen as the forwarder (this is done through the Assert mechanism). The default values for the prune timeout, interface deletion timeout (used for LANs) and graft retransmission timeout are 0.5s, 0.1s and 0.05s respectively. (see Prune/Iface/Timer, Deletion/Iface/Timer and GraftRtx/Timer objects respectively to change the default values and for more information about the timers).</p> <p>If proto is 'dynamicDM' DVMRP-like dense mode protocol that adapts to network changes is simulated. 'Poison-reverse' information (i.e. the information that a particular neighbouring node uses this node to reach a particular network) is read from the routing tables of neighbouring nodes in order to adapt to network dynamics (DVMRP runs its own unicast routing protocol that exchanges this information). The current implementation does not support proper functioning in topologies with LANs. The prune timeout value is 0.5s by default (see DM OBJECTS section to change the default).</p> <p>If proto is 'pimDM' Protocol Independent Multicast - Dense mode is simulated. In this case the data packets are broadcast over all the outgoing links except the incoming link. Prune messages are sent by nodes to remove the branches of the multicast forwarding tree that do not lead to any group members. The current implementation does not adapt to network dynamics and does not support proper functioning in topologies with LANs. The prune timeout value is 0.5s by default (see DM OBJECTS section to change the default).</p>  </dd>
</dl> <h2>CTRMCASTCOMP OBJECTS</h2>
<p>A handle to the CtrMcastComp object is returned when the protocol is specified as 'CtrMcast' in mrtproto.</p>
<dl> 
<dt><b>$ctrmcastcomp switch-treetype </b><i>group-addr</i><b></b></dt> 
<dd>Switch from the Rendezvous Point rooted shared tree to source-specific trees for the group specified by <i>group-addr.</i> Note that this method cannot be used to switch from source-specific trees back to a shared tree for a multicast group.</dd> 
<dt><b>$ctrmcastcomp set_c_rp </b><i>node-list</i><b></b></dt> 
<dd>Make all the nodes specified in <i>node-list</i> as candidate RPs and change the state of all the other nodes to not be candidate RPs. Note that all nodes are candidate RPs by default. Currently the node with the highest node id serves as the RP for all multicast groups. This method should be invoked before any source starts sending packets to the group or any receiver joins the group.</dd> 
<dt><b>$ctrmcastcomp get_rp </b><i>node group</i><b></b></dt> 
<dd>Returns the RP for the group as seen by the node <i>node</i> for the multicast group with address <i>group-addr.</i> Note that different nodes may see different RPs for the group if the network is partitioned as the nodes might be in different partitions.  </dd>
</dl> <h2>DM OBJECTS</h2>
<p>DM Objects implement DVMRP style densemode multicast where parent-child lists are used to reduce the number of links over which initial data packets are broadcast. There are no methods or state variables specific to this object.</p>
<p><b>Configuration parameters <b></b></b></p> <dl> 
<dt><i>PruneTimeout</i></dt> 

</dl>
<p>Timeout value for the prune state at nodes.</p>
 <h2>PRUNE/IFACE/TIMER OBJECTS</h2>
<p>The Prune/Iface/Timer objects are used to implement the prune timer for detailedDM. There are no methods or state variables specific to this object.</p>
<p><b>Configuration parameters <i></i></b></p> <dl> 
<dt><i>timeout</i></dt> 

</dl>
<p>Timeout value for the prune state at nodes.</p>
 <h2>DELETION/IFACE/TIMER OBJECTS</h2>
<p>The Deletion/Iface/Timer objects are used to implement the interface deletion timer that are required for correct functioning at nodes that are part of LANs. If a node has a LAN as its incoming interface for packets from a certain source and it does not have any downstream members it sends out a prune message onto the LAN. Any node that has the LAN as its incoming interface for the same source and has downstream members on hearing the prune message sent on the LAN. will send a join message onto the LAN. When the node that is acting as the forwarder for the LAN hears the prune message from the LAN, it does not immediately prune off the LAN as its outgoing interface. Instead it starts an interface deletion timer for the outgoing interface. The forwarder will remove the LAN as its outgoing interface only if it does not receive any join messages from the LAN before its deletion timer expires. There are no methods or state variables specific to this object.</p>
<p><b>Configuration parameters <i></i></b></p> <dl> 
<dt><i>timeout</i></dt> 

</dl>
<p>Timeout value for the interface deletion timer.</p>
 <h2>GRAFTRTX/TIMER OBJECTS</h2>
<p>The GraftRtx/Timer objects are used to implement the graft retransmission timer at nodes. This is to ensure the reliability of grafts sent upstream by a node.</p>
<p><b>Configuration parameters <i></i></b></p> <dl> 
<dt><i>timeout</i></dt> 

</dl>
<p>Timeout value for the graft retransmission timer.</p>
 <h2>AGENT OBJECTS</h2>
<p>[NOTE: This section has not been verified to be up-to-date with the release.]</p>
<dl> 
<dt><b>$agent port</b></dt> 
<dd>Return the transport-level port of the agent. Ports are used to identify agents within a node.</dd> 
<dt><b>$agent dst-addr</b></dt> 
<dd>Return the address of the destination node this agent is connected to.</dd> 
<dt><b>$agent dst-port</b></dt> 
<dd>Return the port at the destination node that this agent is connected to.</dd> 
<dt><b>$agent attach-source </b><i>type</i><b></b></dt> 
<dd>Install a data source of type <i>type</i> in this agent. <i>type</i> is one of FTP or bursty[???]. See the corresponding object methods for information on configuration parameters. Returns a handle to the source object.</dd> 
<dt><b>$agent attach-traffic </b><i>traffic-object</i><b></b></dt> 
<dd>Attach <i>traffic-object</i> to this agent <i>traffic-object</i> is an instance of Traffic/Expoo, Traffic/Pareto or Traffic/Trace. Traffic/Expoo generates traffic based on an Exponential On/Off distribution. Traffic/Pareto generates traffic based on a Pareto On/Off distribution. Traffic/Trace generates traffic from a trace file. The relevant configuration parameters for each of the above objects can be found in the TRAFFIC METHODS section.</dd> 
<dt><b>$agent connect</b><i> addr port</i><b></b></dt> 
<dd>Connect this agent to the agent identified by the address <i>addr</i> and port <i>port.</i> This causes packets transmitted from this agent to contain the address and port indicated, so that such packets are routed to the intended agent. The two agents must be compatible (e.g., a tcp-source/tcp-sink pair as opposed a cbr/tcp-sink pair). Otherwise, the results of the simulation are unpredictable.</dd>
</dl>
<p><b>Configuration Parameters <b></b></b></p> <dl> 
<dt><i>dst_</i></dt> 
<dd>Address of destination that the agent is connected to. Currently 32 bits with the higher 24 bits the destination node ID and the lower 8 bits being the port number.</dd>
</dl>
<p>There are no state variables specific to the generic agent class.</p>  <h2>NULL OBJECTS</h2>
<p>[NOTE: This section has not been verified to be up-to-date with the release.] Null objects are a subclass of agent objects that implement a traffic sink. They inherit all of the generic agent object functionality. There are no methods, configuration parameters or state variables specific to this object.</p>
 <h2>LOSSMONITOR OBJECTS</h2>
<p>[NOTE: This section has not been verified to be up-to-date with the release.] LossMonitor objects are a subclass of agent objects that implement a traffic sink which also maintains some statistics about the received data e.g., number of bytes received, number of packets lost etc. They inherit all of the generic agent object functionality.</p>
<dl> 
<dt><b>$lossmonitor clear</b></dt> 
<dd>Resets the expected sequence number to -1.</dd>
</dl>
<p><b>Configuration Parameters <b></b></b></p>

<p>There are no configuration parameters specific to this object.</p>
<p><b>State Variables <b></b></b></p>
 <dl> 
<dt><i>nlost_</i></dt> 
<dd>Number of packets lost.</dd> 
<dt><i>npkts_</i></dt> 
<dd>Number of packets received.</dd> 
<dt><i>bytes_</i></dt> 
<dd>Number of bytes received.</dd> 
<dt><i>lastPktTime_</i></dt> 
<dd>Time at which the last packet was received.</dd> 
<dt><i>expected_</i></dt> 
<dd>The expected sequence number of the next packet.</dd>
</dl>  <h2>TCP OBJECTS</h2>
<p>TCP objects are a subclass of agent objects that implement the BSD Tahoe TCP transport protocol as described in [7]. They inherit all of the generic agent functionality.</p>
<p>To trace TCP parameters, mark each parameter with ``$tcp trace window_'' and then send the output to a trace file with ``$tcp attach [open trace.tr w]''.</p>
<p>Tcp segments can be sent with the advance and advanaceby commands. When all data is sent, the done method will be invoked (which can be overridden in OTcl).</p>
<dl> 
<dt><b>$tcp advance n</b></dt> 
<dd>Send up to the nth packets.</dd> 
<dt><b>$tcp advanceby n</b></dt> 
<dd>Send n more packets.</dd> 
<dt><b>$tcp done</b></dt> 
<dd>Functional called when all packets (specified by advance/advanceby/maxpkts_) have been sent. Can be overriden on a per-object basis. <p><b>Configuration Parameters <b></b></b></p> </dd>
</dl> <dl> 
<dt><i>window_</i></dt> 
<dd>The upper bound on the advertised window for the TCP connection (in packets).</dd> 
<dt><i>maxcwnd_</i></dt> 
<dd>The upper bound on the congestion window for the TCP connection. Set to zero to ignore. (This is the default.) Measured in packets.</dd> 
<dt><i>windowInit_</i></dt> 
<dd>The initial size of the congestion window on slow-start. (in packets).</dd> 
<dt><i>wnd_init_option_</i></dt> 
<dd>The algorithm used for determining the initial size of the congestion window. Set to 1 for a static algorithm using the value in <i>windowInit_</i>. Set to 2 for a dynamic algorithm using a function of <i>packetSize_</i>.</dd> 
<dt><i>syn_</i></dt> 
<dd>Set to true to model the initial SYN/ACK exchange in one-way TCP. Set to false as default.</dd> 
<dt><i>delay_growth_</i></dt> 
<dd>Set to true to delay the initial congestion window until after one packet has been sent and acked. Set to false as default.</dd> 
<dt><i>windowOption_</i></dt> 
<dd>The algorithm to use for managing the congestion window in linear phase. The standard algorithm is 1 (the default). Other experimental algorithms are documented in the source code.</dd> 
<dt><i>windowThresh_</i></dt> 
<dd>Gain constant to exponential averaging filter used to compute <i>awnd</i> (see below). For investigations of different window-increase algorithms.</dd> 
<dt><i>overhead_</i></dt> 
<dd>The range (in seconds) of a uniform random variable used to delay each output packet. The idea is to insert random delays at the source in order to avoid phase effects, when desired [4]. This has only been implemented for the Tahoe (&quot;tcp&quot;) version of tcp, not for tcp-reno. This is not intended to be a realistic model of CPU processing overhead.</dd> 
<dt><i>ecn_</i></dt> 
<dd>Set to true to use explicit congestion notification in addition to packet drops to signal congestion. This allows a Fast Retransmit after a quench() due to an ECN (explicit congestion notification) bit.</dd> 
<dt><i>packetSize_</i></dt> 
<dd>The size in bytes to use for all packets from this source.</dd> 
<dt><i>tcpip_base_hdr_size_</i></dt> 
<dd>The size in bytes of the base TCP/IP header.</dd> 
<dt><i>tcpTick_</i></dt> 
<dd>The TCP clock granularity for measuring roundtrip times. Note that it is set by default to the non-standard value of 100ms. Measured in seconds.</dd> 
<dt><i>bugFix_</i></dt> 
<dd>Set to true to remove a bug when multiple fast retransmits are allowed for packets dropped in a single window of data.</dd> 
<dt><i>maxburst_</i></dt> 
<dd>Set to zero to ignore. Otherwise, the maximum number of packets that the source can send in response to a single incoming ACK.</dd> 
<dt><i>slow_start_restart_</i></dt> 
<dd>Boolean; set to 1 to slow-start after the connection goes idle. On by default.</dd> 
<dt><i>srtt_init_</i></dt> 
<dd>Initial value for the smoothed roundtrip time estimate. Default is 0 seconds.</dd> 
<dt><i>t_rttvar_</i></dt> 
<dd>Initial value for the variance in roundtrip time. Default is 3 seconds.</dd> 
<dt><i>rtxcur_init_</i></dt> 
<dd>Initial value for the retransmit value. Default is 6 seconds.</dd> 
<dt><i>T_SRTT_BITS</i></dt> 
<dd>Exponent of weight for updating the smoothed round-trip time t_srtt_. Default is 3, for a weight of 1/2^T_SRTT_BITS or 1/8.</dd> 
<dt><i>T_RTTVAR_BITS</i></dt> 
<dd>Exponent of weight for updating variance in round-trip time, t_rttvar_. Default is 2, for a weight of 1/2^T_RTTVAR_BITS or 1/4.</dd> 
<dt><i>rttvar_exp_</i></dt> 
<dd>Exponent of multiple of the mean deviation in calculating the current retransmit value t_rtxcur_. Default is 2, for a multiple of 2^rttvar_exp_ or 4.</dd>
</dl> <p><b>Defined Constants</b></p> <dl> 
<dt><i>MWS</i></dt> 
<dd>The Maximum Window Size in packets for a TCP connection. MWS determines the size of an array in tcp-sink.cc. The default for MWS is 1024 packets. For Tahoe TCP, the &quot;window&quot; parameter, representing the receiver's advertised window, should be less than MWS-1. For Reno TCP, the &quot;window&quot; parameter should be less than (MWS-1)/2.</dd>
</dl> <p><b>State Variables</b></p> <dl> 
<dt><i>dupacks_</i></dt> 
<dd>Number of duplicate acks seen since any new data was acknowledged.</dd> 
<dt><i>seqno_</i></dt> 
<dd>Highest sequence number for data from data source to TCP.</dd> 
<dt><i>t_seqno_</i></dt> 
<dd>Current transmit sequence number.</dd> 
<dt><i>ack_</i></dt> 
<dd>Highest acknowledgment seen from receiver.</dd> 
<dt><i>cwnd_</i></dt> 
<dd>Current value of the congestion window (in packets).</dd> 
<dt><i>awnd_</i></dt> 
<dd>Current value of a low-pass filtered version of the congestion window. For investigations of different window-increase algorithms.</dd> 
<dt><i>ssthresh_</i></dt> 
<dd>Current value of the slow-start threshold (in packets).</dd> 
<dt><i>rtt_</i></dt> 
<dd>Round-trip time estimate. In seconds (expressed in multiples of tcpTick_).</dd> 
<dt><i>srtt_</i></dt> 
<dd>Smoothed round-trip time estimate. In seconds (in multiples of tcpTick_/8).</dd> 
<dt><i>rttvar_</i></dt> 
<dd>Round-trip time mean deviation estimate.</dd> 
<dt><i>t_rtxcur_</i></dt> 
<dd>Current retransmit value. In seconds.</dd> 
<dt><i>backoff_</i></dt> 
<dd>Round-trip time exponential backoff constant.</dd>
</dl>  <h2>TCP/RENO OBJECTS</h2>
<p>TCP/Reno objects are a subclass of TCP objects that implement the Reno TCP transport protocol as described in [7]. There are no methods, configuration parameters or state variables specific to this object.</p>
 <h2>TCP/NEWRENO OBJECTS</h2>
<p>TCP/Newreno objects are a subclass of TCP objects that implement a modified version of the BSD Reno TCP transport protocol.</p>
<p>There are no methods or state variables specific to this object.</p>
<p><b>Configuration Parameters <i></i></b></p>
 <dl> 
<dt><i>newreno_changes_</i></dt> 
<dd>Set to zero for the default NewReno described in [7]. Set to 1 for additional NewReno algorithms as suggested in [10]; this includes the estimation of the ssthresh parameter during slow-start.</dd>
</dl>  <h2>TCP/VEGAS OBJECTS</h2>
<p>This section of the man page has not yet been written.</p>
 <h2>TCP/SACK1 OBJECTS</h2>
<p>TCP/Sack1 objects are a subclass of TCP objects that implement the BSD Reno TCP transport protocol with Selective Acknowledgement Extensions as described in [7].</p>
<p>They inherit all of the TCP object functionality. There are no methods, configuration parameters or state variables specific to this object.</p>
 <h2>TCP/FACK OBJECTS</h2>
<p>TCP/Fack objects are a subclass of TCP objects that implement the BSD Reno TCP transport protocol with Forward Acknowledgement congestion control.</p>
<p>They inherit all of the TCP object functionality. There are no methods or state variables specific to this object.</p>
<p><b>Configuration Parameters <i></i></b></p>
 <dl> 
<dt><i>ss-div4</i></dt> 
<dd>Overdamping algorithm. Divides ssthresh by 4 (instead of 2) if congestion is detected within 1/2 RTT of slow-start. (1=Enable, 0=Disable)</dd> 
<dt><i>rampdown</i></dt> 
<dd>Rampdown data smoothing algorithm. Slowly reduces congestion window rather than instantly halving it. (1=Enable, 0=Disable)</dd>
</dl>  <h2>TCP/FULLTCP OBJECTS</h2>
<p>This section has not yet been added to the man page. The implementation and the configuration parameters are described in [11].</p>
 <h2>TCPSINK OBJECTS</h2>
<p>TCPSink objects are a subclass of agent objects that implement a receiver for TCP packets. The simulator only implements &quot;one-way&quot; TCP connections, where the TCP source sends data packets and the TCP sink sends ACK packets. TCPSink objects inherit all of the generic agent functionality. There are no methods or state variables specific to the TCPSink object.</p>
<p><b>Configuration Parameters <i></i></b></p>
 <dl> 
<dt><i>packetSize_</i></dt> 
<dd>The size in bytes to use for all acknowledgment packets.</dd> 
<dt><i>maxSackBlocks_</i></dt> 
<dd>The maximum number of blocks of data that can be acknowledged in a SACK option. For a receiver that is also using the time stamp option [RFC 1323], the SACK option specified in RFC 2018 has room to include three SACK blocks. This is only used by the TCPSink/Sack1 subclass. This value may not be increased within any particular TCPSink object after that object has been allocated. (Once a TCPSink object has been allocated, the value of this parameter may be decreased but not increased).</dd>
</dl>  <h2>TCPSINK/DELACK OBJECTS</h2>
<p>DelAck objects are a subclass of TCPSink that implement a delayed-ACK receiver for TCP packets. They inherit all of the TCPSink object functionality. There are no methods or state variables specific to the DelAck object.</p>
<p><b>Configuration Parameters <i></i></b></p>
 <dl> 
<dt><i>interval_</i></dt> 
<dd>The amount of time to delay before generating an acknowledgment for a single packet. If another packet arrives before this time expires, generate an acknowledgment immediately.</dd>
</dl>  <h2>TCPSINK/SACK1 OBJECTS</h2>
<p>TCPSink/Sack1 objects are a subclass of TCPSink that implement a SACK receiver for TCP packets. They inherit all of the TCPSink object functionality. There are no methods, configuration parameters or state variables specific to this object.</p>
 <h2>TCPSINK/SACK1/DELACK OBJECTS</h2>
<p>TCPSink/Sack1/DelAck objects are a subclass of TCPSink/Sack1 that implement a delayed-SACK receiver for TCP packets. They inherit all of the TCPSink/Sack1 object functionality. There are no methods or state variables specific to this object.</p>
<p><b>Configuration Parameters <i></i></b></p>
 <dl> 
<dt><i>interval_</i></dt> 
<dd>The amount of time to delay before generating an acknowledgment for a single packet. If another packet arrives before this time expires, generate an acknowledgment immediately.</dd>
</dl>  <h2>SRM OBJECTS</h2>
<p>SRM objects are a subclass of agent objects that implement the SRM reliable multicast transport protocol. They inherit all of the generic agent functionalities.</p>
<dl> 
<dt><b>$srm traffic-source </b><i>source</i><b></b></dt> 
<dd>Attach a traffic source, e.g., Application/Traffic/CBR, to the SRM agent.</dd> 
<dt><b>$srm start</b></dt> 
<dd>Join the multicast group, start the SRM agent and its attached traffic source.</dd> 
<dt><b>$srm delete</b></dt> 
<dd>Stop the SRM agent, delete all its status and detach the traffic source.</dd> 
<dt><b>$srm trace </b><i>trace-file </i><b></b></dt> 
<dd>Write the traces generated by the SRM agent to <i>trace-file</i>. The traces includes timer settings, request and repair sending and receipts, etc. Two related files that are not built into ns are <i>tcl/mcast/srm-debug.tcl</i> that permits more detailed tracing of the delay computation functions, and <i>tcl/mcast/srm-nam.tcl</i> that separately marks srm control messages from data. The latter is useful to enhance nam visualisation.</dd> 
<dt><b>$srm log </b><i>log-file </i><b></b></dt> 
<dd>Write the recovery statistics during each request or repair to <i>log-file</i>. The statistics include start time, duration, message id, total number of duplicate requests and repairs.</dd> 
<dt><b>$srm distance? </b><i>node </i><b></b></dt> 
<dd>Return the distance estimate to <i>node</i> in this SRM agent.</dd> 
<dt><b>$srm distances? </b><i>node </i><b></b></dt> 
<dd>Returns a list of &lt;group member, distance&gt; tuples of the distances to all group members that this node is aware of. The group member is identified as the address of the remote agent. The first tuple is this agent's token. The list can be directly loaded into a Tcl array.</dd>
</dl>
<p><b>Configuration Parameters <b></b></b></p> <dl> 
<dt><i>packetSize_</i></dt> 
<dd>The data packet size in bytes that will be used for repair messages. The default value is 1024.</dd> 
<dt><i>requestFunction_</i></dt> 
<dd>The algorithm used to produce a retransmission request, e.g., setting request timers. The default value is SRM/request. Other possible request functions are SRM/request/Adaptive, used by the Adaptive SRM code.</dd> 
<dt><i>repairFunction_</i></dt> 
<dd>The algorithm used to produce a repair, e.g., compute repair timers. The default value is SRM/repair. Other possible request functions are SRM/repair/Adaptive, used by the Adaptive SRM code.</dd> 
<dt><i>sessionFunction_</i></dt> 
<dd>The algorithm used to generate session messages. Default is SRM/session</dd> 
<dt><i>sessionDelay_</i></dt> 
<dd>The basic interval of session messages. Slight random variation is added to this interval to avoid global synchronization of session messages. User may want to adjust this variable according to their specific simulation. Measured in seconds; default value is 1.0 seconds.</dd> 
<dt><i>C1_, C2_</i></dt> 
<dd>The parameters which control the request timer. Refer to [8] for detail. The default value is <i>C1_</i> = <i>C2_</i> = 2.0.</dd> 
<dt><i>D1_, D2_</i></dt> 
<dd>The parameters which control the repair timer. Refer to [8] for detail. The default value is <i>D1_</i> = <i>D2_</i> = 1.0.</dd> 
<dt><i>requestBackoffLimit_</i></dt> 
<dd>The maximum number of exponential backoffs. Default value is 5.</dd>
</dl> <p><b>State Variables</b></p> <dl> 
<dt><i>stats_</i></dt> 
<dd>An array containing multiple statistics needed by adaptive SRM agent. Including: duplicate requests and repairs in current request/repair period, average number of duplicate requests and repairs, request and repair delay in current request/repair period, average request and repair delay.</dd>
</dl>  <h2>SRM/Adaptive OBJECTS</h2>
<p>SRM/Adaptive objects are a subclass of the SRM objects that implement the adaptive SRM reliable multicast transport protocol. They inherit all of the SRM object functionalities.</p>
<p><b>State Variables</b> Refer to the SRM paper by Sally et al ([11]) for more detail.</p> <dl> 
<dt><i>pdistance_</i></dt> 
<dd>This variable is used to pass the distance estimate provided by the remote agent in a request or repair message.</dd> 
<dt><i>D1_, D2_</i></dt> 
<dd>The same as that in SRM agents, except that they are initialized to log10(group size) when generating the first repair.</dd> 
<dt><i>MinC1_, MaxC1_, MinC2_, MaxC2_</i></dt> 
<dd>The minimum/maximum values of C1_ and C2_. Default initial values are defined in [8]. These values define the dynamic range of <i>C1_</i> and <i>C2_</i>.</dd> 
<dt><i>MinD1_, MaxD1_, MinD2_, MaxD2_</i></dt> 
<dd>The minimum/maximum values of D1_ and D2_. Default initial values are defined in [8]. These values define the dynamic range of <i>D1_</i> and <i>D2_</i>.</dd> 
<dt><i>AveDups</i></dt> 
<dd>Higher bound for average duplicates.</dd> 
<dt><i>AveDelay</i></dt> 
<dd>Higher bound for average delay.</dd> 
<dt><i>eps</i></dt> 
<dd><i>AveDups</i> - <i>dups</i> determines the lower bound of the number of duplicates, when we should adjust parameters to decrease delay.</dd>
</dl>  <h2>APPLICATION OBJECTS</h2>
<p>Application objects generate data for transport agents to send.</p>
 <h2>FTP APPLICATION OBJECTS</h2>
<p>Application/FTP objects produce bulk data for a TCP object to send.</p>
<dl> 
<dt><b>$ftp start</b></dt> 
<dd>Causes FTP to produce packets indefinitely.</dd> 
<dt><b>$ftp produce </b><i>n</i><b></b></dt> 
<dd>Causes the FTP object to produce <i>n</i> packets instantaneously.</dd> 
<dt><b>$ftp stop</b></dt> 
<dd>Causes the attached TCP object to stop sending data.</dd> 
<dt><b>$ftp attach </b><i>agent</i><b></b></dt> 
<dd>Attaches an Application/FTP object to <i>agent</i>.</dd> 
<dt><b>$ftp producemore </b><i>count</i><b></b></dt> 
<dd>Causes the Application/FTP object to produce <i>count</i> more packets.</dd>
</dl>
<p><b>Configuration Parameters <i></i></b></p>
 <dl> 
<dt><i>maxpkts</i></dt> 
<dd>The maximum number of packets generated.</dd>
</dl>  <h2>TELNET APPLICATION OBJECTS</h2>
<p>Application/Telnet objects produce individual packets with inter-arrival times as follows. If <i>interval_</i> is non-zero, then inter-arrival times are chosen from an exponential distribution with average <i>interval_</i>. If <i>interval_</i> is zero, then inter-arrival times are chosen using the &quot;tcplib&quot; telnet distribution.</p>

<dl> 
<dt><b>$telnet start</b></dt> 
<dd>Causes the Application/Telnet object to start producing packets.</dd> 
<dt><b>$telnet stop</b></dt> 
<dd>Causes the Application/Telnet object to stop producing packets.</dd> 
<dt><b>$telnet attach </b><i>agent</i><b></b></dt> 
<dd>Attaches a Application/Telnet object to <i>agent</i>.</dd>
</dl>
<p><b>Configuration Parameters <i></i></b></p>
 <dl> 
<dt><i>interval_</i></dt> 
<dd>The average inter-arrival time in seconds for packets generated by the Application/Telnet object.</dd>
</dl> 
 <h2>TRAFFIC OBJECTS</h2>
<p>Traffic objects create data for a transport protocol to send. A Traffic object is created by instantiating an object of class Application/Traffic/<i>type</i> where <i>type</i> is one of Exponential, Pareto, CBR, Trace.</p>
 <h2>EXPONENTIAL TRAFFIC OBJECTS</h2>
<p>Application/Traffic/Exponential objects generate On/Off traffic. During &quot;on&quot; periods, packets are generated at a constant burst rate. During &quot;off&quot; periods, no traffic is generated. Burst times and idle times are taken from exponential distributions.</p>
<p><b>Configuration Parameters <i></i></b></p>
 <dl> 
<dt><i>packet_size_</i></dt> 
<dd>The packet size in bytes.</dd> 
<dt><i>burst_time_</i></dt> 
<dd>Burst duration in seconds.</dd> 
<dt><i>idle_time_</i></dt> 
<dd>Idle time in seconds.</dd> 
<dt><i>rate_</i></dt> 
<dd>Peak rate in bits per second.  </dd>
</dl> <h2>PARETO TRAFFIC OBJECTS</h2>
<p>Application/Traffic/Pareto objects generate On/Off traffic with burst times and idle times taken from pareto distributions.</p>
<p><b>Configuration Parameters <i></i></b></p>
 <dl> 
<dt><i>packet_size_</i></dt> 
<dd>The packet size in bytes.</dd> 
<dt><i>burst_time_</i></dt> 
<dd>Average on time in seconds.</dd> 
<dt><i>idle_time_</i></dt> 
<dd>Average off time in seconds.</dd> 
<dt><i>rate_</i></dt> 
<dd>Peak rate in bits per second.</dd> 
<dt><i>shape_</i></dt> 
<dd>Pareto shape parameter.  </dd>
</dl> <h2>CBR (CONSTANT BIT RATE) TRAFFIC OBJECTS</h2>
<p>Application/Traffic/CBR objects generate packets at a constant rate. Dither can be added to the interarrival times by enabling the &quot;random&quot; flag.</p>
<p><b>Configuration Parameters <i></i></b></p>
 <dl> 
<dt><i>rate_</i></dt> 
<dd>Peak rate in bits per second.</dd> 
<dt><i>packet_size_</i></dt> 
<dd>The packet size in bytes.</dd> 
<dt><i>random_</i></dt> 
<dd>Flag that turns dithering on and off (default is off).</dd> 
<dt><i>maxpkts_</i></dt> 
<dd>Maximum number of packets to send.  </dd>
</dl> <h2>TRACE TRAFFIC OBJECTS</h2>
<p>Application/Traffic/Trace objects are used to generate traffic from a trace file.</p>
<dl> 
<dt><b>$trace attach-tracefile </b><i>tfile</i><b></b></dt> 
<dd>Attach the Tracefile object <i>tfile</i> to this trace. The Tracefile object specifies the trace file from which the traffic data is to be read (see TRACEFILE OBJECTS section). Multiple Application/Traffic/Trace objects can be attached to the same Tracefile object. A random starting place within the Tracefile is chosen for each Application/Traffic/Trace object.</dd>
</dl>
<p>There are no configuration parameters for this object.</p>
 <h2>TRACEFILE OBJECTS</h2>
<p>Tracefile objects are used to specify the trace file that is to be used for generating traffic (see TRAFFIC/TRACE OBJECTS section). $tracefile is an instance of the Tracefile Object.</p>
<dl> 
<dt><b>$tracefile filename </b><i>trace-input</i><b></b></dt> 
<dd>Set the filename from which the traffic trace data is to be read to <i>trace-input.</i></dd>
</dl>
<p>There are no configuration parameters for this object. A trace file consists of any number of fixed length records. Each record consists of 2 32 bit fields. The first indicates the interval until the next packet is generated in microseconds. The second indicates the length of the next packet in bytes.</p>
 <h2>TRACE AND MONITORING METHODS</h2>
<p>[NOTE: This section has not been verified to be up-to-date with the release.] Trace objects are used to generate event level capture logs typically to an output file. Throughout this section $ns refers to a Simulator object, $agent refers to an Agent object.</p>

<dl> 
<dt><b>$ns create-trace </b><i>type fileID node1 node2 [option]</i><b></b></dt> 
<dd>Create a Trace object of type <i>type</i> and attach the filehandle <i>fileID</i> to it to monitor the queues between nodes <i>node1</i> and <i>node2.</i> <i>type</i> can be one of Enque, Deque, Drop. Enque monitors packet arrival at a queue. Deque monitors packet departure at a queue. Drop monitors packet drops at a queue. <i>fileID</i> must be a file handle returned by the Tcl <i>open</i> command and it must have been opened for writing. If <i>option</i> is not specified, the command will instruct the created trace object to generate ns traces. If <i>option</i> is &quot;&quot;&quot;nam&quot;&quot;&quot; the new object will produce nam traces. Returns a handle to the trace object.  </dd> 
<dt><b>$ns drop-trace </b><i>node1 node2 trace</i><b></b></dt> 
<dd>Remove trace object attached to the link between nodes <i>node1</i> and <i>node2</i> with <i>trace</i> as the object handle.  </dd> 
<dt><b>$ns trace-queue </b><i>node1 node2 fileID</i><b></b></dt> 
<dd>Enable Enque, Deque and Drop tracing on the link between <i>node1</i> and <i>node2.</i>  </dd> 
<dt><b>$ns namtrace-queue </b><i>node1 node2 fileID</i><b></b></dt> 
<dd>Same function as <b>$ns trace-queue</b>, except it produces nam traces.  </dd> 
<dt><b>$ns trace-all </b><i>fileID</i><b></b></dt> 
<dd>Enable Enque, Deque, Drop Tracing on all the links in the topology created after this method is invoked. Also enables the tracing of network dynamics. <i>fileID</i> must be a file handle returned by the Tcl <i>open</i> command and it must have been opened for writing.  </dd> 
<dt><b>$ns namtrace-all </b><i>fileID</i><b></b></dt> 
<dd>Same function as <b>$ns trace-all</b>, except it will produce all equivalent traces in nam format. In addition, calling this command <i>before</i> the simulator starts to run will generate color configurations (if any) and topology information needed by nam (nodes, links, queues). An example can be found at ns-2/tcl/ex/nam-example.tcl.  </dd> 
<dt><b>$ns namtrace-config </b><i>fileID</i><b></b></dt> 
<dd>Assign a file to store nam configuration information, e.g., node/link/agents and some Simulator-related traces such as annotations. When you don't want to trace every object. call this function and then use <i>$ns namtrace-queue</i>, <i>rtModel trace</i>, etc., to insert traces individually. Note that you should use the same file for individual traces and nam configuration. An example for this is available at ns-2/tcl/ex/nam-separate-trace.tcl.  </dd> 
<dt><b>$ns monitor-queue </b><i>node1 node2</i><b></b></dt> 
<dd>Arrange for queue length of link between nodes <i>node1</i> and <i>node2</i> to be tracked. Returns QueueMonitor object that can be queried to learn average queue size etc. [see QueueMonitor Objects section]  </dd> 
<dt><b>$ns flush-trace</b></dt> 
<dd>Flush the output channels attached to all the trace objects.  </dd> 
<dt><b>$link trace-dynamics </b><i>ns fileID [option]</i><b></b></dt> 
<dd>Trace the dynamics of this link and write the output to <i>fileID</i> filehandle. <i>ns</i> is an instance of the Simulator or MultiSim object that was created to invoke the simulation.  </dd> 
<dt><b>$ns color </b><i>id name</i><b></b></dt> 
<dd>Create a color index, which links the number <i>id</i> to the color name <i>name</i>. All colors created <i>before</i> the simulator starts to run will be written to nam trace file, if there is any.  </dd> 
<dt><b>$ns trace-annotate </b><i>string</i><b></b></dt> 
<dd>Writes an annotation to ns and nam trace file, if there are any. The string should be enclosed in double quote to make it a single argument.  </dd> 
<dt><b>trace_annotate </b><i>string</i><b></b></dt> 
<dd>Another version of <b>$ns trace-annotate</b>, which is a global function and doesn't require the caller to know ns.  </dd> 
<dt><b>$ns duplex-link-op $node1 $node2 $op $args</b></dt> 
<dd>Perform a given operation <i>$op</i> on the given duplex link (<i>$node1</i>, <i>$node2</i>). The following two operations may be used: <pre>orient		- Specify the nam orientation of the duplex link. Values can be
		  left, right, up, down, their mixture combined by '-' (e.g., 
		  left-down), and a number specifying the angle between the
		  link and the horizontal line.
queuePos	- Construct a queue of the simplex link (<i>$node1</i>, 
		  <i>$node2</i>) in nam, and specify the angle between the 
		  horizontal line and the line along which the queued packets
		  will be displayed.</pre>  </dd> 
<dt><b>$ns add-agent-trace </b><i>agent name [fileID]</i><b></b></dt> 
<dd>Write a nam trace line, which will create a trace agent for <i>agent</i> when interpreted by nam. The trace agent's name will be <i>name</i>. This nam trace agent is used to show the position of <i>agent</i> and can be used to write nam traces of variables associated with the agent. By default traces will be written to the file assigned by <i>namtrace-all</i>. <i>fileID</i> can be used to write traces to another file.  </dd> 
<dt><b>$agent tracevar </b><i>name</i><b></b></dt> 
<dd>Label OTcl variable <i>name</i> of <b>$agent</b> to be traced. Then whenever the variable <i>name</i> changes value, a nam trace line will be written to nam trace file, if there is one. Note that <i>name</i> must be the same as the variable's real OTcl name.  </dd> 
<dt><b>$ns delete-agent-trace </b><i>agent</i><b></b></dt> 
<dd>Write a nam trace line, which will delete the nam trace associated with <i>agent</i> when interpreted by nam.  </dd> 
<dt><b>$agent add-var-trace </b><i>name value [type]</i><b></b></dt> 
<dd>Write a nam trace line, which creates a variable trace with name <i>name</i> and value <i>value</i>, when interpreted by nam. <i>type</i> indicates the type of the variable, e.g., is it a list, array, or a plain variable. Currently only plain variable is supported, for which <i>type</i> = 'v'.  </dd>
</dl>
<p>The following 2 functions should be called <i>after</i> the simulator starts running. This can be done using <b>$ns at</b>.</p>

<dl> 
<dt><b>$agent delete-var-trace </b><i>name</i><b></b></dt> 
<dd>Write a nam trace line, which deletes the variable trace <i>name</i> when interpreted by nam.  </dd> 
<dt><b>$agent update-var-trace </b><i>name value [type]</i><b></b></dt> 
<dd>Write a nam trace line, which changes the value of traced variable <i>name</i> when interpreted by nam. Unlike <b>$agent tracevar</b>, the above 3 functions provide 'manual' variable tracing, in which variable tracing are done by placing <b>$agent update-var-trace</b> in OTcl code, while <i>tracevar</i> automatically generates nam traces when the traced variable changes value.  </dd>
</dl>
<p>The tracefile format is backward compatible with the output files in the ns version 1 simulator so that ns-1 post-processing scripts can still be used. Trace records of traffic for link objects with Enque, Deque or Drop Tracing have the following form:</p>
 <pre>    &lt;code&gt; &lt;time&gt; &lt;hsrc&gt; &lt;hdst&gt; &lt;packet&gt;</pre> <p>where</p>
 <pre>&lt;code&gt; := [hd+-r] h=hop d=drop +=enque -=deque r=receive
&lt;time&gt; := simulation time in seconds
&lt;hsrc&gt; := first node address of hop/queuing link
&lt;hdst&gt; := second node address of hop/queuing link
&lt;packet&gt; :=  &lt;type&gt; &lt;size&gt; &lt;flags&gt; &lt;flowID&gt; &lt;src.sport&gt; &lt;dst.dport&gt; &lt;seq&gt; &lt;pktID&gt;
&lt;type&gt; := tcp|telnet|cbr|ack etc.
&lt;size&gt; := packet size in bytes
&lt;flags&gt; := [CP]  C=congestion, P=priority
&lt;flowID&gt; := flow identifier field as defined for IPv6
&lt;src.sport&gt; := transport address (src=node,sport=agent)
&lt;dst.sport&gt; := transport address (dst=node,dport=agent)
&lt;seq&gt; := packet sequence number
&lt;pktID&gt; := unique identifer for every new packet</pre>
<p>Only those agents interested in providing sequencing will generate sequence numbers and hence this field may not be useful for packets generated by some agents.</p>

<p>For links that use RED gateways, there are additional trace records as follows:</p>
 <pre>    &lt;code&gt; &lt;time&gt; &lt;value&gt; </pre> <p>where</p>
 <pre>&lt;code&gt; := [Qap] Q=queue size, a=average queue size, 
	p=packet dropping probability 
&lt;time&gt; := simulation time in seconds
&lt;value&gt; := value</pre> 
<p>Trace records for link dynamics are of the form:</p>
 <pre>    &lt;code&gt; &lt;time&gt; &lt;state&gt; &lt;src&gt; &lt;dst&gt;</pre> <p>where</p>
 <pre>&lt;code&gt; := [v]
&lt;time&gt; := simulation time in seconds
&lt;state&gt; := [link-up | link-down]
&lt;src&gt; := first node address of link
&lt;dst&gt; := second node address of link</pre>  <h2>INTEGRATOR Objects</h2>
<p>Integrator Objects support the approximate computation of continuous integrals using discrete sums. The running sum(integral) is computed as: sum_ += [lasty_ * (x - lastx_)] where (x, y) is the last element entered and (lastx_, lasty_) was the element previous to that added to the sum. lastx_ and lasty_ are updated as new elements are added. The first sample point defaults to (0,0) that can be changed by changing the values of (lastx_,lasty_).</p>
<dl> 
<dt><b>$integrator newpoint </b><i>x y</i><b></b></dt> 
<dd>Add the point (x,y) to the sum. Note that it does not make sense for x to be less than lastx_.</dd>
</dl>
<p>There are no configuration parameters specific to this object.</p>
<p><b>State Variables</b></p>
 <dl> 
<dt><i>lastx_</i></dt> 
<dd>x-coordinate of the last sample point.</dd> 
<dt><i>lasty_</i></dt> 
<dd>y-coordinate of the last sample point.</dd> 
<dt><i>sum_</i></dt> 
<dd>Running sum (i.e. the integral) of the sample points.  </dd>
</dl> <h2>SAMPLES Objects</h2>
<p>Samples Objects support the computation of mean and variance statistics for a given sample.</p>
<dl> 
<dt><b>$samples mean</b></dt> 
<dd>Returns mean of the sample.</dd> 
<dt><b>$samples variance</b></dt> 
<dd>Returns variance of the sample.</dd> 
<dt><b>$samples cnt</b></dt> 
<dd>Returns a count of the sample points considered.</dd> 
<dt><b>$samples reset</b></dt> 
<dd>Reset the Samples object to monitor a fresh set of samples.</dd>
</dl>
<p>There are no configuration parameters or state variables specific to this object.</p>
 <h2>BUILTINS</h2>
<p>[NOTE: This section has not been verified to be up-to-date with the release.] Because <i>OTcl</i> is a full-fledged programming language, it is easy to build high-level simulation constructs from the ns primitives. Several library routines have been built in this way, and are embedded into the ns interpreter as methods of the Simulator class. Throughout this section $ns represents a Simulator object.</p>
<dl> 
<dt><b>$ns create-connection </b><i>srcType srcNode dstType dstNode class</i><b></b></dt> 
<dd>Create a source agent of type <i>srcType</i> at node <i>srcNode</i> and connect it to a destination agent of type <i>dstType</i> at node <i>dstNode.</i> Also, connect the destination agent to the source agent. The traffic class of both agents is set to <i>class.</i> This method returns the source agent.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>    set ns [new Simulator]
    #
    # Create two nodes 
    #
    set n0 [$ns node]
    set n1 [$ns node]
    #
    # Create a trace and arrange for all the trace events of the 
    # links subsequently created to be dumped to &quot;out.tr&quot;
    #
    set f [open out.tr w]
    $ns trace-all $f
    #
    # Connect the two nodes with a 1.5Mb link with a transmission
    # delay of 10ms using FIFO drop-tail queuing
    #
    $ns duplex-link $n0 $n1 1.5Mb 10ms DropTail
    #
    # Set up BSD Tahoe TCP connections in opposite directions.
    #
    set tcp_src1 [new Agent/TCP]
    set tcp_snk1 [new Agent/TCPSink]
    set tcp_src2 [new Agent/TCP]
    set tcp_snk2 [new Agent/TCPSink]
    $ns attach-agent $n0 $tcp_src1
    $ns attach-agent $n1 $tcp_snk1
    $ns attach-agent $n1 $tcp_src2
    $ns attach-agent $n0 $tcp_snk2
    $ns connect $tcp_src1 $tcp_snk1
    $ns connect $tcp_src2 $tcp_snk2
    #
    # Create ftp sources at the each node
    #
    set ftp1 [$tcp_src1 attach-source FTP]
    set ftp2 [$tcp_src2 attach-source FTP]
    #
    # Start up the first ftp at the time 0 and
    # the second ftp staggered 1 second later
    #
    $ns at 0.0 &quot;$ftp1 start&quot;
    $ns at 1.0 &quot;$ftp2 start&quot;
    #
    # run the simulation for 10 simulated seconds
    #
    $ns at 10.0 &quot;exit 0&quot;
    $ns run</pre>
 <h2>DEBUGGING</h2>
<p>To enable debugging when building ns from source:</p>
<pre>    % ./configure --enable-debug
    % make </pre>
<p>For more details about ns debugging please see &lt;http://www-mash.cs.berkeley.edu/ns/ns-debugging.html&gt;.</p>
 <h2>DIFFERENCES FROM NS-1</h2>
<p>In general, more complex objects in ns-1 have been broken down into simpler components for greater flexibility and composability. Details of differences between ns-1 and ns-2 can be found at &lt;http://www-mash.cs.berkeley.edu/ns/ns.html&gt;.</p>
 <h2>HISTORY</h2>
<p>Work on the LBL Network Simulator began in May 1990 with modifications to S. Keshav's (keshav@research.att.com) REAL network simulator, which he developed for his Ph.D. work at U.C. Berkeley. In Summer 1991, the simulation description language was revamped, and later, the NEST threads model was replaced with an event driven framework and an efficient scheduler. Among other contributions, Sugih Jamin (jamin@usc.edu) contributed the calendar-queue based scheduling code to this version of the program, which was known as <i>tcpsim.</i> In December 1994, McCanne ported tcpsim to C++ and replaced the yacc-based simulation description language with a Tcl interface, and added preliminary multicast support. Also at this time, the name changed from <i>tcpsim</i> to the more generic <i>ns.</i> Throughout, Floyd has made modifications to the TCP code and added additional source models for her investigations into RED gateways, resource management, class-based queuing, explicit congestion notification, and traffic phase effects. Many of the papers discussing these issues are available through URL http://www-nrg.ee.lbl.gov/.</p>
 <h2>SEE ALSO</h2>
<p>Tcl(1), <a href="/docs/linux/man/1-tclsh/">tclsh</a>(1), nam(1), otclsh</p>

<dl> 
<dt><b>[1]</b></dt> 
<dd>S. Keshav, ``REAL: A Network Simulator''. UCB CS Tech Report 88/472, December 1988. See http://minnie.cs.adfa.oz.au/REAL/index.html for more information.</dd> 
<dt><b>[2]</b></dt> 
<dd>Floyd, S. and Jacobson, V. Random Early Detection gateways for Congestion Avoidance. IEEE/ACM Transactions on Networking, Vol. 1, No. 4. August 1993. pp. 397-413. Available from http://www-nrg.ee.lbl.gov/floyd/red.html.</dd> 
<dt><b>[3]</b></dt> 
<dd>Floyd, S. Simulator Tests. July 1995. URL ftp://ftp.ee.lbl.gov/papers/simtests.ps.Z.</dd> 
<dt><b>[4]</b></dt> 
<dd>Floyd, S., and Jacobson, V. On Traffic Phase Effects in Packet-Switched Gateways. Internetworking: Research and Experience, V.3 N.3, September 1992. pp. 115-156.</dd> 
<dt><b>[5]</b></dt> 
<dd>Floyd, S., and Jacobson, V. Link-sharing and Resource Management Models for Packet Networks. IEEE/ACM Transactions on Networking, Vol. 3 No. 4, August 1995. pp. 365-386.</dd> 
<dt><b>[6]</b></dt> 
<dd>Floyd, S., Notes of Class-Based Queueing: Setting Parameters. URL ftp://ftp.ee.lbl.gov/papers/ params.ps.Z. September 1995.</dd> 
<dt><b>[7]</b></dt> 
<dd>Fall, K., and Floyd, S. Comparisons of Tahoe, Reno, and Sack TCP. December 1995. URL ftp:// ftp.ee.lbl.gov/papers/sacks.ps.Z.</dd> 
<dt><b>[8]</b></dt> 
<dd>David Wetherall and Christopher J. Linblad. Extending Tcl for Dynamic Object-Oriented Programming. In Proceedings of the USENIX Tcl/Tk Workshop, Toronto, Ontario, USENIX. July, 1995. At &lt;http://www.tns.lcs.mit.edu/publications/tcltk95.djw.html&gt;.</dd> 
<dt><b>[9]</b></dt> 
<dd>M. Shreedhar and G. Varghese. Efficient Fair Queueing Using Deficit Round Robin. In Proc. of SIGCOMM, pp. 231-242, 1995.</dd> 
<dt><b>[10]</b></dt> 
<dd>Hoe, J., Improving the Start-up Behavior of a Congestion Control Scheme for TCP. in SIGCOMM 96, August 1996, pp. 270-280. URL http://www.acm.org/sigcomm/sigcomm96/papers/hoe.html.</dd> 
<dt><b>[11]</b></dt> 
<dd>Fall, K., Floyd, S., and Henderson, T., Ns Simulator Tests for Reno FullTCP. URL ftp://ftp.ee.lbl.gov/papers/fulltcp.ps. July 1997.</dd> 
<dt><b>[12]</b></dt> 
<dd>Floyd, S., Jacobson, V., Liu, C.-G., McCanne, S. and Zhang, L., A Reliable Multicast Framework for Light-weight Sessions and Application Level Framing. To appear in IEEE/ACK Transaction on Networking, November 1996. ftp://ftp.ee.lbl.gov/papers/srm1.ps.gz</dd> 
<dt><b>[13]</b></dt> 
<dd>Fall, K., and Varadhan, K., (eds.), &quot;Ns notes and documentation&quot;, work in progress. http://www-mash.cs.berkeley.edu/ns/nsDoc.ps.gz</dd>
</dl>
<p>Research using ns is on-going. A list of recent research contributions employing ns can be found at &lt;http://www-mash.cs.berkeley.edu/ns/ns-research.html&gt;.</p>
<p>Work on ns is on-going. Information about the most recent version is available at &lt;http://www-mash.cs.berkeley.edu/ns/ns.html&gt;.</p>
<p>A mailing list for ns users and announcements is also available, send mail to ns-users-request@mash.cs.berkeley.edu or ns-announce-request@mash.cs.berkeley.edu to join. Questions should be forwarded to ns-users; ns-announce will be low-traffic announcements only.</p>
 <h2>AUTHORS</h2>
<p>Steven McCanne (mccanne@ee.lbl.gov), University of California, Berkeley and Lawrence Berkeley National Laboratory, Berkeley, CA, and Sally Floyd (floyd@ee.lbl.gov) Lawrence Berkeley National Laboratory, Berkeley, CA. A complete list of contributors to ns is at &lt;http://www-mash.cs.berkeley.edu/ns/ns-contributors.html&gt;.</p> <h2>BUGS</h2>
<p>Not all of the functionality supported in ns-1 has been ported to ns-2.</p>
<p>This manual page is incomplete.</p>

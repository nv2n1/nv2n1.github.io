---
title: "netgraph(4)"
name: "netgraph"
section: "4"
letter: "n"
url: "/docs/linux/man/4-netgraph/"
description: "netgraph – graph based kernel networking subsystem"
---

<p><code>netgraph</code> – graph based kernel networking subsystem</p> <h2>DESCRIPTION</h2>
<p>The <code>netgraph</code> system provides a uniform and modular system for the implementation of kernel objects which perform various networking functions. The objects, known as <i>nodes</i>, can be arranged into arbitrarily complicated graphs. Nodes have <i>hooks</i> which are used to connect two nodes together, forming the edges in the graph. Nodes communicate along the edges to process data, implement protocols, etc.</p>
<p>The aim of <code>netgraph</code> is to supplement rather than replace the existing kernel networking infrastructure. It provides:</p>

<ul> <li>A flexible way of combining protocol and link level drivers.</li> <li>A modular way to implement new protocols.</li> <li>A common framework for kernel entities to inter-communicate.</li> <li>A reasonably fast, kernel-based implementation.</li>
</ul> <h3>Nodes and Types</h3>
<p>The most fundamental concept in <code>netgraph</code> is that of a <i>node</i>. All nodes implement a number of predefined methods which allow them to interact with other nodes in a well defined manner.</p>
<p>Each node has a <i>type</i>, which is a static property of the node determined at node creation time. A node's type is described by a unique ASCII type name. The type implies what the node does and how it may be connected to other nodes.</p>
<p>In object-oriented language, types are classes, and nodes are instances of their respective class. All node types are subclasses of the generic node type, and hence inherit certain common functionality and capabilities (e.g., the ability to have an ASCII name).</p>
<p>Nodes may be assigned a globally unique ASCII name which can be used to refer to the node. The name must not contain the characters ‘<code>.</code>’ or ‘<code>:</code>’, and is limited to <code>NG_NODESIZ</code> characters (including the terminating <code>NUL</code> character).</p>
<p>Each node instance has a unique <i>ID number</i> which is expressed as a 32-bit hexadecimal value. This value may be used to refer to a node when there is no ASCII name assigned to it.</p> <h3>Hooks</h3>
<p>Nodes are connected to other nodes by connecting a pair of <i>hooks</i>, one from each node. Data flows bidirectionally between nodes along connected pairs of hooks. A node may have as many hooks as it needs, and may assign whatever meaning it wants to a hook.</p>
<p>Hooks have these properties:</p>
<ul> <li>A hook has an ASCII name which is unique among all hooks on that node (other hooks on other nodes may have the same name). The name must not contain the characters ‘<code>.</code>’ or ‘<code>:</code>’, and is limited to <code>NG_HOOKSIZ</code> characters (including the terminating <code>NUL</code> character).</li> <li>A hook is always connected to another hook. That is, hooks are created at the time they are connected, and breaking an edge by removing either hook destroys both hooks.</li> <li>A hook can be set into a state where incoming packets are always queued by the input queueing system, rather than being delivered directly. This can be used when the data is sent from an interrupt handler, and processing must be quick so as not to block other interrupts.</li> <li>A hook may supply overriding receive data and receive message functions, which should be used for data and messages received through that hook in preference to the general node-wide methods.</li>
</ul>
<p>A node may decide to assign special meaning to some hooks. For example, connecting to the hook named <var>debug</var> might trigger the node to start sending debugging information to that hook.</p> <h3>Data Flow</h3>
<p>Two types of information flow between nodes: data messages and control messages. Data messages are passed in <var>mbuf chains</var> along the edges in the graph, one edge at a time. The first <var>mbuf</var> in a chain must have the <code>M_PKTHDR</code> flag set. Each node decides how to handle data received through one of its hooks.</p>
<p>Along with data, nodes can also receive control messages. There are generic and type-specific control messages. Control messages have a common header format, followed by type-specific data, and are binary structures for efficiency. However, node types may also support conversion of the type-specific data between binary and ASCII formats, for debugging and human interface purposes (see the <code>NGM_ASCII2BINARY</code> and <code>NGM_BINARY2ASCII</code> generic control messages below). Nodes are not required to support these conversions.</p>
<p>There are three ways to address a control message. If there is a sequence of edges connecting the two nodes, the message may be “source routed” by specifying the corresponding sequence of ASCII hook names as the destination address for the message (relative addressing). If the destination is adjacent to the source, then the source node may simply specify (as a pointer in the code) the hook across which the message should be sent. Otherwise, the recipient node's global ASCII name (or equivalent ID-based name) is used as the destination address for the message (absolute addressing). The two types of ASCII addressing may be combined, by specifying an absolute start node and a sequence of hooks. Only the ASCII addressing modes are available to control programs outside the kernel; use of direct pointers is limited to kernel modules.</p>
<p>Messages often represent commands that are followed by a reply message in the reverse direction. To facilitate this, the recipient of a control message is supplied with a “return address” that is suitable for addressing a reply.</p>
<p>Each control message contains a 32-bit value, called a “typecookie”, indicating the type of the message, i.e. how to interpret it. Typically each type defines a unique typecookie for the messages that it understands. However, a node may choose to recognize and implement more than one type of messages.</p>
<p>If a message is delivered to an address that implies that it arrived at that node through a particular hook (as opposed to having been directly addressed using its ID or global name) then that hook is identified to the receiving node. This allows a message to be re-routed or passed on, should a node decide that this is required, in much the same way that data packets are passed around between nodes. A set of standard messages for flow control and link management purposes are defined by the base system that are usually passed around in this manner. Flow control message would usually travel in the opposite direction to the data to which they pertain.</p> <h3>Netgraph is (Usually) Functional</h3>
<p>In order to minimize latency, most <code>netgraph</code> operations are functional. That is, data and control messages are delivered by making function calls rather than by using queues and mailboxes. For example, if node A wishes to send a data <var>mbuf</var> to neighboring node B, it calls the generic <code>netgraph</code> data delivery function. This function in turn locates node B and calls B's “receive data” method. There are exceptions to this.</p>
<p>Each node has an input queue, and some operations can be considered to be <i>writers</i> in that they alter the state of the node. Obviously, in an SMP world it would be bad if the state of a node were changed while another data packet were transiting the node. For this purpose, the input queue implements a <i>reader/writer</i> semantic so that when there is a writer in the node, all other requests are queued, and while there are readers, a writer, and any following packets are queued. In the case where there is no reason to queue the data, the input method is called directly, as mentioned above.</p>
<p>A node may declare that all requests should be considered as writers, or that requests coming in over a particular hook should be considered to be a writer, or even that packets leaving or entering across a particular hook should always be queued, rather than delivered directly (often useful for interrupt routines who want to get back to the hardware quickly). By default, all control message packets are considered to be writers unless specifically declared to be a reader in their definition. (See <code>NGM_READONLY</code> in <code>&lt;netgraph/ng_message.h&gt;</code>.)</p>
<p>While this mode of operation results in good performance, it has a few implications for node developers:</p>
<ul> <li>Whenever a node delivers a data or control message, the node may need to allow for the possibility of receiving a returning message before the original delivery function call returns.</li> <li><code>Netgraph</code> provides internal synchronization between nodes. Data always enters a “graph” at an <i>edge node</i>. An <i>edge node</i> is a node that interfaces between <code>netgraph</code> and some other part of the system. Examples of “edge nodes” include device drivers, the <var>socket</var>, <var>ether</var>, <var>tty</var>, and <var>ksocket</var> node type. In these <i>edge nodes</i>, the calling thread directly executes code in the node, and from that code calls upon the <code>netgraph</code> framework to deliver data across some edge in the graph. From an execution point of view, the calling thread will execute the <code>netgraph</code> framework methods, and if it can acquire a lock to do so, the input methods of the next node. This continues until either the data is discarded or queued for some device or system entity, or the thread is unable to acquire a lock on the next node. In that case, the data is queued for the node, and execution rewinds back to the original calling entity. The queued data will be picked up and processed by either the current holder of the lock when they have completed their operations, or by a special <code>netgraph</code> thread that is activated when there are such items queued.</li> <li>It is possible for an infinite loop to occur if the graph contains cycles.</li>
</ul>
<p>So far, these issues have not proven problematical in practice.</p> <h3>Interaction with Other Parts of the Kernel</h3>
<p>A node may have a hidden interaction with other components of the kernel outside of the <code>netgraph</code> subsystem, such as device hardware, kernel protocol stacks, etc. In fact, one of the benefits of <code>netgraph</code> is the ability to join disparate kernel networking entities together in a consistent communication framework.</p>
<p>An example is the <var>socket</var> node type which is both a <code>netgraph</code> node and a <a href="/docs/linux/man/2-socket/">socket</a>(2) in the protocol family <code>PF_NETGRAPH</code>. Socket nodes allow user processes to participate in <code>netgraph</code>. Other nodes communicate with socket nodes using the usual methods, and the node hides the fact that it is also passing information to and from a cooperating user process.</p>
<p>Another example is a device driver that presents a node interface to the hardware.</p> <h3>Node Methods</h3>
<p>Nodes are notified of the following actions via function calls to the following node methods, and may accept or reject that action (by returning the appropriate error code):</p>
<dl> 
<dt>Creation of a new node</dt> 
<dd>The constructor for the type is called. If creation of a new node is allowed, constructor method may allocate any special resources it needs. For nodes that correspond to hardware, this is typically done during the device attach routine. Often a global ASCII name corresponding to the device name is assigned here as well.</dd> 
<dt>Creation of a new hook</dt> 
<dd>The hook is created and tentatively linked to the node, and the node is told about the name that will be used to describe this hook. The node sets up any special data structures it needs, or may reject the connection, based on the name of the hook.</dd> 
<dt>Successful connection of two hooks</dt> 
<dd>After both ends have accepted their hooks, and the links have been made, the nodes get a chance to find out who their peer is across the link, and can then decide to reject the connection. Tear-down is automatic. This is also the time at which a node may decide whether to set a particular hook (or its peer) into the <i>queueing</i> mode.</dd> 
<dt>Destruction of a hook</dt> 
<dd>The node is notified of a broken connection. The node may consider some hooks to be critical to operation and others to be expendable: the disconnection of one hook may be an acceptable event while for another it may effect a total shutdown for the node.</dd> 
<dt>Preshutdown of a node</dt> 
<dd>This method is called before real shutdown, which is discussed below. While in this method, the node is fully operational and can send a “goodbye” message to its peers, or it can exclude itself from the chain and reconnect its peers together, like the ng_tee(4) node type does.</dd> 
<dt>Shutdown of a node</dt> 
<dd>This method allows a node to clean up and to ensure that any actions that need to be performed at this time are taken. The method is called by the generic (i.e., superclass) node destructor which will get rid of the generic components of the node. Some nodes (usually associated with a piece of hardware) may be <i>persistent</i> in that a shutdown breaks all edges and resets the node, but does not remove it. In this case, the shutdown method should not free its resources, but rather, clean up and then call the <code>NG_NODE_REVIVE</code>() macro to signal the generic code that the shutdown is aborted. In the case where the shutdown is started by the node itself due to hardware removal or unloading (via <code>ng_rmnode_self</code>()), it should set the <code>NGF_REALLY_DIE</code> flag to signal to its own shutdown method that it is not to persist.</dd>
</dl> <h3>Sending and Receiving Data</h3>
<p>Two other methods are also supported by all nodes:</p>
<dl> 
<dt>Receive data message</dt> 
<dd>A <code>netgraph</code> <i>queueable request item</i>, usually referred to as an <i>item</i>, is received by this function. The item contains a pointer to an <var>mbuf</var>. <p>The node is notified on which hook the item has arrived, and can use this information in its processing decision. The receiving node must always <code>NG_FREE_M</code>() the <var>mbuf chain</var> on completion or error, or pass it on to another node (or kernel module) which will then be responsible for freeing it. Similarly, the <i>item</i> must be freed if it is not to be passed on to another node, by using the <code>NG_FREE_ITEM</code>() macro. If the item still holds references to <var>mbufs</var> at the time of freeing then they will also be appropriately freed. Therefore, if there is any chance that the <var>mbuf</var> will be changed or freed separately from the item, it is very important that it be retrieved using the <code>NGI_GET_M</code>() macro that also removes the reference within the item. (Or multiple frees of the same object will occur.)</p> <p>If it is only required to examine the contents of the <var>mbufs</var>, then it is possible to use the <code>NGI_M</code>() macro to both read and rewrite <var>mbuf</var> pointer inside the item.</p> <p>If developer needs to pass any meta information along with the <var>mbuf chain</var>, he should use mbuf_tags(9) framework.</p> <p>Note that old <code>netgraph</code> specific meta-data format is obsoleted now.</p> <p>The receiving node may decide to defer the data by queueing it in the <code>netgraph</code> NETISR system (see below). It achieves this by setting the <code>HK_QUEUE</code> flag in the flags word of the hook on which that data will arrive. The infrastructure will respect that bit and queue the data for delivery at a later time, rather than deliver it directly. A node may decide to set the bit on the <i>peer</i> node, so that its own output packets are queued.</p> <p>The node may elect to nominate a different receive data function for data received on a particular hook, to simplify coding. It uses the <code>NG_HOOK_SET_RCVDATA</code>(<var>hook</var>, <var>fn</var>) macro to do this. The function receives the same arguments in every way other than it will receive all (and only) packets from that hook.</p> </dd> 
<dt>Receive control message</dt> 
<dd>This method is called when a control message is addressed to the node. As with the received data, an <i>item</i> is received, with a pointer to the control message. The message can be examined using the <code>NGI_MSG</code>() macro, or completely extracted from the item using the <code>NGI_GET_MSG</code>() which also removes the reference within the item. If the item still holds a reference to the message when it is freed (using the <code>NG_FREE_ITEM</code>() macro), then the message will also be freed appropriately. If the reference has been removed, the node must free the message itself using the <code>NG_FREE_MSG</code>() macro. A return address is always supplied, giving the address of the node that originated the message so a reply message can be sent anytime later. The return address is retrieved from the <i>item</i> using the <code>NGI_RETADDR</code>() macro and is of type <var>ng_ID_t</var>. All control messages and replies are allocated with the malloc(9) type <code>M_NETGRAPH_MSG</code>, however it is more convenient to use the <code>NG_MKMESSAGE</code>() and <code>NG_MKRESPONSE</code>() macros to allocate and fill out a message. Messages must be freed using the <code>NG_FREE_MSG</code>() macro. <p>If the message was delivered via a specific hook, that hook will also be made known, which allows the use of such things as flow-control messages, and status change messages, where the node may want to forward the message out another hook to that on which it arrived.</p> <p>The node may elect to nominate a different receive message function for messages received on a particular hook, to simplify coding. It uses the <code>NG_HOOK_SET_RCVMSG</code>(<var>hook</var>, <var>fn</var>) macro to do this. The function receives the same arguments in every way other than it will receive all (and only) messages from that hook.</p> </dd>
</dl>
<p>Much use has been made of reference counts, so that nodes being freed of all references are automatically freed, and this behaviour has been tested and debugged to present a consistent and trustworthy framework for the “type module” writer to use.</p> <h3>Addressing</h3>
<p>The <code>netgraph</code> framework provides an unambiguous and simple to use method of specifically addressing any single node in the graph. The naming of a node is independent of its type, in that another node, or external component need not know anything about the node's type in order to address it so as to send it a generic message type. Node and hook names should be chosen so as to make addresses meaningful.</p>
<p>Addresses are either absolute or relative. An absolute address begins with a node name or ID, followed by a colon, followed by a sequence of hook names separated by periods. This addresses the node reached by starting at the named node and following the specified sequence of hooks. A relative address includes only the sequence of hook names, implicitly starting hook traversal at the local node.</p>
<p>There are a couple of special possibilities for the node name. The name ‘<code>.</code>’ (referred to as ‘<code>.:</code>’) always refers to the local node. Also, nodes that have no global name may be addressed by their ID numbers, by enclosing the hexadecimal representation of the ID number within the square brackets. Here are some examples of valid <code>netgraph</code> addresses:</p> <pre>.:
[3f]:
foo:
.:hook1
foo:hook1.hook2
[d80]:hook1</pre> <p>The following set of nodes might be created for a site with a single physical frame relay line having two active logical DLCI channels, with RFC 1490 frames on DLCI 16 and PPP frames over DLCI 20:</p> <pre>[type SYNC ]                  [type FRAME]                 [type RFC1490]
[ &quot;Frame1&quot; ](uplink)&lt;--&gt;(data)[&lt;un-named&gt;](dlci16)&lt;--&gt;(mux)[&lt;un-named&gt;  ]
[    A     ]                  [    B     ](dlci20)&lt;---+    [     C      ]
                                                      |
                                                      |      [ type PPP ]
                                                      +&gt;(mux)[&lt;un-named&gt;]
                                                             [    D     ]</pre> <p>One could always send a control message to node C from anywhere by using the name “<code>Frame1:uplink.dlci16</code>”. In this case, node C would also be notified that the message reached it via its hook <var>mux</var>. Similarly, “<code>Frame1:uplink.dlci20</code>” could reliably be used to reach node D, and node A could refer to node B as “<code>.:uplink</code>”, or simply “<code>uplink</code>”. Conversely, B can refer to A as “<code>data</code>”. The address “<code>mux.data</code>” could be used by both nodes C and D to address a message to node A.</p>
<p>Note that this is only for <i>control messages</i>. In each of these cases, where a relative addressing mode is used, the recipient is notified of the hook on which the message arrived, as well as the originating node. This allows the option of hop-by-hop distribution of messages and state information. Data messages are <i>only</i> routed one hop at a time, by specifying the departing hook, with each node making the next routing decision. So when B receives a frame on hook <var>data</var>, it decodes the frame relay header to determine the DLCI, and then forwards the unwrapped frame to either C or D.</p>
<p>In a similar way, flow control messages may be routed in the reverse direction to outgoing data. For example a “buffer nearly full” message from “<code>Frame1:</code>” would be passed to node B which might decide to send similar messages to both nodes C and D. The nodes would use <i>direct hook pointer</i> addressing to route the messages. The message may have travelled from “<code>Frame1:</code>” to B as a synchronous reply, saving time and cycles.</p> <h3>Netgraph Structures</h3>
<p>Structures are defined in <code>&lt;netgraph/netgraph.h&gt;</code> (for kernel structures only of interest to nodes) and <code>&lt;netgraph/ng_message.h&gt;</code> (for message definitions also of interest to user programs).</p>
<p>The two basic object types that are of interest to node authors are <i>nodes</i> and <i>hooks</i>. These two objects have the following properties that are also of interest to the node writers.</p>
<dl> 
<dt><var>struct ng_node</var></dt> 
<dd>Node authors should always use the following <code>typedef</code> to declare their pointers, and should never actually declare the structure. <p><code>typedef struct ng_node *node_p;</code></p> <p>The following properties are associated with a node, and can be accessed in the following manner:</p> <dl> 
<dt>Validity</dt> 
<dd>A driver or interrupt routine may want to check whether the node is still valid. It is assumed that the caller holds a reference on the node so it will not have been freed, however it may have been disabled or otherwise shut down. Using the <code>NG_NODE_IS_VALID</code>(<var>node</var>) macro will return this state. Eventually it should be almost impossible for code to run in an invalid node but at this time that work has not been completed.</dd> 
<dt>Node ID (<var>ng_ID_t</var>)</dt> 
<dd>This property can be retrieved using the macro <code>NG_NODE_ID</code>(<var>node</var>).</dd> 
<dt>Node name</dt> 
<dd>Optional globally unique name, <code>NUL</code> terminated string. If there is a value in here, it is the name of the node. <pre>if (NG_NODE_NAME(node)[0] != '\0') ...

if (strcmp(NG_NODE_NAME(node), &quot;fred&quot;) == 0) ...</pre> </dd> 
<dt>A node dependent opaque cookie</dt> 
<dd>Anything of the pointer type can be placed here. The macros <code>NG_NODE_SET_PRIVATE</code>(<var>node</var>, <var>value</var>) and <code>NG_NODE_PRIVATE</code>(<var>node</var>) set and retrieve this property, respectively.</dd> 
<dt>Number of hooks</dt> 
<dd>The <code>NG_NODE_NUMHOOKS</code>(<var>node</var>) macro is used to retrieve this value.</dd> 
<dt>Hooks</dt> 
<dd>The node may have a number of hooks. A traversal method is provided to allow all the hooks to be tested for some condition. <code>NG_NODE_FOREACH_HOOK</code>(<var>node</var>, <var>fn</var>, <var>arg</var>, <var>rethook</var>) where <var>fn</var> is a function that will be called for each hook with the form <code>fn</code>(<var>hook</var>, <var>arg</var>) and returning 0 to terminate the search. If the search is terminated, then <var>rethook</var> will be set to the hook at which the search was terminated.</dd> </dl> </dd> 
<dt><var>struct ng_hook</var></dt> 
<dd>Node authors should always use the following <code>typedef</code> to declare their hook pointers. <p><code>typedef struct ng_hook *hook_p;</code></p> <p>The following properties are associated with a hook, and can be accessed in the following manner:</p> <dl> 
<dt>A hook dependent opaque cookie</dt> 
<dd>Anything of the pointer type can be placed here. The macros <code>NG_HOOK_SET_PRIVATE</code>(<var>hook</var>, <var>value</var>) and <code>NG_HOOK_PRIVATE</code>(<var>hook</var>) set and retrieve this property, respectively.</dd> 
<dt>An associate node</dt> 
<dd>The macro <code>NG_HOOK_NODE</code>(<var>hook</var>) finds the associated node.</dd> 
<dt>A peer hook (<var>hook_p</var>)</dt> 
<dd>The other hook in this connected pair. The <code>NG_HOOK_PEER</code>(<var>hook</var>) macro finds the peer.</dd> 
<dt>References</dt> 
<dd>The <code>NG_HOOK_REF</code>(<var>hook</var>) and <code>NG_HOOK_UNREF</code>(<var>hook</var>) macros increment and decrement the hook reference count accordingly. After decrement you should always assume the hook has been freed unless you have another reference still valid.</dd> 
<dt>Override receive functions</dt> 
<dd>The <code>NG_HOOK_SET_RCVDATA</code>(<var>hook</var>, <var>fn</var>) and <code>NG_HOOK_SET_RCVMSG</code>(<var>hook</var>, <var>fn</var>) macros can be used to set override methods that will be used in preference to the generic receive data and receive message functions. To unset these, use the macros to set them to <code>NULL</code>. They will only be used for data and messages received on the hook on which they are set.</dd> </dl> <p>The maintenance of the names, reference counts, and linked list of hooks for each node is handled automatically by the <code>netgraph</code> subsystem. Typically a node's private info contains a back-pointer to the node or hook structure, which counts as a new reference that must be included in the reference count for the node. When the node constructor is called, there is already a reference for this calculated in, so that when the node is destroyed, it should remember to do a <code>NG_NODE_UNREF</code>() on the node.</p> <p>From a hook you can obtain the corresponding node, and from a node, it is possible to traverse all the active hooks.</p> <p>A current example of how to define a node can always be seen in src/sys/netgraph/ng_sample.c and should be used as a starting point for new node writers.</p> </dd>
</dl> <h3>Netgraph Message Structure</h3>
<p>Control messages have the following structure:</p> <pre>#define NG_CMDSTRSIZ    32      /* Max command string (including null) */

struct ng_mesg {
  struct ng_msghdr {
    u_char      version;        /* Must equal NG_VERSION */
    u_char      spare;          /* Pad to 4 bytes */
    uint16_t    spare2;
    uint32_t    arglen;         /* Length of cmd/resp data */
    uint32_t    cmd;            /* Command identifier */
    uint32_t    flags;          /* Message status flags */
    uint32_t    token;          /* Reply should have the same token */
    uint32_t    typecookie;     /* Node type understanding this message */
    u_char      cmdstr[NG_CMDSTRSIZ];  /* cmd string +   */
  } header;
  char  data[];                 /* placeholder for actual data */
};

#define NG_ABI_VERSION  12              /* Netgraph kernel ABI version */
#define NG_VERSION      8               /* Netgraph message version */
#define NGF_ORIG        0x00000000      /* The msg is the original request */
#define NGF_RESP        0x00000001      /* The message is a response */</pre> <p>Control messages have the fixed header shown above, followed by a variable length data section which depends on the type cookie and the command. Each field is explained below:</p>
<dl> 
<dt><var>version</var></dt> 
<dd>Indicates the version of the <code>netgraph</code> message protocol itself. The current version is <code>NG_VERSION</code>.</dd> 
<dt><var>arglen</var></dt> 
<dd>This is the length of any extra arguments, which begin at <var>data</var>.</dd> 
<dt><var>flags</var></dt> 
<dd>Indicates whether this is a command or a response control message.</dd> 
<dt><var>token</var></dt> 
<dd>The <var>token</var> is a means by which a sender can match a reply message to the corresponding command message; the reply always has the same token.</dd> 
<dt><var>typecookie</var></dt> 
<dd>The corresponding node type's unique 32-bit value. If a node does not recognize the type cookie it must reject the message by returning <code>EINVAL</code>. <p>Each type should have an include file that defines the commands, argument format, and cookie for its own messages. The typecookie ensures that the same header file was included by both sender and receiver; when an incompatible change in the header file is made, the typecookie <i>must</i> be changed. The de-facto method for generating unique type cookies is to take the seconds from the Epoch at the time the header file is written (i.e., the output of “<code>date</code> <code>-u</code> <code>+%s</code>”).</p> <p>There is a predefined typecookie <code>NGM_GENERIC_COOKIE</code> for the <var>generic</var> node type, and a corresponding set of generic messages which all nodes understand. The handling of these messages is automatic.</p> </dd> 
<dt><var>cmd</var></dt> 
<dd>The identifier for the message command. This is type specific, and is defined in the same header file as the typecookie.</dd> 
<dt><var>cmdstr</var></dt> 
<dd>Room for a short human readable version of <var>command</var> (for debugging purposes only).</dd>
</dl>
<p>Some modules may choose to implement messages from more than one of the header files and thus recognize more than one type cookie.</p> <h3>Control Message ASCII Form</h3>
<p>Control messages are in binary format for efficiency. However, for debugging and human interface purposes, and if the node type supports it, control messages may be converted to and from an equivalent ASCII form. The ASCII form is similar to the binary form, with two exceptions:</p>
<ol> <li>The <var>cmdstr</var> header field must contain the ASCII name of the command, corresponding to the <var>cmd</var> header field.</li> <li>The arguments field contains a <code>NUL</code>-terminated ASCII string version of the message arguments.</li>
</ol>
<p>In general, the arguments field of a control message can be any arbitrary C data type. <code>Netgraph</code> includes parsing routines to support some pre-defined datatypes in ASCII with this simple syntax:</p>
<ul> <li>Integer types are represented by base 8, 10, or 16 numbers.</li> <li>Strings are enclosed in double quotes and respect the normal C language backslash escapes.</li> <li>IP addresses have the obvious form.</li> <li>Arrays are enclosed in square brackets, with the elements listed consecutively starting at index zero. An element may have an optional index and equals sign (‘<code>=</code>’) preceding it. Whenever an element does not have an explicit index, the index is implicitly the previous element's index plus one.</li> <li>Structures are enclosed in curly braces, and each field is specified in the form <var>fieldname</var>=<var>value</var>.</li> <li>Any array element or structure field whose value is equal to its “default value” may be omitted. For integer types, the default value is usually zero; for string types, the empty string.</li> <li>Array elements and structure fields may be specified in any order.</li>
</ul>
<p>Each node type may define its own arbitrary types by providing the necessary routines to parse and unparse. ASCII forms defined for a specific node type are documented in the corresponding man page.</p> <h3>Generic Control Messages</h3>
<p>There are a number of standard predefined messages that will work for any node, as they are supported directly by the framework itself. These are defined in <code>&lt;netgraph/ng_message.h&gt;</code> along with the basic layout of messages and other similar information.</p>
<dl> 
<dt><code>NGM_CONNECT</code></dt> 
<dd>Connect to another node, using the supplied hook names on either end.</dd> 
<dt><code>NGM_MKPEER</code></dt> 
<dd>Construct a node of the given type and then connect to it using the supplied hook names.</dd> 
<dt><code>NGM_SHUTDOWN</code></dt> 
<dd>The target node should disconnect from all its neighbours and shut down. Persistent nodes such as those representing physical hardware might not disappear from the node namespace, but only reset themselves. The node must disconnect all of its hooks. This may result in neighbors shutting themselves down, and possibly a cascading shutdown of the entire connected graph.</dd> 
<dt><code>NGM_NAME</code></dt> 
<dd>Assign a name to a node. Nodes can exist without having a name, and this is the default for nodes created using the <code>NGM_MKPEER</code> method. Such nodes can only be addressed relatively or by their ID number.</dd> 
<dt><code>NGM_RMHOOK</code></dt> 
<dd>Ask the node to break a hook connection to one of its neighbours. Both nodes will have their “disconnect” method invoked. Either node may elect to totally shut down as a result.</dd> 
<dt><code>NGM_NODEINFO</code></dt> 
<dd>Asks the target node to describe itself. The four returned fields are the node name (if named), the node type, the node ID and the number of hooks attached. The ID is an internal number unique to that node.</dd> 
<dt><code>NGM_LISTHOOKS</code></dt> 
<dd>This returns the information given by <code>NGM_NODEINFO</code>, but in addition includes an array of fields describing each link, and the description for the node at the far end of that link.</dd> 
<dt><code>NGM_LISTNAMES</code></dt> 
<dd>This returns an array of node descriptions (as for <code>NGM_NODEINFO</code>) where each entry of the array describes a named node. All named nodes will be described.</dd> 
<dt><code>NGM_LISTNODES</code></dt> 
<dd>This is the same as <code>NGM_LISTNAMES</code> except that all nodes are listed regardless of whether they have a name or not.</dd> 
<dt><code>NGM_LISTTYPES</code></dt> 
<dd>This returns a list of all currently installed <code>netgraph</code> types.</dd> 
<dt><code>NGM_TEXT_STATUS</code></dt> 
<dd>The node may return a text formatted status message. The status information is determined entirely by the node type. It is the only “generic” message that requires any support within the node itself and as such the node may elect to not support this message. The text response must be less than <code>NG_TEXTRESPONSE</code> bytes in length (presently 1024). This can be used to return general status information in human readable form.</dd> 
<dt><code>NGM_BINARY2ASCII</code></dt> 
<dd>This message converts a binary control message to its ASCII form. The entire control message to be converted is contained within the arguments field of the <code>NGM_BINARY2ASCII</code> message itself. If successful, the reply will contain the same control message in ASCII form. A node will typically only know how to translate messages that it itself understands, so the target node of the <code>NGM_BINARY2ASCII</code> is often the same node that would actually receive that message.</dd> 
<dt><code>NGM_ASCII2BINARY</code></dt> 
<dd>The opposite of <code>NGM_BINARY2ASCII</code>. The entire control message to be converted, in ASCII form, is contained in the arguments section of the <code>NGM_ASCII2BINARY</code> and need only have the <var>flags</var>, <var>cmdstr</var>, and <var>arglen</var> header fields filled in, plus the <code>NUL</code>-terminated string version of the arguments in the arguments field. If successful, the reply contains the binary version of the control message.</dd>
</dl> <h3>Flow Control Messages</h3>
<p>In addition to the control messages that affect nodes with respect to the graph, there are also a number of <i>flow control</i> messages defined. At present these are <i>not</i> handled automatically by the system, so nodes need to handle them if they are going to be used in a graph utilising flow control, and will be in the likely path of these messages. The default action of a node that does not understand these messages should be to pass them onto the next node. Hopefully some helper functions will assist in this eventually. These messages are also defined in <code>&lt;netgraph/ng_message.h&gt;</code> and have a separate cookie <code>NG_FLOW_COOKIE</code> to help identify them. They will not be covered in depth here.</p> <h2>INITIALIZATION</h2>
<p>The base <code>netgraph</code> code may either be statically compiled into the kernel or else loaded dynamically as a KLD via kldload(8). In the former case, include</p>

<p><code>options NETGRAPH</code></p>
<p>in your kernel configuration file. You may also include selected node types in the kernel compilation, for example:</p>

<p><code>options NETGRAPH</code></p>
<p><code>options NETGRAPH_SOCKET</code></p>
<p><code>options NETGRAPH_ECHO</code></p>
<p>Once the <code>netgraph</code> subsystem is loaded, individual node types may be loaded at any time as KLD modules via kldload(8). Moreover, <code>netgraph</code> knows how to automatically do this; when a request to create a new node of unknown type <var>type</var> is made, <code>netgraph</code> will attempt to load the KLD module ng_⟨<var>type</var>⟩.ko.</p>
<p>Types can also be installed at boot time, as certain device drivers may want to export each instance of the device as a <code>netgraph</code> node.</p>
<p>In general, new types can be installed at any time from within the kernel by calling <code>ng_newtype</code>(), supplying a pointer to the type's <var>struct ng_type</var> structure.</p>
<p>The <code>NETGRAPH_INIT</code>() macro automates this process by using a linker set.</p> <h2>EXISTING NODE TYPES</h2>
<p>Several node types currently exist. Each is fully documented in its own man page:</p>
<dl> 
<dt>SOCKET</dt> 
<dd>The socket type implements two new sockets in the new protocol domain <code>PF_NETGRAPH</code>. The new sockets protocols are <code>NG_DATA</code> and <code>NG_CONTROL</code>, both of type <code>SOCK_DGRAM</code>. Typically one of each is associated with a socket node. When both sockets have closed, the node will shut down. The <code>NG_DATA</code> socket is used for sending and receiving data, while the <code>NG_CONTROL</code> socket is used for sending and receiving control messages. Data and control messages are passed using the <a href="/docs/linux/man/2-sendto/">sendto</a>(2) and <a href="/docs/linux/man/2-recvfrom/">recvfrom</a>(2) system calls, using a <var>struct sockaddr_ng</var> socket address.</dd> 
<dt>HOLE</dt> 
<dd>Responds only to generic messages and is a “black hole” for data. Useful for testing. Always accepts new hooks.</dd> 
<dt>ECHO</dt> 
<dd>Responds only to generic messages and always echoes data back through the hook from which it arrived. Returns any non-generic messages as their own response. Useful for testing. Always accepts new hooks.</dd> 
<dt>TEE</dt> 
<dd>This node is useful for “snooping”. It has 4 hooks: <var>left</var>, <var>right</var>, <var>left2right</var>, and <var>right2left</var>. Data entering from the <var>right</var> is passed to the <var>left</var> and duplicated on <var>right2left</var>, and data entering from the <var>left</var> is passed to the <var>right</var> and duplicated on <var>left2right</var>. Data entering from <var>left2right</var> is sent to the <var>right</var> and data from <var>right2left</var> to <var>left</var>.</dd> 
<dt>RFC1490 MUX</dt> 
<dd>Encapsulates/de-encapsulates frames encoded according to RFC 1490. Has a hook for the encapsulated packets (<var>downstream</var>) and one hook for each protocol (i.e., IP, PPP, etc.).</dd> 
<dt>FRAME RELAY MUX</dt> 
<dd>Encapsulates/de-encapsulates Frame Relay frames. Has a hook for the encapsulated packets (<var>downstream</var>) and one hook for each DLCI.</dd> 
<dt>FRAME RELAY LMI</dt> 
<dd>Automatically handles frame relay “LMI” (link management interface) operations and packets. Automatically probes and detects which of several LMI standards is in use at the exchange.</dd> 
<dt>TTY</dt> 
<dd>This node is also a line discipline. It simply converts between <var>mbuf</var> frames and sequential serial data, allowing a TTY to appear as a <code>netgraph</code> node. It has a programmable “hotkey” character.</dd> 
<dt>ASYNC</dt> 
<dd>This node encapsulates and de-encapsulates asynchronous frames according to RFC 1662. This is used in conjunction with the TTY node type for supporting PPP links over asynchronous serial lines.</dd> 
<dt>ETHERNET</dt> 
<dd>This node is attached to every Ethernet interface in the system. It allows capturing raw Ethernet frames from the network, as well as sending frames out of the interface.</dd> 
<dt>INTERFACE</dt> 
<dd>This node is also a system networking interface. It has hooks representing each protocol family (IP, IPv6) and appears in the output of <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8). The interfaces are named “<code>ng0</code>”, “<code>ng1</code>”, etc.</dd> 
<dt>ONE2MANY</dt> 
<dd>This node implements a simple round-robin multiplexer. It can be used for example to make several LAN ports act together to get a higher speed link between two machines.</dd> 
<dt>Various PPP related nodes</dt> 
<dd>There is a full multilink PPP implementation that runs in <code>netgraph</code>. The net/mpd5 port can use these modules to make a very low latency high capacity PPP system. It also supports PPTP VPNs using the PPTP node.</dd> 
<dt>PPPOE</dt> 
<dd>A server and client side implementation of PPPoE. Used in conjunction with either ppp(8) or the net/mpd5 port.</dd> 
<dt>BRIDGE</dt> 
<dd>This node, together with the Ethernet nodes, allows a very flexible bridging system to be implemented.</dd> 
<dt>KSOCKET</dt> 
<dd>This intriguing node looks like a socket to the system but diverts all data to and from the <code>netgraph</code> system for further processing. This allows such things as UDP tunnels to be almost trivially implemented from the command line.</dd>
</dl>
<p>Refer to the section at the end of this man page for more nodes types.</p> <h2>NOTES</h2>
<p>Whether a named node exists can be checked by trying to send a control message to it (e.g., <code>NGM_NODEINFO</code>). If it does not exist, <code>ENOENT</code> will be returned.</p>
<p>All data messages are <var>mbuf chains</var> with the <code>M_PKTHDR</code> flag set.</p>
<p>Nodes are responsible for freeing what they allocate. There are three exceptions:</p>
<ol> <li><var>Mbufs</var> sent across a data link are never to be freed by the sender. In the case of error, they should be considered freed.</li> <li>Messages sent using one of <code>NG_SEND_MSG_*</code>() family macros are freed by the recipient. As in the case above, the addresses associated with the message are freed by whatever allocated them so the recipient should copy them if it wants to keep that information.</li> <li>Both control messages and data are delivered and queued with a <code>netgraph</code> <i>item</i>. The item must be freed using <code>NG_FREE_ITEM</code>(<var>item</var>) or passed on to another node.</li>
</ol> <h2>FILES</h2>
<dl> 
<dt><code>&lt;netgraph/netgraph.h&gt;</code></dt> 
<dd>Definitions for use solely within the kernel by <code>netgraph</code> nodes.</dd> 
<dt><code>&lt;netgraph/ng_message.h&gt;</code></dt> 
<dd>Definitions needed by any file that needs to deal with <code>netgraph</code> messages.</dd> 
<dt><code>&lt;netgraph/ng_socket.h&gt;</code></dt> 
<dd>Definitions needed to use <code>netgraph</code> <var>socket</var> type nodes.</dd> 
<dt><code>&lt;netgraph/ng_&gt;</code>⟨<var>type</var>⟩.h</dt> 
<dd>Definitions needed to use <code>netgraph</code> <var>type</var> nodes, including the type cookie definition.</dd> 
<dt>/boot/kernel/netgraph.ko</dt> 
<dd>The <code>netgraph</code> subsystem loadable KLD module.</dd> 
<dt>/boot/kernel/ng_⟨<var>type</var>⟩.ko</dt> 
<dd>Loadable KLD module for node type <var>type</var>.</dd> 
<dt>src/sys/netgraph/ng_sample.c</dt> 
<dd>Skeleton <code>netgraph</code> node. Use this as a starting point for new node types.</dd>
</dl> <h2>USER MODE SUPPORT</h2>
<p>There is a library for supporting user-mode programs that wish to interact with the <code>netgraph</code> system. See netgraph(3) for details.</p>
<p>Two user-mode support programs, ngctl(8) and nghook(8), are available to assist manual configuration and debugging.</p>
<p>There are a few useful techniques for debugging new node types. First, implementing new node types in user-mode first makes debugging easier. The <var>tee</var> node type is also useful for debugging, especially in conjunction with ngctl(8) and nghook(8).</p>
<p>Also look in /usr/share/examples/netgraph for solutions to several common networking problems, solved using <code>netgraph</code>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-socket/">socket</a>(2), netgraph(3), ng_async(4), ng_atm(4), ng_atmllc(4), ng_bluetooth(4), ng_bpf(4), ng_bridge(4), ng_bt3c(4), ng_btsocket(4), ng_car(4), ng_cisco(4), ng_device(4), ng_echo(4), ng_eiface(4), ng_etf(4), ng_ether(4), ng_frame_relay(4), ng_gif(4), ng_gif_demux(4), ng_h4(4), ng_hci(4), ng_hole(4), ng_hub(4), ng_iface(4), ng_ip_input(4), ng_ipfw(4), ng_ksocket(4), ng_l2cap(4), ng_l2tp(4), ng_lmi(4), ng_mppc(4), ng_nat(4), ng_netflow(4), ng_one2many(4), ng_patch(4), ng_ppp(4), ng_pppoe(4), ng_pptpgre(4), ng_rfc1490(4), ng_socket(4), ng_split(4), ng_sppp(4), ng_sscfu(4), ng_sscop(4), ng_tee(4), ng_tty(4), ng_ubt(4), ng_UI(4), ng_uni(4), ng_vjc(4), ng_vlan(4), ngctl(8), nghook(8)</p> <h2>HISTORY</h2>
<p>The <code>netgraph</code> system was designed and first implemented at Whistle Communications, Inc. in a version of FreeBSD 2.2 customized for the Whistle InterJet. It first made its debut in the main tree in FreeBSD 3.4.</p> <h2>AUTHORS</h2>
<p>Julian Elischer &lt;<a href="mailto:julian@FreeBSD.org">julian@FreeBSD.org</a>&gt;, with contributions by Archie Cobbs &lt;<a href="mailto:archie@FreeBSD.org">archie@FreeBSD.org</a>&gt;.</p>

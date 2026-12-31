---

title: "ibis(1)"
name: "ibis"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ibis/"
description: "ibis – IB management Inband Services - an extended TCL shell"
---

<p>ibis – IB management Inband Services - an extended TCL shell</p> <h2>SYNOPSYS</h2>
<p>ibis [-port_num &lt;port number to attach to&gt;]</p> <h2>DESCRIPTION</h2>
<p><b>ibis</b> is a TCL shell extended with interface for sending and receiving IB management datagrams (MADS). To use this shell you will write TCL code that excersizes the regular TCL command and the special API provided by this extension. Interactive use is also possible and is greatly enhanced if tclreadline package is available on the machine.</p>
<p>The following sub sections provide detailed definition for the API and global objects defined by the extension. The different MADs APIs are group by the management class.</p> <h2>IBIS Constants</h2>
<p>These constants are provided by IBIS:</p> <h3>Log Verbosity Flags</h3>
<dl> 
<dt>[ Constant : int ] $IBIS_LOG_NONE = 0x00</dt> 
 
<dt>[ Constant : int ] $IBIS_LOG_ERROR = 0x01</dt> 
 
<dt>[ Constant : int ] $IBIS_LOG_INFO = 0x02</dt> 
 
<dt>[ Constant : int ] $IBIS_LOG_VERBOSE = 0x04</dt> 
 
<dt>[ Constant : int ] $IBIS_LOG_DEBUG = 0x08</dt> 
 
<dt>[ Constant : int ] $IBIS_LOG_FUNCS = 0x10</dt> 
 
<dt>[ Constant : int ] $IBIS_LOG_FRAMES = 0x20</dt> 

</dl> <h2>IBIS Functions</h2>
<p>This section provide the details about the functions IBIS exposes. They all return 0 on succes.</p>
<dl> 
<dt>[return list] ibis_get_local_ports_info</dt> 
<dd>Return the list of available IB ports with GUID, LID, state and port number.</dd> 
<dt>[ returns int ] ibis_init</dt> 
<dd>Initialize ibis object</dd> 
<dt>[ returns int ] ibis_set_verbosity level</dt> 
<dd>Change the log verbosity</dd> 
<dt>[ returns int ] ibis_set_port guid</dt> 
<dd>Set the port IBIS is attached to and initialize all sub packages. Must be called once during ibis operation.</dd> 
<dt>[ returns new_uint64_t ] ibis_get_port</dt> 
<dd>Provide the GUID of the port IBIS is attached to</dd> 
<dt>[ returns int ] ibis_set_transaction_timeout timeout_ms</dt> 
<dd>Set the transaction time out in [msec]</dd> 
<dt>[ returns int ] ibis_exit</dt> 
<dd>Exit IBIS.</dd> 
<dt>[ returns int ] ibis_puts verbosity msg</dt> 
<dd>Appends a message to the OpenSM log</dd>
</dl> <h3>IBIS Options Object</h3>
<p>The IBIS options are available through the predefined object: ibis_opts. It can be manipulated using the standard Tcl methods: cget and configure. Examples:</p>

<p>ibis_opts cget -force_log_flush</p><p>ibis_opts configure -force_log_flush TRUE</p> <p>The following are the different options that can be configured:</p>
<dl> 
<dt>[ Member data: returns boolean_t * ] -single_thread</dt> 
<dd>Run single threaded</dd> 
<dt>[ Member data: returns boolean_t * ] -force_log_flush</dt> 
<dd>If TRUE - forces flash after each log message (TRUE).</dd> 
<dt>[ Member data: returns uint8_t * ] -log_flags</dt> 
<dd>The log levels to be used</dd> 
<dt>[ Member data: returns char * ] -log_file</dt> 
<dd>The name of the log file to be used.Must be configured before <b>ibis_init</b> is used to make an affect</dd> 
<dt>[ Member data: returns uint64_t * ] -sm_key</dt> 
<dd>The SM_Key to be used when sending SubnetMgt and SubnetAdmin MADs</dd> 
<dt>[ Member data: returns uint64_t * ] -m_key</dt> 
<dd>The M_Key to be used when sending SubnetMgt</dd> 
<dt>[ Member data: returns uint64_t * ] -v_key</dt> 
<dd>The Vendor Key to be used when sending Vendor Specific MADs.</dd>
</dl> <h2>IBPM</h2>
<p>IBPM stands for IB Performance Monitoring MADs. IB provides standard facilities for tracking statistics on every port.</p>
<p>This section provide the details about the functions IBPM exposes. They all return 0 on succes.</p>
<dl> 
<dt>[ returns int ] pmMultiMaxGet</dt> 
<dd>Obtain the maximal number of parallel queries that can be sent</dd> 
<dt>[ returns int ] pmGetPortCounters lid port_select</dt> 
<dd>Send a &quot;PortCounters&quot; query to the given LID and port</dd> 
<dt>[ returns int ] pmGetPortCountersMulti num lid_list port_select_list</dt> 
<dd>Send a batch of &quot;PortCounters&quot; queries to the given list of LIDs and ports. num - defines the number of elements in each list.</dd> 
<dt>[ returns int ] pmGetExtPortCountersMulti num lid_list port_select_list</dt> 
<dd>Send a batch of &quot;ExtendedPortCounters&quot; queries to the given list of LIDs and ports. num - defines the number of elements in each list.</dd> 
<dt>[ returns int ] pmClrAllCounters lid port_select</dt> 
<dd>Sends a command to &quot;clear all counters&quot; on the given LID and port</dd> 
<dt>[ returns int ] pmClrAllCountersMulti num lid_list port_select_list</dt> 
<dd>Send a batch of &quot;clear all counters&quot; commands to the given list of LIDs and ports. num - defines the number of elements in each list.</dd>
</dl> <h2>IBSAC</h2>
<p>IBSAC stands for IB Subnet Administrator (SA) Client. It provide means to query the SA for information about the various objects it manages</p>
<p>The following sections describe the concepts behind the SAC interface and then provides detailed description of each attribute that can be queried.</p> <h3>IBSAC Objects</h3>
<p>IBSAC uses predefined global objects to facilitate SA Queries. Such objects are named sac&lt;Attribute&gt;Query. Each such object exposes a standard set of methods:</p>
<dl> 
<dt>dump</dt> 
<dd>dump out all fields and values for the obejct</dd> 
<dt>cget -&lt;field&gt;:</dt> 
<dd>obtain the value of the given field</dd> 
<dt>configure -&lt;field&gt; &lt;value&gt;:</dt> 
<dd>set the field value</dd> 
<dt>get &lt;comp mask&gt;:</dt> 
<dd>query the SA for one record using the component mask and field values as set on the query object <p>==item getTable &lt;comp mask&gt;:</p> <p>query the SA for all records matching component mask and field values as set on the query object</p> <p>Some SA maintained objects support the &quot;set&quot; and &quot;delete&quot; methods. In that case the following methods are made available on the corresponding query object:</p> <p>==item set &lt;comp mask&gt;:</p> <p>send a <b>set</b> method to the SA with the component mask and field values as set on the query object</p> <p>==item delete &lt;comp mask&gt;:</p> <p>send a <b>delete</b> method to the SA with the component mask and field values as set on the query object</p> <p>==head2 Returned Objects</p> <p>This section describes the values returned from the get/getTable/set/delete methods of the query objects:</p> <p>Each query returns a list (or one) identifiers (pointers) for objects. There identifiers are formatted according to the type of object they point to using the following prefixes:</p> <p>Queries embedding Subnet Management Attributes:</p> </dd> 
<dt>ni:&lt;idx&gt; = node info</dt> 
 
<dt>nr:&lt;idx&gt; = node info record (SA RID + node info)</dt> 
 
<dt>pi:&lt;idx&gt; = port info</dt> 
 
<dt>pir:&lt;idx&gt; = port info record (SA RID + port info)</dt> 
 
<dt>smi:&lt;idx&gt; = SM info</dt> 
 
<dt>smir:&lt;idx&gt; = SM info record (SA RID + SM info)</dt> 
 
<dt>swi:&lt;idx&gt; = switch info</dt> 
 
<dt>swir:&lt;idx&gt; = switch info record (SA RID + switch info)</dt> 
 
<dt>slvt:&lt;idx&gt; = SL to VL table</dt> 
 
<dt>slvr:&lt;idx&gt; = SL to VL table Record (SA RID + SL to VL table)</dt> 
 
<dt>pkt:&lt;idx&gt; = PKey table</dt> 
 
<dt>pkr:&lt;idx&gt; = PKey table record (SA RID + PKey table)</dt> 
<dd>Queries of non embedded attributes:</dd> 
<dt>link:&lt;idx&gt; = link record</dt> 
 
<dt>path:&lt;idx&gt; = path record</dt> 
 
<dt>lft:&lt;idx&gt; = Linear forwarding table</dt> 
 
<dt>mcm:&lt;idx&gt; = Multicast Member Record</dt> 
 
<dt>cpi:&lt;idx&gt; = SA Class Port Info</dt> 
 
<dt>info:&lt;idx&gt; = Inform info (registration of event forwarding)</dt> 
 
<dt>svc:&lt;idx&gt; = Service Record</dt> 
 
<dt>vlarb:&lt;idx&gt;= VL Arbitration table record</dt> 

</dl> <h3>NODE INFO RECORD</h3>
<p>Component mask bits:</p>
<dl> 
<dt>[ Constant : int ] $IB_NR_COMPMASK_LID = 0x1</dt> 
 
<dt>[ Constant : int ] $IB_NR_COMPMASK_RESERVED1 = 0x2</dt> 
 
<dt>[ Constant : int ] $IB_NR_COMPMASK_BASEVERSION = 0x4</dt> 
 
<dt>[ Constant : int ] $IB_NR_COMPMASK_CLASSVERSION = 0x8</dt> 
 
<dt>[ Constant : int ] $IB_NR_COMPMASK_NODETYPE = 0x10</dt> 
 
<dt>[ Constant : int ] $IB_NR_COMPMASK_NUMPORTS = 0x20</dt> 
 
<dt>[ Constant : int ] $IB_NR_COMPMASK_SYSIMAGEGUID = 0x40</dt> 
 
<dt>[ Constant : int ] $IB_NR_COMPMASK_NODEGUID = 0x80</dt> 
 
<dt>[ Constant : int ] $IB_NR_COMPMASK_PORTGUID = 0x100</dt> 
 
<dt>[ Constant : int ] $IB_NR_COMPMASK_PARTCAP = 0x200</dt> 
 
<dt>[ Constant : int ] $IB_NR_COMPMASK_DEVID = 0x400</dt> 
 
<dt>[ Constant : int ] $IB_NR_COMPMASK_REV = 0x800</dt> 
 
<dt>[ Constant : int ] $IB_NR_COMPMASK_PORTNUM = 0x1000</dt> 
 
<dt>[ Constant : int ] $IB_NR_COMPMASK_VENDID = 0x2000</dt> 
 
<dt>[ Constant : int ] $IB_NR_COMPMASK_NODEDESC = 0x4000</dt> 

</dl>
<p>----</p>
<p><i>class sacNodeInfo</i></p>
<p>Fields:</p>
<dl> 
<dt>[ Member data: returns uint8_t * ] -base_version</dt> 
 
<dt>[ Member data: returns uint8_t * ] -class_version</dt> 
 
<dt>[ Member data: returns uint8_t * ] -node_type</dt> 
 
<dt>[ Member data: returns uint8_t * ] -num_ports</dt> 
 
<dt>[ Member data: returns ib_net64_t * ] -sys_guid</dt> 
 
<dt>[ Member data: returns ib_net64_t * ] -node_guid</dt> 
 
<dt>[ Member data: returns ib_net64_t * ] -port_guid</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -partition_cap</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -device_id</dt> 
 
<dt>[ Member data: returns ib_net32_t * ] -revision</dt> 
 
<dt>[ Member data: returns ib_net32_t * ] -port_num_vendor_id</dt> 
 
<dt>[ Member : returns void ] delete</dt> 

</dl>
<p>----</p>
<p><i>class sacNodeRec</i></p>
<p>RID Fields:</p>
<dl> 
<dt>[ Member data: returns ib_net16_t * ] -lid</dt> 
 
<dt>[ Member data: returns sacNodeInfo * ] -node_info</dt> 
 
<dt>[ Member data: returns ib_node_desc_t * ] -node_desc</dt> 

</dl>
<p>Methods:</p>
<dl> 
<dt>[ Member : returns char * ] get comp_mask</dt> 
 
<dt>[ Member : returns char * ] getTable comp_mask</dt> 
 
<dt>[ Member : returns void ] delete</dt> 

</dl> <h3>PORT INFO RECORD</h3>
<p>Component mask bits:</p>
<dl> 
<dt>[ Constant : char * ] $IB_PIR_COMPMASK_LID = 0x1</dt> 
 
<dt>[ Constant : char * ] $IB_PIR_COMPMASK_PORTNUM = 0x2</dt> 
 
<dt>[ Constant : char * ] $IB_PIR_COMPMASK_RESV1 = 0x4</dt> 
 
<dt>[ Constant : char * ] $IB_PIR_COMPMASK_MKEY = 0x8</dt> 
 
<dt>[ Constant : int ] $IB_PIR_COMPMASK_GIDPRE = 0x10</dt> 
 
<dt>[ Constant : int ] $IB_PIR_COMPMASK_BASELID = 0x20</dt> 
 
<dt>[ Constant : int ] $IB_PIR_COMPMASK_SMLID = 0x40</dt> 
 
<dt>[ Constant : int ] $IB_PIR_COMPMASK_CAPMASK = 0x80</dt> 
 
<dt>[ Constant : int ] $IB_PIR_COMPMASK_DIAGCODE = 0x100</dt> 
 
<dt>[ Constant : int ] $IB_PIR_COMPMASK_MKEYLEASEPRD = 0x200</dt> 
 
<dt>[ Constant : int ] $IB_PIR_COMPMASK_LOCALPORTNUM = 0x400</dt> 
 
<dt>[ Constant : int ] $IB_PIR_COMPMASK_LNKWIDTHSUPPORT = 0x800</dt> 
 
<dt>[ Constant : int ] $IB_PIR_COMPMASK_LNKWIDTHACTIVE = 0x1000</dt> 
 
<dt>[ Constant : int ] $IB_PIR_COMPMASK_LINKWIDTHENABLED = 0x2000</dt> 
 
<dt>[ Constant : int ] $IB_PIR_COMPMASK_LNKSPEEDSUPPORT = 0x4000</dt> 
 
<dt>[ Constant : int ] $IB_PIR_COMPMASK_PORTSTATE = 0x10000</dt> 
 
<dt>[ Constant : int ] $IB_PIR_COMPMASK_PORTPHYSTATE = 0x20000</dt> 
 
<dt>[ Constant : int ] $IB_PIR_COMPMASK_LINKDWNDFLTSTATE = 0x40000</dt> 
 
<dt>[ Constant : int ] $IB_PIR_COMPMASK_MKEYPROTBITS = 0x80000</dt> 
 
<dt>[ Constant : int ] $IB_PIR_COMPMASK_LMC = 0x100000</dt> 
 
<dt>[ Constant : int ] $IB_PIR_COMPMASK_LINKSPEEDACTIVE = 0x200000</dt> 
 
<dt>[ Constant : int ] $IB_PIR_COMPMASK_LINKSPEEDENABLE = 0x400000</dt> 
 
<dt>[ Constant : int ] $IB_PIR_COMPMASK_NEIGHBORMTU = 0x800000</dt> 
 
<dt>[ Constant : int ] $IB_PIR_COMPMASK_MASTERSMSL = 0x1000000</dt> 
 
<dt>[ Constant : int ] $IB_PIR_COMPMASK_VLCAP = 0x2000000</dt> 
 
<dt>[ Constant : int ] $IB_PIR_COMPMASK_INITTYPE = 0x4000000</dt> 
 
<dt>[ Constant : int ] $IB_PIR_COMPMASK_VLHIGHLIMIT = 0x8000000</dt> 
 
<dt>[ Constant : int ] $IB_PIR_COMPMASK_VLARBHIGHCAP = 0x10000000</dt> 
 
<dt>[ Constant : int ] $IB_PIR_COMPMASK_VLARBLOWCAP = 0x20000000</dt> 
 
<dt>[ Constant : int ] $IB_PIR_COMPMASK_INITTYPEREPLY = 0x40000000</dt> 
 
<dt>[ Constant : int ] $IB_PIR_COMPMASK_MTUCAP = 0x80000000</dt> 
 
<dt>[ Constant : char * ] $IB_PIR_COMPMASK_VLSTALLCNT = 0x100000000</dt> 
 
<dt>[ Constant : char * ] $IB_PIR_COMPMASK_HOQLIFE = 0x200000000</dt> 
 
<dt>[ Constant : char * ] $IB_PIR_COMPMASK_OPVLS = 0x400000000</dt> 
 
<dt>[ Constant : char * ] $IB_PIR_COMPMASK_PARENFIN = 0x800000000</dt> 
 
<dt>[ Constant : char * ] $IB_PIR_COMPMASK_PARENFOUT = 0x1000000000</dt> 
 
<dt>[ Constant : char * ] $IB_PIR_COMPMASK_FILTERRAWIN = 0x2000000000</dt> 
 
<dt>[ Constant : char * ] $IB_PIR_COMPMASK_FILTERRAWOUT = 0x4000000000</dt> 
 
<dt>[ Constant : char * ] $IB_PIR_COMPMASK_MKEYVIO = 0x8000000000</dt> 
 
<dt>[ Constant : char * ] $IB_PIR_COMPMASK_PKEYVIO = 0x10000000000</dt> 
 
<dt>[ Constant : char * ] $IB_PIR_COMPMASK_QKEYVIO = 0x20000000000</dt> 
 
<dt>[ Constant : char * ] $IB_PIR_COMPMASK_GUIDCAP = 0x40000000000</dt> 
 
<dt>[ Constant : char * ] $IB_PIR_COMPMASK_RESV2 = 0x80000000000</dt> 
 
<dt>[ Constant : char * ] $IB_PIR_COMPMASK_SUBNTO = 0x100000000000</dt> 
 
<dt>[ Constant : char * ] $IB_PIR_COMPMASK_RESV3 = 0x200000000000</dt> 
 
<dt>[ Constant : char * ] $IB_PIR_COMPMASK_RESPTIME = 0x400000000000</dt> 
 
<dt>[ Constant : char * ] $IB_PIR_COMPMASK_LOCALPHYERR = 0x800000000000</dt> 
 
<dt>[ Constant : char * ] $IB_PIR_COMPMASK_OVERRUNERR = 0x1000000000000</dt> 

</dl>
<p>----</p>
<p><i>class sacPortInfo</i></p>
<p>Fields:</p>
<dl> 
<dt>[ Member data: returns ib_net64_t * ] -m_key</dt> 
 
<dt>[ Member data: returns ib_net64_t * ] -subnet_prefix</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -base_lid</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -master_sm_base_lid</dt> 
 
<dt>[ Member data: returns ib_net32_t * ] -capability_mask</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -diag_code</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -m_key_lease_period</dt> 
 
<dt>[ Member data: returns uint8_t * ] -local_port_num</dt> 
 
<dt>[ Member data: returns uint8_t * ] -link_width_enabled</dt> 
 
<dt>[ Member data: returns uint8_t * ] -link_width_supported</dt> 
 
<dt>[ Member data: returns uint8_t * ] -link_width_active</dt> 
 
<dt>[ Member data: returns uint8_t * ] -state_info1</dt> 
<dd>LinkSpeedSupported and PortState</dd> 
<dt>[ Member data: returns uint8_t * ] -state_info2</dt> 
<dd>PortPhysState and LinkDownDefaultState</dd> 
<dt>[ Member data: returns uint8_t * ] -mkey_lmc</dt> 
 
<dt>[ Member data: returns uint8_t * ] -link_speed</dt> 
<dd>LinkSpeedEnabled and LinkSpeedActive</dd> 
<dt>[ Member data: returns uint8_t * ] -mtu_smsl</dt> 
 
<dt>[ Member data: returns uint8_t * ] -vl_cap</dt> 
<dd>VlCap and InitType</dd> 
<dt>[ Member data: returns uint8_t * ] -vl_high_limit</dt> 
 
<dt>[ Member data: returns uint8_t * ] -vl_arb_high_cap</dt> 
 
<dt>[ Member data: returns uint8_t * ] -vl_arb_low_cap</dt> 
 
<dt>[ Member data: returns uint8_t * ] -mtu_cap</dt> 
 
<dt>[ Member data: returns uint8_t * ] -vl_stall_life</dt> 
 
<dt>[ Member data: returns uint8_t * ] -vl_enforce</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -m_key_violations</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -p_key_violations</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -q_key_violations</dt> 
 
<dt>[ Member data: returns uint8_t * ] -guid_cap</dt> 
 
<dt>[ Member data: returns uint8_t * ] -subnet_timeout</dt> 
 
<dt>[ Member data: returns uint8_t * ] -resp_time_value</dt> 
 
<dt>[ Member data: returns uint8_t * ] -error_threshold</dt> 
 
<dt>[ Member : returns void ] delete</dt> 

</dl>
<p>----</p>
<p><i>class sacPortRec</i></p>
<p>RID Fields:</p>
<dl> 
<dt>[ Member data: returns ib_net16_t * ] -lid</dt> 
 
<dt>[ Member data: returns uint8_t * ] -port_num</dt> 
 
<dt>[ Member data: returns sacPortInfo * ] -port_info</dt> 

</dl>
<p>Methods:</p>
<dl> 
<dt>[ Member : returns char * ] get comp_mask</dt> 
 
<dt>[ Member : returns char * ] getTable comp_mask</dt> 
 
<dt>[ Member : returns void ] delete</dt> 

</dl> <h3>SM INFO RECORD</h3>
<p>Component mask bits:</p>
<dl> 
<dt>[ Constant : char * ] $IB_SMR_COMPMASK_LID = 0x1</dt> 
 
<dt>[ Constant : char * ] $IB_SMR_COMPMASK_GUID = 0x2</dt> 
 
<dt>[ Constant : char * ] $IB_SMR_COMPMASK_SM_KEY = 0x4</dt> 
 
<dt>[ Constant : char * ] $IB_SMR_COMPMASK_ACT_COUNT = 0x8</dt> 
 
<dt>[ Constant : int ] $IB_SMR_COMPMASK_STATE = 0x10</dt> 
 
<dt>[ Constant : int ] $IB_SMR_COMPMASK_PRI = 0x20</dt> 

</dl>
<p>----</p>
<p><i>class sacSmInfo</i></p>
<p>Fields:</p>
<dl> 
<dt>[ Member data: returns ib_net64_t * ] -guid</dt> 
 
<dt>[ Member data: returns ib_net64_t * ] -sm_key</dt> 
 
<dt>[ Member data: returns ib_net32_t * ] -act_count</dt> 
 
<dt>[ Member data: returns uint8_t * ] -pri_state</dt> 
 
<dt>[ Member : returns void ] delete</dt> 

</dl>
<p>----</p>
<p><i>class sacSmRec</i></p>
<p>RID Fields:</p>
<dl> 
<dt>[ Member data: returns ib_net16_t * ] -lid</dt> 
 
<dt>[ Member data: returns sacSmInfo * ] -sm_info</dt> 

</dl>
<p>Methods:</p>
<dl> 
<dt>[ Member : returns char * ] get comp_mask</dt> 
 
<dt>[ Member : returns char * ] getTable comp_mask</dt> 
 
<dt>[ Member : returns void ] delete</dt> 

</dl> <h3>SWITCH INFO RECORD</h3>
<p>Component mask bits:</p>
<dl> 
<dt>[ Constant : char * ] $IB_SWR_COMPMASK_LID = 0x1</dt> 
 
<dt>[ Constant : char * ] $IB_SWR_COMPMASK_LIN_CAP = 0x2</dt> 
 
<dt>[ Constant : char * ] $IB_SWR_COMPMASK_RAND_CAP = 0x4</dt> 
 
<dt>[ Constant : char * ] $IB_SWR_COMPMASK_MCAST_CAP = 0x8</dt> 
 
<dt>[ Constant : char * ] $IB_SWR_COMPMASK_LIN_TOP = 0x10</dt> 
 
<dt>[ Constant : char * ] $IB_SWR_COMPMASK_DEF_PORT = 0x20</dt> 
 
<dt>[ Constant : char * ] $IB_SWR_COMPMASK_DEF_MCAST_PRI = 0x40</dt> 
 
<dt>[ Constant : char * ] $IB_SWR_COMPMASK_DEF_MCAST_NOT = 0x80</dt> 
 
<dt>[ Constant : char * ] $IB_SWR_COMPMASK_STATE = 0x100</dt> 
 
<dt>[ Constant : char * ] $IB_SWR_COMPMASK_LIFE = 0x200</dt> 
 
<dt>[ Constant : char * ] $IB_SWR_COMPMASK_LMC = 0x400</dt> 
 
<dt>[ Constant : char * ] $IB_SWR_COMPMASK_ENFORCE_CAP = 0x800</dt> 
 
<dt>[ Constant : char * ] $IB_SWR_COMPMASK_FLAGS = 0x1000</dt> 

</dl>
<p>----</p>
<p><i>class sacSwInfo</i></p>
<p>Fields:</p>
<dl> 
<dt>[ Member data: returns ib_net16_t * ] -lin_cap</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -rand_cap</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -mcast_cap</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -lin_top</dt> 
 
<dt>[ Member data: returns uint8_t * ] -def_port</dt> 
 
<dt>[ Member data: returns uint8_t * ] -def_mcast_pri_port</dt> 
 
<dt>[ Member data: returns uint8_t * ] -def_mcast_not_port</dt> 
 
<dt>[ Member data: returns uint8_t * ] -life_state</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -lids_per_port</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -enforce_cap</dt> 
 
<dt>[ Member data: returns uint8_t * ] -flags</dt> 
 
<dt>[ Member : returns void ] delete</dt> 

</dl>
<p>----</p>
<p><i>class sacSwRec</i></p>
<p>RID Fields:</p>
<dl> 
<dt>[ Member data: returns ib_net16_t * ] -lid</dt> 
 
<dt>[ Member data: returns sacSwInfo * ] -switch_info</dt> 

</dl>
<p>Methods:</p>
<dl> 
<dt>[ Member : returns char * ] get comp_mask</dt> 
 
<dt>[ Member : returns char * ] getTable comp_mask</dt> 
 
<dt>[ Member : returns void ] delete</dt> 

</dl> <h3>LINK RECORD</h3>
<p>Component mask bits:</p>
<dl> 
<dt>[ Constant : int ] $IB_LR_COMPMASK_FROM_LID = 0x1</dt> 
 
<dt>[ Constant : int ] $IB_LR_COMPMASK_FROM_PORT = 0x2</dt> 
 
<dt>[ Constant : int ] $IB_LR_COMPMASK_TO_PORT = 0x4</dt> 
 
<dt>[ Constant : int ] $IB_LR_COMPMASK_TO_LID = 0x8</dt> 

</dl>
<p>----</p>
<p><i>class sacLinkRec</i></p>
<p>Fields:</p>
<dl> 
<dt>[ Member data: returns ib_net16_t * ] -from_lid</dt> 
 
<dt>[ Member data: returns uint8_t * ] -from_port_num</dt> 
 
<dt>[ Member data: returns uint8_t * ] -to_port_num</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -to_lid</dt> 

</dl>
<p>Methods:</p>
<dl> 
<dt>[ Member : returns char * ] get comp_mask</dt> 
 
<dt>[ Member : returns char * ] getTable comp_mask</dt> 
 
<dt>[ Member : returns void ] delete</dt> 

</dl> <h3>PATH RECORD</h3>
<p>Component mask bits:</p>
<dl> 
<dt>[ Constant : int ] $IB_PR_COMPMASK_DGID = 0x4</dt> 
 
<dt>[ Constant : int ] $IB_PR_COMPMASK_SGID = 0x8</dt> 
 
<dt>[ Constant : int ] $IB_PR_COMPMASK_DLID = 0x10</dt> 
 
<dt>[ Constant : int ] $IB_PR_COMPMASK_SLID = 0x20</dt> 
 
<dt>[ Constant : int ] $IB_PR_COMPMASK_RAWTRAFIC = 0x40</dt> 
 
<dt>[ Constant : int ] $IB_PR_COMPMASK_RESV0 = 0x80</dt> 
 
<dt>[ Constant : int ] $IB_PR_COMPMASK_FLOWLABEL = 0x100</dt> 
 
<dt>[ Constant : int ] $IB_PR_COMPMASK_HOPLIMIT = 0x200</dt> 
 
<dt>[ Constant : int ] $IB_PR_COMPMASK_TCLASS = 0x400</dt> 
 
<dt>[ Constant : int ] $IB_PR_COMPMASK_REVERSIBLE = 0x800</dt> 
 
<dt>[ Constant : int ] $IB_PR_COMPMASK_NUMBPATH = 0x1000</dt> 
 
<dt>[ Constant : int ] $IB_PR_COMPMASK_PKEY = 0x2000</dt> 
 
<dt>[ Constant : int ] $IB_PR_COMPMASK_RESV1 = 0x4000</dt> 
 
<dt>[ Constant : int ] $IB_PR_COMPMASK_SL = 0x8000</dt> 
 
<dt>[ Constant : int ] $IB_PR_COMPMASK_MTUSELEC = 0x10000</dt> 
 
<dt>[ Constant : int ] $IB_PR_COMPMASK_MTU = 0x20000</dt> 
 
<dt>[ Constant : int ] $IB_PR_COMPMASK_RATESELEC = 0x40000</dt> 
 
<dt>[ Constant : int ] $IB_PR_COMPMASK_RATE = 0x80000</dt> 
 
<dt>[ Constant : int ] $IB_PR_COMPMASK_PKTLIFETIMESELEC = 0x100000</dt> 
 
<dt>[ Constant : int ] $IB_PR_COMPMASK_PFTLIFETIME = 0x200000</dt> 

</dl>
<p>----</p>
<p><i>class sacPathRec</i></p>
<p>Fields:</p>
<dl> 
<dt>[ Member data: returns ib_gid_t * ] -dgid</dt> 
 
<dt>[ Member data: returns ib_gid_t * ] -sgid</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -dlid</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -slid</dt> 
 
<dt>[ Member data: returns ib_net32_t * ] -hop_flow_raw</dt> 
 
<dt>[ Member data: returns uint8_t * ] -tclass</dt> 
 
<dt>[ Member data: returns uint8_t * ] -num_path</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -pkey</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -sl</dt> 
 
<dt>[ Member data: returns uint8_t * ] -mtu</dt> 
 
<dt>[ Member data: returns uint8_t * ] -rate</dt> 
 
<dt>[ Member data: returns uint8_t * ] -pkt_life</dt> 
 
<dt>[ Member data: returns uint8_t * ] -preference</dt> 

</dl>
<p>Methds:</p>
<dl> 
<dt>[ Member : returns char * ] get comp_mask</dt> 
 
<dt>[ Member : returns char * ] getTable comp_mask</dt> 
 
<dt>[ Member : returns void ] delete</dt> 

</dl> <h3>LINEAR FORWARDING TABLE</h3>
<p>Component mask bits:</p>
<dl> 
<dt>[ Constant : char * ] $IB_LFT_COMPMASK_LID = 0x1</dt> 
 
<dt>[ Constant : char * ] $IB_LFT_COMPMASK_BLOCK = 0x2</dt> 

</dl>
<p>----</p>
<p><i>class sacLFTRec</i></p>
<p>Fields:</p>
<dl> 
<dt>[ Member data: returns ib_net16_t * ] -lid</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -block_num</dt> 
 
<dt>[ Member data: returns ib_lft_t * ] -lft</dt> 

</dl>
<p>Methods:</p>
<dl> 
<dt>[ Member : returns char * ] get comp_mask</dt> 
 
<dt>[ Member : returns char * ] getTable comp_mask</dt> 
 
<dt>[ Member : returns void ] delete</dt> 

</dl> <h3>MULTICAST MEMBER RECORD</h3>
<p>Component mask bits:</p>
<dl> 
<dt>[ Constant : char * ] $IB_MCR_COMPMASK_GID = 0x1</dt> 
 
<dt>[ Constant : char * ] $IB_MCR_COMPMASK_MGID = 0x1</dt> 
 
<dt>[ Constant : char * ] $IB_MCR_COMPMASK_PORT_GID = 0x2</dt> 
 
<dt>[ Constant : char * ] $IB_MCR_COMPMASK_QKEY = 0x4</dt> 
 
<dt>[ Constant : char * ] $IB_MCR_COMPMASK_MLID = 0x8</dt> 
 
<dt>[ Constant : char * ] $IB_MCR_COMPMASK_MTU_SEL = 0x10</dt> 
 
<dt>[ Constant : char * ] $IB_MCR_COMPMASK_MTU = 0x20</dt> 
 
<dt>[ Constant : char * ] $IB_MCR_COMPMASK_TCLASS = 0x40</dt> 
 
<dt>[ Constant : char * ] $IB_MCR_COMPMASK_PKEY = 0x80</dt> 
 
<dt>[ Constant : char * ] $IB_MCR_COMPMASK_RATE_SEL = 0x100</dt> 
 
<dt>[ Constant : char * ] $IB_MCR_COMPMASK_RATE = 0x200</dt> 
 
<dt>[ Constant : char * ] $IB_MCR_COMPMASK_LIFE_SEL = 0x400</dt> 
 
<dt>[ Constant : char * ] $IB_MCR_COMPMASK_LIFE = 0x800</dt> 
 
<dt>[ Constant : char * ] $IB_MCR_COMPMASK_SL = 0x1000</dt> 
 
<dt>[ Constant : char * ] $IB_MCR_COMPMASK_FLOW = 0x2000</dt> 
 
<dt>[ Constant : char * ] $IB_MCR_COMPMASK_HOP = 0x4000</dt> 
 
<dt>[ Constant : char * ] $IB_MCR_COMPMASK_SCOPE = 0x8000</dt> 
 
<dt>[ Constant : char * ] $IB_MCR_COMPMASK_JOIN_STATE = 0x10000</dt> 
 
<dt>[ Constant : char * ] $IB_MCR_COMPMASK_PROXY = 0x20000</dt> 

</dl>
<p>----</p>
<p><i>class sacMCMRec</i></p>
<p>Fields:</p>
<dl> 
<dt>[ Member data: returns ib_gid_t * ] -mgid</dt> 
 
<dt>[ Member data: returns ib_gid_t * ] -port_gid</dt> 
 
<dt>[ Member data: returns ib_net32_t * ] -qkey</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -mlid</dt> 
 
<dt>[ Member data: returns uint8_t * ] -mtu</dt> 
 
<dt>[ Member data: returns uint8_t * ] -tclass</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -pkey</dt> 
 
<dt>[ Member data: returns uint8_t * ] -rate</dt> 
 
<dt>[ Member data: returns uint8_t * ] -pkt_life</dt> 
 
<dt>[ Member data: returns ib_net32_t * ] -sl_flow_hop</dt> 
 
<dt>[ Member data: returns uint8_t * ] -scope_state</dt> 

</dl>
<p>Methods:</p>
<dl> 
<dt>[ Member : returns char * ] get comp_mask</dt> 
 
<dt>[ Member : returns char * ] getTable comp_mask</dt> 
 
<dt>[ Member : returns char * ] set comp_mask</dt> 
 
<dt>[ Member : returns char * ] del comp_mask</dt> 
 
<dt>[ Member : returns int ] proxy_join_get</dt> 
<dd>Instead of simple field cget</dd> 
<dt>[ Member : returns void ] proxy_join_set proxy_join</dt> 
<dd>Instead of simple field configure</dd> 
<dt>[ Member : returns void ] obj_delete</dt> 
<dd>Delete the object</dd>
</dl> <h3>SA CLASS PORT INFO</h3>
<p>----</p>
<p><i>class sacClassPortInfo</i></p>
<p>Fields:</p>
<dl> 
<dt>[ Member data: returns uint8_t * ] -base_ver</dt> 
 
<dt>[ Member data: returns uint8_t * ] -class_ver</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -cap_mask</dt> 
 
<dt>[ Member data: returns ib_net32_t * ] -resp_time_val</dt> 
 
<dt>[ Member data: returns ib_gid_t * ] -redir_gid</dt> 
 
<dt>[ Member data: returns ib_net32_t * ] -redir_tc_sl_fl</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -redir_lid</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -redir_pkey</dt> 
 
<dt>[ Member data: returns ib_net32_t * ] -redir_qp</dt> 
 
<dt>[ Member data: returns ib_net32_t * ] -redir_qkey</dt> 
 
<dt>[ Member data: returns ib_gid_t * ] -trap_gid</dt> 
 
<dt>[ Member data: returns ib_net32_t * ] -trap_tc_sl_fl</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -trap_lid</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -trap_pkey</dt> 
 
<dt>[ Member data: returns ib_net32_t * ] -trap_hop_qp</dt> 
 
<dt>[ Member data: returns ib_net32_t * ] -trap_qkey</dt> 

</dl>
<p>Methods:</p>
<dl> 
<dt>[ Member : returns char * ] get</dt> 
 
<dt>[ Member : returns void ] delete</dt> 

</dl> <h3>INFORM INFO RECORD</h3>
<p>The inform Info is built with hierarchy of objects. So several classes are defined.</p>
<p>----</p>
<p><i>class sacInformInfo</i></p>
<p>Fields:</p>
<dl> 
<dt>[ Member data: returns ib_gid_t * ] -gid</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -lid_range_begin</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -lid_range_end</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -reserved1</dt> 
 
<dt>[ Member data: returns uint8_t * ] -is_generic</dt> 
 
<dt>[ Member data: returns uint8_t * ] -subscribe</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -trap_type</dt> 
 
<dt>[ Member data: returns sacInformInfo_g_or_v * ] -g_or_v</dt> 

</dl>
<p>Methods:</p>
<dl> 
<dt>[ Member : returns char * ] set</dt> 
 
<dt>[ Member : returns void ] delete</dt> 

</dl>
<p>----</p>
<p><i>class sacInformInfo_g_or_v</i></p>
<p>Fields:</p>
<dl> 
<dt>[ Member data: returns sacInformInfo_g_or_v_generic * ] -generic</dt> 
 
<dt>[ Member data: returns sacInformInfo_g_or_v_vend * ] -vend</dt> 

</dl>
<p>----</p>
<p><i>class sacInformInfo_g_or_v_generic</i></p>
<p>Fields:</p>
<dl> 
<dt>[ Member data: returns ib_net16_t * ] -trap_num</dt> 
 
<dt>[ Member data: returns ib_net32_t * ] -qpn_resp_time_val</dt> 
 
<dt>[ Member data: returns uint8_t * ] -reserved2</dt> 
 
<dt>[ Member data: returns uint8_t * ] -node_type_msb</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -node_type_lsb</dt> 

</dl>
<p>----</p>
<p><i>class sacInformInfo_g_or_v_vend</i></p>
<p>Fields:</p>
<dl> 
<dt>[ Member data: returns ib_net16_t * ] -dev_id</dt> 
 
<dt>[ Member data: returns ib_net32_t * ] -qpn_resp_time_val</dt> 
 
<dt>[ Member data: returns uint8_t * ] -reserved2</dt> 
 
<dt>[ Member data: returns uint8_t * ] -vendor_id_msb</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -vendor_id_lsb</dt> 

</dl> <h3>SERVICE RECORD</h3>
<p>Component mask bits:</p>
<dl> 
<dt>[ Constant : char * ] $IB_SR_COMPMASK_SID = 0x1</dt> 
 
<dt>[ Constant : char * ] $IB_SR_COMPMASK_SGID = 0x1</dt> 
 
<dt>[ Constant : char * ] $IB_SR_COMPMASK_SPKEY = 0x2</dt> 
 
<dt>[ Constant : char * ] $IB_SR_COMPMASK_RES1 = 0x4</dt> 
 
<dt>[ Constant : char * ] $IB_SR_COMPMASK_SLEASE = 0x8</dt> 
 
<dt>[ Constant : char * ] $IB_SR_COMPMASK_SKEY = 0x10</dt> 
 
<dt>[ Constant : char * ] $IB_SR_COMPMASK_SNAME = 0x20</dt> 
 
<dt>[ Constant : char * ] $IB_SR_COMPMASK_SDATA8_0 = 0x40</dt> 
 
<dt>[ Constant : char * ] $IB_SR_COMPMASK_SDATA8_1 = 0x80</dt> 
 
<dt>[ Constant : char * ] $IB_SR_COMPMASK_SDATA8_2 = 0x100</dt> 
 
<dt>[ Constant : char * ] $IB_SR_COMPMASK_SDATA8_3 = 0x200</dt> 
 
<dt>[ Constant : char * ] $IB_SR_COMPMASK_SDATA8_4 = 0x400</dt> 
 
<dt>[ Constant : char * ] $IB_SR_COMPMASK_SDATA8_5 = 0x800</dt> 
 
<dt>[ Constant : char * ] $IB_SR_COMPMASK_SDATA8_6 = 0x1000</dt> 
 
<dt>[ Constant : char * ] $IB_SR_COMPMASK_SDATA8_7 = 0x2000</dt> 
 
<dt>[ Constant : char * ] $IB_SR_COMPMASK_SDATA8_8 = 0x4000</dt> 
 
<dt>[ Constant : char * ] $IB_SR_COMPMASK_SDATA8_9 = 0x8000</dt> 
 
<dt>[ Constant : char * ] $IB_SR_COMPMASK_SDATA8_10 = 0x10000</dt> 
 
<dt>[ Constant : char * ] $IB_SR_COMPMASK_SDATA8_11 = 0x20000</dt> 
 
<dt>[ Constant : char * ] $IB_SR_COMPMASK_SDATA8_12 = 0x40000</dt> 
 
<dt>[ Constant : char * ] $IB_SR_COMPMASK_SDATA8_13 = 0x80000</dt> 
 
<dt>[ Constant : char * ] $IB_SR_COMPMASK_SDATA8_14 = 0x100000</dt> 
 
<dt>[ Constant : char * ] $IB_SR_COMPMASK_SDATA8_15 = 0x200000</dt> 
 
<dt>[ Constant : char * ] $IB_SR_COMPMASK_SDATA16_0 = 0x400000</dt> 
 
<dt>[ Constant : char * ] $IB_SR_COMPMASK_SDATA16_1 = 0x800000</dt> 
 
<dt>[ Constant : char * ] $IB_SR_COMPMASK_SDATA16_2 = 0x1000000</dt> 
 
<dt>[ Constant : char * ] $IB_SR_COMPMASK_SDATA16_3 = 0x2000000</dt> 
 
<dt>[ Constant : char * ] $IB_SR_COMPMASK_SDATA16_4 = 0x4000000</dt> 
 
<dt>[ Constant : char * ] $IB_SR_COMPMASK_SDATA16_5 = 0x8000000</dt> 
 
<dt>[ Constant : char * ] $IB_SR_COMPMASK_SDATA16_6 = 0x10000000</dt> 
 
<dt>[ Constant : char * ] $IB_SR_COMPMASK_SDATA16_7 = 0x20000000</dt> 
 
<dt>[ Constant : char * ] $IB_SR_COMPMASK_SDATA32_0 = 0x40000000</dt> 
 
<dt>[ Constant : char * ] $IB_SR_COMPMASK_SDATA32_1 = 0x80000000</dt> 
 
<dt>[ Constant : char * ] $IB_SR_COMPMASK_SDATA32_2 = 0x100000000</dt> 
 
<dt>[ Constant : char * ] $IB_SR_COMPMASK_SDATA32_3 = 0x200000000</dt> 
 
<dt>[ Constant : char * ] $IB_SR_COMPMASK_SDATA64_0 = 0x400000000</dt> 
 
<dt>[ Constant : char * ] $IB_SR_COMPMASK_SDATA64_1 = 0x800000000</dt> 

</dl>
<p>----</p>
<p><i>class sacServiceRec</i></p>
<p>Fields:</p>
<dl> 
<dt>[ Member data: returns ib_net64_t * ] -service_id</dt> 
 
<dt>[ Member data: returns ib_gid_t * ] -service_gid</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -service_pkey</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -resv</dt> 
 
<dt>[ Member data: returns ib_net32_t * ] -service_lease</dt> 
 
<dt>[ Member data: returns uint8_array_t * ] -service_key</dt> 
 
<dt>[ Member data: returns ib_svc_name_t * ] -service_name</dt> 
 
<dt>[ Member data: returns uint8_array_t * ] -service_data8</dt> 
 
<dt>[ Member data: returns ib_net16_array_t * ] -service_data16</dt> 
 
<dt>[ Member data: returns ib_net32_array_t * ] -service_data32</dt> 
 
<dt>[ Member data: returns ib_net64_array_t * ] -service_data64</dt> 

</dl>
<p>Methods:</p>
<dl> 
<dt>[ Member : returns char * ] get comp_mask</dt> 
 
<dt>[ Member : returns char * ] set comp_mask</dt> 
 
<dt>[ Member : returns char * ] getTable comp_mask</dt> 
 
<dt>[ Member : returns char * ] delete comp_mask</dt> 
 
<dt>[ Member : returns void ] obj_delete</dt> 

</dl> <h3>SL to VL TABLE RECORD</h3>
<p>Component mask bits:</p>
<dl> 
<dt>[ Constant : char * ] $IB_SLVL_COMPMASK_LID = 0x1</dt> 
 
<dt>[ Constant : char * ] $IB_SLVL_COMPMASK_IN_PORT = 0x2</dt> 
 
<dt>[ Constant : char * ] $IB_SLVL_COMPMASK_OUT_PORT = 0x4</dt> 

</dl>
<p>----</p>
<p><i>class sacSlVlTbl</i></p>
<dl> 
<dt>[ Member data: returns uint8_array_t * ] -raw_vl_by_sl</dt> 

</dl>
<p>----</p>
<p><i>class sacSlVlRec</i></p>
<p>RID Fields:</p>
<dl> 
<dt>[ Member data: returns ib_net16_t * ] -lid</dt> 
<dd>for CA: lid of port, for switch lid of port 0</dd> 
<dt>[ Member data: returns uint8_t * ] -in_port_num</dt> 
<dd>reserved for CA's</dd> 
<dt>[ Member data: returns uint8_t * ] -out_port_num</dt> 
<dd>reserved for CA's</dd> 
<dt>[ Member data: returns uint32_t * ] -resv</dt> 
 
<dt>[ Member data: returns sacSlVlTbl * ] -slvl_tbl</dt> 

</dl>
<p>Methods:</p>
<dl> 
<dt>[ Member : returns char * ] get comp_mask</dt> 
 
<dt>[ Member : returns char * ] getTable comp_mask</dt> 
 
<dt>[ Member : returns void ] delete</dt> 

</dl> <h3>VL ARBITRATION TABLE RECORD</h3>
<p>Component mask bits:</p>
<dl> 
<dt>[ Constant : char * ] $IB_VLA_COMPMASK_LID = 0x1</dt> 
 
<dt>[ Constant : char * ] $IB_VLA_COMPMASK_OUT_PORT = 0x2</dt> 
 
<dt>[ Constant : char * ] $IB_VLA_COMPMASK_BLOCK = 0x4</dt> 

</dl>
<p>----</p>
<p><i>class sacVlArbRec</i></p>
<p>Fields:</p>
<dl> 
<dt>[ Member data: returns ib_net16_t * ] -lid</dt> 
<dd>for CA: lid of port, for switch lid of port 0</dd> 
<dt>[ Member data: returns uint8_t * ] -port_num</dt> 
 
<dt>[ Member data: returns uint8_t * ] -block_num</dt> 
 
<dt>[ Member data: returns uint32_t * ] -reserved</dt> 
 
<dt>[ Member data: returns sac_vl_arb_tbl_t * ] -vl_arb_tbl</dt> 

</dl>
<p>Methods:</p>
<dl> 
<dt>[ Member : returns char * ] get comp_mask</dt> 
 
<dt>[ Member : returns char * ] getTable comp_mask</dt> 
 
<dt>[ Member : returns void ] delete</dt> 

</dl> <h3>PKEY TABLE RECORD</h3>
<p>Component mask bits:</p>
<dl> 
<dt>[ Constant : char * ] $IB_PKEY_COMPMASK_LID = 0x1</dt> 
 
<dt>[ Constant : char * ] $IB_PKEY_COMPMASK_BLOCK = 0x2</dt> 
 
<dt>[ Constant : char * ] $IB_PKEY_COMPMASK_PORT = 0x4</dt> 

</dl>
<p>----</p>
<p><i>class sacPKeyTbl</i></p>
<p>Fields:</p>
<dl> 
<dt>[ Member data: returns ib_net16_array_t * ] -pkey_entry</dt> 

</dl>
<p>----</p>
<p><i>class sacPKeyRec</i></p>
<p>RID Fields:</p>
<dl> 
<dt>[ Member data: returns ib_net16_t * ] -lid</dt> 
<dd>for CA: lid of port, for switch lid of port 0</dd> 
<dt>[ Member data: returns uint16_t * ] -block_num</dt> 
 
<dt>[ Member data: returns uint8_t * ] -port_num</dt> 
<dd>for switch: port number, for CA: reserved</dd> 
<dt>[ Member data: returns uint8_t * ] -reserved1</dt> 
 
<dt>[ Member data: returns uint16_t * ] -reserved2</dt> 
 
<dt>[ Member data: returns sacPKeyTbl * ] -pkey_tbl</dt> 

</dl>
<p>Methods:</p>
<dl> 
<dt>[ Member : returns char * ] get comp_mask</dt> 
 
<dt>[ Member : returns char * ] getTable comp_mask</dt> 
 
<dt>[ Member : returns void ] delete</dt> 

</dl> <h2>Subnet Management MADs (SMPs)</h2>
<p>The SM interface supports sending Subnet Management Packets to the fabric devices. The specific attributes that can be access is provided in detail in each sub section below.</p>
<p>A set of object types is defined. The user can allocate a new attribute object. Then the object can be set using configure or the direct manipulation methods. Extra methods are provided for each object:</p>
<dl> 
<dt>setByDr &lt;dr&gt; &lt;attrMod&gt;</dt> 
<dd>Set the attribute on the object accessible by the given directed route. A directed route is a list of port numbers to go out from.</dd> 
<dt>getByDr &lt;dr&gt; &lt;attrMod&gt;</dt> 
<dd>Get the attribute value by traversing a directed route.</dd> 
<dt>setByLid &lt;lid&gt; &lt;attrMod&gt;</dt> 
<dd>Set the attribute on the object accessible by the given LID</dd> 
<dt>getByLid &lt;lid&gt; &lt;attrMod&gt;</dt> 
<dd>get the attribute on the object accessible by the given LID</dd>
</dl> <h3>class smNodeInfo</h3>
<p>Fields:</p>
<dl> 
<dt>[ Member data: returns uint8_t * ] -base_version</dt> 
 
<dt>[ Member data: returns uint8_t * ] -class_version</dt> 
 
<dt>[ Member data: returns uint8_t * ] -node_type</dt> 
 
<dt>[ Member data: returns uint8_t * ] -num_ports</dt> 
 
<dt>[ Member data: returns ib_net64_t * ] -sys_guid</dt> 
 
<dt>[ Member data: returns ib_net64_t * ] -node_guid</dt> 
 
<dt>[ Member data: returns ib_net64_t * ] -port_guid</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -partition_cap</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -device_id</dt> 
 
<dt>[ Member data: returns ib_net32_t * ] -revision</dt> 
 
<dt>[ Member data: returns ib_net32_t * ] -port_num_vendor_id</dt> 

</dl>
<p>Methods:</p>
<dl> 
<dt>[ Member : returns int ] getByDr dr</dt> 
 
<dt>[ Member : returns int ] setByDr dr</dt> 
 
<dt>[ Member : returns int ] getByLid lid</dt> 
 
<dt>[ Member : returns int ] setByLid lid</dt> 

</dl> <h2>class smPortInfo</h2>
<p>Fields:</p>
<dl> 
<dt>[ Member data: returns ib_net64_t * ] -m_key</dt> 
 
<dt>[ Member data: returns ib_net64_t * ] -subnet_prefix</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -base_lid</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -master_sm_base_lid</dt> 
 
<dt>[ Member data: returns ib_net32_t * ] -capability_mask</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -diag_code</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -m_key_lease_period</dt> 
 
<dt>[ Member data: returns uint8_t * ] -local_port_num</dt> 
 
<dt>[ Member data: returns uint8_t * ] -link_width_enabled</dt> 
 
<dt>[ Member data: returns uint8_t * ] -link_width_supported</dt> 
 
<dt>[ Member data: returns uint8_t * ] -link_width_active</dt> 
 
<dt>[ Member data: returns uint8_t * ] -state_info1</dt> 
<dd>LinkSpeedSupported and PortState</dd> 
<dt>[ Member data: returns uint8_t * ] -state_info2</dt> 
<dd>PortPhysState and LinkDownDefaultState</dd> 
<dt>[ Member data: returns uint8_t * ] -mkey_lmc</dt> 
 
<dt>[ Member data: returns uint8_t * ] -link_speed</dt> 
<dd>LinkSpeedEnabled and LinkSpeedActive</dd> 
<dt>[ Member data: returns uint8_t * ] -mtu_smsl</dt> 
 
<dt>[ Member data: returns uint8_t * ] -vl_cap</dt> 
<dd>VlCap and InitType</dd> 
<dt>[ Member data: returns uint8_t * ] -vl_high_limit</dt> 
 
<dt>[ Member data: returns uint8_t * ] -vl_arb_high_cap</dt> 
 
<dt>[ Member data: returns uint8_t * ] -vl_arb_low_cap</dt> 
 
<dt>[ Member data: returns uint8_t * ] -mtu_cap</dt> 
 
<dt>[ Member data: returns uint8_t * ] -vl_stall_life</dt> 
 
<dt>[ Member data: returns uint8_t * ] -vl_enforce</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -m_key_violations</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -p_key_violations</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -q_key_violations</dt> 
 
<dt>[ Member data: returns uint8_t * ] -guid_cap</dt> 
 
<dt>[ Member data: returns uint8_t * ] -subnet_timeout</dt> 
 
<dt>[ Member data: returns uint8_t * ] -resp_time_value</dt> 
 
<dt>[ Member data: returns uint8_t * ] -error_threshold</dt> 

</dl>
<p>Methods:</p>
<dl> 
<dt>[ Member : returns int ] getByDr dr portNum</dt> 
 
<dt>[ Member : returns int ] setByDr dr portNum</dt> 
 
<dt>[ Member : returns int ] getByLid lid portNum</dt> 
 
<dt>[ Member : returns int ] setByLid lid portNum</dt> 

</dl> <h3>class smSwInfo</h3>
<dl> 
<dt>[ Member data: returns ib_net16_t * ] -lin_cap</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -rand_cap</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -mcast_cap</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -lin_top</dt> 
 
<dt>[ Member data: returns uint8_t * ] -def_port</dt> 
 
<dt>[ Member data: returns uint8_t * ] -def_mcast_pri_port</dt> 
 
<dt>[ Member data: returns uint8_t * ] -def_mcast_not_port</dt> 
 
<dt>[ Member data: returns uint8_t * ] -life_state</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -lids_per_port</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -enforce_cap</dt> 
 
<dt>[ Member data: returns uint8_t * ] -flags</dt> 
 
<dt>[ Member : returns int ] getByDr dr</dt> 
 
<dt>[ Member : returns int ] setByDr dr</dt> 
 
<dt>[ Member : returns int ] getByLid lid</dt> 
 
<dt>[ Member : returns int ] setByLid lid</dt> 

</dl> <h3>class smLftBlock</h3>
<dl> 
<dt>[ Member data: returns uint8_array_t * ] -lft</dt> 
 
<dt>[ Member : returns int ] getByDr dr blockNum</dt> 
 
<dt>[ Member : returns int ] setByDr dr blockNum</dt> 
 
<dt>[ Member : returns int ] getByLid lid blockNum</dt> 
 
<dt>[ Member : returns int ] setByLid lid blockNum</dt> 

</dl> <h3>class smMftBlock</h3>
<dl> 
<dt>[ Member data: returns ib_net16_array_t * ] -mft</dt> 
 
<dt>[ Member : returns int ] getByDr dr startLid startPort</dt> 
 
<dt>[ Member : returns int ] setByDr dr startLid startPort</dt> 
 
<dt>[ Member : returns int ] getByLid lid startLid startPort</dt> 
 
<dt>[ Member : returns int ] setByLid lid startLid startPort</dt> 

</dl> <h3>class smGuidInfo</h3>
<dl> 
<dt>[ Member data: returns ib_net64_array_t * ] -guid</dt> 
 
<dt>[ Member : returns int ] getByDr dr blockNum</dt> 
 
<dt>[ Member : returns int ] setByDr dr blockNum</dt> 
 
<dt>[ Member : returns int ] getByLid lid blockNum</dt> 
 
<dt>[ Member : returns int ] setByLid lid blockNum</dt> 

</dl> <h3>class smPkeyTable</h3>
<dl> 
<dt>[ Member data: returns ib_net16_array_t * ] -pkey_entry</dt> 
 
<dt>[ Member : returns int ] getByDr dr portNum blockNum</dt> 
 
<dt>[ Member : returns int ] setByDr dr portNum blockNum</dt> 
 
<dt>[ Member : returns int ] getByLid lid portNum blockNum</dt> 
 
<dt>[ Member : returns int ] setByLid lid portNum blockNum</dt> 

</dl> <h3>class smSlVlTable</h3>
<dl> 
<dt>[ Member data: returns uint8_array_t * ] -raw_vl_by_sl</dt> 
 
<dt>[ Member : returns int ] getByDr dr inPortNum outPortNum</dt> 
 
<dt>[ Member : returns int ] setByDr dr inPortNum outPortNum</dt> 
 
<dt>[ Member : returns int ] getByLid lid inPortNum outPortNum</dt> 
 
<dt>[ Member : returns int ] setByLid lid inPortNum outPortNum</dt> 

</dl> <h3>class smVlArbTable</h3>
<dl> 
<dt>[ Member data: returns ib_vl_arb_element_t * ] -vl_entry</dt> 
 
<dt>[ Member : returns int ] getByDr dr portNum block</dt> 
 
<dt>[ Member : returns int ] setByDr dr portNum block</dt> 
 
<dt>[ Member : returns int ] getByLid lid portNum block</dt> 
 
<dt>[ Member : returns int ] setByLid lid portNum block</dt> 

</dl> <h3>class smNodeDesc</h3>
<dl> 
<dt>[ Member data: returns ibsm_node_desc_str_t * ] -description</dt> 
 
<dt>[ Member : returns int ] getByDr dr</dt> 
 
<dt>[ Member : returns int ] setByDr dr</dt> 
 
<dt>[ Member : returns int ] getByLid lid</dt> 
 
<dt>[ Member : returns int ] setByLid lid</dt> 

</dl> <h3>class smSMInfo</h3>
<dl> 
<dt>[ Member data: returns ib_net64_t * ] -guid</dt> 
 
<dt>[ Member data: returns ib_net64_t * ] -sm_key</dt> 
 
<dt>[ Member data: returns ib_net32_t * ] -act_count</dt> 
 
<dt>[ Member data: returns uint8_t * ] -pri_state</dt> 
 
<dt>[ Member : returns int ] getByDr dr</dt> 
 
<dt>[ Member : returns int ] setByDr dr</dt> 
 
<dt>[ Member : returns int ] getByLid lid</dt> 
 
<dt>[ Member : returns int ] setByLid lid</dt> 

</dl> <h3>class smNotice</h3>
<p>The NOTICE attribute is built out of several sub objects</p>
<dl> 
<dt>[ Member data: returns uint8_t * ] -generic_type</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -issuer_lid</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -toggle_count</dt> 
 
<dt>[ Member data: returns ib_gid_t * ] -issuer_gid</dt> 
 
<dt>[ Member data: returns smNotice_g_or_v * ] -g_or_v</dt> 
 
<dt>[ Member data: returns smNotice_data_details * ] -data_details</dt> 
 
<dt>[ Member : returns int ] trapByDr dr</dt> 
 
<dt>[ Member : returns int ] trapByLid lid</dt> 

</dl>
<p>----</p>
<p><i>class smNotice_g_or_v</i></p>
<dl> 
<dt>[ Member data: returns smNotice_g_or_v_generic * ] -generic</dt> 
 
<dt>[ Member data: returns smNotice_g_or_v_vend * ] -vend</dt> 

</dl>
<p>----</p>
<p><i>class smNotice_data_details</i></p>
<dl> 
<dt>[ Member data: returns smNotice_data_details_raw_data * ] -raw_data</dt> 
 
<dt>[ Member data: returns smNotice_data_details_ntc_64_67 * ] -ntc_64_67</dt> 
 
<dt>[ Member data: returns smNotice_data_details_ntc_128 * ] -ntc_128</dt> 
 
<dt>[ Member data: returns smNotice_data_details_ntc_129_131 * ] -ntc_129_131</dt> 
 
<dt>[ Member data: returns smNotice_data_details_ntc_144 * ] -ntc_144</dt> 
 
<dt>[ Member data: returns smNotice_data_details_ntc_145 * ] -ntc_145</dt> 
 
<dt>[ Member data: returns smNotice_data_details_ntc_256 * ] -ntc_256</dt> 
 
<dt>[ Member data: returns smNotice_data_details_ntc_257_258 * ] -ntc_257_258</dt> 
 
<dt>[ Member data: returns smNotice_data_details_ntc_259 * ] -ntc_259</dt> 

</dl>
<p>----</p>
<p><i>class smNotice_g_or_v_generic</i></p>
<dl> 
<dt>[ Member data: returns uint8_t * ] -prod_type_msb</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -prod_type_lsb</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -trap_num</dt> 

</dl>
<p>----</p>
<p><i>class smNotice_g_or_v_vend</i></p>
<dl> 
<dt>[ Member data: returns uint8_t * ] -vend_id_msb</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -vend_id_lsb</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -dev_id</dt> 

</dl>
<p>----</p>
<p><i>class smNotice_data_details_raw_data</i></p>
<dl> 
<dt>[ Member data: returns uint8_array_t * ] -details</dt> 

</dl>
<p>----</p>
<p><i>class smNotice_data_details_ntc_64_67</i></p>
<dl> 
<dt>[ Member data: returns uint8_array_t * ] -res</dt> 
 
<dt>[ Member data: returns ib_gid_t * ] -gid</dt> 
<dd>the Node or Multicast Group that came in/out</dd>
</dl>
<p>----</p>
<p><i>class smNotice_data_details_ntc_128</i></p>
<dl> 
<dt>[ Member data: returns ib_net16_t * ] -sw_lid</dt> 
<dd>the sw lid of which link state changed</dd>
</dl>
<p>----</p>
<p><i>class smNotice_data_details_ntc_129_131</i></p>
<dl> 
<dt>[ Member data: returns ib_net16_t * ] -pad</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -lid</dt> 
<dd>lid and port number of the violation</dd> 
<dt>[ Member data: returns uint8_t * ] -port_num</dt> 

</dl>
<p>----</p>
<p><i>class smNotice_data_details_ntc_144</i></p>
<dl> 
<dt>[ Member data: returns ib_net16_t * ] -pad1</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -lid</dt> 
<dd>lid where capability mask changed</dd> 
<dt>[ Member data: returns ib_net16_t * ] -pad2</dt> 
 
<dt>[ Member data: returns ib_net32_t * ] -new_cap_mask</dt> 
<dd>new capability mask</dd>
</dl>
<p>----</p>
<p><i>class smNotice_data_details_ntc_145</i></p>
<dl> 
<dt>[ Member data: returns ib_net16_t * ] -pad1</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -lid</dt> 
<dd>lid where sys guid changed</dd> 
<dt>[ Member data: returns ib_net16_t * ] -pad2</dt> 
 
<dt>[ Member data: returns ib_net64_t * ] -new_sys_guid</dt> 
<dd>new system image guid</dd>
</dl>
<p>----</p>
<p><i>class smNotice_data_details_ntc_256</i></p>
<dl> 
<dt>[ Member data: returns ib_net16_t * ] -pad1</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -lid</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -pad2</dt> 
 
<dt>[ Member data: returns uint8_t * ] -method</dt> 
 
<dt>[ Member data: returns uint8_t * ] -pad3</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -attr_id</dt> 
 
<dt>[ Member data: returns ib_net32_t * ] -attr_mod</dt> 
 
<dt>[ Member data: returns ib_net64_t * ] -mkey</dt> 
 
<dt>[ Member data: returns uint8_t * ] -dr_slid</dt> 
 
<dt>[ Member data: returns uint8_t * ] -dr_trunc_hop</dt> 
 
<dt>[ Member data: returns uint8_array_t * ] -dr_rtn_path</dt> 

</dl>
<p>----</p>
<p><i>class smNotice_data_details_ntc_257_258</i></p>
<dl> 
<dt>[ Member data: returns ib_net16_t * ] -pad1</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -lid1</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -lid2</dt> 
 
<dt>[ Member data: returns ib_net32_t * ] -key</dt> 
 
<dt>[ Member data: returns uint8_t * ] -sl</dt> 
 
<dt>[ Member data: returns ib_net32_t * ] -qp1</dt> 
 
<dt>[ Member data: returns ib_net32_t * ] -qp2</dt> 
 
<dt>[ Member data: returns ib_gid_t * ] -gid1</dt> 
 
<dt>[ Member data: returns ib_gid_t * ] -gid2</dt> 

</dl>
<p>----</p>
<p><i>class smNotice_data_details_ntc_259</i></p>
<dl> 
<dt>[ Member data: returns ib_net16_t * ] -data_valid</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -lid1</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -lid2</dt> 
 
<dt>[ Member data: returns ib_net32_t * ] -key</dt> 
 
<dt>[ Member data: returns uint8_t * ] -sl</dt> 
 
<dt>[ Member data: returns ib_net32_t * ] -qp1</dt> 
 
<dt>[ Member data: returns uint8_t * ] -qp2_msb</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -qp2_lsb</dt> 
 
<dt>[ Member data: returns ib_gid_t * ] -gid1</dt> 
 
<dt>[ Member data: returns ib_gid_t * ] -gid2</dt> 
 
<dt>[ Member data: returns ib_net16_t * ] -sw_lid</dt> 
 
<dt>[ Member data: returns uint8_t * ] -port_no</dt> 

</dl> <h2>IBCR Functions</h2>
<p>Provides vendor specific access to the device internal coniguration space</p>
<p>This section provide the details about the functions IBCR exposes. They all return 0 on succes.</p>
<dl> 
<dt>[ returns int ] crMultiMaxGet</dt> 
 
<dt>[ returns int ] crRead lid address</dt> 
 
<dt>[ returns int ] crWrite lid data address</dt> 
 
<dt>[ returns int ] crReadMulti num lid_list address</dt> 
 
<dt>[ returns int ] crWriteMulti num lid_list data address</dt> 

</dl> <h2>IB Vendor Specific Functions</h2>
<p>IBVS stands for Vendor Specific MADs.</p>
<p>This section provide the details about the functions IBVS exposes. They all return 0 on succes.</p>
<dl> 
<dt>[ returns int ] vsMultiMaxGet</dt> 
 
<dt>[ returns int ] vsCpuRead lid size cpu_traget_size address</dt> 
 
<dt>[ returns int ] vsCpuWrite lid size cpu_traget_size data address</dt> 
 
<dt>[ returns int ] vsI2cRead lid port_num device_id size address</dt> 
 
<dt>[ returns int ] vsI2cWrite lid port_num device_id size address data</dt> 
 
<dt>[ returns int ] vsI2cReadMulti num lid_list port_num device_id size address</dt> 
 
<dt>[ returns int ] vsI2cWriteMulti num lid_list port_num device_id size address data</dt> 
 
<dt>[ returns int ] vsGpioRead lid</dt> 
 
<dt>[ returns int ] vsGpioWrite lid gpio_mask gpio_data</dt> 
 
<dt>[ returns int ] vsSWReset num lid_list</dt> 
 
<dt>[ returns int ] vsFlashStartMulti num lid_list last size address data</dt> 
 
<dt>[ returns int ] vsFlashStopMulti num lid_list force</dt> 
 
<dt>[ returns int ] vsFlashSetBankMulti num lid_list address</dt> 
 
<dt>[ returns int ] vsFlashEraseSectorMulti num lid_list address</dt> 
 
<dt>[ returns int ] vsFlashReadSectorMulti num lid_list size address</dt> 
 
<dt>[ returns int ] vsFlashWriteSectorMulti num lid_list size address data</dt> 
 
<dt>[ returns int ] vsMirrorRead lid</dt> 
 
<dt>[ returns int ] vsMirrorWrite lid rx_mirror tx_mirror</dt> 

</dl> <h2>IBBBM Functions</h2>
<p>This section provide the details about the functions IBBBM exposes. They all return 0 on succes.</p>
<dl> 
<dt>[ returns int ] bbmVpdRead lid vpd_device_selector bytes_num offset</dt> 
 
<dt>[ returns int ] bbmVpdWrite lid vpd_device_selector bytes_num offset p_data</dt> 
 
<dt>[ returns int ] bbmVSDRead lid</dt> 
 
<dt>[ returns int ] bbmBSNRead lid</dt> 
 
<dt>[ returns int ] bbmModRead lid</dt> 
 
<dt>[ returns int ] bbmChaRead lid</dt> 
 
<dt>[ returns int ] bbmFWVerRead lid</dt> 

</dl> <h2>AUTHOR</h2>
<p>Eitan Zahavi, Mellanox Technologies LTD, eitan@mellanox.co.il</p>

---
title: "sge_complex(5)"
name: "sge_complex"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sge_complex/"
description: "complex – Grid Engine complexes configuration file format"
---

<p>complex – Grid Engine complexes configuration file format</p> <h2>DESCRIPTION</h2>
<p><i>Complex</i> reflects the format of the Grid Engine complex configuration. The definition of complex attributes provides all pertinent information concerning the resource attributes a user may request for a Grid Engine job via the <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1) <b>-l</b> option, and for the interpretation of these parameters within the Grid Engine system.</p>
<p>The Grid Engine complex object defines all entries which are used for configuring the global, host, and queue objects. The system has a set of pre-defined entries, which are assigned to a host or queue by default. In addition, the user can define new entries and assign them to one or more objects. Each load value has to have a corresponding complex entry object, which defines the type and the relational operator for it.</p> <h3><b>Defining resource attributes</b></h3>
<p>The complex configuration should not be accessed directly. In order to add or modify complex entries, the <i><a href="/docs/linux/man/1-qconf/">qconf</a></i>(1) options -Mc and -mc should be used instead. While the -Mc option takes a <i>complex</i> configuration file as an argument and overrides the current configuration, the -mc option brings up an editor filled in with the current <i>complex</i> configuration.</p>
<p>The provided list contains all definitions of resource attributes in the system. Adding a new entry means to provide: name, shortcut, type, relop, requestable, consumable, default, and urgency. The fields are described below. Changing one is easily done by updating the field to change, and removing an entry by deleting its definition. An attribute can only be removed when it is not referenced in a host or queue object anymore. Also the system has a set of default resource attributes which are always attached to a host or queue. They cannot be deleted, nor can the type of such an attribute be changed.</p> <h3><b>Working with resource attributes</b></h3>
<p>Before a user can request a resource attribute it has to be attached to the global, host, or queue object. The resource attribute exists only for the objects to which it was attached. If it is attached to the global object (qconf -me global), it exists system-wide. Attached to a host object (qconf -me <i>host</i>), it exists only on that host, and attached to queue object (qconf -mq <i>queue</i>), only on that queue.</p>
<p>When an administrator attaches a resource attribute to an object, they also have to assign a value to it: the resource limit. A load sensor may be run to adjust the value presented by a host down from that limit. For instance, to support requests for free space in the /tmp filesystem, set up a load sensor to report the value (probably using <i><a href="/docs/linux/man/1-df/">df</a></i>(1)) and attach a sufficiently high limit to each host, e.g.</p>
<pre>qconf -aattr exechost complex_values tmp_free=10T $(qconf -sel)</pre> <h3><b>Default queue resource attributes</b></h3>
<p>By default there is a selection of parameters in the queue configuration as defined in <i><a href="/docs/linux/man/5-queue_conf/">queue_conf</a></i>(5). The principal queue configuration parameters requestable for a job by the user are:</p>
 <pre>qname
hostname
notify
calendar
min_cpu_interval 
tmpdir
seq_no
s_rt
h_rt
s_cpu
h_cpu
s_data
h_data
s_stack
h_stack
s_core
h_core
s_rss
h_rss</pre> <h3><b>Default host resource attributes</b></h3>
<p>The standard set of host-related attributes consists of two categories. The first category is built by several queue configuration attributes which are particularly suitable to be managed on a host basis. These attributes are:</p>
 <pre>slots
s_vmem
h_vmem
s_fsize
h_fsize</pre> 
<p>(Please refer to <i><a href="/docs/linux/man/5-queue_conf/">queue_conf</a></i>(5) for details.)</p>
<p><b>Note:</b> Defining these attributes in the host complex is no contradiction to having them also in the queue configuration. It allows maintaining the corresponding resources on a host level, and at the same time on a queue level. Total virtual free memory (h_vmem) can be managed for a host, for example, and a subset of the total amount can be associated with a queue on that host.</p>
<p>The second attribute category in the standard host complex is that of the default load values every <i><a href="/docs/linux/man/8-sge_execd/">sge_execd</a></i>(8) periodically reports load to <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8). The reported load values are either the standard Grid Engine load values, such as the CPU load average (see <i><a href="/docs/linux/man/1-uptime/">uptime</a></i>(1)), or load values defined by the Grid Engine administration (see the <b>load_sensor</b> parameter in the cluster or host configuration (see <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5) for details). The definition of characteristics for the standard load values is part of the default host complex, while administrator-defined load values require extension of the host complex. Please refer to <i><a href="/docs/linux/man/5-load_parameters/">load_parameters</a></i>(5) for detailed information on the standard set of load values.</p> <h3><b>Overriding attributes</b></h3>
<p>An attribute can be assigned to the global object, host object, and queue object at the same time. On the host level it might get its value from the user-defined resource limit and a load sensor. If the attribute is a consumable, we have, in addition to the resource limit and its load report at host level, also the internal usage which the system keeps track of. The merge is done as follows:</p>
<p>In general an attribute can be overridden on a lower level <br/> - global by hosts and queues <br/> - hosts by queues and load values or resource limits on the same level.</p>
<p>We have one limitation for overriding attributes based on their relational operator:</p>
<p><b>!=</b> and <b>==</b> operators can only be overridden on the same level, not on a lower level. The user-defined value always overrides the load value.</p>
<p><b>&gt;=</b>, <b>&gt;</b>, <b>&lt;=</b>, and <b>&lt;</b> operators can only be overridden when the new value is more restrictive than the old one.</p>
<p>In the case of a consumable at host level which has also a load sensor, the system checks for the current usage, and if the internal accounting is more restrictive than the load sensor report, the internal value is kept; if the load sensor report is more restrictive, that one is kept.</p> <h2>FORMAT</h2>
<p>The principal format of a <i>complex</i> configuration is that of a tabulated list. Each line starting with a '#' character is a comment line. Each non-comment line defines one element of the complex. Backslashes (\) be used to escape newline characters. The backslash and the newline are replaced with a space character before any interpretation.</p>
<p>An element definition line consists of the following 8 column entries per line (in order of appearance):</p> <h3><b>name</b></h3>
<p>The name of the complex element to be used to request this attribute for a job in the <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1) <b>-l</b> option. A complex attribute name (see <i>complex_name</i> in <i><a href="/docs/linux/man/5-sge_types/">sge_types</a></i>(5)) may appear only once across all complexes, i.e. the complex attribute definition is unique.</p> <h3><b>shortcut</b></h3>
<p>A shortcut for <b>name</b> which may also be used to request this attribute for a job in the <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1) <b>-l</b> option. A given shortcut may appear only once across all complexes, so as to avoid the possibility of ambiguous complex attribute references.</p> <h3><b>type</b></h3>
<p>This setting determines how the corresponding values are to be treated by Grid Engine internally in comparisons or in load scaling for the load complex entries:</p>
<ul> <li>With <b>INT</b> only raw integers are allowed.</li> <li>With <b>DOUBLE</b> floating point numbers in double precision (decimal and scientific notation) can be specified.</li> <li>With <b>TIME</b> time specifiers are allowed. Refer to <i><a href="/docs/linux/man/5-sge_types/">sge_types</a></i>(5) for a format description.</li> <li>With <b>MEMORY</b> memory size specifiers are allowed. Refer to <i><a href="/docs/linux/man/5-sge_types/">sge_types</a></i>(5) for a format description.</li> <li>With <b>BOOL</b> the strings TRUE and FALSE are allowed. When used in a load formula (refer to <i><a href="/docs/linux/man/5-sched_conf/">sched_conf</a></i>(5)), TRUE and FALSE get mapped into '1' and '0'.</li> <li>With <b>STRING</b> all strings are allowed and are used for wildcard regular boolean expression matching. Please see the <i><a href="/docs/linux/man/5-sge_types/">sge_types</a></i>(5) man page for <b>expression</b> definition.  </li>
</ul> <pre>Examples:
 -l arch=&quot;*x*|sol*&quot;  :
      results in &quot;arch=lx-x86&quot; OR &quot;arch=lx-amd64&quot;
         OR &quot;arch=sol-amd64&quot; OR ...
 -l arch=&quot;sol-x??&quot;  :
      results in &quot;arch=sol-x86&quot; OR &quot;arch=sol-x64&quot; OR ...
 -l arch=&quot;lx2[246]-x86&quot;  :
      results in &quot;arch=lx22-x86&quot; OR &quot;arch=lx24-x86&quot;
         OR &quot;arch=lx26-x86&quot;
 -l arch=&quot;lx2[4-6]-x86&quot;  :
      results in &quot;arch=lx24-x86&quot; OR &quot;arch=lx25-x86&quot;
         OR &quot;arch=lx26-x86&quot;
 -l arch=&quot;lx2[24-6]-x86&quot;  :
      results in &quot;arch=lx22-x86&quot; OR &quot;arch=lx24-x86&quot;
         OR &quot;arch=lx25-x86&quot; OR &quot;arch=lx26-x86&quot;
 -l arch=&quot;!lx-x86&amp;!sol-amd64&quot;  :
      results in NEITHER &quot;arch=lx-x86&quot; NOR &quot;arch=sol-amd64&quot;
 -l arch=&quot;lx2[4|6]-amd64&quot;  :
      results in &quot;arch=lx24-amd64&quot; OR &quot;arch=lx26-amd64&quot;</pre> 
<ul> <li><b>CSTRING</b> is like <b>STRING</b> except comparisons are case insensitive.</li> <li><b>RESTRING</b> is the same as <b>STRING</b> for historical compatibility, but is deprecated and may be removed in future..</li> <li><b>HOST</b> is like <b>CSTRING</b> but the expression must match a valid host name.</li>
</ul> <h3><b>relop</b></h3>
<p>The relation operator is used when the value requested by the user for this parameter is compared against the corresponding value configured for the considered queues. If the result of the comparison is false, the job cannot run in this queue. Possible relation operators are &quot;==&quot;, &quot;&lt;&quot;, &quot;&gt;&quot;, &quot;&lt;=&quot;, &quot;&gt;=&quot; and &quot;EXCL&quot;. The only valid operator for string type attributes is &quot;==&quot;.</p>
<p>The &quot;EXCL&quot; relation operator implements exclusive scheduling and is only valid for consumable boolean type attributes. Exclusive means the result of the comparison is only true if a job requests to be exclusive, and no other exclusive or non-exclusive job uses the complex. If the job does not request to be exclusive and no other exclusive job uses the complex the comparison is also true.</p> <h3><b>requestable</b></h3>
<p>The entry can be used in a <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1) resource request if this field is set to 'y' or 'yes'. If set to 'n' or 'no' this entry cannot be used by a user in order to request a queue or a class of queues. If the entry is set to 'forced' or 'f' the attribute has to be requested by a job, or it is rejected.</p>
<p>To enable resource request enforcement the existence of the resource has to be defined. This can be done on a cluster global, per host and per queue basis. The definition of resource availability is performed with the complex_values entry in <i><a href="/docs/linux/man/5-host_conf/">host_conf</a></i>(5) and <i><a href="/docs/linux/man/5-queue_conf/">queue_conf</a></i>(5).</p> <h3><b>consumable</b></h3>
<p>The <b>consumable</b> parameter can be set to either 'yes' ('y' abbreviated), 'no' ('n') or 'JOB' ('j'). It can be set to 'yes' and 'JOB' only for numeric attributes (INT, DOUBLE, MEMORY, TIME - see <b>type</b> above). If set to 'yes' or 'JOB' the consumption of the corresponding resource can be managed by Grid Engine internal bookkeeping. In this case Grid Engine accounts for the consumption of this resource for all running jobs and ensures that jobs are only dispatched if the Grid Engine internal bookkeeping indicates enough available consumable resources. Consumables are an efficient means to manage limited resources such as available memory, free space on a file system, network bandwidth or floating software licenses.</p>
<p>A consumable defined by 'y' is a per-slot consumable, which means the limit is multiplied by the number of slots being used by the job before being applied. In case of 'j' the consumable is a per-job consumable. This resource is debited as requested (without multiplication) from the allocated master queue. The resource need not be available for the slave task queues.</p>
<p>Consumables can be combined with default or user-defined load parameters (see <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5) and <i><a href="/docs/linux/man/5-host_conf/">host_conf</a></i>(5)), i.e. load values can be reported for consumable attributes, or the consumable flag can be set for load attributes. The Grid Engine consumable resource management takes both the load (measuring availability of the resource) and the internal bookkeeping into account in this case, and makes sure that neither exceeds a given limit.</p>
<p>To enable consumable resource management, the basic availability of a resource has to be defined. This can be done on a cluster global, per host and per queue basis, and these categories may supersede each other in the given order (i.e. a host can restrict availability of a cluster resource and a queue can restrict host and cluster resources). The definition of resource availability is performed with the <b>complex_values</b> entry in <i><a href="/docs/linux/man/5-host_conf/">host_conf</a></i>(5) and <i><a href="/docs/linux/man/5-queue_conf/">queue_conf</a></i>(5). The <b>complex_values</b> definition of the &quot;global&quot; host specifies cluster global consumable settings. To each consumable complex attribute in a <b>complex_values</b> list, a value is assigned which denotes the maximum available amount for that resource. The internal bookkeeping will subtract from this total the assumed resource consumption by all running jobs as expressed through the jobs' resource requests.</p>
<p><b>Note:</b> Jobs can be forced to request a resource and thus to specify their assumed consumption via a <b>forced</b> value of the <b>requestable</b> parameter (see above).</p>
<p><b>Note also:</b> A default resource consumption value can be pre-defined by the administrator for consumable attributes not explicitly requested by the job (see the <b>default</b> parameter below). This is meaningful only if requesting the attribute is not enforced as explained above.</p> <h3><b>default</b></h3>
<p>Meaningful only for consumable complex attributes (see <b>consumable</b> parameter above) and must be specified as 0 otherwise. Grid Engine assumes the resource amount denoted in the <b>default</b> parameter implicitly to be consumed by jobs being dispatched to a host or queue managing the consumable attribute. Jobs explicitly requesting the attribute via the <b>-l</b> option to <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1) override this default value.</p> <h3><b>urgency</b></h3>
<p>The urgency value allows influencing job priorities on a per-resource base. The urgency value effects the addend for each resource when determining the resource request-related urgency contribution. For numeric type resource requests the addend is the product of the urgency value, the job's assumed slot allocation, and the per-slot request as specified via the <b>-l</b> option to <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1). For string type requests the resource's urgency value is directly used as addend. Urgency values are of type real. See under <i><a href="/docs/linux/man/5-sge_priority/">sge_priority</a></i>(5) for an overview of job priorities.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1), <i><a href="/docs/linux/man/1-sge_types/">sge_types</a></i>(1), <i><a href="/docs/linux/man/1-qconf/">qconf</a></i>(1), <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1), <i><a href="/docs/linux/man/1-uptime/">uptime</a></i>(1), <i><a href="/docs/linux/man/5-host_conf/">host_conf</a></i>(5), <i><a href="/docs/linux/man/5-load_parameters/">load_parameters</a></i>(5), <i><a href="/docs/linux/man/5-queue_conf/">queue_conf</a></i>(5), <i><a href="/docs/linux/man/8-sge_execd/">sge_execd</a></i>(8), <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8)</p> <h2>COPYRIGHT</h2>
<p>See <i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1) for a full statement of rights and permissions.</p>

---
title: "pmix_value_t(5)"
name: "pmix_value_t"
section: "5"
letter: "p"
url: "/docs/linux/man/5-pmix_value_t/"
description: "pmix_value_t – Defines a value along with its type"
---

<p><i>pmix_value_t</i> – Defines a value along with its type</p> <h2>SYNTAX</h2> <h3>C Syntax</h3> 
<pre>#include &lt;pmix_common.h&gt;
typedef struct pmix_value {
    pmix_data_type_t type;
    union {
        bool flag;
        uint8_t byte;
        char *string;
        size_t size;
        pid_t pid;
        int integer;
        int8_t int8;
        int16_t int16;
        int32_t int32;
        int64_t int64;
        unsigned int uint;
        uint8_t uint8;
        uint16_t uint16;
        uint32_t uint32;
        uint64_t uint64;
        float fval;
        double dval;
        struct timeval tv;
        time_t time;
        pmix_status_t status;
        pmix_rank_t rank;
        pmix_nspace_t *nspace;
        pmix_proc_t *proc;
        pmix_byte_object_t bo;
        pmix_persistence_t persist;
        pmix_scope_t scope;
        pmix_data_range_t range;
        pmix_proc_state_t state;
        pmix_proc_info_t *pinfo;
        pmix_data_array_t *darray;
        void *ptr;
        pmix_alloc_directive_t adir;
        pmix_resource_block_directive_t rbdir;
        pmix_envar_t envar;
        pmix_coord_t *coord;
        pmix_link_state_t linkstate;
        pmix_job_state_t jstate;
        pmix_topology_t *topo;
        pmix_cpuset_t *cpuset;
        pmix_locality_t locality;
        pmix_geometry_t *geometry;
        pmix_device_type_t devtype;
        pmix_device_t *device;
        pmix_device_distance_t *devdist;
        pmix_endpoint_t *endpoint;
        pmix_data_buffer_t *dbuf;
        pmix_resource_unit_t *resunit;
        pmix_node_pid_t *nodepid;
    } data;
} pmix_value_t;
</pre>
<h3>Python Syntax</h3> 
<pre>from pmix import *
foo = {'value': value, 'val_type': type}
</pre>
<p>where <b>type</b> is the PMIx datatype of <b>value</b>, and <b>value</b> is the associated value expressed in the appropriate Python form for the specified datatype</p> <h2>DESCRIPTION</h2>
<p>The <i>pmix_value_t</i> structure is used to represent the value passed to <i>PMIx_Put</i> and retrieved by <b>PMIx_Get</b>, as well as many of the other PMIx functions.</p>
<p>A collection of values may be specified under a single key by passing a <i>pmix_value_t</i> containing an array of type <i>pmix_data_array_t</i>, with each array element containing its own object.</p>
<p><b>See also:</b></p> <p><a href="/docs/linux/man/3-pmix_initialized/">PMIx_Initialized</a>(3)</p><h2>Copyright</h2>
<p>2014-2026, OpenPMIx Community</p>

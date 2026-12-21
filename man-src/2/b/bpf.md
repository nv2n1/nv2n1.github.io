---

title: "bpf(2)"
name: "bpf"
section: "2"
letter: "b"
url: "/docs/linux/man/2-bpf/"
description: "bpf – perform a command on an extended BPF map or program"
---

<p>bpf – perform a command on an extended BPF map or program</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/bpf.h&gt;
int bpf(int cmd, union bpf_attr *attr, unsigned int size);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>bpf</b>() system call performs a range of operations related to extended Berkeley Packet Filters. Extended BPF (or eBPF) is similar to the original (&quot;classic&quot;) BPF (cBPF) used to filter network packets. For both cBPF and eBPF programs, the kernel statically analyzes the programs before loading them, in order to ensure that they cannot harm the running system.</p>
<p>eBPF extends cBPF in multiple ways, including the ability to call a fixed set of in-kernel helper functions (via the <b>BPF_CALL</b> opcode extension provided by eBPF) and access shared data structures such as eBPF maps.</p> <h3>Extended BPF Design/Architecture</h3>
<p>eBPF maps are a generic data structure for storage of different data types. Data types are generally treated as binary blobs, so a user just specifies the size of the key and the size of the value at map-creation time. In other words, a key/value for a given map can have an arbitrary structure.</p>
<p>A user process can create multiple maps (with key/value-pairs being opaque bytes of data) and access them via file descriptors. Different eBPF programs can access the same maps in parallel. It's up to the user process and eBPF program to decide what they store inside maps.</p>
<p>There's one special map type, called a program array. This type of map stores file descriptors referring to other eBPF programs. When a lookup in the map is performed, the program flow is redirected in-place to the beginning of another eBPF program and does not return back to the calling program. The level of nesting has a fixed limit of 32, so that infinite loops cannot be crafted. At run time, the program file descriptors stored in the map can be modified, so program functionality can be altered based on specific requirements. All programs referred to in a program-array map must have been previously loaded into the kernel via <b>bpf</b>(). If a map lookup fails, the current program continues its execution. See <b>BPF_MAP_TYPE_PROG_ARRAY</b> below for further details.</p>
<p>Generally, eBPF programs are loaded by the user process and automatically unloaded when the process exits. In some cases, for example, <b><a href="/docs/linux/man/8-tc-bpf/">tc-bpf</a></b>(8), the program will continue to stay alive inside the kernel even after the process that loaded the program exits. In that case, the tc subsystem holds a reference to the eBPF program after the file descriptor has been closed by the user-space program. Thus, whether a specific program continues to live inside the kernel depends on how it is further attached to a given kernel subsystem after it was loaded via <b>bpf</b>().</p>
<p>Each eBPF program is a set of instructions that is safe to run until its completion. An in-kernel verifier statically determines that the eBPF program terminates and is safe to execute. During verification, the kernel increments reference counts for each of the maps that the eBPF program uses, so that the attached maps can't be removed until the program is unloaded.</p>
<p>eBPF programs can be attached to different events. These events can be the arrival of network packets, tracing events, classification events by network queueing disciplines (for eBPF programs attached to a <b><a href="/docs/linux/man/8-tc/">tc</a></b>(8) classifier), and other types that may be added in the future. A new event triggers execution of the eBPF program, which may store information about the event in eBPF maps. Beyond storing data, eBPF programs may call a fixed set of in-kernel helper functions.</p>
<p>The same eBPF program can be attached to multiple events and different eBPF programs can access the same map:</p>

<pre>tracing     tracing    tracing    packet      packet     packet
event A     event B    event C    on eth0     on eth1    on eth2
 |             |         |          |           |          ^
 |             |         |          |           v          |
 --&gt; tracing &lt;--     tracing      socket    tc ingress   tc egress
      prog_1          prog_2      prog_3    classifier    action
      |  |              |           |         prog_4      prog_5
   |---  -----|  |------|          map_3        |           |
 map_1       map_2                              --| map_4 |--
</pre><h3>Arguments</h3>
<p>The operation to be performed by the <b>bpf</b>() system call is determined by the <i>cmd</i> argument. Each operation takes an accompanying argument, provided via <i>attr</i>, which is a pointer to a union of type <i>bpf_attr</i> (see below). The unused fields and padding must be zeroed out before the call. The <i>size</i> argument is the size of the union pointed to by <i>attr</i>.</p>
<p>The value provided in <i>cmd</i> is one of the following:</p>
<dl> 
<dt><b>BPF_MAP_CREATE</b></dt> 
<dd>Create a map and return a file descriptor that refers to the map. The close-on-exec file descriptor flag (see <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2)) is automatically enabled for the new file descriptor.</dd> 
<dt><b>BPF_MAP_LOOKUP_ELEM</b></dt> 
<dd>Look up an element by key in a specified map and return its value.</dd> 
<dt><b>BPF_MAP_UPDATE_ELEM</b></dt> 
<dd>Create or update an element (key/value pair) in a specified map.</dd> 
<dt><b>BPF_MAP_DELETE_ELEM</b></dt> 
<dd>Look up and delete an element by key in a specified map.</dd> 
<dt><b>BPF_MAP_GET_NEXT_KEY</b></dt> 
<dd>Look up an element by key in a specified map and return the key of the next element.</dd> 
<dt><b>BPF_PROG_LOAD</b></dt> 
<dd>Verify and load an eBPF program, returning a new file descriptor associated with the program. The close-on-exec file descriptor flag (see <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2)) is automatically enabled for the new file descriptor.</dd>
<dd>The <i>bpf_attr</i> union consists of various anonymous structures that are used by different <b>bpf</b>() commands:</dd></dl>

<pre>union bpf_attr {
    struct {    /* Used by BPF_MAP_CREATE */
        __u32         map_type;
        __u32         key_size;    /* size of key in bytes */
        __u32         value_size;  /* size of value in bytes */
        __u32         max_entries; /* maximum number of entries
                                      in a map */
    };
    struct {    /* Used by BPF_MAP_*_ELEM and BPF_MAP_GET_NEXT_KEY
                   commands */
        __u32         map_fd;
        __aligned_u64 key;
        union {
            __aligned_u64 value;
            __aligned_u64 next_key;
        };
        __u64         flags;
    };
    struct {    /* Used by BPF_PROG_LOAD */
        __u32         prog_type;
        __u32         insn_cnt;
        __aligned_u64 insns;      /* 'const struct bpf_insn *' */
        __aligned_u64 license;    /* 'const char *' */
        __u32         log_level;  /* verbosity level of verifier */
        __u32         log_size;   /* size of user buffer */
        __aligned_u64 log_buf;    /* user supplied 'char *'
                                     buffer */
        __u32         kern_version;
                                  /* checked when prog_type=kprobe
                                     (since Linux 4.1) */
    };
} __attribute__((aligned(8)));
</pre><h3>eBPF maps</h3>
<p>Maps are a generic data structure for storage of different types of data. They allow sharing of data between eBPF kernel programs, and also between kernel and user-space applications.</p>
<p>Each map type has the following attributes:</p>
<dl> 
<dt>•</dt> 
<dd>type</dd> 
<dt>•</dt> 
<dd>maximum number of elements</dd> 
<dt>•</dt> 
<dd>key size in bytes</dd> 
<dt>•</dt> 
<dd>value size in bytes</dd>
</dl>
<p>The following wrapper functions demonstrate how various <b>bpf</b>() commands can be used to access the maps. The functions use the <i>cmd</i> argument to invoke different operations.</p>
<dl> 
<dt><b>BPF_MAP_CREATE</b></dt> 
<dd>The <b>BPF_MAP_CREATE</b> command creates a new map, returning a new file descriptor that refers to the map.</dd>
<dd><pre>int
bpf_create_map(enum bpf_map_type map_type,
               unsigned int key_size,
               unsigned int value_size,
               unsigned int max_entries)
{
    union bpf_attr attr = {
        .map_type    = map_type,
        .key_size    = key_size,
        .value_size  = value_size,
        .max_entries = max_entries
    };
    return bpf(BPF_MAP_CREATE, &amp;attr, sizeof(attr));
}
    </pre> </dd> 
 
<dd>The new map has the type specified by <i>map_type</i>, and attributes as specified in <i>key_size</i>, <i>value_size</i>, and <i>max_entries</i>. On success, this operation returns a file descriptor. On error, -1 is returned and <i>errno</i> is set to <b>EINVAL</b>, <b>EPERM</b>, or <b>ENOMEM</b>.</dd> 
 
<dd>The <i>key_size</i> and <i>value_size</i> attributes will be used by the verifier during program loading to check that the program is calling <b>bpf_map_*_elem</b>() helper functions with a correctly initialized <i>key</i> and to check that the program doesn't access the map element <i>value</i> beyond the specified <i>value_size</i>. For example, when a map is created with a <i>key_size</i> of 8 and the eBPF program calls</dd> 
 
<dd><pre>bpf_map_lookup_elem(map_fd, fp - 4)
    </pre> </dd> 
 
<dd>the program will be rejected, since the in-kernel helper function</dd> 
 
<dd><pre>bpf_map_lookup_elem(map_fd, void *key)
    </pre> </dd> 
 
<dd>expects to read 8 bytes from the location pointed to by <i>key</i>, but the <i>fp - 4</i> (where <i>fp</i> is the top of the stack) starting address will cause out-of-bounds stack access.</dd> 
 
<dd>Similarly, when a map is created with a <i>value_size</i> of 1 and the eBPF program contains</dd> 
 
<dd><pre>value = bpf_map_lookup_elem(...);
*(u32 *) value = 1;
    </pre> </dd> 
 
<dd>the program will be rejected, since it accesses the <i>value</i> pointer beyond the specified 1 byte <i>value_size</i> limit.</dd> 
 
<dd>Currently, the following values are supported for <i>map_type</i>:</dd> 
 
<dd><pre>enum bpf_map_type {
    BPF_MAP_TYPE_UNSPEC,  /* Reserve 0 as invalid map type */
    BPF_MAP_TYPE_HASH,
    BPF_MAP_TYPE_ARRAY,
    BPF_MAP_TYPE_PROG_ARRAY,
    BPF_MAP_TYPE_PERF_EVENT_ARRAY,
    BPF_MAP_TYPE_PERCPU_HASH,
    BPF_MAP_TYPE_PERCPU_ARRAY,
    BPF_MAP_TYPE_STACK_TRACE,
    BPF_MAP_TYPE_CGROUP_ARRAY,
    BPF_MAP_TYPE_LRU_HASH,
    BPF_MAP_TYPE_LRU_PERCPU_HASH,
    BPF_MAP_TYPE_LPM_TRIE,
    BPF_MAP_TYPE_ARRAY_OF_MAPS,
    BPF_MAP_TYPE_HASH_OF_MAPS,
    BPF_MAP_TYPE_DEVMAP,
    BPF_MAP_TYPE_SOCKMAP,
    BPF_MAP_TYPE_CPUMAP,
    BPF_MAP_TYPE_XSKMAP,
    BPF_MAP_TYPE_SOCKHASH,
    BPF_MAP_TYPE_CGROUP_STORAGE,
    BPF_MAP_TYPE_REUSEPORT_SOCKARRAY,
    BPF_MAP_TYPE_PERCPU_CGROUP_STORAGE,
    BPF_MAP_TYPE_QUEUE,
    BPF_MAP_TYPE_STACK,
    /* See /usr/include/linux/bpf.h for the full list.  */
};
    </pre> </dd> 
 
<dd><i>map_type</i> selects one of the available map implementations in the kernel. For all map types, eBPF programs access maps with the same <b>bpf_map_lookup_elem</b>() and <b>bpf_map_update_elem</b>() helper functions. Further details of the various map types are given below.</dd></dl>
<dl> 
<dt><b>BPF_MAP_LOOKUP_ELEM</b></dt> 
<dd>The <b>BPF_MAP_LOOKUP_ELEM</b> command looks up an element with a given <i>key</i> in the map referred to by the file descriptor <i>fd</i>.</dd>
<dd><pre>int
bpf_lookup_elem(int fd, const void *key, void *value)
{
    union bpf_attr attr = {
        .map_fd = fd,
        .key    = ptr_to_u64(key),
        .value  = ptr_to_u64(value),
    };
    return bpf(BPF_MAP_LOOKUP_ELEM, &amp;attr, sizeof(attr));
}
    </pre> </dd> 
 
<dd>If an element is found, the operation returns zero and stores the element's value into <i>value</i>, which must point to a buffer of <i>value_size</i> bytes.</dd> 
 
<dd>If no element is found, the operation returns -1 and sets <i>errno</i> to <b>ENOENT</b>.</dd></dl>
<dl> 
<dt><b>BPF_MAP_UPDATE_ELEM</b></dt> 
<dd>The <b>BPF_MAP_UPDATE_ELEM</b> command creates or updates an element with a given <i>key/value</i> in the map referred to by the file descriptor <i>fd</i>.</dd>
<dd><pre>int
bpf_update_elem(int fd, const void *key, const void *value,
                uint64_t flags)
{
    union bpf_attr attr = {
        .map_fd = fd,
        .key    = ptr_to_u64(key),
        .value  = ptr_to_u64(value),
        .flags  = flags,
    };
    return bpf(BPF_MAP_UPDATE_ELEM, &amp;attr, sizeof(attr));
}
    </pre> </dd> 
 
<dd>The <i>flags</i> argument should be specified as one of the following:</dd></dl> <dl> 
<dt><b>BPF_ANY</b></dt> 
<dd>Create a new element or update an existing element.</dd> 
<dt><b>BPF_NOEXIST</b></dt> 
<dd>Create a new element only if it did not exist.</dd> 
<dt><b>BPF_EXIST</b></dt> 
<dd>Update an existing element.</dd>
<dd>On success, the operation returns zero. On error, -1 is returned and <i>errno</i> is set to <b>EINVAL</b>, <b>EPERM</b>, <b>ENOMEM</b>, or <b>E2BIG</b>. <b>E2BIG</b> indicates that the number of elements in the map reached the <i>max_entries</i> limit specified at map creation time. <b>EEXIST</b> will be returned if <i>flags</i> specifies <b>BPF_NOEXIST</b> and the element with <i>key</i> already exists in the map. <b>ENOENT</b> will be returned if <i>flags</i> specifies <b>BPF_EXIST</b> and the element with <i>key</i> doesn't exist in the map.</dd></dl>
<dl> 
<dt><b>BPF_MAP_DELETE_ELEM</b></dt> 
<dd>The <b>BPF_MAP_DELETE_ELEM</b> command deletes the element whose key is <i>key</i> from the map referred to by the file descriptor <i>fd</i>.</dd>
<dd><pre>int
bpf_delete_elem(int fd, const void *key)
{
    union bpf_attr attr = {
        .map_fd = fd,
        .key    = ptr_to_u64(key),
    };
    return bpf(BPF_MAP_DELETE_ELEM, &amp;attr, sizeof(attr));
}
    </pre> </dd> 
 
<dd>On success, zero is returned. If the element is not found, -1 is returned and <i>errno</i> is set to <b>ENOENT</b>.</dd></dl>
<dl> 
<dt><b>BPF_MAP_GET_NEXT_KEY</b></dt> 
<dd>The <b>BPF_MAP_GET_NEXT_KEY</b> command looks up an element by <i>key</i> in the map referred to by the file descriptor <i>fd</i> and sets the <i>next_key</i> pointer to the key of the next element.</dd>
<dd><pre>int
bpf_get_next_key(int fd, const void *key, void *next_key)
{
    union bpf_attr attr = {
        .map_fd   = fd,
        .key      = ptr_to_u64(key),
        .next_key = ptr_to_u64(next_key),
    };
    return bpf(BPF_MAP_GET_NEXT_KEY, &amp;attr, sizeof(attr));
}
    </pre> </dd> 
 
<dd>If <i>key</i> is found, the operation returns zero and sets the <i>next_key</i> pointer to the key of the next element. If <i>key</i> is not found, the operation returns zero and sets the <i>next_key</i> pointer to the key of the first element. If <i>key</i> is the last element, -1 is returned and <i>errno</i> is set to <b>ENOENT</b>. Other possible <i>errno</i> values are <b>ENOMEM</b>, <b>EFAULT</b>, <b>EPERM</b>, and <b>EINVAL</b>. This method can be used to iterate over all elements in the map.</dd></dl>
<dl> 
<dt><b>close(map_fd)</b></dt> 
<dd>Delete the map referred to by the file descriptor <i>map_fd</i>. When the user-space program that created a map exits, all maps will be deleted automatically (but see NOTES).</dd>
</dl> <h3>eBPF map types</h3>
<p>The following map types are supported:</p>
<dl> 
<dt><b>BPF_MAP_TYPE_HASH</b></dt> 
<dd>Hash-table maps have the following characteristics:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Maps are created and destroyed by user-space programs. Both user-space and eBPF programs can perform lookup, update, and delete operations.</dd> 
<dt>•</dt> 
<dd>The kernel takes care of allocating and freeing key/value pairs.</dd> 
<dt>•</dt> 
<dd>The <b>map_update_elem</b>() helper will fail to insert new element when the <i>max_entries</i> limit is reached. (This ensures that eBPF programs cannot exhaust memory.)</dd> 
<dt>•</dt> 
<dd><b>map_update_elem</b>() replaces existing elements atomically.</dd>
<dd>Hash-table maps are optimized for speed of lookup.</dd></dl>
<dl> 
<dt><b>BPF_MAP_TYPE_ARRAY</b></dt> 
<dd>Array maps have the following characteristics:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Optimized for fastest possible lookup. In the future the verifier/JIT compiler may recognize lookup() operations that employ a constant key and optimize it into constant pointer. It is possible to optimize a non-constant key into direct pointer arithmetic as well, since pointers and <i>value_size</i> are constant for the life of the eBPF program. In other words, <b>array_map_lookup_elem</b>() may be 'inlined' by the verifier/JIT compiler while preserving concurrent access to this map from user space.</dd> 
<dt>•</dt> 
<dd>All array elements pre-allocated and zero initialized at init time</dd> 
<dt>•</dt> 
<dd>The key is an array index, and must be exactly four bytes.</dd> 
<dt>•</dt> 
<dd><b>map_delete_elem</b>() fails with the error <b>EINVAL</b>, since elements cannot be deleted.</dd> 
<dt>•</dt> 
<dd><b>map_update_elem</b>() replaces elements in a <b>nonatomic</b> fashion; for atomic updates, a hash-table map should be used instead. There is however one special case that can also be used with arrays: the atomic built-in <b>__sync_fetch_and_add()</b> can be used on 32 and 64 bit atomic counters. For example, it can be applied on the whole value itself if it represents a single counter, or in case of a structure containing multiple counters, it could be used on individual counters. This is quite often useful for aggregation and accounting of events.</dd>
<dd>Among the uses for array maps are the following:</dd></dl> <dl> 
<dt>•</dt> 
<dd>As &quot;global&quot; eBPF variables: an array of 1 element whose key is (index) 0 and where the value is a collection of 'global' variables which eBPF programs can use to keep state between events.</dd> 
<dt>•</dt> 
<dd>Aggregation of tracing events into a fixed set of buckets.</dd> 
<dt>•</dt> 
<dd>Accounting of networking events, for example, number of packets and packet sizes.</dd>
</dl> <dl> 
<dt><b>BPF_MAP_TYPE_PROG_ARRAY</b> (since Linux 4.2)</dt> 
<dd>A program array map is a special kind of array map whose map values contain only file descriptors referring to other eBPF programs. Thus, both the <i>key_size</i> and <i>value_size</i> must be exactly four bytes. This map is used in conjunction with the <b>bpf_tail_call</b>() helper.</dd>
<dd>This means that an eBPF program with a program array map attached to it can call from kernel side into</dd> 
 
<dd><pre>void bpf_tail_call(void *context, void *prog_map,
                   unsigned int index);
    </pre> </dd> 
 
<dd>and therefore replace its own program flow with the one from the program at the given program array slot, if present. This can be regarded as kind of a jump table to a different eBPF program. The invoked program will then reuse the same stack. When a jump into the new program has been performed, it won't return to the old program anymore.</dd> 
 
<dd>If no eBPF program is found at the given index of the program array (because the map slot doesn't contain a valid program file descriptor, the specified lookup index/key is out of bounds, or the limit of 32 nested calls has been exceed), execution continues with the current eBPF program. This can be used as a fall-through for default cases.</dd> 
 
<dd>A program array map is useful, for example, in tracing or networking, to handle individual system calls or protocols in their own subprograms and use their identifiers as an individual map index. This approach may result in performance benefits, and also makes it possible to overcome the maximum instruction limit of a single eBPF program. In dynamic environments, a user-space daemon might atomically replace individual subprograms at run-time with newer versions to alter overall program behavior, for instance, if global policies change.</dd></dl> <h3>eBPF programs</h3>
<p>The <b>BPF_PROG_LOAD</b> command is used to load an eBPF program into the kernel. The return value for this command is a new file descriptor associated with this eBPF program.</p>

<pre>char bpf_log_buf[LOG_BUF_SIZE];
int
bpf_prog_load(enum bpf_prog_type type,
              const struct bpf_insn *insns, int insn_cnt,
              const char *license)
{
    union bpf_attr attr = {
        .prog_type = type,
        .insns     = ptr_to_u64(insns),
        .insn_cnt  = insn_cnt,
        .license   = ptr_to_u64(license),
        .log_buf   = ptr_to_u64(bpf_log_buf),
        .log_size  = LOG_BUF_SIZE,
        .log_level = 1,
    };
    return bpf(BPF_PROG_LOAD, &amp;attr, sizeof(attr));
}
</pre><p><i>prog_type</i> is one of the available program types:</p>
<dl> 
 
<dd><pre>enum bpf_prog_type {
    BPF_PROG_TYPE_UNSPEC,        /* Reserve 0 as invalid
                                    program type */
    BPF_PROG_TYPE_SOCKET_FILTER,
    BPF_PROG_TYPE_KPROBE,
    BPF_PROG_TYPE_SCHED_CLS,
    BPF_PROG_TYPE_SCHED_ACT,
    BPF_PROG_TYPE_TRACEPOINT,
    BPF_PROG_TYPE_XDP,
    BPF_PROG_TYPE_PERF_EVENT,
    BPF_PROG_TYPE_CGROUP_SKB,
    BPF_PROG_TYPE_CGROUP_SOCK,
    BPF_PROG_TYPE_LWT_IN,
    BPF_PROG_TYPE_LWT_OUT,
    BPF_PROG_TYPE_LWT_XMIT,
    BPF_PROG_TYPE_SOCK_OPS,
    BPF_PROG_TYPE_SK_SKB,
    BPF_PROG_TYPE_CGROUP_DEVICE,
    BPF_PROG_TYPE_SK_MSG,
    BPF_PROG_TYPE_RAW_TRACEPOINT,
    BPF_PROG_TYPE_CGROUP_SOCK_ADDR,
    BPF_PROG_TYPE_LWT_SEG6LOCAL,
    BPF_PROG_TYPE_LIRC_MODE2,
    BPF_PROG_TYPE_SK_REUSEPORT,
    BPF_PROG_TYPE_FLOW_DISSECTOR,
    /* See /usr/include/linux/bpf.h for the full list.  */
};
    </pre> </dd>
</dl>
<p>For further details of eBPF program types, see below.</p>
<p>The remaining fields of <i>bpf_attr</i> are set as follows:</p>
<dl> 
<dt>•</dt> 
<dd><i>insns</i> is an array of <i>struct bpf_insn</i> instructions.</dd> 
<dt>•</dt> 
<dd><i>insn_cnt</i> is the number of instructions in the program referred to by <i>insns</i>.</dd> 
<dt>•</dt> 
<dd><i>license</i> is a license string, which must be GPL compatible to call helper functions marked <i>gpl_only</i>. (The licensing rules are the same as for kernel modules, so that also dual licenses, such as &quot;Dual BSD/GPL&quot;, may be used.)</dd> 
<dt>•</dt> 
<dd><i>log_buf</i> is a pointer to a caller-allocated buffer in which the in-kernel verifier can store the verification log. This log is a multi-line string that can be checked by the program author in order to understand how the verifier came to the conclusion that the eBPF program is unsafe. The format of the output can change at any time as the verifier evolves.</dd> 
<dt>•</dt> 
<dd><i>log_size</i> size of the buffer pointed to by <i>log_buf</i>. If the size of the buffer is not large enough to store all verifier messages, -1 is returned and <i>errno</i> is set to <b>ENOSPC</b>.</dd> 
<dt>•</dt> 
<dd><i>log_level</i> verbosity level of the verifier. A value of zero means that the verifier will not provide a log; in this case, <i>log_buf</i> must be a null pointer, and <i>log_size</i> must be zero.</dd>
</dl>
<p>Applying <b><a href="/docs/linux/man/2-close/">close</a></b>(2) to the file descriptor returned by <b>BPF_PROG_LOAD</b> will unload the eBPF program (but see NOTES).</p>
<p>Maps are accessible from eBPF programs and are used to exchange data between eBPF programs and between eBPF programs and user-space programs. For example, eBPF programs can process various events (like kprobe, packets) and store their data into a map, and user-space programs can then fetch data from the map. Conversely, user-space programs can use a map as a configuration mechanism, populating the map with values checked by the eBPF program, which then modifies its behavior on the fly according to those values.</p> <h3>eBPF program types</h3>
<p>The eBPF program type (<i>prog_type</i>) determines the subset of kernel helper functions that the program may call. The program type also determines the program input (context)—the format of <i>struct bpf_context</i> (which is the data blob passed into the eBPF program as the first argument).</p>
<p>For example, a tracing program does not have the exact same subset of helper functions as a socket filter program (though they may have some helpers in common). Similarly, the input (context) for a tracing program is a set of register values, while for a socket filter it is a network packet.</p>
<p>The set of functions available to eBPF programs of a given type may increase in the future.</p>
<p>The following program types are supported:</p>
<dl> 
<dt><b>BPF_PROG_TYPE_SOCKET_FILTER</b> (since Linux 3.19)</dt> 
<dd>Currently, the set of functions for <b>BPF_PROG_TYPE_SOCKET_FILTER</b> is:</dd>
<dd><pre>bpf_map_lookup_elem(map_fd, void *key)
                    /* look up key in a map_fd */
bpf_map_update_elem(map_fd, void *key, void *value)
                    /* update key/value */
bpf_map_delete_elem(map_fd, void *key)
                    /* delete key in a map_fd */
    </pre> </dd> 
 
<dd>The <i>bpf_context</i> argument is a pointer to a <i>struct __sk_buff</i>.</dd></dl>
<dl> 
<dt><b>BPF_PROG_TYPE_KPROBE</b> (since Linux 4.1)</dt> 
<dd>[To be documented]</dd> 
<dt><b>BPF_PROG_TYPE_SCHED_CLS</b> (since Linux 4.1)</dt> 
<dd>[To be documented]</dd> 
<dt><b>BPF_PROG_TYPE_SCHED_ACT</b> (since Linux 4.1)</dt> 
<dd>[To be documented]</dd>
</dl> <h3>Events</h3>
<p>Once a program is loaded, it can be attached to an event. Various kernel subsystems have different ways to do so.</p>
<p>Since Linux 3.19, the following call will attach the program <i>prog_fd</i> to the socket <i>sockfd</i>, which was created by an earlier call to <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2):</p>

<pre>setsockopt(sockfd, SOL_SOCKET, SO_ATTACH_BPF,
           &amp;prog_fd, sizeof(prog_fd));
</pre><p>Since Linux 4.1, the following call may be used to attach the eBPF program referred to by the file descriptor <i>prog_fd</i> to a perf event file descriptor, <i>event_fd</i>, that was created by a previous call to <b><a href="/docs/linux/man/2-perf_event_open/">perf_event_open</a></b>(2):</p>

<pre>ioctl(event_fd, PERF_EVENT_IOC_SET_BPF, prog_fd);
</pre><h2>RETURN VALUE</h2>
<p>For a successful call, the return value depends on the operation:</p>
<dl> 
<dt><b>BPF_MAP_CREATE</b></dt> 
<dd>The new file descriptor associated with the eBPF map.</dd> 
<dt><b>BPF_PROG_LOAD</b></dt> 
<dd>The new file descriptor associated with the eBPF program.</dd> 
<dt>All other commands</dt> 
<dd>Zero.</dd>
</dl>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>E2BIG</b></dt> 
<dd>The eBPF program is too large or a map reached the <i>max_entries</i> limit (maximum number of elements).</dd> 
<dt><b>EACCES</b></dt> 
<dd>For <b>BPF_PROG_LOAD</b>, even though all program instructions are valid, the program has been rejected because it was deemed unsafe. This may be because it may have accessed a disallowed memory region or an uninitialized stack/register or because the function constraints don't match the actual types or because there was a misaligned memory access. In this case, it is recommended to call <b>bpf</b>() again with <i>log_level = 1</i> and examine <i>log_buf</i> for the specific reason provided by the verifier.</dd> 
<dt><b>EAGAIN</b></dt> 
<dd>For <b>BPF_PROG_LOAD</b>, indicates that needed resources are blocked. This happens when the verifier detects pending signals while it is checking the validity of the bpf program. In this case, just call <b>bpf</b>() again with the same parameters.</dd> 
<dt><b>EBADF</b></dt> 
<dd><i>fd</i> is not an open file descriptor.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>One of the pointers (<i>key</i> or <i>value</i> or <i>log_buf</i> or <i>insns</i>) is outside the accessible address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The value specified in <i>cmd</i> is not recognized by this kernel.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>For <b>BPF_MAP_CREATE</b>, either <i>map_type</i> or attributes are invalid.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>For <b>BPF_MAP_*_ELEM</b> commands, some of the fields of <i>union bpf_attr</i> that are not used by this command are not set to zero.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>For <b>BPF_PROG_LOAD</b>, indicates an attempt to load an invalid program. eBPF programs can be deemed invalid due to unrecognized instructions, the use of reserved fields, jumps out of range, infinite loops or calls of unknown functions.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>For <b>BPF_MAP_LOOKUP_ELEM</b> or <b>BPF_MAP_DELETE_ELEM</b>, indicates that the element with the given <i>key</i> was not found.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Cannot allocate sufficient memory.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The call was made without sufficient privilege (without the <b>CAP_SYS_ADMIN</b> capability).</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 3.18.</p> <h2>NOTES</h2>
<p>Prior to Linux 4.4, all <b>bpf</b>() commands require the caller to have the <b>CAP_SYS_ADMIN</b> capability. From Linux 4.4 onwards, an unprivileged user may create limited programs of type <b>BPF_PROG_TYPE_SOCKET_FILTER</b> and associated maps. However they may not store kernel pointers within the maps and are presently limited to the following helper functions:</p>
<dl> 
<dt>•</dt> 
<dd>get_random</dd> 
<dt>•</dt> 
<dd>get_smp_processor_id</dd> 
<dt>•</dt> 
<dd>tail_call</dd> 
<dt>•</dt> 
<dd>ktime_get_ns</dd>
</dl>
<p>Unprivileged access may be blocked by writing the value 1 to the file <i>/proc/sys/kernel/unprivileged_bpf_disabled</i>.</p>
<p>eBPF objects (maps and programs) can be shared between processes. For example, after <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), the child inherits file descriptors referring to the same eBPF objects. In addition, file descriptors referring to eBPF objects can be transferred over UNIX domain sockets. File descriptors referring to eBPF objects can be duplicated in the usual way, using <b><a href="/docs/linux/man/2-dup/">dup</a></b>(2) and similar calls. An eBPF object is deallocated only after all file descriptors referring to the object have been closed.</p>
<p>eBPF programs can be written in a restricted C that is compiled (using the <b>clang</b> compiler) into eBPF bytecode. Various features are omitted from this restricted C, such as loops, global variables, variadic functions, floating-point numbers, and passing structures as function arguments. Some examples can be found in the <i>samples/bpf/*_kern.c</i> files in the kernel source tree.</p>
<p>The kernel contains a just-in-time (JIT) compiler that translates eBPF bytecode into native machine code for better performance. Before Linux 4.15, the JIT compiler is disabled by default, but its operation can be controlled by writing one of the following integer strings to the file <i>/proc/sys/net/core/bpf_jit_enable</i>:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>Disable JIT compilation (default).</dd> 
<dt><b>1</b></dt> 
<dd>Normal compilation.</dd> 
<dt><b>2</b></dt> 
<dd>Debugging mode. The generated opcodes are dumped in hexadecimal into the kernel log. These opcodes can then be disassembled using the program <i>tools/net/bpf_jit_disasm.c</i> provided in the kernel source tree.</dd>
</dl>
<p>Since Linux 4.15, the kernel may be configured with the <b>CONFIG_BPF_JIT_ALWAYS_ON</b> option. In this case, the JIT compiler is always enabled, and the <i>bpf_jit_enable</i> is initialized to 1 and is immutable. (This kernel configuration option was provided as a mitigation for one of the Spectre attacks against the BPF interpreter.)</p>
<p>The JIT compiler for eBPF is currently available for the following architectures:</p>
<dl> 
<dt>•</dt> 
<dd>x86-64 (since Linux 3.18; cBPF since Linux 3.0);</dd> 
<dt>•</dt> 
<dd>ARM32 (since Linux 3.18; cBPF since Linux 3.4);</dd> 
<dt>•</dt> 
<dd>SPARC 32 (since Linux 3.18; cBPF since Linux 3.5);</dd> 
<dt>•</dt> 
<dd>ARM-64 (since Linux 3.18);</dd> 
<dt>•</dt> 
<dd>s390 (since Linux 4.1; cBPF since Linux 3.7);</dd> 
<dt>•</dt> 
<dd>PowerPC 64 (since Linux 4.8; cBPF since Linux 3.1);</dd> 
<dt>•</dt> 
<dd>SPARC 64 (since Linux 4.12);</dd> 
<dt>•</dt> 
<dd>x86-32 (since Linux 4.18);</dd> 
<dt>•</dt> 
<dd>MIPS 64 (since Linux 4.18; cBPF since Linux 3.16);</dd> 
<dt>•</dt> 
<dd>riscv (since Linux 5.1).</dd>
</dl> <h2>EXAMPLES</h2>
<pre>#include &lt;stdcountof.h&gt;
/* bpf+sockets example:
 * 1.  create array map of 256 elements
 * 2.  load program that counts number of packets received
 *    r0 = skb-&gt;data[ETH_HLEN + offsetof(struct iphdr, protocol)]
 *    map[r0]++
 * 3.  attach prog_fd to raw socket via setsockopt()
 * 4.  print number of received TCP/UDP packets every second
 */
int
main(int argc, char *argv[])
{
    int sock, map_fd, prog_fd, key;
    long long value = 0, tcp_cnt, udp_cnt;
    map_fd = bpf_create_map(BPF_MAP_TYPE_ARRAY, sizeof(key),
                            sizeof(value), 256);
    if (map_fd &lt; 0) {
        printf(&quot;failed to create map '%s'\n&quot;, strerror(errno));
        /* likely not run as root */
        return 1;
    }
    struct bpf_insn prog[] = {
        BPF_MOV64_REG(BPF_REG_6, BPF_REG_1),        /* r6 = r1 */
        BPF_LD_ABS(BPF_B, ETH_HLEN + offsetof(struct iphdr, protocol)),
                                /* r0 = ip-&gt;proto */
        BPF_STX_MEM(BPF_W, BPF_REG_10, BPF_REG_0, -4),
                                /* *(u32 *) (fp - 4) = r0 */
        BPF_MOV64_REG(BPF_REG_2, BPF_REG_10),       /* r2 = fp */
        BPF_ALU64_IMM(BPF_ADD, BPF_REG_2, -4),      /* r2 = r2 - 4 */
        BPF_LD_MAP_FD(BPF_REG_1, map_fd),           /* r1 = map_fd */
        BPF_CALL_FUNC(BPF_FUNC_map_lookup_elem),
                                /* r0 = map_lookup(r1, r2) */
        BPF_JMP_IMM(BPF_JEQ, BPF_REG_0, 0, 2),
                                /* if (r0 == 0) goto pc+2 */
        BPF_MOV64_IMM(BPF_REG_1, 1),                /* r1 = 1 */
        BPF_XADD(BPF_DW, BPF_REG_0, BPF_REG_1, 0, 0),
                                /* lock *(u64 *) r0 += r1 */
        BPF_MOV64_IMM(BPF_REG_0, 0),                /* r0 = 0 */
        BPF_EXIT_INSN(),                            /* return r0 */
    };
    prog_fd = bpf_prog_load(BPF_PROG_TYPE_SOCKET_FILTER, prog,
                            countof(prog), &quot;GPL&quot;);
    sock = open_raw_sock(&quot;lo&quot;);
    assert(setsockopt(sock, SOL_SOCKET, SO_ATTACH_BPF, &amp;prog_fd,
                      sizeof(prog_fd)) == 0);
    for (;;) {
        key = IPPROTO_TCP;
        assert(bpf_lookup_elem(map_fd, &amp;key, &amp;tcp_cnt) == 0);
        key = IPPROTO_UDP;
        assert(bpf_lookup_elem(map_fd, &amp;key, &amp;udp_cnt) == 0);
        printf(&quot;TCP %lld UDP %lld packets\n&quot;, tcp_cnt, udp_cnt);
        sleep(1);
    }
    return 0;
}
</pre>
<p>Some complete working code can be found in the <i>samples/bpf</i> directory in the kernel source tree.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-seccomp/">seccomp</a></b>(2), <b><a href="/docs/linux/man/7-bpf-helpers/">bpf-helpers</a></b>(7), <b><a href="/docs/linux/man/7-socket/">socket</a></b>(7), <b><a href="/docs/linux/man/8-tc/">tc</a></b>(8), <b><a href="/docs/linux/man/8-tc-bpf/">tc-bpf</a></b>(8)</p>
<p>Both classic and extended BPF are explained in the kernel source file <i>Documentation/networking/filter.rst</i>.</p>

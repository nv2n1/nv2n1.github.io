---
title: "fi_av_set_intersect(3)"
name: "fi_av_set_intersect"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fi_av_set_intersect/"
description: "fi_av_set – Address vector set operations"
---

<p>fi_av_set – Address vector set operations</p>
<dl> 
<dt>fi_av_set / fi_close</dt> 
<dd>Open or close an address vector set</dd> 
<dt>fi_av_set_union</dt> 
<dd>Perform a set union operation on two AV sets</dd> 
<dt>fi_av_set_intersect</dt> 
<dd>Perform a set intersect operation on two AV sets</dd> 
<dt>fi_av_set_diff</dt> 
<dd>Perform a set difference operation on two AV sets</dd> 
<dt>fi_av_set_insert</dt> 
<dd>Add an address to an AV set</dd> 
<dt>fi_av_set_remove</dt> 
<dd>Remove an address from an AV set</dd> 
<dt>fi_av_set_addr</dt> 
<dd>Obtain a collective address for current addresses in an AV set</dd>
</dl> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;rdma/fi_collective.h&gt;
int fi_av_set(struct fid_av *av, struct fi_av_set_attr *attr,
      struct fid_av_set **set, void * context);
int fi_av_set_union(struct fid_av_set *dst, const struct fid_av_set *src);
int fi_av_set_intersect(struct fid_av_set *dst, const struct fid_av_set *src);
int fi_av_set_diff(struct fid_av_set *dst, const struct fid_av_set *src);
int fi_av_set_insert(struct fid_av_set *set, fi_addr_t addr);
int fi_av_set_remove(struct fid_av_set *set, fi_addr_t addr);
int fi_av_set_addr(struct fid_av_set *set, fi_addr_t *coll_addr);
int fi_close(struct fid *av_set);
    </pre> </dd>
</dl><h2>ARGUMENTS</h2>
<dl> 
<dt><i>av</i></dt> 
<dd>Address vector</dd> 
<dt><i>set</i></dt> 
<dd>Address vector set</dd> 
<dt><i>dst</i></dt> 
<dd>Address vector set updated by set operation</dd> 
<dt><i>src</i></dt> 
<dd>Address vector set providing input to a set operation</dd> 
<dt><i>attr</i></dt> 
<dd>Address vector set attributes</dd> 
<dt><i>context</i></dt> 
<dd>User specified context associated with the address vector set</dd> 
<dt><i>flags</i></dt> 
<dd>Additional flags to apply to the operation.</dd> 
<dt><i>addr</i></dt> 
<dd>Destination address to insert to remove from AV set.</dd> 
<dt><i>coll_addr</i></dt> 
<dd>Address identifying collective group.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>An address vector set (AV set) represents an ordered subset of addresses of an address vector. AV sets are used to identify the participants in a collective operation. Endpoints use the fi_join_collective() operation to associate itself with an AV set. The join collective operation provides an fi_addr that is used when communicating with a collective group.</p>
<p>The creation and manipulation of an AV set is a local operation. No fabric traffic is exchanged between peers. As a result, each peer is responsible for creating matching AV sets as part of their collective membership definition. See fi_collective(3) for a discussion of membership models.</p> <h3>fi_av_set</h3>
<p>The fi_av_set call creates a new AV set. The initial properties of the AV set are specified through the struct fi_av_set_attr parameter. This structure is defined below, and allows including a subset of addresses in the AV set as part of AV set creation. Addresses may be added or removed from an AV set using the AV set interfaces defined below.</p> <h3>fi_av_set_attr</h3>
<dl> 
 
<dd> <pre>struct fi_av_set_attr {
    size_t count;
    fi_addr_t start_addr;
    fi_addr_t end_addr;
    uint64_t stride;
    size_t comm_key_size;
    uint8_t *comm_key;
    uint64_t flags;
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>count</i></dt> 
<dd>Indicates the expected the number of members that will be a part of the AV set. The provider uses this to optimize resource allocations. If count is 0, the provider will select a size based on available system configuration data or underlying limitations.</dd> 
<dt><i>start_addr / end_addr</i></dt> 
<dd>The starting and ending addresses, inclusive, to include as part of the AV set. The use of start and end address require that the associated AV have been created as type FI_AV_TABLE. Valid addresses in the AV which fall within the specified range and which meet other requirements (such as stride) will be added as initial members to the AV set. The start_addr and end_addr must be set to FI_ADDR_NOTAVAIL if creating an empty AV set, a communication key is being provided, or the AV is of type FI_AV_MAP.</dd>
</dl>
<p>The number of addresses between start_addr and end_addr must be less than or equal to the specified count value.</p>
<dl> 
<dt><i>stride</i></dt> 
<dd>The number of entries between successive addresses included in the AV set. The AV set will include all addresses from start_addr + stride x i, for increasing, non-negative, integer values of i, up to end_addr. A stride of 1 indicates that all addresses between start_addr and end_addr should be added to the AV set. Stride should be set to 0 unless the start_addr and end_addr fields are valid.</dd> 
<dt><i>comm_key_size</i></dt> 
<dd>The length of the communication key in bytes. This field should be 0 if a communication key is not available.</dd> 
<dt><i>comm_key</i></dt> 
<dd>If supported by the fabric, this represents a key associated with the AV set. The communication key is used by applications that directly manage collective membership through a fabric management agent or resource manager. The key is used to convey that results of the membership setup to the underlying provider. The use and format of a communication key is fabric provider specific.</dd> 
<dt><i>flags</i></dt> 
<dd>Flags may be used to configure the AV set, including restricting which collective operations the AV set needs to support. See the flags section for a list of flags that may be specified when creating the AV set.</dd>
</dl> <h3>fi_av_set_union</h3>
<p>The AV set union call adds all addresses in the source AV set that are not in the destination AV set to the destination AV set. Where ordering matters, the newly inserted addresses are placed at the end of the AV set.</p> <h3>fi_av_set_intersect</h3>
<p>The AV set intersect call remove all addresses from the destination AV set that are not also members of the source AV set. The order of the addresses in the destination AV set is unchanged.</p> <h3>fi_av_set_diff</h3>
<p>The AV set difference call removes all address from the destination AV set that are also members of the source AV set. The order of the addresses in the destination AV set is unchanged.</p> <h3>fi_av_set_insert</h3>
<p>The AV set insert call appends the specified address to the end of the AV set.</p> <h3>fi_av_set_remove</h3>
<p>The AV set remove call removes the specified address from the given AV set. The order of the remaining addresses in the AV set is unchanged.</p> <h3>fi_av_set_addr</h3>
<p>Returns an address that may be used to communicate with all current members of an AV set. This is a local operation only that does not involve network communication. The returned address may be used as input into fi_join_collective. Note that attempting to use the address returned from fi_av_set_addr (e.g. passing it to fi_join_collective) while simultaneously modifying the addresses stored in an AV set results in undefined behavior.</p> <h3>fi_close</h3>
<p>Closes an AV set and releases all resources associated with it. Any operations active at the time an AV set is closed will be aborted, with the result of the collective undefined.</p> <h2>FLAGS</h2>
<p>The following flags may be specified as part of AV set creation.</p>
<dl> 
<dt><i>FI_UNIVERSE</i></dt> 
<dd>When set, then the AV set will be created containing all addresses stored in the corresponding AV.</dd> 
<dt><i>FI_BARRIER_SET</i></dt> 
<dd>If set, the AV set will be configured to support barrier operations.</dd> 
<dt><i>FI_BROADCAST_SET</i></dt> 
<dd>If set, the AV set will be configured to support broadcast operations.</dd> 
<dt><i>FI_ALLTOALL_SET</i></dt> 
<dd>If set, the AV set will be configured to support all to all operations.</dd> 
<dt><i>FI_ALLREDUCE_SET</i></dt> 
<dd>If set, the AV set will be configured to support all reduce operations.</dd> 
<dt><i>FI_ALLGATHER_SET</i></dt> 
<dd>If set, the AV set will be configured to support all gather operations.</dd> 
<dt><i>FI_REDUCE_SCATTER_SET</i></dt> 
<dd>If set, the AV set will be configured to support reduce scatter operations.</dd> 
<dt><i>FI_REDUCE_SET</i></dt> 
<dd>If set, the AV set will be configured to support reduce operations.</dd> 
<dt><i>FI_SCATTER_SET</i></dt> 
<dd>If set, the AV set will be configured to support scatter operations.</dd> 
<dt><i>FI_GATHER_SET</i></dt> 
<dd>If set, the AV set will be configured to support gather operations.</dd>
</dl> <h2>NOTES</h2>
<p>Developers who are familiar with MPI will find that AV sets are similar to MPI groups, and may act as a direct mapping in some, but not all, situations.</p>
<p>By default an AV set will be created to support all collective operations supported by the underlying provider (see fi_query_collective). Users may reduce resource requirements by specifying only those collection operations needed by the AV set through the use of creation flags: FI_BARRIER_SET, FI_BROADCAST_SET, etc. If no such flags are specified, the AV set will be configured to support any that are supported. It is an error for a user to request an unsupported collective.</p> <h2>RETURN VALUES</h2>
<p>Returns 0 on success. On error, a negative value corresponding to fabric errno is returned. Fabric errno values are defined in rdma/fi_errno.h.</p> <h2>SEE ALSO</h2>
<p>fi_av(3), fi_collective(3)</p> <h2>AUTHORS</h2>
<p>OpenFabrics.</p>

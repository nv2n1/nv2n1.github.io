---
title: "fi_fabric2(3)"
name: "fi_fabric2"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fi_fabric2/"
description: "fi_fabric – Fabric network operations"
---

<p>fi_fabric – Fabric network operations</p>
<dl> 
<dt>fi_fabric / fi_close</dt> 
<dd>Open / close a fabric network</dd> 
<dt>fi_tostr / fi_tostr_r</dt> 
<dd>Convert fabric attributes, flags, and capabilities to printable string</dd>
</dl> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;rdma/fabric.h&gt;
int fi_fabric(struct fi_fabric_attr *attr,
    struct fid_fabric **fabric, void *context);
int fi_close(struct fid *fabric);
char * fi_tostr(const void *data, enum fi_type datatype);
char * fi_tostr_r(char *buf, size_t len, const void *data,
    enum fi_type datatype);
    </pre> </dd>
</dl><h2>ARGUMENTS</h2>
<dl> 
<dt><i>attr</i></dt> 
<dd>Attributes of fabric to open.</dd> 
<dt><i>fabric</i></dt> 
<dd>Fabric network</dd> 
<dt><i>context</i></dt> 
<dd>User specified context associated with the opened object. This context is returned as part of any associated asynchronous event.</dd> 
<dt><i>buf</i></dt> 
<dd>Output buffer to write string.</dd> 
<dt><i>len</i></dt> 
<dd>Size in bytes of memory referenced by buf.</dd> 
<dt><i>data</i></dt> 
<dd>Input data to convert into a string. The format of data is determined by the datatype parameter.</dd> 
<dt><i>datatype</i></dt> 
<dd>Indicates the data to convert to a printable string.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>A fabric identifier is used to reference opened fabric resources and library related objects.</p>
<p>The fabric network represents a collection of hardware and software resources that access a single physical or virtual network. All network ports on a system that can communicate with each other through their attached networks belong to the same fabric. A fabric network shares network addresses and can span multiple providers. An application must open a fabric network prior to allocating other network resources, such as communication endpoints.</p> <h3>fi_fabric</h3>
<p>Opens a fabric network provider. The attributes of the fabric provider are specified through the open call, and may be obtained by calling fi_getinfo.</p> <h3>fi_close</h3>
<p>The fi_close call is used to release all resources associated with a fabric object. All items associated with the opened fabric must be released prior to calling fi_close.</p> <h3>fi_tostr / fi_tostr_r</h3>
<p>Converts fabric interface attributes, capabilities, flags, and enum values into a printable string. The data parameter accepts a pointer to the attribute or value(s) to display, with the datatype parameter indicating the type of data referenced by the data parameter. Valid values for the datatype are listed below, along with the corresponding datatype or field value.</p>
<dl> 
<dt><i>FI_TYPE_INFO</i></dt> 
<dd>struct fi_info, including all substructures and fields</dd> 
<dt><i>FI_TYPE_EP_TYPE</i></dt> 
<dd>struct fi_info::type field</dd> 
<dt><i>FI_TYPE_EP_CAP</i></dt> 
<dd>struct fi_info::ep_cap field</dd> 
<dt><i>FI_TYPE_OP_FLAGS</i></dt> 
<dd>struct fi_info::op_flags field, or general uint64_t flags</dd> 
<dt><i>FI_TYPE_ADDR_FORMAT</i></dt> 
<dd>struct fi_info::addr_format field</dd> 
<dt><i>FI_TYPE_TX_ATTR</i></dt> 
<dd>struct fi_tx_attr</dd> 
<dt><i>FI_TYPE_RX_ATTR</i></dt> 
<dd>struct fi_rx_attr</dd> 
<dt><i>FI_TYPE_EP_ATTR</i></dt> 
<dd>struct fi_ep_attr</dd> 
<dt><i>FI_TYPE_DOMAIN_ATTR</i></dt> 
<dd>struct fi_domain_attr</dd> 
<dt><i>FI_TYPE_FABRIC_ATTR</i></dt> 
<dd>struct fi_fabric_attr</dd> 
<dt><i>FI_TYPE_THREADING</i></dt> 
<dd>enum fi_threading</dd> 
<dt><i>FI_TYPE_PROGRESS</i></dt> 
<dd>enum fi_progress</dd> 
<dt><i>FI_TYPE_PROTOCOL</i></dt> 
<dd>struct fi_ep_attr::protocol field</dd> 
<dt><i>FI_TYPE_MSG_ORDER</i></dt> 
<dd>struct fi_ep_attr::msg_order field</dd> 
<dt><i>FI_TYPE_MODE</i></dt> 
<dd>struct fi_info::mode field</dd> 
<dt><i>FI_TYPE_AV_TYPE</i></dt> 
<dd>enum fi_av_type</dd> 
<dt><i>FI_TYPE_ATOMIC_TYPE</i></dt> 
<dd>enum fi_datatype</dd> 
<dt><i>FI_TYPE_ATOMIC_OP</i></dt> 
<dd>enum fi_op</dd> 
<dt><i>FI_TYPE_VERSION</i></dt> 
<dd>Returns the library version of libfabric in string form. The data parameter is ignored.</dd> 
<dt><i>FI_TYPE_EQ_EVENT</i></dt> 
<dd>uint32_t event parameter returned from fi_eq_read(). See fi_eq(3) for a list of known values.</dd> 
<dt><i>FI_TYPE_CQ_EVENT_FLAGS</i></dt> 
<dd>uint64_t flags field in fi_cq_xxx_entry structures. See fi_cq(3) for valid flags.</dd> 
<dt><i>FI_TYPE_MR_MODE</i></dt> 
<dd>struct fi_domain_attr::mr_mode flags</dd> 
<dt><i>FI_TYPE_OP_TYPE</i></dt> 
<dd>enum fi_op_type</dd> 
<dt><i>FI_TYPE_FID</i></dt> 
<dd>struct fid *</dd> 
<dt><i>FI_TYPE_HMEM_IFACE</i></dt> 
<dd>enum fi_hmem_iface *</dd> 
<dt><i>FI_TYPE_CQ_FORMAT</i></dt> 
<dd>enum fi_cq_format</dd> 
<dt><i>FI_TYPE_LOG_LEVEL</i></dt> 
<dd>enum fi_log_level</dd> 
<dt><i>FI_TYPE_LOG_SUBSYS</i></dt> 
<dd>enum fi_log_subsys</dd>
</dl>
<p>fi_tostr() will return a pointer to an internal libfabric buffer that should not be modified, and will be overwritten the next time fi_tostr() is invoked. fi_tostr() is not thread safe.</p>
<p>The fi_tostr_r() function is a re-entrant and thread safe version of fi_tostr(). It writes the string into a buffer provided by the caller. fi_tostr_r() returns the start of the caller’s buffer.</p> <h2>NOTES</h2>
<p>The following resources are associated with fabric domains: access domains, passive endpoints, and CM event queues.</p> <h2>FABRIC ATTRIBUTES</h2>
<p>The fi_fabric_attr structure defines the set of attributes associated with a fabric and a fabric provider.</p>
<dl> 
 
<dd> <pre>struct fi_fabric_attr {
    struct fid_fabric *fabric;
    char              *name;
    char              *prov_name;
    uint32_t          prov_version;
    uint32_t          api_version;
};
    </pre> </dd>
</dl> <h3>fabric</h3>
<p>On input to fi_getinfo, a user may set this to an opened fabric instance to restrict output to the given fabric. On output from fi_getinfo, if no fabric was specified, but the user has an opened instance of the named fabric, this will reference the first opened instance. If no instance has been opened, this field will be NULL.</p>
<p>The fabric instance returned by fi_getinfo should only be considered valid if the application does not close any fabric instances from another thread while fi_getinfo is being processed.</p> <h3>name</h3>
<p>A fabric identifier.</p> <h3>prov_name - Provider Name</h3>
<p>The name of the underlying fabric provider.</p>
<p>To request an utility provider layered over a specific core provider, both the provider names have to be specified using “;” as delimiter.</p>
<p>e.g. “ofi_rxm;verbs” or “verbs;ofi_rxm”</p>
<p>For debugging and administrative purposes, environment variables can be used to control which fabric providers will be registered with libfabric. Specifying “FI_PROVIDER=foo,bar” will allow any providers with the names “foo” or “bar” to be registered. Similarly, specifying “FI_PROVIDER=^foo,bar” will prevent any providers with the names “foo” or “bar” from being registered. Providers which are not registered will not appear in fi_getinfo results. Applications which need a specific set of providers should implement their own filtering of fi_getinfo’s results rather than relying on these environment variables in a production setting.</p> <h3>prov_version - Provider Version</h3>
<p>Version information for the fabric provider, in a major.minor format. The use of the FI_MAJOR() and FI_MINOR() version macros may be used to extract the major and minor version data. See fi_version(3).</p>
<p>In case of an utility provider layered over a core provider, the version would always refer to that of the utility provider.</p> <h3>api_version</h3>
<p>The interface version requested by the application. This value corresponds to the version parameter passed into fi_getinfo(3).</p> <h2>RETURN VALUE</h2>
<p>Returns FI_SUCCESS on success. On error, a negative value corresponding to fabric errno is returned. Fabric errno values are defined in rdma/fi_errno.h.</p>  <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-fabric/">fabric</a>(7), fi_getinfo(3), fi_domain(3), fi_eq(3), fi_endpoint(3)</p> <h2>AUTHORS</h2>
<p>OpenFabrics.</p>

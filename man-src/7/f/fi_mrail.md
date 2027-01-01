---
title: "fi_mrail(7)"
name: "fi_mrail"
section: "7"
letter: "f"
url: "/docs/linux/man/7-fi_mrail/"
description: "fi_mrail – The Multi-Rail Utility Provider"
---

<p>fi_mrail – The Multi-Rail Utility Provider</p> <h2>OVERVIEW</h2>
<p>The mrail provider (ofi_mrail) is an utility provider that layers over an underlying provider to enable the use of multiple network ports (rails). This increases the total available bandwidth of an underlying provider. The current status of mrail provider is experimental - not all libfabric features are supported and performance is not guaranteed.</p> <h2>REQUIREMENTS</h2> <h3>Requirements for underlying provider</h3>
<p>mrail provider requires the underlying provider to support the following capabilities / modes:</p>
<dl> 
<dt>•</dt> 
<dd>Buffered receive (FI_BUFFERED_RECV)</dd> 
<dt>•</dt> 
<dd>FI_SOURCE</dd> 
<dt>•</dt> 
<dd>FI_AV_TABLE</dd>
</dl> <h3>Requirements for applications</h3>
<p>Applications need to: * Support FI_MR_RAW MR mode bit to make use of FI_RMA capability. * Set FI_OFI_MRAIL_ADDR env variable (see RUNTIME PARAMETERS section below).</p> <h2>SUPPORTED FEATURES</h2>
<dl> 
<dt><i>Endpoint types</i></dt> 
<dd>The provider supports only <i>FI_EP_RDM</i>.</dd> 
<dt><i>Endpoint capabilities</i></dt> 
<dd>The following data transfer interface is supported: <i>FI_MSG</i>, <i>FI_TAGGED</i>, <i>FI_RMA</i>.</dd> 
<dt># LIMITATIONS</dt> 
<dd>Limitations of the underlying provider may show up as that of mrail provider. mrail provider doesn’t allow pass-through of any mode bits to the underlying provider.</dd>
</dl> <h3>Unsupported features</h3>
<p>The following are the major libfabric features that are not supported. Any other feature not listed in “Supported features” can be assumed as unsupported.</p>
<dl> 
<dt>•</dt> 
<dd>FI_ATOMIC</dd> 
<dt>•</dt> 
<dd>Scalable endpoints</dd> 
<dt>•</dt> 
<dd>Shared contexts</dd> 
<dt>•</dt> 
<dd>FABRIC_DIRECT</dd> 
<dt>•</dt> 
<dd>Multicast</dd> 
<dt>•</dt> 
<dd>Triggered operations</dd>
</dl> <h2>FUNCTIONALITY OVERVIEW</h2>
<p>For messages (FI_MSG, FI_TAGGED), the provider uses different policies to send messages over one or more rails based on message size (See <i>FI_OFI_MRIAL_CONFIG</i> in the RUNTIME PARAMETERS section). Ordering is guaranteed through the use of sequence numbers.</p>
<p>For RMA, the data is striped equally across all rails.</p> <h2>RUNTIME PARAMETERS</h2>
<p>The ofi_mrail provider checks for the following environment variables.</p>
<dl> 
<dt><i>FI_OFI_MRAIL_ADDR</i></dt> 
<dd>Comma delimited list of individual rail addresses. Each address can be an address in FI_ADDR_STR format, a host name, an IP address, or a netdev interface name.</dd> 
<dt><i>FI_OFI_MRAIL_ADDR_STRC</i></dt> 
<dd>Deprecated. Replaced by <i>FI_OFI_MRAIL_ADDR</i>.</dd> 
<dt><i>FI_OFI_MRAIL_CONFIG</i></dt> 
<dd>Comma separated list of &lt;max_size&gt;:&lt;policy&gt; pairs, sorted in ascending order of &lt;max_size&gt;. Each pair indicated the rail sharing policy to be used for messages up to the size &lt;max_size&gt; and not covered by all previous pairs. The value of &lt;policy&gt; can be <i>fixed</i> (a fixed rail is used), <i>round-robin</i> (one rail per message, selected in round-robin fashion), or <i>striping</i> (striping across all the rails). The default configuration is 16384:fixed,ULONG_MAX:striping. The value ULONG_MAX can be input as -1.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-fabric/">fabric</a>(7), <a href="/docs/linux/man/7-fi_provider/">fi_provider</a>(7), <a href="/docs/linux/man/3-fi_getinfo/">fi_getinfo</a>(3)</p> <h2>AUTHORS</h2>
<p>OpenFabrics.</p>

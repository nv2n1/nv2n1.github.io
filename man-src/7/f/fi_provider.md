---
title: "fi_provider(7)"
name: "fi_provider"
section: "7"
letter: "f"
url: "/docs/linux/man/7-fi_provider/"
description: "fi_provider – Fabric Interface Providers"
---

<p>fi_provider – Fabric Interface Providers</p> <h2>OVERVIEW</h2>
<p>See fi_arch(7) for a brief description of how providers fit into the libfabric architecture.</p>
<p>Conceptually, a fabric provider implements and maps the libfabric API over lower-level network software and/or hardware. Most application calls into the libfabric API go directly into a provider’s implementation of that API.</p>
<p>Libfabric providers are grouped into different type: core, utility, hooking, and offload. These are describe in more detail below. The following diagram illustrates the architecture between the provider types.</p>
<dl> 
 
<dd> <pre>---------------------------- libfabric API ---------------------------- 
  [core]   provider|&lt;- [hooking provider]
[services]   API   |  --- libfabric API --- 
                   |&lt;- [utility provider]
                   |  ---------------- libfabric API ------------------ 
                   |&lt;-  [core provider] &lt;-peer API-&gt; [offload provider]
    </pre> </dd>
</dl>
<p>All providers plug into libfabric using an exported provider API. libfabric supports both internal providers, which ship with the library for user convenience, as well as external providers. External provider libraries must be in the library search path, end with the suffix “-fi”, and export the function fi_prov_ini().</p>
<p>Once registered with the libfabric core, a provider will be reported to applications as part of the discovery process. Hooking and utility providers will intercept libfabric calls from the application to perform some task before calling through to the next provider. If there’s no need to intercept a specific API call, the application will call directly to the core provider. Where possible provider to provider communication is done using the libfabric APIs itself, including the use of provider specific extensions to reduce call overhead.</p>
<p>libfabric defines a set of APIs that specifically target providers that may be used as peers. These APIs are oddly enough called peer APIs. Peer APIs are technically part of the external libfabric API, but are not designed for direct use by applications and are not considered stable for API backwards compatibility.</p> <h2>Core Providers</h2>
<p>Core providers are stand-alone providers that usually target a specific class of networking devices. That is, a specific NIC, class of network hardware, or lower-level software interface. The core providers are usually what most application developers are concerned with. Core providers may only support libfabric features and interfaces that map efficiently to the underlying hardware or network protocols.</p>
<p>The following core providers are built into libfabric by default, assuming all build pre-requisites are met. That is, necessary libraries are installed, operating system support is available, etc. This list is not exhaustive.</p>
<dl> 
<dt><i>CXI</i></dt> 
<dd>Provider for Cray’s Slingshot network. See fi_cxi(7) for more information.</dd> 
<dt><i>EFA</i></dt> 
<dd>A provider for the Amazon EC2 Elastic Fabric Adapter (EFA) (https://aws.amazon.com/hpc/efa/), a custom-built OS bypass hardware interface for inter-instance communication on EC2. See fi_efa(7) for more information.</dd> 
<dt><i>LPP</i></dt> 
<dd>A provider runs on FabreX PCIe networks. See fi_lpp(7) for more information.</dd> 
<dt><i>OPX</i></dt> 
<dd>Supports Omni-Path networking from Cornelis Networks. See fi_opx(7) for more information.</dd> 
<dt><i>PSM2</i></dt> 
<dd>Older provider for Omni-Path networks. See fi_psm2(7) for more information.</dd> 
<dt><i>PSM3</i></dt> 
<dd>Provider for Ethernet networking from Intel. See fi_psm3(7) for more information.</dd> 
<dt><i>SHM</i></dt> 
<dd>A provider for intra-node communication using shared memory. See fi_shm(7) for more information.</dd> 
<dt><i>TCP</i></dt> 
<dd>A provider which runs over the TCP/IP protocol and is available on multiple operating systems. This provider enables develop of libfabric applications on most platforms. See fi_tcp(7) for more information.</dd> 
<dt><i>UCX</i></dt> 
<dd>A provider which runs over the UCX library which is currently supported by Infiniband fabrics from NVIDIA. See fi_ucx(7) for more information.</dd> 
<dt><i>UDP</i></dt> 
<dd>A provider which runs over the UDP/IP protocol and is available on multiple operating systems. This provider enables develop of libfabric applications on most platforms. See <a href="/docs/linux/man/7-fi_udp/">fi_udp</a>(7) for more information.</dd> 
<dt><i>Verbs</i></dt> 
<dd>This provider targets RDMA NICs for both Linux and Windows platforms. See <a href="/docs/linux/man/7-fi_verbs/">fi_verbs</a>(7) for more information.</dd>
</dl> <h2>Utility Providers</h2>
<p>Utility providers are named with a starting prefix of “ofi_”. Utility providers are distinct from core providers in that they are not associated with specific classes of devices. They instead work with core providers to expand their features and interact with core providers through libfabric interfaces internally. Utility providers are used to support a specific endpoint type over a simpler endpoint type.</p>
<p>Utility providers show up as part of the return’s provider’s name. See fi_fabric(3). Utility providers are enabled automatically for core providers that do not support the feature set requested by an application.</p>
<dl> 
<dt><i>RxM</i></dt> 
<dd>Implements RDM endpoint semantics over MSG endpoints. See fi_rxm(7) for more information.</dd> 
<dt><i>RxD</i></dt> 
<dd>Implements RDM endpoint semantis over DGRAM endpoints. See fi_rxd(7) for more information.</dd>
</dl> <h2>Hooking Providers</h2>
<p>Hooking providers are mostly used for debugging purposes. Since hooking providers are built and included in release versions of libfabric, they are always available and have no impact on performance unless enabled. Hooking providers can layer over all other providers and intercept, or hook, their calls in order to perform some dedicated task, such as gathering performance data on call paths or providing debug output.</p>
<p>See fi_hook(7) for more information.</p> <h2>Offload Providers</h2>
<p>Offload providers start with the naming prefix “off_”. An offload provider is meant to be paired with other core and/or utility providers. An offload provider is intended to accelerate specific types of communication, generally by taking advantage of network services that have been offloaded into hardware, though actual hardware offload support is not a requirement.</p> <h2>LINKx (LNX) provider (Technology Preview)</h2>
<p>The LNX provider is designed to link two or more providers, allowing applications to seamlessly use multiple providers or NICs. This provider uses the libfabric peer infrastructure to aid in the use of the underlying providers. This version of the provider currently supports linking the libfabric shared memory provider for intra-node traffic and another provider for inter-node traffic. Future releases of the provider will allow linking any number of providers and provide the users with the ability to influence the way the providers are utilized for traffic load.</p>
<p>See fi_lnx(7) for more information.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-fabric/">fabric</a>(7) fi_provider(3)</p> <h2>AUTHORS</h2>
<p>OpenFabrics.</p>

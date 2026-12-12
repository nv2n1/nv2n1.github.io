---
title: "dat-conf(5)"
name: "dat-conf"
section: "5"
letter: "d"
url: "/docs/linux/man/5-dat-conf/"
description: "dat.conf - configuration file for static registration of user-level DAT rdma providers"
---

dat.conf - configuration file for static registration of user-level DAT rdma providers

<h2>Description</h2>

The DAT (direct access transport) architecture supports the use of multiple DAT providers within a single consumer application. Consumers implicitly select a provider using the Interface Adapter name parameter passed to dat_ia_open(). The subsystem that maps Interface Adapter names to provider implementations is known as the DAT registry. When a consumer calls dat_ia_open(), the appropriate provider is found and notified of the consumer's request to access the IA. After this point, all DAT API calls acting on DAT objects are automatically directed to the appropriate provider entry points. A persistent, administratively configurable database is used to store mappings from IA names to provider information. This provider information includes: the file system path to the provider library object, version information, and thread safety information. The location and format of the registry is platform dependent. This database is known as the Static Registry (SR) and is provided via entries in the <i>dat.conf</i> file. The process of adding a provider entry is termed Static Registration. 

<h2>Registry File Format</h2>

acters after # on a line are ignored (comments). 
&nbsp;*&nbsp;Lines on which there are no characters other than whitespace 
and comments are considered blank lines and are ignored. 
&nbsp;*&nbsp;Non-blank lines must have seven whitespace separated fields. 
These fields may contain whitespace if the field is quoted 
with double quotes. Within fields quoated with double quotes, 
the backslash or qoute are valid escape sequences: 
&nbsp;*&nbsp;Each non-blank line will contain the following fields: 
&nbsp;&nbsp;- The IA Name. 
&nbsp;&nbsp;- The API version of the library: 
&nbsp;&nbsp;&nbsp;&nbsp;[k|u]major.minor where&nbsp;&quot;major&quot;&nbsp;and&nbsp;&quot;minor&quot;&nbsp;are both integers 
&nbsp;&nbsp;&nbsp;&nbsp;in decimal format. User-level examples:&nbsp;&quot;u1.2&quot;, and&nbsp;&quot;u2.0&quot;. 
&nbsp;&nbsp;- Whether the library is thread-safe:&nbsp;[threadsafe|nonthreadsafe] 
&nbsp;&nbsp;- Whether this is the default section:&nbsp;[default|nondefault] 
&nbsp;&nbsp;- The library image, version included, to be loaded. 
&nbsp;&nbsp;- The vendor id and version of DAPL provider: id.major.minor&nbsp;&nbsp; 
&nbsp;&nbsp;- ia params, IA specific parameters - device name and port 
&nbsp;&nbsp;- platform params,&nbsp;(not used)&nbsp;

<h2>OpenFabrics RDMA providers:</h2>

ovider options for both 1.2 and 2.0, each using different CM services 

 
&nbsp;&nbsp;1. cma - OpenFabrics rdma_cm&nbsp;&nbsp;&nbsp;&nbsp;- uses rdma_cm services for connections 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- requires IPoIB and SA/SM services for IB 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- netdev used for device name, without port designation&nbsp;(ia_params)&nbsp; 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- Supports any transport rdma_cm supports including IB, iWARP, RoCEE 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- libdaplcma.so&nbsp;(1.2), libdaplofa&nbsp;(2.0) 

 
&nbsp;&nbsp;2. scm - uDAPL socket based CM&nbsp;&nbsp;- exchanges CM information over sockets&nbsp; 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- eliminates the need for rdma_cm, IPoIB, and SA for IB 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- verbs device used for device name with port designation&nbsp;(ia_param) 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- Supports IB, RoCEE. Doesn't support iWARP 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- libdaplscm.so&nbsp;(1.2), libdaploscm&nbsp;(2.0) 

 
&nbsp;&nbsp;3. ucm - uDAPL unreliable IB CM - exchanges CM information via IB UD QP's 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- eliminates the need for sockets or rdma_cm 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- verbs device used for device name with port designation&nbsp;(ia_param) 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- Supports IB only, no name service.&nbsp; 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- libdaplucm.so&nbsp;(1.2), libdaploucm&nbsp;(2.0)

<h2>Example entries for each OpenFabrics provider</h2>

brics rdma_cm (v1.2 and v2.0 examples) 

 
&nbsp;&nbsp;OpenIB-cma u1.2 nonthreadsafe default libdaplcma.so.1 dapl.1.2&nbsp;&quot;ib0 0&quot;&nbsp;&quot;&quot; 
&nbsp;&nbsp;ofa-v2-ib0 u2.0 nonthreadsafe default libdaplofa.so.2 dapl.2.0&nbsp;&quot;ib0 0&quot;&nbsp;&quot;&quot; 
&nbsp;&nbsp;ofa-v2-iwarp u2.0 nonthreadsafe default libdaplofa.so.2 dapl.2.0&nbsp;&quot;eth2 0&quot;&nbsp;&quot;&quot; 
&nbsp;&nbsp;ofa-v2-cma-roe-eth2 u2.0 nonthreadsafe default libdaplofa.so.2 dapl.2.0&nbsp;&quot;eth2 0&quot;&nbsp;&quot;&quot; 
&nbsp;&nbsp;ofa-v2-cma-roe-eth3 u2.0 nonthreadsafe default libdaplofa.so.2 dapl.2.0&nbsp;&quot;eth3 0&quot;&nbsp;&quot;&quot; 

 
&nbsp;&nbsp;NOTE: The OpenFabrics CMA providers use&nbsp;&lt;ia_params&gt;&nbsp;to specify the device with one of the following: 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;network address, network hostname, or netdev name;&nbsp;along with port number. 

 
&nbsp;&nbsp;2. scm - uDAPL socket based CM&nbsp;(v1.2 and v2.0 examples) 

 
&nbsp;&nbsp;OpenIB-mlx4_0-1 u1.2 nonthreadsafe default libdaplscm.so.1 dapl.1.2&nbsp;&quot;mlx4_0 1&quot;&nbsp;&quot;&quot; 
&nbsp;&nbsp;OpenIB-ipath0-1 u1.2 nonthreadsafe default libdaplscm.so.1 dapl.1.2&nbsp;&quot;ipath0 1&quot;&nbsp;&quot;&quot; 
&nbsp;&nbsp;ofa-v2-mlx4_0-1 u2.0 nonthreadsafe default libdaploscm.so.2 dapl.2.0&nbsp;&quot;mlx4_0 1&quot;&nbsp;&quot;&quot; 
&nbsp;&nbsp;ofa-v2-mlx4_0-2 u2.0 nonthreadsafe default libdaploscm.so.2 dapl.2.0&nbsp;&quot;mlx4_0 2&quot;&nbsp;&quot;&quot; 
&nbsp;&nbsp;ofa-v2-mlx4_1-1 u2.0 nonthreadsafe default libdaploscm.so.2 dapl.2.0&nbsp;&quot;mlx4_1 1&quot;&nbsp;&quot;&quot; 
&nbsp;&nbsp;ofa-v2-ehca0-1 u2.0 nonthreadsafe default libdaploscm.so.2 dapl.2.0&nbsp;&quot;ehca0 1&quot;&nbsp;&quot;&quot; 
&nbsp;&nbsp;ofa-v2-scm-roe-mlx4_0-1 u2.0 nonthreadsafe default libdaploscm.so.2 dapl.2.0&nbsp;&quot;mlx4_0 1&quot;&nbsp;&quot;&quot; 

 
&nbsp;&nbsp;3. ucm - uDAPL unreliable IB CM&nbsp;&nbsp;(not supported in 1.2, v2.0 examples) 

 
&nbsp;&nbsp;ofa-v2-mlx4_0-1u u2.0 nonthreadsafe default libdaploucm.so.2 dapl.2.0&nbsp;&quot;mlx4_0 1&quot;&nbsp;&quot;&quot; 
&nbsp;&nbsp;ofa-v2-mlx4_0-2u u2.0 nonthreadsafe default libdaploucm.so.2 dapl.2.0&nbsp;&quot;mlx4_0 2&quot;&nbsp;&quot;&quot; 
&nbsp;&nbsp;ofa-v2-ipath0-1u u2.0 nonthreadsafe default libdaploucm.so.2 dapl.2.0&nbsp;&quot;ipath0 1&quot;&nbsp;&quot;&quot; 
&nbsp;&nbsp;ofa-v2-ehca0-1u u2.0 nonthreadsafe default libdaploucm.so.2 dapl.2.0&nbsp;&quot;ehca0 1&quot;&nbsp;&quot;&quot; 

 
&nbsp;&nbsp;Note: OpenIB- and ofa-v2- IA names are unique mappings, reserved for OpenFabrics providers. 

 The default location for this configuration file is /etc/dat.conf. 

 The file location may be overridden with the environment variable DAT_OVERRIDE=/your_own_directory/your_dat.conf.

<h2>SEE ALSO rdma_cm verbs socket</h2>



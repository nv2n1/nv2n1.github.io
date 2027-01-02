---
title: "rpcsec_gss(3)"
name: "rpcsec_gss"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rpcsec_gss/"
description: "RPCSEC_GSS – GSS-API based authentication for RPC"
---

<p><code>RPCSEC_GSS</code> – GSS-API based authentication for RPC</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rpc/rpcsec_gss.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p><code>RPCSEC_GSS</code> is a security mechanism for the RPC protocol. It uses the Generic Security Service API (GSS-API) to establish a security context between a client and a server and to ensure that all subsequent communication between client and server are properly authenticated. Optionally, extra protection can be applied to the connection. The integrity service uses checksums to ensure that all data sent by a peer is received without modification. The privacy service uses encryption to ensure that no third party can access the data for a connection.</p>
<p>To use this system, an application must first use <code>rpc_gss_seccreate</code>() to establish a security context.</p> <h2>DATA STRUCTURES</h2>
<p>Data structures used by <code>RPCSEC_GSS</code> appear below.</p>
<dl> 
<dt><var>rpc_gss_service_t</var></dt> 
<dd>This type defines the types of security service required for <code>rpc_gss_seccreate</code>(). <pre>typedef enum {
	rpc_gss_svc_default	= 0,
	rpc_gss_svc_none	= 1,
	rpc_gss_svc_integrity	= 2,
	rpc_gss_svc_privacy	= 3
} rpc_gss_service_t;</pre> </dd> 
<dt><var>rpc_gss_options_ret_t</var></dt> 
<dd>This structure contains various optional values which are used while creating a security context. <pre>typedef struct {
	int		req_flags;	/* GSS request bits */
	int		time_req;	/* requested lifetime */
	gss_cred_id_t	my_cred;	/* GSS credential */
	gss_channel_bindings_t input_channel_bindings;
} rpc_gss_options_req_t;</pre> </dd> 
<dt><var>rpc_gss_options_ret_t</var></dt> 
<dd>Various details of the created security context are returned using this structure. <pre>typedef struct {
	int		major_status;
	int		minor_status;
	u_int		rpcsec_version;
	int		ret_flags;
	int		time_req;
	gss_ctx_id_t	gss_context;
	char		actual_mechanism[MAX_GSS_MECH];
} rpc_gss_options_ret_t;</pre> </dd> 
<dt><var>rpc_gss_principal_t</var></dt> 
<dd>This type is used to refer to an client principal which is represented in GSS-API exported name form (see <a href="/docs/linux/man/3-gss_export_name/">gss_export_name</a>(3) for more details). Names in this format may be stored in access control lists or compared with other names in exported name form. This structure is returned by <code>rpc_gss_get_principal_name</code>() and is also referenced by the <var>rpc_gss_rawcred_t</var> structure. <pre>typedef struct {
	int		len;
	char		name[1];
} *rpc_gss_principal_t;</pre> </dd> 
<dt><var>rpc_gss_rawcred_t</var></dt> 
<dd>This structure is used to access the raw credentials associated with a security context. <pre>typedef struct {
	u_int		version;	/* RPC version number */
	const char	*mechanism;	/* security mechanism */
	const char	*qop;		/* quality of protection */
	rpc_gss_principal_t client_principal; /* client name */
	const char	*svc_principal;	/* server name */
	rpc_gss_service_t service;	/* service type */
} rpc_gss_rawcred_t;</pre> </dd> 
<dt><var>rpc_gss_ucred_t</var></dt> 
<dd>Unix credentials which are derived form the raw credentials, accessed via <code>rpc_gss_getcred</code>(). <pre>typedef struct {
	uid_t		uid;		/* user ID */
	gid_t		gid;		/* group ID */
	short		gidlen;
	gid_t		*gidlist;	/* list of groups */
} rpc_gss_ucred_t;</pre> </dd> 
<dt><var>rpc_gss_lock_t</var></dt> 
<dd>Structure used to enforce a particular QOP and service. <pre>typedef struct {
	bool_t		locked;
	rpc_gss_rawcred_t *raw_cred;
} rpc_gss_lock_t;</pre> </dd> 
<dt><var>rpc_gss_callback_t</var></dt> 
<dd>Callback structure used by <code>rpc_gss_set_callback</code>(). <pre>typedef struct {
	u_int		program;	/* RPC program number */
	u_int		version;	/* RPC version number */
					/* user defined callback */
	bool_t		(*callback)(struct svc_req *req,
				    gss_cred_id_t deleg,
				    gss_ctx_id_t gss_context,
				    rpc_gss_lock_t *lock,
				    void **cookie);
} rpc_gss_callback_t;</pre> </dd> 
<dt><var>rpc_gss_error_t</var></dt> 
<dd>Structure used to return error information by <code>rpc_gss_get_error</code>(). <pre>typedef struct {
	int		rpc_gss_error;
	int		system_error;	/* same as errno */
} rpc_gss_error_t;

/*
 * Values for rpc_gss_error
 */
#define RPC_GSS_ER_SUCCESS	0	/* no error */
#define RPC_GSS_ER_SYSTEMERROR	1	/* system error */</pre> </dd>
</dl> <h2>INDEX</h2>
<dl> 
<dt>rpc_gss_seccreate(3)</dt> 
<dd>Create a new security context</dd> 
<dt>rpc_gss_set_defaults(3)</dt> 
<dd>Set service and quality of protection for a context</dd> 
<dt>rpc_gss_max_data_length(3)</dt> 
<dd>Calculate maximum client message sizes.</dd> 
<dt>rpc_gss_get_error(3)</dt> 
<dd>Get details of the last error</dd> 
<dt>rpc_gss_mech_to_oid(3)</dt> 
<dd>Convert a mechanism name to the corresponding GSS-API oid.</dd> 
<dt>rpc_gss_oid_to_mech(3)</dt> 
<dd>Convert a GSS-API oid to a mechanism name</dd> 
<dt>rpc_gss_qop_to_num(3)</dt> 
<dd>Convert a quality of protection name to the corresponding number</dd> 
<dt>rpc_gss_get_mechanisms(3)</dt> 
<dd>Get a list of security mechanisms.</dd> 
<dt>rpc_gss_get_mech_info(3)</dt> 
<dd>Return extra information about a security mechanism</dd> 
<dt>rpc_gss_get_versions(3)</dt> 
<dd>Return the maximum and minimum supported versions of the <code>RPCSEC_GSS</code> protocol</dd> 
<dt>rpc_gss_is_installed(3)</dt> 
<dd>Query for the presence of a particular security mechanism</dd> 
<dt>rpc_gss_set_svc_name(3)</dt> 
<dd>Set the name of a service principal which matches a given RPC program plus version pair</dd> 
<dt>rpc_gss_getcred(3)</dt> 
<dd>Get credential details for the security context of an RPC request</dd> 
<dt>rpc_gss_set_callback(3)</dt> 
<dd>Install a callback routine which is called on the server when new security contexts are created</dd> 
<dt>rpc_gss_get_principal_name(3)</dt> 
<dd>Create a client principal name from various strings</dd> 
<dt>rpc_gss_svc_max_data_length(3)</dt> 
<dd>Calculate maximum server message sizes.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>These functions are part of libtirpc.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rpc/">rpc</a>(3), <a href="/docs/linux/man/3-gssapi/">gssapi</a>(3)</p> <h2>AUTHORS</h2>
<p>This manual page was written by Doug Rabson ⟨dfr@FreeBSD.org⟩.</p>

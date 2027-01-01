---
title: "umad_release_ca(3)"
name: "umad_release_ca"
section: "3"
letter: "u"
url: "/docs/linux/man/3-umad_release_ca/"
description: "umad_get_ca, umad_release_ca – get and release InfiniBand device port attributes"
---

<p>umad_get_ca, umad_release_ca – get and release InfiniBand device port attributes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;infiniband/umad.h&gt;
int umad_get_ca(char *ca_name, umad_ca_t *ca);
int umad_release_ca(umad_ca_t *ca);</code></pre><h2>DESCRIPTION</h2>
<p><b>umad_get_ca()</b> gets the attributes of the InfiniBand device <i>ca_name.</i> It fills the <i>ca</i> structure with the device attributes specified by the <i>ca_name</i> or with the default device attributes if <i>ca_name</i> is NULL. <b>umad_release_ca()</b> should be called before the <i>ca</i> structure is deallocated. The argument <i>ca</i> is an <i>umad_ca_t</i> struct, as specified in &lt;infiniband/umad.h&gt;.</p>

<pre>typedef struct umad_ca {
char ca_name[UMAD_CA_NAME_LEN];                 /* Name of the device */
uint node_type;                                 /* Type of the device */
int numports;                                   /* Number of physical ports */
char fw_ver[20];                                /* FW version */
char ca_type[40];                               /* CA type (e.g. MT23108, etc.) */
char hw_ver[20];                                /* Hardware version */
uint64_t node_guid;                             /* Node GUID */
uint64_t system_guid;                           /* System image GUID */
umad_port_t *ports[UMAD_CA_MAX_PORTS];          /* Array of device port properties */
} umad_ca_t;</pre>
<p><b>umad_release_ca()</b> releases the resources that were allocated in the function <b>umad_get_ca().</b></p> <h2>RETURN VALUE</h2>
<p><b>umad_get_ca()</b> and <b>umad_release_ca()</b> return 0 on success, and a negative value on error.</p> <h2>AUTHORS</h2>
<dl> 
<dt>Hal Rosenstock &lt;halr@voltaire.com&gt;</dt> 
 
<dt>Dotan Barak &lt;dotanb@mellanox.co.il&gt;</dt> 

</dl>

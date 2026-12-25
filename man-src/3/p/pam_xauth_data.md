---
title: "pam_xauth_data(3)"
name: "pam_xauth_data"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pam_xauth_data/"
description: "pam_xauth_data – structure containing X authentication data"
---

<p>pam_xauth_data – structure containing X authentication data</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;security/pam_appl.h&gt;
struct pam_xauth_data {
    int namelen;
    char *name;
    int datalen;
    char *data;
};
    </code></pre><h2>DESCRIPTION</h2>
<p>The <b>pam_xauth_data</b> structure contains X authentication data used to make a connection to an X display. Using this mechanism, an application can communicate X authentication data to PAM service modules. This allows modules to make a connection to the user's X display in order to label the user's session on login, display visual feedback or for other purposes.</p>
<p>The <i>name</i> field contains the name of the authentication method, such as &quot;MIT-MAGIC-COOKIE-1&quot;. The <i>namelen</i> field contains the length of this string, not including the trailing NUL character.</p>
<p>The <i>data</i> field contains the authentication method-specific data corresponding to the specified name. The <i>datalen</i> field contains its length in bytes.</p>
<p>The X authentication data can be changed with the <i>PAM_XAUTH_DATA</i> item. It can be queried and set with <b><a href="/docs/linux/man/3-pam_get_item/">pam_get_item</a></b>(3) and <b>pam_set_item </b>(3) respectively. The value used to set it should be a pointer to a pam_xauth_data structure. An internal copy of both the structure itself and its fields is made by PAM when setting the item.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pam_start/">pam_start</a></b>(3), <b><a href="/docs/linux/man/3-pam_get_item/">pam_get_item</a></b>(3),</p> <h2>STANDARDS</h2>
<p>The <b>pam_xauth_data</b> structure and <i>PAM_XAUTH_DATA</i> item are Linux-PAM extensions.</p>

---
title: "pam_get_items(8)"
name: "pam_get_items"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pam_get_items/"
description: "pam_get_items – A PAM test module to retrieve module-specific PAM items"
---

<p>pam_get_items – A PAM test module to retrieve module-specific PAM items</p> <h2>SYNOPSIS</h2>
<pre><code>pam_get_items.so</code></pre><h2>DESCRIPTION</h2>
<p>PAM modules store data in PAM <i>items</i>. These items are only accessible from module context, not application context as they might include private data (PAM_AUTHTOK normally contains the password). But when testing PAM modules, it’s often nice to make sure a PAM module under test sets items for the next module the way it’s supposed to. The pam_get_items module makes this possible by exporting all PAM items as environment variables using pam_putenv. The environment variable name is the same as the constant name of the PAM item.</p> <h2>OPTIONS</h2>
<p>None</p> <h2>MODULE TYPES PROVIDED</h2>
<p>All module types (<b>account</b>, <b>auth</b>, <b>password</b> and <b>session</b>) are provided.</p> <h2>EXAMPLE</h2>
<p>Consider an example that tests that pam_unix puts the password it reads onto PAM stack. The test service file would contain:</p>
 <pre>auth required        pam_unix.so
auth required        pam_get_items.so</pre> <p>Then the test would run the PAM conversation and afterwards call:</p>
 <pre>pam_getenv(pamh, &quot;PAM_AUTHTOK&quot;);</pre> <p>To retrieve the password.</p>

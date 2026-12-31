---
title: "pam_set_items(8)"
name: "pam_set_items"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pam_set_items/"
description: "pam_set_items – A PAM test module to set module-specific PAM items"
---

<p>pam_set_items – A PAM test module to set module-specific PAM items</p> <h2>SYNOPSIS</h2>
<pre><code>pam_set_items.so</code></pre><h2>DESCRIPTION</h2>
<p>PAM modules store data in PAM <i>items</i>. These items are only accessible from module context, not application context as they might include private data (PAM_AUTHTOK normally contains the password). But when testing PAM modules, it’s often nice to make sure a PAM module under test can retrieve data from the stack. The pam_set_items module makes this possible by reading environment variables and setting them as PAM items.</p> <h2>OPTIONS</h2>
<p>None</p> <h2>MODULE TYPES PROVIDED</h2>
<p>All module types (<b>account</b>, <b>auth</b>, <b>password</b> and <b>session</b>) are provided.</p> <h2>EXAMPLE</h2>
<p>Consider an example that tests that pam_unix is able to read a provided password and doesn’t query on its own. The test service file would contain:</p>
 <pre>auth required        pam_set_items.so
auth required        pam_unix.so</pre> <p>Then the test would put the item to the test environment with:</p>
 <pre>setenv(&quot;PAM_AUTHTOK&quot;, &quot;secret&quot;);</pre> <p>Then run the PAM conversation.</p>

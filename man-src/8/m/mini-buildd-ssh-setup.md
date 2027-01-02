---
title: "mini-buildd-ssh-setup(8)"
name: "mini-buildd-ssh-setup"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mini-buildd-ssh-setup/"
description: "mini-buildd-ssh-setup – Idempotent setup script for SSH access"
---

<p>mini-buildd-ssh-setup – Idempotent setup script for SSH access</p> <h2>SYNOPSIS</h2>
<pre><code>mini-buildd-ssh-setup [[&lt;ENDPOINT&gt;]|[--purge]] (as user root)</code></pre><h2>DESCRIPTION</h2>
<p>Idempotent setup script for SSH access</p>
<p>Create and setup three UNIX users that are corresponding to mini-buildd users of the same name:</p>
<dl> 
<dt>* mini-buildd-uploader:</dt> 
<dd>Allow uploads via SSH</dd> 
<dt>* mini-buildd-staff:</dt> 
<dd>Allow API calls with 'staff' authorization via SSH</dd> 
<dt>* mini-buildd-admin:</dt> 
<dd>Allow API calls with 'admin' authorization via SSH</dd>
</dl>
<p>Needed extra work on mini-buildd:</p>
<dl> 
<dt>* BEFORE running this:</dt> 
<dd>Please create all the three mini-buildd users</dd> 
<dt>* AFTER running this:</dt> 
<dd>Please check/configure/activate the Upload Profile for user mini-buildd-uploader</dd>
</dl>
<p>When this is up:</p>
<dl> 
<dt>* Grant someone access:</dt> 
<dd>See the example line in created 'authorized_keys' files of the resp. users.</dd> 
<dt>* Run API calls:</dt> 
<dd>'ssh mini-buildd-staff|admin@&lt;yourhost&gt; mini-buildd-api &lt;mini_buildd_api_args&gt;'</dd>
<dd>Note that you will need the _complete_ arguments, including the correct user endpoint (like 'http://mini-buildd-staff@&lt;yourhost&gt;:8066')</dd></dl>
<dl> 
<dt>* Upload:</dt> 
<dd>An extra '.dput.cf' will be generated in '/var/lib/mini-buildd/etc/dput.cf' (for dput_conf API call)</dd>
<dd>Authorized users can now also upload with this new target.</dd></dl>
<p>Caveats:</p>
<p>Someone with access to 'mini-buildd-uploader' could potentially copy from or write to arbitrary locations (within the mini-buildd-uploader user's permissions).</p>

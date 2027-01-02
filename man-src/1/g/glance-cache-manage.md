---
title: "glance-cache-manage(1)"
name: "glance-cache-manage"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glance-cache-manage/"
description: "glance-cache-manage – Glance Cache Manager"
---

<p>glance-cache-manage – Glance Cache Manager</p> <h2>CACHE MANAGEMENT UTILITY</h2> <dl> 
<dt><b>Author</b></dt> 
<dd>OpenStack Glance Project Team</dd> 
<dt><b>Contact</b></dt> 
<dd>&lt;glance@lists.launchpad.net&gt;</dd> 
<dt><b>Date</b></dt> 
<dd>2025-04-02</dd> 
<dt><b>Copyright</b></dt> 
<dd>OpenStack Foundation</dd> 
<dt><b>Version</b></dt> 
<dd>30.0.0</dd> 
<dt><b>Manual section</b></dt> 
<dd>1</dd> 
<dt><b>Manual group</b></dt> 
<dd>cloud computing</dd>
</dl><h3>SYNOPSIS</h3> 
<pre>glance-cache-manage &lt;command&gt; [options] [args]
</pre>
<h3>COMMANDS</h3> <dl> 
<dt><b><b>help &lt;command&gt;</b></b></dt> 
<dd>Output help for one of the commands below</dd> 
<dt><b><b>list-cached</b></b></dt> 
<dd>List all images currently cached</dd> 
<dt><b><b>list-queued</b></b></dt> 
<dd>List all images currently queued for caching</dd> 
<dt><b><b>queue-image</b></b></dt> 
<dd>Queue an image for caching</dd> 
<dt><b><b>delete-cached-image</b></b></dt> 
<dd>Purges an image from the cache</dd> 
<dt><b><b>delete-all-cached-images</b></b></dt> 
<dd>Removes all images from the cache</dd> 
<dt><b><b>delete-queued-image</b></b></dt> 
<dd>Deletes an image from the cache queue</dd> 
<dt><b><b>delete-all-queued-images</b></b></dt> 
<dd>Deletes all images from the cache queue</dd>
</dl><h3>OPTIONS</h3> <dl> 
<dt><b><b>--version</b></b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b><b>-h, --help</b></b></dt> 
<dd>show this help message and exit</dd> 
<dt><b><b>-v, --verbose</b></b></dt> 
<dd>Print more verbose output</dd> 
<dt><b><b>-d, --debug</b></b></dt> 
<dd>Print more verbose output</dd> 
<dt><b><b>-H ADDRESS, --host=ADDRESS</b></b></dt> 
<dd>Address of Glance API host. Default: 0.0.0.0</dd> 
<dt><b><b>-p PORT, --port=PORT</b></b></dt> 
<dd>Port the Glance API host listens on. Default: 9292</dd> 
<dt><b><b>-k, --insecure</b></b></dt> 
<dd>Explicitly allow glance to perform &quot;insecure&quot; SSL (https) requests. The server's certificate will not be verified against any certificate authorities. This option should be used with caution.</dd> 
<dt><b><b>-A TOKEN, --auth_token=TOKEN</b></b></dt> 
<dd>Authentication token to use to identify the client to the glance server</dd> 
<dt><b><b>-f, --force</b></b></dt> 
<dd>Prevent select actions from requesting user confirmation</dd> 
<dt><b><b>-S STRATEGY, --os-auth-strategy=STRATEGY</b></b></dt> 
<dd>Authentication strategy (keystone or noauth)</dd>
</dl><dl> 
<dt><b><b>-os-auth-token=OS_AUTH_TOKEN</b></b></dt> 
<dd>Defaults to env[OS_AUTH_TOKEN]</dd> 
<dt><b><b>--os-username=OS_USERNAME</b></b></dt> 
<dd>Defaults to env[OS_USERNAME]</dd> 
<dt><b><b>--os-password=OS_PASSWORD</b></b></dt> 
<dd>Defaults to env[OS_PASSWORD]</dd> 
<dt><b><b>--os-region-name=OS_REGION_NAME</b></b></dt> 
<dd>Defaults to env[OS_REGION_NAME]</dd> 
<dt><b><b>--os-tenant-id=OS_TENANT_ID</b></b></dt> 
<dd>Defaults to env[OS_TENANT_ID]</dd> 
<dt><b><b>--os-tenant-name=OS_TENANT_NAME</b></b></dt> 
<dd>Defaults to env[OS_TENANT_NAME]</dd> 
<dt><b><b>--os-auth-url=OS_AUTH_URL</b></b></dt> 
<dd>Defaults to env[OS_AUTH_URL]</dd> 
<dt><b><b>-os-user-domain-id=OS_USER_DOMAIN_ID</b></b></dt> 
<dd>Defaults to env[OS_USER_DOMAIN_ID]</dd> 
<dt><b><b>--os-project-domain-id=OS_PROJECT_DOMAIN_ID</b></b></dt> 
<dd>Defaults to env[OS_PROJECT_DOMAIN_ID]</dd> 
<dt><b><b>--os-domain-id=OS_AUTH_URL</b></b></dt> 
<dd>Defaults to env[OS_DOMAIN_ID]</dd>
</dl><h3>SEE ALSO</h3> <dl> 
<dt>•</dt> 
<dd>OpenStack Glance &lt;http://glance.openstack.org&gt;</dd>
</dl><h3>BUGS</h3> <dl> 
<dt>•</dt> 
<dd>Glance bugs are tracked in Launchpad so you can view current bugs at OpenStack Glance &lt;http://bugs.launchpad.net/glance&gt;</dd>
</dl><h2>Author</h2>
<p>OpenStack</p> <h2>Copyright</h2>
<p>2010-present, OpenStack Foundation.</p>

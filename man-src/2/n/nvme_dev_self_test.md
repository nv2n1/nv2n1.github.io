---
title: "nvme_dev_self_test(2)"
name: "nvme_dev_self_test"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_dev_self_test/"
description: "nvme_dev_self_test – Start or abort a self test"
---

<p>nvme_dev_self_test – Start or abort a self test</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_dev_self_test (struct nvme_dev_self_test_args *args );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>args</dt> 
<dd><i>struct nvme_dev_self_test</i> argument structure</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The Device Self-test command starts a device self-test operation or abort a device self-test operation. A device self-test operation is a diagnostic testing sequence that tests the integrity and functionality of the controller and may include testing of the media associated with namespaces. The controller may return a response to this command immediately while running the self-test in the background.</p>
<p>Set the 'nsid' field to 0 to not include namespaces in the test. Set to 0xffffffff to test all namespaces. All other values tests a specific namespace, if present.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

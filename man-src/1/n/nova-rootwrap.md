---
title: "nova-rootwrap(1)"
name: "nova-rootwrap"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nova-rootwrap/"
description: "nova-rootwrap – Root wrapper daemon for the OpenStack Compute service."
---

<p>nova-rootwrap – Root wrapper daemon for the OpenStack Compute service.</p> <h2>SYNOPSIS</h2>
<pre><code>nova-rootwrap CONFIG_FILE COMMAND</code></pre><h2>DESCRIPTION</h2>
<p><b>nova-rootwrap</b> is an application that filters which commands nova is allowed to run as another user.</p>
<p>To use this, you should set the following in <b>nova.conf</b>:</p> 
<pre>rootwrap_config=/etc/nova/rootwrap.conf
</pre>
<p>You also need to let the nova user run <b>nova-rootwrap</b> as root in <b>sudoers</b>:</p> 
<pre>nova ALL = (root) NOPASSWD: /usr/bin/nova-rootwrap /etc/nova/rootwrap.conf *
</pre>
<p>To make allowed commands node-specific, your packaging should only install <b>{compute,network}.filters</b> respectively on compute and network nodes, i.e. API nodes should not have any of those files installed.</p>
<p><b>Note:</b></p> <p><b>nova-rootwrap</b> is being slowly deprecated and replaced by <b>oslo.privsep</b>, and will eventually be removed.</p><h2>FILES</h2> <ul> <li><b>/etc/nova/nova.conf</b></li> <li><b>/etc/nova/rootwrap.conf</b></li> <li><b>/etc/nova/rootwrap.d/</b></li>
</ul><h2>SEE ALSO</h2>
<p>nova-compute(1)</p> <h2>BUGS</h2> <dl> 
<dt>•</dt> 
<dd>Nova bugs are managed at Launchpad &lt;https://bugs.launchpad.net/nova&gt;</dd>
</dl><h2>Author</h2>
<p>openstack@lists.openstack.org</p> <h2>Copyright</h2>
<p>2010-present, OpenStack Foundation</p>

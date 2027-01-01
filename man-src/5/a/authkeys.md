---
title: "authkeys(5)"
name: "authkeys"
section: "5"
letter: "a"
url: "/docs/linux/man/5-authkeys/"
description: "authkeys – Authentication file for the Heartbeat cluster messaging layer"
---

<p>authkeys – Authentication file for the Heartbeat cluster messaging layer</p> <h2>DESCRIPTION</h2>
<p>/etc/ha.d/authkeys is read by <b><a href="/docs/linux/man/8-heartbeat/">heartbeat</a></b>(8). It enables Heartbeat to securely authenticate cluster nodes.</p>
<p>This file must not be readable or writable by any users other than root.</p> <h2>FILE FORMAT</h2>
<p>Two lines are required in the authkeys file:</p>

<p>1.A line which says which key to use in signing <i>outgoing</i> packets</p>

<p>2.One or more lines defining how <i>incoming</i> packets might be being signed.</p>
<p>The file must follow the following format:</p>
 <pre><b>auth</b> <i>num</i>
<i>num</i> <i>method</i> <i>secret</i>
<i>num</i> <i>method</i> <i>secret</i>
<i>num</i> <i>method</i> <i>secret</i>
...</pre> <p><i>num</i> is a numerical identifier, between 1 and 15 inclusive. It must be unique within the file.</p>
<p><i>method</i> is one of the available authentication signature methods (see below for supported methods).</p>
<p><i>secret</i> is an alphanumerical shared secret used to identify cluster nodes to each other.</p>
<p><b>auth</b> <i>num</i> selects the currently active authentication method and secret.</p> <h2>SUPPORTED SIGNATURE METHODS</h2>
<p>The following signature methods are supported in authkeys (listed here in alphabetical order):</p>
<p><b>md5</b></p>
<p>MD5 hash method. This method requires a shared secret.</p>
<p><b>sha1</b></p>
<p>SHA-1 hash method. This method requires a shared secret.</p>
<p><b>crc</b></p>
<p>Cyclic Redundancy Check hash method. This method does not require a shared secret and is insecure; it's use is strongly discouraged.</p>
<p>An absolutely up-to-date list of authentication methods supported may be retrieved by running <b>ls </b><b>/usr/lib/heartbeat/plugins/HBauth/*.so</b>.</p> <h2>AUTHORS</h2>
<p><b>Alan Robertson</b> &lt;alanr@unix.sh&gt;</p>
<p>heartbeat, original Wiki page</p>
<p><b>Lars Ellenberg</b> &lt;lars.ellenberg@linbit.com&gt;</p>
<p>Heartbeat Maintainer; code fixes; documentation updates</p>
<p><b>Florian Haas</b> &lt;florian.haas@linbit.com&gt;</p>
<p>man page</p>

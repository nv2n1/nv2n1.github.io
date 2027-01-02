---
title: "tangd-rotate-keys(1)"
name: "tangd-rotate-keys"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tangd-rotate-keys/"
description: "tangd-rotate-keys – Perform rotation of tang keys"
---

<p>tangd-rotate-keys – Perform rotation of tang keys</p> <h2>SYNOPSIS</h2>
<pre><code>tangd-rotate-keys [-h] [-v] -d &lt;KEYDIR&gt;</code></pre><h2>DESCRIPTION</h2>
<p>in order to preserve the security of the system over the long run, you need to periodically rotate your keys. The precise interval at which you should rotate depends upon your application, key sizes and institutional policy. For some common recommendations, see: <i></i> &lt;https://www.keylength.com&gt;.</p>
<p><b>tangd-rotate-keys</b> generates new keys in the key database directory given by the <b>-d</b> option. This is typically <b>/var/db/tang</b>. It also rename the old keys to have a leading . in order to hide them from advertisement.</p>
<p>Tang will immediately pick up all changes. No restart is required.</p>
<p>At this point, new client bindings will pick up the new keys and old clients can continue to utilize the old keys. Once you are sure that all the old clients have been migrated to use the new keys, you can remove the old keys. Be aware that removing the old keys while clients are still using them can result in data loss. You have been warned.</p> <h2>OPTIONS</h2>
<p>•<b>-d</b> &lt;KEYDIR&gt;: The directory with the keys, e.g. /var/db/tang</p>

<p>•<b>-h</b>: Display the usage information</p>

<p>•<b>-v</b>: Verbose. Display additional info on keys created/rotated</p> <h2>AUTHOR</h2>
<p>Sergio Correia <i></i> &lt;scorreia@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><i></i><b>tang</b><i>(8)</i><b> &lt;tang.8.adoc&gt;</b></p>

---
title: "gitformat-bundle(5)"
name: "gitformat-bundle"
section: "5"
letter: "g"
url: "/docs/linux/man/5-gitformat-bundle/"
description: "gitformat-bundle – The bundle file format"
---

<p>gitformat-bundle – The bundle file format</p> <h2>SYNOPSIS</h2>
<pre><code>*.bundle
*.bdl</code></pre><h2>DESCRIPTION</h2>
<p>The Git bundle format is a format that represents both refs and Git objects. A bundle is a header in a format similar to <b><a href="/docs/linux/man/1-git-show-ref/">git-show-ref</a></b>(1) followed by a pack in *.pack format.</p>
<p>The format is created and read by the <b><a href="/docs/linux/man/1-git-bundle/">git-bundle</a></b>(1) command, and supported by e.g. <b><a href="/docs/linux/man/1-git-fetch/">git-fetch</a></b>(1) and <b><a href="/docs/linux/man/1-git-clone/">git-clone</a></b>(1).</p> <h2>FORMAT</h2>
<p>We will use ABNF notation to define the Git bundle format. See <b>gitprotocol-common</b>(5) for the details.</p>
<p>A v2 bundle looks like this:</p>
 <pre>bundle    = signature *prerequisite *reference LF pack
signature = &quot;# v2 git bundle&quot; LF
prerequisite = &quot;-&quot; obj-id SP comment LF
comment      = *CHAR
reference    = obj-id SP refname LF
pack         = ... ; packfile</pre> 
<p>A v3 bundle looks like this:</p>
 <pre>bundle    = signature *capability *prerequisite *reference LF pack
signature = &quot;# v3 git bundle&quot; LF
capability   = &quot;@&quot; key [&quot;=&quot; value] LF
prerequisite = &quot;-&quot; obj-id SP comment LF
comment      = *CHAR
reference    = obj-id SP refname LF
key          = 1*(ALPHA / DIGIT / &quot;-&quot;)
value        = *(%01-09 / %0b-FF)
pack         = ... ; packfile</pre>  <h2>SEMANTICS</h2>
<p>A Git bundle consists of several parts.</p>

<p>•&quot;Capabilities&quot;, which are only in the v3 format, indicate functionality that the bundle requires to be read properly.</p>

<p>•&quot;Prerequisites&quot; list the objects that are NOT included in the bundle and the reader of the bundle MUST already have, in order to use the data in the bundle. The objects stored in the bundle may refer to prerequisite objects and anything reachable from them (e.g. a tree object in the bundle can reference a blob that is reachable from a prerequisite) and/or expressed as a delta against prerequisite objects.</p>

<p>•&quot;References&quot; record the tips of the history graph, iow, what the reader of the bundle CAN &quot;git fetch&quot; from it.</p>

<p>•&quot;Pack&quot; is the pack data stream &quot;git fetch&quot; would send, if you fetch from a repository that has the references recorded in the &quot;References&quot; above into a repository that has references pointing at the objects listed in &quot;Prerequisites&quot; above.</p>
<p>In the bundle format, there can be a comment following a prerequisite obj-id. This is a comment and it has no specific meaning. The writer of the bundle MAY put any string here. The reader of the bundle MUST ignore the comment.</p> <h3>Note on shallow clones and Git bundles</h3>
<p>Note that the prerequisites do not represent a shallow-clone boundary. The semantics of the prerequisites and the shallow-clone boundaries are different, and the Git bundle v2 format cannot represent a shallow clone repository.</p> <h2>CAPABILITIES</h2>
<p>Because there is no opportunity for negotiation, unknown capabilities cause <i>git bundle</i> to abort.</p>

<p>•<b>object-format</b> specifies the hash algorithm in use, and can take the same values as the <b>extensions.objectFormat</b> configuration value.</p>

<p>•<b>filter</b> specifies an object filter as in the <b>--filter</b> option in <b><a href="/docs/linux/man/1-git-rev-list/">git-rev-list</a></b>(1). The resulting pack-file must be marked as a <b>.promisor</b> pack-file after it is unbundled.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>

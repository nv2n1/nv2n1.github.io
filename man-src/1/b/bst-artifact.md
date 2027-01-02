---
title: "bst-artifact(1)"
name: "bst-artifact"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bst-artifact/"
description: "bst-artifact – Manipulate cached artifacts."
---

<p>bst-artifact – Manipulate cached artifacts.</p> <h2>SYNOPSIS</h2>
<pre><code>bst artifact [OPTIONS] COMMAND [ARGS]...</code></pre><h2>DESCRIPTION</h2>
<p>Manipulate cached artifacts</p>
<p> <br/> Some subcommands take artifact references as arguments. Artifacts <br/> can be specified in two ways:</p>
<p> <br/> ? <br/> - artifact refs: triples of the form &lt;project name&gt;/&lt;element name&gt;/&lt;cache key&gt; <br/> - element names</p>
<p> <br/> When elements are given, the artifact is looked up by observing the element <br/> and it's current cache key.</p>
<p> <br/> The commands also support shell-style wildcard expansion: `?` matches a <br/> single character, `*` matches zero or more characters but does not match the `/` <br/> path separator, and `**` matches zero or more characters including `/` path separators.</p>
<p> <br/> If the wildcard expression ends with `.bst`, then it will be used to search <br/> element names found in the project, otherwise, it will be used to search artifacts <br/> that are present in the local artifact cache.</p>
<p> <br/> Some example arguments are:</p>
<p> <br/> ? <br/> - `myproject/hello/8276376b077eda104c812e6ec2f488c7c9eea211ce572c83d734c10bf241209f` <br/> - `myproject/he*/827637*` <br/> - `core/*.bst` (all elements in the core directory) <br/> - `**.bst` (all elements) <br/> - `myproject/**` (all artifacts from myproject) <br/> - `myproject/myelement/*` (all cached artifacts for a specific element)</p>
 <h2>COMMANDS</h2>
<p><b>show</b> <br/> Show the cached state of artifacts <br/> See <b>bst artifact-show(1)</b> for full documentation on the <b>show</b> command.</p>
<p><b>checkout</b> <br/> Checkout contents of an artifact <br/> See <b>bst artifact-checkout(1)</b> for full documentation on the <b>checkout</b> command.</p>
<p><b>pull</b> <br/> Pull a built artifact <br/> See <b>bst artifact-pull(1)</b> for full documentation on the <b>pull</b> command.</p>
<p><b>push</b> <br/> Push a built artifact <br/> See <b>bst artifact-push(1)</b> for full documentation on the <b>push</b> command.</p>
<p><b>log</b> <br/> Show logs of artifacts <br/> See <b>bst artifact-log(1)</b> for full documentation on the <b>log</b> command.</p>
<p><b>list-contents</b> <br/> List the contents of an artifact <br/> See <b>bst artifact-list-contents(1)</b> for full documentation on the <b>list-contents</b> command.</p>
<p><b>delete</b> <br/> Remove artifacts from the local cache <br/> See <b>bst artifact-delete(1)</b> for full documentation on the <b>delete</b> command.</p>

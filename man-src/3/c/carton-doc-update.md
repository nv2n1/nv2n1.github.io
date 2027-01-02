---
title: "Carton::Doc::Update(3)"
name: "carton-doc-update"
section: "3"
letter: "c"
url: "/docs/linux/man/3-carton-doc-update/"
description: "Carton::Doc::Update – Update the dependencies"
---

<p>Carton::Doc::Update – Update the dependencies</p> <h2>SYNOPSIS</h2>
<pre><code>  carton update [module]</code></pre><h2>DESCRIPTION</h2>
<p>Update the dependencies version for your application.</p>
<p>Carton is designed to update your dependency in a conservative way, meaning that it doesn't update modules that aren't explicitly required to.</p>
<p>&quot;carton update&quot; is a command to explicitly update one or all of modules in your cpanfile to the latest available that satisfies the requirements in cpanfile.</p> <h2>EXAMPLE</h2>
<p>Suppose you have a cpanfile with:</p>

<pre>    requires 'DBI', '1.600';
    requires 'Plack', '== 1.0011';
</pre>
<p>and then run &quot;carton install&quot; to get DBI 1.610 (the latest at that time) and Plack 1.0011 (as specified in the requirement).</p>
<p>A few weeks later, DBI and Plack have been updated a couple of times. Running &quot;carton install&quot; <i>won't</i> update the versions, because the installed versions satisfy the requirements in &quot;cpanfile&quot;.</p>
<p>Running &quot;carton update&quot; will update DBI to the latest version, say 1.611, because the version still satisfies the requirement. However, it won't update Plack's version, since whatever latest version on CPAN will not satisfy the Plack's requirement &quot;== 1.0011&quot; because it wants an exact version.</p>

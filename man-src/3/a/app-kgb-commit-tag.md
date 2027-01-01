---
title: "App::KGB::Commit::Tag(3)"
name: "app-kgb-commit-tag"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-kgb-commit-tag/"
description: "App::KGB::Commit::Tag – a helper class for describing tags"
---

<p>App::KGB::Commit::Tag – a helper class for describing tags</p> <h2>SYNOPSIS</h2>
<pre><code>    my $c = App::KGB::Commit::Tag-&gt;new(
        {   id       =&gt; 4536,
            changes  =&gt; ["(M)/there"],
            log      =&gt; "fixed /there",
            author   =&gt; "My Self &lt;mself@here.at&gt;",
            branch   =&gt; "trunk",
            module   =&gt; "test",
            tag_name =&gt; 'release-1.0',
        }
    );</code></pre><h2>DESCRIPTION</h2>
<p><b>App::KGB::Commit::Tag</b> is a special sub-class of &lt;App:KGB::Commit&gt;, used to describe simple (not annotated tags). It only add a new field, <b>tag_name</b>.</p> <h2>FIELDS</h2>
<dl> 
<dt><b>tag_name</b></dt> 
<dd>The name of the tag, e.g. &quot;release-1.0&quot;.</dd>
</dl>

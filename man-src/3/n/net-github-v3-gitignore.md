---
title: "Net::GitHub::V3::Gitignore(3)"
name: "net-github-v3-gitignore"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-github-v3-gitignore/"
description: "Net::GitHub::V3::Gitignore – GitHub Gitignore API"
---

<p>Net::GitHub::V3::Gitignore – GitHub Gitignore API</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::GitHub::V3;
    my $gh = Net::GitHub::V3-&gt;new; # read L&lt;Net::GitHub::V3&gt; to set right authentication info
    my $gitignore = $gh-&gt;gitignore;</code></pre><h2>DESCRIPTION</h2> <h3>METHODS</h3>
<p><i>Gitignore</i></p>
<p>&lt;http://developer.github.com/v3/gitignore/&gt;</p>
<dl> 
<dt>templates</dt> 
<dd> <pre>    my @templates = $gitignore-&gt;templates();
    </pre> </dd> 
<dt>template</dt> 
<dd> <pre>    my $template = $gitignore-&gt;template('Perl');
    </pre> </dd>
</dl> <h2>AUTHOR &amp; COPYRIGHT &amp; LICENSE</h2>
<p>Refer Net::GitHub</p>

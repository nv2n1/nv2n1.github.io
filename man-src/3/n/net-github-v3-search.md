---
title: "Net::GitHub::V3::Search(3)"
name: "net-github-v3-search"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-github-v3-search/"
description: "Net::GitHub::V3::Search – GitHub Search API"
---

<p>Net::GitHub::V3::Search – GitHub Search API</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::GitHub::V3;
    my $gh = Net::GitHub::V3-&gt;new; # read L&lt;Net::GitHub::V3&gt; to set right authentication info
    my $search = $gh-&gt;search;</code></pre><h2>DESCRIPTION</h2> <h3>METHODS</h3>
<p><i>Search</i></p>
<p>&lt;http://developer.github.com/v3/search/&gt;</p>
<dl> 
<dt>issues</dt> 
<dd> <pre>    my %data = $search-&gt;issues({
        q =&gt; 'state:open repo:fayland/perl-net-github',
        sort  =&gt; 'created',
        order =&gt; 'asc',
    });
    print Dumper(\$data{items});
    </pre> </dd> 
<dt>repositories</dt> 
<dd> <pre>    my %data = $search-&gt;repositories({
        q =&gt; 'perl',
        sort  =&gt; 'stars',
        order =&gt; 'desc',
    });
    print Dumper(\$data{items});
    </pre> </dd> 
<dt>code</dt> 
<dd> <pre>    my %data = $search-&gt;code({
        q =&gt; 'addClass in:file language:js repo:jquery/jquery'
    });
    print Dumper(\$data{items});
    </pre> </dd> 
<dt>users</dt> 
<dd> <pre>    my %data = $search-&gt;users({
        q =&gt; 'perl',
        sort  =&gt; 'followers',
        order =&gt; 'desc',
    });
    print Dumper(\$data{users});
    </pre> </dd>
</dl> <h2>AUTHOR &amp; COPYRIGHT &amp; LICENSE</h2>
<p>Refer Net::GitHub</p>

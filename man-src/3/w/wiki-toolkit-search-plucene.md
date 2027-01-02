---
title: "Wiki::Toolkit::Search::Plucene(3)"
name: "wiki-toolkit-search-plucene"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wiki-toolkit-search-plucene/"
description: "Wiki::Toolkit::Search::Plucene – Use Plucene to search your Wiki::Toolkit wiki."
---

<p>Wiki::Toolkit::Search::Plucene – Use Plucene to search your Wiki::Toolkit wiki.</p> <h2>SYNOPSIS</h2>
<pre><code>  my $search = Wiki::Toolkit::Search::Plucene-&gt;new( path =&gt; "/var/plucene/wiki" );
  my %wombat_nodes = $search-&gt;search_nodes("wombat");</code></pre><p>Provides search-related methods for Wiki::Toolkit.</p><h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre>  my $search = Wiki::Toolkit::Search::Plucene-&gt;new(
                   path =&gt; &quot;/var/plucene/wiki&quot;,
                   content_munger =&gt; sub {
                       my $content = shift;
                       $content =~ s/secretword//gs;
                       return $content;
                   },
                   node_filter =&gt; sub {
                       my %args = @_;
                       return $args{content} =~ /REDIRECT/ ? 0 : 1;
                   },
  );
    </pre> <p>The &quot;path&quot; parameter is mandatory. &quot;path&quot; must be a directory for storing the indexed data. It should exist and be writeable.</p> <p>The &quot;content_munger&quot; parameter is optional. It should be a reference to a subroutine which takes the node content as a string and returns another string which will be indexed in place of the original content.</p> <p>The &quot;node_filter&quot; parameter is also optional. It should be a reference to a subroutine which takes the named arguments &quot;node&quot; and &quot;content&quot;, and returns either true (yes, index this node) or false (no, don't index this node).</p> <p>Content munging takes place BEFORE node filtering.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Wiki::Toolkit, Wiki::Toolkit::Search::Base.</p>

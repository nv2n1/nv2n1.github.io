---
title: "Catmandu::Atom(3)"
name: "catmandu-atom"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-atom/"
description: "Catmandu::Atom – modules for working with Atom feeds"
---

<p>Catmandu::Atom – modules for working with Atom feeds</p> <h2>SYNOPSIS</h2>
<pre><code>        # From the command line
        catmandu convert Atom --url http://my.host.org/feed.atom to JSON
        # From Perl
        use Catmandu;
        my $importer = Catmandu-&gt;importer('Atom', url =&gt; 'http://my.host.org/feed.atom');
        $importer-&gt;each(sub {
                my $entry = shift;
                printf "%s\n" , $entry-&gt;{title};
        });</code></pre><h2>MODULES</h2>
<ul> <li>Catmandu::Exporter::Atom</li> <li>Catmandu::Importer::Atom</li>
</ul> <h2>AUTHOR</h2>
<p>Nicolas Steenlant, &quot;&lt;nicolas.steenlant at ugent.be&gt;&quot;</p> <h2>CONTRIBUTOR</h2>
<p>Vitali Peil, &quot;&lt;vitali.peil at uni-bielefeld.de&gt;&quot; Nicolas Franck, &quot;&lt;nicolas.franck at ugent.be&gt;&quot;</p> <h2>MAINTAINER</h2>
<p>Patrick Hochstenbach, &quot;&lt;patrick.hochstenbach at ugent.be&gt;&quot;</p>

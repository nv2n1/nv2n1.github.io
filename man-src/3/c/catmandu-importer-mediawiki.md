---
title: "Catmandu::Importer::MediaWiki(3)"
name: "catmandu-importer-mediawiki"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-mediawiki/"
description: "Catmandu::Importer::MediaWiki – Catmandu importer that imports pages from mediawiki"
---

<p>Catmandu::Importer::MediaWiki – Catmandu importer that imports pages from mediawiki</p> <h2>DESCRIPTION</h2>
<p>This importer uses the query api from mediawiki to get a list of pages that match certain requirements.</p>
<p>It retrieves a list of pages and their content by using the generators from mediawiki:</p>
<p>&lt;http://www.mediawiki.org/wiki/API:Query#Generators&gt;</p>
<p>The default generator is 'allpages'.</p>
<p>The list could also be retrieved with the module 'list':</p>
<p>&lt;http://www.mediawiki.org/wiki/API:Lists&gt;</p>
<p>But this module 'list' is very limited. It retrieves a list of pages with a limited set of attributes (pageid, ns and title).</p>
<p>The module 'properties' on the other hand lets you add properties:</p>
<p>&lt;http://www.mediawiki.org/wiki/API:Properties&gt;</p>
<p>But the selecting parameters (titles, pageids and revids) are too specific to execute a query in one call. One should execute a list query, and then use the pageids to feed them to the submodule 'properties'.</p>
<p>To execute a query, and add properties to the pages in one call can be accomplished by use of generators.</p>
<p>&lt;http://www.mediawiki.org/wiki/API:Query#Generators&gt;</p>
<p>These parameters are set automatically, and cannot be overwritten:</p>
<p>action = &quot;query&quot; indexpageids = 1 generator = &lt;generate&gt; format = &quot;json&quot;</p>
<p>Additional parameters can be set in the constructor argument 'args'. Arguments for a generator origin from the list module with the same name, but must be prepended with 'g'.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>generate</dt> 
<dd>type: string <p>explanation: type of generator to use. For a complete list, see &lt;http://www.mediawiki.org/wiki/API:Lists&gt;. <br/> because Catmandu::Iterable already defines 'generator', this parameter has been renamed <br/> to 'generate'.</p> <p>default: 'allpages'.</p> </dd> 
<dt>args</dt> 
<dd>type: hash <p>explanation: extra arguments. These arguments are merged with the defaults.</p> <p>default:</p>  <pre>    {
        prop =&gt; &quot;revisions&quot;,
        rvprop =&gt; &quot;ids|flags|timestamp|user|comment|size|content&quot;,
        gaplimit =&gt; 100,
        gapfilterredir =&gt; &quot;nonredirects&quot;
    }
    </pre> <p>which means:</p>  <pre>    prop             add revisions to the list of page attributes
    rvprop           specific properties for the list of revisions
    gaplimit         limit for generator 'allpages' (every 'generator' has its own limit).
    gapfilterredir   filter out redirect pages
    </pre> </dd> 
<dt>lgname</dt> 
<dd>type: string <p>explanation: login name. Only used when both lgname and lgpassword are set.</p> <p>&lt;https://www.mediawiki.org/wiki/API:Login&gt;</p> </dd> 
<dt>lgpassword</dt> 
<dd>type: string <p>explanation: login password. Only used when both lgname and lgpassword are set.</p> </dd>
</dl> <h2>SYNOPSIS</h2>
<pre><code>    use Catmandu::Sane;
    use Catmandu::Importer::MediaWiki;
    binmode STDOUT,":utf8";
    my $importer = Catmandu::Importer::MediaWiki-&gt;new(
        url =&gt; "http://en.wikipedia.org/w/api.php",
        generate =&gt; "allpages",
        args =&gt; {
            prop =&gt; "revisions",
            rvprop =&gt; "ids|flags|timestamp|user|comment|size|content",
            gaplimit =&gt; 100,
            gapprefix =&gt; "plato",
            gapfilterredir =&gt; "nonredirects"
        }
    );
    $importer-&gt;each(sub{
        my $r = shift;
        my $content = $r-&gt;{revisions}-&gt;[0]-&gt;{"*"};
        say $r-&gt;{title};
    });</code></pre><h2>AUTHORS</h2>
<p>Nicolas Franck &quot;&lt;nicolas.franck at ugent.be&gt;&quot;</p> <h2>SEE ALSO</h2>
<p>Catmandu, MediaWiki::API</p>

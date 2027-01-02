---
title: "Template::Declare::TagSet::RDF::EM(3)"
name: "template-declare-tagset-rdf-em"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-declare-tagset-rdf-em/"
description: "Template::Declare::TagSet::RDF::EM – Template::Declare TAG set for Mozilla's em-rdf"
---

<p>Template::Declare::TagSet::RDF::EM – Template::Declare TAG set for Mozilla's em-rdf</p> <h2>SYNOPSIS</h2>
<pre><code>    # normal use on the user side:
    use base 'Template::Declare';
    use Template::Declare::Tags 'RDF::EM' =&gt; { namespace =&gt; 'em' }, 'RDF';
    template foo =&gt; sub {
        RDF {
            attr {
                'xmlns' =&gt; "http://www.w3.org/1999/02/22-rdf-syntax-ns#",
                'xmlns:em' =&gt; 'http://www.mozilla.org/2004/em-rdf#'
            }
            Description {
                attr { about =&gt; 'urn:mozilla:install-manifest' }
                em::id { 'foo@bar.com' }
                em::version { '1.2.0' }
                em::type { '2' }
                em::creator { 'Agent Zhang' }
            }
        }
    };</code></pre><h2>DESCRIPTION</h2>
<p>Template::Declare::TagSet::RDF::EM defines a full set of Mozilla EM-RDF tags for use in Template::Declare templates. You generally won't use this module directly, but will load it via:</p>

<pre>    use Template::Declare::Tags 'RDF::EM';
</pre> <h2>METHODS</h2> <h3>new( PARAMS )</h3>
<pre>    my $html_tag_set = Template::Declare::TagSet-&gt;new({
        package   =&gt; 'EmRDF',
        namespace =&gt; 'em-rdf',
    });
</pre>
<p>Constructor inherited from Template::Declare::TagSet.</p> <h3>get_tag_list</h3>
<pre>    my $list = $tag_set-&gt;get_tag_list();
</pre>
<p>Returns an array ref of all the RDF tags defined by Template::Declare::TagSet::RDF. Here is the complete list:</p>
<dl> 
<dt>&quot;aboutURL&quot;</dt> 
 
<dt>&quot;contributor&quot;</dt> 
 
<dt>&quot;creator&quot;</dt> 
 
<dt>&quot;description&quot;</dt> 
 
<dt>&quot;developer&quot;</dt> 
 
<dt>&quot;file&quot;</dt> 
 
<dt>&quot;hidden&quot;</dt> 
 
<dt>&quot;homepageURL&quot;</dt> 
 
<dt>&quot;iconURL&quot;</dt> 
 
<dt>&quot;id&quot;</dt> 
 
<dt>&quot;locale&quot;</dt> 
 
<dt>&quot;localized&quot;</dt> 
 
<dt>&quot;maxVersion&quot;</dt> 
 
<dt>&quot;minVersion&quot;</dt> 
 
<dt>&quot;name&quot;</dt> 
 
<dt>&quot;optionsURL&quot;</dt> 
 
<dt>&quot;package&quot;</dt> 
 
<dt>&quot;requires&quot;</dt> 
 
<dt>&quot;skin&quot;</dt> 
 
<dt>&quot;targetApplication&quot;</dt> 
 
<dt>&quot;targetPlatform&quot;</dt> 
 
<dt>&quot;translator&quot;</dt> 
 
<dt>&quot;type&quot;</dt> 
 
<dt>&quot;updateURL&quot;</dt> 
 
<dt>&quot;version&quot;</dt> 

</dl>
<p>This list may be not exhaustive; if you find some important missing ones, please let us know. :)</p> <h2>AUTHOR</h2>
<p>Agent Zhang &lt;agentzh@yahoo.cn&gt;</p> <h2>SEE ALSO</h2>
<p>Template::Declare::TagSet, Template::Declare::TagSet::RDF, Template::Declare::TagSet::XUL, Template::Declare::Tags, Template::Declare.</p>

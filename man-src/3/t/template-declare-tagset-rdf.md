---
title: "Template::Declare::TagSet::RDF(3)"
name: "template-declare-tagset-rdf"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-declare-tagset-rdf/"
description: "Template::Declare::TagSet::RDF – Template::Declare tag set for RDF"
---

<p>Template::Declare::TagSet::RDF – Template::Declare tag set for RDF</p> <h2>SYNOPSIS</h2>
<pre><code>    # normal use on the user side:
    use base 'Template::Declare';
    use Template::Declare::Tags RDF =&gt; { namespace =&gt; 'rdf' };
    template foo =&gt; sub {
        rdf::RDF {
            attr { 'xmlns:rdf' =&gt; "http://www.w3.org/1999/02/22-rdf-syntax-ns#" }
            rdf::Description {
                attr { about =&gt; "Matilda" }
                #...
            }
        }
    };</code></pre><h2>DESCRIPTION</h2>
<p>Template::Declare::TagSet::RDF defines a full set of RDF tags for use in Template::Declare templates. You generally won't use this module directly, but will load it via:</p>

<pre>    use Template::Declare::Tags 'RDF';
</pre> <h2>METHODS</h2> <h3>new( PARAMS )</h3>
<pre>    my $html_tag_set = Template::Declare::TagSet-&gt;new({
        package   =&gt; 'MyRDF',
        namespace =&gt; 'rdf',
    });
</pre>
<p>Constructor inherited from Template::Declare::TagSet.</p> <h3>get_tag_list</h3>
<pre>    my $list = $tag_set-&gt;get_tag_list();
</pre>
<p>Returns an array ref of all the RDF tags defined by Template::Declare::TagSet::RDF. Here is the complete list:</p>
<dl> 
<dt>&quot;Alt&quot;</dt> 
 
<dt>&quot;Bag&quot;</dt> 
 
<dt>&quot;Description&quot;</dt> 
 
<dt>&quot;List&quot;</dt> 
 
<dt>&quot;Property&quot;</dt> 
 
<dt>&quot;RDF&quot;</dt> 
 
<dt>&quot;Seq&quot;</dt> 
 
<dt>&quot;Statement&quot;</dt> 
 
<dt>&quot;XMLLiteral&quot;</dt> 
 
<dt>&quot;about&quot;</dt> 
 
<dt>&quot;li&quot;</dt> 
 
<dt>&quot;first&quot;</dt> 
 
<dt>&quot;nil&quot;</dt> 
 
<dt>&quot;object&quot;</dt> 
 
<dt>&quot;predicate&quot;</dt> 
 
<dt>&quot;resource&quot;</dt> 
 
<dt>&quot;rest&quot;</dt> 
 
<dt>&quot;subject&quot;</dt> 
 
<dt>&quot;type&quot;</dt> 
 
<dt>&quot;value&quot;</dt> 
 
<dt>&quot;_1&quot;</dt> 
 
<dt>&quot;_2&quot;</dt> 
 
<dt>&quot;_3&quot;</dt> 
 
<dt>&quot;_4&quot;</dt> 
 
<dt>&quot;_5&quot;</dt> 
 
<dt>&quot;_6&quot;</dt> 
 
<dt>&quot;_7&quot;</dt> 
 
<dt>&quot;_8&quot;</dt> 
 
<dt>&quot;_9&quot;</dt> 
 
<dt>&quot;_10&quot;</dt> 

</dl>
<p>This list may be not exhaustive; if you find some important missing ones, please let us know. :)</p> <h2>AUTHOR</h2>
<p>Agent Zhang &lt;agentzh@yahoo.cn&gt;</p> <h2>SEE ALSO</h2>
<p>Template::Declare::TagSet, Template::Declare::TagSet::HTML, Template::Declare::TagSet::XUL, Template::Declare::Tags, Template::Declare.</p>

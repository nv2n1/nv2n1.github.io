---
title: "Template::Declare::TagSet(3)"
name: "template-declare-tagset"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-declare-tagset/"
description: "Template::Declare::TagSet – Base class for tag sets used by Template::Declare::Tags"
---

<p>Template::Declare::TagSet – Base class for tag sets used by Template::Declare::Tags</p> <h2>SYNOPSIS</h2>
<pre><code>    package My::TagSet;
    use base 'Template::Declare::TagSet';
    # returns an array ref for the tag names
    sub get_tag_list {
        [ qw(
            html body tr td table
            base meta link hr
        )]
    }
    # prevents potential naming conflicts:
    sub get_alternate_spelling {
        my ($self, $tag) = @_;
        return 'row'  if $tag eq 'tr';
        return 'cell' if $tag eq 'td';
    }
    # Specifies whether "&lt;tag&gt;&lt;/tag&gt;" can be
    # combined to "&lt;tag /&gt;":
    sub can_combine_empty_tags {
        my ($self, $tag) = @_;
        $tag =~ /^ (?: base | meta | link | hr ) $/x;
    }</code></pre><h2>DESCRIPTION</h2>
<p>Template::Declare::TagSet is the base class for declaring packages of Template::Delcare tags. If you need to create new tags for use in your templates, this is the base class for you! Review the source code of Template::Declare::TagSet::HTML for a useful example.</p> <h2>METHODS</h2> <h3>new( PARAMS )</h3>
<pre>    my $tag_set = Template::Declare::TagSet-&gt;new({
        package   =&gt; 'Foo::Bar',
        namespace =&gt; undef,
    });
</pre>
<p>Constructor created by &quot;Class::Accessor::Fast&quot;, accepting an optional hash reference of parameters.</p> <h3>get_tag_list</h3>
<pre>    my $list = $tag_set-&gt;get_tag_list();
</pre>
<p>Returns an array ref for the tag names offered by a tag set.</p> <h3>get_alternate_spelling( TAG )</h3>
<pre>    $bool = $obj-&gt;get_alternate_spelling($tag);
</pre>
<p>Returns true if a tag has an alternative spelling. Basically it provides a way to work around naming conflicts. For example, the &quot;tr&quot; tag in HTML conflicts with Perl's &quot;tr&quot; operator, and the &quot;template&quot; tag in XUL conflicts with the &quot;template&quot; sub exported by &quot;Template::Declare::Tags&quot;.</p> <h3>can_combine_empty_tags( TAG )</h3>
<pre>    $bool = $obj-&gt;can_combine_empty_tags($tag);
</pre>
<p>Specifies whether &quot;&lt;tag&gt;&lt;/tag&gt;&quot; can be combined into a single token, &quot;&lt;tag /&gt;&quot;. By default, all tags can be combined into a single token; override in a subclass to change this value where appropriate. For example, &quot;Template::Declare::TagSet::HTML-&gt;can_combine_empty_tags('img')&quot; returns true since &quot;&lt;img src=&quot;...&quot; /&gt;&quot; is always required for HTML pages. &quot;Template::Declare::TagSet::HTML-&gt;can_combine_empty_tags('script')&quot;, on the other hand, returns false, since some browsers can't handle a single script token.</p> <h2>ACCESSORS</h2>
<p>This class has two read-only accessors:</p> <h3>package</h3>
<pre>    my $package = $obj-&gt;package();
</pre>
<p>Retrieves the value of the &quot;package&quot; option set via the constructor.</p> <h3>namespace</h3>
<pre>    my $namespace = $obj-&gt;namespace();
</pre>
<p>Retrieves the value of the &quot;namespace&quot; option set via the constructor.</p> <h2>AUTHOR</h2>
<p>Agent Zhang &lt;agentzh@yahoo.cn&gt;.</p> <h2>SEE ALSO</h2>
<p>Template::Declare::TagSet::HTML, Template::Declare::TagSet::XUL, Template::Declare::Tags, Template::Declare.</p>

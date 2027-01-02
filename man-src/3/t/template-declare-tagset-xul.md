---
title: "Template::Declare::TagSet::XUL(3)"
name: "template-declare-tagset-xul"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-declare-tagset-xul/"
description: "Template::Declare::TagSet::XUL – Template::Declare tag set for XUL"
---

<p>Template::Declare::TagSet::XUL – Template::Declare tag set for XUL</p> <h2>SYNOPSIS</h2>
<pre><code>    # normal use on the user side:
    use base 'Template::Declare';
    use Template::Declare::Tags 'XUL';
    template main =&gt; sub {
        xml_decl { 'xml', version =&gt; '1.0' };
        groupbox {
            caption { attr { label =&gt; 'Colors' } }
        }
    };
    # in Template::Declare::Tags:
    use Template::Declare::TagSet::XUL;
    my $tagset = Template::Declare::TagSet::XUL-&gt;new({
        package   =&gt; 'MyXUL',
        namespace =&gt; 'xul',
    });
    my $list = $tagset-&gt;get_tag_list();
    print $_, $/ for @{ $list };
    if ( $altern = $tagset-&gt;get_alternate_spelling('template') ) {
        print $altern;
    }
    if ( $tagset-&gt;can_combine_empty_tags('button') ) {
        print q{&lt;button label="OK" /&gt;};
    }</code></pre><h2>DESCRIPTION</h2>
<p>Template::Declare::TagSet::XUL defines a full set of XUL tags for use in Template::Declare templates. You generally won't use this module directly, but will load it via:</p>

<pre>    use Template::Declare::Tags 'XUL';
</pre> <h2>METHODS</h2> <h3>new( PARAMS )</h3>
<pre>    my $html_tag_set = Template::Declare::TagSet-&gt;new({
        package   =&gt; 'MyXUL',
        namespace =&gt; 'xul',
    });
</pre>
<p>Constructor inherited from Template::Declare::TagSet.</p> <h3>get_tag_list</h3>
<pre>    my $list = $tag_set-&gt;get_tag_list();
</pre>
<p>Returns an array ref of all the RDF tags defined by Template::Declare::TagSet::RDF. Here is the complete list, extracted from &lt;http://www.xulplanet.com/references/elemref/refall_elemref.xml&gt; (only &quot;&lt;element name='...'&gt;&quot; were recognized):</p>
<dl> 
<dt>&quot;action&quot;</dt> 
 
<dt>&quot;arrowscrollbox&quot;</dt> 
 
<dt>&quot;bbox&quot;</dt> 
 
<dt>&quot;binding&quot;</dt> 
 
<dt>&quot;bindings&quot;</dt> 
 
<dt>&quot;body&quot;</dt> 
 
<dt>&quot;box&quot;</dt> 
 
<dt>&quot;broadcaster&quot;</dt> 
 
<dt>&quot;broadcasterset&quot;</dt> 
 
<dt>&quot;browser&quot;</dt> 
 
<dt>&quot;button&quot;</dt> 
 
<dt>&quot;caption&quot;</dt> 
 
<dt>&quot;checkbox&quot;</dt> 
 
<dt>&quot;children&quot;</dt> 
 
<dt>&quot;colorpicker&quot;</dt> 
 
<dt>&quot;column&quot;</dt> 
 
<dt>&quot;columns&quot;</dt> 
 
<dt>&quot;command&quot;</dt> 
 
<dt>&quot;commandset&quot;</dt> 
 
<dt>&quot;conditions&quot;</dt> 
 
<dt>&quot;constructor&quot;</dt> 
 
<dt>&quot;content&quot;</dt> 
 
<dt>&quot;deck&quot;</dt> 
 
<dt>&quot;description&quot;</dt> 
 
<dt>&quot;destructor&quot;</dt> 
 
<dt>&quot;dialog&quot;</dt> 
 
<dt>&quot;dialogheader&quot;</dt> 
 
<dt>&quot;editor&quot;</dt> 
 
<dt>&quot;field&quot;</dt> 
 
<dt>&quot;getter&quot;</dt> 
 
<dt>&quot;grid&quot;</dt> 
 
<dt>&quot;grippy&quot;</dt> 
 
<dt>&quot;groupbox&quot;</dt> 
 
<dt>&quot;handler&quot;</dt> 
 
<dt>&quot;handlers&quot;</dt> 
 
<dt>&quot;hbox&quot;</dt> 
 
<dt>&quot;iframe&quot;</dt> 
 
<dt>&quot;image&quot;</dt> 
 
<dt>&quot;implementation&quot;</dt> 
 
<dt>&quot;key&quot;</dt> 
 
<dt>&quot;keyset&quot;</dt> 
 
<dt>&quot;label&quot;</dt> 
 
<dt>&quot;listbox&quot;</dt> 
 
<dt>&quot;listcell&quot;</dt> 
 
<dt>&quot;listcol&quot;</dt> 
 
<dt>&quot;listcols&quot;</dt> 
 
<dt>&quot;listhead&quot;</dt> 
 
<dt>&quot;listheader&quot;</dt> 
 
<dt>&quot;listitem&quot;</dt> 
 
<dt>&quot;member&quot;</dt> 
 
<dt>&quot;menu&quot;</dt> 
 
<dt>&quot;menubar&quot;</dt> 
 
<dt>&quot;menuitem&quot;</dt> 
 
<dt>&quot;menulist&quot;</dt> 
 
<dt>&quot;menupopup&quot;</dt> 
 
<dt>&quot;menuseparator&quot;</dt> 
 
<dt>&quot;method&quot;</dt> 
 
<dt>&quot;observes&quot;</dt> 
 
<dt>&quot;overlay&quot;</dt> 
 
<dt>&quot;page&quot;</dt> 
 
<dt>&quot;parameter&quot;</dt> 
 
<dt>&quot;popup&quot;</dt> 
 
<dt>&quot;popupset&quot;</dt> 
 
<dt>&quot;progressmeter&quot;</dt> 
 
<dt>&quot;property&quot;</dt> 
 
<dt>&quot;radio&quot;</dt> 
 
<dt>&quot;radiogroup&quot;</dt> 
 
<dt>&quot;rdf&quot;</dt> 
 
<dt>&quot;resizer&quot;</dt> 
 
<dt>&quot;resources&quot;</dt> 
 
<dt>&quot;richlistbox&quot;</dt> 
 
<dt>&quot;row&quot;</dt> 
 
<dt>&quot;rows&quot;</dt> 
 
<dt>&quot;rule&quot;</dt> 
 
<dt>&quot;script&quot;</dt> 
 
<dt>&quot;scrollbar&quot;</dt> 
 
<dt>&quot;scrollbox&quot;</dt> 
 
<dt>&quot;separator&quot;</dt> 
 
<dt>&quot;setter&quot;</dt> 
 
<dt>&quot;spacer&quot;</dt> 
 
<dt>&quot;splitter&quot;</dt> 
 
<dt>&quot;stack&quot;</dt> 
 
<dt>&quot;statusbar&quot;</dt> 
 
<dt>&quot;statusbarpanel&quot;</dt> 
 
<dt>&quot;stringbundle&quot;</dt> 
 
<dt>&quot;stringbundleset&quot;</dt> 
 
<dt>&quot;stylesheet&quot;</dt> 
 
<dt>&quot;tab&quot;</dt> 
 
<dt>&quot;tabbox&quot;</dt> 
 
<dt>&quot;tabbrowser&quot;</dt> 
 
<dt>&quot;tabpanel&quot;</dt> 
 
<dt>&quot;tabpanels&quot;</dt> 
 
<dt>&quot;tabs&quot;</dt> 
 
<dt>&quot;template&quot;</dt> 
 
<dt>&quot;textbox&quot;</dt> 
 
<dt>&quot;textnode&quot;</dt> 
 
<dt>&quot;titlebar&quot;</dt> 
 
<dt>&quot;toolbar&quot;</dt> 
 
<dt>&quot;toolbarbutton&quot;</dt> 
 
<dt>&quot;toolbargrippy&quot;</dt> 
 
<dt>&quot;toolbaritem&quot;</dt> 
 
<dt>&quot;toolbarpalette&quot;</dt> 
 
<dt>&quot;toolbarseparator&quot;</dt> 
 
<dt>&quot;toolbarset&quot;</dt> 
 
<dt>&quot;toolbarspacer&quot;</dt> 
 
<dt>&quot;toolbarspring&quot;</dt> 
 
<dt>&quot;toolbox&quot;</dt> 
 
<dt>&quot;tooltip&quot;</dt> 
 
<dt>&quot;tree&quot;</dt> 
 
<dt>&quot;treecell&quot;</dt> 
 
<dt>&quot;treechildren&quot;</dt> 
 
<dt>&quot;treecol&quot;</dt> 
 
<dt>&quot;treecols&quot;</dt> 
 
<dt>&quot;treeitem&quot;</dt> 
 
<dt>&quot;treerow&quot;</dt> 
 
<dt>&quot;treeseparator&quot;</dt> 
 
<dt>&quot;triple&quot;</dt> 
 
<dt>&quot;vbox&quot;</dt> 
 
<dt>&quot;window&quot;</dt> 
 
<dt>&quot;wizard&quot;</dt> 
 
<dt>&quot;wizardpage&quot;</dt> 

</dl> <h3>get_alternate_spelling( TAG )</h3>
<pre>    $bool = $obj-&gt;get_alternate_spelling($tag);
</pre>
<p>Returns the alternative spelling for a given tag if any or undef otherwise. Currently, &quot;template&quot; is mapped to &quot;xul_template&quot; to avoid conflict with the &quot;template&quot; function exported by Template::Declare::Tags.</p> <h2>AUTHOR</h2>
<p>Agent Zhang &lt;agentzh@yahoo.cn&gt;</p> <h2>SEE ALSO</h2>
<p>Template::Declare::TagSet, Template::Declare::TagSet::HTML, Template::Declare::Tags, Template::Declare.</p>

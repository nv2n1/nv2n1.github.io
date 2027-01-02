---
title: "Template::Declare::TagSet::HTML(3)"
name: "template-declare-tagset-html"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-declare-tagset-html/"
description: "Template::Declare::TagSet::HTML – Template::Declare tag set for HTML"
---

<p>Template::Declare::TagSet::HTML – Template::Declare tag set for HTML</p> <h2>SYNOPSIS</h2>
<pre><code>    # normal use on the user side:
    use base 'Template::Declare';
    use Template::Declare::Tags 'HTML';
    template foo =&gt; sub {
        html {
            body {
            }
        }
    };
    # in Template::Declare::Tags:
    use Template::Declare::TagSet::HTML;
    my $tagset = Template::Declare::TagSet::HTML-&gt;new({
        package   =&gt; 'MyHTML',
        namespace =&gt; 'html',
    });
    my $list = $tagset-&gt;get_tag_list();
    print $_, $/ for @{ $list };
    if ( $altern = $tagset-&gt;get_alternate_spelling('tr') ) {
        print $altern;
    }
    if ( $tagset-&gt;can_combine_empty_tags('img') ) {
        print q{&lt;img src="blah.gif" /&gt;};
    }</code></pre><h2>DESCRIPTION</h2>
<p>Template::Declare::TagSet::HTML defines a full set of HTML tags for use in Template::Declare templates. All elements for HTML 2, HTML 3, HTML 4, and XHTML 1 are defined. You generally won't use this module directly, but will load it via:</p>

<pre>    use Template::Declare::Tags 'HTML';
</pre> <h2>METHODS</h2> <h3>new( PARAMS )</h3>
<pre>    my $html_tag_set = Template::Declare::TagSet-&gt;new({
        package   =&gt; 'MyHTML',
        namespace =&gt; 'html',
    });
</pre>
<p>Constructor inherited from Template::Declare::TagSet.</p> <h3>get_tag_list</h3>
<pre>    my $list = $tag_set-&gt;get_tag_list();
</pre>
<p>Returns an array ref of all the HTML tags defined by Template::Declare::TagSet::HTML. Here is the complete list:</p>
<ul> <li>&quot;h1&quot;</li> <li>&quot;h2&quot;</li> <li>&quot;h3&quot;</li> <li>&quot;h4&quot;</li> <li>&quot;h5&quot;</li> <li>&quot;h6&quot;</li> <li>&quot;p&quot;</li> <li>&quot;br&quot;</li> <li>&quot;hr&quot;</li> <li>&quot;ol&quot;</li> <li>&quot;ul&quot;</li> <li>&quot;li&quot;</li> <li>&quot;dl&quot;</li> <li>&quot;dt&quot;</li> <li>&quot;dd&quot;</li> <li>&quot;menu&quot;</li> <li>&quot;code&quot;</li> <li>&quot;var&quot;</li> <li>&quot;strong&quot;</li> <li>&quot;em&quot;</li> <li>&quot;tt&quot;</li> <li>&quot;u&quot;</li> <li>&quot;i&quot;</li> <li>&quot;b&quot;</li> <li>&quot;blockquote&quot;</li> <li>&quot;pre&quot;</li> <li>&quot;img&quot;</li> <li>&quot;a&quot;</li> <li>&quot;address&quot;</li> <li>&quot;cite&quot;</li> <li>&quot;samp&quot;</li> <li>&quot;dfn&quot;</li> <li>&quot;html&quot;</li> <li>&quot;head&quot;</li> <li>&quot;base&quot;</li> <li>&quot;body&quot;</li> <li>&quot;link&quot;</li> <li>&quot;nextid&quot;</li> <li>&quot;title&quot;</li> <li>&quot;meta&quot;</li> <li>&quot;kbd&quot;</li> <li>&quot;start_html&quot;</li> <li>&quot;end_html&quot;</li> <li>&quot;input&quot;</li> <li>&quot;select&quot;</li> <li>&quot;option&quot;</li> <li>&quot;comment&quot;</li> <li>&quot;charset&quot;</li> <li>&quot;escapehtml&quot;</li> <li>&quot;div&quot;</li> <li>&quot;table&quot;</li> <li>&quot;caption&quot;</li> <li>&quot;th&quot;</li> <li>&quot;td&quot;</li> <li>&quot;tr&quot;</li> <li>&quot;tr&quot;</li> <li>&quot;sup&quot;</li> <li>&quot;sub&quot;</li> <li>&quot;strike&quot;</li> <li>&quot;applet&quot;</li> <li>&quot;param&quot;</li> <li>&quot;nobr&quot;</li> <li>&quot;embed&quot;</li> <li>&quot;basefont&quot;</li> <li>&quot;style&quot;</li> <li>&quot;span&quot;</li> <li>&quot;layer&quot;</li> <li>&quot;ilayer&quot;</li> <li>&quot;font&quot;</li> <li>&quot;frameset&quot;</li> <li>&quot;frame&quot;</li> <li>&quot;script&quot;</li> <li>&quot;small&quot;</li> <li>&quot;big&quot;</li> <li>&quot;area&quot;</li> <li>&quot;map&quot;</li> <li>&quot;abbr&quot;</li> <li>&quot;acronym&quot;</li> <li>&quot;bdo&quot;</li> <li>&quot;col&quot;</li> <li>&quot;colgroup&quot;</li> <li>&quot;del&quot;</li> <li>&quot;fieldset&quot;</li> <li>&quot;iframe&quot;</li> <li>&quot;ins&quot;</li> <li>&quot;label&quot;</li> <li>&quot;legend&quot;</li> <li>&quot;noframes&quot;</li> <li>&quot;noscript&quot;</li> <li>&quot;object&quot;</li> <li>&quot;optgroup&quot;</li> <li>&quot;q&quot;</li> <li>&quot;thead&quot;</li> <li>&quot;tbody&quot;</li> <li>&quot;tfoot&quot;</li> <li>&quot;blink&quot;</li> <li>&quot;fontsize&quot;</li> <li>&quot;center&quot;</li> <li>&quot;textfield&quot;</li> <li>&quot;textarea&quot;</li> <li>&quot;filefield&quot;</li> <li>&quot;password_field&quot;</li> <li>&quot;hidden&quot;</li> <li>&quot;checkbox&quot;</li> <li>&quot;checkbox_group&quot;</li> <li>&quot;submit&quot;</li> <li>&quot;reset&quot;</li> <li>&quot;defaults&quot;</li> <li>&quot;radio_group&quot;</li> <li>&quot;popup_menu&quot;</li> <li>&quot;button&quot;</li> <li>&quot;autoescape&quot;</li> <li>&quot;scrolling_list&quot;</li> <li>&quot;image_button&quot;</li> <li>&quot;start_form&quot;</li> <li>&quot;end_form&quot;</li> <li>&quot;startform&quot;</li> <li>&quot;endform&quot;</li> <li>&quot;start_multipart_form&quot;</li> <li>&quot;end_multipart_form&quot;</li> <li>&quot;isindex&quot;</li> <li>&quot;tmpfilename&quot;</li> <li>&quot;uploadinfo&quot;</li> <li>&quot;url_encoded&quot;</li> <li>&quot;multipart&quot;</li> <li>&quot;form&quot;</li> <li>&quot;canvas&quot;</li> <li>&quot;section&quot;</li> <li>&quot;article&quot;</li> <li>&quot;aside&quot;</li> <li>&quot;hgroup&quot;</li> <li>&quot;header&quot;</li> <li>&quot;footer&quot;</li> <li>&quot;nav&quot;</li> <li>&quot;figure&quot;</li> <li>&quot;figcaption&quot;</li> <li>&quot;video&quot;</li> <li>&quot;audio&quot;</li> <li>&quot;embed&quot;</li> <li>&quot;mark&quot;</li> <li>&quot;progress&quot;</li> <li>&quot;meter&quot;</li> <li>&quot;time&quot;</li> <li>&quot;ruby&quot;</li> <li>&quot;rt&quot;</li> <li>&quot;rp&quot;</li> <li>&quot;bdi&quot;</li> <li>&quot;wbr&quot;</li> <li>&quot;command&quot;</li> <li>&quot;details&quot;</li> <li>&quot;datalist&quot;</li> <li>&quot;keygen&quot;</li> <li>&quot;output&quot;</li>
</ul> <h3>get_alternate_spelling( TAG )</h3>
<pre>    $bool = $obj-&gt;get_alternate_spelling($tag);
</pre>
<p>Returns the alternative spelling for a given tag if any or undef otherwise. Currently, &quot;tr&quot; is mapped to &quot;row&quot;, &quot;td&quot; is mapped to &quot;cell&quot;, &quot;q&quot; is mapped to &quot;quote&quot;, &quot;base&quot; is mapped to &quot;html_base&quot;, and &quot;time&quot; is mapped to &quot;datetime&quot;. These alternates are to avoid conflicts with the Perl &quot;tr&quot; and &quot;q&quot; operators, the &quot;time&quot; function, and the base module, with &quot;td&quot; changed so as to keep consistent with table rows.</p> <h3>can_combine_empty_tags( TAG )</h3>
<pre>    $bool = $obj-&gt;can_combine_empty_tags($tag);
</pre>
<p>Specifies whether &quot;&lt;tag&gt;&lt;/tag&gt;&quot; can be combined into a single token, &quot;&lt;tag /&gt;&quot;. Currently, only a few HTML tags are allowed to be combined:</p>
<ul> <li>&quot;base&quot;</li> <li>&quot;meta&quot;</li> <li>&quot;link&quot;</li> <li>&quot;hr&quot;</li> <li>&quot;br&quot;</li> <li>&quot;param&quot;</li> <li>&quot;img&quot;</li> <li>&quot;area&quot;</li> <li>&quot;input&quot;</li> <li>&quot;col&quot;</li>
</ul> <h2>AUTHOR</h2>
<p>Agent Zhang &lt;agentzh@yahoo.cn&gt;</p> <h2>SEE ALSO</h2>
<p>Template::Declare::TagSet, Template::Declare::TagSet::XUL, Template::Declare::TagSet::RDF, Template::Declare::Tags, Template::Declare.</p>

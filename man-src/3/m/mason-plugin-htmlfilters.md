---
title: "Mason::Plugin::HTMLFilters(3)"
name: "mason-plugin-htmlfilters"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mason-plugin-htmlfilters/"
description: "Mason::Plugin::HTMLFilters – Filters related to HTML generation"
---

<p>Mason::Plugin::HTMLFilters – Filters related to HTML generation</p> <h2>FILTERS</h2>
<dl> 
<dt>HTML or H</dt> 
<dd>Do a basic HTML escape on the content - just the characters '&amp;', '&gt;', '&lt;', and '&quot;'.  <pre>    &lt;input name=&quot;company&quot; value=&quot;&lt;% $company | H %&gt;&quot;&gt;
    </pre> </dd> 
<dt>HTMLEntities</dt> 
<dd>Do a comprehensive HTML escape on the content, using HTML::Entities::encode_entities.</dd> 
<dt>URI or U</dt> 
<dd>URI-escape the content.  <pre>    &lt;a href=&quot;&lt;% $url | U %&gt;&quot;&gt;
    </pre> </dd> 
<dt>HTMLPara</dt> 
<dd>Formats a block of text into HTML paragraphs. A sequence of two or more newlines is used as the delimiter for paragraphs which are then wrapped in HTML &quot;&quot;&lt;p&gt;&quot;&quot;...&quot;&quot;&lt;/p&gt;&quot;&quot; tags. Taken from Template::Toolkit. e.g.  <pre>    % $.HTMLPara {{
    First paragraph.
      
    Second paragraph.
    % }}
    </pre> <p>outputs:</p>  <pre>    &lt;p&gt;
    First paragraph.
    &lt;/p&gt;
      
    &lt;p&gt;
    Second paragraph.
    &lt;/p&gt;
    </pre> </dd> 
<dt>HTMLParaBreak</dt> 
<dd>Similar to HTMLPara above, but uses the HTML tag sequence &quot;&lt;br&gt;&lt;br&gt;&quot; to join paragraphs. Taken from Template::Toolkit. e.g.  <pre>    % $.HTMLPara {{
    First paragraph.
      
    Second paragraph.
    % }}
    </pre> <p>outputs:</p>  <pre>    First paragraph.
    &lt;br&gt;&lt;br&gt;
    Second paragraph.
    </pre> </dd> 
<dt>FillInForm ($form_data, %options)</dt> 
<dd>Uses HTML::FillInForm to fill in the form with the specified <i></i><i>$form_data</i><i></i> and <i></i><i>%options</i><i></i>.  <pre>    % $.FillInForm($form_data, target =&gt; 'form1') {{
    ...
    &lt;form name='form1'&gt;
    ...
    % }}
    </pre> </dd>
</dl> <h2>SUPPORT</h2>
<p>The mailing list for Mason and Mason plugins is mason-users@lists.sourceforge.net. You must be subscribed to send a message. To subscribe, visit &lt;https://lists.sourceforge.net/lists/listinfo/mason-users&gt;.</p>
<p>You can also visit us at &quot;#mason&quot; on &lt;irc://irc.perl.org/#mason&gt;.</p>
<p>Bugs and feature requests will be tracked at RT:</p>

<pre>    http://rt.cpan.org/NoAuth/Bugs.html?Dist=Mason-Plugin-HTMLFilters
    bug-mason-plugin-htmlfilters@rt.cpan.org
</pre>
<p>The latest source code can be browsed and fetched at:</p>

<pre>    http://github.com/jonswar/perl-mason-plugin-htmlfilters
    git clone git://github.com/jonswar/perl-mason-plugin-htmlfilters.git
</pre> <h2>SEE ALSO</h2>
<p>Mason</p>

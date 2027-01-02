---
title: "Weasel::FindExpanders::HTML(3)"
name: "weasel-findexpanders-html"
section: "3"
letter: "w"
url: "/docs/linux/man/3-weasel-findexpanders-html/"
description: "Weasel::FindExpanders::HTML – Weasel FindExpanders HTML"
---

<p>Weasel::FindExpanders::HTML – Weasel FindExpanders HTML</p> <h2>VERSION</h2>
<p>version 0.32</p> <h2>SYNOPSIS</h2>
<pre><code>  use Weasel::FindExpanders::HTML;
  my $button = $session-&gt;find($session-&gt;page, '*button|{text=&gt;"whatever"}');</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a series of short-cuts for XPath expressions for use with Weasel's find() function for testing of HTML pages, geared toward standard HTML5 tags.</p> <h2>SUBROUTINES/METHODS</h2>
<dl> 
<dt>button_expander</dt> 
<dd>Finds button tags or input tags of types submit, reset, button and image. <p>Criteria:</p> </dd>
</dl> <ul> <li>'id'</li> <li>'name'</li> <li>'text'</li>
</ul> <ul> <li>button: matches content between open and close tag</li> <li>input: matches 'value' attribute (shown on button), <br/> or image button's 'alt' attribute</li>
</ul>  
<dl> 
<dt>checkbox_expander</dt> 
<dd>Finds input tags of type checkbox <p>Criteria:</p> </dd>
</dl> <ul> <li>'id'</li> <li>'name'</li> <li>'value'</li>
</ul> 
<dl> 
<dt>contains_expander</dt> 
<dd>Finds tags containing 'text'</dd> 
<dt>labeled_expander</dt> 
<dd>Finds tags for which a label has been set (using the label tag) <p>Criteria:</p> </dd>
</dl> <ul> <li>'text': text of the label</li> <li>'tag': tags for which the label has been set</li>
</ul> 
<dl> 
<dt>titled_expander</dt> 
<dd>Finds tags for which a title attribute has been set <p>Criteria:</p> </dd>
</dl> <ul> <li>'text': text of the title attribute</li> <li>'tag': tags for which the title has been set</li>
</ul> 
<dl> 
<dt>field_expander</dt> 
<dd>Finds tags for which the id, name or title attribute has been set, or for which there's a label <p>Criteria:</p> </dd>
</dl> <ul> <li>'text': text of the attribute or label</li> <li>'tag': tags for which the attribute or has been set</li>
</ul> 
<dl> 
<dt>link_expander</dt> 
<dd>Finds A tags with an href attribute whose text or title matches 'text' <p>Criteria:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>'text'</dd>
</dl> 
<dl> 
<dt>option_expander</dt> 
<dd>Finds OPTION tags whose content matches 'text' or value matches 'value' <p>Criteria:</p> </dd>
</dl> <ul> <li>'text'</li> <li>'value'</li>
</ul> 
<dl> 
<dt>password_expander</dt> 
<dd>Finds input tags of type password <p>Criteria:</p> </dd>
</dl> <ul> <li>'id'</li> <li>'name'</li>
</ul> 
<dl> 
<dt>radio_expander</dt> 
<dd>Finds input tags of type radio <p>Criteria:</p> </dd>
</dl> <ul> <li>'id'</li> <li>'name'</li> <li>'value'</li>
</ul> 
<dl> 
<dt>select_expander</dt> 
<dd>Finds select tags <p>Criteria:</p> </dd>
</dl> <ul> <li>'id'</li> <li>'name'</li>
</ul> 
<dl> 
<dt>text_expander</dt> 
<dd>Finds input tags of type text or without type (which defaults to text) <p>Criteria:</p> </dd>
</dl> <ul> <li>'id'</li> <li>'name'</li>
</ul>  <h2>AUTHOR</h2>
<pre>  Erik Huelsmann
</pre> <h2>CONTRIBUTORS</h2>
<pre>  Erik Huelsmann
  Yves Lavoie
</pre> <h2>MAINTAINERS</h2>
<pre>  Erik Huelsmann
</pre> <h2>BUGS AND LIMITATIONS</h2>
<p>Bugs can be filed in the GitHub issue tracker for the Weasel project: <br/> https://github.com/perl-weasel/weasel/issues</p> <h2>SOURCE</h2>
<p>The source code repository for Weasel is at <br/> &lt;https://github.com/perl-weasel/weasel&gt;</p> <h2>SUPPORT</h2>
<p>Community support is available through perl-weasel@googlegroups.com &lt;mailto:perl-weasel@googlegroups.com&gt;.</p> <h2>LICENSE AND COPYRIGHT</h2>
<pre> (C) 2016-2023  Erik Huelsmann
</pre>
<p>Licensed under the same terms as Perl.</p>

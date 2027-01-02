---
title: "Weasel::Element(3)"
name: "weasel-element"
section: "3"
letter: "w"
url: "/docs/linux/man/3-weasel-element/"
description: "Weasel::Element – The base HTML/Widget element class"
---

<p>Weasel::Element – The base HTML/Widget element class</p> <h2>VERSION</h2>
<p>version 0.32</p> <h2>SYNOPSIS</h2>
<pre><code>   my $element = $session-&gt;page-&gt;find("./input[\@name='phone']");
   my $value = $element-&gt;send_keys('555-885-321');</code></pre><h2>DESCRIPTION</h2>
<p>This module provides the base class for all page elements, encapsulating the regular element interactions, such as finding child element, querying attributes and the tag name, etc.</p>  <h2>ATTRIBUTES</h2>
<dl> 
<dt>session</dt> 
<dd>Required. Holds a reference to the Weasel::Session to which the element belongs. Used to access the session's driver to query element properties.x</dd> 
<dt>_id</dt> 
<dd>Required. Holds the <i>element_id</i> used by the session's driver to identify the element.</dd>
</dl> <h2>SUBROUTINES/METHODS</h2>
<dl> 
<dt>find($locator [, scheme =&gt; $scheme] [, widget_args =&gt; \@args ] [, %locator_args])</dt> 
<dd>Finds the first child element matching c&lt;$locator&gt;. Returns &quot;undef&quot; when not found. Optionally takes a scheme argument to identify non-xpath type locators. <p>In case the $locator is a mnemonic (starts with an asterisk ['*']), additional arguments may be provided for expansion of the mnemonic. See Weasel::FindExpanders::HTML for documentation of the standard expanders.</p> <p>Any arguments passed in the $widget_args array reference, are passed to the widget's constructor.</p> </dd> 
<dt>find_all($locator [, scheme =&gt; $scheme] [, widget_args =&gt; \@args ] [, %locator_args])</dt> 
<dd>Returns, depending on scalar vs array context, a list or an arrayref with matching elements. Returns an empty list or ref to an empty array when none found. Optionally takes a scheme argument to identify non-xpath type locators. <p>In case the $locator is a mnemonic (starts with an asterisk ['*']), additional arguments may be provided for expansion of the mnemonic. See Weasel::FindExpanders::HTML for documentation of the standard expanders.</p> <p>Any arguments passed in the $widget_args array reference, are passed to the widget's constructor.</p> </dd> 
<dt>get_attribute($attribute)</dt> 
<dd>Returns the value of the element's attribute named in $attribute or &quot;undef&quot; if none exists. <p>Note: Some browsers apply default values to attributes which are not <br/> part of the original page. As such, there's no direct relation between <br/> the existence of attributes in the original page and this function <br/> returning &quot;undef&quot;.</p> <p>Note: Those users familiar with Selenium might be looking for a method <br/> called &quot;is_selected&quot; or &quot;set_selected&quot;. Weasel doesn't have that <br/> short-hand. Please use &quot;get_attribute&quot;/&quot;set_attribute&quot; with an <br/> attribute name of &quot;selected&quot; instead.</p> </dd> 
<dt>set_attribute($attribute, $value)</dt> 
<dd>Sets the value of the element's attribute named in $attribute. <p>Note: Those users familiar with Selenium might be looking for a method <br/> called &quot;is_selected&quot; or &quot;set_selected&quot;. Weasel doesn't have that <br/> short-hand. Please use &quot;get_attribute&quot;/&quot;set_attribute&quot; with an <br/> attribute name of &quot;selected&quot; instead.</p> </dd> 
<dt><b>get_text()</b></dt> 
<dd>Returns the element's 'innerHTML'.</dd> 
<dt>has_class</dt> 
 
<dt>is_displayed</dt> 
<dd>Returns a boolean indicating if an element is visible (e.g. can potentially be scrolled into the viewport for interaction).</dd> 
<dt><b>click()</b></dt> 
<dd>Scrolls the element into the viewport and simulates it being clicked on.</dd> 
<dt>send_keys(@keys)</dt> 
<dd>Focusses the element and simulates keyboard input. @keys can be any number of strings containing unicode characters to be sent. E.g.  <pre>   $element-&gt;send_keys(&quot;hello&quot;, ' ', &quot;world&quot;);
    </pre> </dd> 
<dt><b>tag_name()</b></dt> 
<dd>Returns the name of the tag of the element, e.g. 'div' or 'input'.</dd>
</dl> <h2>AUTHOR</h2>
<p>Erik Huelsmann</p> <h2>CONTRIBUTORS</h2>
<p>Erik Huelsmann Yves Lavoie</p> <h2>MAINTAINERS</h2>
<p>Erik Huelsmann</p> <h2>BUGS AND LIMITATIONS</h2>
<p>Bugs can be filed in the GitHub issue tracker for the Weasel project: <br/> https://github.com/perl-weasel/weasel/issues</p> <h2>SOURCE</h2>
<p>The source code repository for Weasel is at <br/> https://github.com/perl-weasel/weasel</p> <h2>SUPPORT</h2>
<p>Community support is available through perl-weasel@googlegroups.com &lt;mailto:perl-weasel@googlegroups.com&gt;.</p> <h2>LICENSE AND COPYRIGHT</h2>
<pre> (C) 2016-2023  Erik Huelsmann
</pre>
<p>Licensed under the same terms as Perl.</p>

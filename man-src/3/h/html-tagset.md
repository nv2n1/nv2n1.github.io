---
title: "HTML::Tagset(3)"
name: "html-tagset"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-tagset/"
description: "HTML::Tagset – data tables useful in parsing HTML"
---

<p>HTML::Tagset – data tables useful in parsing HTML</p> <h2>VERSION</h2>
<p>Version 3.24</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTML::Tagset;
  # Then use any of the items in the HTML::Tagset package
  #  as need arises</code></pre><h2>DESCRIPTION</h2>
<p>This module contains several data tables useful in various kinds of HTML parsing operations.</p>
<p>Note that all tag names used are lowercase.</p>
<p>In the following documentation, a &quot;hashset&quot; is a hash being used as a set -- the hash conveys that its keys are there, and the actual values associated with the keys are not significant. (But what values are there, are always true.)</p> <h2>VARIABLES</h2>
<p>Note that none of these variables are exported.</p> <h3>hashset %HTML::Tagset::emptyElement</h3>
<p>This hashset has as values the tag-names (GIs) of elements that cannot have content. (For example, &quot;base&quot;, &quot;br&quot;, &quot;hr&quot;.) So $HTML::Tagset::emptyElement{'hr'} exists and is true. $HTML::Tagset::emptyElement{'dl'} does not exist, and so is not true.</p> <h3>hashset %HTML::Tagset::optionalEndTag</h3>
<p>This hashset lists tag-names for elements that can have content, but whose end-tags are generally, &quot;safely&quot;, omissible. Example: $HTML::Tagset::emptyElement{'li'} exists and is true.</p> <h3>hash %HTML::Tagset::linkElements</h3>
<p>Values in this hash are tagnames for elements that might contain links, and the value for each is a reference to an array of the names of attributes whose values can be links.</p> <h3>hash %HTML::Tagset::boolean_attr</h3>
<p>This hash (not hashset) lists what attributes of what elements can be printed without showing the value (for example, the &quot;noshade&quot; attribute of &quot;hr&quot; elements). For elements with only one such attribute, its value is simply that attribute name. For elements with many such attributes, the value is a reference to a hashset containing all such attributes.</p> <h3>hashset %HTML::Tagset::isPhraseMarkup</h3>
<p>This hashset contains all phrasal-level elements.</p> <h3>hashset %HTML::Tagset::is_Possible_Strict_P_Content</h3>
<p>This hashset contains all phrasal-level elements that be content of a P element, for a strict model of HTML.</p> <h3>hashset %HTML::Tagset::isHeadElement</h3>
<p>This hashset contains all elements that elements that should be present only in the 'head' element of an HTML document.</p> <h3>hashset %HTML::Tagset::isList</h3>
<p>This hashset contains all elements that can contain &quot;li&quot; elements.</p> <h3>hashset %HTML::Tagset::isTableElement</h3>
<p>This hashset contains all elements that are to be found only in/under a &quot;table&quot; element.</p> <h3>hashset %HTML::Tagset::isFormElement</h3>
<p>This hashset contains all elements that are to be found only in/under a &quot;form&quot; element.</p> <h3>hashset %HTML::Tagset::isBodyElement</h3>
<p>This hashset contains all elements that are to be found only in/under the &quot;body&quot; element of an HTML document.</p> <h3>hashset %HTML::Tagset::isHeadOrBodyElement</h3>
<p>This hashset includes all elements that I notice can fall either in the head or in the body.</p> <h3>hashset %HTML::Tagset::isKnown</h3>
<p>This hashset lists all known HTML elements.</p> <h3>hashset %HTML::Tagset::canTighten</h3>
<p>This hashset lists elements that might have ignorable whitespace as children or siblings.</p> <h3>array @HTML::Tagset::p_closure_barriers</h3>
<p>This array has a meaning that I have only seen a need for in &quot;HTML::TreeBuilder&quot;, but I include it here on the off chance that someone might find it of use:</p>
<p>When we see a &quot;&lt;p&gt;&quot; token, we go lookup up the lineage for a p element we might have to minimize. At first sight, we might say that if there's a p anywhere in the lineage of this new p, it should be closed. But that's wrong. Consider this document:</p>

<pre>  &lt;html&gt;
    &lt;head&gt;
      &lt;title&gt;foo&lt;/title&gt;
    &lt;/head&gt;
    &lt;body&gt;
      &lt;p&gt;foo
        &lt;table&gt;
          &lt;tr&gt;
            &lt;td&gt;
               foo
               &lt;p&gt;bar
            &lt;/td&gt;
          &lt;/tr&gt;
        &lt;/table&gt;
      &lt;/p&gt;
    &lt;/body&gt;
  &lt;/html&gt;
</pre>
<p>The second p is quite legally inside a much higher p.</p>
<p>My formalization of the reason why this is legal, but this:</p>

<pre>  &lt;p&gt;foo&lt;p&gt;bar&lt;/p&gt;&lt;/p&gt;
</pre>
<p>isn't, is that something about the table constitutes a &quot;barrier&quot; to the application of the rule about what p must minimize.</p>
<p>So @HTML::Tagset::p_closure_barriers is the list of all such barrier-tags.</p> <h3>hashset %isCDATA_Parent</h3>
<p>This hashset includes all elements whose content is CDATA.</p> <h2>CAVEATS</h2>
<p>You may find it useful to alter the behavior of modules (like &quot;HTML::Element&quot; or &quot;HTML::TreeBuilder&quot;) that use &quot;HTML::Tagset&quot;'s data tables by altering the data tables themselves. You are welcome to try, but be careful; and be aware that different modules may or may react differently to the data tables being changed.</p>
<p>Note that it may be inappropriate to use these tables for <i>producing</i> HTML -- for example, %isHeadOrBodyElement lists the tagnames for all elements that can appear either in the head or in the body, such as &quot;script&quot;. That doesn't mean that I am saying your code that produces HTML should feel free to put script elements in either place! If you are producing programs that spit out HTML, you should be <i>intimately</i> familiar with the DTDs for HTML or XHTML (available at &quot;http://www.w3.org/&quot;), and you should slavishly obey them, not the data tables in this document.</p> <h2>SEE ALSO</h2>
<p>HTML::Element, HTML::TreeBuilder, HTML::LinkExtor</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 1995-2000 Gisle Aas.</p>
<p>Copyright 2000-2005 Sean M. Burke.</p>
<p>Copyright 2005-2024 Andy Lester.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Most of the code/data in this module was adapted from code written by Gisle Aas for &quot;HTML::Element&quot;, &quot;HTML::TreeBuilder&quot;, and &quot;HTML::LinkExtor&quot;. Then it was maintained by Sean M. Burke.</p> <h2>AUTHOR</h2>
<p>Current maintainer: Andy Lester, &quot;&lt;andy at petdance.com&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-html-tagset at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=HTML-Tagset&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p>

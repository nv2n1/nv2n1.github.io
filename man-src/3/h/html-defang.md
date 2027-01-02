---
title: "HTML::Defang(3)"
name: "html-defang"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-defang/"
description: "HTML::Defang – Cleans HTML as well as CSS of scripting and other executable contents, and neutralises XSS attacks."
---

<p>HTML::Defang – Cleans HTML as well as CSS of scripting and other executable contents, and neutralises XSS attacks.</p> <h2>SYNOPSIS</h2>
<pre><code>  my $InputHtml = "&lt;html&gt;&lt;body&gt;&lt;/body&gt;&lt;/html&gt;";
  my $Defang = HTML::Defang-&gt;new(
    context =&gt; $Self,
    fix_mismatched_tags =&gt; 1,
    tags_to_callback =&gt; [ br embed img ],
    tags_callback =&gt; \&amp;DefangTagsCallback,
    url_callback =&gt; \&amp;DefangUrlCallback,
    css_callback =&gt; \&amp;DefangCssCallback,
    attribs_to_callback =&gt; [ qw(border src) ],
    attribs_callback =&gt; \&amp;DefangAttribsCallback,
    content_callback =&gt; \&amp;ContentCallback,
  );
  my $SanitizedHtml = $Defang-&gt;defang($InputHtml);
  # Callback for custom handling specific HTML tags  
  sub DefangTagsCallback {
    my ($Self, $Defang, $OpenAngle, $lcTag, $IsEndTag, $AttributeHash, $CloseAngle, $HtmlR, $OutR) = @_;
    # Explicitly defang this tag, eventhough safe
    return DEFANG_ALWAYS if $lcTag eq 'br';
    # Explicitly whitelist this tag, eventhough unsafe
    return DEFANG_NONE if $lcTag eq 'embed';
    # I am not sure what to do with this tag, so process as HTML::Defang normally would
    return DEFANG_DEFAULT if $lcTag eq 'img';
  }
  # Callback for custom handling URLs in HTML attributes as well as style tag/attribute declarations
  sub DefangUrlCallback {
    my ($Self, $Defang, $lcTag, $lcAttrKey, $AttrValR, $AttributeHash, $HtmlR) = @_;
    # Explicitly allow this URL in tag attributes or stylesheets
    return DEFANG_NONE if $$AttrValR =~ /safesite.com/i;
    # Explicitly defang this URL in tag attributes or stylesheets
    return DEFANG_ALWAYS if $$AttrValR =~ /evilsite.com/i;
  }
  # Callback for custom handling style tags/attributes
  sub DefangCssCallback {
    my ($Self, $Defang, $Selectors, $SelectorRules, $Tag, $IsAttr) = @_;
    my $i = 0;
    foreach (@$Selectors) {
      my $SelectorRule = $$SelectorRules[$i];
      foreach my $KeyValueRules (@$SelectorRule) {
        foreach my $KeyValueRule (@$KeyValueRules) {
          my ($Key, $Value) = @$KeyValueRule;
          # Comment out any '!important' directive
          $$KeyValueRule[2] = DEFANG_ALWAYS if $Value =~ '!important';
          # Comment out any 'position=fixed;' declaration
          $$KeyValueRule[2] = DEFANG_ALWAYS if $Key =~ 'position' &amp;&amp; $Value =~ 'fixed';
        }
      }
      $i++;
    }
  }
  # Callback for custom handling HTML tag attributes
  sub DefangAttribsCallback {
    my ($Self, $Defang, $lcTag, $lcAttrKey, $AttrValR, $HtmlR) = @_;
    # Change all 'border' attribute values to zero.
    $$AttrValR = '0' if $lcAttrKey eq 'border';
    # Defang all 'src' attributes
    return DEFANG_ALWAYS if $lcAttrKey eq 'src';
    return DEFANG_NONE;
  }
  # Callback for all content between tags (except &lt;style&gt;, &lt;script&gt;, etc)
  sub DefangContentCallback {
    my ($Self, $Defang, $ContentR) = @_;
    $$ContentR =~ s/remove this content//;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module accepts an input HTML and/or CSS string and removes any executable code including scripting, embedded objects, applets, etc., and neutralises any XSS attacks. A whitelist based approach is used which means only HTML known to be safe is allowed through.</p>
<p>HTML::Defang uses a custom html tag parser. The parser has been designed and tested to work with nasty real world html and to try and emulate as close as possible what browsers actually do with strange looking constructs. The test suite has been built based on examples from a range of sources such as http://ha.ckers.org/xss.html and http://imfo.ru/csstest/css_hacks/import.php to ensure that as many as possible XSS attack scenarios have been dealt with.</p>
<p>HTML::Defang can make callbacks to client code when it encounters the following:</p>
<ul> <li>When a specified tag is parsed</li> <li>When a specified attribute is parsed</li> <li>When a URL is parsed as part of an HTML attribute, or CSS property value.</li> <li>When style data is parsed, as part of an HTML style attribute, or as part of an HTML &lt;style&gt; tag.</li>
</ul>
<p>The callbacks include details about the current tag/attribute that is being parsed, and also gives a scalar reference to the input HTML. Querying <b>pos()</b> on the input HTML should indicate where the module is with parsing. This gives the client code flexibility in working with HTML::Defang.</p>
<p>HTML::Defang can defang whole tags, any attribute in a tag, any URL that appear as an attribute or style property, or any CSS declaration in a declaration block in a style rule. This helps to precisely block the most specific unwanted elements in the contents(for example, block just an offending attribute instead of the whole tag), while retaining any safe HTML/CSS.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt><i>HTML::Defang-&gt;new(%Options)</i></dt> 
<dd>Constructs a new HTML::Defang object. The following options are supported:</dd>
</dl> <dl> 
<dt><b>Options</b></dt> 

</dl> <dl> 
<dt><b>tags_to_callback</b></dt> 
<dd>Array reference of tags for which a call back should be made. If a tag in this array is parsed, the subroutine <b>tags_callback()</b> is invoked.</dd> 
<dt><b>attribs_to_callback</b></dt> 
<dd>Array reference of tag attributes for which a call back should be made. If an attribute in this array is parsed, the subroutine <b>attribs_callback()</b> is invoked.</dd> 
<dt><b>tags_callback</b></dt> 
<dd>Subroutine reference to be invoked when a tag listed in @$tags_to_callback is parsed.</dd> 
<dt><b>attribs_callback</b></dt> 
<dd>Subroutine reference to be invoked when an attribute listed in @$attribs_to_callback is parsed.</dd> 
<dt><b>url_callback</b></dt> 
<dd>Subroutine reference to be invoked when a URL is detected in an HTML tag attribute or a CSS property.</dd> 
<dt><b>css_callback</b></dt> 
<dd>Subroutine reference to be invoked when CSS data is found either as the contents of a 'style' attribute in an HTML tag, or as the contents of a &lt;style&gt; HTML tag.</dd> 
<dt><b>content_callback</b></dt> 
<dd>Subroutine reference to be invoked when standard content between HTML tags in found.</dd> 
<dt><b>fix_mismatched_tags</b></dt> 
<dd>This property, if set, fixes mismatched tags in the HTML input. By default, tags present in the default %mismatched_tags_to_fix hash are fixed. This set of tags can be overridden by passing in an array reference $mismatched_tags_to_fix to the constructor. Any opened tags in the set are automatically closed if no corresponding closing tag is found. If an unbalanced closing tag is found, that is commented out.</dd> 
<dt><b>mismatched_tags_to_fix</b></dt> 
<dd>Array reference of tags for which the code would check for matching opening and closing tags. See the property $fix_mismatched_tags.</dd> 
<dt><b>context</b></dt> 
<dd>You can pass an arbitrary scalar as a 'context' value that's then passed as the first parameter to all callback functions. Most commonly this is something like '$Self'</dd> 
<dt><b>allow_double_defang</b></dt> 
<dd>If this is true, then tag names and attribute names which already begin with the defang string (&quot;defang_&quot; by default) will have an additional copy of the defang string prepended if they are flagged to be defanged by the return value of a callback, or if the tag or attribute name is unknown. <p>The default is to assume that tag names and attribute names beginning with the defang string are already made safe, and need no further modification, even if they are flagged to be defanged by the return value of a callback. Any tag or attribute modifications made directly by a callback are still performed.</p> </dd> 
<dt><b>delete_defang_content</b></dt> 
<dd>Normally defanged tags are turned into comments and prefixed by defang_, and defanged styles are surrounded by /* ... */. If this is set to true, then defanged content is deleted instead</dd> 
<dt><b>Debug</b></dt> 
<dd>If set, prints debugging output.</dd>
</dl>  
<dl> 
<dt><i>HTML::Defang-&gt;new_bodyonly(%Options)</i></dt> 
<dd>Constructs a new HTML::Defang object that has the following implicit options</dd>
</dl> <dl> 
<dt><b>fix_mismatched_tags = 1</b></dt> 
 
<dt><b>delete_defang_content = 1</b></dt> 
 
<dt><b>tags_to_callback = [ qw(html head link body meta title bgsound) ]</b></dt> 
 
<dt><b>tags_callback = { ... remove all above tags and related content ... }</b></dt> 
 
<dt><b>url_callback = { ... explicity DEFANG_NONE to leave everything alone ... }</b></dt> 

</dl> <p>Basically this is a easy way to remove all html boiler plate content and return only the html body content.</p> <h2>CALLBACK METHODS</h2>
<dl> 
<dt><b>COMMON PARAMETERS</b></dt> 
<dd>A number of the callbacks share the same parameters. These common parameters are documented here. Certain variables may have specific meanings in certain callbacks, so be sure to check the documentation for that method first before referring this section.</dd>
</dl> <dl> 
<dt><i>$context</i><i></i></dt> 
<dd>You can pass an arbitrary scalar as a 'context' value that's then passed as the first parameter to all callback functions. Most commonly this is something like '$Self'</dd> 
<dt><i>$Defang</i><i></i></dt> 
<dd>Current HTML::Defang instance</dd> 
<dt><i>$OpenAngle</i><i></i></dt> 
<dd>Opening angle(&lt;) sign of the current tag.</dd> 
<dt><i>$lcTag</i><i></i></dt> 
<dd>Lower case version of the HTML tag that is currently being parsed.</dd> 
<dt><i>$IsEndTag</i><i></i></dt> 
<dd>Has the value '/' if the current tag is a closing tag.</dd> 
<dt><i>$AttributeHash</i><i></i></dt> 
<dd>A reference to a hash containing the attributes of the current tag and their values. Each value is a scalar reference to the value, rather than just a scalar value. You can add attributes (remember to make it a scalar ref, eg $AttributeHash{&quot;newattr&quot;} = \&quot;newval&quot;), delete attributes, or modify attribute values in this hash, and any changes you make will be incorporated into the output HTML stream. <p>The attribute values will have any entity references decoded before being passed to you, and any unsafe values we be re-encoded back into the HTML stream.</p> <p>So for instance, the tag:</p>  <pre>  &lt;div title=&quot;&amp;lt;&amp;quot;Hi there &amp;#x003C;&quot;&gt;
    </pre> <p>Will have the attribute hash:</p>  <pre>  { title =&gt; \q[&lt;&quot;Hi there &lt;] }
    </pre> <p>And will be turned back into the HTML on output:</p>  <pre>  &lt;div title=&quot;&amp;lt;&amp;quot;Hi there &amp;lt;&quot;&gt;
    </pre> </dd> 
<dt><i>$CloseAngle</i><i></i></dt> 
<dd>Anything after the end of last attribute including the closing HTML angle(&gt;)</dd> 
<dt><i>$HtmlR</i><i></i></dt> 
<dd>A scalar reference to the input HTML. The input HTML is parsed using m/\G$SomeRegex/c constructs, so to continue from where HTML:Defang left, clients can use m/\G$SomeRegex/c for further processing on the input. This will resume parsing from where HTML::Defang left. One can also use the <b>pos()</b> function to determine where HTML::Defang left off. This combined with the <b>add_to_output()</b> method should give reasonable flexibility for the client to process the input.</dd> 
<dt><i>$OutR</i><i></i></dt> 
<dd>A scalar reference to the processed output HTML so far.</dd>
</dl> 
<dl> 
<dt><i>tags_callback($context, </i><i>$Defang</i><i>, </i><i>$OpenAngle</i><i>, </i><i>$lcTag</i><i>, </i><i>$IsEndTag</i><i>, </i><i>$AttributeHash</i><i>, </i><i>$CloseAngle</i><i>, </i><i>$HtmlR</i><i>, </i><i>$OutR</i><i>)</i></dt> 
<dd>If $Defang-&gt;{tags_callback} exists, and HTML::Defang has parsed a tag preset in $Defang-&gt;{tags_to_callback}, the above callback is made to the client code. The return value of this method determines whether the tag is defanged or not. More details below.</dd>
</dl> <dl> 
<dt><b>Return values</b></dt> 

</dl> <dl> 
<dt>DEFANG_NONE</dt> 
<dd>The current tag will not be defanged.</dd> 
<dt>DEFANG_ALWAYS</dt> 
<dd>The current tag will be defanged.</dd> 
<dt>DEFANG_DEFAULT</dt> 
<dd>The current tag will be processed normally by HTML:Defang as if there was no callback method specified.</dd>
</dl>  
<dl> 
<dt><i>attribs_callback($context, </i><i>$Defang</i><i>, </i><i>$lcTag</i><i>, </i><i>$lcAttrKey</i><i>, </i><i>$AttrVal</i><i>, </i><i>$HtmlR</i><i>, </i><i>$OutR</i><i>)</i></dt> 
<dd>If $Defang-&gt;{attribs_callback} exists, and HTML::Defang has parsed an attribute present in $Defang-&gt;{attribs_to_callback}, the above callback is made to the client code. The return value of this method determines whether the attribute is defanged or not. More details below.</dd>
</dl> <dl> 
<dt><b>Method parameters</b></dt> 

</dl> <dl> 
<dt><i>$lcAttrKey</i><i></i></dt> 
<dd>Lower case version of the HTML attribute that is currently being parsed.</dd> 
<dt><i>$AttrVal</i><i></i></dt> 
<dd>Reference to the HTML attribute value that is currently being parsed. <p>See $AttributeHash for details of decoding.</p> </dd>
</dl> 
<dl> 
<dt><b>Return values</b></dt> 

</dl> <dl> 
<dt>DEFANG_NONE</dt> 
<dd>The current attribute will not be defanged.</dd> 
<dt>DEFANG_ALWAYS</dt> 
<dd>The current attribute will be defanged.</dd> 
<dt>DEFANG_DEFAULT</dt> 
<dd>The current attribute will be processed normally by HTML:Defang as if there was no callback method specified.</dd>
</dl>  
<dl> 
<dt><i>url_callback($context, </i><i>$Defang</i><i>, </i><i>$lcTag</i><i>, </i><i>$lcAttrKey</i><i>, </i><i>$AttrVal</i><i>, </i><i>$AttributeHash</i><i>, </i><i>$HtmlR</i><i>, </i><i>$OutR</i><i>)</i></dt> 
<dd>If $Defang-&gt;{url_callback} exists, and HTML::Defang has parsed a URL, the above callback is made to the client code. The return value of this method determines whether the attribute containing the URL is defanged or not. URL callbacks can be made from &lt;style&gt; tags as well style attributes, in which case the particular style declaration will be commented out. More details below.</dd>
</dl> <dl> 
<dt><b>Method parameters</b></dt> 

</dl> <dl> 
<dt><i>$lcAttrKey</i><i></i></dt> 
<dd>Lower case version of the HTML attribute that is currently being parsed. However if this callback is made as a result of parsing a URL in a style attribute, $lcAttrKey will be set to the string <i>style</i>, or will be set to <i>undef</i> if this callback is made as a result of parsing a URL inside a style tag.</dd> 
<dt><i>$AttrVal</i><i></i></dt> 
<dd>Reference to the URL value that is currently being parsed.</dd> 
<dt><i>$AttributeHash</i><i></i></dt> 
<dd>A reference to a hash containing the attributes of the current tag and their values. Each value is a scalar reference to the value, rather than just a scalar value. You can add attributes (remember to make it a scalar ref, eg $AttributeHash{&quot;newattr&quot;} = \&quot;newval&quot;), delete attributes, or modify attribute values in this hash, and any changes you make will be incorporated into the output HTML stream. Will be set to <i>undef</i> if the callback is made due to URL in a &lt;style&gt; tag or attribute.</dd>
</dl> 
<dl> 
<dt><b>Return values</b></dt> 

</dl> <dl> 
<dt>DEFANG_NONE</dt> 
<dd>The current URL will not be defanged.</dd> 
<dt>DEFANG_ALWAYS</dt> 
<dd>The current URL will be defanged.</dd> 
<dt>DEFANG_DEFAULT</dt> 
<dd>The current URL will be processed normally by HTML:Defang as if there was no callback method specified.</dd>
</dl>  
<dl> 
<dt><i>css_callback($context, </i><i>$Defang</i><i>, </i><i>$Selectors</i><i>, </i><i>$SelectorRules</i><i>, </i><i>$lcTag</i><i>, </i><i>$IsAttr</i><i>, </i><i>$OutR</i><i>)</i></dt> 
<dd>If $Defang-&gt;{css_callback} exists, and HTML::Defang has parsed a &lt;style&gt; tag or style attribtue, the above callback is made to the client code. The return value of this method determines whether a particular declaration in the style rules is defanged or not. More details below.</dd>
</dl> <dl> 
<dt><b>Method parameters</b></dt> 

</dl> <dl> 
<dt><i>$Selectors</i><i></i></dt> 
<dd>Reference to an array containing the selectors in a style tag or attribute.</dd> 
<dt><i>$SelectorRules</i><i></i></dt> 
<dd>Reference to an array containing the style declaration blocks of all selectors in a style tag or attribute. Consider the below CSS:  <pre>  a { b:c; d:e}
  j { k:l; m:n}
    </pre> <p>The declaration blocks will get parsed into the following data structure:</p>  <pre>  [
    [
      [ &quot;b&quot;, &quot;c&quot;, DEFANG_DEFAULT ],
      [ &quot;d&quot;, &quot;e&quot;, DEFANG_DEFAULT ]
    ],
    [
      [ &quot;k&quot;, &quot;l&quot;, DEFANG_DEFAULT ],
      [ &quot;m&quot;, &quot;n&quot;, DEFANG_DEFAULT ]
    ]
  ]
    </pre> <p>So, generally each property:value pair in a declaration is parsed into an array of the form</p>  <pre>  [&quot;property&quot;, &quot;value&quot;, X]
    </pre> <p>where X can be DEFANG_NONE, DEFANG_ALWAYS or DEFANG_DEFAULT, and DEFANG_DEFAULT the default value. A client can manipulate this value to instruct HTML::Defang to defang this property:value pair.</p> <p>DEFANG_NONE - Do not defang</p> <p>DEFANG_ALWAYS - Defang the style:property value</p> <p>DEFANG_DEFAULT - Process this as if there is no callback specified</p> </dd> 
<dt><i>$IsAttr</i><i></i></dt> 
<dd>True if the currently processed item is a style attribute. False if the currently processed item is a style tag.</dd>
</dl>   <h2>METHODS</h2>
<dl> 
<dt><b>PUBLIC METHODS</b></dt> 

</dl> <dl> 
<dt><i>defang($InputHtml, \%Opts)</i></dt> 
<dd>Cleans up $InputHtml of any executable code including scripting, embedded objects, applets, etc., and defang any XSS attacks.</dd>
</dl> <dl> 
<dt><b>Method parameters</b></dt> 

</dl> <dl> 
<dt><i>$InputHtml</i><i></i></dt> 
<dd>The input HTML string that needs to be sanitized.</dd>
</dl>  <p>Returns the cleaned HTML. If fix_mismatched_tags is set, any tags that appear in @$mismatched_tags_to_fix that are unbalanced are automatically commented or closed.</p> <dl> 
<dt><i>add_to_output($String)</i></dt> 
<dd>Appends $String to the output after the current parsed tag ends. Can be used by client code in callback methods to add HTML text to the processed output. If the HTML text needs to be defanged, client code can safely call HTML::Defang-&gt;<b>defang()</b> recursively from within the callback.</dd>
</dl> <dl> 
<dt><b>Method parameters</b></dt> 

</dl> <dl> 
<dt><i>$String</i><i></i></dt> 
<dd>The string that is added after the current parsed tag ends.</dd>
</dl>   
<dl> 
<dt><b>INTERNAL METHODS</b></dt> 
<dd>Generally these methods never need to be called by users of the class, because they'll be called internally as the appropriate tags are encountered, but they may be useful for some users in some cases.</dd>
</dl> <dl> 
<dt><i>defang_script_tag($OutR, </i><i>$HtmlR</i><i>, </i><i>$TagOps</i><i>, </i><i>$OpenAngle</i><i>, </i><i>$IsEndTag</i><i>, </i><i>$Tag</i><i>, </i><i>$TagTrail</i><i>, </i><i>$Attributes</i><i>, </i><i>$CloseAngle</i><i>)</i></dt> 
<dd>This method is invoked when a &lt;script&gt; tag is parsed. Defangs the &lt;script&gt; opening tag, and any closing tag. Any scripting content is also commented out, so browsers don't display them. <p>Returns 1 to indicate that the &lt;script&gt; tag must be defanged.</p> </dd>
</dl> <dl> 
<dt><b>Method parameters</b></dt> 

</dl> <dl> 
<dt><i>$OutR</i><i></i></dt> 
<dd>A reference to the processed output HTML before the tag that is currently being parsed.</dd> 
<dt><i>$HtmlR</i><i></i></dt> 
<dd>A scalar reference to the input HTML.</dd> 
<dt><i>$TagOps</i><i></i></dt> 
<dd>Indicates what operation should be done on a tag. Can be undefined, integer or code reference. Undefined indicates an unknown tag to HTML::Defang, 1 indicates a known safe tag, 0 indicates a known unsafe tag, and a code reference indicates a subroutine that should be called to parse the current tag. For example, &lt;style&gt; and &lt;script&gt; tags are parsed by dedicated subroutines.</dd> 
<dt><i>$OpenAngle</i><i></i></dt> 
<dd>Opening angle(&lt;) sign of the current tag.</dd> 
<dt><i>$IsEndTag</i><i></i></dt> 
<dd>Has the value '/' if the current tag is a closing tag.</dd> 
<dt><i>$Tag</i><i></i></dt> 
<dd>The HTML tag that is currently being parsed.</dd> 
<dt><i>$TagTrail</i><i></i></dt> 
<dd>Any space after the tag, but before attributes.</dd> 
<dt><i>$Attributes</i><i></i></dt> 
<dd>A reference to an array of the attributes and their values, including any surrouding spaces. Each element of the array is added by 'push' calls like below.  <pre>  push @$Attributes, [ $AttributeName, $SpaceBeforeEquals, $EqualsAndSubsequentSpace, $QuoteChar, $AttributeValue, $QuoteChar, $SpaceAfterAtributeValue ];
    </pre> </dd> 
<dt><i>$CloseAngle</i><i></i></dt> 
<dd>Anything after the end of last attribute including the closing HTML angle(&gt;)</dd>
</dl>  
<dl> 
<dt><i>defang_style_text($Content, </i><i>$lcTag</i><i>, </i><i>$IsAttr</i><i>, </i><i>$AttributeHash</i><i>, </i><i>$HtmlR</i><i>, </i><i>$OutR</i><i>)</i></dt> 
<dd>Defang some raw css data and return the defanged content</dd>
</dl> <dl> 
<dt><b>Method parameters</b></dt> 

</dl> <dl> 
<dt><i>$Content</i><i></i></dt> 
<dd>The input style string that is defanged.</dd> 
<dt><i>$IsAttr</i><i></i></dt> 
<dd>True if $Content is from an attribute, otherwise from a &lt;style&gt; block</dd>
</dl>  
<dl> 
<dt><i>cleanup_style($StyleString)</i></dt> 
<dd>Helper function to clean up CSS data. This function directly operates on the input string without taking a copy.</dd>
</dl> <dl> 
<dt><b>Method parameters</b></dt> 

</dl> <dl> 
<dt><i>$StyleString</i><i></i></dt> 
<dd>The input style string that is cleaned.</dd>
</dl>  
<dl> 
<dt><i>defang_stylerule($SelectorsIn, </i><i>$StyleRules</i><i>, </i><i>$lcTag</i><i>, </i><i>$IsAttr</i><i>, </i><i>$AttributeHash</i><i>, </i><i>$HtmlR</i><i>, </i><i>$OutR</i><i>)</i></dt> 
<dd>Defangs style data.</dd>
</dl> <dl> 
<dt><b>Method parameters</b></dt> 

</dl> <dl> 
<dt><i>$SelectorsIn</i><i></i></dt> 
<dd>An array reference to the selectors in the style tag/attribute contents.</dd> 
<dt><i>$StyleRules</i><i></i></dt> 
<dd>An array reference to the declaration blocks in the style tag/attribute contents.</dd> 
<dt><i>$lcTag</i><i></i></dt> 
<dd>Lower case version of the HTML tag that is currently being parsed.</dd> 
<dt><i>$IsAttr</i><i></i></dt> 
<dd>Whether we are currently parsing a style attribute or style tag. $IsAttr will be true if we are currently parsing a style attribute.</dd> 
<dt><i>$HtmlR</i><i></i></dt> 
<dd>A scalar reference to the input HTML.</dd> 
<dt><i>$OutR</i><i></i></dt> 
<dd>A scalar reference to the processed output so far.</dd>
</dl>  
<dl> 
<dt><i>defang_attributes($OutR, </i><i>$HtmlR</i><i>, </i><i>$TagOps</i><i>, </i><i>$OpenAngle</i><i>, </i><i>$IsEndTag</i><i>, </i><i>$Tag</i><i>, </i><i>$TagTrail</i><i>, </i><i>$Attributes</i><i>, </i><i>$CloseAngle</i><i>)</i></dt> 
<dd>Defangs attributes, defangs tags, does tag, attrib, css and url callbacks.</dd>
</dl> <dl> 
<dt><b>Method parameters</b></dt> 
<dd>For a description of the method parameters, see documentation of <b>defang_script_tag()</b> method</dd>
</dl> 
<dl> 
<dt><i>cleanup_attribute($AttributeString)</i></dt> 
<dd>Helper function to cleanup attributes</dd>
</dl> <dl> 
<dt><b>Method parameters</b></dt> 

</dl> <dl> 
<dt><i>$AttributeString</i><i></i></dt> 
<dd>The value of the attribute.</dd>
</dl>    <h2>SEE ALSO</h2>
<p>&lt;http://mailtools.anomy.net/&gt;, &lt;http://htmlcleaner.sourceforge.net/&gt;, <i>HTML::StripScripts</i>, <i>HTML::Detoxifier</i>, <i>HTML::Sanitizer</i>, <i>HTML::Scrubber</i></p> <h2>AUTHOR</h2>
<p>Kurian Jose Aerthail &lt;cpan@kurianja.fastmail.fm&gt;. Thanks to Rob Mueller &lt;cpan@robm.fastmail.fm&gt; for initial code, guidance and support and bug fixes.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2003-2013 by FastMail Pty Ltd</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

---
title: "CSS::DOM(3)"
name: "css-dom"
section: "3"
letter: "c"
url: "/docs/linux/man/3-css-dom/"
description: "CSS::DOM – Document Object Model for Cascading Style Sheets"
---

<p>CSS::DOM – Document Object Model for Cascading Style Sheets</p> <h2>VERSION</h2>
<p>Version 0.17</p>
<p>This is an alpha version. The API is still subject to change. Many features have not been implemented yet (but patches would be welcome :-).</p>
<p>The interface for feeding CSS code to CSS::DOM changed incompatibly in version 0.03.</p> <h2>SYNOPSIS</h2>
<pre><code>  use CSS::DOM;
  my $sheet = CSS::DOM::parse( $css_source );
  use CSS::DOM::Style;
  my $style = CSS::DOM::Style::parse(
      'background: red; font-size: large'
  );
  my $other_sheet = new CSS::DOM; # empty
  $other_sheet-&gt;insertRule(
     'a{ text-decoration: none }',
      $other_sheet-&gt;cssRules-&gt;length,
  );
  # etc.
  
  # access DOM properties
  $other_sheet-&gt;cssRules-&gt;[0]-&gt;selectorText('p'); # change it
  $style-&gt;fontSize;          # returns 'large'
  $style-&gt;fontSize('small'); # change it</code></pre><h2>DESCRIPTION</h2>
<p>This set of modules provides the CSS-specific interfaces described in the W3C DOM recommendation.</p>
<p>The CSS::DOM class itself implements the StyleSheet and CSSStyleSheet DOM interfaces.</p>
<p>This set of modules has two modes:</p>
<dl> 
<dt>1.</dt> 
<dd>It can validate property values, ignoring those that are invalid (just like a real web browser), and support shorthand properties. This means you can set font to '13px/15px My Font' and have the font-size, line-height, and font-family properties (among others) set automatically. Also, &quot;color: green; color: kakariki&quot; will assign 'green' to the color property, 'kakariki' not being a recognised color value.</dd> 
<dt>2.</dt> 
<dd>It can blithely accept all property assignments as being valid. In the case of &quot;color: green; color: kakariki&quot;, 'kakariki' will be assigned, since it overrides the previous assignment.</dd>
</dl>
<p>These two modes are controlled by the &quot;property_parser&quot; option to the constructors.</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>CSS::DOM::parse( $string )</dt> 
<dd>This method parses the $string and returns a style sheet object. If you just have a CSS style declaration, e.g., from an HTML &quot;style&quot; attribute, see &quot;parse&quot; in CSS::DOM::Style.</dd> 
<dt>new CSS::DOM</dt> 
<dd>Creates a new, empty style sheet object. Use this only if you plan to build the style sheet piece by piece, instead of parsing a block of CSS code.</dd>
</dl>
<p>You can pass named arguments to both of those. &quot;parse&quot; accepts all of them; &quot;new&quot; understands only the first two, &quot;property_parser&quot; and &quot;url_fetcher&quot;.</p>
<dl> 
<dt>property_parser</dt> 
<dd>Set this to a PropertyParser object to specify which properties are supported and how they are parsed. <p>If this option is not specified or is set to &quot;undef&quot;, all property values are treated as valid.</p> <p>See CSS::DOM::PropertyParser for more details.</p> </dd> 
<dt>url_fetcher</dt> 
<dd>This has to be a code ref that returns the contents of the style sheet at the URL passed as the sole argument. E.g.,  <pre>  # Disclaimer: This does not work with relative URLs.
  use LWP::Simple;
  use CSS::DOM;
  $css = '@import &quot;file.css&quot;; /* other stuff ... ';
  $ss = CSS::DOM::parse $css, url_fetcher =&gt; sub { get shift };
  $ss-&gt;cssRules-&gt;[0]-&gt;styleSheet; # returns a style sheet object
                                  # corresponding to file.css
    </pre> <p>The subroutine can choose to return &quot;undef&quot; or an empty list, in which case the @import rule's &quot;styleSheet&quot; method will return null (empty list or &quot;undef&quot;), as it would if no &quot;url_fetcher&quot; were specified.</p> <p>It can also return named items after the CSS code, like this:</p>  <pre>  return $css_code, decode =&gt; 1, encoding_hint =&gt; 'iso-8859-1';
    </pre> <p>These correspond to the next two items:</p> </dd> 
<dt>decode</dt> 
<dd>If this is specified and set to a true value, then CSS::DOM will treat the CSS code as a string of bytes, and try to decode it based on @charset rules and byte order marks. <p>By default it assumes that it is already in Unicode (i.e., decoded).</p> </dd> 
<dt>encoding_hint</dt> 
<dd>Use this to provide a hint as to what the encoding might be. <p>If this is specified, and &quot;decode&quot; is not, then &quot;decode =&gt; 1&quot; is assumed.</p> </dd>
</dl> <h2>STYLE SHEET ENCODING</h2>
<p>See the options above. This section explains how and when you <i>should</i> use those options.</p>
<p>According to the CSS spec, any encoding specified in the 'charset' field on an HTTP Content-Type header, or the equivalent in other protocols, takes precedence. In such a case, since CSS::DOM doesn't deal with HTTP, you have to decode it yourself.</p>
<p>Otherwise, you should use &quot;decode =&gt; 1&quot; to instruct CSS::DOM to use byte order marks or @charset rules.</p>
<p>If neither of those is present, then encoding data in the referencing document (e.g., &lt;link charset=&quot;...&quot;&gt; or an HTML document's own encoding), if available/applicable, should be used. In this case, you should use the &quot;encoding_hint&quot; option, so that CSS::DOM has something to fall back to.</p>
<p>If you use &quot;decode =&gt; 1&quot; with no encoding hint, and no BOM or @charset is to be found, UTF-8 is assumed.</p> <h2>SYNTAX ERRORS</h2>
<p>The two constructors above, and also &quot;CSS::DOM::Style::parse&quot;, set $@ to the empty string upon success. If they encounter a syntax error, they set $@ to the error and return an object that represents whatever was parsed up to that point.</p>
<p>Other methods that parse CSS code might die on encountering syntax errors, and should usually be wrapped in an &quot;eval&quot;.</p>
<p>The parser follows the 'future-compatible' syntax described in the CSS 2.1 specification, and also the spec's rules for handling parsing errors. Anything not handled by those two is a syntax error.</p>
<p>In other words, a syntax error is one of the following:</p>
<ul> <li>An unexpected closing bracket, as in these examples  <pre>  a { text-decoration: none )
  *[name=~'foo'} {}
  #thing { clip: rect( ]
    </pre> </li> <li>An HTML comment delimiter within a rule; e.g.,  <pre>  a { text-decoration : none &lt;!-- /* Oops! */ }
  &lt;!-- /*ok*/ @media --&gt; /* bad! */ print { }
    </pre> </li> <li>An extra &quot;@&quot; keyword or semicolon where it doesn't belong; e.g.,  <pre>  @media @print { .... }
  @import &quot;file.css&quot; @print;
  td, @page { ... }
  #tabbar td; #tab1 { }
    </pre> </li>
</ul> <h2>OBJECT METHODS</h2> <h3>Attributes</h3>
<dl> 
<dt>type</dt> 
<dd>Returns the string 'text/css'.</dd> 
<dt>disabled</dt> 
<dd>Allows one to specify whether the style sheet is used. (This attribute is not actually used yet by CSS::DOM.) You can set it by passing an argument.</dd> 
<dt>ownerNode</dt> 
<dd>Returns the node that 'owns' this style sheet.</dd> 
<dt>parentStyleSheet</dt> 
<dd>If the style sheet belongs to an '@import' rule, this returns the style sheet containing that rule. Otherwise it returns an empty list.</dd> 
<dt>href</dt> 
<dd>Returns the style sheet's URI, if applicable.</dd> 
<dt>title</dt> 
<dd>Returns the value of the owner node's title attribute.</dd> 
<dt>media</dt> 
<dd>Returns the MediaList associated with the style sheet (or a plain list in list context). This defaults to an empty list. You can pass a comma-delimited string to the MediaList's &quot;mediaText&quot; method to initialise it. <p>(The medium information is not actually used [yet] by CSS::DOM, but you can put it there.)</p> </dd> 
<dt>ownerRule</dt> 
<dd>If this style sheet was created by an @import rule, this returns the rule; otherwise it returns an empty list (or undef in scalar context).</dd> 
<dt>cssRules</dt> 
<dd>In scalar context, this returns a CSS::DOM::RuleList object (simply a blessed array reference) of CSS::DOM::Rule objects. In list context it returns a list.</dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>insertRule ( $css_code, $index )</dt> 
<dd>Parses the rule contained in the $css_code, inserting it in the style sheet's list of rules at the given $index.</dd> 
<dt>deleteRule ( $index )</dt> 
<dd>Deletes the rule at the given $index.</dd> 
<dt>hasFeature ( $feature, $version )</dt> 
<dd>You can call this either as an object or class method. <p>This is actually supposed to be a method of the 'DOMImplementation' object. (See, for instance, HTML::DOM::Interface's method of the same name, which delegates to this one.) This returns a boolean indicating whether a particular DOM module is implemented. Right now it returns true only for the 'CSS2' and 'StyleSheets' features (version '2.0').</p> </dd>
</dl> <h3>Non-DOM Methods</h3>
<dl> 
<dt>set_ownerNode</dt> 
<dd>This allows you to set the value of &quot;ownerNode&quot;. Passing an argument to &quot;ownerNode&quot; does nothing, because it is supposed to be read-only. But you have to be able to set it somehow, so that's why this method is here. <p>The style sheet will hold a weak reference to the object passed to this method.</p> </dd> 
<dt>set_href</dt> 
<dd>Like &quot;set_ownerNode&quot;, but for &quot;href&quot;.</dd> 
<dt>property_parser</dt> 
 
<dt>url_fetcher</dt> 
<dd>These two both return what was passed to the constructor. The second one, &quot;url_fetcher&quot; also allows an assignment, but this is not propagated to sub-rules and is intended mainly for internal use.</dd>
</dl> <h2>FUNCTIONS</h2>
<dl> 
<dt>CSS::DOM::parse</dt> 
<dd>See &quot;CONSTRUCTORS&quot;, above.</dd> 
<dt>CSS::DOM::compute_style( %options )</dt> 
<dd><b>Warning:</b> This is still highly experimental and crawling with bugs. <p>This computes the style for a given HTML element. It does not yet calculate actual measurements (e.g., converting percentages to pixels), but simply applies the cascading rules and selectors. Pseudo-classes are not yet supported (but pseudo-elements are).</p> <p>The precedence rules for normal vs important declarations in the CSS 2 specification are used. (CSS 2.1 is unclear.) The precedence is as follows, from lowest to highest:</p>  <pre> user agent normal declarations
 user normal declarations
 author normal     &quot;
 user agent !important declarations
 author !important &quot;
 user      &quot;       &quot;
    </pre> <p>The %options are as follows. They are all optional except for &quot;element&quot;.</p> </dd>
</dl> <dl> 
<dt>ua_sheet</dt> 
<dd>The user agent style sheet</dd> 
<dt>user_sheet</dt> 
<dd>The user style sheet</dd> 
<dt>author_sheets</dt> 
<dd>Array ref of style sheets that the HTML document defines or links to.</dd> 
<dt>element</dt> 
<dd>The element, as an HTML::DOM::Element object.</dd> 
<dt>pseudo</dt> 
<dd>The pseudo-element (e.g., 'first-line'). This can be specified with no colons (the way Opera requires it) or with one or two colons (the way Firefox requires it).</dd> 
<dt>medium</dt> 
 
<dt>height</dt> 
 
<dt>width</dt> 
 
<dt>ppi</dt> 
<dd>(To be implemented)</dd>
</dl> <p>The</p> <h2>CLASSES AND DOM INTERFACES</h2>
<p>Here are the inheritance hierarchy of CSS::DOM's various classes and the DOM interfaces those classes implement. For brevity's sake, a simple '::' at the beginning of a class name in the left column is used for 'CSS::DOM::'. Items in brackets do not exist yet. (See also CSS::DOM::Interface for a machine-readable list of standard methods.)</p>

<pre>  Class Inheritance Hierarchy  Interfaces
  ---------------------------  ----------
  
  CSS::DOM                     StyleSheet, CSSStyleSheet
  ::Array
      ::MediaList              MediaList
      ::StyleSheetList         StyleSheetList
      ::RuleList               CSSRuleList
  ::Rule                       CSSRule, CSSUnknownRule
      ::Rule::Style            CSSStyleRule
      ::Rule::Media            CSSMediaRule
      ::Rule::FontFace         CSSFontFaceRule
      ::Rule::Page             CSSPageRule
      ::Rule::Import           CSSImportRule
      ::Rule::Charset          CSSCharsetRule
  ::Style                      CSSStyleDeclaration, CSS2Properties
  ::Value                      CSSValue
  ::Value::Primitive           CSSPrimitiveValue, RGBColor, Rect
  ::Value::List                CSSValueList
 [::Counter                    Counter]
</pre>
<p>CSS::DOM does not implement the following interfaces (see HTML::DOM for these):</p>

<pre>  LinkStyle
  DocumentStyle
  ViewCSS
  DocumentCSS
  DOMImplementationCSS
  ElementCSSInlineStyle
</pre> <h2>IMPLEMENTATION NOTES</h2>
<ul> <li>Attributes of objects are accessed via methods of the same name. When the method is invoked, the current value is returned. If an argument is supplied, the attribute is set (unless it is read-only) and its old value returned.</li> <li>Where the DOM spec. says to use null, undef or an empty list is used.</li> <li>Instead of UTF-16 strings, CSS::DOM uses Perl's Unicode strings.</li> <li>Each method that the specification says returns an array-like object (e.g., a RuleList) will return such an object in scalar context, or a simple list in list context. You can use the object as an array ref in addition to calling its &quot;item&quot; and &quot;length&quot; methods.</li>
</ul> <h2>PREREQUISITES</h2>
<p>perl 5.8.2 or higher</p>
<p>Exporter 5.57 or later</p>
<p>Encode 2.10 or higher</p>
<p>Clone 0.09 or higher</p> <h2>BUGS</h2>
<p>The parser has not been updated to conform to the April 2009 revision of the CSS 2.1 candidate recommendation. Specifically, unexpected closing brackets are not ignored, but cause syntax errors; and @media rules containing unrecognised statements are themselves currently treated as unrecognised (the unrecognised inner statements should be ignored, rendering the outer @media rule itself valid).</p>
<p>If you create a custom property parser that defines 'list-style-type' to include multiple tokens, then counters will become &quot;CSS_CUSTOM&quot; CSSValue objects instead of &quot;CSS_COUNTER&quot; CSSPrimitiveValue objects.</p>
<p>If you change a property parser's property definitions such that a primitive value becomes a list, or vice versa, and then try to modify the &quot;cssText&quot; property of an existing value object belonging to that property, things will go awry.</p>
<p>Whitespace and comments are sometimes preserved in serialised CSS and sometimes not. Expect inconsistency.</p>
<p>To report bugs, please e-mail the author.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Ville Skyttä, Nicholas Bamber and Gregor Herrmann for their contributions.</p> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>Copyright (C) 2007-18 Father Chrysostomos &lt;sprout [at] cpan [dot] org&gt;</p>
<p>This program is free software; you may redistribute it and/or modify it under the same terms as perl. The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p>All the classes listed above under &quot;CLASSES AND DOM INTERFACES&quot;.</p>
<p>CSS::SAC, CSS.pm and HTML::DOM</p>
<p>The DOM Level 2 Style specification at &lt;http://www.w3.org/TR/DOM-Level-2-Style&gt;</p>
<p>The CSS 2.1 specification at &lt;http://www.w3.org/TR/CSS21/&gt;</p>

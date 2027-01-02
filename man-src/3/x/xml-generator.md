---
title: "XML::Generator(3)"
name: "xml-generator"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-generator/"
description: "XML::Generator – Perl extension for generating XML"
---

<p>XML::Generator – Perl extension for generating XML</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::Generator ':pretty';
  print foo(bar({ baz =&gt; 3 }, bam()),
            bar([ 'qux' =&gt; 'http://qux.com/' ],
                  "Hey there, world"));
  # OR
  require XML::Generator;
  my $X = XML::Generator-&gt;new(':pretty');
  print $X-&gt;foo($X-&gt;bar({ baz =&gt; 3 }, $X-&gt;bam()),
                $X-&gt;bar([ 'qux' =&gt; 'http://qux.com/' ],
                          "Hey there, world"));</code></pre><p>Either of the above yield:</p><pre><code>   &lt;foo xmlns:qux="http://qux.com/"&gt;
     &lt;bar baz="3"&gt;
       &lt;bam /&gt;
     &lt;/bar&gt;
     &lt;qux:bar&gt;Hey there, world&lt;/qux:bar&gt;
   &lt;/foo&gt;</code></pre><h2>DESCRIPTION</h2>
<p>In general, once you have an XML::Generator object, you then simply call methods on that object named for each XML tag you wish to generate.</p>
<p>XML::Generator can also arrange for undefined subroutines in the caller's package to generate the corresponding XML, by exporting an &quot;AUTOLOAD&quot; subroutine to your package. Just supply an ':import' argument to your &quot;use XML::Generator;&quot; call. If you already have an &quot;AUTOLOAD&quot; defined then XML::Generator can be configured to cooperate with it. See &quot;STACKABLE AUTOLOADs&quot;.</p>
<p>Say you want to generate this XML:</p>

<pre>   &lt;person&gt;
     &lt;name&gt;Bob&lt;/name&gt;
     &lt;age&gt;34&lt;/age&gt;
     &lt;job&gt;Accountant&lt;/job&gt;
   &lt;/person&gt;
</pre>
<p>Here's a snippet of code that does the job, complete with pretty printing:</p>

<pre>   use XML::Generator;
   my $gen = XML::Generator-&gt;new(':pretty');
   print $gen-&gt;person(
            $gen-&gt;name(&quot;Bob&quot;),
            $gen-&gt;age(34),
            $gen-&gt;job(&quot;Accountant&quot;)
         );
</pre>
<p>The only problem with this is if you want to use a tag name that Perl's lexer won't understand as a method name, such as &quot;shoe-size&quot;. Fortunately, since you can store the name of a method in a variable, there's a simple work-around:</p>

<pre>   my $shoe_size = &quot;shoe-size&quot;;
   $xml = $gen-&gt;$shoe_size(&quot;12 1/2&quot;);
</pre>
<p>Which correctly generates:</p>

<pre>   &lt;shoe-size&gt;12 1/2&lt;/shoe-size&gt;
</pre>
<p>You can use a hash ref as the first parameter if the tag should include atributes. Normally this means that the order of the attributes will be unpredictable, but if you have the Tie::IxHash module, you can use it to get the order you want, like this:</p>

<pre>  use Tie::IxHash;
  tie my %attr, 'Tie::IxHash';
  %attr = (name =&gt; 'Bob', 
           age  =&gt; 34,
           job  =&gt; 'Accountant',
    'shoe-size' =&gt; '12 1/2');
  print $gen-&gt;person(\%attr);
</pre>
<p>This produces</p>

<pre>  &lt;person name=&quot;Bob&quot; age=&quot;34&quot; job=&quot;Accountant&quot; shoe-size=&quot;12 1/2&quot; /&gt;
</pre>
<p>An array ref can also be supplied as the first argument to indicate a namespace for the element and the attributes.</p>
<p>If there is one element in the array, it is considered the URI of the default namespace, and the tag will have an xmlns=&quot;URI&quot; attribute added automatically. If there are two elements, the first should be the tag prefix to use for the namespace and the second element should be the URI. In this case, the prefix will be used for the tag and an xmlns:PREFIX attribute will be automatically added. Prior to version 0.99, this prefix was also automatically added to each attribute name. Now, the default behavior is to leave the attributes alone (although you may always explicitly add a prefix to an attribute name). If the prior behavior is desired, use the constructor option &quot;qualified_attributes&quot;.</p>
<p>If you specify more than two elements, then each pair should correspond to a tag prefix and the corresponding URL. An xmlns:PREFIX attribute will be added for each pair, and the prefix from the first such pair will be used as the tag's namespace. If you wish to specify a default namespace, use '#default' for the prefix. If the default namespace is first, then the tag will use the default namespace itself.</p>
<p>If you want to specify a namespace as well as attributes, you can make the second argument a hash ref. If you do it the other way around, the array ref will simply get stringified and included as part of the content of the tag.</p>
<p>Here's an example to show how the attribute and namespace parameters work:</p>

<pre>   $xml = $gen-&gt;account(
            $gen-&gt;open(['transaction'], 2000),
            $gen-&gt;deposit(['transaction'], { date =&gt; '1999.04.03'}, 1500)
          );
</pre>
<p>This generates:</p>

<pre>   &lt;account&gt;
     &lt;open xmlns=&quot;transaction&quot;&gt;2000&lt;/open&gt;
     &lt;deposit xmlns=&quot;transaction&quot; date=&quot;1999.04.03&quot;&gt;1500&lt;/deposit&gt;
   &lt;/account&gt;
</pre>
<p>Because default namespaces inherit, XML::Generator takes care to output the xmlns=&quot;URI&quot; attribute as few times as strictly necessary. For example,</p>

<pre>   $xml = $gen-&gt;account(
            $gen-&gt;open(['transaction'], 2000),
            $gen-&gt;deposit(['transaction'], { date =&gt; '1999.04.03'},
              $gen-&gt;amount(['transaction'], 1500)
            )
          );
</pre>
<p>This generates:</p>

<pre>   &lt;account&gt;
     &lt;open xmlns=&quot;transaction&quot;&gt;2000&lt;/open&gt;
     &lt;deposit xmlns=&quot;transaction&quot; date=&quot;1999.04.03&quot;&gt;
       &lt;amount&gt;1500&lt;/amount&gt;
     &lt;/deposit&gt;
   &lt;/account&gt;
</pre>
<p>Notice how &quot;xmlns=&quot;transaction&quot;&quot; was left out of the &quot;&lt;amount&quot;&gt; tag.</p>
<p>Here is an example that uses the two-argument form of the namespace:</p>

<pre>    $xml = $gen-&gt;widget(['wru' =&gt; 'http://www.widgets-r-us.com/xml/'],
                        {'id'  =&gt; 123}, $gen-&gt;contents());
    &lt;wru:widget xmlns:wru=&quot;http://www.widgets-r-us.com/xml/&quot; id=&quot;123&quot;&gt;
      &lt;contents /&gt;
    &lt;/wru:widget&gt;
</pre>
<p>Here is an example that uses multiple namespaces. It generates the first example from the RDF primer (&lt;http://www.w3.org/TR/rdf-primer/&gt;).</p>

<pre>    my $contactNS = [contact =&gt; &quot;http://www.w3.org/2000/10/swap/pim/contact#&quot;];
    $xml = $gen-&gt;xml(
             $gen-&gt;RDF([ rdf     =&gt; &quot;http://www.w3.org/1999/02/22-rdf-syntax-ns#&quot;,
                         @$contactNS ],
                $gen-&gt;Person($contactNS, { 'rdf:about' =&gt; &quot;http://www.w3.org/People/EM/contact#me&quot; },
                  $gen-&gt;fullName($contactNS, 'Eric Miller'),
                  $gen-&gt;mailbox($contactNS, {'rdf:resource' =&gt; &quot;mailto:em@w3.org&quot;}),
                  $gen-&gt;personalTitle($contactNS, 'Dr.'))));
    &lt;?xml version=&quot;1.0&quot; standalone=&quot;yes&quot;?&gt;
    &lt;rdf:RDF xmlns:rdf=&quot;http://www.w3.org/1999/02/22-rdf-syntax-ns#&quot;
             xmlns:contact=&quot;http://www.w3.org/2000/10/swap/pim/contact#&quot;&gt;
      &lt;contact:Person rdf:about=&quot;http://www.w3.org/People/EM/contact#me&quot;&gt;
        &lt;contact:fullName&gt;Eric Miller&lt;/contact:fullName&gt;
        &lt;contact:mailbox rdf:resource=&quot;mailto:em@w3.org&quot; /&gt;
        &lt;contact:personalTitle&gt;Dr.&lt;/contact:personalTitle&gt; 
      &lt;/Person&gt;
    &lt;/rdf:RDF&gt;
</pre> <h2>CONSTRUCTOR</h2>
<p>XML::Generator-&gt;new(':option', ...);</p>
<p>XML::Generator-&gt;new(option =&gt; 'value', ...);</p>
<p>(Both styles may be combined)</p>
<p>The following options are available:</p> <h3>:std, :standard</h3>
<p>Equivalent to</p>

<pre>        escape      =&gt; 'always',
        conformance =&gt; 'strict',
</pre> <h3>:strict</h3>
<p>Equivalent to</p>

<pre>        conformance =&gt; 'strict',
</pre> <h3>:pretty[=N]</h3>
<p>Equivalent to</p>

<pre>        escape      =&gt; 'always',
        conformance =&gt; 'strict',
        pretty      =&gt; N         # N defaults to 2
</pre> <h3>namespace</h3>
<p>This value of this option must be an array reference containing one or two values. If the array contains one value, it should be a URI and will be the value of an 'xmlns' attribute in the top-level tag. If there are two or more elements, the first of each pair should be the namespace tag prefix and the second the URI of the namespace. This will enable behavior similar to the namespace behavior in previous versions; the tag prefix will be applied to each tag. In addition, an xmlns:NAME=&quot;URI&quot; attribute will be added to the top-level tag. Prior to version 0.99, the tag prefix was also automatically added to each attribute name, unless overridden with an explicit prefix. Now, the attribute names are left alone, but if the prior behavior is desired, use the constructor option &quot;qualified_attributes&quot;.</p>
<p>The value of this option is used as the global default namespace. For example,</p>

<pre>    my $html = XML::Generator-&gt;new(
                 pretty    =&gt; 2,
                 namespace =&gt; [HTML =&gt; &quot;http://www.w3.org/TR/REC-html40&quot;]);
    print $html-&gt;html(
            $html-&gt;body(
              $html-&gt;font({ face =&gt; 'Arial' },
                          &quot;Hello, there&quot;)));
</pre>
<p>would yield</p>

<pre>    &lt;HTML:html xmlns:HTML=&quot;http://www.w3.org/TR/REC-html40&quot;&gt;
      &lt;HTML:body&gt;
        &lt;HTML:font face=&quot;Arial&quot;&gt;Hello, there&lt;/HTML:font&gt;
      &lt;/HTML:body&gt;
    &lt;/HTML:html&gt;
</pre>
<p>Here is the same example except without all the prefixes:</p>

<pre>    my $html = XML::Generator-&gt;new(
                 pretty    =&gt; 2,
                 namespace =&gt; [&quot;http://www.w3.org/TR/REC-html40&quot;]);
    print $html-&gt;html(
            $html-&gt;body(
              $html-&gt;font({ 'face' =&gt; 'Arial' },
                            &quot;Hello, there&quot;)));
</pre>
<p>would yield</p>

<pre>   &lt;html xmlns=&quot;http://www.w3.org/TR/REC-html40&quot;&gt;
     &lt;body&gt;
        &lt;font face=&quot;Arial&quot;&gt;Hello, there&lt;/font&gt;
     &lt;/body&gt;
   &lt;/html&gt;
</pre> <h3>qualifiedAttributes, qualified_attributes</h3>
<p>Set this to a true value to emulate the attribute prefixing behavior of XML::Generator prior to version 0.99. Here is an example:</p>

<pre>    my $foo = XML::Generator-&gt;new(
                namespace =&gt; [foo =&gt; &quot;http://foo.com/&quot;],
                qualifiedAttributes =&gt; 1);
    print $foo-&gt;bar({baz =&gt; 3});
</pre>
<p>yields</p>

<pre>    &lt;foo:bar xmlns:foo=&quot;http://foo.com/&quot; foo:baz=&quot;3&quot; /&gt;
</pre> <h3>escape</h3>
<p>The contents and the values of each attribute have any illegal XML characters escaped if this option is supplied. If the value is 'always', then &amp;, &lt; and &gt; (and &quot; within attribute values) will be converted into the corresponding XML entity, although &amp; will not be converted if it looks like it could be part of a valid entity (but see below). If the value is 'unescaped', then the escaping will be turned off character-by-character if the character in question is preceded by a backslash, or for the entire string if it is supplied as a scalar reference. So, for example,</p>

<pre>        use XML::Generator escape =&gt; 'always';
        one('&lt;');      # &lt;one&gt;&amp;lt;&lt;/one&gt;
        two('\&amp;');     # &lt;two&gt;\&amp;amp;&lt;/two&gt;
        three(\'&lt;f&gt;'); # &lt;three&gt;&lt;f&gt;&lt;/three&gt; (scalar refs always allowed)
        four('&amp;lt;');  # &lt;four&gt;&amp;lt;&lt;/four&gt; (looks like an entity)
        five('&amp;#34;'); # &lt;five&gt;&amp;#34;&lt;/five&gt; (looks like an entity)
</pre>
<p>but</p>

<pre>        use XML::Generator escape =&gt; 'unescaped';
        one('&lt;');     # &lt;one&gt;&amp;lt;&lt;/one&gt;
        two('\&amp;');    # &lt;two&gt;&amp;&lt;/two&gt;
        three(\'&lt;f&gt;');# &lt;three&gt;&lt;f&gt;&lt;/three&gt;  (scalar refs always allowed)
        four('&amp;lt;'); # &lt;four&gt;&amp;amp;lt;&lt;/four&gt; (no special case for entities)
</pre>
<p>By default, high-bit data will be passed through unmodified, so that UTF-8 data can be generated with pre-Unicode perls. If you know that your data is ASCII, use the value 'high-bit' for the escape option and bytes with the high bit set will be turned into numeric entities. You can combine this functionality with the other escape options by comma-separating the values:</p>

<pre>  my $a = XML::Generator-&gt;new(escape =&gt; 'always,high-bit');
  print $a-&gt;foo(&quot;&lt;\242&gt;&quot;);
</pre>
<p>yields</p>

<pre>  &lt;foo&gt;&amp;lt;&amp;#162;&amp;gt;&lt;/foo&gt;
</pre>
<p>Because XML::Generator always uses double quotes (&quot;&quot;) around attribute values, it does not escape single quotes. If you want single quotes inside attribute values to be escaped, use the value 'apos' along with 'always' or 'unescaped' for the escape option. For example:</p>

<pre>    my $gen = XML::Generator-&gt;new(escape =&gt; 'always,apos');
    print $gen-&gt;foo({'bar' =&gt; &quot;It's all good&quot;});
    &lt;foo bar=&quot;It&amp;apos;s all good&quot; /&gt;
</pre>
<p>If you actually want &amp; to be converted to &amp;amp; even if it looks like it could be part of a valid entity, use the value 'even-entities' along with 'always'. Supplying 'even-entities' to the 'unescaped' option is meaningless as entities are already escaped with that option.</p> <h3>pretty</h3>
<p>To have nice pretty printing of the output XML (great for config files that you might also want to edit by hand), supply an integer for the number of spaces per level of indenting, eg.</p>

<pre>   my $gen = XML::Generator-&gt;new(pretty =&gt; 2);
   print $gen-&gt;foo($gen-&gt;bar('baz'),
                   $gen-&gt;qux({ tricky =&gt; 'no'}, 'quux'));
</pre>
<p>would yield</p>

<pre>   &lt;foo&gt;
     &lt;bar&gt;baz&lt;/bar&gt;
     &lt;qux tricky=&quot;no&quot;&gt;quux&lt;/qux&gt;
   &lt;/foo&gt;
</pre>
<p>You may also supply a non-numeric string as the argument to 'pretty', in which case the indents will consist of repetitions of that string. So if you want tabbed indents, you would use:</p>

<pre>     my $gen = XML::Generator-&gt;new(pretty =&gt; &quot;\t&quot;);
</pre>
<p>Pretty printing does not apply to CDATA sections or Processing Instructions.</p> <h3>conformance</h3>
<p>If the value of this option is 'strict', a number of syntactic checks are performed to ensure that generated XML conforms to the formal XML specification. In addition, since entity names beginning with 'xml' are reserved by the W3C, inclusion of this option enables several special tag names: xmlpi, xmlcmnt, xmldecl, xmldtd, xmlcdata, and xml to allow generation of processing instructions, comments, XML declarations, DTD's, character data sections and &quot;final&quot; XML documents, respectively.</p>
<p>Invalid characters (http://www.w3.org/TR/xml11/#charsets) will be filtered out. To disable this behavior, supply the 'filter_invalid_chars' option with the value 0.</p>
<p>See &quot;XML CONFORMANCE&quot; and &quot;SPECIAL TAGS&quot; for more information.</p> <h3>filterInvalidChars, filter_invalid_chars</h3>
<p>Set this to a 1 to enable filtering of invalid characters, or to 0 to disable the filtering. See http://www.w3.org/TR/xml11/#charsets for the set of valid characters.</p> <h3>allowedXMLTags, allowed_xml_tags</h3>
<p>If you have specified 'conformance' =&gt; 'strict' but need to use tags that start with 'xml', you can supply a reference to an array containing those tags and they will be accepted without error. It is not an error to supply this option if 'conformance' =&gt; 'strict' is not supplied, but it will have no effect.</p> <h3>empty</h3>
<p>There are 5 possible values for this option:</p>

<pre>   self    -  create empty tags as &lt;tag /&gt;  (default)
   compact -  create empty tags as &lt;tag/&gt;
   close   -  close empty tags as &lt;tag&gt;&lt;/tag&gt;
   ignore  -  don't do anything (non-compliant!)
   args    -  use count of arguments to decide between &lt;x /&gt; and &lt;x&gt;&lt;/x&gt;
</pre>
<p>Many web browsers like the 'self' form, but any one of the forms besides 'ignore' is acceptable under the XML standard.</p>
<p>'ignore' is intended for subclasses that deal with HTML and other SGML subsets which allow atomic tags. It is an error to specify both 'conformance' =&gt; 'strict' and 'empty' =&gt; 'ignore'.</p>
<p>'args' will produce &lt;x /&gt; if there are no arguments at all, or if there is just a single undef argument, and &lt;x&gt;&lt;/x&gt; otherwise.</p> <h3>version</h3>
<p>Sets the default XML version for use in XML declarations. See &quot;xmldecl&quot; below.</p> <h3>encoding</h3>
<p>Sets the default encoding for use in XML declarations.</p> <h3>dtd</h3>
<p>Specify the dtd. The value should be an array reference with three values; the type, the name and the uri.</p> <h3>xml</h3>
<p>This is an hash ref value that should contain the version, encoding and dtd values (same as above). This is used in case &quot;conformance&quot; is set to &quot;loose&quot;, but you still want to use the xml declaration or prolog.</p> <h2>IMPORT ARGUMENTS</h2>
<p>use XML::Generator ':option';</p>
<p>use XML::Generator option =&gt; 'value';</p>
<p>(Both styles may be combined)</p> <h3>:import</h3>
<p>Cause &quot;use XML::Generator;&quot; to export an &quot;AUTOLOAD&quot; to your package that makes undefined subroutines generate XML tags corresponding to their name. Note that if you already have an &quot;AUTOLOAD&quot; defined, it will be overwritten.</p> <h3>:stacked</h3>
<p>Implies :import, but if there is already an &quot;AUTOLOAD&quot; defined, the overriding &quot;AUTOLOAD&quot; will still give it a chance to run. See &quot;STACKABLE AUTOLOADs&quot;.</p> <h3>ANYTHING ELSE</h3>
<p>If you supply any other options, :import is implied and the XML::Generator object that is created to generate tags will be constructed with those options.</p> <h2>XML CONFORMANCE</h2>
<p>When the 'conformance' =&gt; 'strict' option is supplied, a number of syntactic checks are enabled. All entity and attribute names are checked to conform to the XML specification, which states that they must begin with either an alphabetic character or an underscore and may then consist of any number of alphanumerics, underscores, periods or hyphens. Alphabetic and alphanumeric are interpreted according to the current locale if 'use locale' is in effect and according to the Unicode standard for Perl versions &gt;= 5.6. Furthermore, entity or attribute names are not allowed to begin with 'xml' (in any case), although a number of special tags beginning with 'xml' are allowed (see &quot;SPECIAL TAGS&quot;). Note that you can also supply an explicit list of allowed tags with the 'allowed_xml_tags' option.</p>
<p>Also, the filter_invalid_chars option is automatically set to 1 unless it is explicitly set to 0.</p> <h2>SPECIAL TAGS</h2>
<p>The following special tags are available when running under strict conformance (otherwise they don't act special):</p> <h3>xmlpi</h3>
<p>Processing instruction; first argument is target, remaining arguments are attribute, value pairs. Attribute names are syntax checked, values are escaped.</p> <h3>xmlcmnt</h3>
<p>Comment. Arguments are concatenated and placed inside &lt;!-- ... --&gt; comment delimiters. Any occurences of '--' in the concatenated arguments are converted to '&amp;#45;&amp;#45;'</p> <h3>xmldecl (@args)</h3>
<p>Declaration. This can be used to specify the version, encoding, and other XML-related declarations (i.e., anything inside the &lt;?xml?&gt; tag). @args can be used to control what is output, as keyword-value pairs.</p>
<p>By default, the version is set to the value specified in the constructor, or to 1.0 if it was not specified. This can be overridden by providing a 'version' key in @args. If you do not want the version at all, explicitly provide undef as the value in @args.</p>
<p>By default, the encoding is set to the value specified in the constructor; if no value was specified, the encoding will be left out altogether. Provide an 'encoding' key in @args to override this.</p>
<p>If a dtd was set in the constructor, the standalone attribute of the declaration will be set to 'no' and the doctype declaration will be appended to the XML declartion, otherwise the standalone attribute will be set to 'yes'. This can be overridden by providing a 'standalone' key in @args. If you do not want the standalone attribute to show up, explicitly provide undef as the value.</p> <h3>xmldtd</h3>
<p>DTD &lt;!DOCTYPE&gt; tag creation. The format of this method is different from others. Since DTD's are global and cannot contain namespace information, the first argument should be a reference to an array; the elements are concatenated together to form the DTD:</p>

<pre>   print $xml-&gt;xmldtd([ 'html', 'PUBLIC', $xhtml_w3c, $xhtml_dtd ])
</pre>
<p>This would produce the following declaration:</p>

<pre>   &lt;!DOCTYPE html PUBLIC &quot;-//W3C//DTD XHTML 1.0 Transitional//EN&quot;
        &quot;DTD/xhtml1-transitional.dtd&quot;&gt;
</pre>
<p>Assuming that $xhtml_w3c and $xhtml_dtd had the correct values.</p>
<p>Note that you can also specify a DTD on creation using the <b>new()</b> method's dtd option.</p> <h3>xmlcdata</h3>
<p>Character data section; arguments are concatenated and placed inside &lt;![CDATA[ ... ]]&gt; character data section delimiters. Any occurences of ']]&gt;' in the concatenated arguments are converted to ']]&amp;gt;'.</p> <h3>xml</h3>
<p>&quot;Final&quot; XML document. Must be called with one and exactly one XML::Generator-produced XML document. Any combination of XML::Generator-produced XML comments or processing instructions may also be supplied as arguments. Prepends an XML declaration, and re-blesses the argument into a &quot;final&quot; class that can't be embedded.</p> <h2>CREATING A SUBCLASS</h2>
<p>For a simpler way to implement subclass-like behavior, see &quot;STACKABLE AUTOLOADs&quot;.</p>
<p>At times, you may find it desireable to subclass XML::Generator. For example, you might want to provide a more application-specific interface to the XML generation routines provided. Perhaps you have a custom database application and would really like to say:</p>

<pre>   my $dbxml = new XML::Generator::MyDatabaseApp;
   print $dbxml-&gt;xml($dbxml-&gt;custom_tag_handler(@data));
</pre>
<p>Here, <b>custom_tag_handler()</b> may be a method that builds a recursive XML structure based on the contents of @data. In fact, it may even be named for a tag you want generated, such as <b>authors()</b>, whose behavior changes based on the contents (perhaps creating recursive definitions in the case of multiple elements).</p>
<p>Creating a subclass of XML::Generator is actually relatively straightforward, there are just three things you have to remember:</p>

<pre>   1. All of the useful utilities are in XML::Generator::util.
   2. To construct a tag you simply have to call SUPER::tagname,
      where &quot;tagname&quot; is the name of your tag.
   3. You must fully-qualify the methods in XML::Generator::util.
</pre>
<p>So, let's assume that we want to provide a custom HTML <b>table()</b> method:</p>

<pre>   package XML::Generator::CustomHTML;
   use base 'XML::Generator';
   sub table {
       my $self = shift;
       # parse our args to get namespace and attribute info
       my($namespace, $attr, @content) =
          $self-&gt;XML::Generator::util::parse_args(@_)
       # check for strict conformance
       if ( $self-&gt;XML::Generator::util::config('conformance') eq 'strict' ) {
          # ... special checks ...
       }
       # ... special formatting magic happens ...
       # construct our custom tags
       return $self-&gt;SUPER::table($attr, $self-&gt;tr($self-&gt;td(@content)));
   }
</pre>
<p>That's pretty much all there is to it. We have to explicitly call <b>SUPER::table()</b> since we're inside the class's <b>table()</b> method. The others can simply be called directly, assuming that we don't have a <b>tr()</b> in the current package.</p>
<p>If you want to explicitly create a specific tag by name, or just want a faster approach than AUTOLOAD provides, you can use the <b>tag()</b> method directly. So, we could replace that last line above with:</p>

<pre>       # construct our custom tags 
       return $self-&gt;XML::Generator::util::tag('table', $attr, ...);
</pre>
<p>Here, we must explicitly call <b>tag()</b> with the tag name itself as its first argument so it knows what to generate. These are the methods that you might find useful:</p>
<dl> 
<dt><b>XML::Generator::util::parse_args()</b></dt> 
<dd>This parses the argument list and returns the namespace (arrayref), attributes (hashref), and remaining content (array), in that order.</dd> 
<dt><b>XML::Generator::util::tag()</b></dt> 
<dd>This does the work of generating the appropriate tag. The first argument must be the name of the tag to generate.</dd> 
<dt><b>XML::Generator::util::config()</b></dt> 
<dd>This retrieves options as set via the <b>new()</b> method.</dd> 
<dt><b>XML::Generator::util::escape()</b></dt> 
<dd>This escapes any illegal XML characters.</dd>
</dl>
<p>Remember that all of these methods must be fully-qualified with the XML::Generator::util package name. This is because AUTOLOAD is used by the main XML::Generator package to create tags. Simply calling <b>parse_args()</b> will result in a set of XML tags called &lt;parse_args&gt;.</p>
<p>Finally, remember that since you are subclassing XML::Generator, you do not need to provide your own <b>new()</b> method. The one from XML::Generator is designed to allow you to properly subclass it.</p> <h2>STACKABLE AUTOLOADs</h2>
<p>As a simpler alternative to traditional subclassing, the &quot;AUTOLOAD&quot; that &quot;use XML::Generator;&quot; exports can be configured to work with a pre-defined &quot;AUTOLOAD&quot; with the ':stacked' option. Simply ensure that your &quot;AUTOLOAD&quot; is defined before &quot;use XML::Generator ':stacked';&quot; executes. The &quot;AUTOLOAD&quot; will get a chance to run first; the subroutine name will be in your $AUTOLOAD as normal. Return an empty list to let the default XML::Generator &quot;AUTOLOAD&quot; run or any other value to abort it. This value will be returned as the result of the original method call.</p>
<p>If there is no &quot;import&quot; defined, XML::Generator will create one. All that this &quot;import&quot; does is export AUTOLOAD, but that lets your package be used as if it were a subclass of XML::Generator.</p>
<p>An example will help:</p>

<pre>        package MyGenerator;
        my %entities = ( copy =&gt; '&amp;copy;',
                         nbsp =&gt; '&amp;nbsp;', ... );
        sub AUTOLOAD {
          my($tag) = our $AUTOLOAD =~ /.*::(.*)/;
          return $entities{$tag} if defined $entities{$tag};
          return;
        }
        use XML::Generator qw(:pretty :stacked);
</pre>
<p>This lets someone do:</p>

<pre>        use MyGenerator;
        print html(head(title(&quot;My Title&quot;, copy())));
</pre>
<p>Producing:</p>

<pre>        &lt;html&gt;
          &lt;head&gt;
            &lt;title&gt;My Title&amp;copy;&lt;/title&gt;
          &lt;/head&gt;
        &lt;/html&gt;
</pre> <h2>AUTHORS</h2>
<dl> 
<dt>Benjamin Holzman &lt;bholzman@earthlink.net&gt;</dt> 
<dd>Original author and maintainer</dd> 
<dt>Bron Gondwana &lt;perlcode@brong.net&gt;</dt> 
<dd>First modular version</dd> 
<dt>Nathan Wiger &lt;nate@nateware.com&gt;</dt> 
<dd>Modular rewrite to enable subclassing</dd>
</dl> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>The XML::Writer module</dt> 
<dd>http://search.cpan.org/search?mode=module&amp;query=XML::Writer</dd>
</dl>

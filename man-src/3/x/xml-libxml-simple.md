---
title: "XML::LibXML::Simple(3)"
name: "xml-libxml-simple"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-libxml-simple/"
description: "XML::LibXML::Simple – XML::LibXML clone of XML::Simple::XMLin()"
---

<p>XML::LibXML::Simple – XML::LibXML clone of XML::Simple::XMLin()</p> <h2>INHERITANCE</h2>
<pre> XML::LibXML::Simple
   is a Exporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my $xml  = ...;  # filename, fh, string, or XML::LibXML-node</code></pre><p>Imperative:</p><pre><code>  use XML::LibXML::Simple   qw(XMLin);
  my $data = XMLin $xml, %options;</code></pre><p>Or the Object Oriented way:</p><pre><code>  use XML::LibXML::Simple   ();
  my $xs   = XML::LibXML::Simple-&gt;new(%options);
  my $data = $xs-&gt;XMLin($xml, %options);</code></pre><h2>DESCRIPTION</h2>
<p>This module is a blunt rewrite of XML::Simple (by Grant McLean) to use the XML::LibXML parser for XML structures, where the original uses plain Perl or SAX parsers.</p>
<p><b>Be warned:</b> this module thinks to be smart. You may very well shoot yourself in the foot with this DWIMmery. Read the whole manual page at least once before you start using it. If your XML is described in a schema or WSDL, then use XML::Compile for maintainable code.</p> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>XML::LibXML::Simple-&gt;<b>new</b>(%options)</dt> 
<dd>Instantiate an object, which can be used to call <b>XMLin()</b> on. You can provide %options to this constructor (to be reused for each call to XMLin) and with each call of XMLin (to be used once) <p>For descriptions of the %options see the &quot;DETAILS&quot; section of this manual page.</p> </dd>
</dl> <h3>Translators</h3>
<dl> 
<dt>$obj-&gt;<b>XMLin</b>($xmldata, %options)</dt> 
<dd>For $xmldata and descriptions of the %options see the &quot;DETAILS&quot; section of this manual page.</dd>
</dl> <h2>FUNCTIONS</h2>
<p>The functions &quot;XMLin&quot; (exported implictly) and &quot;xml_in&quot; (exported on request) simply call &quot;&lt;XML::LibXML::Simple-&quot;new-&gt;<b>XMLin()</b> &gt;&gt; with the provided parameters.</p> <h2>DETAILS</h2> <h3>Parameter $xmldata</h3>
<p>As first parameter to <b>XMLin()</b> must provide the XML message to be translated into a Perl structure. Choose one of the following:</p>
<dl> 
<dt>A filename</dt> 
<dd>If the filename contains no directory components, &quot;XMLin()&quot; will look for the file in each directory in the SearchPath (see OPTIONS below) and in the current directory. eg:  <pre>  $data = XMLin('/etc/params.xml', %options);
    </pre> </dd> 
<dt>A dash (-)</dt> 
<dd>Parse from STDIN.  <pre>  $data = XMLin('-', %options);
    </pre> </dd> 
<dt>undef</dt> 
<dd>[deprecated] If there is no XML specifier, &quot;XMLin()&quot; will check the script directory and each of the SearchPath directories for a file with the same name as the script but with the extension '.xml'. Note: if you wish to specify options, you must specify the value 'undef'. eg:  <pre>  $data = XMLin(undef, ForceArray =&gt; 1);
    </pre> <p>This feature is available for backwards compatibility with XML::Simple, but quite sensitive. You can easily hit the wrong xml file as input. Please do not use it: always use an explicit filename.</p> </dd> 
<dt>A string of XML</dt> 
<dd>A string containing XML (recognised by the presence of '&lt;' and '&gt;' characters) will be parsed directly. eg:  <pre>  $data = XMLin('&lt;opt username=&quot;bob&quot; password=&quot;flurp&quot; /&gt;', %options);
    </pre> </dd> 
<dt>An IO::Handle object</dt> 
<dd>In this case, XML::LibXML::Parser will read the XML data directly from the provided file.  <pre>  # $fh = IO::File-&gt;new('/etc/params.xml') or die;
  open my $fh, '&lt;:encoding(utf8)', '/etc/params.xml' or die;
  $data = XMLin($fh, %options);
    </pre> </dd> 
<dt>An XML::LibXML::Document or ::Element</dt> 
<dd>[Not available in XML::Simple] When you have a pre-parsed XML::LibXML node, you can pass that.</dd>
</dl> <h3>Parameter %options</h3>
<p>XML::LibXML::Simple supports most options defined by XML::Simple, so the interface is quite compatible. Minor changes apply. This explanation is extracted from the XML::Simple manual-page.</p>
<ul> <li>check out &quot;ForceArray&quot; because you'll almost certainly want to turn it on</li> <li>make sure you know what the &quot;KeyAttr&quot; option does and what its default value is because it may surprise you otherwise.</li> <li>Option names are case in-sensitive so you can use the mixed case versions shown here; you can add underscores between the words (eg: key_attr) if you like.</li>
</ul>
<p>In alphabetic order:</p>
<dl> 
<dt>ContentKey =&gt; 'keyname' <i># seldom used</i></dt> 
<dd>When text content is parsed to a hash value, this option lets you specify a name for the hash key to override the default 'content'. So for example:  <pre>  XMLin('&lt;opt one=&quot;1&quot;&gt;Two&lt;/opt&gt;', ContentKey =&gt; 'text')
    </pre> <p>will parse to:</p>  <pre>  { one =&gt; 1, text =&gt; 'Two' }
    </pre> <p>instead of:</p>  <pre>  { one =&gt; 1, content =&gt; 'Two' }
    </pre> <p>You can also prefix your selected key name with a '-' character to have &quot;XMLin()&quot; try a little harder to eliminate unnecessary 'content' keys after array folding. For example:</p>  <pre>  XMLin(
    '&lt;opt&gt;&lt;item name=&quot;one&quot;&gt;First&lt;/item&gt;&lt;item name=&quot;two&quot;&gt;Second&lt;/item&gt;&lt;/opt&gt;', 
    KeyAttr =&gt; {item =&gt; 'name'}, 
    ForceArray =&gt; [ 'item' ],
    ContentKey =&gt; '-content'
  )
    </pre> <p>will parse to:</p>  <pre>  {
     item =&gt; {
      one =&gt;  'First'
      two =&gt;  'Second'
    }
  }
    </pre> <p>rather than this (without the '-'):</p>  <pre>  {
    item =&gt; {
      one =&gt; { content =&gt; 'First' }
      two =&gt; { content =&gt; 'Second' }
    }
  }
    </pre> </dd> 
<dt>ForceArray =&gt; 1 <i># important</i></dt> 
<dd>This option should be set to '1' to force nested elements to be represented as arrays even when there is only one. Eg, with ForceArray enabled, this XML:  <pre>    &lt;opt&gt;
      &lt;name&gt;value&lt;/name&gt;
    &lt;/opt&gt;
    </pre> <p>would parse to this:</p>  <pre>    { name =&gt; [ 'value' ] }
    </pre> <p>instead of this (the default):</p>  <pre>    { name =&gt; 'value' }
    </pre> <p>This option is especially useful if the data structure is likely to be written back out as XML and the default behaviour of rolling single nested elements up into attributes is not desirable.</p> <p>If you are using the array folding feature, you should almost certainly enable this option. If you do not, single nested elements will not be parsed to arrays and therefore will not be candidates for folding to a hash. (Given that the default value of 'KeyAttr' enables array folding, the default value of this option should probably also have been enabled as well).</p> </dd> 
<dt>ForceArray =&gt; [ names ] <i># important</i></dt> 
<dd>This alternative (and preferred) form of the 'ForceArray' option allows you to specify a list of element names which should always be forced into an array representation, rather than the 'all or nothing' approach above. <p>It is also possible to include compiled regular expressions in the list --any element names which match the pattern will be forced to arrays. If the list contains only a single regex, then it is not necessary to enclose it in an arrayref. Eg:</p>  <pre>  ForceArray =&gt; qr/_list$/
    </pre> </dd> 
<dt>ForceContent =&gt; 1 <i># seldom used</i></dt> 
<dd>When &quot;XMLin()&quot; parses elements which have text content as well as attributes, the text content must be represented as a hash value rather than a simple scalar. This option allows you to force text content to always parse to a hash value even when there are no attributes. So for example:  <pre>  XMLin('&lt;opt&gt;&lt;x&gt;text1&lt;/x&gt;&lt;y a=&quot;2&quot;&gt;text2&lt;/y&gt;&lt;/opt&gt;', ForceContent =&gt; 1)
    </pre> <p>will parse to:</p>  <pre>  {
    x =&gt; {         content =&gt; 'text1' },
    y =&gt; { a =&gt; 2, content =&gt; 'text2' }
  }
    </pre> <p>instead of:</p>  <pre>  {
    x =&gt; 'text1',
    y =&gt; { 'a' =&gt; 2, 'content' =&gt; 'text2' }
  }
    </pre> </dd> 
<dt>GroupTags =&gt; { grouping tag =&gt; grouped tag } <i># handy</i></dt> 
<dd>You can use this option to eliminate extra levels of indirection in your Perl data structure. For example this XML:  <pre>  &lt;opt&gt;
   &lt;searchpath&gt;
     &lt;dir&gt;/usr/bin&lt;/dir&gt;
     &lt;dir&gt;/usr/local/bin&lt;/dir&gt;
     &lt;dir&gt;/usr/X11/bin&lt;/dir&gt;
   &lt;/searchpath&gt;
 &lt;/opt&gt;
    </pre> <p>Would normally be read into a structure like this:</p>  <pre>  {
    searchpath =&gt; {
       dir =&gt; [ '/usr/bin', '/usr/local/bin', '/usr/X11/bin' ]
    }
  }
    </pre> <p>But when read in with the appropriate value for 'GroupTags':</p>  <pre>  my $opt = XMLin($xml, GroupTags =&gt; { searchpath =&gt; 'dir' });
    </pre> <p>It will return this simpler structure:</p>  <pre>  {
    searchpath =&gt; [ '/usr/bin', '/usr/local/bin', '/usr/X11/bin' ]
  }
    </pre> <p>The grouping element (&quot;&lt;searchpath&gt;&quot; in the example) must not contain any attributes or elements other than the grouped element.</p> <p>You can specify multiple 'grouping element' to 'grouped element' mappings in the same hashref. If this option is combined with &quot;KeyAttr&quot;, the array folding will occur first and then the grouped element names will be eliminated.</p> </dd> 
<dt>HookNodes =&gt; CODE</dt> 
<dd>Select document nodes to apply special tricks. Introduced in [0.96], not available in XML::Simple. <p>When this option is provided, the CODE will be called once the XML DOM tree is ready to get transformed into Perl. Your CODE should return either &quot;undef&quot; (nothing to do) or a HASH which maps values of unique_key (see XML::LibXML::Node method &quot;unique_key&quot; onto CODE references to be called.</p> <p>Once the translater from XML into Perl reaches a selected node, it will call your routine specific for that node. That triggering node found is the only parameter. When you return &quot;undef&quot;, the node will not be found in the final result. You may return any data (even the node itself) which will be included in the final result as is, under the name of the original node.</p> <p>Example:</p>  <pre>   my $out = XMLin $file, HookNodes =&gt; \&amp;protect_html;
   sub protect_html($$)
   {   # $obj is the instantated XML::Compile::Simple object
       # $xml is a XML::LibXML::Element to get transformed
       my ($obj, $xml) = @_;
       my %hooks;    # collects the table of hooks
       # do an xpath search for HTML
       my $xpc   = XML::LibXML::XPathContext-&gt;new($xml);
       my @nodes = $xpc-&gt;findNodes(...); #XXX
       @nodes or return undef;
       my $as_text = sub { $_[0]-&gt;toString(0) };  # as text
       #  $as_node = sub { $_[0] };               # as node
       #  $skip    = sub { undef };               # not at all
       # the same behavior for all xpath nodes, in this example
       $hook{$_-&gt;unique_key} = $as_text
           for @nodes;
 
       \%hook;
   }
    </pre> </dd> 
<dt>KeepRoot =&gt; 1 <i># handy</i></dt> 
<dd>In its attempt to return a data structure free of superfluous detail and unnecessary levels of indirection, &quot;XMLin()&quot; normally discards the root element name. Setting the 'KeepRoot' option to '1' will cause the root element name to be retained. So after executing this code:  <pre>  $config = XMLin('&lt;config tempdir=&quot;/tmp&quot; /&gt;', KeepRoot =&gt; 1)
    </pre> <p>You'll be able to reference the tempdir as &quot;$config-&gt;{config}-&gt;{tempdir}&quot; instead of the default &quot;$config-&gt;{tempdir}&quot;.</p> </dd> 
<dt>KeyAttr =&gt; [ list ] <i># important</i></dt> 
<dd>This option controls the 'array folding' feature which translates nested elements from an array to a hash. It also controls the 'unfolding' of hashes to arrays. <p>For example, this XML:</p>  <pre>    &lt;opt&gt;
      &lt;user login=&quot;grep&quot; fullname=&quot;Gary R Epstein&quot; /&gt;
      &lt;user login=&quot;stty&quot; fullname=&quot;Simon T Tyson&quot; /&gt;
    &lt;/opt&gt;
    </pre> <p>would, by default, parse to this:</p>  <pre>    {
      user =&gt; [
         { login    =&gt; 'grep',
           fullname =&gt; 'Gary R Epstein'
         },
         { login    =&gt; 'stty',
           fullname =&gt; 'Simon T Tyson'
         }
      ]
    }
    </pre> <p>If the option 'KeyAttr =&gt; &quot;login&quot;' were used to specify that the 'login' attribute is a key, the same XML would parse to:</p>  <pre>    {
      user =&gt; {
         stty =&gt; { fullname =&gt; 'Simon T Tyson' },
         grep =&gt; { fullname =&gt; 'Gary R Epstein' }
      }
    }
    </pre> <p>The key attribute names should be supplied in an arrayref if there is more than one. &quot;XMLin()&quot; will attempt to match attribute names in the order supplied.</p> <p>Note 1: The default value for 'KeyAttr' is &quot;['name', 'key', 'id']&quot;. If you do not want folding on input or unfolding on output you must setting this option to an empty list to disable the feature.</p> <p>Note 2: If you wish to use this option, you should also enable the &quot;ForceArray&quot; option. Without 'ForceArray', a single nested element will be rolled up into a scalar rather than an array and therefore will not be folded (since only arrays get folded).</p> </dd> 
<dt>KeyAttr =&gt; { list } <i># important</i></dt> 
<dd>This alternative (and preferred) method of specifying the key attributes allows more fine grained control over which elements are folded and on which attributes. For example the option 'KeyAttr =&gt; { package =&gt; 'id' } will cause any package elements to be folded on the 'id' attribute. No other elements which have an 'id' attribute will be folded at all. <p>Two further variations are made possible by prefixing a '+' or a '-' character to the attribute name:</p> <p>The option 'KeyAttr =&gt; { user =&gt; &quot;+login&quot; }' will cause this XML:</p>  <pre>    &lt;opt&gt;
      &lt;user login=&quot;grep&quot; fullname=&quot;Gary R Epstein&quot; /&gt;
      &lt;user login=&quot;stty&quot; fullname=&quot;Simon T Tyson&quot; /&gt;
    &lt;/opt&gt;
    </pre> <p>to parse to this data structure:</p>  <pre>    {
      user =&gt; {
         stty =&gt; {
            fullname =&gt; 'Simon T Tyson',
            login    =&gt; 'stty'
         },
         grep =&gt; {
            fullname =&gt; 'Gary R Epstein',
            login    =&gt; 'grep'
         }
      }
    }
    </pre> <p>The '+' indicates that the value of the key attribute should be copied rather than moved to the folded hash key.</p> <p>A '-' prefix would produce this result:</p>  <pre>    {
      user =&gt; {
         stty =&gt; {
            fullname =&gt; 'Simon T Tyson',
            -login   =&gt; 'stty'
         },
         grep =&gt; {
            fullname =&gt; 'Gary R Epstein',
            -login    =&gt; 'grep'
         }
      }
    }
    </pre> </dd> 
<dt>NoAttr =&gt; 1 <i># handy</i></dt> 
<dd>When used with &quot;XMLin()&quot;, any attributes in the XML will be ignored.</dd> 
<dt>NormaliseSpace =&gt; 0 | 1 | 2 <i># handy</i></dt> 
<dd>This option controls how whitespace in text content is handled. Recognised values for the option are:</dd>
</dl> <dl> 
<dt>&quot;0&quot;</dt> 
<dd>(default) whitespace is passed through unaltered (except of course for the normalisation of whitespace in attribute values which is mandated by the XML recommendation)</dd> 
<dt>&quot;1&quot;</dt> 
<dd>whitespace is normalised in any value used as a hash key (normalising means removing leading and trailing whitespace and collapsing sequences of whitespace characters to a single space)</dd> 
<dt>&quot;2&quot;</dt> 
<dd>whitespace is normalised in all text content</dd>
</dl> <p>Note: you can spell this option with a 'z' if that is more natural for you.</p> <dl> 
<dt>Parser =&gt; OBJECT</dt> 
<dd>You may pass your own XML::LibXML object, in stead of having one created for you. This is useful when you need specific configuration on that object (See XML::LibXML::Parser) or have implemented your own extension to that object. <p>The internally created parser object is configured in safe mode. Read the XML::LibXML::Parser manual about security issues with certain parameter settings. The default is unsafe!</p> </dd> 
<dt>ParserOpts =&gt; HASH|ARRAY</dt> 
<dd>Pass parameters to the creation of a new internal parser object. You can overrule the options which will create a safe parser. It may be more readible to use the &quot;Parser&quot; parameter.</dd> 
<dt>SearchPath =&gt; [ list ] <i># handy</i></dt> 
<dd>If you pass &quot;XMLin()&quot; a filename, but the filename include no directory component, you can use this option to specify which directories should be searched to locate the file. You might use this option to search first in the user's home directory, then in a global directory such as /etc. <p>If a filename is provided to &quot;XMLin()&quot; but SearchPath is not defined, the file is assumed to be in the current directory.</p> <p>If the first parameter to &quot;XMLin()&quot; is undefined, the default SearchPath will contain only the directory in which the script itself is located. Otherwise the default SearchPath will be empty.</p> </dd> 
<dt>SuppressEmpty =&gt; 1 | '' | undef</dt> 
<dd>[0.99] What to do with empty elements (no attributes and no content). The default behaviour is to represent them as empty hashes. Setting this option to a true value (eg: 1) will cause empty elements to be skipped altogether. Setting the option to 'undef' or the empty string will cause empty elements to be represented as the undefined value or the empty string respectively.</dd> 
<dt>ValueAttr =&gt; [ names ] <i># handy</i></dt> 
<dd>Use this option to deal elements which always have a single attribute and no content. Eg:  <pre>  &lt;opt&gt;
    &lt;colour value=&quot;red&quot; /&gt;
    &lt;size   value=&quot;XXL&quot; /&gt;
  &lt;/opt&gt;
    </pre> <p>Setting &quot;ValueAttr =&gt; [ 'value' ]&quot; will cause the above XML to parse to:</p>  <pre>  {
    colour =&gt; 'red',
    size   =&gt; 'XXL'
  }
    </pre> <p>instead of this (the default):</p>  <pre>  {
    colour =&gt; { value =&gt; 'red' },
    size   =&gt; { value =&gt; 'XXL' }
  }
    </pre> </dd> 
<dt>NsExpand =&gt; 0 <i>advised</i></dt> 
<dd>When name-spaces are used, the default behavior is to include the prefix in the key name. However, this is very dangerous: the prefixes can be changed without a change of the XML message meaning. Therefore, you can better use this &quot;NsExpand&quot; option. The downside, however, is that the labels get very long. <p>Without this option:</p>  <pre>  &lt;record xmlns:x=&quot;http://xyz&quot;&gt;
    &lt;x:field1&gt;42&lt;/x:field1&gt;
  &lt;/record&gt;
  &lt;record xmlns:y=&quot;http://xyz&quot;&gt;
    &lt;y:field1&gt;42&lt;/y:field1&gt;
  &lt;/record&gt;
    </pre> <p>translates into</p>  <pre>  { 'x:field1' =&gt; 42 }
  { 'y:field1' =&gt; 42 }
    </pre> <p>but both source component have exactly the same meaning. When &quot;NsExpand&quot; is used, the result is:</p>  <pre>  { '{http://xyz}field1' =&gt; 42 }
  { '{http://xyz}field1' =&gt; 42 }
    </pre> <p>Of course, addressing these fields is more work. It is advised to implement it like this:</p>  <pre>  my $ns = 'http://xyz';
  $data-&gt;{&quot;{$ns}field1&quot;};
    </pre> </dd> 
<dt>NsStrip =&gt; 0 <i>sloppy coding</i></dt> 
<dd>[not available in XML::Simple] Namespaces are really important to avoid name collissions, but they are a bit of a hassle. To do it correctly, use option &quot;NsExpand&quot;. To do it sloppy, use &quot;NsStrip&quot;. With this option set, the above example will return  <pre>  { field1 =&gt; 42 }
  { field1 =&gt; 42 }
    </pre> </dd>
</dl> <h2>EXAMPLES</h2>
<p>When &quot;XMLin()&quot; reads the following very simple piece of XML:</p>

<pre>    &lt;opt username=&quot;testuser&quot; password=&quot;frodo&quot;&gt;&lt;/opt&gt;
</pre>
<p>it returns the following data structure:</p>

<pre>    {
      username =&gt; 'testuser',
      password =&gt; 'frodo'
    }
</pre>
<p>The identical result could have been produced with this alternative XML:</p>

<pre>    &lt;opt username=&quot;testuser&quot; password=&quot;frodo&quot; /&gt;
</pre>
<p>Or this (although see 'ForceArray' option for variations):</p>

<pre>    &lt;opt&gt;
      &lt;username&gt;testuser&lt;/username&gt;
      &lt;password&gt;frodo&lt;/password&gt;
    &lt;/opt&gt;
</pre>
<p>Repeated nested elements are represented as anonymous arrays:</p>

<pre>    &lt;opt&gt;
      &lt;person firstname=&quot;Joe&quot; lastname=&quot;Smith&quot;&gt;
        &lt;email&gt;joe@smith.com&lt;/email&gt;
        &lt;email&gt;jsmith@yahoo.com&lt;/email&gt;
      &lt;/person&gt;
      &lt;person firstname=&quot;Bob&quot; lastname=&quot;Smith&quot;&gt;
        &lt;email&gt;bob@smith.com&lt;/email&gt;
      &lt;/person&gt;
    &lt;/opt&gt;
    {
      person =&gt; [
        { email     =&gt; [ 'joe@smith.com', 'jsmith@yahoo.com' ],
          firstname =&gt; 'Joe',
          lastname  =&gt; 'Smith'
        },
        { email     =&gt; 'bob@smith.com',
          firstname =&gt; 'Bob',
          lastname  =&gt; 'Smith'
        }
      ]
    }
</pre>
<p>Nested elements with a recognised key attribute are transformed (folded) from an array into a hash keyed on the value of that attribute (see the &quot;KeyAttr&quot; option):</p>

<pre>    &lt;opt&gt;
      &lt;person key=&quot;jsmith&quot; firstname=&quot;Joe&quot; lastname=&quot;Smith&quot; /&gt;
      &lt;person key=&quot;tsmith&quot; firstname=&quot;Tom&quot; lastname=&quot;Smith&quot; /&gt;
      &lt;person key=&quot;jbloggs&quot; firstname=&quot;Joe&quot; lastname=&quot;Bloggs&quot; /&gt;
    &lt;/opt&gt;
    {
      person =&gt; {
         jbloggs =&gt; {
            firstname =&gt; 'Joe',
            lastname  =&gt; 'Bloggs'
         },
         tsmith  =&gt; {
            firstname =&gt; 'Tom',
            lastname  =&gt; 'Smith'
         },
         jsmith =&gt; {
            firstname =&gt; 'Joe',
            lastname =&gt; 'Smith'
         }
      }
    }
</pre>
<p>The &lt;anon&gt; tag can be used to form anonymous arrays:</p>

<pre>    &lt;opt&gt;
      &lt;head&gt;&lt;anon&gt;Col 1&lt;/anon&gt;&lt;anon&gt;Col 2&lt;/anon&gt;&lt;anon&gt;Col 3&lt;/anon&gt;&lt;/head&gt;
      &lt;data&gt;&lt;anon&gt;R1C1&lt;/anon&gt;&lt;anon&gt;R1C2&lt;/anon&gt;&lt;anon&gt;R1C3&lt;/anon&gt;&lt;/data&gt;
      &lt;data&gt;&lt;anon&gt;R2C1&lt;/anon&gt;&lt;anon&gt;R2C2&lt;/anon&gt;&lt;anon&gt;R2C3&lt;/anon&gt;&lt;/data&gt;
      &lt;data&gt;&lt;anon&gt;R3C1&lt;/anon&gt;&lt;anon&gt;R3C2&lt;/anon&gt;&lt;anon&gt;R3C3&lt;/anon&gt;&lt;/data&gt;
    &lt;/opt&gt;
    {
      head =&gt; [ [ 'Col 1', 'Col 2', 'Col 3' ] ],
      data =&gt; [ [ 'R1C1', 'R1C2', 'R1C3' ],
                [ 'R2C1', 'R2C2', 'R2C3' ],
                [ 'R3C1', 'R3C2', 'R3C3' ]
              ]
    }
</pre>
<p>Anonymous arrays can be nested to arbirtrary levels and as a special case, if the surrounding tags for an XML document contain only an anonymous array the arrayref will be returned directly rather than the usual hashref:</p>

<pre>    &lt;opt&gt;
      &lt;anon&gt;&lt;anon&gt;Col 1&lt;/anon&gt;&lt;anon&gt;Col 2&lt;/anon&gt;&lt;/anon&gt;
      &lt;anon&gt;&lt;anon&gt;R1C1&lt;/anon&gt;&lt;anon&gt;R1C2&lt;/anon&gt;&lt;/anon&gt;
      &lt;anon&gt;&lt;anon&gt;R2C1&lt;/anon&gt;&lt;anon&gt;R2C2&lt;/anon&gt;&lt;/anon&gt;
    &lt;/opt&gt;
    [
      [ 'Col 1', 'Col 2' ],
      [ 'R1C1', 'R1C2' ],
      [ 'R2C1', 'R2C2' ]
    ]
</pre>
<p>Elements which only contain text content will simply be represented as a scalar. Where an element has both attributes and text content, the element will be represented as a hashref with the text content in the 'content' key (see the &quot;ContentKey&quot; option):</p>

<pre>  &lt;opt&gt;
    &lt;one&gt;first&lt;/one&gt;
    &lt;two attr=&quot;value&quot;&gt;second&lt;/two&gt;
  &lt;/opt&gt;
  {
    one =&gt; 'first',
    two =&gt; { attr =&gt; 'value', content =&gt; 'second' }
  }
</pre>
<p>Mixed content (elements which contain both text content and nested elements) will be not be represented in a useful way - element order and significant whitespace will be lost. If you need to work with mixed content, then XML::Simple is not the right tool for your job - check out the next section.</p> <h3>Differences to XML::Simple</h3>
<p>In general, the output and the options are equivalent, although this module has some differences with XML::Simple to be aware of.</p>
<dl> 
<dt>only <b>XMLin()</b> is supported</dt> 
<dd>If you want to write XML then use a schema (for instance with XML::Compile). Do not attempt to create XML by hand! If you still think you need it, then have a look at <b>XMLout()</b> as implemented by XML::Simple or any of a zillion template systems.</dd> 
<dt>no &quot;variables&quot; option</dt> 
<dd>IMO, you should use a templating system if you want variables filled-in in the input: it is not a task for this module.</dd> 
<dt>ForceArray options</dt> 
<dd>There are a few small differences in the result of the &quot;forcearray&quot; option, because XML::Simple seems to behave inconsequently.</dd> 
<dt>hooks</dt> 
<dd>XML::Simple does not support hooks.</dd>
</dl> <h2>SEE ALSO</h2>
<p>XML::Compile for processing XML when a schema is available. When you have a schema, the data and structure of your message get validated.</p>
<p>XML::Simple, the original implementation which interface is followed as closely as possible.</p> <h2>COPYRIGHTS</h2>
<p>The interface design and large parts of the documentation were taken from the XML::Simple module, written by Grant McLean &lt;grantm@cpan.org&gt;</p>
<p>Copyrights of the perl code and the related documentation by 2008-2020 by [Mark Overmeer &lt;markov@cpan.org&gt;]. For other contributors see ChangeLog.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://dev.perl.org/licenses/</i></p>

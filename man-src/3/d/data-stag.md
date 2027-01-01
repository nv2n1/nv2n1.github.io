---
title: "Data::Stag(3)"
name: "data-stag"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-stag/"
description: "Data::Stag – This module is for manipulating data as hierarchical tag/value pairs (Structured TAGs or Simple Tree AGgreggates)."
---

<pre>  Data::Stag - Structured Tags datastructures
</pre> <h2>SYNOPSIS</h2>
<pre><code>  # PROCEDURAL USAGE
  use Data::Stag qw(:all);
  $doc = stag_parse($file);
  @persons = stag_find($doc, "person");
  foreach $p (@persons) {
    printf "%s, %s phone: %s\n",
      stag_sget($p, "family_name"),
      stag_sget($p, "given_name"),
      stag_sget($p, "phone_no"),
    ;
  } 
  # OBJECT-ORIENTED USAGE
  use Data::Stag;
  $doc = Data::Stag-&gt;parse($file);
  @persons = $doc-&gt;find("person");
  foreach $p (@person) {
    printf "%s, %s phone:%s\n",
      $p-&gt;sget("family_name"),
      $p-&gt;sget("given_name"),
      $p-&gt;sget("phone_no"),
    ;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module is for manipulating data as hierarchical tag/value pairs (Structured TAGs or Simple Tree AGgreggates). These datastructures can be represented as nested arrays, which have the advantage of being native to perl. A simple example is shown below:</p>

<pre>  [ person=&gt; [  [ family_name =&gt; $family_name ],
                [ given_name  =&gt; $given_name  ],
                [ phone_no    =&gt; $phone_no    ] ] ],
</pre>
<p>Data::Stag uses a subset of XML for import and export. This means the module can also be used as a general XML parser/writer (with certain caveats).</p>
<p>The above set of structured tags can be represented in XML as</p>

<pre>  &lt;person&gt;
    &lt;family_name&gt;...&lt;/family_name&gt;
    &lt;given_name&gt;...&lt;/given_name&gt;
    &lt;phone_no&gt;...&lt;/phone_no&gt;
  &lt;/person&gt;
</pre>
<p>This datastructure can be examined, manipulated and exported using Stag functions or methods:</p>

<pre>  $document = Data::Stag-&gt;parse($file);
  @persons = $document-&gt;find('person');
  foreach my $person (@person) {
    $person-&gt;set('full_name',
                 $person-&gt;sget('given_name') . ' ' .
                 $person-&gt;sget('family_name'));
  }
</pre>
<p>Advanced querying is performed by passing functions, for example:</p>

<pre>  # get all people in dataset with name starting 'A'
  @persons = 
    $document-&gt;where('person',
                     sub {shift-&gt;sget('family_name') =~ /^A/});
</pre>
<p>One of the things that marks this module out against other XML modules is this emphasis on a <b>functional</b> approach as an obect-oriented or procedural approach.</p>
<p>For full information on the stag project, see &lt;http://stag.sourceforge.net&gt;</p> <h3>PROCEDURAL VS OBJECT-ORIENTED USAGE</h3>
<p>Depending on your preference, this module can be used a set of procedural subroutine calls, or as method calls upon Data::Stag objects, or both.</p>
<p>In procedural mode, all the subroutine calls are prefixed &quot;stag_&quot; to avoid namespace clashes. The following three calls are equivalent:</p>

<pre>  $person = stag_find($doc, &quot;person&quot;);
  $person = $doc-&gt;find(&quot;person&quot;);
  $person = $doc-&gt;find_person;
</pre>
<p>In object mode, you can treat any tree element as if it is an object with automatically defined methods for getting/setting the tag values.</p> <h3>USE OF XML</h3>
<p>Nested arrays can be imported and exported as XML, as well as other formats. XML can be slurped into memory all at once (using less memory than an equivalent DOM tree), or a simplified SAX style event handling model can be used. Similarly, data can be exported all at once, or as a series of events.</p>
<p>Although this module can be used as a general XML tool, it is intended primarily as a tool for manipulating hierarchical data using nested tag/value pairs.</p>
<p>This module is more suited to dealing with data-oriented documents than text-oriented documents.</p>
<p>By using a simpler subset of XML equivalent to a basic data tree structure, we can write simpler, cleaner code.</p>
<p>This module is ideally suited to element-only XML (that is, XML without attributes or mixed elements).</p>
<p>If you are using attributes or mixed elements, it is useful to know what is going on under the hood.</p>
<p>All attributes are turned into elements; they are nested inside an element with name <b>'@'</b>.</p>
<p>For example, the following piece of XML</p>

<pre>  &lt;foo id=&quot;x&quot;&gt;
    &lt;bar&gt;ugh&lt;/bar&gt;
  &lt;/foo&gt;
</pre>
<p>Gets represented internally as</p>

<pre>  &lt;foo&gt;
    &lt;@&gt;
      &lt;id&gt;x&lt;/id&gt;
    &lt;/@&gt;
    &lt;bar&gt;ugh&lt;/bar&gt;
  &lt;/foo&gt;
</pre>
<p>Of course, this is not valid XML. However, it is just an internal representation - when exporting back to XML it will look like normal XML with attributes again.</p>
<p>Mixed content cannot be represented in a simple tree format, so this is also expanded.</p>
<p>The following piece of XML</p>

<pre>  &lt;paragraph id=&quot;1&quot; color=&quot;green&quot;&gt;
    example of &lt;bold&gt;mixed&lt;/bold&gt;content
  &lt;/paragraph&gt;
</pre>
<p>gets parsed as if it were actually:</p>

<pre>  &lt;paragraph&gt;
    &lt;@&gt;
      &lt;id&gt;1&lt;/id&gt;
      &lt;color&gt;green&lt;/color&gt;
    &lt;/@&gt;
    &lt;.&gt;example of&lt;/.&gt;
    &lt;bold&gt;mixed&lt;/bold&gt;
    &lt;.&gt;content&lt;/.&gt;
  &lt;/paragraph&gt;
</pre>
<p>When using stag with attribute or mixed attribute xml, you can treat <b>'@'</b> and <b>'.'</b> as normal elements</p>
<p><i>SAX</i></p>
<p>This module can also be used as part of a SAX-style event generation / handling framework - see Data::Stag::BaseHandler</p>
<p><i>PERL REPRESENTATION</i></p>
<p>Because nested arrays are native to perl, we can specify an XML datastructure directly in perl without going through multiple object calls.</p>
<p>For example, instead of using XML::Writer for the lengthy</p>

<pre>  $obj-&gt;startTag(&quot;record&quot;);
  $obj-&gt;startTag(&quot;field1&quot;);
  $obj-&gt;characters(&quot;foo&quot;);
  $obj-&gt;endTag(&quot;field1&quot;);
  $obj-&gt;startTag(&quot;field2&quot;);
  $obj-&gt;characters(&quot;bar&quot;);
  $obj-&gt;endTag(&quot;field2&quot;);
  $obj-&gt;end(&quot;record&quot;);
</pre>
<p>We can instead write</p>

<pre>  $struct = [ record =&gt; [
              [ field1 =&gt; 'foo'],
              [ field2 =&gt; 'bar']]];
</pre>
<p><i>PARSING</i></p>
<p>The following example is for parsing out subsections of a tree and changing sub-elements</p>

<pre>  use Data::Stag qw(:all);
  my $tree = stag_parse($xmlfile);
  my ($subtree) = stag_findnode($tree, $element);
  stag_set($element, $sub_element, $new_val);
  print stag_xml($subtree);
</pre>
<p><i>OBJECT ORIENTED</i></p>
<p>The same can be done in a more OO fashion</p>

<pre>  use Data::Stag qw(:all);
  my $tree = Data::Stag-&gt;parse($xmlfile);
  my ($subtree) = $tree-&gt;findnode($element);
  $element-&gt;set($sub_element, $new_val);
  print $subtree-&gt;xml;
</pre>
<p><i>IN A STREAM</i></p>
<p>Rather than parsing in a whole file into memory all at once (which may not be suitable for very large files), you can take an <b>event</b> <b>handling</b> approach. The easiest way to do this to register which nodes in the file you are interested in using the <b>makehandler</b> method. The parser will sweep through the file, building objects as it goes, and handing the object to a subroutine that you specify.</p>
<p>For example:</p>

<pre>  use Data::Stag;
  # catch the end of 'person' elements
  my $h = Data::Stag-&gt;makehandler( person=&gt; sub {
                                               my ($self, $person) = @_;
                                               printf &quot;name:%s phone:%s\n&quot;,
                                                 $person-&gt;get_name,
                                                 $person-&gt;get_phone;
                                               return;   # clear node
                                                });
  Data::Stag-&gt;parse(-handler=&gt;$h,
                    -file=&gt;$f);
</pre>
<p>see Data::Stag::BaseHandler for writing handlers</p>
<p>See the Stag website at &lt;http://stag.sourceforge.net&gt; for more examples.</p> <h3>STRUCTURED TAGS TREE DATA STRUCTURE</h3>
<p>A tree of structured tags is represented as a recursively nested array, the elements of the array represent nodes in the tree.</p>
<p>A node is a name/data pair, that can represent tags and values. A node is represented using a reference to an array, where the first element of the array is the <b>tagname</b>, or <b>element</b>, and the second element is the <b>data</b></p>
<p>This can be visualised as a box:</p>

<pre>  +-----------+
  |Name | Data|
  +-----------+
</pre>
<p>In perl, we represent this pair as a reference to an array</p>

<pre>  [ Name =&gt; $Data ]
</pre>
<p>The <b>Data</b> can either be a list of child nodes (subtrees), or a data value.</p>
<p>The terminal nodes (leafs of the tree) contain data values; this is represented in perl using primitive scalars.</p>
<p>For example:</p>

<pre>  [ Name =&gt; 'Fred' ]
</pre>
<p>For non-terminal nodes, the Data is a reference to an array, where each element of the the array is a new node.</p>

<pre>  +-----------+
  |Name | Data|
  +-----------+
          |||   +-----------+
          ||+--&gt;|Name | Data|
          ||    +-----------+
          ||    
          ||    +-----------+
          |+---&gt;|Name | Data|
          |     +-----------+
          |     
          |     +-----------+
          +----&gt;|Name | Data|
                +-----------+
</pre>
<p>In perl this would be:</p>

<pre>  [ Name =&gt; [
              [Name1 =&gt; $Data1],
              [Name2 =&gt; $Data2],
              [Name3 =&gt; $Data3],
            ]
  ];
</pre>
<p>The extra level of nesting is required to be able to store any node in the tree using a single variable. This representation has lots of advantages over others, eg hashes and mixed hash/array structures.</p> <h3>MANIPULATION AND QUERYING</h3>
<p>The following example is taken from biology; we have a list of species (mouse, human, fly) and a list of genes found in that species. These are cross-referenced by an identifier called <b>tax_id</b>. We can do a relational-style inner join on this identifier, as follows -</p>

<pre>  use Data::Stag qw(:all);
  my $tree =
  Data::Stag-&gt;new(
    'db' =&gt; [
    [ 'species_set' =&gt; [
      [ 'species' =&gt; [
        [ 'common_name' =&gt; 'house mouse' ],
        [ 'binomial' =&gt; 'Mus musculus' ],
        [ 'tax_id' =&gt; '10090' ]]],
      [ 'species' =&gt; [
        [ 'common_name' =&gt; 'fruit fly' ],
        [ 'binomial' =&gt; 'Drosophila melanogaster' ],
        [ 'tax_id' =&gt; '7227' ]]],
      [ 'species' =&gt; [
        [ 'common_name' =&gt; 'human' ],
        [ 'binomial' =&gt; 'Homo sapiens' ],
        [ 'tax_id' =&gt; '9606' ]]]]],
    [ 'gene_set' =&gt; [
      [ 'gene' =&gt; [
        [ 'symbol' =&gt; 'HGNC' ],
        [ 'tax_id' =&gt; '9606' ],
        [ 'phenotype' =&gt; 'Hemochromatosis' ],
        [ 'phenotype' =&gt; 'Porphyria variegata' ],
        [ 'GO_term' =&gt; 'iron homeostasis' ],
        [ 'map' =&gt; '6p21.3' ]]],
      [ 'gene' =&gt; [
        [ 'symbol' =&gt; 'Hfe' ],
        [ 'synonym' =&gt; 'MR2' ],
        [ 'tax_id' =&gt; '10090' ],
        [ 'GO_term' =&gt; 'integral membrane protein' ],
        [ 'map' =&gt; '13 A2-A4' ]]]]]]
   );
  # inner join of species and gene parts of tree,
  # based on 'tax_id' element
  my $gene_set = $tree-&gt;find(&quot;gene_set&quot;);       # get &lt;gene_set&gt; element
  my $species_set = $tree-&gt;find(&quot;species_set&quot;); # get &lt;species_set&gt; element
  $gene_set-&gt;ijoin(&quot;gene&quot;, &quot;tax_id&quot;, $species_set);   # INNER JOIN
  print &quot;Reorganised data:\n&quot;;
  print $gene_set-&gt;xml;
  # find all genes starting with letter 'H' in where species/common_name=human
  my @genes =
    $gene_set-&gt;where('gene',
                     sub { my $g = shift;
                           $g-&gt;get_symbol =~ /^H/ &amp;&amp;
                           $g-&gt;findval(&quot;common_name&quot;) eq ('human')});
  print &quot;Human genes beginning 'H'\n&quot;;
  print $_-&gt;xml foreach @genes;
</pre> <h3>S-Expression (Lisp) representation</h3>
<p>The data represented using this module can be represented as Lisp-style S-Expressions.</p>
<p>See Data::Stag::SxprParser and Data::Stag::SxprWriter</p>
<p>If we execute this code on the XML from the example above</p>

<pre>  $stag = Data::Stag-&gt;parse($xmlfile);
  print $stag-&gt;sxpr;
</pre>
<p>The following S-Expression will be printed:</p>

<pre>  '(db
    (species_set
      (species
        (common_name &quot;house mouse&quot;)
        (binomial &quot;Mus musculus&quot;)
        (tax_id &quot;10090&quot;))
      (species
        (common_name &quot;fruit fly&quot;)
        (binomial &quot;Drosophila melanogaster&quot;)
        (tax_id &quot;7227&quot;))
      (species
        (common_name &quot;human&quot;)
        (binomial &quot;Homo sapiens&quot;)
        (tax_id &quot;9606&quot;)))
    (gene_set
      (gene
        (symbol &quot;HGNC&quot;)
        (tax_id &quot;9606&quot;)
        (phenotype &quot;Hemochromatosis&quot;)
        (phenotype &quot;Porphyria variegata&quot;)
        (GO_term &quot;iron homeostasis&quot;)
        (map
          (cytological
            (chromosome &quot;6&quot;)
            (band &quot;p21.3&quot;))))
      (gene
        (symbol &quot;Hfe&quot;)
        (synonym &quot;MR2&quot;)
        (tax_id &quot;10090&quot;)
        (GO_term &quot;integral membrane protein&quot;)))
    (similarity_set
      (pair
        (symbol &quot;HGNC&quot;)
        (symbol &quot;Hfe&quot;))
      (pair
        (symbol &quot;WNT3A&quot;)
        (symbol &quot;Wnt3a&quot;))))
</pre>
<p><i>TIPS FOR EMACS USERS AND LISP PROGRAMMERS</i></p>
<p>If you use emacs, you can save this as a file with the &quot;.el&quot; suffix and get syntax highlighting for editing this file. Quotes around the terminal node data items are optional.</p>
<p>If you know emacs lisp or any other lisp, this also turns out to be a very nice language for manipulating these datastructures. Try copying and pasting the above s-expression to the emacs scratch buffer and playing with it in lisp.</p> <h3>INDENTED TEXT REPRESENTATION</h3>
<p>Data::Stag has its own text format for writing data trees. Again, this is only possible because we are working with a subset of XML (no attributes, no mixed elements). The data structure above can be written as follows -</p>

<pre>  db:
    species_set:
      species:
        common_name: house mouse
        binomial: Mus musculus
        tax_id: 10090
      species:
        common_name: fruit fly
        binomial: Drosophila melanogaster
        tax_id: 7227
      species:
        common_name: human
        binomial: Homo sapiens
        tax_id: 9606
    gene_set:
      gene:
        symbol: HGNC
        tax_id: 9606
        phenotype: Hemochromatosis
        phenotype: Porphyria variegata
        GO_term: iron homeostasis
        map: 6p21.3
      gene:
        symbol: Hfe
        synonym: MR2
        tax_id: 10090
        GO_term: integral membrane protein
        map: 13 A2-A4
    similarity_set:
      pair:
        symbol: HGNC
        symbol: Hfe
      pair:
        symbol: WNT3A
        symbol: Wnt3a
</pre>
<p>See Data::Stag::ITextParser and Data::Stag::ITextWriter</p> <h3>NESTED ARRAY SPECIFICATION II</h3>
<p>To avoid excessive square bracket usage, you can specify a structure like this:</p>

<pre>  use Data::Stag qw(:all);
  
  *N = \&amp;stag_new;
  my $tree =
    N(top=&gt;[
            N('personset'=&gt;[
                            N('person'=&gt;[
                                         N('name'=&gt;'davey'),
                                         N('address'=&gt;'here'),
                                         N('description'=&gt;[
                                                           N('hair'=&gt;'green'),
                                                           N('eyes'=&gt;'two'),
                                                           N('teeth'=&gt;5),
                                                          ]
                                          ),
                                         N('pets'=&gt;[
                                                    N('petname'=&gt;'igor'),
                                                    N('petname'=&gt;'ginger'),
                                                   ]
                                          ),
                                                                          
                                        ],
                             ),
                            N('person'=&gt;[
                                         N('name'=&gt;'shuggy'),
                                         N('address'=&gt;'there'),
                                         N('description'=&gt;[
                                                           N('hair'=&gt;'red'),
                                                           N('eyes'=&gt;'three'),
                                                           N('teeth'=&gt;1),
                                                          ]
                                          ),
                                         N('pets'=&gt;[
                                                    N('petname'=&gt;'thud'),
                                                    N('petname'=&gt;'spud'),
                                                   ]
                                          ),
                                        ]
                             ),
                           ]
             ),
            N('animalset'=&gt;[
                            N('animal'=&gt;[
                                         N('name'=&gt;'igor'),
                                         N('class'=&gt;'rat'),
                                         N('description'=&gt;[
                                                           N('fur'=&gt;'white'),
                                                           N('eyes'=&gt;'red'),
                                                           N('teeth'=&gt;50),
                                                          ],
                                          ),
                                        ],
                             ),
                           ]
             ),
           ]
     );
  # find all people
  my @persons = stag_find($tree, 'person');
  # write xml for all red haired people
  foreach my $p (@persons) {
    print stag_xml($p)
      if stag_tmatch($p, &quot;hair&quot;, &quot;red&quot;);
  } ;
  # find all people that have name == shuggy
  my @p =
    stag_qmatch($tree, 
                &quot;person&quot;,
                &quot;name&quot;,
                &quot;shuggy&quot;);
</pre> <h2>NODES AS DATA OBJECTS</h2>
<p>As well as the methods listed below, a node can be treated as if it is a data object of a class determined by the element.</p>
<p>For example, the following are equivalent.</p>

<pre>  $node-&gt;get_name;
  $node-&gt;get('name');
  $node-&gt;set_name('fred');
  $node-&gt;set('name', 'fred');
</pre>
<p>This is really just syntactic sugar. The autoloaded methods are not checked against any schema, although this may be added in future.</p> <h2>INDEXING STAG TREES</h2>
<p>A stag tree can be indexed as a hash for direct retrieval; see Data::Stag::HashDB</p>
<p>This index can be made persistent as a DB file; see Data::Stag::StagDB</p>
<p>If you wish to use Stag in conjunction with a relational database, you should install DBIx::DBStag</p> <h2>STAG METHODS</h2>
<p>All method calls are also available as procedural subroutine calls; unless otherwise noted, the subroutine call is the same as the method call, but with the string <b>stag_</b> prefixed to the method name. The first argument should be a Data::Stag datastructure.</p>
<p>To import all subroutines into the current namespace, use this idiom:</p>

<pre>  use Data::Stag qw(:all);
  $doc = stag_parse($file);
  @persons = stag_find($doc, 'person');
</pre>
<p>If you wish to use this module procedurally, and you are too lazy to prefix all calls with <b>stag_</b>, use this idiom:</p>

<pre>  use Data::Stag qw(:lazy);
  $doc = parse($file);
  @persons = find($doc, 'person');
</pre>
<p>But beware of clashes!</p>
<p>Most method calls also have a handy short mnemonic. Use of these is optional. Software engineering types prefer longer names, in the belief that this leads to clearer code. Hacker types prefer shorter names, as this requires less keystrokes, and leads to a more compact representation of the code. It is expected that if you do use this module, then its usage will be fairly ubiquitous within your code, and the mnemonics will become familiar, much like the qw and s/ operators in perl. As always with perl, the decision is yours.</p>
<p>Some methods take a single parameter or list of parameters; some have large lists of parameters that can be passed in any order. If the documentation states:</p>

<pre>  Args: [x str], [y int], [z ANY]
</pre>
<p>Then the method can be called like this:</p>

<pre>  $stag-&gt;foo(&quot;this is x&quot;, 55, $ref);
</pre>
<p>or like this:</p>

<pre>  $stag-&gt;foo(-z=&gt;$ref, -x=&gt;&quot;this is x&quot;, -y=&gt;55);
</pre> <h3>INITIALIZATION METHODS</h3>
<p><i>new</i></p>

<pre>       Title: new
        Args: element str, data STAG-DATA
     Returns: Data::Stag node
     Example: $node = stag_new();
     Example: $node = Data::Stag-&gt;new;
     Example: $node = Data::Stag-&gt;new(person =&gt; [[name=&gt;$n], [phone=&gt;$p]]);
</pre>
<p>creates a new instance of a Data::Stag node</p>
<p><i>stagify (nodify)</i></p>

<pre>       Title: stagify
     Synonym: nodify
        Args: data ARRAY-REF
     Returns: Data::Stag node
     Example: $node = stag_stagify([person =&gt; [[name=&gt;$n], [phone=&gt;$p]]]);
</pre>
<p>turns a perl array reference into a Data::Stag node.</p>
<p>similar to <b>new</b></p>
<p><i>parse</i></p>

<pre>       Title: parse
        Args: [file str], [format str], [handler obj], [fh FileHandle]
     Returns: Data::Stag node
     Example: $node = stag_parse($fn);
     Example: $node = stag_parse(-fh=&gt;$fh, -handler=&gt;$h, -errhandler=&gt;$eh);
     Example: $node = Data::Stag-&gt;parse(-file=&gt;$fn, -handler=&gt;$myhandler);
</pre>
<p>slurps a file or string into a Data::Stag node structure. Will guess the format (xml, sxpr, itext, indent) from the suffix if it is not given.</p>
<p>The format can also be the name of a parsing module, or an actual parser object;</p>
<p>The handler is any object that can take nested Stag events (start_event, end_event, evbody) which are generated from the parse. If the handler is omitted, all events will be cached and the resulting tree will be returned.</p>
<p>See Data::Stag::BaseHandler for writing your own handlers</p>
<p>See Data::Stag::BaseGenerator for details on parser classes, and error handling</p>
<p><i>parsestr</i></p>

<pre>       Title: parsestr
        Args: [str str], [format str], [handler obj]
     Returns: Data::Stag node
     Example: $node = stag_parsestr('(a (b (c &quot;1&quot;)))');
     Example: $node = Data::Stag-&gt;parsestr(-str=&gt;$str, -handler=&gt;$myhandler);
</pre>
<p>Similar to <b>parse()</b>, except the first argument is a string</p>
<p><i>from</i></p>

<pre>       Title: from
        Args: format str, source str
     Returns: Data::Stag node
     Example: $node = stag_from('xml', $fn);
     Example: $node = stag_from('xmlstr', q[&lt;top&gt;&lt;x&gt;1&lt;/x&gt;&lt;/top&gt;]);
     Example: $node = Data::Stag-&gt;from($parser, $fn);
</pre>
<p>Similar to <b>parse</b></p>
<p>slurps a file or string into a Data::Stag node structure.</p>
<p>The format can also be the name of a parsing module, or an actual parser object</p>
<p><i>unflatten</i></p>

<pre>       Title: unflatten
        Args: data array
     Returns: Data::Stag node
     Example: $node = stag_unflatten(person=&gt;[name=&gt;$n, phone=&gt;$p, address=&gt;[street=&gt;$s, city=&gt;$c]]);
</pre>
<p>Creates a node structure from a semi-flattened representation, in which children of a node are represented as a flat list of data rather than a list of array references.</p>
<p>This means a structure can be specified as:</p>

<pre>  person=&gt;[name=&gt;$n,
           phone=&gt;$p, 
           address=&gt;[street=&gt;$s, 
                     city=&gt;$c]]
</pre>
<p>Instead of:</p>

<pre>  [person=&gt;[ [name=&gt;$n],
             [phone=&gt;$p], 
             [address=&gt;[ [street=&gt;$s], 
                         [city=&gt;$c] ] ]
           ]
  ]
</pre>
<p>The former gets converted into the latter for the internal representation</p>
<p><i>makehandler</i></p>

<pre>       Title: makehandler
        Args: hash of CODEREFs keyed by element name
              OR a string containing the name of a module
     Returns: L&lt;Data::Stag::BaseHandler&gt;
     Example: $h = Data::Stag-&gt;makehandler(%subs);
     Example: $h = Data::Stag-&gt;makehandler(&quot;My::FooHandler&quot;);
     Example: $h = Data::Stag-&gt;makehandler('xml');
</pre>
<p>This creates a Stag event handler. The argument is a hash of subroutines keyed by element/node name. After each node is fired by the parser/generator, the subroutine is called, passing the handler object and the stag node as arguments. whatever the subroutine returns is placed back into the tree</p>
<p>For example, for a a parser/generator that fires events with the following tree form</p>

<pre>  &lt;person&gt;
    &lt;name&gt;foo&lt;/name&gt;
    ...
  &lt;/person&gt;
</pre>
<p>we can create a handler that writes person/name like this:</p>

<pre>  $h = Data::Stag-&gt;makehandler(
                               person =&gt; sub { my ($self,$stag) = @_;
                                               print $stag-&gt;name;
                                               return $stag; # don't change tree
                                             });
  $stag = Data::Stag-&gt;parse(-str=&gt;&quot;(...)&quot;, -handler=&gt;$h)
</pre>
<p>See Data::Stag::BaseHandler for details on handlers</p>
<p><i>getformathandler</i></p>

<pre>       Title: getformathandler
        Args: format str OR L&lt;Data::Stag::BaseHandler&gt;
     Returns: L&lt;Data::Stag::BaseHandler&gt;
     Example: $h = Data::Stag-&gt;getformathandler('xml');
              $h-&gt;file(&quot;my.xml&quot;);
              Data::Stag-&gt;parse(-fn=&gt;$fn, -handler=&gt;$h);
</pre>
<p>Creates a Stag event handler - this handler can be passed to an event generator / parser. Built in handlers include:</p>
<dl> 
<dt>xml</dt> 
<dd>Generates xml tags from events</dd> 
<dt>sxpr</dt> 
<dd>Generates S-Expressions from events</dd> 
<dt>itext</dt> 
<dd>Generates itext format from events</dd> 
<dt>indent</dt> 
<dd>Generates indent format from events</dd>
</dl>
<p>All the above are kinds of Data::Stag::Writer</p>
<p><i>chainhandler</i></p>

<pre>       Title: chainhandler
        Args: blocked events - str or str[]
              initial handler - handler object
              final handler - handler object
     Returns: 
     Example: $h = Data::Stag-&gt;chainhandler('foo', $processor, 'xml')
</pre>
<p>chains handlers together - for example, you may want to make transforms on an event stream, and then pass the event stream to another handler - for example, and xml handler</p>

<pre>  $processor = Data::Stag-&gt;makehandler(
                                       a =&gt; sub { my ($self,$stag) = @_;
                                                  $stag-&gt;set_foo(&quot;bar&quot;);
                                                  return $stag
                                                },
                                       b =&gt; sub { my ($self,$stag) = @_;
                                                  $stag-&gt;set_blah(&quot;eek&quot;);
                                                  return $stag
                                                },
                                       );
  $chainh = Data::Stag-&gt;chainhandler(['a', 'b'], $processor, 'xml');
  $stag = Data::Stag-&gt;parse(-str=&gt;&quot;(...)&quot;, -handler=&gt;$chainh)
</pre>
<p>If the inner handler has a method <b>CONSUMES()</b>, this method will determine the blocked events if none are specified.</p>
<p>see also the script <b>stag-handle.pl</b></p> <h3>RECURSIVE SEARCHING</h3>
<p><i>find (f)</i></p>

<pre>       Title: find
     Synonym: f
        Args: element str
     Returns: node[] or ANY
     Example: @persons = stag_find($struct, 'person');
     Example: @persons = $struct-&gt;find('person');
</pre>
<p>recursively searches tree for all elements of the given type, and returns all nodes or data elements found.</p>
<p>if the element found is a non-terminal node, will return the node if the element found is a terminal (leaf) node, will return the data value</p>
<p>the element argument can be a path</p>

<pre>  @names = $struct-&gt;find('department/person/name');
</pre>
<p>will find name in the nested structure below:</p>

<pre>  (department
   (person
    (name &quot;foo&quot;)))
</pre>
<p><i>findnode (fn)</i></p>

<pre>       Title: findnode
     Synonym: fn
        Args: element str
     Returns: node[]
     Example: @persons = stag_findnode($struct, 'person');
     Example: @persons = $struct-&gt;findnode('person');
</pre>
<p>recursively searches tree for all elements of the given type, and returns all nodes found.</p>
<p>paths can also be used (see <b>find</b>)</p>
<p><i>findval (fv)</i></p>

<pre>       Title: findval
     Synonym: fv
        Args: element str
     Returns: ANY[] or ANY
     Example: @names = stag_findval($struct, 'name');
     Example: @names = $struct-&gt;findval('name');
     Example: $firstname = $struct-&gt;findval('name');
</pre>
<p>recursively searches tree for all elements of the given type, and returns all data values found. the data values could be primitive scalars or nodes.</p>
<p>paths can also be used (see <b>find</b>)</p>
<p><i>sfindval (sfv)</i></p>

<pre>       Title: sfindval
     Synonym: sfv
        Args: element str
     Returns: ANY
     Example: $name = stag_sfindval($struct, 'name');
     Example: $name = $struct-&gt;sfindval('name');
</pre>
<p>as findval, but returns the first value found</p>
<p>paths can also be used (see <b>find</b>)</p>
<p><i>findvallist (fvl)</i></p>

<pre>       Title: findvallist
     Synonym: fvl
        Args: element str[]
     Returns: ANY[]
     Example: ($name, $phone) = stag_findvallist($personstruct, 'name', 'phone');
     Example: ($name, $phone) = $personstruct-&gt;findvallist('name', 'phone');
</pre>
<p>recursively searches tree for all elements in the list</p>
<p>DEPRECATED</p> <h3>DATA ACCESSOR METHODS</h3>
<p>these allow getting and setting of elements directly underneath the current one</p>
<p><i>get (g)</i></p>

<pre>       Title: get
     Synonym: g
        Args: element str
      Return: node[] or ANY
     Example: $name = $person-&gt;get('name');
     Example: @phone_nos = $person-&gt;get('phone_no');
</pre>
<p>gets the value of the named sub-element</p>
<p>if the sub-element is a non-terminal, will return a node(s) if the sub-element is a terminal (leaf) it will return the data value(s)</p>
<p>the examples above would work on a data structure like this:</p>

<pre>  [person =&gt; [ [name =&gt; 'fred'],
               [phone_no =&gt; '1-800-111-2222'],
               [phone_no =&gt; '1-415-555-5555']]]
</pre>
<p>will return an array or single value depending on the context</p>
<p>[equivalent to <b>findval()</b>, except that only direct children (as opposed to all descendents) are checked]</p>
<p>paths can also be used, like this:</p>

<pre> @phones_nos = $struct-&gt;get('person/phone_no')
</pre>
<p><i>sget (sg)</i></p>

<pre>       Title: sget
     Synonym: sg
        Args: element str
      Return: ANY
     Example: $name = $person-&gt;sget('name');
     Example: $phone = $person-&gt;sget('phone_no');
     Example: $phone = $person-&gt;sget('department/person/name');
</pre>
<p>as <b>get</b> but always returns a single value</p>
<p>[equivalent to <b>sfindval()</b>, except that only direct children (as opposed to all descendents) are checked]</p>
<p><i>getl (gl getlist)</i></p>

<pre>       Title: gl
     Synonym: getl
     Synonym: getlist
        Args: element str[]
      Return: node[] or ANY[]
     Example: ($name, @phone) = $person-&gt;getl('name', 'phone_no');
</pre>
<p>returns the data values for a list of sub-elements of a node</p>
<p>[equivalent to <b>findvallist()</b>, except that only direct children (as opposed to all descendents) are checked]</p>
<p><i>getn (gn getnode)</i></p>

<pre>       Title: getn
     Synonym: gn
     Synonym: getnode
        Args: element str
      Return: node[]
     Example: $namestruct = $person-&gt;getn('name');
     Example: @pstructs = $person-&gt;getn('phone_no');
</pre>
<p>as <b>get</b> but returns the whole node rather than just the data value</p>
<p>[equivalent to <b>findnode()</b>, except that only direct children (as opposed to all descendents) are checked]</p>
<p><i>sgetmap (sgm)</i></p>

<pre>       Title: sgetmap
     Synonym: sgm
        Args: hash
      Return: hash
     Example: %h = $person-&gt;sgetmap('social-security-no'=&gt;'id', 
                                    'name'              =&gt;'label',
                                    'job'               =&gt;0,
                                    'address'           =&gt;'location');
</pre>
<p>returns a hash of key/val pairs based on the values of the data values of the subnodes in the current element; keys are mapped according to the hash passed (a value of '' or 0 will map an identical key/val).</p>
<p>no multivalued data elements are allowed</p>
<p><i>set (s)</i></p>

<pre>       Title: set
     Synonym: s
        Args: element str, datavalue ANY (list)
      Return: ANY
     Example: $person-&gt;set('name', 'fred');    # single val
     Example: $person-&gt;set('phone_no', $cellphone, $homephone);
</pre>
<p>sets the data value of an element for any node. if the element is multivalued, all the old values will be replaced with the new ones specified.</p>
<p>ordering will be preserved, unless the element specified does not exist, in which case, the new tag/value pair will be placed at the end.</p>
<p>for example, if we have a stag node $person</p>

<pre>  person:
    name: shuggy
    job:  bus driver
</pre>
<p>if we do this</p>

<pre>  $person-&gt;set('name', ());
</pre>
<p>we will end up with</p>

<pre>  person:
    job:  bus driver
</pre>
<p>then if we do this</p>

<pre>  $person-&gt;set('name', 'shuggy');
</pre>
<p>the 'name' node will be placed as the last attribute</p>

<pre>  person:
    job:  bus driver
    name: shuggy
</pre>
<p>You can also use <b>magic methods</b>, for example</p>

<pre>  $person-&gt;set_name('shuggy');
  $person-&gt;set_job('bus driver', 'poet');
  print $person-&gt;itext;
</pre>
<p>will print</p>

<pre>  person:
    name: shuggy
    job:  bus driver
    job:  poet
</pre>
<p>note that if the datavalue is a non-terminal node as opposed to a primitive value, then you have to do it like this:</p>

<pre>  $people  = Data::Stag-&gt;new(people=&gt;[
                                      [person=&gt;[[name=&gt;'Sherlock Holmes']]],
                                      [person=&gt;[[name=&gt;'Moriarty']]],
                                     ]);
  $address = Data::Stag-&gt;new(address=&gt;[
                                       [address_line=&gt;&quot;221B Baker Street&quot;],
                                       [city=&gt;&quot;London&quot;],
                                       [country=&gt;&quot;Great Britain&quot;]]);
  ($person) = $people-&gt;qmatch('person', (name =&gt; &quot;Sherlock Holmes&quot;));
  $person-&gt;set(&quot;address&quot;, $address-&gt;data);
</pre>
<p>If you are using XML data, you can set attributes like this:</p>

<pre>  $person-&gt;set('@'=&gt;[[id=&gt;$id],[foo=&gt;$foo]]);
</pre>
<p><i>unset (u)</i></p>

<pre>       Title: unset
     Synonym: u
        Args: element str, datavalue ANY
      Return: ANY
     Example: $person-&gt;unset('name');
     Example: $person-&gt;unset('phone_no');
</pre>
<p>prunes all nodes of the specified element from the current node</p>
<p>You can use <b>magic methods</b>, like this</p>

<pre>  $person-&gt;unset_name;
  $person-&gt;unset_phone_no;
</pre>
<p><i>free</i></p>

<pre>       Title: free
     Synonym: u
        Args: 
      Return: 
     Example: $person-&gt;free;
</pre>
<p>removes all data from a node. If that node is a subnode of another node, it is removed altogether</p>
<p>for instance, if we had the data below:</p>

<pre>  &lt;person&gt;
    &lt;name&gt;fred&lt;/name&gt;
    &lt;address&gt;
    ..
    &lt;/address&gt;
  &lt;/person&gt;
</pre>
<p>and called</p>

<pre>  $person-&gt;get_address-&gt;free
</pre>
<p>then the person node would look like this:</p>

<pre>  &lt;person&gt;
    &lt;name&gt;fred&lt;/name&gt;
  &lt;/person&gt;
</pre>
<p><i>add (a)</i></p>

<pre>       Title: add
     Synonym: a
        Args: element str, datavalues ANY[]
              OR
              Data::Stag
      Return: ANY
     Example: $person-&gt;add('phone_no', $cellphone, $homephone);
     Example: $person-&gt;add_phone_no('1-555-555-5555');
     Example: $dataset-&gt;add($person)
</pre>
<p>adds a datavalue or list of datavalues. appends if already existing, creates new element value pairs if not already existing.</p>
<p>if the argument is a stag node, it will add this node under the current one.</p>
<p>For example, if we have the following node in $dataset</p>

<pre> &lt;dataset&gt;
   &lt;person&gt;
     &lt;name&gt;jim&lt;/name&gt;
   &lt;/person&gt;
 &lt;/dataset&gt;
</pre>
<p>And then we add data to it:</p>

<pre>  ($person) = $dataset-&gt;qmatch('person', name=&gt;'jim');
  $person-&gt;add('phone_no', '555-1111', '555-2222');
</pre>
<p>We will be left with:</p>

<pre> &lt;dataset&gt;
   &lt;person&gt;
     &lt;name&gt;jim&lt;/name&gt;
     &lt;phone_no&gt;555-1111&lt;/phone_no&gt;
     &lt;phone_no&gt;555-2222&lt;/phone_no&gt;
   &lt;/person&gt;
 &lt;/dataset&gt;
</pre>
<p>The above call is equivalent to:</p>

<pre>  $person-&gt;add_phone_no('555-1111', '555-2222');
</pre>
<p>As well as adding data values, we can add whole nodes:</p>

<pre>  $dataset-&gt;add(person=&gt;[[name=&gt;&quot;fred&quot;],
                         [phone_no=&gt;&quot;555-3333&quot;]]);
</pre>
<p>Which is equivalent to</p>

<pre>  $dataset-&gt;add_person([[name=&gt;&quot;fred&quot;],
                        [phone_no=&gt;&quot;555-3333&quot;]]);
</pre>
<p>Remember, the value has to be specified as an array reference of nodes. In general, you should use the <b>addkid()</b> method to add nodes and used <b>add()</b> to add values</p>
<p><i>element (e name)</i></p>

<pre>       Title: element
     Synonym: e
     Synonym: name
        Args:
      Return: element str
     Example: $element = $struct-&gt;element
</pre>
<p>returns the <b>element name</b> of the current node.</p>
<p>This is illustrated in the different representation formats below</p>
<dl> 
<dt>sxpr</dt> 
<dd> <pre>  (element &quot;data&quot;)
    </pre> <p>or</p>  <pre>  (element
   (sub_element &quot;...&quot;))
    </pre> </dd> 
<dt>xml</dt> 
<dd> <pre>  &lt;element&gt;data&lt;/element&gt;
    </pre> <p>or</p>  <pre>  &lt;element&gt;
    &lt;sub_element&gt;...&lt;/sub_element&gt;
  &lt;/element&gt;
    </pre> </dd> 
<dt>perl</dt> 
<dd> <pre>  [element =&gt; $data ]
    </pre> <p>or</p>  <pre>  [element =&gt; [
                [sub_element =&gt; &quot;...&quot; ]]]
    </pre> </dd> 
<dt>itext</dt> 
<dd> <pre>  element: data
    </pre> <p>or</p>  <pre>  element:
    sub_element: ...
    </pre> </dd> 
<dt>indent</dt> 
<dd> <pre>  element &quot;data&quot;
    </pre> <p>or</p>  <pre>  element
    sub_element &quot;...&quot;
    </pre> </dd>
</dl>
<p><i>kids (k children)</i></p>

<pre>       Title: kids
     Synonym: k
     Synonym: children
        Args:
      Return: ANY or ANY[]
     Example: @nodes = $person-&gt;kids
     Example: $name = $namestruct-&gt;kids
</pre>
<p>returns the data value(s) of the current node; if it is a terminal node, returns a single value which is the data. if it is non-terminal, returns an array of nodes</p>
<p><i>addkid (ak addchild)</i></p>

<pre>       Title: addkid
     Synonym: ak
     Synonym: addchild
        Args: kid node
      Return: ANY
     Example: $person-&gt;addkid($job);
</pre>
<p>adds a new child node to a non-terminal node, after all the existing child nodes</p>
<p>You can use this method/procedure to add XML attribute data to a node:</p>

<pre>  $person-&gt;addkid(['@'=&gt;[[id=&gt;$id]]]);
</pre>
<p><i>subnodes</i></p>

<pre>       Title: subnodes
        Args: 
      Return: ANY[]
     Example: @nodes = $person-&gt;subnodes
</pre>
<p>returns the child nodes; returns empty list if this is a terminal node</p>
<p><i>ntnodes</i></p>

<pre>       Title: ntnodes
        Args: 
      Return: ANY[]
     Example: @nodes = $person-&gt;ntnodes
</pre>
<p>returns all non-terminal children of current node</p>
<p><i>tnodes</i></p>

<pre>       Title: tnodes
        Args: 
      Return: ANY[]
     Example: @nodes = $person-&gt;tnodes
</pre>
<p>returns all terminal children of current node</p> <h3>QUERYING AND ADVANCED DATA MANIPULATION</h3>
<p><i>ijoin (j)</i></p>

<pre>       Title: ijoin
     Synonym: j
     Synonym: ij
        Args: element str, key str, data Node
      Return: undef
</pre>
<p>does a relational style inner join - see previous example in this doc</p>
<p>key can either be a single node name that must be shared (analogous to SQL INNER JOIN .. USING), or a key1=key2 equivalence relation (analogous to SQL INNER JOIN ... ON)</p>
<p><i>qmatch (qm)</i></p>

<pre>       Title: qmatch
     Synonym: qm
        Args: return-element str, match-element str, match-value str
      Return: node[]
     Example: @persons = $s-&gt;qmatch('person', 'name', 'fred');
     Example: @persons = $s-&gt;qmatch('person', (job=&gt;'bus driver'));
</pre>
<p>queries the node tree for all elements that satisfy the specified key=val match - see previous example in this doc</p>
<p>for those inclined to thinking relationally, this can be thought of as a query that returns a stag object:</p>

<pre>  SELECT &lt;return-element&gt; FROM &lt;stag-node&gt; WHERE &lt;match-element&gt; = &lt;match-value&gt;
</pre>
<p>this always returns an array; this means that calling in a scalar context will return the number of elements; for example</p>

<pre>  $n = $s-&gt;qmatch('person', (name=&gt;'fred'));
</pre>
<p>the value of $n will be equal to the number of persons called fred</p>
<p><i>tmatch (tm)</i></p>

<pre>       Title: tmatch
     Synonym: tm
        Args: element str, value str
      Return: bool
     Example: @persons = grep {$_-&gt;tmatch('name', 'fred')} @persons
</pre>
<p>returns true if the the value of the specified element matches - see previous example in this doc</p>
<p><i>tmatchhash (tmh)</i></p>

<pre>       Title: tmatchhash
     Synonym: tmh
        Args: match hashref
      Return: bool
     Example: @persons = grep {$_-&gt;tmatchhash({name=&gt;'fred', hair_colour=&gt;'green'})} @persons
</pre>
<p>returns true if the node matches a set of constraints, specified as hash.</p>
<p><i>tmatchnode (tmn)</i></p>

<pre>       Title: tmatchnode
     Synonym: tmn
        Args: match node
      Return: bool
     Example: @persons = grep {$_-&gt;tmatchnode([person=&gt;[[name=&gt;'fred'], [hair_colour=&gt;'green']]])} @persons
</pre>
<p>returns true if the node matches a set of constraints, specified as node</p>
<p><i>cmatch (cm)</i></p>

<pre>       Title: cmatch
     Synonym: cm
        Args: element str, value str
      Return: bool
     Example: $n_freds = $personset-&gt;cmatch('name', 'fred');
</pre>
<p>counts the number of matches</p>
<p><i>where (w)</i></p>

<pre>       Title: where
     Synonym: w
        Args: element str, test CODE
      Return: Node[]
     Example: @rich_persons = $data-&gt;where('person', sub {shift-&gt;get_salary &gt; 100000});
</pre>
<p>the tree is queried for all elements of the specified type that satisfy the coderef (must return a boolean)</p>

<pre>  my @rich_dog_or_cat_owners =
    $data-&gt;where('person',
                 sub {my $p = shift;
                      $p-&gt;get_salary &gt; 100000 &amp;&amp;
                      $p-&gt;where('pet',
                                sub {shift-&gt;get_type =~ /(dog|cat)/})});
</pre>
<p><i>iterate (i)</i></p>

<pre>       Title: iterate
     Synonym: i
        Args: CODE
      Return: Node[]
     Example: $data-&gt;iterate(sub {
                                 my $stag = shift;
                                 my $parent = shift;
                                 if ($stag-&gt;element eq 'pet') {
                                     $parent-&gt;set_pet_name($stag-&gt;get_name);
                                 }
                             });
</pre>
<p>iterates through whole tree calling the specified subroutine.</p>
<p>the first arg passed to the subroutine is the stag node representing the tree at that point; the second arg is for the parent.</p>
<p>for instance, the example code above would turn this</p>

<pre>  (person
   (name &quot;jim&quot;)
   (pet
    (name &quot;fluffy&quot;)))
</pre>
<p>into this</p>

<pre>  (person
   (name &quot;jim&quot;)
   (pet_name &quot;fluffy&quot;)
   (pet
    (name &quot;fluffy&quot;)))
</pre>
<p><i>maptree</i></p>

<pre>       Title: maptree
        Args: CODE
      Return: Node[]
     Example: $data-&gt;maptree(sub {
                                 my $stag = shift;
                                 my $parent = shift;
                                 if ($stag-&gt;element eq 'pet') {
                                     [pet=&gt;$stag-&gt;sget_foo]
                                 }
                                 else {
                                     $stag
                                 }
                             });
</pre> <h3>MISCELLANEOUS METHODS</h3>
<p><i>duplicate (d)</i></p>

<pre>       Title: duplicate
     Synonym: d
        Args:
      Return: Node
     Example: $node2 = $node-&gt;duplicate;
</pre>
<p>does a deep copy of a stag structure</p>
<p><i>isanode</i></p>

<pre>       Title: isanode
        Args:
      Return: bool
     Example: if (stag_isanode($node)) { ... }
</pre>
<p><i>hash</i></p>

<pre>       Title: hash
        Args:
      Return: hash
     Example: $h = $node-&gt;hash;
</pre>
<p>turns a tree into a hash. all data values will be arrayrefs</p>
<p><i>pairs</i></p>

<pre>       Title: pairs
</pre>
<p>turns a tree into a hash. all data values will be scalar (IMPORTANT: this means duplicate values will be lost)</p>
<p><i>write</i></p>

<pre>       Title: write
        Args: filename str, format str[optional]
      Return:
     Example: $node-&gt;write(&quot;myfile.xml&quot;);
     Example: $node-&gt;write(&quot;myfile&quot;, &quot;itext&quot;);
</pre>
<p>will try and guess the format from the extension if not specified</p>
<p><i>xml</i></p>

<pre>       Title: xml
        Args: filename str, format str[optional]
      Return:
     Example: $node-&gt;write(&quot;myfile.xml&quot;);
     Example: $node-&gt;write(&quot;myfile&quot;, &quot;itext&quot;);
        Args:
      Return: xml str
     Example: print $node-&gt;xml;
</pre> <h3>XML METHODS</h3>
<p><i>xslt</i></p>

<pre>       Title: xslt
        Args: xslt_file str
      Return: Node
     Example: $new_stag = $stag-&gt;xslt('mytransform.xsl');
</pre>
<p>transforms a stag tree using XSLT</p>
<p><i>xsltstr</i></p>

<pre>       Title: xsltstr
        Args: xslt_file str
      Return: str
     Example: print $stag-&gt;xsltstr('mytransform.xsl');
</pre>
<p>As above, but returns the string of the resulting transform, rather than a stag tree</p>
<p><i>sax</i></p>

<pre>       Title: sax
        Args: saxhandler SAX-CLASS
      Return:
     Example: $node-&gt;sax($mysaxhandler);
</pre>
<p>turns a tree into a series of SAX events</p>
<p><i>xpath (xp tree2xpath)</i></p>

<pre>       Title: xpath
     Synonym: xp
     Synonym: tree2xpath
        Args:
      Return: xpath object
     Example: $xp = $node-&gt;xpath; $q = $xp-&gt;find($xpathquerystr);
</pre>
<p><i>xpquery (xpq xpathquery)</i></p>

<pre>       Title: xpquery
     Synonym: xpq
     Synonym: xpathquery
        Args: xpathquery str
      Return: Node[]
     Example: @nodes = $node-&gt;xqp($xpathquerystr);
</pre> <h2>STAG SCRIPTS</h2>
<p>The following scripts come with the stag module</p>
<dl> 
<dt>stag-autoschema.pl</dt> 
<dd>writes the implicit stag-schema for a stag file</dd> 
<dt>stag-db.pl</dt> 
<dd>persistent storage and retrieval for stag data (xml, sxpr, itext)</dd> 
<dt>stag-diff.pl</dt> 
<dd>finds the difference between two stag files</dd> 
<dt>stag-drawtree.pl</dt> 
<dd>draws a stag file (xml, itext, sxpr) as a PNG diagram</dd> 
<dt>stag-filter.pl</dt> 
<dd>filters a stag file (xml, itext, sxpr) for nodes of interest</dd> 
<dt>stag-findsubtree.pl</dt> 
<dd>finds nodes in a stag file</dd> 
<dt>stag-flatten.pl</dt> 
<dd>turns stag data into a flat table</dd> 
<dt>stag-grep.pl</dt> 
<dd>filters a stag file (xml, itext, sxpr) for nodes of interest</dd> 
<dt>stag-handle.pl</dt> 
<dd>streams a stag file through a handler into a writer</dd> 
<dt>stag-join.pl</dt> 
<dd>joins two stag files together based around common key</dd> 
<dt>stag-mogrify.pl</dt> 
<dd>mangle stag files</dd> 
<dt>stag-parse.pl</dt> 
<dd>parses a file and fires events (e.g. sxpr to xml)</dd> 
<dt>stag-query.pl</dt> 
<dd>aggregare queries</dd> 
<dt>stag-split.pl</dt> 
<dd>splits a stag file (xml, itext, sxpr) into multiple files</dd> 
<dt>stag-splitter.pl</dt> 
<dd>splits a stag file into multiple files</dd> 
<dt>stag-view.pl</dt> 
<dd>draws an expandable Tk tree diagram showing stag data</dd>
</dl>
<p>To get more documentation, type</p>

<pre>  stag_&lt;script&gt; -h
</pre> <h2>BUGS</h2>
<p>none known so far, possibly quite a few undocumented features!</p>
<p>Not a bug, but the underlying default datastructure of nested arrays is more heavyweight than it needs to be. More lightweight implementations are possible. Some time I will write a C implementation.</p> <h2>WEBSITE</h2>
<p>&lt;http://stag.sourceforge.net&gt;</p> <h2>AUTHOR</h2>
<p>Chris Mungall &lt;<i>cjm AT fruitfly DOT org</i>&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 Chris Mungall</p>
<p>This module is free software. You may distribute this module under the same terms as perl itself</p>

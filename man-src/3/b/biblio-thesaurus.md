---
title: "Biblio::Thesaurus(3)"
name: "biblio-thesaurus"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biblio-thesaurus/"
description: "Biblio::Thesaurus – Perl extension for managing ISO thesaurus"
---

<p>Biblio::Thesaurus – Perl extension for managing ISO thesaurus</p> <h2>SYNOPSIS</h2>
<pre><code>  use Biblio::Thesaurus;
  $obj = thesaurusNew();
  $obj = thesaurusLoad('iso-file');
  $obj = thesaurusRetrieve('storable-file');
  $obj = thesaurusMultiLoad('iso-file1','iso-file2',...);
  $obj-&gt;save('iso-file');
  $obj-&gt;storeOn('storable-file');
  $obj-&gt;addTerm('term');
  $obj-&gt;addRelation('term','relation','term1',...,'termn');
  $obj-&gt;deleteTerm('term');
  $obj-&gt;isDefined('term');
  $obj-&gt;describe( { rel='NT', desc="Narrow Term", lang=&gt;"UK" } );
  $obj-&gt;addInverse('Relation1','Relation2');
  $obj-&gt;order('rela1', 'rel2', ....);
  @order = $obj-&gt;order();
  $obj-&gt;languages('l1', 'l2', ....);
  @langs = $obj-&gt;languages();
  $obj-&gt;baselang('l');
  $lang = $obj-&gt;baselang();
  $obj-&gt;topName('term');
  $term = $obj-&gt;topName();
  $html = $obj-&gt;navigate(+{configuration},%parameters);
  $html = $obj-&gt;getHTMLTop();
  $output = $obj-&gt;downtr(\%handler);
  $output = $obj-&gt;downtr(\%handler,'term', ... );
  $obj-&gt;appendThesaurus("iso-file");
  $obj-&gt;appendThesaurus($tobj);
  $obj-&gt;tc('term', 'relation1', 'relation2');
  $obj-&gt;depth_first('term', 2, "NT", "UF")
  $latex = $obj-&gt;toTex( ...)
  $xml   = $obj-&gt;toXml( ...)</code></pre><h2>ABSTRACT</h2>
<p>This module provides transparent methods to maintain Thesaurus files. The module uses a subset from ISO 2788 which defines some standard features to be found on thesaurus files. The module also supports multilingual thesaurus and some extensions to the ISOs standard.</p> <h2>DESCRIPTION</h2>
<p>A Thesaurus is a classification structure. We can see it as a graph where nodes are terms and the vertices are relations between terms.</p>
<p>This module provides transparent methods to maintain Thesaurus files. The module uses a subset from ISO 2788 which defines some standard features to be found on thesaurus files. This ISO includes a set of relations that can be seen as standard but, this program can use user defined ones. So, it can be used on ISO or not ISO thesaurus files.</p> <h2>File Structure</h2>
<p>Thesaurus used with this module are standard ASCII documents. This file can contain processing instructions, comments or term definitions. The instructions area is used to define new relations and mathematical properties between them.</p>
<p>We can see the file with this structure:</p>

<pre>   ______________
  |              |
  |    HEADER    | --&gt; Can contain, only, processing instructions,
  |______________|     comment or empty lines.
  |              |
  |  Def Term 1  | --&gt; Each term definition should be separated
  |              |     from each other with an empty line.
  |  Def Term 2  |
  |              |
  |     .....    |
  |              |
  |  Def Term n  |
  |______________|
</pre>
<p>Comments can appear on any line. Meanwhile, the comment character (<b>#</b>) should be the first character on the line (with no spaces before). Comments line span to the end of the line (until the first carriage return).</p>
<p>Processing instructions lines, like comments, should start with the percent sign (<b>%</b>). We describe these instructions later on this document.</p>
<p>Terms definitions can't contain any empty line because they are used to separate definitions from each other. On the first line of term definition record should appear the defined term. Next lines defines relations with other terms. The first characters should be an abbreviation of the relation (on upper case) and spaces. Then, should appear a comma separated list of terms.</p>
<p>There can be more than one line with the same relation. Thesaurus module will concatenate the lists. If you want to continue a list on the next line you can repeat the relation term of leave some spaces between the start of the line and the terms list.</p>
<p>Here is an example:</p>

<pre>  Animal
  NT cat, dog, cow
     fish, ant
  NT camel
  BT Life being
  cat
  BT Animal
  SN domestic animal to be kicked when
     anything bad occurs.
</pre>
<p>There can be defined a special term (&quot;_top_&quot;). It should be used when you want a top tree for thesaurus navigation. So, we normally define the &quot;_top_&quot; term with the more interesting terms to be navigated.</p>
<p>The <b>ISO</b> subset used are:</p>
<dl> 
<dt><b>TT</b> - Top Term</dt> 
<dd>The broadest term we can define about the current term.</dd> 
<dt><b>NT</b> - Narrower Term</dt> 
<dd>Terms more specific than current term.</dd> 
<dt><b>BT</b> - Broader Term</dt> 
<dd>More generic terms than current term.</dd> 
<dt><b>USE</b> - Synonym</dt> 
<dd>Another chances when finding a Synonym.</dd> 
<dt><b>UF</b> - Quasi-Synonym</dt> 
<dd>Terms that are no synonyms of current term but can be used, sometimes with that meaning.</dd> 
<dt><b>RT</b> - Related Term</dt> 
<dd>Related term that can't be inserted on any other category.</dd> 
<dt><b>SN</b> - Scope Note</dt> 
<dd>Text. Note of context of the current term. Use for definitions or comments about the scope you are using that term.</dd>
</dl> <h3>Processing Instructions</h3>
<p>Processing instructions, as said before, are written on a line starting with the percent sign. Current commands are:</p>
<dl> 
<dt><b>top</b></dt> 
<dd>When presenting a thesaurus, we need a term, to know where to start. Normally, we want the thesaurus to have some kind of top level, where to start navigating. This command specifies that term, the term that should be used when no term is specified. <p>Example:</p>  <pre>  %top Contents
  Contents
  NT Biography ...
  RT ...
    </pre> </dd> 
<dt><b>enc</b>oding</dt> 
<dd>This command defines the encoding used in the thesaurus file. <p>Example:</p>  <pre> %enc utf8
    </pre> </dd> 
<dt><b>inv</b>erse</dt> 
<dd>This command defines the mathematic inverse of the relation. That is, if you define &quot;inverse A B&quot; and you know that &quot;foo&quot; is related by &quot;A&quot; with &quot;bar&quot;, then, &quot;bar&quot; is related by &quot;B&quot; with &quot;foo&quot;. <p>Example:</p>  <pre>  %inv BT NT
  %inverse UF USE
    </pre> </dd> 
<dt><b>desc</b>ription</dt> 
<dd>This command defines a description for some relation class. These descriptions are used when outputting thesaurus on HTML. <p>Example:</p>  <pre>  %desc SN Note of Scope
  %description IOF Instance of
    </pre> <p>If you are constructing a multilingual thesaurus, you will want to translate the relation class description. To do this, you should use the &quot;description&quot; command with the language in from of it:</p>  <pre>  %desc[PT] SN Nota de Contexto
  %description[PT] IOF Instancia de
    </pre> </dd> 
<dt><b>ext</b>ernals</dt> 
<dd>This defines classes that does not relate terms but, instead, relate a term with some text (a scope note, an url, etc.). This can be used like this:  <pre>  %ext SN URL
  %externals SN URL
    </pre> <p>Note that you can specify more than one relation type per line.</p> </dd> 
<dt><b>lang</b>uages</dt> 
<dd>This other command permits the construction of a multilingual thesaurus. TO specify languages classifiers (like PT, EN, FR, and so on) you can use one of these lines:  <pre>  %lang PT EN FR
  %languages PT EN FR
    </pre> <p>To describe (legend) the language names, you should use the <b>description</b> command, so, you could append:</p>  <pre>  %description PT Portuguese
  %description EN English
  %description FR French
    </pre> </dd> 
<dt><b>baselang</b>uage</dt> 
<dd>This one makes it possible to explicitly name the base language for the thesaurus. This command should be used with the &quot;description&quot; one, to describe the language name. Here is a simple example:  <pre>  %baselang PT
  %languages EN FR
  %description PT Portuguese
  %description EN English
  %description FR French
    </pre> </dd>
</dl> <h3>I18N</h3>
<p>Internationalization functions, &quot;languages&quot; and &quot;setLanguage&quot; should be used before any other function or constructor. Note that when loading a saved thesaurus, descriptions defined on that file will be not translated. That's important!</p>

<pre>  interfaceLanguages()
</pre>
<p>This function returns a list of languages that can be used on the current Thesaurus version.</p>

<pre>  interfaceSetLanguage( &lt;lang-name&gt; )
</pre>
<p>This function turns on the language specified. So, it is the first function you should call when using this module. By default, it uses Portuguese. Future version can change this, so you should call it any way.</p> <h2>API</h2>
<p>This module uses a perl object oriented model programming, so you must create an object with one of the &quot;thesaurusNew&quot;, &quot;thesaurusLoad&quot; or &quot;thesaurusRetrieve&quot; commands. Next commands should be called using the <b>OO</b> fashion.</p> <h2>Constructors</h2> <h3>thesaurusNew</h3>
<p>To create an empty thesaurus object. The returned newly created object contains the inversion properties from the ISO classes and some stub descriptions for the same classes.</p> <h3>thesaurusLoad</h3>
<p>To use the &quot;thesaurusLoad&quot; function, you must supply a file name. This file name should correspond to the ISO ASCII file as defined on earlier sections. It returns the object with the contents of the file. If the file does not defined relations and descriptions about the ISO classes, they are added.</p>
<p>Also,</p>

<pre>  $obj = thesaurusLoad({ completed =&gt; 1}, 'iso-file');
</pre>
<p>can be used to say that the thesaurus needs <b>not</b> to be complete after load.</p> <h3>thesaurusMultiLoad</h3>
<p>You can join different thesaurus ISO files using this function:</p>

<pre>  $obj = thesaurusMultiLoad('iso-file1','iso-file2',...);
</pre> <h3>appendThesaurus</h3>
<p>You can also append a thesaurus ISO (or another thesaurus object) to a loaded thesaurus. For that, use one of:</p>

<pre>  $obj-&gt;appendThesaurus(&quot;iso-file&quot;);
  $obj-&gt;appendThesaurus( $other_thesaurus_object );
</pre> <h3>thesaurusLoadM</h3>
<p>This method is used to load a thesaurus on the meta-thesaurus format. This is still under development.</p> <h3>thesaurusRetrieve</h3>
<p>Everybody knows that text access and parsing of files is not efficient. So, this module can save and load thesaurus from Storable files. This function should receive a file name from a file which was saved using the &quot;storeOn&quot; function.</p> <h2>Methods</h2> <h3>save</h3>
<p>This method dumps the object on an ISO ASCII file. Note that the sequence &quot;thesaurusLoad&quot;, &quot;save&quot; is not the identity function. Comments are removed and processing instructions can be added. To use it, you should supply a file name.</p>
<p>Note: if the process fails, this method will return 0. Any other method die when failing to save on a file.</p> <h3>meta2str</h3>
<p>This method returns the ISO ascii description of the metadata.</p> <h3>storeOn</h3>
<p>This method saves the thesaurus object in Storable format. You should use it when you want to load with the &quot;thesaurusRetrieve&quot; function.</p> <h3>addTerm</h3>
<p>You can add terms definitions using the perl API. This method adds a term on the thesaurus. Note that if that term already exists, all its relations will be deleted.</p> <h3>all_terms</h3>
<p>Returns an array with all terms for the thesaurus base language. NOTE: this function is deprecated. Use allTerms instead.</p> <h3>allTerms</h3>
<p>Returns an array with all terms for the thesaurus base language.</p> <h3>topName</h3>
<p>Returns the term in the top of the thesaurus, or defined a new one if called with an argument.</p> <h3>top_name</h3>
<p>Deprecated. See &quot;&lt;topName&quot;&gt;;</p> <h3>addRelation</h3>
<p>To add relations to a term, use this method. It can be called again and again. Previous inserted relations will not be deleted. This method can be used with a list of terms for the relation like:</p>

<pre>  $obj-&gt;addRelation('Animal','NT','cat','dog','cow','camel');
</pre>
<p>Note: After you add a big amount of relations, autocomplete the thesaurus using the $obj-&gt;<b>complete()</b> method. Completing after each relation addiction is time and cpu consuming.</p> <h3>hasRelation</h3>
<p>Checks if a specific relation exists in the Thesaurus:</p>

<pre>  if ($obj-&gt;hasRelation('Animal','NT','cat')) { ... }
</pre>
<p>You can check if a term has a relation &quot;X&quot; with anything:</p>

<pre>  if ($obj-&gt;hasRelation('Animal','SN')) { ... }
</pre> <h3>deleteRelation</h3>
<pre>  $obj-&gt;deleteRelation('Animal','NT','cat','dog','cow','camel');
</pre> <h3>deleteTerm</h3>
<p>Use this method to remove all references of the term supplied. Note that <b>all</b> references will be deleted.</p> <h3>describe</h3>
<p>You can use this method to describe some relation class. You can use it to change the description of an existing class (like the ISO ones) or to define a new class.</p> <h3>isDefined</h3>
<p>Use this method to check if a term exists in the thesaurus.</p> <h3>setExternal</h3>
<p>Use this method to define that a relation is &quot;extern&quot;.</p> <h3>isExternal</h3>
<p>Use this method to check if a relation is &quot;extern&quot;.</p> <h3>isLanguage</h3>
<p>Use this method to check if a relation is a Language.</p> <h3>getdefinition</h3>
<p>Deprecated. Use &quot;&lt;getDefinition&quot;</p> <h3>getDefinition</h3>
<p>Returns the definition for a term. The definition is a feature structure containing the term information.</p> <h3>getDescription</h3>
<p>Given a relation name and a language (or the default will be used), it returns the description for that relation.</p> <h3>relations</h3>
<p>Call this method with a term, and it returns a list of the relations defined for that term.</p> <h3>addInverse</h3>
<p>This method should be used to describe the inversion property to relation classes. Note that if there is some previous property about any of the relations, it will de deleted. If any of the relations does not exist, it will be added.</p> <h3>order</h3>
<p>With this method you can define (and access) the order of classes. This order is used whenever you call a dump function, or the navigation CGI.</p> <h3>navigate</h3>
<p>This function is a some what type of CGI included on a object method. You must supply an associative array of CGI parameters. This method prints an HTML thesaurus for Web Navigation.</p>
<p>The typical thesaurus navigation CGI is:</p>

<pre>  #!/usr/bin/perl -w
  use CGI qw/:standard/;
  use Biblio::Thesaurus;
  print header;
  for (param()) { $arg{$_} = param($_) }
  $thesaurus = thesaurusLoad(&quot;thesaurus_file&quot;);
  print $thesaurus-&gt;navigate(%arg);
</pre>
<p>This method can receive, as first argument, a reference to an associative array with some configuration variables like what relations to be expanded and what language to be used by default.</p>
<p>So, in the last example we could write</p>

<pre>  $thesaurus-&gt;navigate(+{expand=&gt;['NT', 'USE'],
                         lang  =&gt;'EN'})
</pre>
<p>meaning that the structure should show two levels of 'NT' and 'USE' relations, and that it should use the English language.</p>
<p>These options include:</p>
<dl> 
<dt>capitalize</dt> 
<dd>try to capitalize terms when they are the title of the page.</dd> 
<dt>expand</dt> 
<dd>a reference to a list of relations that should be expanded at first level; Defaults to the empty list.</dd> 
<dt>title</dt> 
<dd>can be &quot;yes&quot; or &quot;no&quot;. If it is &quot;no&quot;, the current term will not be shown as a title; Defaults to &quot;yes&quot;.</dd> 
<dt>scriptname</dt> 
<dd>the name of the script the links should point on. Defaults to current page name.</dd> 
<dt>level1hide</dt> 
<dd>a reference to a list of relations to do not show on the first level. Defaults to the empty list. Useful to hide the 'LEN' relation when using Library::Simple.</dd> 
<dt>level2size</dt> 
<dd>the number of terms to be shown on each second level relation; Defaults to 0 (all terms).</dd> 
<dt>level2hide</dt> 
<dd>a reference to a list of relations to do not show on the second level. Defaults to the empty list.</dd> 
<dt>topic_name</dt> 
<dd>the name of the topic CGI parameter (default: &quot;t&quot;)</dd>
</dl> <h3>dumpHTML</h3>
<p>This method returns a big string containing all the thesaurus in HTML. It is mainly used for debug.</p> <h3>getHTMLTop</h3>
<p>This method returns the HTML needed for the top level of the browsing thesaurus. It can be useful when putting a top level on the first page of a portal.</p> <h3>complete</h3>
<p>This function completes the thesaurus based on the invertibility properties. This operation is only needed when adding terms and relations by this API. Whenever the system loads a thesaurus ISO file, it is completed.</p> <h3>baselang</h3>
<p>Use this method to set or retrieve the base language of the thesaurus. If no baselang is provided, the value &quot;_&quot; is returned</p> <h3>downtr</h3>
<p>The &quot;downtr&quot; method is used to produce something from a set of terms. When no term is given, the all thesaurus is taken. It should be passed as argument a term and an associative array (handler) with anonymous subroutines that process each relation. These functions can use the pre-instantiated variables $term, $rel, @terms. The handler can have three special functions: &quot;-default&quot; (default handler for relations that don't have a defined function in the handler), &quot;-eachTerm&quot; executed with each term output (received as $_), and &quot;-end&quot; executed over the output of the the other functions (received as $_),</p>
<p>If a &quot;-order&quot; array reference is provided, the correspondent order of the relations will be used.</p>
<p>Example:</p>

<pre>   $the-&gt;downtr( { NT       =&gt; sub{ &quot;&quot;},    #Do nothing with NT relations
                   -default =&gt; sub{ print &quot;$rel&quot;, join(&quot;,&quot;,@terms) }
                 },
                 &quot;frog&quot; );
   print $thesaurus-&gt;downtr(
     {-default  =&gt; sub { &quot;\n$rel \t&quot;.join(&quot;\n\t&quot;,@terms)},
      -eachTerm =&gt; sub { &quot;\n______________ $term $_&quot;},
      -end      =&gt; sub { &quot;Thesaurus :\n $_ \nFIM\n&quot;},
      -order    =&gt; [&quot;BT&quot;,&quot;NT&quot;,&quot;RT&quot;],
     });
</pre>
<p>Both functions return a output value: the concatenation of the internal values (but functions can also work with side effects)</p> <h3>depth_first</h3>
<p>The &quot;depth_first&quot; method is used to get the list of terms (in fact the tree of terms) related with $term by relations @r up to the level $lev</p>

<pre>  $hashref = $the-&gt;depth_first($term ,$lev, @r)
  $hashref = $the-&gt;depth_first(&quot;frog&quot;, 2, &quot;NT&quot;,&quot;UF&quot;)
</pre>
<p>$lev should be an integer greater then 0.</p> <h3>tc transitive closure</h3>
<p>The &quot;tc&quot; method is used to eval the transitive closure of the relations @r starting from a term $term</p>

<pre>  $the-&gt;tc($term , @r)
  $the-&gt;tc(&quot;frog&quot;, &quot;NT&quot;,&quot;UF&quot;)
</pre> <h3>terms</h3>
<p>The &quot;terms&quot; method is used to get all the terms related by relations @r with $term</p>

<pre>  $the-&gt;terms($term , @r);
  $the-&gt;terms(&quot;frog&quot;, &quot;NT&quot;, &quot;UF&quot;);
</pre> <h3>toTex</h3>
<p>Writes a thesaurus in LaTeX format... The first argument is used to pass a tag substitution hash. It uses downtr function to make the translation; a downtr handler can be given to tune some transformations details...</p>

<pre>  print $thesaurus-&gt;toTex(
         {EN=&gt;[&quot;\\\\\\emph{Ingles} -- &quot;,&quot;&quot;]},
         {FR =&gt; sub{&quot;&quot;}})
</pre> <h3>toXml</h3>
<p>This method writes a thesaurus in XML format... The first argument is used fo pass a tag substitution hash. It uses downtr function to make the translation; a downtr handler can be given to tune some transformations details...</p>

<pre>  print $thesaurus-&gt;toXml();
</pre> <h3>toJson</h3>
<p>Returns a JSON tree based on NT relation. Other relation can be supplied as an argument. Future versions might include language selection.</p>

<pre>  print $thesaurus-&gt;toJson();
</pre> <h3>toHash</h3>
<p>Returns a Hash reference with a tree based on NT relation. Other relation can be supplied as an argument. Future versions might include language selection.</p>

<pre>  print $thesaurus-&gt;toHash();
</pre> <h2>AUTHOR</h2>
<p>Alberto Simoes, &lt;albie@alfarrabio.di.uminho.pt&gt;</p>
<p>Jos� Joao Almeida, &lt;jj@di.uminho.pt&gt;</p>
<p>Sara Correia, &lt;sara.correia@portugalmail.com&gt;</p>
<p>This module is included in the Natura project. You can visit it at http://natura.di.uminho.pt, and access the SVN tree.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2000-2012 Project Natura.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>The example thesaurus file (&quot;examples/thesaurus&quot;),</p>
<p>Manpages:</p>

<pre>  Biblio::WebPortal(3)
  Biblio::Catalog(3)
  Biblio::Catalog::Bibtex(3)
  perl(1) manpages.
</pre> <h3>loading from Iso 2788 =head2 building a thesaurus with internal constructors =head2 writing a thesaurus in another format</h3>

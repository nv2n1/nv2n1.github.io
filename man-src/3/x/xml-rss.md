---
title: "XML::RSS(3)"
name: "xml-rss"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-rss/"
description: "XML::RSS – creates and updates RSS files"
---

<p>XML::RSS – creates and updates RSS files</p> <h2>VERSION</h2>
<p>version 1.65</p> <h2>SYNOPSIS</h2>
<pre><code> # create an RSS 1.0 file (http://purl.org/rss/1.0/)
 use XML::RSS;
 my $rss = XML::RSS-&gt;new(version =&gt; '1.0');
 $rss-&gt;channel(
   title        =&gt; "freshmeat.net",
   link         =&gt; "http://freshmeat.net",
   description  =&gt; "the one-stop-shop for all your Linux software needs",
   dc =&gt; {
     date       =&gt; '2000-08-23T07:00+00:00',
     subject    =&gt; "Linux Software",
     creator    =&gt; 'scoop@freshmeat.net',
     publisher  =&gt; 'scoop@freshmeat.net',
     rights     =&gt; 'Copyright 1999, Freshmeat.net',
     language   =&gt; 'en-us',
   },
   syn =&gt; {
     updatePeriod     =&gt; "hourly",
     updateFrequency  =&gt; "1",
     updateBase       =&gt; "1901-01-01T00:00+00:00",
   },
   taxo =&gt; [
     'http://dmoz.org/Computers/Internet',
     'http://dmoz.org/Computers/PC'
   ]
 );
 $rss-&gt;image(
   title  =&gt; "freshmeat.net",
   url    =&gt; "http://freshmeat.net/images/fm.mini.jpg",
   link   =&gt; "http://freshmeat.net",
   dc =&gt; {
     creator  =&gt; "G. Raphics (graphics at freshmeat.net)",
   },
 );
 $rss-&gt;add_item(
   title       =&gt; "GTKeyboard 0.85",
   link        =&gt; "http://freshmeat.net/news/1999/06/21/930003829.html",
   description =&gt; "GTKeyboard is a graphical keyboard that ...",
   dc =&gt; {
     subject  =&gt; "X11/Utilities",
     creator  =&gt; "David Allen (s2mdalle at titan.vcu.edu)",
   },
   taxo =&gt; [
     'http://dmoz.org/Computers/Internet',
     'http://dmoz.org/Computers/PC'
   ]
 );
 $rss-&gt;textinput(
   title        =&gt; "quick finder",
   description  =&gt; "Use the text input below to search freshmeat",
   name         =&gt; "query",
   link         =&gt; "http://core.freshmeat.net/search.php3",
 );
 # Optionally mixing in elements of a non-standard module/namespace
 $rss-&gt;add_module(prefix=&gt;'my', uri=&gt;'http://purl.org/my/rss/module/');
 $rss-&gt;add_item(
   title       =&gt; "xIrc 2.4pre2",
   link        =&gt; "http://freshmeat.net/projects/xirc/",
   description =&gt; "xIrc is an X11-based IRC client which ...",
   my =&gt; {
     rating    =&gt; "A+",
     category  =&gt; "X11/IRC",
   },
 );
  $rss-&gt;add_item (title=&gt;$title, link=&gt;$link, slash=&gt;{ topic=&gt;$topic });
 # create an RSS 2.0 file
 use XML::RSS;
 my $rss = XML::RSS-&gt;new (version =&gt; '2.0');
 $rss-&gt;channel(title          =&gt; 'freshmeat.net',
               link           =&gt; 'http://freshmeat.net',
               language       =&gt; 'en',
               description    =&gt; 'the one-stop-shop for all your Linux software needs',
               rating         =&gt; '(PICS-1.1 "http://www.classify.org/safesurf/" 1 r (SS~~000 1))',
               copyright      =&gt; 'Copyright 1999, Freshmeat.net',
               pubDate        =&gt; 'Thu, 23 Aug 1999 07:00:00 GMT',
               lastBuildDate  =&gt; 'Thu, 23 Aug 1999 16:20:26 GMT',
               docs           =&gt; 'http://www.blahblah.org/fm.cdf',
               managingEditor =&gt; 'scoop@freshmeat.net',
               webMaster      =&gt; 'scoop@freshmeat.net'
               );
 $rss-&gt;image(title       =&gt; 'freshmeat.net',
             url         =&gt; 'http://freshmeat.net/images/fm.mini.jpg',
             link        =&gt; 'http://freshmeat.net',
             width       =&gt; 88,
             height      =&gt; 31,
             description =&gt; 'This is the Freshmeat image stupid'
             );
 $rss-&gt;add_item(title =&gt; "GTKeyboard 0.85",
        # creates a guid field with permaLink=true
        permaLink  =&gt; "http://freshmeat.net/news/1999/06/21/930003829.html",
        # alternately creates a guid field with permaLink=false
        # guid     =&gt; "gtkeyboard-0.85"
        enclosure   =&gt; { url=&gt;$url, type=&gt;"application/x-bittorrent" },
        description =&gt; 'blah blah'
);
 $rss-&gt;textinput(title =&gt; "quick finder",
                 description =&gt; "Use the text input below to search freshmeat",
                 name  =&gt; "query",
                 link  =&gt; "http://core.freshmeat.net/search.php3"
                 );
 # create an RSS 0.9 file
 use XML::RSS;
 my $rss = XML::RSS-&gt;new( version =&gt; '0.9' );
 $rss-&gt;channel(title =&gt; "freshmeat.net",
               link  =&gt; "http://freshmeat.net",
               description =&gt; "the one-stop-shop for all your Linux software needs",
               );
 $rss-&gt;image(title =&gt; "freshmeat.net",
             url   =&gt; "http://freshmeat.net/images/fm.mini.jpg",
             link  =&gt; "http://freshmeat.net"
             );
 $rss-&gt;add_item(title =&gt; "GTKeyboard 0.85",
                link  =&gt; "http://freshmeat.net/news/1999/06/21/930003829.html"
                );
 $rss-&gt;textinput(title =&gt; "quick finder",
                 description =&gt; "Use the text input below to search freshmeat",
                 name  =&gt; "query",
                 link  =&gt; "http://core.freshmeat.net/search.php3"
                 );
 # print the RSS as a string
 print $rss-&gt;as_string;
 # or save it to a file
 $rss-&gt;save("fm.rdf");
 # insert an item into an RSS file and removes the oldest ones if
 # there are already 15 items or more
 my $rss = XML::RSS-&gt;new;
 $rss-&gt;parsefile("fm.rdf");
 while (@{$rss-&gt;{'items'}} &gt;= 15)
 {
     shift (@{ $rss-&gt;{'items'} });
 }
 $rss-&gt;add_item(title =&gt; "MpegTV Player (mtv) 1.0.9.7",
                link  =&gt; "http://freshmeat.net/news/1999/06/21/930003958.html",
                mode  =&gt; 'insert'
                );
 # parse a string instead of a file
 $rss-&gt;parse($string);
 # print the title and link of each RSS item
 foreach my $item (@{$rss-&gt;{'items'}}) {
     print "title: $item-&gt;{'title'}\n";
     print "link: $item-&gt;{'link'}\n\n";
 }
 # output the RSS 0.9 or 0.91 file as RSS 1.0
 $rss-&gt;{output} = '1.0';
 print $rss-&gt;as_string;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a basic framework for creating and maintaining RDF Site Summary (RSS) files. This distribution also contains many examples that allow you to generate HTML from an RSS, convert between 0.9, 0.91, 1.0, and 2.0 version, and other nifty things. This might be helpful if you want to include news feeds on your Web site from sources like Slashdot and Freshmeat or if you want to syndicate your own content.</p>
<p>XML::RSS currently supports versions 0.9 &lt;http://www.rssboard.org/rss-0-9-0&gt;, 0.91 &lt;http://www.rssboard.org/rss-0-9-1&gt;, 1.0 &lt;http://web.resource.org/rss/1.0/&gt;, and 2.0 &lt;http://www.rssboard.org/rss-2-0&gt; of RSS.</p>
<p>RSS was originally developed by Netscape as the format for Netscape Netcenter channels, however, many Web sites have since adopted it as a simple syndication format. With the advent of RSS 1.0, users are now able to syndication many different kinds of content including news headlines, threaded messages, products catalogs, etc.</p>
<p><b>Note:</b> In order to parse and generate dates (such as &quot;pubDate&quot; and &quot;dc:date&quot;) it is recommended to use DateTime::Format::Mail and DateTime::Format::W3CDTF , which is what XML::RSS uses internally and requires. It should also be possible to pass DateTime objects which will be formatted accordingly. E.g:</p>

<pre>    use DateTime ();
    my $dt = DateTime-&gt;from_epoch(epoch =&gt; 1_500_000_000);
    $rss-&gt;channel(
        pubDate =&gt; $dt,
        .
        .
        .
    );
</pre> <h2>METHODS</h2>
<dl> 
<dt>XML::RSS-&gt;new(version=&gt;$version, encoding=&gt;$encoding, output=&gt;$output, stylesheet=&gt;$stylesheet_url, 'xml:base'=&gt;$base)</dt> 
<dd>Constructor for XML::RSS. It returns a reference to an XML::RSS object. You may also pass the RSS version and the XML encoding to use. The default <b>version</b> is 1.0. The default <b>encoding</b> is UTF-8. You may also specify the <b>output</b> format regardless of the input version. This comes in handy when you want to convert RSS between versions. The XML::RSS modules will convert between any of the formats. If you set &lt;encode_output&gt; XML::RSS will make sure to encode any entities in generated RSS. This is now on by default. <p>You can also pass an optional URL to an XSL stylesheet that can be used to output an &quot;&lt;?xsl-stylesheet ... ?&gt;&quot; meta-tag in the header that will allow some browsers to render the RSS file as HTML.</p> <p>You can also set &quot;encode_cb&quot; to a reference to a subroutine that will encode the output in a custom way. This subroutine accepts two parameters: a reference to the &quot;XML::RSS::Private::Output::Base&quot;-derived object (which should normally not concern you) and the text to encode. It should return the text to encode. If not set, then the module will encode using its custom encoding routine.</p> <p>xml:base will set an &quot;xml:base&quot; property as per</p>  <pre>    http://www.w3.org/TR/xmlbase/
    </pre> <p>Note that in order to encode properly, you need to handle &quot;CDATA&quot; sections properly. Look at XML::RSS::Private::Output::Base's _default_encode() method for how to do it properly.</p> </dd> 
<dt>add_item (title=&gt;$title, link=&gt;$link, description=&gt;$desc, mode=&gt;$mode)</dt> 
<dd>Adds an item to the XML::RSS object. <b>mode</b> and <b>description</b> are optional. The default <b>mode</b> is append, which adds the item to the end of the list. To insert an item, set the mode to <b>insert</b>. <p>The items are stored in the array &quot;@{$obj-&gt;{'items'}}&quot; where <b>$obj</b><b></b> is a reference to an XML::RSS object.</p> <p>One can specify a category by using the <b>'category'</b> key. <b>'category'</b> can point to an array reference of categories:</p>  <pre>    $rss-&gt;add_item(
        title =&gt; &quot;Foo&amp;Bar&quot;,
        link =&gt; &quot;http://www.my.tld/&quot;,
        category =&gt; [&quot;OneCat&quot;, &quot;TooCat&quot;, &quot;3Kitties&quot;],
    );
    </pre> </dd> 
<dt>as_string;</dt> 
<dd>Returns a string containing the RSS for the XML::RSS object. This method will also encode special characters along the way.</dd> 
<dt>channel (title=&gt;$title, link=&gt;$link, description=&gt;$desc, language=&gt;$language, rating=&gt;$rating, copyright=&gt;$copyright, pubDate=&gt;$pubDate, lastBuildDate=&gt;$lastBuild, docs=&gt;$docs, managingEditor=&gt;$editor, webMaster=&gt;$webMaster)</dt> 
<dd>Channel information is required in RSS. The <b>title</b> cannot be more the 40 characters, the <b>link</b> 500, and the <b>description</b> 500 when outputting RSS 0.9. <b>title</b>, <b>link</b>, and <b>description</b>, are required for RSS 1.0. <b>language</b> is required for RSS 0.91. The other parameters are optional for RSS 0.91 and 1.0. <p>To retrieve the values of the channel, pass the name of the value (title, link, or description) as the first and only argument like so:</p> <p>$title = channel('title');</p> </dd> 
<dt>image (title=&gt;$title, url=&gt;$url, link=&gt;$link, width=&gt;$width, height=&gt;$height, description=&gt;$desc)</dt> 
<dd>Adding an image is not required. <b>url</b> is the URL of the image, <b>link</b> is the URL the image is linked to. <b>title</b>, <b>url</b>, and <b>link</b> parameters are required if you are going to use an image in your RSS file. The remaining image elements are used in RSS 0.91 or optionally imported into RSS 1.0 via the rss091 namespace. <p>The method for retrieving the values for the image is the same as it is for <b>channel()</b>.</p> </dd> 
<dt>parse ($string, \%options)</dt> 
<dd>Parses an RDF Site Summary which is passed into <b>parse()</b> as the first parameter. Returns the instance of the object so one can say &quot;$rss-&gt;parse($string)-&gt;other_method()&quot;. <p>See the <b>add_module()</b> method for instructions on automatically adding modules as a string is parsed.</p> <p>%options is a list of options that specify how parsing is to be done. The available options are:</p> </dd>
</dl> <ul> <li>allow_multiple <p>Takes an array ref of names which indicates which elements should be allowed to have multiple occurrences. So, for example, to parse feeds with multiple enclosures</p>  <pre>   $rss-&gt;parse($xml, { allow_multiple =&gt; ['enclosure'] });
    </pre> </li> <li>hashrefs_instead_of_strings <p>If true, then some items (so far &quot;&quot;description&quot;&quot;) will become hash-references instead of strings (with a <b>content</b> key containing their content , <b>if</b> they have XML attributes. Without this key, the attributes will be ignored and there will only be a string. Thus, specifying this option may break compatibility.</p> </li> <li>modules_as_arrays <p>This option when true, will parse the modules key-value-pairs as an arrayref of &quot;{ el =&gt; $key_name, value =&gt; $value, }&quot; hash-refs to gracefully handle duplicate items (see below). It will not affect the known modules such as dc (&quot;Dublin Core&quot;).</p> </li> <li>allow_empty <p>Takes an array ref of names which indicates which elements are allowed to be empty. So, for example, to parse feeds with custom fields with the form &quot;&lt;foo bar=&quot;1&quot; baz=&quot;2&quot; /&gt;&quot; which have no content, only attributes, add:</p>  <pre>   $rss-&gt;parse($xml, { allow_empty =&gt; ['foo'] });
    </pre> <p>( Added in XML::RSS v 1.63 .)</p> </li>
</ul> 
<dl> 
<dt>parsefile ($file, \%options)</dt> 
<dd>Same as <b>parse()</b> except it parses a file rather than a string. <p>See the <b>add_module()</b> method for instructions on automatically adding modules as a string is parsed.</p> </dd> 
<dt>save ($file)</dt> 
<dd>Saves the RSS to a specified file.</dd> 
<dt>skipDays (day =&gt; $day)</dt> 
<dd>Populates the skipDays element with the day $day.</dd> 
<dt>skipHours (hour =&gt; $hour)</dt> 
<dd>Populates the skipHours element, with the hour $hour.</dd> 
<dt>strict ($boolean)</dt> 
<dd>If it's set to 1, it will adhere to the lengths as specified by Netscape Netcenter requirements. It's set to 0 by default. Use it if the RSS file you're generating is for Netcenter. strict will only work for RSS 0.9 and 0.91. Do not use it for RSS 1.0.</dd> 
<dt>textinput (title=&gt;$title, description=&gt;$desc, name=&gt;$name, link=&gt;$link);</dt> 
<dd>This RSS element is also optional. Using it allows users to submit a Query to a program on a Web server via an HTML form. <b>name</b> is the HTML form name and <b>link</b> is the URL to the program. Content is submitted using the GET method. <p>Access to the <b>textinput</b> values is the same as <b>channel()</b> and <b>image()</b>.</p> </dd> 
<dt>add_module(prefix=&gt;$prefix, uri=&gt;$uri)</dt> 
<dd>Adds a module namespace declaration to the XML::RSS object, allowing you to add modularity outside of the standard RSS 1.0 modules. At present, the standard modules Dublin Core (dc) and Syndication (syn) are predefined for your convenience. The Taxonomy (taxo) module is also internally supported. <p>The modules are stored in the hash %{$obj-&gt;{'modules'}} where <b>$obj</b><b></b> is a reference to an XML::RSS object.</p> <p>If you want to automatically add modules that the parser finds in namespaces, set the $XML::RSS::AUTO_ADD variable to a true value. By default the value is false. (N.B. AUTO_ADD only updates the %{$obj-&gt;{'modules'}} hash. It does not provide the other benefits of using add_module.)</p> </dd>
</dl> <h3>RSS 1.0 MODULES</h3>
<p>XML-Namespace-based modularization affords RSS 1.0 compartmentalized extensibility. The only modules that ship &quot;in the box&quot; with RSS 1.0 are Dublin Core (http://purl.org/rss/1.0/modules/dc/), Syndication (http://purl.org/rss/1.0/modules/syndication/), and Taxonomy (http://purl.org/rss/1.0/modules/taxonomy/). Consult the appropriate module's documentation for further information.</p>
<p>Adding items from these modules in XML::RSS is as simple as adding other attributes such as title, link, and description. The only difference is the compartmentalization of their key/value paris in a second-level hash.</p>

<pre>  $rss-&gt;add_item (title=&gt;$title, link=&gt;$link, dc=&gt;{ subject=&gt;$subject, creator=&gt;$creator, date=&gt;$date });
</pre>
<p>For elements of the Dublin Core module, use the key 'dc'. For elements of the Syndication module, 'syn'. For elements of the Taxonomy module, 'taxo'. These are the prefixes used in the RSS XML document itself. They are associated with appropriate URI-based namespaces:</p>

<pre>  syn:  http://purl.org/rss/1.0/modules/syndication/
  dc:   http://purl.org/dc/elements/1.1/
  taxo: http://purl.org/rss/1.0/modules/taxonomy/
</pre>
<p>The Dublin Core ('dc') hash keys may be point to an array reference, which in turn will specify multiple such keys, and render them one after the other. For example:</p>

<pre>    $rss-&gt;add_item (
        title =&gt; $title,
        link =&gt; $link,
        dc =&gt; {
            subject=&gt; [&quot;Jungle&quot;, &quot;Desert&quot;, &quot;Swamp&quot;],
            creator=&gt;$creator,
            date=&gt;$date
        },
    );
</pre>
<p>Dublin Core elements may occur in channel, image, item(s), and textinput -- albeit uncomming to find them under image and textinput. Syndication elements are limited to the channel element. Taxonomy elements can occur in the channel or item elements.</p>
<p>Access to module elements after parsing an RSS 1.0 document using XML::RSS is via either the prefix or namespace URI for your convenience.</p>

<pre>  print $rss-&gt;{items}-&gt;[0]-&gt;{dc}-&gt;{subject};
  or
  print $rss-&gt;{items}-&gt;[0]-&gt;{'http://purl.org/dc/elements/1.1/'}-&gt;{subject};
</pre>
<p>XML::RSS also has support for &quot;non-standard&quot; RSS 1.0 modularization at the channel, image, item, and textinput levels. Parsing an RSS document grabs any elements of other namespaces which might appear. XML::RSS also allows the inclusion of arbitrary namespaces and associated elements when building RSS documents.</p>
<p>For example, to add elements of a made-up &quot;My&quot; module, first declare the namespace by associating a prefix with a URI:</p>

<pre>  $rss-&gt;add_module(prefix=&gt;'my', uri=&gt;'http://purl.org/my/rss/module/');
</pre>
<p>Then proceed as usual:</p>

<pre>  $rss-&gt;add_item (title=&gt;$title, link=&gt;$link, my=&gt;{ rating=&gt;$rating });
</pre>
<p>You can also set the value of the module's prefix to an array reference of &quot;{ el =&gt; , val =&gt; }&quot; hash-references, in which case duplicate elements are possible:</p>

<pre>  $rss-&gt;add_item(title=&gt;$title, link=&gt;$link, my=&gt; [
    {el =&gt; &quot;rating&quot;, value =&gt; $rating1, }
    {el =&gt; &quot;rating&quot;, value =&gt; $rating2, },
  ]
</pre>
<p>Non-standard namespaces are not, however, currently accessible via a simple prefix; access them via their namespace URL like so:</p>

<pre>  print $rss-&gt;{items}-&gt;[0]-&gt;{'http://purl.org/my/rss/module/'}-&gt;{rating};
</pre>
<p>XML::RSS will continue to provide built-in support for standard RSS 1.0 modules as they appear.</p> <h2>Non-API Methods</h2> <h3>$rss-&gt;<b>as_rss_0_9()</b></h3>
<p><b>WARNING</b>: this function is not an API function and should not be called directly. It is kept as is for backwards compatibility with legacy code. Use the following code instead:</p>

<pre>    $rss-&gt;{output} = &quot;0.9&quot;;
    my $text = $rss-&gt;as_string();
</pre>
<p>This function renders the data in the object as an RSS version 0.9 feed, and returns the resultant XML as text.</p> <h3>$rss-&gt;<b>as_rss_0_9_1()</b></h3>
<p><b>WARNING</b>: this function is not an API function and should not be called directly. It is kept as is for backwards compatibility with legacy code. Use the following code instead:</p>

<pre>    $rss-&gt;{output} = &quot;0.91&quot;;
    my $text = $rss-&gt;as_string();
</pre>
<p>This function renders the data in the object as an RSS version 0.91 feed, and returns the resultant XML as text.</p> <h3>$rss-&gt;<b>as_rss_1_0()</b></h3>
<p><b>WARNING</b>: this function is not an API function and should not be called directly. It is kept as is for backwards compatibility with legacy code. Use the following code instead:</p>

<pre>    $rss-&gt;{output} = &quot;1.0&quot;;
    my $text = $rss-&gt;as_string();
</pre>
<p>This function renders the data in the object as an RSS version 1.0 feed, and returns the resultant XML as text.</p> <h3>$rss-&gt;<b>as_rss_2_0()</b></h3>
<p><b>WARNING</b>: this function is not an API function and should not be called directly. It is kept as is for backwards compatibility with legacy code. Use the following code instead:</p>

<pre>    $rss-&gt;{output} = &quot;2.0&quot;;
    my $text = $rss-&gt;as_string();
</pre>
<p>This function renders the data in the object as an RSS version 2.0 feed, and returns the resultant XML as text.</p> <h3>$rss-&gt;<b>handle_char()</b></h3>
<p>Needed for XML::Parser. Don't use this directly.</p> <h3>$rss-&gt;<b>handle_dec()</b></h3>
<p>Needed for XML::Parser. Don't use this directly.</p> <h3>$rss-&gt;<b>handle_start()</b></h3>
<p>Needed for XML::Parser. Don't use this directly.</p> <h2>BUGS</h2>
<p>Please use rt.cpan.org for tracking bugs. The list of current open bugs is at <br/> &lt;http://rt.cpan.org/Dist/Display.html?Queue=XML-RSS&gt;.</p>
<p>To report a new bug, go to <br/> &lt;http://rt.cpan.org/Ticket/Create.html?Queue=XML-RSS&gt;</p>
<p>Please include a failing test in your bug report. I'd much rather have a well written test with the bug report than a patch.</p>
<p>When you create diffs (for tests or patches), please use the &quot;-u&quot; parameter to diff.</p> <h2>SOURCE AVAILABILITY</h2>
<p>The source is available from the GitHub repository:</p>
<p>&lt;https://github.com/shlomif/perl-XML-RSS&gt;</p> <h2>AUTHOR</h2>
<p>Original code: Jonathan Eisenzopf &lt;eisen@pobox.com&gt;</p>
<p>Further changes: Rael Dornfest &lt;rael@oreilly.com&gt;, Ask Bjoern Hansen &lt;ask@develooper.com&gt;</p>
<p>Currently: Shlomi Fish &lt;shlomif@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001 Jonathan Eisenzopf &lt;eisen@pobox.com&gt; and Rael Dornfest &lt;rael@oreilly.com&gt;, Copyright (C) 2006-2007 Ask Bjoern Hansen &lt;ask@develooper.com&gt;.</p> <h2>LICENSE</h2>
<p>XML::RSS is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>CREDITS</h2>
<pre> Wojciech Zwiefka &lt;wojtekz@cnt.pl&gt;
 Chris Nandor &lt;pudge@pobox.com&gt;
 Jim Hebert &lt;jim@cosource.com&gt;
 Randal Schwartz &lt;merlyn@stonehenge.com&gt;
 rjp@browser.org
 Kellan Elliott-McCrea &lt;kellan@protest.net&gt;
 Rafe Colburn &lt;rafe@rafe.us&gt;
 Adam Trickett &lt;atrickett@cpan.org&gt;
 Aaron Straup Cope &lt;asc@vineyard.net&gt;
 Ian Davis &lt;iand@internetalchemy.org&gt;
 rayg@varchars.com
 Shlomi Fish &lt;shlomif@cpan.org&gt;
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>XML::Parser</b>(3).</p> <h2>SUPPORT</h2> <h3>Websites</h3>
<p>The following websites have more information about this module, and may be of help to you. As always, in addition to those websites please use your favorite search engine to discover more resources.</p>
<ul> <li>MetaCPAN <p>A modern, open-source CPAN search engine, useful to view POD in HTML format.</p> <p>&lt;https://metacpan.org/release/XML-RSS&gt;</p> </li> <li>RT: CPAN's Bug Tracker <p>The RT ( Request Tracker ) website is the default bug/issue tracking system for CPAN.</p> <p>&lt;https://rt.cpan.org/Public/Dist/Display.html?Name=XML-RSS&gt;</p> </li> <li>CPANTS <p>The CPANTS is a website that analyzes the Kwalitee ( code metrics ) of a distribution.</p> <p>&lt;http://cpants.cpanauthors.org/dist/XML-RSS&gt;</p> </li> <li>CPAN Testers <p>The CPAN Testers is a network of smoke testers who run automated tests on uploaded CPAN distributions.</p> <p>&lt;http://www.cpantesters.org/distro/X/XML-RSS&gt;</p> </li> <li>CPAN Testers Matrix <p>The CPAN Testers Matrix is a website that provides a visual overview of the test results for a distribution on various Perls/platforms.</p> <p>&lt;http://matrix.cpantesters.org/?dist=XML-RSS&gt;</p> </li> <li>CPAN Testers Dependencies <p>The CPAN Testers Dependencies is a website that shows a chart of the test results of all dependencies for a distribution.</p> <p>&lt;http://deps.cpantesters.org/?module=XML::RSS&gt;</p> </li>
</ul> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests by email to &quot;bug-xml-rss at rt.cpan.org&quot;, or through the web interface at &lt;https://rt.cpan.org/Public/Bug/Report.html?Queue=XML-RSS&gt;. You will be automatically notified of any progress on the request by the system.</p> <h3>Source Code</h3>
<p>The code is open to the world, and available for you to hack on. Please feel free to browse it and play with it, or whatever. If you want to contribute patches, please send me a diff or prod me to pull from your repository :)</p>
<p>&lt;https://github.com/shlomif/perl-XML-RSS&gt;</p>

<pre>  git clone git://github.com/shlomif/perl-XML-RSS.git
</pre> <h2>AUTHOR</h2>
<p>Shlomi Fish &lt;shlomif@cpan.org&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/shlomif/perl-XML-RSS/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2001 by Various.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

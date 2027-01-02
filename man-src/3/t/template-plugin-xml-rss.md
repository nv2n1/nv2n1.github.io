---
title: "Template::Plugin::XML::RSS(3)"
name: "template-plugin-xml-rss"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugin-xml-rss/"
description: "Template::Plugin::XML::RSS – Plugin interface to XML::RSS"
---

<p>Template::Plugin::XML::RSS – Plugin interface to XML::RSS</p> <h2>SYNOPSIS</h2>
<pre><code>    [% USE news = XML.RSS('news.rdf') %]
   
    [% FOREACH item IN news.items %]
       [% item.title %]
       [% item.link  %]
    [% END %]</code></pre><h2>DESCRIPTION</h2>
<p>This Template Toolkit plugin provides a simple interface to the XML::RSS module.</p>

<pre>    [% USE news = XML.RSS('mysite.rdf') %]
</pre>
<p>It creates an XML::RSS object, which is then used to parse the RSS file specified as a parameter in the USE directive. A reference to the XML::RSS object is then returned.</p>
<p>An RSS (Rich Site Summary) file is typically used to store short news 'headlines' describing different links within a site. This example is extracted from http://slashdot.org/slashdot.rdf.</p>

<pre>    &lt;?xml version=&quot;1.0&quot;?&gt;
    &lt;rdf:RDF
      xmlns:rdf=&quot;http://www.w3.org/1999/02/22-rdf-syntax-ns#&quot;
      xmlns=&quot;http://my.netscape.com/rdf/simple/0.9/&quot;&gt;
    
      &lt;channel&gt;
        &lt;title&gt;Slashdot:News for Nerds. Stuff that Matters.&lt;/title&gt;
        &lt;link&gt;http://slashdot.org&lt;/link&gt;
        &lt;description&gt;News for Nerds.  Stuff that Matters&lt;/description&gt;
      &lt;/channel&gt;
    
      &lt;image&gt;
        &lt;title&gt;Slashdot&lt;/title&gt;
        &lt;url&gt;http://slashdot.org/images/slashdotlg.gif&lt;/url&gt;
        &lt;link&gt;http://slashdot.org&lt;/link&gt;
      &lt;/image&gt;
      
      &lt;item&gt;
        &lt;title&gt;DVD CCA Battle Continues Next Week&lt;/title&gt;
        &lt;link&gt;http://slashdot.org/article.pl?sid=00/01/12/2051208&lt;/link&gt;
      &lt;/item&gt;
      
      &lt;item&gt;
        &lt;title&gt;Matrox to fund DRI Development&lt;/title&gt;
        &lt;link&gt;http://slashdot.org/article.pl?sid=00/01/13/0718219&lt;/link&gt;
      &lt;/item&gt;
      
      &lt;item&gt;
        &lt;title&gt;Mike Shaver Leaving Netscape&lt;/title&gt;
        &lt;link&gt;http://slashdot.org/article.pl?sid=00/01/13/0711258&lt;/link&gt;
      &lt;/item&gt;
      
    &lt;/rdf:RDF&gt;
</pre>
<p>The attributes of the channel and image elements can be retrieved directly from the plugin object using the familiar dotted compound notation:</p>

<pre>    [% news.channel.title  %]
    [% news.channel.link   %]
    [% news.channel.etc... %]  
    [% news.image.title    %]
    [% news.image.url      %]
    [% news.image.link     %]
    [% news.image.etc...   %]
</pre>
<p>The list of news items can be retrieved using the 'items' method:</p>

<pre>    [% FOREACH item IN news.items %]
       [% item.title %]
       [% item.link  %]
    [% END %]
</pre> <h2>AUTHORS</h2>
<p>This plugin was written by Andy Wardley inspired by an article in Web Techniques by Randal Schwartz.</p>
<p>The XML::RSS module, which implements all of the functionality that this plugin delegates to, was written by Jonathan Eisenzopf.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2006 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template::Plugin, XML::RSS, XML::Parser</p>

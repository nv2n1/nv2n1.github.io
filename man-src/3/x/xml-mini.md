---
title: "XML::Mini(3)"
name: "xml-mini"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-mini/"
description: "XML::Mini – Perl implementation of the XML::Mini XML create/parse interface."
---

<p>XML::Mini – Perl implementation of the XML::Mini XML create/parse interface.</p> <h2>SYNOPSIS</h2>
<pre><code>        use XML::Mini::Document;
        
        use Data::Dumper;
        
        
        ###### PARSING XML #######
        
        # create a new object
        my $xmlDoc = XML::Mini::Document-&gt;new();
        
        # init the doc from an XML string
        $xmlDoc-&gt;parse($XMLString);
        
        # You may use the toHash() method to automatically
        # convert the XML into a hash reference
        my $xmlHash = $xmlDoc-&gt;toHash();
        
        print Dumper($xmlHash);
        
        
        # You can also manipulate the elements like directly, like this:        
        
        # Fetch the ROOT element for the document
        # (an instance of XML::Mini::Element)
        my $xmlRoot = $xmlDoc-&gt;getRoot();
        
        # play with the element and its children
        # ...
        my $topLevelChildren = $xmlRoot-&gt;getAllChildren();
        
        foreach my $childElement (@{$topLevelChildren})
        {
                # ...
        }
        
        
        ###### CREATING XML #######
        
        # Create a new document from scratch
        
        my $newDoc = XML::Mini::Document-&gt;new();
        
        # This can be done easily by using a hash:
        my $h = {       
         'spy'  =&gt; {
                'id'    =&gt; '007',
                'type'  =&gt; 'SuperSpy',
                'name'  =&gt; 'James Bond',
                'email' =&gt; 'mi5@london.uk',
                'address'       =&gt; 'Wherever he is needed most',
                },
        };
        $newDoc-&gt;fromHash($h);
 
        
        
        # Or new XML can also be created by manipulating 
        #elements directly:
        
        my $newDocRoot = $newDoc-&gt;getRoot();
        
        # create the &lt;? xml ?&gt; header
        my $xmlHeader = $newDocRoot-&gt;header('xml');
        # add the version 
        $xmlHeader-&gt;attribute('version', '1.0');
        
        my $person = $newDocRoot-&gt;createChild('person');
        
        my $name = $person-&gt;createChild('name');
        $name-&gt;createChild('first')-&gt;text('John');
        $name-&gt;createChild('last')-&gt;text('Doe');
        
        my $eyes = $person-&gt;createChild('eyes');
        $eyes-&gt;attribute('color', 'blue');
        $eyes-&gt;attribute('number', 2);
        
        # output the document
        print $newDoc-&gt;toString();</code></pre><p>This example would output :</p><pre><code> &lt;?xml version="1.0"?&gt;
  &lt;person&gt;
   &lt;name&gt;
    &lt;first&gt;
     John
    &lt;/first&gt;
    &lt;last&gt;
     Doe
    &lt;/last&gt;
  &lt;/name&gt;
  &lt;eyes color="blue" number="2" /&gt;
  &lt;/person&gt;</code></pre><h2>DESCRIPTION</h2>
<p>XML::Mini is a set of Perl classes that allow you to access XML data and create valid XML output with a tree-based hierarchy of elements. The MiniXML API has both Perl and PHP implementations.</p>
<p>It provides an easy, object-oriented interface for manipulating XML documents and their elements. It is currently being used to send requests and understand responses from remote servers in Perl or PHP applications. An XML::Mini based parser is now being tested within the RPC::XML framework.</p>
<p>XML::Mini does not require any external libraries or modules and is pure Perl. If available, XML::Mini will use the Text::Balanced module in order to escape limitations of the regex-only approach (eg &quot;cross-nested&quot; tag parsing).</p>
<p>The Mini.pm module includes a number of variables you may use to tweak XML::Mini's behavior. These include:</p>
<p>$XML::Mini::AutoEscapeEntities - when greater than 0, the values set for nodes are automatically escaped, thus $element-&gt;text('4 is &gt; 3') will set the contents of the appended node to '4 is &amp;gt; 3'. Default setting is 1.</p>
<p>$XML::Mini::IgnoreWhitespaces - when greater than 0, extraneous whitespaces will be ignored (maily useful when parsing). Thus &lt;mytag&gt; Hello There &lt;/mytag&gt; will be parsed as containing a text node with contents 'Hello There' instead of ' Hello There '. Default setting is 1.</p>
<p>$XML::Mini::CaseSensitive - when greater than 0, element names are treated as case sensitive. Thus, $element-&gt;getElement('subelement') and $element-&gt;getElement('SubElement') will be equivalent. Defaults to 0.</p> <h2>Class methods</h2> <h3>escapeEntites TOENCODE</h3>
<p>This method returns ToENCODE with HTML sensitive values (eg '&lt;', '&gt;', '&quot;', etc) HTML encoded.</p> <h3>Log MESSAGE</h3>
<p>Logs the message to STDERR</p> <h3>Error MESSAGE</h3>
<p>Logs MESSAGE and exits the program, calling <b>exit()</b></p> <h3>ignoreDeepRecursionWarning</h3>
<p>XML::Mini uses deep recursion on big XML docs, this is normal. But the warnings are a pain. $XML::Mini::IgnoreDeepRecursionWarnings is set to TRUE by default, and <b>ignoreDeepRecursionWarning()</b> is called by XML::Mini::Document if it is set. To bypass this behavior,</p>

<pre>        use XML::Mini;
        
        $XML::Mini::IgnoreDeepRecursionWarnings = 0;
        
        use XML::Mini::Document;
        
        # ...
</pre> <h2>AUTHOR</h2>
<p>Copyright (C) 2002-2008 Patrick Deegan, Psychogenic Inc.</p>
<p>Programs that use this code are bound to the terms and conditions of the GNU GPL (see the LICENSE file). If you wish to include these modules in non-GPL code, you need prior written authorisation from the authors.</p>
<p>This library is released under the terms of the GNU GPL version 3, making it available only for free programs (&quot;free&quot; here being used in the sense of the GPL, see http://www.gnu.org for more details). Anyone wishing to use this library within a proprietary or otherwise non-GPLed program MUST contact psychogenic.com to acquire a distinct license for their application. This approach encourages the use of free software while allowing for proprietary solutions that support further development.</p> <h3>LICENSE</h3>
<pre>    XML::Mini::Element module, part of the XML::Mini XML parser/generator package.
    Copyright (C) 2002-2008 Patrick Deegan
    All rights reserved
    
    XML::Mini is free software: you can redistribute it and/or modify
    it under the terms of the GNU General Public License as published by
    the Free Software Foundation, either version 3 of the License, or
    (at your option) any later version.
    XML::Mini is distributed in the hope that it will be useful,
    but WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
    GNU General Public License for more details.
    You should have received a copy of the GNU General Public License
    along with XML::Mini.  If not, see &lt;http://www.gnu.org/licenses/&gt;.
</pre> <h2>SEE ALSO</h2>
<p>XML::Mini::Document, XML::Mini::Element</p>
<p>http://minixml.psychogenic.com</p>

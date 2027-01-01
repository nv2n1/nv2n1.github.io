---
title: "XML::DOM::Parser(3)"
name: "xml-dom-parser"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-dom-parser/"
description: "XML::DOM::Parser – An XML::Parser that builds XML::DOM document structures"
---

<p>XML::DOM::Parser – An XML::Parser that builds XML::DOM document structures</p> <h2>SYNOPSIS</h2>
<pre><code> use XML::DOM;
 my $parser = new XML::DOM::Parser;
 my $doc = $parser-&gt;parsefile ("file.xml");
 $doc-&gt;dispose; # Avoid memory leaks - cleanup circular references</code></pre><h2>DESCRIPTION</h2>
<p>XML::DOM::Parser extends XML::Parser</p>
<p>The XML::Parser module was written by Clark Cooper and is built on top of XML::Parser::Expat, which is a lower level interface to James Clark's expat library.</p>
<p>XML::DOM::Parser parses XML strings or files and builds a data structure that conforms to the API of the Document Object Model as described at &lt;http://www.w3.org/TR/REC-DOM-Level-1&gt;. See the XML::Parser manpage for other additional properties of the XML::DOM::Parser class. Note that the 'Style' property should not be used (it is set internally.)</p>
<p>The XML::Parser <b>NoExpand</b> option is more or less supported, in that it will generate EntityReference objects whenever an entity reference is encountered in character data. I'm not sure how useful this is. Any comments are welcome.</p>
<p>As described in the synopsis, when you create an XML::DOM::Parser object, the parse and parsefile methods create an XML::DOM::Document object from the specified input. This Document object can then be examined, modified and written back out to a file or converted to a string.</p>
<p>When using XML::DOM with XML::Parser version 2.19 and up, setting the XML::DOM::Parser option <b>KeepCDATA</b> to 1 will store CDATASections in CDATASection nodes, instead of converting them to Text nodes. Subsequent CDATASection nodes will be merged into one. Let me know if this is a problem.</p> <h2>Using LWP to parse URLs</h2>
<p>The <b>parsefile()</b> method now also supports URLs, e.g. <i>http://www.erols.com/enno/xsa.xml</i>. It uses LWP to download the file and then calls <b>parse()</b> on the resulting string. By default it will use a LWP::UserAgent that is created as follows:</p>

<pre> use LWP::UserAgent;
 $LWP_USER_AGENT = LWP::UserAgent-&gt;new;
 $LWP_USER_AGENT-&gt;env_proxy;
</pre>
<p>Note that env_proxy reads proxy settings from environment variables, which is what I need to do to get thru our firewall. If you want to use a different LWP::UserAgent, you can either set it globally with:</p>

<pre> XML::DOM::Parser::set_LWP_UserAgent ($my_agent);
</pre>
<p>or, you can specify it for a specific XML::DOM::Parser by passing it to the constructor:</p>

<pre> my $parser = new XML::DOM::Parser (LWP_UserAgent =&gt; $my_agent);
</pre>
<p>Currently, LWP is used when the filename (passed to parsefile) starts with one of the following URL schemes: http, https, ftp, wais, gopher, or file (followed by a colon.) If I missed one, please let me know.</p>
<p>The LWP modules are part of libwww-perl which is available at CPAN.</p>

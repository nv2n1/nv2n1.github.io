---
title: "XML::Handler::YAWriter(3)"
name: "xml-handler-yawriter"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-handler-yawriter/"
description: "XML::Handler::YAWriter – Yet another Perl SAX XML Writer"
---

<p>XML::Handler::YAWriter – Yet another Perl SAX XML Writer</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::Handler::YAWriter;
  my $ya = new XML::Handler::YAWriter( %options );
  my $perlsax = new XML::Parser::PerlSAX( 'Handler' =&gt; $ya );</code></pre><h2>DESCRIPTION</h2>
<p>YAWriter implements Yet Another XML::Handler::Writer. The reasons for this one are that I needed a flexible escaping technique, and want some kind of pretty printing. If an instance of YAWriter is created without any options, the default behavior is to produce an array of strings containing the XML in :</p>

<pre>  @{$ya-&gt;{Strings}}
</pre> <h3>Options</h3>
<p>Options are given in the usual 'key' =&gt; 'value' idiom.</p>
<dl> 
<dt>Output IO::File</dt> 
<dd>This option tells YAWriter to use an already open file for output, instead of using $ya-&gt;{Strings} to store the array of strings. It should be noted that the only thing the object needs to implement is the print method. So anything can be used to receive a stream of strings from YAWriter.</dd> 
<dt>AsFile string</dt> 
<dd>This option will cause start_document to open named file and end_document to close it. Use the literal dash &quot;-&quot; if you want to print on standard output.</dd> 
<dt>AsPipe string</dt> 
<dd>This option will cause start_document to open a pipe and end_document to close it. The pipe is a normal shell command. Secure shell comes handy but has a 2GB limit on most systems.</dd> 
<dt>AsArray boolean</dt> 
<dd>This option will force storage of the XML in $ya-&gt;{Strings}, even if the Output option is given.</dd> 
<dt>AsString boolean</dt> 
<dd>This option will cause end_document to return the complete XML document in a single string. Most SAX drivers return the value of end_document as a result of their parse method. As this may not work with some combinations of SAX drivers and filters, a join of $ya-&gt;{Strings} in the controlling method is preferred.</dd> 
<dt>Encoding string</dt> 
<dd>This will change the default encoding from UTF-8 to anything you like. You should ensure that given data are already in this encoding or provide an Escape hash, to tell YAWriter about the recoding.</dd> 
<dt>Escape hash</dt> 
<dd>The Escape hash defines substitutions that have to be done to any string, with the exception of the processing_instruction and doctype_decl methods, where I think that escaping of target and data would cause more trouble than necessary. <p>The default value for Escape is</p>  <pre>    $XML::Handler::YAWriter::escape = {
            '&amp;'  =&gt; '&amp;amp;',
            '&lt;'  =&gt; '&amp;lt;',
            '&gt;'  =&gt; '&amp;gt;',
            '&quot;'  =&gt; '&amp;quot;',
            '--' =&gt; '&amp;#45;&amp;#45;'
            };
    </pre> <p>YAWriter will use an evaluated sub to make the recoding based on a given Escape hash reasonably fast. Future versions may use XS to improve this performance bottleneck.</p> </dd> 
<dt>Pretty hash</dt> 
<dd>Hash of string =&gt; boolean tuples, to define kind of prettyprinting. Default to undef. Possible string values:</dd>
</dl> <dl> 
<dt>AddHiddenNewline boolean</dt> 
<dd>Add hidden newline before &quot;&gt;&quot;</dd> 
<dt>AddHiddenAttrTab boolean</dt> 
<dd>Add hidden tabulation for attributes</dd> 
<dt>CatchEmptyElement boolean</dt> 
<dd>Catch empty Elements, apply &quot;/&gt;&quot; compression</dd> 
<dt>CatchWhiteSpace boolean</dt> 
<dd>Catch whitespace with comments</dd> 
<dt>CompactAttrIndent</dt> 
<dd>Places Attributes on the same line as the Element</dd> 
<dt>IsSGML boolean</dt> 
<dd>This option will cause start_document, processing_instruction and doctype_decl to appear as SGML. The SGML is still well-formed of course, if your SAX events are well-formed.</dd> 
<dt>NoComments boolean</dt> 
<dd>Supress Comments</dd> 
<dt>NoDTD boolean</dt> 
<dd>Supress DTD</dd> 
<dt>NoPI boolean</dt> 
<dd>Supress Processing Instructions</dd> 
<dt>NoProlog boolean</dt> 
<dd>Supress &lt;?xml ... ?&gt; Prolog</dd> 
<dt>NoWhiteSpace boolean</dt> 
<dd>Supress WhiteSpace to clean documents from prior pretty printing.</dd> 
<dt>PrettyWhiteIndent boolean</dt> 
<dd>Add visible indent before any eventstring</dd> 
<dt>PrettyWhiteNewline boolean</dt> 
<dd>Add visible newlines before any eventstring</dd> 
<dt>SAX1 boolean (not yet implemented)</dt> 
<dd>Output only SAX1 compliant eventstrings</dd>
</dl>  <h3>Notes:</h3>
<p>Correct handling of start_document and end_document is required!</p>
<p>The YAWriter Object initialises its structures during start_document and does its cleanup during end_document. If you forget to call start_document, any other method will break during the run. Most likely place is the encode method, trying to eval undef as a subroutine. If you forget to call end_document, you should not use a single instance of YAWriter more than once.</p>
<p>For small documents AsArray may be the fastest method and AsString the easiest one to receive the output of YAWriter. But AsString and AsArray may run out of memory with infinite SAX streams. The only method XML::Handler::Writer calls on a given Output object is the print method. So it's easy to use a self written Output object to improve streaming.</p>
<p>A single instance of XML::Handler::YAWriter is able to produce more than one file in a single run. Be sure to provide a fresh IO::File as Output before you call start_document and close this File after calling end_document. Or provide a filename in AsFile, so start_document and end_document can open and close its own filehandle.</p>
<p>Automatic recoding between 8bit and 16bit does not work in any Perl correctly !</p>
<p>I have Perl-5.00563 at home and here I can specify &quot;use utf8;&quot; in the right places to make recoding work. But I dislike saying &quot;use 5.00555;&quot; because many systems run 5.00503.</p>
<p>If you use some 8bit character set internally and want use national characters, either state your character as Encoding to be ISO-8859-1, or provide an Escape hash similar to the following :</p>

<pre>    $ya-&gt;{'Escape'} = {
                    '&amp;'  =&gt; '&amp;amp;',
                    '&lt;'  =&gt; '&amp;lt;',
                    '&gt;'  =&gt; '&amp;gt;',
                    '&quot;'  =&gt; '&amp;quot;',
                    '--' =&gt; '&amp;#45;&amp;#45;'
                    'ö' =&gt; '&amp;ouml;'
                    'ä' =&gt; '&amp;auml;'
                    'ü' =&gt; '&amp;uuml;'
                    'Ö' =&gt; '&amp;Ouml;'
                    'Ä' =&gt; '&amp;Auml;'
                    'Ü' =&gt; '&amp;Uuml;'
                    'ß' =&gt; '&amp;szlig;'
                    };
</pre>
<p>You may abuse YAWriter to clean whitespace from XML documents. Take a look at test.pl, doing just that with an XML::Edifact message, without querying the DTD. This may work in 99% of the cases where you want to get rid of ignorable whitespace caused by the various forms of pretty printing.</p>

<pre>    my $ya = new XML::Handler::YAWriter(
        'Output' =&gt; new IO::File ( &quot;&gt;-&quot; );
        'Pretty' =&gt; {
            'NoWhiteSpace'=&gt;1,
            'NoComments'=&gt;1,
            'AddHiddenNewline'=&gt;1,
            'AddHiddenAttrTab'=&gt;1,
        } );
</pre>
<p>XML::Handler::Writer implements any method XML::Parser::PerlSAX wants. This extends the Java SAX1.0 specification. I have in mind using Pretty=&gt;SAX1=&gt;1 to disable this feature, if abusing YAWriter for a SAX proxy.</p> <h2>AUTHOR</h2>
<p>Michael Koehne, Kraehe@Copyleft.De</p> <h2>Thanks</h2>
<p>&quot;Derksen, Eduard (Enno), CSCIO&quot; &lt;enno@att.com&gt; helped me with the Escape hash and gave quite a lot of useful comments.</p> <h2>SEE ALSO</h2>
<p>perl and XML::Parser::PerlSAX</p>

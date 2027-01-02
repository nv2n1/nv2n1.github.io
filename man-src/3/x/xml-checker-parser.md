---
title: "XML::Checker::Parser(3)"
name: "xml-checker-parser"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-checker-parser/"
description: "XML::Checker::Parser – an XML::Parser that validates at parse time"
---

<p>XML::Checker::Parser – an XML::Parser that validates at parse time</p> <h2>SYNOPSIS</h2>
<pre><code> use XML::Checker::Parser;
 my %expat_options = (KeepCDATA =&gt; 1, 
                      Handlers =&gt; [ Unparsed =&gt; \&amp;my_Unparsed_handler ]);
 my $parser = new XML::Checker::Parser (%expat_options);
 eval {
     local $XML::Checker::FAIL = \&amp;my_fail;
     $parser-&gt;parsefile ("fail.xml");
 };
 if ($@) {
     # Either XML::Parser (expat) threw an exception or my_fail() died.
     ... your error handling code here ...
 }
 # Throws an exception (with die) when an error is encountered, this
 # will stop the parsing process.
 # Don't die if a warning or info message is encountered, just print a message.
 sub my_fail {
     my $code = shift;
     die XML::Checker::error_string ($code, @_) if $code &lt; 200;
     XML::Checker::print_error ($code, @_);
 }</code></pre><h2>DESCRIPTION</h2>
<p>XML::Checker::Parser extends XML::Parser</p>
<p>I hope the example in the SYNOPSIS says it all, just use XML::Checker::Parser as if it were an XML::Parser. See XML::Parser for the supported (expat) options.</p>
<p>You can also derive your parser from XML::Checker::Parser instead of from XML::Parser. All you should have to do is replace:</p>

<pre> package MyParser;
 @ISA = qw( XML::Parser );
</pre>
<p>with:</p>

<pre> package MyParser;
 @ISA = qw( XML::Checker::Parser );
</pre> <h2>XML::Checker::Parser constructor</h2>
<pre> $parser = new XML::Checker::Parser (SkipExternalDTD =&gt; 1, SkipInsignifWS =&gt; 1);
</pre>
<p>The constructor takes the same parameters as XML::Parser with the following additions:</p>
<dl> 
<dt>SkipExternalDTD</dt> 
<dd>By default, it will try to load external DTDs using LWP. You can disable this by setting SkipExternalDTD to 1. See External DTDs for details.</dd> 
<dt>SkipInsignifWS</dt> 
<dd>By default, it will treat insignificant whitespace as regular Char data. By setting SkipInsignifWS to 1, the user Char handler will not be called if insignificant whitespace is encountered. See &quot;INSIGNIFICANT_WHITESPACE&quot; in XML::Checker for details.</dd> 
<dt>LWP_UserAgent</dt> 
<dd>When calling <b>parsefile()</b> with a URL (instead of a filename) or when loading external DTDs, we use LWP to download the remote file. By default it will use a LWP::UserAgent that is created as follows:  <pre> use LWP::UserAgent;
 $LWP_USER_AGENT = LWP::UserAgent-&gt;new;
 $LWP_USER_AGENT-&gt;env_proxy;
    </pre> <p>Note that env_proxy reads proxy settings from your environment variables, which is what I need to do to get thru our firewall. If you want to use a different LWP::UserAgent, you can either set it globally with:</p>  <pre> XML::Checker::Parser::set_LWP_UserAgent ($my_agent);
    </pre> <p>or, you can specify it for a specific XML::Checker::Parser by passing it to the constructor:</p>  <pre> my $parser = new XML::Checker::Parser (LWP_UserAgent =&gt; $my_agent);
    </pre> <p>Currently, LWP is used when the filename (passed to parsefile) starts with one of the following URL schemes: http, https, ftp, wais, gopher, or file (followed by a colon.) If I missed one, please let me know.</p> <p>The LWP modules are part of libwww-perl which is available at CPAN.</p> </dd>
</dl> <h2>External DTDs</h2>
<p>XML::Checker::Parser will try to load and parse external DTDs that are referenced in DOCTYPE definitions unless you set the <b>SkipExternalDTD</b> option to 1 (the default setting is 0.) See CAVEATS for details on what is not supported by XML::Checker::Parser.</p>
<p>XML::Parser (version 2.27 and up) does a much better job at reading external DTDs, because recently external DTD parsing was added to expat. Make sure you set the XML::Parser option <b>ParseParamEnt</b> to 1 and the XML::Checker::Parser option <b>SkipExternalDTD</b> to 1. (They can both be set in the XML::Checker::Parser constructor.)</p>
<p>When external DTDs are parsed by XML::Checker::Parser, they are located in the following order:</p>
<ul> <li>With the %URI_MAP, which can be set using <b>map_uri</b>. This hash maps external resource ids (like system ID's and public ID's) to full path URI's. It was meant to aid in resolving PUBLIC IDs found in DOCTYPE declarations after the PUBLIC keyword, e.g.  <pre>  &lt;!DOCTYPE HTML PUBLIC &quot;-//W3C//DTD HTML 4.0//EN&quot;&gt;
    </pre> <p>However, you can also use this to force XML::Checker to read DTDs from a different URL than was specified (e.g. from the local file system for performance reasons.)</p> </li> <li>on the Internet, if their system identifier starts with a protocol (like http://...)</li> <li>on the local disk, if their system identifier starts with a slash (absolute path)</li> <li>in the SGML_SEARCH_PATH, if their system identifier is a relative file name. It will use @SGML_SEARCH_PATH if it was set with <b></b><b>set_sgml_search_path()</b><b></b>, or the colon-separated $ENV{SGML_SEARCH_PATH}, or (if that isn't set) the list (&quot;.&quot;, &quot;$ENV{'HOME'}/.sgml&quot;, &quot;/usr/lib/sgml&quot;, &quot;/usr/share/sgml&quot;), which includes the current directory, so it should do the right thing in most cases.</li>
</ul> <h3>Static methods related to External DTDs</h3>
<dl> 
<dt>set_sgml_search_path (dir1, dir2, ...)</dt> 
<dd>External DTDs with relative file paths are looked up using the @SGML_SEARCH_PATH, which can be set with this method. If @SGML_SEARCH_PATH is never set, it will use the colon-separated $ENV{SGML_SEARCH_PATH} instead. If neither are set it uses the list: &quot;.&quot;, &quot;$ENV{'HOME'}/.sgml&quot;, &quot;/usr/lib/sgml&quot;, &quot;/usr/share/sgml&quot;. <p>set_sgml_search_path is a static method.</p> </dd> 
<dt>map_uri (pubid =&gt; uri, ...)</dt> 
<dd>To define the location of PUBLIC ids, as found in DOCTYPE declarations after the PUBLIC keyword, e.g.  <pre>  &lt;!DOCTYPE HTML PUBLIC &quot;-//W3C//DTD HTML 4.0//EN&quot;&gt;
    </pre> <p>call this method, e.g.</p>  <pre>  XML::Checker::Parser::map_uri (
        &quot;-//W3C//DTD HTML 4.0//EN&quot; =&gt; &quot;file:/user/html.dtd&quot;);
    </pre> <p>See External DTDs for more info.</p> <p>XML::Checker::Parser::map_uri is a static method.</p> </dd>
</dl> <h2>Switching user handlers at parse time</h2>
<p>You should be able to use <b>setHandlers()</b> just as in XML::Parser. (Using setHandlers has not been tested yet.)</p> <h2>Error handling</h2>
<p>XML::Checker::Parser routes the fail handler through <b>XML::Checker::Parser::fail_add_context()</b> before calling your fail handler (i.e. the global fail handler: $XML::Checker::FAIL. See &quot;ERROR_HANDLING&quot; in XML::Checker.) It adds the (line, column, byte) information from XML::Parser to the error context (unless it was the end of the XML document.)</p> <h2>Supported XML::Parser handlers</h2>
<p>Only the following XML::Parser handlers are currently routed through XML::Checker: Init, Final, Char, Start, End, Element, Attlist, Doctype, Unparsed, Notation.</p> <h2>CAVEATS</h2>
<p>When using XML::Checker::Parser to parse external DTDs (i.e. with SkipExternalDTD =&gt; 0), expect trouble when your external DTD contains parameter entities inside declarations or conditional sections. The external DTD should probably have the same encoding as the orignal XML document.</p> <h2>AUTHOR</h2>
<p>Enno Derksen is the original author.</p>
<p>Send bug reports, hints, tips, suggestions to T.J. Mather at &lt;<i>tjmather@tjmather.com</i>&gt;.</p> <h2>SEE ALSO</h2>
<p>XML::Checker (&quot;SEE_ALSO&quot; in XML::Checker), XML::Parser</p>

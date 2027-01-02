---
title: "Test::HTML::Content(3)"
name: "test-html-content"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-html-content/"
description: "Test::HTML::Content – Perl extension for testing HTML output"
---

<p>Test::HTML::Content – Perl extension for testing HTML output</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::HTML::Content( tests =&gt; 13 );
  $HTML = "&lt;html&gt;&lt;title&gt;A test page&lt;/title&gt;&lt;body&gt;&lt;p&gt;Home page&lt;/p&gt;
           &lt;img src='http://www.perl.com/camel.png' alt='camel'&gt;
           &lt;a href='http://www.perl.com'&gt;Perl&lt;/a&gt;
           &lt;img src='http://www.perl.com/camel.png' alt='more camel'&gt;
           &lt;!--Hidden message--&gt;&lt;/body&gt;&lt;/html&gt;";
  link_ok($HTML,"http://www.perl.com","We link to Perl");
  no_link($HTML,"http://www.pearl.com","We have no embarassing typos");
  link_ok($HTML,qr"http://[a-z]+\.perl.com","We have a link to perl.com");
  title_count($HTML,1,"We have one title tag");
  title_ok($HTML,qr/test/);
  tag_ok($HTML,"img", {src =&gt; "http://www.perl.com/camel.png"},
                        "We have an image of a camel on the page");
  tag_count($HTML,"img", {src =&gt; "http://www.perl.com/camel.png"}, 2,
                        "In fact, we have exactly two camel images on the page");
  no_tag($HTML,"blink",{}, "No annoying blink tags ..." );
  # We can check the textual contents
  text_ok($HTML,"Perl");
  # We can also check the contents of comments
  comment_ok($HTML,"Hidden message");
  # Advanced stuff
  # Using a regular expression to match against
  # tag attributes - here checking there are no ugly styles
  no_tag($HTML,"p",{ style =&gt; qr'ugly$' }, "No ugly styles" );
  # REs also can be used for substrings in comments
  comment_ok($HTML,qr"[hH]idden\s+mess");
  # and if you have XML::LibXML or XML::XPath, you can
  # even do XPath queries yourself:
  xpath_ok($HTML,'/html/body/p','HTML is somewhat wellformed');
  no_xpath($HTML,'/html/head/p','HTML is somewhat wellformed');</code></pre><h2>DESCRIPTION</h2>
<p>This is a module to test the HTML output of your programs in simple test scripts. It can test a scalar (presumably containing HTML) for the presence (or absence, or a specific number) of tags having (or lacking) specific attributes. Unspecified attributes are ignored, and the attribute values can be specified as either scalars (meaning a match succeeds if the strings are identical) or regular expressions (meaning that a match succeeds if the actual attribute value is matched by the given RE) or undef (meaning that the attribute must not be present).</p>
<p>If you want to specify or test the deeper structure of the HTML (for example, META tags within the BODY) or the (textual) content of tags, you will have to resort to &quot;xpath_ok&quot;,&quot;xpath_count&quot; and &quot;no_xpath&quot;, which take an XPath expression. If you find yourself crafting very complex XPath expression to verify the structure of your output, it is time to rethink your testing process and maybe use a template based solution or simply compare against prefabricated files as a whole.</p>
<p>The used HTML parser is HTML::TokeParser, the used XPath module is XML::XPath or XML::LibXML. XML::XPath needs valid xHTML, XML::LibXML will try its best to force your code into xHTML, but it is best to supply valid xHTML (snippets) to the test functions.</p>
<p>If no XPath parsers/interpreters are available, the tests will automatically skip, so your users won't need to install XML::XPath or XML::LibXML. The module then falls back onto a crude implementation of the core functions for tags, links, comments and text, and the diagnostic output of the tests varies a bit.</p>
<p>The test functionality is derived from Test::Builder, and the export behaviour is the same. When you use Test::HTML::Content, a set of HTML testing functions is exported into the namespace of the caller.</p> <h3>EXPORT</h3>
<p>Exports the bunch of test functions :</p>

<pre>  link_ok() no_link() link_count()
  tag_ok() no_tag() tag_count()
  text_ok no_text() text_count()
  comment_ok() no_comment() comment_count()
  xpath_ok() no_xpath() xpath_count()
  has_declaration() no_declaration()
</pre> <h3>CONSIDERATIONS</h3>
<p>The module reparses the HTML string every time a test function is called. This will make running many tests over the same, large HTML stream relatively slow. A possible speedup could be simple minded caching mechanism that keeps the most recent HTML stream in a cache.</p> <h3>CAVEATS</h3>
<p>The test output differs between XPath and HTML parsing, because XML::XPath delivers the complete node including the content, where my HTML parser only delivers the start tag. So don't make your tests depend on the _exact_ output of my tests. It was a pain to do so in my test scripts for this module and if you really want to, take a look at the included test scripts.</p>
<p>The title functions &quot;title_ok&quot; and &quot;no_title&quot; rely on the XPath functionality and will thus skip if XPath functionality is unavailable.</p> <h3>BUGS</h3>
<p>Currently, if there is text split up by comments, the text will be seen as two separate entities, so the following dosen't work :</p>

<pre>  is_text( &quot;Hello&lt;!-- brave new--&gt; World&quot;, &quot;Hello World&quot; );
</pre>
<p>Whether this is a real bug or not, I don't know at the moment - most likely, I'll modify <b>text_ok()</b> and siblings to ignore embedded comments.</p> <h3>TODO</h3>
<p>My things on the todo list for this module. Patches are welcome !</p>
<ul> <li>Refactor the code to fold some of the internal routines</li> <li>Implement a cache for the last parsed tree / token sequence</li> <li>Possibly <b>diag()</b> the row/line number for failing tests</li> <li>Allow RE instead of plain strings in the functions (for tags themselves). This one is most likely useless.</li>
</ul> <h2>LICENSE</h2>
<p>This code may be distributed under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Max Maischein &lt;corion@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), Test::Builder,Test::Simple,Test::HTML::Lint.</p>

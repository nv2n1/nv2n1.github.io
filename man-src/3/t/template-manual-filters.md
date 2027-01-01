---
title: "Template::Manual::Filters(3)"
name: "template-manual-filters"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-manual-filters/"
description: "Template::Manual::Filters – Standard filters"
---

<p>Template::Manual::Filters – Standard filters</p> <h2>format(format)</h2>
<p>The &quot;format&quot; filter takes a format string as a parameter (as per printf()) and formats each line of text accordingly.</p>

<pre>    [% FILTER format('&lt;!-- %-40s --&gt;') %]
    This is a block of text filtered
    through the above format.
    [% END %]
</pre>
<p>Output:</p>

<pre>    &lt;!-- This is a block of text filtered        --&gt;
    &lt;!-- through the above format.               --&gt;
</pre> <h2>upper</h2>
<p>Folds the input to UPPER CASE.</p>

<pre>    [% &quot;hello world&quot; FILTER upper %]
</pre>
<p>Output:</p>

<pre>    HELLO WORLD
</pre> <h2>lower</h2>
<p>Folds the input to lower case.</p>

<pre>    [% &quot;Hello World&quot; FILTER lower %]
</pre>
<p>Output:</p>

<pre>    hello world
</pre> <h2>ucfirst</h2>
<p>Folds the first character of the input to UPPER CASE.</p>

<pre>    [% &quot;hello&quot; FILTER ucfirst %]
</pre>
<p>Output:</p>

<pre>    Hello
</pre> <h2>lcfirst</h2>
<p>Folds the first character of the input to lower case.</p>

<pre>    [% &quot;HELLO&quot; FILTER lcfirst %]
</pre>
<p>Output:</p>

<pre>    hELLO
</pre> <h2>trim</h2>
<p>Trims any leading or trailing whitespace from the input text. Particularly useful in conjunction with &quot;INCLUDE&quot;, &quot;PROCESS&quot;, etc., having the same effect as the &quot;TRIM&quot; configuration option.</p>

<pre>    [% INCLUDE myfile | trim %]
</pre> <h2>collapse</h2>
<p>Collapse any whitespace sequences in the input text into a single space. Leading and trailing whitespace (which would be reduced to a single space) is removed, as per trim.</p>

<pre>    [% FILTER collapse %]
       The   cat
       sat    on
       the   mat
    [% END %]
</pre>
<p>Output:</p>

<pre>    The cat sat on the mat
</pre> <h2>html</h2>
<p>Converts the characters &quot;&lt;&quot;, &quot;&gt;&quot;, &quot;&amp;&quot; and &quot;&quot;&quot; to &quot;&amp;lt;&quot;, &quot;&amp;gt;&quot;, &quot;&amp;amp;&quot;, and &quot;&amp;quot;&quot; respectively, protecting them from being interpreted as representing HTML tags or entities.</p>

<pre>    [% FILTER html %]
    Binary &quot;&lt;=&gt;&quot; returns -1, 0, or 1 depending on...
    [% END %]
</pre>
<p>Output:</p>

<pre>    Binary &quot;&amp;lt;=&amp;gt;&quot; returns -1, 0, or 1 depending on...
</pre> <h2>html_entity</h2>
<p>The &quot;html&quot; filter is fast and simple but it doesn't encode the full range of HTML entities that your text may contain. The &quot;html_entity&quot; filter uses either the &quot;Apache::Util&quot; module (which is written in C and is therefore faster) or the &quot;HTML::Entities&quot; module (written in Perl but equally as comprehensive) to perform the encoding.</p>
<p>If one or other of these modules are installed on your system then the text will be encoded (via the escape_html() or encode_entities() subroutines respectively) to convert all extended characters into their appropriate HTML entities (e.g. converting '&quot;?&quot;' to '&quot;&amp;eacute;&quot;'). If neither module is available on your system then an '&quot;html_entity&quot;' exception will be thrown reporting an appropriate message.</p>
<p>If you want to force TT to use one of the above modules in preference to the other, then call either of the Template::Filters class methods: <b>use_html_entities()</b> or <b>use_apache_util()</b>.</p>

<pre>    use Template::Filters;
    Template::Filters-&gt;use_html_entities;
</pre>
<p>For further information on HTML entity encoding, see &lt;http://www.w3.org/TR/REC-html40/sgml/entities.html&gt;.</p> <h2>xml</h2>
<p>Same as the &quot;html&quot; filter, but adds &quot;&amp;apos;&quot; which is the fifth XML built-in entity.</p> <h2>html_para</h2>
<p>This filter formats a block of text into HTML paragraphs. A sequence of two or more newlines is used as the delimiter for paragraphs which are then wrapped in HTML &quot;&lt;p&gt;&quot;...&quot;&lt;/p&gt;&quot; tags.</p>

<pre>    [% FILTER html_para %]
    The cat sat on the mat.
    Mary had a little lamb.
    [% END %]
</pre>
<p>Output:</p>

<pre>    &lt;p&gt;
    The cat sat on the mat.
    &lt;/p&gt;
    &lt;p&gt;
    Mary had a little lamb.
    &lt;/p&gt;
</pre> <h2>html_break / html_para_break</h2>
<p>Similar to the html_para filter described above, but uses the HTML tag sequence &quot;&lt;br&gt;&lt;br&gt;&quot; to join paragraphs.</p>

<pre>    [% FILTER html_break %]
    The cat sat on the mat.
    Mary had a little lamb.
    [% END %]
</pre>
<p>Output:</p>

<pre>    The cat sat on the mat.
    &lt;br&gt;
    &lt;br&gt;
    Mary had a little lamb.
</pre> <h2>html_line_break</h2>
<p>This filter replaces any newlines with &quot;&lt;br&gt;&quot; HTML tags, thus preserving the line breaks of the original text in the HTML output.</p>

<pre>    [% FILTER html_line_break %]
    The cat sat on the mat.
    Mary had a little lamb.
    [% END %]
</pre>
<p>Output:</p>

<pre>    The cat sat on the mat.&lt;br&gt;
    Mary had a little lamb.&lt;br&gt;
</pre> <h2>uri</h2>
<p>This filter URI escapes the input text, converting any characters outside of the permitted URI character set (as defined by RFC 3986) into a %nn hex escape.</p>

<pre>    [% 'my file.html' | uri %]
</pre>
<p>Output:</p>

<pre>    my%20file.html
</pre>
<p>The uri filter correctly encodes all reserved characters, including &quot;&amp;&quot;, &quot;@&quot;, &quot;/&quot;, &quot;;&quot;, &quot;:&quot;, &quot;=&quot;, &quot;+&quot;, &quot;?&quot; and &quot;$&quot;. This filter is typically used to encode parameters in a URL that could otherwise be interpreted as part of the URL. Here's an example:</p>

<pre>    [% path  = 'http://tt2.org/example'
       back  = '/other?foo=bar&amp;baz=bam'
       title = 'Earth: &quot;Mostly Harmless&quot;'
    %]
    &lt;a href=&quot;[% path %]?back=[% back | uri %]&amp;title=[% title | uri %]&quot;&gt;
</pre>
<p>The output generated is rather long so we'll show it split across two lines:</p>

<pre>    &lt;a href=&quot;http://tt2.org/example?back=%2Fother%3Ffoo%3Dbar%26
    baz%3Dbam&amp;title=Earth%3A%20%22Mostly%20Harmless%22&quot;&gt;
</pre>
<p>Without the uri filter the output would look like this (also split across two lines).</p>

<pre>    &lt;a href=&quot;http://tt2.org/example?back=/other?foo=bar
    &amp;baz=bam&amp;title=Earth: &quot;Mostly Harmless&quot;&quot;&gt;
</pre>
<p>In this rather contrived example we've manage to generate both a broken URL (the repeated &quot;?&quot; is not allowed) and a broken HTML element (the href attribute is terminated by the first &quot;&quot;&quot; after &quot;Earth: &quot; leaving &quot;Mostly Harmless&quot;&quot; dangling on the end of the tag in precisely the way that harmless things shouldn't dangle). So don't do that. Always use the uri filter to encode your URL parameters.</p>
<p>However, you should <b>not</b> use the uri filter to encode an entire URL.</p>

<pre>   &lt;a href=&quot;[% page_url | uri %]&quot;&gt;   # WRONG!
</pre>
<p>This will incorrectly encode any reserved characters like &quot;:&quot; and &quot;/&quot; and that's almost certainly not what you want in this case. Instead you should use the <b>url</b> (note spelling) filter for this purpose.</p>

<pre>   &lt;a href=&quot;[% page_url | url %]&quot;&gt;   # CORRECT
</pre>
<p>Please note that this behaviour was changed in version 2.16 of the Template Toolkit. Prior to that, the uri filter did not encode the reserved characters, making it technically incorrect according to the RFC 2396 specification (since superceded by RFC2732 and RFC3986). So we fixed it in 2.16 and provided the url filter to implement the old behaviour of not encoding reserved characters.</p>
<p>As of version 2.28 of the Template Toolkit, the &quot;uri&quot; and url filters use the unsafe character set defined by RFC3986. This means that certain characters (&quot;(&quot;, &quot;)&quot;, &quot;*&quot;, &quot;!&quot;, &quot;'&quot;, and '&quot;') are now deemed unsafe and will be escaped as hex character sequences.</p>
<p>The ability to use the RFC3986 character set was added in 2.26 but not enabled by default; double quote was incorrectly deemed safe in 2.26 but correctly escaped in 2.27.</p>
<p>If you want to enable the old behaviour then call the use_rfc2732() method in Template::Filters</p>

<pre>    use Template::Filters
    Template::Filters-&gt;use_rfc2732;
</pre> <h2>url</h2>
<p>The url filter is a less aggressive version of the uri filter. It encodes any characters outside of the permitted URI character set (as defined by RFC 2396) into %nn hex escapes. However, unlike the uri filter, the url filter does <b>not</b> encode the reserved characters &quot;&amp;&quot;, &quot;@&quot;, &quot;/&quot;, &quot;;&quot;, &quot;:&quot;, &quot;=&quot;, &quot;+&quot;, &quot;?&quot; and &quot;$&quot;.</p> <h2>indent(pad)</h2>
<p>Indents the text block by a fixed pad string or width. The '&quot;pad&quot;' argument can be specified as a string, or as a numerical value to indicate a pad width (spaces). Defaults to 4 spaces if unspecified.</p>

<pre>    [% FILTER indent('ME&gt; ') %]
    blah blah blah
    cabbages, rhubard, onions
    [% END %]
</pre>
<p>Output:</p>

<pre>    ME&gt; blah blah blah
    ME&gt; cabbages, rhubard, onions
</pre> <h2>truncate(length,dots)</h2>
<p>Truncates the text block to the length specified, or a default length of 32. Truncated text will be terminated with '&quot;...&quot;' (i.e. the '&quot;...&quot;' falls inside the required length, rather than appending to it).</p>

<pre>    [% FILTER truncate(21) %]
    I have much to say on this matter that has previously
    been said on more than one occasion.
    [% END %]
</pre>
<p>Output:</p>

<pre>    I have much to say...
</pre>
<p>If you want to use something other than '&quot;...&quot;' you can pass that as a second argument.</p>

<pre>    [% FILTER truncate(27, '&amp;hellip;') %]
    I have much to say on this matter that has previously
    been said on more than one occasion.
    [% END %]
</pre>
<p>Output:</p>

<pre>    I have much to say on this&amp;hellip;
</pre>
<p>HTML character entity references (e.g. &quot;&amp;hellip;&quot;, &quot;&amp;#8230;&quot;, &quot;&amp;#x2026;&quot;) in the suffix are counted by their visual width (one character each), not by their string length. Entity references in the input text are also treated as single characters, so they will not be split in the middle.</p> <h2>repeat(iterations)</h2>
<p>Repeats the text block for as many iterations as are specified (default: 1).</p>

<pre>    [% FILTER repeat(3) %]
    We want more beer and we want more beer,
    [% END %]
    We are the more beer wanters!
</pre>
<p>Output:</p>

<pre>    We want more beer and we want more beer,
    We want more beer and we want more beer,
    We want more beer and we want more beer,
    We are the more beer wanters!
</pre> <h2>remove(string)</h2>
<p>Searches the input text for any occurrences of the specified string and removes them. A Perl regular expression may be specified as the search string.</p>

<pre>    [% &quot;The  cat  sat  on  the  mat&quot; FILTER remove('\s+') %]
</pre>
<p>Output:</p>

<pre>    Thecatsatonthemat
</pre> <h2>replace(search, replace)</h2>
<p>Similar to the remove filter described above, but taking a second parameter which is used as a replacement string for instances of the search string.</p>

<pre>    [% &quot;The  cat  sat  on  the  mat&quot; | replace('\s+', '_') %]
</pre>
<p>Output:</p>

<pre>    The_cat_sat_on_the_mat
</pre> <h2>redirect(file, options)</h2>
<p>The &quot;redirect&quot; filter redirects the output of the block into a separate file, specified relative to the &quot;OUTPUT_PATH&quot; configuration item.</p>

<pre>    [% FOREACH user IN myorg.userlist %]
       [% FILTER redirect(&quot;users/${user.id}.html&quot;) %]
          [% INCLUDE userinfo %]
       [% END %]
    [% END %]
</pre>
<p>or more succinctly, using side-effect notation:</p>

<pre>    [%  FOREACH user IN myorg.userlist;
          INCLUDE userinfo
            FILTER redirect(&quot;users/${user.id}.html&quot;);
        END
    %]
</pre>
<p>A &quot;file&quot; exception will be thrown if the &quot;OUTPUT_PATH&quot; option is undefined.</p>
<p>An optional &quot;binmode&quot; argument can follow the filename to explicitly set the output file to binary mode.</p>

<pre>    [% PROCESS my/png/generator
         FILTER redirect(&quot;images/logo.png&quot;, binmode=1) %]
</pre>
<p>For backwards compatibility with earlier versions, a single true/false value can be used to set binary mode.</p>

<pre>    [% PROCESS my/png/generator
         FILTER redirect(&quot;images/logo.png&quot;, 1) %]
</pre>
<p>For the sake of future compatibility and clarity, if nothing else, we would strongly recommend you explicitly use the named &quot;binmode&quot; option as shown in the first example.</p> <h2>eval / evaltt</h2>
<p>The &quot;eval&quot; filter evaluates the block as template text, processing any directives embedded within it. This allows template variables to contain template fragments, or for some method to be provided for returning template fragments from an external source such as a database, which can then be processed in the template as required.</p>

<pre>    my $vars  = {
        fragment =&gt; &quot;The cat sat on the [% place %]&quot;,
    };
    $template-&gt;process($file, $vars);
</pre>
<p>The following example:</p>

<pre>    [% fragment | eval %]
</pre>
<p>is therefore equivalent to</p>

<pre>    The cat sat on the [% place %]
</pre>
<p>The &quot;evaltt&quot; filter is provided as an alias for &quot;eval&quot;.</p> <h2>perl / evalperl</h2>
<p>The &quot;perl&quot; filter evaluates the block as Perl code. The &quot;EVAL_PERL&quot; option must be set to a true value or a &quot;perl&quot; exception will be thrown.</p>

<pre>    [% my_perl_code | perl %]
</pre>
<p>In most cases, the &quot;[% PERL %]&quot; ... &quot;[% END %]&quot; block should suffice for evaluating Perl code, given that template directives are processed before being evaluate as Perl. Thus, the previous example could have been written in the more verbose form:</p>

<pre>    [% PERL %]
    [% my_perl_code %]
    [% END %]
</pre>
<p>as well as</p>

<pre>    [% FILTER perl %]
    [% my_perl_code %]
    [% END %]
</pre>
<p>The &quot;evalperl&quot; filter is provided as an alias for &quot;perl&quot; for backwards compatibility.</p> <h2>stdout(options)</h2>
<p>The stdout filter prints the output generated by the enclosing block to &quot;STDOUT&quot;. The &quot;binmode&quot; option can be passed as either a named parameter or a single argument to set &quot;STDOUT&quot; to binary mode (see the binmode perl function).</p>

<pre>    [% PROCESS something/cool
           FILTER stdout(binmode=1) # recommended %]
    [% PROCESS something/cool
           FILTER stdout(1)         # alternate %]
</pre>
<p>The &quot;stdout&quot; filter can be used to force &quot;binmode&quot; on &quot;STDOUT&quot;, or also inside &quot;redirect&quot;, &quot;null&quot; or &quot;stderr&quot; blocks to make sure that particular output goes to &quot;STDOUT&quot;. See the &quot;null&quot; filter below for an example.</p> <h2>stderr</h2>
<p>The stderr filter prints the output generated by the enclosing block to &quot;STDERR&quot;.</p> <h2>null</h2>
<p>The &quot;null&quot; filter prints nothing. This is useful for plugins whose methods return values that you don't want to appear in the output. Rather than assigning every plugin method call to a dummy variable to silence it, you can wrap the block in a null filter:</p>

<pre>    [% FILTER null;
        USE im = GD.Image(100,100);
        black = im.colorAllocate(0,   0, 0);
        red   = im.colorAllocate(255,0,  0);
        blue  = im.colorAllocate(0,  0,  255);
        im.arc(50,50,95,75,0,360,blue);
        im.fill(50,50,red);
        im.png | stdout(1);
       END;
    -%]
</pre>
<p>Notice the use of the &quot;stdout&quot; filter to ensure that a particular expression generates output to &quot;STDOUT&quot; (in this case in binary mode).</p>

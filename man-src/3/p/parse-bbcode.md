---
title: "Parse::BBCode(3)"
name: "parse-bbcode"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-bbcode/"
description: "Parse::BBCode – Module to parse BBCode and render it as HTML or text"
---

<p>Parse::BBCode – Module to parse BBCode and render it as HTML or text</p> <h2>SYNOPSIS</h2>
<p>Parse::BBCode parses common bbcode like</p><pre><code>    [b]bold[/b] [size=10]big[/size]</code></pre><p>short tags like</p><pre><code>    [foo://test]</code></pre><p>and custom bbcode tags.</p><p>For the documentation of short tags, see "SHORT TAGS".</p><p>To parse a bbcode string, set up a parser with the default HTML defintions of Parse::BBCode::HTML:</p><pre><code>    # render bbcode to HTML
    use Parse::BBCode;
    my $p = Parse::BBCode-&gt;new();
    my $code = 'some [b]b code[/b]';
    my $rendered = $p-&gt;render($code);
    # parse bbcode, manipulate tree and render
    use Parse::BBCode;
    my $p = Parse::BBCode-&gt;new();
    my $code = 'some [b]b code[/b]';
    my $tree = $p-&gt;parse($code);
    # do something with $tree
    my $rendered = $p-&gt;render_tree($tree);</code></pre><p>Or if you want to define your own tags:</p><pre><code>    my $p = Parse::BBCode-&gt;new({
            tags =&gt; {
                # load the default tags
                Parse::BBCode::HTML-&gt;defaults,
                # add/override tags
                url =&gt; 'url:&lt;a href="%{link}A"&gt;%{parse}s&lt;/a&gt;',
                i   =&gt; '&lt;i&gt;%{parse}s&lt;/i&gt;',
                b   =&gt; '&lt;b&gt;%{parse}s&lt;/b&gt;',
                noparse =&gt; '&lt;pre&gt;%{html}s&lt;/pre&gt;',
                code =&gt; sub {
                    my ($parser, $attr, $content, $attribute_fallback) = @_;
                    if ($attr eq 'perl') {
                        # use some syntax highlighter
                        $content = highlight_perl($content);
                    }
                    else {
                        $content = Parse::BBCode::escape_html($$content);
                    }
                    "&lt;tt&gt;$content&lt;/tt&gt;"
                },
                test =&gt; 'this is klingon: %{klingon}s',
            },
            escapes =&gt; {
                klingon =&gt; sub {
                    my ($parser, $tag, $text) = @_;
                    return translate_into_klingon($text);
                },
            },
        }
    );
    my $code = 'some [b]b code[/b]';
    my $parsed = $p-&gt;render($code);</code></pre><h2>DESCRIPTION</h2>
<p>If you set up the Parse::BBCode object without arguments, the default tags are loaded, and any text outside or inside of parseable tags will go through a default subroutine which escapes HTML and replaces newlines with &lt;br&gt; tags. If you need to change this you can set the options 'url_finder', 'text_processor' and 'linebreaks'.</p> <h3>METHODS</h3>
<dl> 
<dt>new</dt> 
<dd>Constructor. Takes a hash reference with options as an argument.  <pre>    my $parser = Parse::BBCode-&gt;new({
        tags =&gt; {
            url =&gt; ...,
            i   =&gt; ...,
        },
        escapes =&gt; {
            link =&gt; ...,
        },
        close_open_tags   =&gt; 1, # default 0
        strict_attributes =&gt; 0, # default 1
        direct_attributes =&gt; 1, # default 1
        url_finder        =&gt; 1, # default 0
        smileys           =&gt; 0, # default 0
        linebreaks        =&gt; 1, # default 1
    );
    </pre> </dd>
</dl> <dl> 
<dt>tags</dt> 
<dd>See &quot;TAG DEFINITIONS&quot;</dd> 
<dt>escapes</dt> 
<dd>See &quot;ESCAPES&quot;</dd> 
<dt>url_finder</dt> 
<dd>See &quot;URL FINDER&quot;</dd> 
<dt>smileys</dt> 
<dd>If you want to replace smileys with an icon:  <pre>    my $parser = Parse::BBCode-&gt;new({
            smileys =&gt; {
                base_url =&gt; '/your/url/to/icons/',
                icons =&gt; { qw/ :-) smile.png :-( sad.png / },
                # sprintf format:
                # first argument url
                # second argument original text smiley (HTML escaped)
                format =&gt; '&lt;img src=&quot;%s&quot; alt=&quot;%s&quot;&gt;',
                # if you need the url and text in a different order
                # see perldoc -f sprintf, e.g.
                # format =&gt; '&lt;img alt=&quot;%2$s&quot; src=&quot;%1$s&quot;&gt;',
            },
        });
    </pre> <p>This subroutine will be applied during the url_finder (or first, if url_finder is 0), and the rest will get processed by the text procesor (default escaping html and replacing linebreaks).</p> <p>Smileys are only replaced if surrounded by whitespace or start/end of line/text.</p>  <pre>    [b]bold&lt;hr&gt; :-)[/b] :-(
    </pre> <p>In this example both smileys will be replaced. The first smiley is at the end of the text because the text inside [b][/b] is processed on its own.</p> <p>Open to any suggestions here.</p> </dd> 
<dt>linebreaks</dt> 
<dd>The default text processor replaces linebreaks with &lt;br&gt;\n. If you don't want this, set 'linebreaks' to 0.</dd> 
<dt>text_processor</dt> 
<dd>If you need to add any customized text processing (like smiley parsing, for example), you can pass a subroutine here. Note that this subroutine also needs to do HTML escaping itself! <p>See &quot;TEXT PROCESSORS&quot;</p> </dd> 
<dt>close_open_tags</dt> 
<dd>Default: 0 <p>If set to true (1), it will close open tags at the end or before block tags.</p> </dd> 
<dt>strict_attributes</dt> 
<dd>Default: 1 <p>If set to true (1), tags with invalid attributes are left unparsed. If set to false (0), the attribute for this tags will be empty.</p> <p>An invalid attribute:</p>  <pre>    [foo=bar far boo]...[/foo]
    </pre> <p>I might add an option to define your own attribute validation. Contact me if you'd like to have this.</p> </dd> 
<dt>direct_attributes</dt> 
<dd>Default: 1 <p>Normal tag syntax is:</p>  <pre>  [tag=val1 attr2=val2 ...]
    </pre> <p>If set to 0, tag syntax is</p>  <pre>  [tag attr2=val2 ...]
    </pre> </dd> 
<dt>attribute_quote</dt> 
<dd>You can change how the attribute values shuold be quoted. Default is a double quote (which is still optional):  <pre>  my $parser = Parse::BBCode-&gt;new(
      attribute_quote =&gt; '&quot;',
      ...
  );
  [tag=&quot;foo&quot; attr=&quot;bar&quot; attr2=baz]...[/tag]
    </pre> <p>If you set it to single quote:</p>  <pre>  my $parser = Parse::BBCode-&gt;new(
      attribute_quote =&gt; &quot;'&quot;,
      ...
  );
  [tag='foo' attr=bar attr2='baz']...[/tag]
    </pre> <p>You can also set it to both: &quot;'&quot;&quot;. Then both quoting types are allowed:</p>  <pre>  my $parser = Parse::BBCode-&gt;new(
      attribute_quote =&gt; q/'&quot;/,
      ...
  );
  [tag='foo' attr=&quot;bar&quot; attr2=baz]...[/tag]
    </pre> </dd> 
<dt>attribute_parser</dt> 
<dd>You can pass a subref that overrides the default attribute parsing. See &quot;ATTRIBUTE PARSING&quot;</dd> 
<dt>strip_linebreaks</dt> 
<dd>Default: 1 <p>Strips linebreaks at start/end of block tags</p> </dd>
</dl> 
<dl> 
<dt>render</dt> 
<dd>Input: The text to parse, optional hashref <p>Returns: the rendered text</p>  <pre>    my $rendered = $parser-&gt;render($bbcode);
    </pre> <p>You can pass an optional hashref with information you need inside of your self-defined rendering subs. For example if you want to display code in a codebox with a link to download the code you need the id of the article (in a forum) and the number of the code tag.</p>  <pre>    my $parsed = $parser-&gt;render($bbcode, { article_id =&gt; 23 });
    # in the rendering sub:
        my ($parser, $attr, $content, $attribute_fallback, $tag, $info) = @_;
        my $article_id = $parser-&gt;get_params-&gt;{article_id};
        my $code_id = $tag-&gt;get_num;
        # write downloadlink like
        # download.pl?article_id=$article_id;code_id=$code_id
        # in front of the displayed code
    </pre> <p>See examples/code_download.pl for a complete example of how to set up the rendering and how to extract the code from the tree. If run as a CGI skript it will give you a dialogue to save the code into a file, including a reasonable default filename.</p> </dd> 
<dt>parse</dt> 
<dd>Input: The text to parse. <p>Returns: the parsed tree (a Parse::BBCode::Tag object)</p>  <pre>    my $tree = $parser-&gt;parse($bbcode);
    </pre> </dd> 
<dt>render_tree</dt> 
<dd>Input: the parse tree <p>Returns: The rendered text</p>  <pre>    my $parsed = $parser-&gt;render_tree($tree);
    </pre> <p>You can pass an optional hashref, for explanation see &quot;render&quot;</p> </dd> 
<dt>forbid</dt> 
<dd> <pre>    $parser-&gt;forbid(qw/ img url /);
    </pre> <p>Disables the given tags.</p> </dd> 
<dt>permit</dt> 
<dd> <pre>    $parser-&gt;permit(qw/ img url /);
    </pre> <p>Enables the given tags if they are in the tag definitions.</p> </dd> 
<dt>escape_html</dt> 
<dd>Utility to substitute  <pre>    &lt;&gt;&amp;&quot;'
    </pre> <p>with their HTML entities.</p>  <pre>    my $escaped = Parse::BBCode::escape_html($text);
    </pre> </dd> 
<dt>error</dt> 
<dd>If the given bbcode is invalid (unbalanced or wrongly nested classes), currently <b>Parse::BBCode::render()</b> will either leave the invalid tags unparsed, or, if you set the option &quot;close_open_tags&quot;, try to add closing tags. If this happened &quot;error()&quot; will return the invalid tag(s), otherwise false. To get the corrected bbcode (if you set &quot;close_open_tags&quot;) you can get the tree and return the raw text from it:  <pre>    if ($parser-&gt;error) {
        my $tree = $parser-&gt;get_tree;
        my $corrected = $tree-&gt;raw_text;
    }
    </pre> </dd> 
<dt>parse_attributes</dt> 
<dd>You can inherit from Parse::BBCode and define your own attribute parsing. See &quot;ATTRIBUTE PARSING&quot;.</dd> 
<dt>new_tag</dt> 
<dd>Returns a Parse::BBCode::Tag object. It just does: <br/> shift; <br/> Parse::BBCode::Tag-&gt;new(@_); <p>If you want your own tag class, inherit from Parse::BBCode and let it return Parse::BBCode::YourTag-&gt;new</p> </dd>
</dl> <h3>TAG DEFINITIONS</h3>
<p>Here is an example of all the current definition possibilities:</p>

<pre>    my $p = Parse::BBCode-&gt;new({
            tags =&gt; {
                i   =&gt; '&lt;i&gt;%s&lt;/i&gt;',
                b   =&gt; '&lt;b&gt;%{parse}s&lt;/b&gt;',
                size =&gt; '&lt;font size=&quot;%a&quot;&gt;%{parse}s&lt;/font&gt;',
                url =&gt; 'url:&lt;a href=&quot;%{link}A&quot;&gt;%{parse}s&lt;/a&gt;',
                wikipedia =&gt; 'url:&lt;a href=&quot;http://wikipedia.../?search=%{uri}A&quot;&gt;%{parse}s&lt;/a&gt;',
                noparse =&gt; '&lt;pre&gt;%{html}s&lt;/pre&gt;',
                quote =&gt; 'block:&lt;blockquote&gt;%s&lt;/blockquote&gt;',
                code =&gt; {
                    code =&gt; sub {
                        my ($parser, $attr, $content, $attribute_fallback) = @_;
                        if ($attr eq 'perl') {
                            # use some syntax highlighter
                            $content = highlight_perl($$content);
                        }
                        else {
                            $content = Parse::BBCode::escape_html($$content);
                        }
                        &quot;&lt;tt&gt;$content&lt;/tt&gt;&quot;
                    },
                    parse =&gt; 0,
                    class =&gt; 'block',
                },
                hr =&gt; {
                    class =&gt; 'block',
                    output =&gt; '&lt;hr&gt;',
                    single =&gt; 1,
                },
            },
        }
    );
</pre>
<p>The following list explains the above tag definitions:</p>
<dl> 
<dt>%s</dt> 
<dd> <pre>    i =&gt; '&lt;i&gt;%s&lt;/i&gt;'
    [i] italic &lt;html&gt; [/i]
    turns out as
    &lt;i&gt; italic &amp;lt;html&amp;gt; &lt;/i&gt;
    </pre> <p>So %s stands for the tag content. By default, it is parsed itself, so that you can nest tags.</p> </dd> 
<dt>&quot;%{parse}s&quot;</dt> 
<dd> <pre>    b   =&gt; '&lt;b&gt;%{parse}s&lt;/b&gt;'
    [b] bold &lt;html&gt; [/b]
    turns out as
    &lt;b&gt; bold &amp;lt;html&amp;gt; &lt;/b&gt;
    </pre> <p>&quot;%{parse}s&quot; is the same as %s because 'parse' is the default.</p> </dd> 
<dt>%a</dt> 
<dd> <pre>    size =&gt; '&lt;font size=&quot;%a&quot;&gt;%{parse}s&lt;/font&gt;'
    [size=7] some big text [/size]
    turns out as
    &lt;font size=&quot;7&quot;&gt; some big text &lt;/font&gt;
    </pre> <p>So %a stands for the tag attribute. By default it will be HTML escaped.</p> </dd> 
<dt>url tag, %A, &quot;%{link}A&quot;</dt> 
<dd> <pre>    url =&gt; 'url:&lt;a href=&quot;%{link}a&quot;&gt;%{parse}s&lt;/a&gt;'
    </pre> <p>the first thing you can see is the &quot;url:&quot; at the beginning - this defines the url tag as a tag with the class 'url', and urls must not be nested. So this class definition is mainly there to prevent generating wrong HTML. if you nest url tags only the outer one will be parsed.</p> <p>another thing you can see is how to apply a special escape. The attribute defined with &quot;%{link}a&quot; is checked for a valid URL. &quot;javascript:&quot; will be filtered.</p>  <pre>    [url=/foo.html]a link[/url]
    turns out as
    &lt;a href=&quot;/foo.html&quot;&gt;a link&lt;/a&gt;
    </pre> <p>Note that a tag like</p>  <pre>    [url]http://some.link.example[/url]
    </pre> <p>will turn out as</p>  <pre>    &lt;a href=&quot;&quot;&gt;http://some.link.example&lt;/a&gt;
    </pre> <p>In the cases where the attribute should be the same as the content you should use %A instead of %a which takes the content as the attribute as a fallback. You probably need this in all url-like tags:</p>  <pre>    url =&gt; 'url:&lt;a href=&quot;%{link}A&quot;&gt;%{parse}s&lt;/a&gt;',
    </pre> </dd> 
<dt>&quot;%{uri}A&quot;</dt> 
<dd>You might want to define your own urls, e.g. for wikipedia references:  <pre>    wikipedia =&gt; 'url:&lt;a href=&quot;http://wikipedia/?search=%{uri}A&quot;&gt;%{parse}s&lt;/a&gt;',
    </pre> <p>&quot;%{uri}A&quot; will uri-encode the searched term:</p>  <pre>    [wikipedia]Harold &amp; Maude[/wikipedia]
    [wikipedia=&quot;Harold &amp; Maude&quot;]a movie[/wikipedia]
    turns out as
    &lt;a href=&quot;http://wikipedia/?search=Harold+%26+Maude&quot;&gt;Harold &amp;amp; Maude&lt;/a&gt;
    &lt;a href=&quot;http://wikipedia/?search=Harold+%26+Maude&quot;&gt;a movie&lt;/a&gt;
    </pre> </dd> 
<dt>Don't parse tag content</dt> 
<dd>Sometimes you need to display verbatim bbcode. The simplest form would be a noparse tag:  <pre>    noparse =&gt; '&lt;pre&gt;%{html}s&lt;/pre&gt;'
    [noparse] [some]unbalanced[/foo] [/noparse]
    </pre> <p>With this definition the output would be</p>  <pre>    &lt;pre&gt; [some]unbalanced[/foo] &lt;/pre&gt;
    </pre> <p>So inside a noparse tag you can write (almost) any invalid bbcode. The only exception is the noparse tag itself:</p>  <pre>    [noparse] [some]unbalanced[/foo] [/noparse] [b]really bold[/b] [/noparse]
    </pre> <p>Output:</p>  <pre>    [some]unbalanced[/foo] &lt;b&gt;really bold&lt;/b&gt; [/noparse]
    </pre> <p>Because the noparse tag ends at the first closing tag, even if you have an additional opening noparse tag inside.</p> <p>The &quot;%{html}s&quot; defines that the content should be HTML escaped. If you don't want any escaping you can't say %s because the default is 'parse'. In this case you have to write &quot;%{noescape}&quot;.</p> </dd> 
<dt>Block tags</dt> 
<dd> <pre>    quote =&gt; 'block:&lt;blockquote&gt;%s&lt;/blockquote&gt;',
    </pre> <p>To force valid html you can add classes to tags. The default class is 'inline'. To declare it as a block add &quot;'block:&quot;&quot; to the start of the string. Block tags inside of inline tags will either close the outer tag(s) or leave the outer tag(s) unparsed, depending on the option &quot;close_open_tags&quot;.</p> </dd> 
<dt>Define subroutine for tag</dt> 
<dd>All these definitions might not be enough if you want to define your own code, for example to add a syntax highlighter. <p>Here's an example:</p>  <pre>    code =&gt; {
        code =&gt; sub {
            my ($parser, $attr, $content, $attribute_fallback, $tag, $info) = @_;
            if ($attr eq 'perl') {
                # use some syntax highlighter
                $content = highlight_perl($$content);
            }
            else {
                $content = Parse::BBCode::escape_html($$content);
            }
            &quot;&lt;tt&gt;$content&lt;/tt&gt;&quot;
        },
        parse =&gt; 0,
        class =&gt; 'block',
    },
    </pre> <p>So instead of a string you define a hash reference with a 'code' key and a sub reference. The other key is &quot;parse&quot; which is 0 by default. If it is 0 the content in the tag won't be parsed, just as in the noparse tag above. If it is set to 1 you will get the rendered content as an argument to the subroutine.</p> <p>The first argument to the subroutine is the Parse::BBCode object itself. The second argument is the attribute, the third is the already rendered tag content as a scalar reference and the fourth argument is the attribute fallback which is set to the content if the attribute is empty. The fourth argument is just for convenience. The fifth argument is the tag object (Parse::BBCode::Tag) itself, so if necessary you can get the original tag content by using:</p>  <pre>    my $original = $tag-&gt;raw_text;
    </pre> <p>The sixth argument is an info hash. It contains:</p>  <pre>    my $info = {
        tags =&gt; $tags,
        stack =&gt; $stack,
        classes =&gt; $classes,
    };
    </pre> <p>The variable $tags is a hashref which contains all tag names which are outside the current tag, with a count. This is convenient if you have to check if the current processed tag is inside a certain tag and you want to behave differently, like</p>  <pre>    if ($info-&gt;{tags}-&gt;{special}) {
        # we are somewhere inside [special]...[/special]
    }
    </pre> <p>The variable $stack contains an array ref with all outer tag names. So while processing the tag 'i' in</p>  <pre>    [quote][quote][b]bold [i]italic[/i][/b][/quote][/quote]
    </pre> <p>it contains <br/> [qw/ quote quote b i /]</p> <p>The variable $classes contains a hashref with all tag classes and their counts outside of the current processed tag. For example if you want to process URIs with URI::Find, and you are already in a tag with the class 'url' then you don't want to use URI::Find here.</p>  <pre>    unless ($info-&gt;{classes}-&gt;{url}) {
        # not inside of a url class tag ([url], [wikipedia, etc.)
        # parse text for urls with URI::Find
    }
    </pre> </dd> 
<dt>Single-Tags</dt> 
<dd>Sometimes you might want single tags like for a horizontal line:  <pre>    hr =&gt; {
        class =&gt; 'block',
        output =&gt; '&lt;hr&gt;',
        single =&gt; 1,
    },
    </pre> <p>The hr-Tag is a block tag (should not be inside inline tags), and it has no closing tag (option &quot;single&quot;)</p>  <pre>    [hr]
    Output:
    &lt;hr&gt;
    </pre> </dd>
</dl> <h2>ESCAPES</h2>
<pre>    my $p = Parse::BBCode-&gt;new({
        ...
        escapes =&gt; {
            link =&gt; sub {
            },
        },
    });
</pre>
<p>You can define or override escapes. Default escapes are html, uri, link, email, htmlcolor, num. An escape functions as a validator and filter. For example, the 'link' escape looks if it got a valid URI (starting with &quot;/&quot; or &quot;\w+://&quot;) and html-escapes it. It returns the empty string if the input is invalid.</p>
<p>See &quot;default_escapes&quot; in Parse::BBCode::HTML for the detailed list of escapes.</p> <h2>URL FINDER</h2>
<p>Usually one wants to also create hyperlinks from any url found in the bbcode, not only in url tags. The following code will use URI::Find to search for all types of urls (unless inside of a url tag itself), create a link in the given format and html-escape the rest. If the url is longer than 50 chars, it will cut the link title and append three dots. If you set max_length to 0, the title won't be cut.</p>

<pre>    my $p = Parse::BBCode-&gt;new({
            url_finder =&gt; {
                max_length  =&gt; 50,
                # sprintf format:
                format      =&gt; '&lt;a href=&quot;%s&quot; rel=&quot;nofollow&quot;&gt;%s&lt;/a&gt;',
            },
            tags =&gt; ...
        });
</pre>
<p>Note: If you use the special tag '' in the tag definitions you will overwrite the url finder and have to do that yourself.</p>
<p>Alternative:</p>

<pre>    my $p = Parse::BBCode-&gt;new({
            url_finder =&gt; 1,
            ...
</pre>
<p>This will use the default like shown above (max length 50 chars).</p>
<p>Default is 0.</p> <h2>ATTRIBUTES</h2>
<p>There are two types of tags. The default (option direct_attributes=1):</p>

<pre>    [foo=bar a=b c=d]
    [foo=&quot;text with space&quot; a=b c=d]
</pre>
<p>The parsed attribute structure will look like:</p>

<pre>    [ ['bar'], ['a' =&gt; 'b'], ['c' =&gt; 'd'] ]
</pre>
<p>Another bbcode variant doesn't use direct attributes:</p>

<pre>    [foo a=b c=d]
</pre>
<p>The resulting attribute structure will have an empty first element:</p>

<pre>    [ [''], ['a' =&gt; 'b'], ['c' =&gt; 'd'] ]
</pre> <h2>ATTRIBUTE PARSING</h2>
<p>If you have bbcode attributes that don't fit into the two standard syntaxes you can inherit from Parse::BBCode and overwrite the parse_attributes method, or you can pass an option attribute_parser contaning a subref.</p>
<p>Example:</p>

<pre>    [size=10]big[/size] [foo|bar|boo]footext[/foo] end
</pre>
<p>The size tag should be parsed normally, the foo tag needs different parsing.</p>

<pre>    sub parse_attributes {
        my ($self, %args) = @_;
        # $$text contains '|bar|boo]footext[/foo] end
        my $text = $args{text};
        my $tagname = $args{tag}; # 'foo'
        if ($tagname eq 'foo') {
            # work on $$text
            # result should be something like:
            # $$text should contain 'footext[/foo] end'
            my $valid = 1;
            my @attr = ( [''], [1 =&gt; 'bar'], [2 =&gt; 'boo'] );
            my $attr_string = '|bar|boo';
            return ($valid, [@attr], $attr_string, ']');
        }
        else {
            return shift-&gt;SUPER::parse_attributes(@_);
        }
    }
    my $parser = Parse::BBCode-&gt;new({
        ...
        attribute_parser =&gt; \&amp;parse_attributes,
    });
</pre>
<p>If the attributes are not valid, return</p>

<pre>    0, [ [''] ], '|bar|boo', ']'
</pre>
<p>If you don't find a closing square bracket, return:</p>

<pre>    0, [ [''] ], '|bar|boo', ''
</pre> <h2>TEXT PROCESSORS</h2>
<p>If you set url_finder and linebreaks to 1, the default text processor will work like this:</p>

<pre>    my $post_processor = \&amp;sub_for_escaping_HTML;
    $text = code_to_replace_urls($text, $post_processor);
    $text =~ s/\r?\n|\r/&lt;br&gt;\n/g;
    return $text;
</pre>
<p>It will be applied to text outside of bbcode and inside of parseable bbcode tags (and not to code tags or other tags with unparsed content).</p>
<p>If you need an additional post processor this usually cannot be done after the HTML escaping and url finding. So if you write a text processor it must do the HTML escaping itself. For example if you want to replace smileys with image tags you cannot simply do:</p>

<pre>    $text =~ s/ :-\) /&lt;img src=...&gt;/g;
</pre>
<p>because then the image tag would be HTML escaped after that. On the other hand it's usually not possible to do something like that *after* the HTML escaping since that might introduce text sequences that look like a smiley (or whatever you want to replace).</p>
<p>So a simple example for a customized text processor would be:</p>

<pre>    ...
    url_finder     =&gt; 1,
    linebreaks     =&gt; 1,
    text_processor =&gt; sub {
        # for $info hash description see render() method
        my ($text, $info) = @_;
        my $out = '';
        while ($text =~ s/(.*)( |^)(:\))(?= |$)//mgs) {
            # match a smiley and anything before
            my ($pre, $sp, $smiley) = ($1, $2, $3);
            # escape text and add smiley image tag
            $out .= Parse::BBCode::escape_html($pre) . $sp . '&lt;img src=...&gt;';
        }
        # leftover text
        $out .= Parse::BBCode::escape_html($text);
        return $out;
    },
</pre>
<p>This will result in: Replacing urls, applying your text_processor to the rest of the text and after that replace linebreaks with &lt;br&gt; tags.</p>
<p>If you want to completely define the plain text processor yourself (ignoring the 'linebreak', 'url_finder', 'smileys' and 'text_processor' options) you define the special tag with the empty string:</p>

<pre>    my $p = Parse::BBCode-&gt;new({
        tags =&gt; {
            '' =&gt; sub {
                my ($parser, $attr, $content, $info) = @_;
                return frobnicate($content);
                # remember to escape HTML!
            },
            ...
</pre> <h2>SHORT TAGS</h2>
<p>It can be very convenient to have short tags like [foo://id]. This is not really a part of BBCode, but I consider it as quite similar, so I added it to this module. For example to link to threads, cpan modules or wikipedia articles:</p>

<pre>    [thread://123]
    [thread://123|custom title]
    # can be implemented so that it links to thread 123 in the forum
    # and additionally fetch the thread title.
    [cpan://Module::Foo|some useful module]
    [wikipedia://Harold &amp; Maude]
</pre>
<p>You can define a short tag by adding the option &quot;short&quot;. The tag will work as a classic tag and short tag. If you only want to support the short version, set the option &quot;classic&quot; to 0.</p>

<pre>    my $p = Parse::BBCode-&gt;new({
            tags =&gt; {
                Parse::BBCode::HTML-&gt;defaults,
                wikipedia =&gt; {
                    short   =&gt; 1,
                    output  =&gt; '&lt;a href=&quot;http://wikipedia/?search=%{uri}A&quot;&gt;%{parse}s&lt;/a&gt;',
                    class   =&gt; 'url',
                    classic =&gt; 0, # don't support classic [wikipedia]...[/wikipedia]
                },
                thread =&gt; {
                    code =&gt; sub {
                        my ($parser, $attr, $content, $attribute_fallback) = @_;
                        my $id = $attribute_fallback;
                        if ($id =~ tr/0-9//c) {
                            return '[thread]' . encode_entities($id) . '[/thread]';
                        }
                        my $name;
                        if ($attr) {
                            # custom title will be in $attr
                            # [thread=123]custom title[/thread]
                            # [thread://123|custom title]
                            # already escaped
                            $name = $$content;
                        }
                        return qq{&lt;a href=&quot;/thread/$id&quot;&gt;$name&lt;/a&gt;};
                    },
                    short   =&gt; 1,
                    classic =&gt; 1, # default is 1
                },
            },
        }
    );
</pre> <h2>WHY ANOTHER BBCODE PARSER</h2>
<p>I wrote this module because HTML::BBCode is not extendable (or I didn't see how) and BBCode::Parser seemed good at the first glance but has some issues, for example it says that the following bbode</p>

<pre>    [code] foo [b] [/code]
</pre>
<p>is invalid, while I think you should be able to write unbalanced code in code tags. Also BBCode::Parser dies if you have invalid code or not-permitted tags, but in a forum you'd rather show a partly parsed text then an error message.</p>
<p>What I also wanted is an easy syntax to define own tags, ideally - for simple tags - as plain text, so you can put it in a configuration file. This allows forum admins to add tags easily. Some forums might want a tag for linking to perlmonks.org, other forums need other tags.</p>
<p>Another goal was to always output a result and don't die. I might add an option which lets the parser die with unbalanced code.</p> <h2>WHY BBCODE?</h2>
<p>Some forums and blogs prefer a kind of pseudo HTML for user comments. The arguments against bbcode is usually: &quot;Why should people learn an additional markup language if they can just use HTML?&quot; The problem is that many people don't know HTML.</p>
<p>BBCode is often a bit shorter, for example if you have a code tag with an attribute that tells the parser what language the content is in.</p>

<pre>    [code=perl]...[/code]
    &lt;code language=&quot;perl&quot;&gt;...&lt;/code&gt;
</pre>
<p>Also, forum HTML is usually not real HTML. It is usually a subset and sometimes with additional tags. So in the backend you need to parse it anyway to turn it into real HTML.</p>
<p>BBCode is widely known and used. Unfortunately though, there is no specification; some forums only allow attributes in double quotes, some forums implement only one attribute that can be separated by spaces, which makes it difficult to parse if you want to support more than one attribute.</p>
<p>I tried to support the most common syntax (attributes without quotes, in single or double quotes) and tags. If you need additional tags it's relatively easy to implement them. For example in my forum I implemented a [more] tag that hides long text or code in thread view. Without Javascript you will see the expanded content when clicking on the single article, or with Javascript the content will be added inline via Ajax.</p> <h2>TODO</h2>
<dl> 
<dt>BBCode to Textile|Markdown</dt> 
<dd>There is a Parse::BBCode::Markdown module which is only roughly tested.</dd> 
<dt>API</dt> 
<dd>The main syntax is likely to stay, only the API for callbacks might change. At the moment it is not possible to add callbacks to the parsing process, only for the rendering phase.</dd>
</dl> <h2>REQUIREMENTS</h2>
<p>perl &gt;= 5.8.0, Class::Accessor::Fast, URI::Escape</p> <h2>SEE ALSO</h2>
<p>BBCode::Parser - a parser which supplies the parsed tree if necessary. Too strict though for using in forums where people write unbalanced bbcode</p>
<p>HTML::BBCode - simple processor, no parse tree, good enough for processing usual bbcode with the most common tags</p>
<p>HTML::BBReverse - really simple proccessor, just replaces start and end tags independently by their HTML aequivalents, so not very useful in many cases</p>
<p>See &quot;examples/compare.html&quot; for a feature comparison of the modules and feel free to report mistakes.</p>
<p>See &quot;examples/bench.pl&quot; for a benchmark of the modules.</p> <h2>BUGS</h2>
<p>Please report bugs at http://rt.cpan.org/NoAuth/Bugs.html?Dist=Parse-BBCode or https://github.com/perlpunk/Parse-BBCode/issues</p> <h2>AUTHOR</h2>
<p>Tina Mueller</p> <h2>CREDITS</h2>
<p>Thanks to Moritz Lenz for his suggestions about the implementation and the test cases.</p>
<p>Viacheslav Tikhanovskii</p>
<p>Sascha Kiefer</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2014 by Tina Mueller</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.6.1 or, at your option, any later version of Perl 5 you may have available.</p>

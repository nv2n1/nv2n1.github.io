---
title: "Parse::BBCode::Tag(3)"
name: "parse-bbcode-tag"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-bbcode-tag/"
description: "Parse::BBCode::Tag – Tag Class for Parse::BBCode"
---

<p>Parse::BBCode::Tag – Tag Class for Parse::BBCode</p> <h2>DESCRIPTION</h2>
<p>If you parse a bbcode with Parse::BBCode &quot;Parse::BBCode::parse&quot; returns a parse tree of Tag objects.</p> <h2>METHODS</h2>
<dl> 
<dt>add_content</dt> 
<dd> <pre>    $tag-&gt;add_content('string');
    </pre> <p>Adds 'string' to the end of the tag content.</p>  <pre>    $tag-&gt;add_content($another_tag);
    </pre> <p>Adds $another_tag to the end of the tag content.</p> </dd> 
<dt>raw_text</dt> 
<dd> <pre>    my $bbcode = $tag-&gt;raw_text;
    </pre> <p>Returns the raw text of the parse tree, so all tags are converted back to bbcode.</p> </dd> 
<dt>raw_content</dt> 
<dd> <pre>    my $bbcode = $tag-&gt;raw_content;
    </pre> <p>Returns the raw content of the tag without the opening and closing tags. So if you have tag that was parsed from</p>  <pre>    [i]italic and [bold]test[/b][/i]
    </pre> <p>it will return</p>  <pre>    italic and [bold]test[/b]
    </pre> </dd> 
<dt>walk</dt> 
<dd>Utility to do a breadth first search ('bfs') over the parsed tree.  <pre>    $tag-&gt;walk('bfs', sub {
            # tag is in $_
            ...
            return 0;
        });
    </pre> <p>When the sub returns 1 it stops walking the tree. Useful for finding a certain tag.</p> </dd>
</dl> <h2>ACCESSORS</h2>
<p>The accessors of a tag are currently</p>

<pre>    name attr attr_raw content finished start end close class
</pre>
<p>You can call each accessor with &quot;get_*&quot; and &quot;set_*&quot;</p>
<dl> 
<dt>name</dt> 
<dd>The tag name. for &quot;[i]...[/i]&quot; it is &quot;i&quot;, the lowercase tag name.</dd> 
<dt>attr</dt> 
<dd>TODO</dd> 
<dt>attr_raw</dt> 
<dd>The raw text of the attribute</dd> 
<dt>content</dt> 
<dd>An arrayref of the content of the tag, each element either a string or a tag itself.</dd> 
<dt>finished</dt> 
<dd>Used during parsing, true if the end of the tag was found.</dd> 
<dt>start</dt> 
<dd>The original start string, e.g. '&quot;[size=7]&quot;'</dd> 
<dt>end</dt> 
<dd>The original end string, e.g. '&quot;[/size]&quot;'</dd> 
<dt>close</dt> 
<dd>True if the tag needs a closing tag. A tag which doesn't need a closing tag is &quot;[*]&quot; for example, inside of &quot;[list]&quot; tags.</dd> 
<dt>class</dt> 
<dd>'block', 'inline' or 'url'</dd> 
<dt>single</dt> 
<dd>If this tag does not have a closing tag and also no content, like [hr], for example, set this to true. Default is 0.</dd> 
<dt>num</dt> 
<dd>Absolute number of tag with this name in the tree. Useful if you want to number code tags and offer download links.</dd> 
<dt>level</dt> 
<dd>Level of tag <p>For the tag [u] in the following bbcode</p>  <pre>    [b]bold [i]italic [u]underlined[/u][/i][/b]
    </pre> <p>it returns 3.</p> </dd>
</dl>

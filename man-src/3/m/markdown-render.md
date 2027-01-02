---
title: "Markdown::Render(3)"
name: "markdown-render"
section: "3"
letter: "m"
url: "/docs/linux/man/3-markdown-render/"
description: "Markdown::Render – Render markdown as HTML"
---

<p>Markdown::Render – Render markdown as HTML</p> <h2>SYNOPSIS</h2>
<pre><code> use Markdown::Render;
 my $md = Markdown::Render-&gt;new( infile =&gt; 'README.md');
 $md-&gt;render_markdown-&gt;print_html;</code></pre><p>...or from the command line to create HTML</p><pre><code> md-utils -r README.md &gt; README.html</code></pre><p>...or from the command line to replace render custom tags</p><pre><code> md-utils README.md.in &gt; README.md</code></pre><h2>DESCRIPTION</h2>
<p>Renders markdown as HTML using either GitHub's API or Text::Markdown::Discount. Optionally adds additional metadata to markdown document using custom tags.</p>
<p>See README.md &lt;https://github.com/rlauer6/markdown-utils/blob/master/README.md&gt; for more details.</p>
<p><i>Note: This module originally used Text::Markdown as an</i> <i>alternative to using the GitHub API however, there are too many bugs</i> <i>and idiosyncracies in that module. This module will now use</i> <i>Text::Markdown::Discount which is not only faster, but seems to be</i> <i>more compliant with GFM.</i></p>
<p><i>Note: Text::Markdown::Discount relies on the text-markdown library</i> <i>which did not actually support all of the markdown features (including</i> <i>code fencing). You can find an updated version of</i> <i>Text::Markdown::Discount here:</i> <i>&lt;https://github.com/rlauer6/text-markdown-discount&gt;</i></p> <h2>METHODS AND SUBROUTINES</h2> <h3>new</h3>
<pre> new( options )
</pre>
<p>Any of the options passed to the &quot;new&quot; method can also be set or retrieved use the &quot;set_NAME&quot; or &quot;get_NAME&quot; methods.</p>
<dl> 
<dt>css</dt> 
<dd>URL of a CSS file to add to head section of printed HTML.</dd> 
<dt>engine</dt> 
<dd>One of &quot;github&quot; or &quot;text_markdown&quot;. <p>default: text_markdown</p> </dd> 
<dt>git_user</dt> 
<dd>Name of the git user that is used in the &quot;GIT_USER&quot; tag.</dd> 
<dt>git_email</dt> 
<dd>Email address of the git user that is used in the &quot;GIT_EMAIL&quot; tag.</dd> 
<dt>infile</dt> 
<dd>Path to a file in markdow format.</dd> 
<dt>markdown</dt> 
<dd>Text of the markdown to be rendered.</dd> 
<dt>mode</dt> 
<dd>If using the GitHub API, mode can be either &quot;gfm&quot; or &quot;markdown&quot;. <p>default: markdown</p> </dd> 
<dt>no_title</dt> 
<dd>Boolean that indicates that no title should be added to the table of contents. <p>default: false</p> </dd> 
<dt>title</dt> 
<dd>Title to be used for the table of contents.</dd>
</dl> <h3>finalize_markdown</h3>
<p>Updates the markdown by interpolating the custom keywords. Invoking this method will create a table of contents and replace keywords with their values.</p>
<p>Invoke this method prior to invoking &quot;render_markdown&quot;.</p>
<p>Returns the Markdown::Render object.</p> <h3>render_markdown</h3>
<p>Passes the markdown to GitHub's markdown rendering engine. After invoking this method you can retrieve the processed html by invoking &quot;get_html&quot; or create a fully rendered HTML page using the &quot;print_html&quot; method.</p>
<p>Returns the Markdown::Render object.</p> <h3>print_html</h3>
<pre> print_html(options)
</pre>
<p>Outputs the fully rendered HTML page.</p>
<dl> 
<dt>css</dt> 
<dd>URL of a CSS style sheet to include in the head section. If no CSS file option is passed a default CSS file will b used. If a CSS element is passed but it is undefined or empty, then no CSS will be specified in the final document.</dd> 
<dt>title</dt> 
<dd>Title to be added in the head section of the document. If no title option is passed the name of the file will be use as the title. If an title option is passed but is undefined or empty, no title element will be added to the document.</dd>
</dl> <h2>AUTHOR</h2>
<p>Rob Lauer - rlauer6@comcast.net</p> <h2>LICENSE</h2>
<p>This software is licensed under the same terms as Perl.</p> <h2>SEE OTHER</h2>
<p>GitHub Markdown API &lt;https://docs.github.com/en/rest/markdown&gt; Text::Markdown::Discount</p>

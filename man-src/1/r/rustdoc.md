---

title: "rustdoc(1)"
name: "rustdoc"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rustdoc/"
description: "rustdoc – generate documentation from Rust source code"
---

<p>rustdoc – generate documentation from Rust source code</p> <h2>SYNOPSIS</h2>
<pre><code>rustdoc [OPTIONS] INPUT</code></pre><h2>DESCRIPTION</h2>
<p>This tool generates API reference documentation by extracting comments from source code written in the Rust language, available at &lt;<b>https://www.rust-lang.org</b>&gt;. It accepts several input formats and provides several output formats for the generated documentation.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-r</b>, <b>--input-format</b> <i>FORMAT</i></dt> 
<dd>rust</dd> 
<dt><b>-w</b>, <b>--output-format</b> <i>FORMAT</i></dt> 
<dd>html</dd> 
<dt><b>-o</b>, <b>--output</b> <i>OUTPUT</i>,</dt> 
<dd>where to place the output (default: <i>doc/</i> for html)</dd> 
<dt><b>--passes</b> <i>LIST</i></dt> 
<dd>space‐separated list of passes to run (default: '')</dd> 
<dt><b>--no-defaults</b></dt> 
<dd>don't run the default passes</dd> 
<dt><b>--plugins</b> <i>LIST</i></dt> 
<dd>space-separated list of plugins to run (default: '')</dd> 
<dt><b>--plugin-path</b> <i>DIR</i></dt> 
<dd>directory to load plugins from (default: <i>/tmp/rustdoc_ng/plugins</i>)</dd> 
<dt><b>--target</b> <i>TRIPLE</i></dt> 
<dd>target triple to document</dd> 
<dt><b>--crate-name</b> <i>NAME</i></dt> 
<dd>specify the name of this crate</dd> 
<dt><b>-L</b>, <b>--library-path</b> <i>DIR</i></dt> 
<dd>directory to add to crate search path</dd> 
<dt><b>--cfg</b> <i>SPEC</i></dt> 
<dd>pass a <i>--cfg</i> to rustc</dd> 
<dt><b>--extern</b> <i>VAL</i></dt> 
<dd>pass an <i>--extern</i> to rustc</dd> 
<dt><b>--test</b></dt> 
<dd>run code examples as tests</dd> 
<dt><b>--test-args</b> <i>ARGS</i></dt> 
<dd>pass arguments to the test runner</dd> 
<dt><b>--html-in-header</b> <i>FILE</i></dt> 
<dd>file to add to &lt;head&gt;</dd> 
<dt><b>--html-before-content</b> <i>FILES</i></dt> 
<dd>files to include inline between &lt;body&gt; and the content of a rendered Markdown file or generated documentation</dd> 
<dt><b>--markdown-before-content</b> <i>FILES</i></dt> 
<dd>files to include inline between &lt;body&gt; and the content of a rendered Markdown file or generated documentation</dd> 
<dt><b>--html-after-content</b> <i>FILES</i></dt> 
<dd>files to include inline between the content and &lt;/body&gt; of a rendered Markdown file or generated documentation</dd> 
<dt><b>--markdown-after-content</b> <i>FILES</i></dt> 
<dd>files to include inline between the content and &lt;/body&gt; of a rendered Markdown file or generated documentation</dd> 
<dt><b>--markdown-css</b> <i>FILES</i></dt> 
<dd>CSS files to include via &lt;link&gt; in a rendered Markdown file Markdown file or generated documentation</dd> 
<dt><b>--markdown-playground-url</b> <i>URL</i></dt> 
<dd>URL to send code snippets to</dd> 
<dt><b>--markdown-no-toc</b></dt> 
<dd>don't include table of contents</dd> 
<dt><b>-h</b>, <b>--extend-css</b></dt> 
<dd>to redefine some css rules with a given file to generate doc with your own theme</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print rustdoc's version  </dd>
</dl> <h2>OUTPUT FORMATS</h2>
<p>The rustdoc tool can generate output in an HTML format.</p>
<p>If using an HTML format, then the specified output destination will be the root directory of an HTML structure for all the documentation. Pages will be placed into this directory, and source files will also possibly be rendered into it as well.</p>
 <h2>EXAMPLES</h2>
<p>To generate documentation for the source in the current directory: <br/> $ rustdoc hello.rs</p>
<p>List all available passes that rustdoc has, along with default passes: <br/> $ rustdoc --passes list</p>
<p>The generated HTML can be viewed with any standard web browser.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-rustc/">rustc</a></b>(1)</p>
 <h2>BUGS</h2>
<p>See &lt;<b>https://github.com/rust-lang/rust/issues</b>&gt; for issues.</p>
 <h2>AUTHOR</h2>
<p>See the version control history or &lt;<b>https://thanks.rust-lang.org</b>&gt;</p>
 <h2>COPYRIGHT</h2>
<p>This work is dual‐licensed under Apache 2.0 and MIT terms. See <i>COPYRIGHT</i> file in the rust source distribution.</p>

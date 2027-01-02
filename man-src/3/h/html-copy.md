---
title: "HTML::Copy(3)"
name: "html-copy"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-copy/"
description: "HTML::Copy – copy a HTML file without breaking links."
---

<p>HTML::Copy – copy a HTML file without breaking links.</p> <h2>VERSION</h2>
<p>Version 1.31</p> <h2>SYMPOSIS</h2>
<pre>  use HTML::Copy;
  HTML::Copy-&gt;htmlcopy($source_path, $destination_path);
  # or
  $p = HTML::Copy-&gt;new($source_path);
  $p-&gt;copy_to($destination_path);
  # or
  open my $in, &quot;&lt;&quot;, $source_path;
  $p = HTML::Copy-&gt;new($in)
  $p-&gt;source_path($source_path);    # can be omitted, 
                                    # when $source_path is in cwd.
  $p-&gt;destination_path($destination_path) # can be omitted, 
                                          # when $source_path is in cwd.
  open my $out, &quot;&gt;&quot;, $source_path;
  $p-&gt;copy_to($out);
</pre> <h2>DESCRIPTION</h2>
<p>This module is to copy a HTML file without beaking links in the file. This module is a sub class of HTML::Parser.</p> <h2>REQUIRED MODULES</h2>
<dl> 
<dt>HTML::Parser</dt> 

</dl> <h2>CLASS METHODS</h2> <h3>htmlcopy</h3>
<pre>    HTML::Copy-&gt;htmlcopy($source_path, $destination_path);
</pre>
<p>Parse contents of $source_path, change links and write into $destination_path.</p> <h3>parse_file</h3>
<pre>    $html_text = HTML::Copy-&gt;parse_file($source_path, 
                                        $destination_path);
</pre>
<p>Parse contents of $source_path and change links to copy into $destination_path. But don't make $destination_path. Just return modified HTML. The encoding of strings is converted into utf8.</p> <h2>CONSTRUCTOR METHODS</h2> <h3>new</h3>
<pre>    $p = HTML::Copy-&gt;new($source);
</pre>
<p>Make an instance of this module with specifying a source of HTML.</p>
<p>The argument $source can be a file path or a file handle. When a file handle is passed, you may need to indicate a file path of the passed file handle by the method &quot;source_path&quot;. If calling &quot;source_path&quot; is omitted, it is assumed that the location of the file handle is the current working directory.</p> <h2>INSTANCE METHODS</h2> <h3>copy_to</h3>
<pre>    $p-&gt;copy_to($destination)
</pre>
<p>Parse contents of $source given in new method, change links and write into $destination.</p>
<p>The argument $destination can be a file path or a file handle. When $destination is a file handle, you may need to indicate the location of the file handle by a method &quot;destination_path&quot;. &quot;destination_path&quot; must be called before calling &quot;copy_to&quot;. When calling &quot;destination_path&quot; is omitted, it is assumed that the locaiton of the file handle is the current working directory.</p> <h3>parse_to</h3>
<pre>    $p-&gt;parse_to($destination_path)
</pre>
<p>Parse contents of $source_path given in new method, change links and return HTML contents to wirte $destination_path. Unlike copy_to, $destination_path will not created and just return modified HTML. The encoding of strings is converted into utf8.</p> <h2>ACCESSOR METHODS</h2> <h3>source_path</h3>
<pre>    $p-&gt;source_path
    $p-&gt;source_path($path)
</pre>
<p>Get and set a source location. Usually source location is specified with the &quot;new&quot; method. When a file handle is passed to &quot;new&quot; and the location of the file handle is not the current working directory, you need to use this method.</p> <h3>destination_path</h3>
<pre>    $p-&gt;destination_path
    $p-&gt;destination_path($path)
</pre>
<p>Get and set a destination location. Usually destination location is specified with the &quot;copy_to&quot;. When a file handle is passed to &quot;copy_to&quot; and the location of the file handle is not the current working directory, you need to use this method before &quot;copy_to&quot;.</p> <h3>enchoding</h3>
<pre>    $p-&gt;encoding;
</pre>
<p>Get an encoding of a source HTML.</p> <h3>io_layer</h3>
<pre>    $p-&gt;io_layer;
    $p-&gt;io_layer(':utf8');
</pre>
<p>Get and set PerlIO layer to read the source path and to write the destination path. Usually it was automatically determined by $source_path's charset tag. If charset is not specified, Encode::Guess module will be used.</p> <h3>encode_suspects</h3>
<pre>    @suspects = $p-&gt;encode_sustects;
    $p-&gt;encode_suspects(qw/shiftjis euc-jp/);
</pre>
<p>Add suspects of text encoding to guess the text encoding of the source HTML. If the source HTML have charset tag, it is not required to add suspects.</p> <h3>source_html</h3>
<pre>    $p-&gt;source_html;
</pre>
<p>Obtain source HTML's contents</p> <h2>NOTE</h2>
<p>Cleanuped pathes should be given to HTML::Copy and it's instances. For example, a verbose path like '/aa/bb/../cc' may cause converting links wrongly. This is a limitaion of the URI module's rel method. To cleanup pathes, Cwd::realpath is useful.</p> <h2>AUTHOR</h2>
<p>Tetsuro KURITA &lt;tkurita@mac.com&gt;</p>

---

title: "pod2markdown(1)"
name: "pod2markdown"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pod2markdown/"
description: "pod2markdown – Convert POD text to Markdown"
---

<p>pod2markdown – Convert POD text to Markdown</p> <h2>VERSION</h2>
<p>version 3.400</p> <h2>SYNOPSIS</h2>
<pre><code>    # parse STDIN, print to STDOUT
    $ pod2markdown &lt; POD_File &gt; Markdown_File
    # parse file, print to STDOUT
    $ pod2markdown input.pod
    # parse file, print to file
    $ pod2markdown input.pod output.mkdn
    # parse STDIN, print to file
    $ pod2markdown - output.mkdn</code></pre><h2>DESCRIPTION</h2>
<p>This program uses Pod::Markdown to convert POD into Markdown sources.</p>
<p>UTF-8 is the default output encoding if no encoding options are specified (see &quot;OPTIONS&quot;).</p>
<p>It accepts two optional arguments:</p>
<ul> <li>input pod file (defaults to &quot;STDIN&quot;)</li> <li>output markdown file (defaults to &quot;STDOUT&quot;)</li>
</ul> <h2>OPTIONS</h2>
<dl> 
<dt>--html-encode-chars</dt> 
<dd>A list of characters to encode as HTML entities. Pass a regexp character class, or 1 to mean control chars, high-bit chars, and &quot;&lt;&amp;&gt;&quot;'&quot;. <p>See &quot;html_encode_chars&quot; in Pod::Markdown for more information.</p> </dd> 
<dt>--match-encoding (-m)</dt> 
<dd>Use the same &quot;=encoding&quot; as the input pod for the output file.</dd> 
<dt>--local-module-url-prefix</dt> 
<dd>Alters the perldoc urls that are created from &quot;L&lt;&gt;&quot; codes when the module is a &quot;local&quot; module (&quot;Local::*&quot; or &quot;Foo_Corp::*&quot; (see perlmodlib)). <p>The default is to use &quot;perldoc_url_prefix&quot;.</p> <p>See &quot;local_module_url_prefix&quot; in Pod::Markdown for more information.</p> </dd> 
<dt>--man-url-prefix</dt> 
<dd>Alters the man page urls that are created from &quot;L&lt;&gt;&quot; codes. <p>The default is &quot;http://man.he.net/man&quot;.</p> <p>See &quot;man_url_prefix&quot; in Pod::Markdown for more information.</p> </dd> 
<dt>--perldoc-url-prefix</dt> 
<dd>Alters the perldoc urls that are created from &quot;L&lt;&gt;&quot; codes. Can be:</dd>
</dl> <ul> <li>&quot;metacpan&quot; (shortcut for &quot;https://metacpan.org/pod/&quot;)</li> <li>&quot;sco&quot; (shortcut for &quot;http://search.cpan.org/perldoc?&quot;)</li> <li>any url</li>
</ul> <p>The default is &quot;metacpan&quot;.</p>
<p>See &quot;perldoc_url_prefix&quot; in Pod::Markdown for more information.</p> <dl> 
<dt>--output-encoding (-e)</dt> 
<dd>Specify the encoding for the output file.</dd> 
<dt>--utf8 (-u)</dt> 
<dd>Alias for &quot;-e UTF-8&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<p>This program is strongly based on &quot;pod2mdwn&quot; from Module::Build::IkiWiki.</p> <h2>AUTHORS</h2>
<ul> <li>Marcel Gruenauer &lt;marcel@cpan.org&gt;</li> <li>Victor Moral &lt;victor@taquiones.net&gt;</li> <li>Ryan C. Thompson &lt;rct at thompsonclan d0t org&gt;</li> <li>Aristotle Pagaltzis &lt;pagaltzis@gmx.de&gt;</li> <li>Randy Stauner &lt;rwstauner@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Randy Stauner.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

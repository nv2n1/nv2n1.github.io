---
title: "Tenjin(3)"
name: "tenjin"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tenjin/"
description: "Tenjin – Fast templating engine with support for embedded Perl."
---

<p>Tenjin – Fast templating engine with support for embedded Perl.</p> <h2>SYNOPSIS</h2>
<pre><code>        use Tenjin;
        $Tenjin::USE_STRICT = 1;        # use strict in the embedded Perl inside
                                        # your templates. Recommended, but not used
                                        # by default.
        $Tenjin::ENCODING = "UTF-8";    # set the encoding of your template files
                                        # to UTF-8. This is the default encoding used
                                        # so there's no need to do this if your
                                        # templates really are UTF-8.
        my $engine = Tenjin-&gt;new(\%options);
        my $context = { title =&gt; 'Tenjin Example', items =&gt; [qw/AAA BBB CCC/] };
        my $filename = 'file.html';
        my $output = $engine-&gt;render($filename, $context);
        print $output;</code></pre><h2>DESCRIPTION</h2>
<p>Tenjin is a very fast and full-featured templating engine, implemented in several programming languages, among them Perl.</p>
<p>The Perl version of Tenjin supports embedded Perl code, nestable layout template, inclusion of other templates inside a template, capturing parts of or the entire template output, file and memory caching, template arguments and preprocessing.</p>
<p>The original version of Tenjin is developed by Makoto Kuwata. This CPAN version is developed by Ido Perlmuter and differs from the original in a few key aspects:</p>
<ul> <li>Code is entirely revised, packages are separated into modules, with a smaller number of packages than the original version. In particular, the Tenjin::Engine module no longer exists, and is now instead just the Tenjin module (i.e. this one).</li> <li>Support for rendering templates from non-file sources (such as a database) is added.</li> <li>Ability to set the encoding of your templates is added (Tenjin will decode template files according to this encoding; by default, Tenjin will decode</li> <li>HTML is encoded and decoded using the HTML::Entities module, instead of internally.</li> <li>The &quot;pltenjin&quot; script is not provided, at least for now.</li>
</ul>
<p>To make it clear, the CPAN version of Tenjin might find itself diverting a bit in the future from the original Tenjin's roadmap. Although my aim is to be as compatible as possible (and this version is always updated with features and changes from the original), I cannot guarantee it (but I'll do my best). Please note that version 0.05 (and above) of this module is NOT backwards compatible with previous versions.</p> <h3>A NOTE ABOUT ENCODING</h3>
<p>When Tenjin opens template files, it will automatically decode their contents according to the selected encoding (UTF-8 by default), so make sure your template files are properly encoded. Tenjin also writes cache files of compiled template structure. These will be automatically encoded according to the selected encoding.</p>
<p>When it comes to UTF-8, it might interest you to know how Tenjin behaves:</p>
<dl> 
<dt>1. &quot;UTF-8&quot; is the default encoding used. If for some reason, either before running &quot;Tenjin-&gt;new()&quot; or during, you provide an alternate spelling (such as &quot;utf8&quot; or &quot;UTF8&quot;), Tenjin will convert it to UTF-8.</dt> 
 
<dt>2. When reading files, Tenjin uses &quot;&lt;:encoding(UTF-8)&quot;, while when writing files, Tenjin uses &quot;&gt;:utf8&quot;, as recommended by this article &lt;https://secure.wikimedia.org/wikibooks/en/w/index.php?title=Perl_Programming/Unicode_UTF-8&amp;oldid=2020796&gt;.</dt> 

</dl> <h2>METHODS</h2> <h3>new( \%options )</h3>
<p>This creates a new instant of Tenjin. &quot;\%options&quot; is a hash-ref containing Tenjin's configuration options:</p>
<ul> <li><b>path</b> - Array-ref of filesystem paths where templates will be searched</li> <li><b>prefix</b> - A string that will be automatically prepended to template names when searching for them in the path. Empty by default.</li> <li><b>postfix</b> - The default extension to be automtically appended to template names when searching for them in the path. Don't forget to include the dot, such as '.html'. Empty by default.</li> <li><b>cache</b> - If set to 1 (the default), compiled templates will be cached on the filesystem (this means the template's code will be cached, not the completed rendered output).</li> <li><b>preprocess</b> - Enable template preprocessing (turned off by default). Only use if you're actually using any preprocessed Perl code in your templates.</li> <li><b>layout</b> - Name of a layout template that can be optionally used. If set, templates will be automatically inserted into the layout template, in the location where you use &quot;[== $_content ==]&quot;.</li> <li><b>strict</b> - Another way to make Tenjin use strict on embedded Perl code (turned off by default).</li> <li><b>encoding</b> - Another way to set the encoding of your template files (set to &quot;UTF-8&quot; by default).</li>
</ul> <h3>render( $tmpl_name, [\%_context, $use_layout] )</h3>
<p>Renders a template whose name is identified by $tmpl_name. Remember that a prefix and a postfix might be added if they where set when creating the Tenjin instance.</p>
<p>$_context is a hash-ref containing the variables that will be available for usage inside the templates. So, for example, if your &quot;\%_context&quot; is &quot;{ message =&gt; 'Hi there' }&quot;, then you can use $message inside your templates.</p>
<p>$use_layout is a flag denoting whether or not to render this template into a layout template (when doing so, the template will be rendered, then the rendered output will be added to the context hash-ref as '_content', and finally the layout template will be rendered with the revised context and returned.</p>
<p>If $use_layout is 1 (which is the default in case it is undefined), then Tenjin will use the layout template that was set when creating the Tenjin instance (via the 'layout' configuration option). If you want to use a different layout template (or if you haven't defined a layout template when creating the Tenjin instance), then you must add the layout template's name to the context as '_layout'. You can also just pass the layout template's name as $use_layout, but &quot;$_context-&gt;{_layout}&quot; has precedence.</p>
<p>If $use_layout is 0, then a layout template will not be used, even if &quot;$_context-&gt;{_layout}&quot; is defined.</p>
<p>Note that you can nest layout templates as much as you like, but the only way to do so is by setting the layout template for each template in the nesting chain with &quot;$_context-&gt;{_layout}&quot;.</p>
<p>Please note that by default file templates are cached on disk (with a '.cache') extension. Tenjin automatically deprecates these cache files every 10 seconds. If you find this value is too low, you can override the $Tenjin::TIMESTAMP_INTERVAL variable with your preferred value.</p> <h3>register_template( $template_name, $template )</h3>
<p>Receives the name of a template and its Tenjin::Template object and stores it in memory for usage by the engine. This is useful if you need to use templates that are not stored on the file system, for example from a database.</p>
<p>Note, however, that you need to pass a template object who's already been converted and compiled into Perl code, so if you have a template with a certain name and certain text, these are the steps you will need to perform:</p>

<pre>        # create a Tenjin instance
        my $tenjin = Tenjin-&gt;new(\%options);
        # create an empty template object
        my $template = Tenjin::Template-&gt;new();
        # compile template content into Perl code
        $template-&gt;convert($tmpl_content);
        $template-&gt;compile();
        # register the template with the Tenjin instance
        $tenjin-&gt;register_template($tmpl_name, $template);
</pre> <h2>INTERNAL METHODS</h2> <h3>get_template( $template_name, $_context )</h3>
<p>Receives the name of a template and the context object and tries to find that template in the engine's memory. If it's not there, it will try to find it in the file system (the cache file might be loaded, if present). Returns the template's Tenjin::Template object.</p> <h3>to_filename( $template_name )</h3>
<p>Receives a template name and returns the proper file name to be searched in the file system, which will only be different than $template_name if it begins with ':', in which case the prefix and postfix configuration options will be appended and prepended to the template name (minus the ':'), respectively.</p> <h3>find_template_file( $filename )</h3>
<p>Receives a template filename and searches for it in the path defined in the configuration options (or, if a path was not set, in the current working directory). Returns the absolute path to the file.</p> <h3>read_template_file( $template, $filename, $_context )</h3>
<p>Receives a template object and its absolute file path and reads that file. If preprocessing is on, preprocessing will take place using the provided context object.</p> <h3>cachename( $filename )</h3>
<p>Receives a template filename and returns its standard cache filename (which will simply be $filename with '.cache' appended to it.</p> <h3>store_cachefile( $cachename, $template )</h3>
<p>Receives the name of a template cache file and the corresponding template object, and creates the cache file on disk.</p> <h3>load_cachefile( $cachename, $template )</h3>
<p>Receives the name of a template cache file and the corresponding template object, reads the cache file and stores it in the template object (as 'script').</p> <h3>create_template( $filename, $_context )</h3>
<p>Receives an absolute path to a template file and the context object, reads the file, processes it (which may involve loading the template's cache file or creating the template's cache file), compiles it and returns the template object.</p> <h2>SEE ALSO</h2>
<p>The original Tenjin website is located at &lt;http://www.kuwata-lab.com/tenjin/&gt;. In there check out &lt;http://www.kuwata-lab.com/tenjin/pltenjin-users-guide.html&gt; for detailed usage guide, &lt;http://www.kuwata-lab.com/tenjin/pltenjin-examples.html&gt; for examples, and &lt;http://www.kuwata-lab.com/tenjin/pltenjin-faq.html&gt; for frequently asked questions.</p>
<p>Note that the Perl version of Tenjin is referred to as plTenjin on the Tenjin website, and that, as opposed to this module, the website suggests using a .plhtml extension for the templates instead of .html (this is entirely your choice).</p>
<p>Tenjin::Template, Catalyst::View::Tenjin, Dancer::Template::Tenjin.</p> <h2>CHANGES</h2>
<p>Version 0.05 of this module broke backwards compatibility with previous versions. In particular, the Tenjin::Engine module does not exist any more and is instead integrated into this one. Templates are also rendered entirely different (as per changes in the original tenjin) which provides much faster rendering.</p>
<p>Upon upgrading to versions 0.05 and above, you MUST perform the following changes for your applications (or, if you're using Catalyst, you must also upgrade Catalyst::View::Tenjin):</p>
<ul> <li>&quot;use Tenjin&quot; as your normally would, but to get an instance of Tenjin you must call &quot;Tenjin-&gt;new()&quot; instead of the old method of calling &quot;Tenjin::Engine-&gt;new()&quot;.</li> <li>Remove all your templates cache files (they are the '.cache' files in your template directories), they are not compatible with the new templates structure and WILL cause your application to fail if present.</li>
</ul>
<p>Version 0.06 (this version) restored the layout template feature which was accidentally missing in version 0.05, and the ability to call the utility methods of Tenjin::Util natively inside templates. You will want to remove your templates' .cache files when upgrading to 0.6 too.</p> <h2>AUTHOR</h2>
<p>Ido Perlmuter &lt;ido at ido50.net&gt;</p>
<p>Forked from plTenjin 0.0.2 by Makoto Kuwata (&lt;http://www.kuwata-lab.com/tenjin/&gt;).</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>I would like to thank the following people for their contributions:</p>
<ul> <li>Makoto Kuwata <p>The original developer of Tenjin.</p> </li> <li>John Beppu &lt;beppu at cpan.org&gt; <p>For introducing me to Tenjin and helping me understand the way it's designed.</p> </li> <li>Pedro Melo &lt;melo at cpan.org&gt; <p>For helping me understand the logic behind some of the original Tenjin aspects and helping me fix bugs and create tests.</p> </li>
</ul> <h2>BUGS</h2>
<pre>    Please report any bugs or feature requests on the L&lt;GitHub project page|https://github.com/ido50/Tenjin/issues&gt;.
</pre> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Tenjin
</pre>
<p>You can also read the documentation online on metacpan &lt;https://metacpan.org/pod/Tenjin&gt;.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Tenjin is licensed under the MIT license.</p>

<pre>        Copyright (c) 2007-2016 the aforementioned authors.
        Permission is hereby granted, free of charge, to any person obtaining
        a copy of this software and associated documentation files (the
        &quot;Software&quot;), to deal in the Software without restriction, including
        without limitation the rights to use, copy, modify, merge, publish,
        distribute, sublicense, and/or sell copies of the Software, and to
        permit persons to whom the Software is furnished to do so, subject to
        the following conditions:
        The above copyright notice and this permission notice shall be
        included in all copies or substantial portions of the Software.
        THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND,
        EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
        MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND
        NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE
        LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION
        OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION
        WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
</pre>
<p>See http://dev.perl.org/licenses/ for more information.</p>

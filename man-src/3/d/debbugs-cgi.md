---
title: "Debbugs::CGI(3)"
name: "debbugs-cgi"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debbugs-cgi/"
description: "Debbugs::CGI – General routines for the cgi scripts"
---

<p>Debbugs::CGI -- General routines for the cgi scripts</p> <h2>SYNOPSIS</h2>
<pre><code>use Debbugs::CGI qw(:url :html);</code></pre><h2>DESCRIPTION</h2>
<p>This module is a replacement for parts of common.pl; subroutines in common.pl will be gradually phased out and replaced with equivalent (or better) functionality here.</p> <h2>BUGS</h2>
<p>None known.</p> <h3>set_url_params</h3>
<pre>     set_url_params($uri);
</pre>
<p>Sets the url params which will be used to generate urls.</p> <h3>munge_url</h3>
<pre>     my $url = munge_url($url,%params_to_munge);
</pre>
<p>Munges a url, replacing parameters with %params_to_munge as appropriate.</p> <h3>version_url</h3>
<pre>     version_url(package =&gt; $package,found =&gt; $found,fixed =&gt; $fixed)
</pre>
<p>Creates a link to the version cgi script</p>
<dl> 
<dt>package -- source package whose graph to display</dt> 
 
<dt>found -- arrayref of found versions</dt> 
 
<dt>fixed -- arrayref of fixed versions</dt> 
 
<dt>width -- optional width of graph</dt> 
 
<dt>height -- optional height of graph</dt> 
 
<dt>info -- display html info surrounding graph; defaults to 1 if width and height are not passed.</dt> 
 
<dt>collapse -- whether to collapse the graph; defaults to 1 if width and height are passed.</dt> 

</dl> <h3>html_escape</h3>
<pre>     html_escape($string)
</pre>
<p>Escapes html entities by calling HTML::Entities::encode_entities;</p> <h3>cgi_parameters</h3>
<pre>     cgi_parameters
</pre>
<p>Returns all of the cgi_parameters from a CGI script using CGI::Simple</p> <h2>HTML</h2> <h3>htmlize_packagelinks</h3>
<pre>     htmlize_packagelinks
</pre>
<p>Given a scalar containing a list of packages separated by something that &quot;splitpackages&quot; in Debbugs::CGI can separate, returns a formatted set of links to packages in html.</p> <h3>package_links</h3>
<pre>     join(', ', package_links(packages =&gt; \@packages))
</pre>
<p>Given a list of packages, return a list of html which links to the package</p>
<dl> 
<dt>package -- arrayref or scalar of package(s)</dt> 
 
<dt>submitter -- arrayref or scalar of submitter(s)</dt> 
 
<dt>src -- arrayref or scalar of source(s)</dt> 
 
<dt>maintainer -- arrayref or scalar of maintainer(s)</dt> 
 
<dt>links_only -- return only links, not htmlized links, defaults to returning htmlized links.</dt> 
 
<dt>class -- class of the a href, defaults to ''</dt> 

</dl> <h3>bug_links</h3>
<pre>     join(', ', bug_links(bug =&gt; \@packages))
</pre>
<p>Given a list of bugs, return a list of html which links to the bugs</p>
<dl> 
<dt>bug -- arrayref or scalar of bug(s)</dt> 
 
<dt>links_only -- return only links, not htmlized links, defaults to returning htmlized links.</dt> 
 
<dt>class -- class of the a href, defaults to ''</dt> 

</dl> <h3>maybelink</h3>
<pre>     maybelink($in);
     maybelink('http://foobarbaz,http://bleh',qr/[, ]+/);
     maybelink('http://foobarbaz,http://bleh',qr/[, ]+/,', ');
</pre>
<p>In the first form, links the link if it looks like a link. In the second form, first splits based on the regex, then reassembles the link, linking things that look like links. In the third form, rejoins the split links with commas and spaces.</p> <h3>htmlize_addresslinks</h3>
<pre>     htmlize_addresslinks($prefixfunc,$urlfunc,$addresses,$class);
</pre>
<p>Generate a comma-separated list of HTML links to each address given in $addresses, which should be a comma-separated list of RFC822 addresses. $urlfunc should be a reference to a function like mainturl or submitterurl which returns the URL for each individual address.</p> <h3>bug_linklist</h3>
<pre>     bug_linklist($separator,$class,@bugs)
</pre>
<p>Creates a set of links to @bugs separated by $separator with link class $class.</p>
<p>XXX Use Params::Validate; we want to be able to support query arguments here too; we should be able to combine bug_links and this function into one.</p> <h2>Forms</h2> <h3>form_options_and_normal_param</h3>
<pre>     my ($form_option,$param) = form_options_and_normal_param(\%param)
           if $param{form_options};
     my $form_option = form_options_and_normal_param(\%param)
           if $param{form_options};
</pre>
<p>Translates from special form_options to a set of parameters which can be used to run the current page.</p>
<p>The idea behind this is to allow complex forms to relatively easily cause options that the existing cgi scripts understand to be set.</p>
<p>Currently there are two commands which are understood: combine, and concatenate.</p>
<p><i>combine</i></p>
<p>Combine works by entering key,value pairs into the parameters using the key field option input field, and the value field option input field.</p>
<p>For example, you would have</p>

<pre> &lt;input type=&quot;hidden&quot; name=&quot;_fo_combine_key_fo_searchkey_value_fo_searchvalue&quot; value=&quot;1&quot;&gt;
</pre>
<p>which would combine the _fo_searchkey and _fo_searchvalue input fields, so</p>

<pre> &lt;input type=&quot;text&quot; name=&quot;_fo_searchkey&quot; value=&quot;foo&quot;&gt;
 &lt;input type=&quot;text&quot; name=&quot;_fo_searchvalue&quot; value=&quot;bar&quot;&gt;
</pre>
<p>would yield foo=&gt;'bar' in %param.</p>
<p><i>concatenate</i></p>
<p>Concatenate concatenates values into a single entry in a parameter</p>
<p>For example, you would have</p>

<pre> &lt;input type=&quot;hidden&quot; name=&quot;_fo_concatentate_into_foo_with_:_fo_blah_fo_bleargh&quot; value=&quot;1&quot;&gt;
</pre>
<p>which would combine the _fo_searchkey and _fo_searchvalue input fields, so</p>

<pre> &lt;input type=&quot;text&quot; name=&quot;_fo_blah&quot; value=&quot;bar&quot;&gt;
 &lt;input type=&quot;text&quot; name=&quot;_fo_bleargh&quot; value=&quot;baz&quot;&gt;
</pre>
<p>would yield foo=&gt;'bar:baz' in %param.</p> <h3>option_form</h3>
<pre>     print option_form(template=&gt;'pkgreport_options',
                       param   =&gt; \%param,
                       form_options =&gt; $form_options,
                      )
</pre> <h2>misc</h2> <h3>maint_decode</h3>
<pre>     maint_decode
</pre>
<p>Decodes the funky maintainer encoding.</p>
<p>Don't ask me what in the world it does.</p> <h2>cache</h2> <h3>calculate_etags</h3>
<pre>    calculate_etags(files =&gt; [qw(list of files)],additional_data =&gt; [qw(any additional data)]);
</pre> <h3>etag_does_not_match</h3>
<pre>     etag_does_not_match(cgi=&gt;$q,files=&gt;[qw(list of files)],
         additional_data=&gt;[qw(any additional data)])
</pre>
<p>Checks to see if the CGI request contains an etag which matches the calculated etag.</p>
<p>If there wasn't an etag given, or the etag given doesn't match, return the etag.</p>
<p>If the etag does match, return 0.</p>

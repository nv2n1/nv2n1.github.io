---
title: "HTTP::Proxy::BodyFilter::save(3)"
name: "http-proxy-bodyfilter-save"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-proxy-bodyfilter-save/"
description: "HTTP::Proxy::BodyFilter::save – A filter that saves transferred data to a file"
---

<p>HTTP::Proxy::BodyFilter::save – A filter that saves transferred data to a file</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTTP::Proxy;
    use HTTP::Proxy::BodyFilter::save;
    my $proxy = HTTP::Proxy-&gt;new;
    # save RFC files as we browse them
    $proxy-&gt;push_filter(
        path     =&gt; qr!/rfc\d+.txt!,
        mime     =&gt; 'text/plain',
        response =&gt; HTTP::Proxy::BodyFilter::save-&gt;new(
            template =&gt; '%f',
            prefix   =&gt; 'rfc',
            keep_old =&gt; 1,
        )
    );
    $proxy-&gt;start;</code></pre><h2>DESCRIPTION</h2>
<p>The HTTP::Proxy::BodyFilter::save filter can save HTTP messages (responses or request) bodies to files. The name of the file is determined by a template and the URI of the request.</p>
<p>Simply insert this filter in a filter stack, and it will save the data as it flows through the proxy. Depending on where the filter is located in the stack, the saved data can be more or less modified.</p>
<p>This filter <i>will</i> create directories if it needs to!</p>
<p><i>Note:</i> Remember that the default &quot;mime&quot; parameter for push_filter() is &quot;text/*&quot; and that you may need to change it for other MIME types.</p> <h3>Constructor</h3>
<p>The constructor accepts quite a few options. Most of them control the construction of the filename that will be used to save the response body. There are two options to compute this filename:</p>
<ul> <li>use a template</li> <li>use your own filename creation routine</li>
</ul>
<p>The template option uses the following options:</p>
<dl> 
<dt><b>template</b> =&gt; <i>string</i></dt> 
<dd>The file name is build from the &quot;template&quot; option. The following placeholders are available:  <pre>    %%   a percent sign
    %h   the host
    %p   the path (no leading separator)
    %d   the path (filename removed)
    %f   the filename (or 'index.html' if absent)
    %q   the query string
    %P   the path and the query string,
         separated by '?' (if the query string is not empty)
    </pre> <p>&quot;/&quot; in the URI path are replaced by the separator used by File::Spec.</p> <p>The result of the template is modified by the <b>no_host</b>, <b>no_dirs</b> and <b>cut_dirs</b>.</p> <p>The default template is the local equivalent of the &quot;%h/%P&quot; Unix path.</p> </dd> 
<dt><b>no_host</b> =&gt; <i>boolean</i></dt> 
<dd>The &quot;no_host&quot; option makes %h empty. Default is <i>false</i>.</dd> 
<dt><b>no_dirs</b> =&gt; <i>boolean</i></dt> 
<dd>The &quot;no_dirs&quot; option removes all directories from %p, %P and %d. Default is <i>false</i>.</dd> 
<dt><b>cut_dirs</b> =&gt; <i>number</i></dt> 
<dd>The &quot;cut_dirs&quot; options removes the first <i>n</i> directories from the content of %p, %P and %d. Default is 0.</dd> 
<dt><b>prefix</b> =&gt; <i>string</i></dt> 
<dd>The <b>prefix</b> option prepends the given prefix to the filename created from the template. Default is &quot;&quot;.</dd>
</dl>
<p>Using your own subroutine is also possible, with the following parameter:</p>
<dl> 
<dt><b>filename</b> =&gt; <i>coderef</i></dt> 
<dd>When the &quot;filename&quot; option is used, the &quot;template&quot; option and the other template-related options (&quot;no_host&quot;, &quot;no_dirs&quot;, &quot;cut_dirs&quot; and &quot;prefix&quot;) are ignored. <p>The &quot;filename&quot; option expects a reference to a subroutine. The subroutine will receive the HTTP::Message object and must return a string which is the path of the file to be created (an absolute path is recommended, but a relative path is accepted).</p> <p>Returning &quot;&quot; or &quot;undef&quot; will prevent the creation of the file. This lets a filter decide even more precisely what to save or not, even though this should be done in the match subroutine (see HTTP::Proxy's push_filter() method).</p> </dd>
</dl>
<p>Other options help the filter decide where and when to save:</p>
<dl> 
<dt><b>multiple</b> =&gt; <i>boolean</i></dt> 
<dd>With the <b>multiple</b> option, saving the same file in the same directory will result in the original copy of file being preserved and the second copy being named <i>file.1</i>. If that a file is saved yet again with the same name, the third copy will be named <i>file.2</i>, and so on. <p>Default is <i>true</i>.</p> <p>If <b>multiple</b> is set to <i>false</i> then a file will be overwritten by the next one with the same name.</p> </dd> 
<dt><b>timestamp</b> =&gt; <i>boolean</i></dt> 
<dd>With the &quot;timestamp&quot; option, the decision as to whether or not to save a newer copy of a file depends on the local and remote timestamp and size of the file. <p>The file is saved only if the date given in the &quot;Last-Modified&quot; is more recent than the local file's timestamp.</p> <p>Default is <i>false</i>.</p> <p><b>This option is not implemented.</b></p> </dd> 
<dt><b>keep_old</b> =&gt; <i>boolean</i></dt> 
<dd>The &quot;keep_old&quot; option will prevent the file to be saved if a file with the same name already exists. Default is <i>false</i>. <p>No matter if <b>multiple</b> is set or not, the file will <i>not</i> be saved if <b>keep_old</b> is set to true.</p> </dd> 
<dt><b>status</b> =&gt; \@codes</dt> 
<dd>The &quot;status&quot; option limits the status codes for which a response body will be saved. The default is &quot;[ 200 ]&quot;, which prevent saving error pages (for 404 codes).</dd>
</dl> <h3>Examples</h3>
<p>Given a request for the &lt;http://search.cpan.org/dist/HTTP-Proxy/&gt; URI, the filename is computed as follows, depending on the constructor options:</p>

<pre>    No options          -&gt; search.cpan.org/dist/HTTP-Proxy/index.html
    no_host  =&gt; 1       -&gt; dist/HTTP-Proxy/index.html
    no_dirs  =&gt; 1       -&gt; search.cpan.org/index.html
    no_host  =&gt; 1,
    no_dirs  =&gt; 1,
    prefix   =&gt; 'data'  -&gt; data/index.html
    cut_dirs =&gt; 1       -&gt; search.cpan.org/HTTP-Proxy/index.html
    cut_dirs =&gt; 2       -&gt; search.cpan.org/index.html
</pre> <h2>METHODS</h2>
<p>This filter implements several methods, which are all called automatically:</p>
<dl> 
<dt><b>init()</b></dt> 
<dd>Handle all the parameters passed to the constructor to define the filter behaviour.</dd> 
<dt><b>begin()</b></dt> 
<dd>Open the file to which the data will be saved.</dd> 
<dt><b>filter()</b></dt> 
<dd>Save all the data that goes through to the opened file.</dd> 
<dt><b>end()</b></dt> 
<dd>Close the file when the whole message body has been processed.</dd> 
<dt><b>will_modify()</b></dt> 
<dd>This method returns a <i>false</i> value, thus indicating to the system that it will not modify data passing through.</dd>
</dl> <h2>SEE ALSO</h2>
<p>HTTP::Proxy, HTTP::Proxy::BodyFilter.</p> <h2>AUTHOR</h2>
<p>Philippe &quot;BooK&quot; Bruhat, &lt;book@cpan.org&gt;.</p> <h2>ACKNOWLEDGMENTS</h2>
<p>Thanks to Mat Proud for asking how to store all pages which go through the proxy to disk, without any processing. The further discussion we had led to the writing of this class.</p>
<p><b><a href="/docs/linux/man/1-wget/">Wget</a></b>(1) provided the inspiration for many of the file naming options.</p>
<p>Thanks to Nicolas Chuche for telling me about &quot;O_EXCL&quot;.</p>
<p>Thanks to Rafaël Garcia-Suarez and David Rigaudiere for their help on irc while coding the nasty begin() method. &quot;;-)&quot;</p>
<p>Thanks to Howard Jones for the inspiration and initial patch for the &quot;filename&quot; option. Lucas Gonze provided a patch to make &quot;status&quot; actually work.</p>
<p>Thanks to Max Maischein for detecting a bug in the parameter validation for &quot;filename&quot; (&lt;http://rt.cpan.org/Ticket/Display.html?id=14548&gt;).</p>
<p>Thanks to Mark Tilford, who found out that the &quot;filename&quot; option was incorrectly used internally (&lt;http://rt.cpan.org/Ticket/Display.html?id=18644&gt;).</p>
<p>Thanks to Roland Stigge and Gunnar Wolf for reporting and forwarding Debian bug #433951 to CPAN RT (&lt;http://bugs.debian.org/cgi-bin/bugreport.cgi?bug=433951&gt;, &lt;http://rt.cpan.org/Ticket/Display.html?id=33018&gt;).</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004-2015, Philippe Bruhat.</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it or modify it under the same terms as Perl itself.</p>

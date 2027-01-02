---
title: "CGI::Test::Input(3)"
name: "cgi-test-input"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-test-input/"
description: "CGI::Test::Input – Abstract representation of POST input"
---

<p>CGI::Test::Input – Abstract representation of POST input</p> <h2>SYNOPSIS</h2>
<pre><code> # Deferred class, only heirs can be created
 # $input holds a CGI::Test::Input object
 $input-&gt;add_widget($w);                     # done internally for you
 $input-&gt;add_field("name", "value");         # manual input construction
 $input-&gt;add_file("name", "path");           # deferred reading
 $input-&gt;add_file_now("name", "/tmp/path");  # read file immediately
 syswrite INPUT, $input-&gt;data, $input-&gt;length;   # if you really have to
 # $test is a CGI::Test object
 $test-&gt;POST("http://server:70/cgi-bin/script", $input);</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;CGI::Test::Input&quot; class is deferred. It is an abstract representation of HTTP POST request input, as expected by the &quot;POST&quot; routine of &quot;CGI::Test&quot;.</p>
<p>Unless you wish to issue a &quot;POST&quot; request manually to provide carefully crafted input, you do not need to learn the interface of this hierarchy, nor even bother knowing about it.</p>
<p>Otherwise, you need to decide which MIME encoding you want, and create an object of the appropriate type. Note that file uploading requires the use of the &quot;multipart/form-data&quot; encoding:</p>

<pre>           MIME Encoding                    Type to Create
 ---------------------------------   ---------------------------
 application/x-www-form-urlencoded   CGI::Test::Input::URL
 multipart/form-data                 CGI::Test::Input::Multipart
</pre>
<p>Once the object is created, you will be able to add name/value tuples corresponding to the CGI parameters to submit.</p>
<p>For instance:</p>

<pre>    my $input = CGI::Test::Input::Multipart-&gt;new();
    $input-&gt;add_field(&quot;login&quot;, &quot;ram&quot;);
    $input-&gt;add_field(&quot;password&quot;, &quot;foobar&quot;);
    $input-&gt;add_file(&quot;organization&quot;, &quot;/etc/news/organization&quot;);
</pre>
<p>Then, to inspect what is normally sent to the HTTP server:</p>

<pre>    print &quot;Content-Type: &quot;, $input-&gt;mime_type, &quot;\015\012&quot;;
    print &quot;Content-Length: &quot;, $input-&gt;length, &quot;\015\012&quot;;
    print &quot;\015\012&quot;;
    print $input-&gt;data;
</pre>
<p>But usually you'll hand out the $input object to the &quot;POST&quot; routine of &quot;CGI::Test&quot;.</p> <h2>INTERFACE</h2> <h3>Creation Routine</h3>
<p>It is called &quot;new&quot; as usual. All subclasses have the same creation routine signature, which takes no parameter.</p> <h3>Adding Parameters</h3>
<p>CGI parameter are name/value tuples. In case of file uploads, they can have a content as well, the value being the file path on the client machine.</p>
<dl> 
<dt>&quot;add_field&quot; <i>name</i>, <i>value</i></dt> 
<dd>Adds the CGI parameter <i>name</i>, whose value is <i>value</i>.</dd> 
<dt>add_file <i>name</i>, <i>path</i></dt> 
<dd>Adds the file upload parameter <i>name</i>, located at <i>path</i>. <p>The file is not read immediately, so it must remain available until the <i>data</i> routine is called, at least. It is not an error if the file cannot be read at that time.</p> <p>When not using the &quot;multipart/form-data&quot; encoding, only the name/path tuple will be transmitted to the script.</p> </dd> 
<dt>add_file_now <i>name</i>, <i>path</i></dt> 
<dd>Same as &quot;add_file&quot;, but the file is immediately read and can therefore be disposed of afterwards. However, the file <b>must</b> exist.</dd> 
<dt>add_widget <i>widget</i></dt> 
<dd>Add any widget, i.e. a &quot;CGI::Test::Form::Widget&quot; object. This routine is called internally by &quot;CGI::Test&quot; to construct the input data when submiting a form via POST.</dd>
</dl> <h3>Generation</h3>
<dl> 
<dt>&quot;data&quot;</dt> 
<dd>Returns the data, under the proper encoding.</dd> 
<dt>&quot;mime_type&quot;</dt> 
<dd>Returns the proper MIME encoding type, suitable for inclusion within a Content-Type header.</dd> 
<dt>&quot;length&quot;</dt> 
<dd>Returns the data length.</dd>
</dl> <h2>AUTHORS</h2>
<p>The original author is Raphael Manfredi.</p>
<p>Steven Hilton was long time maintainer of this module.</p>
<p>Current maintainer is Alexander Tokarev <i>&lt;tokarev@cpan.org&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b>CGI::Test</b>(3), <b>CGI::Test::Input::URL</b>(3), <b>CGI::Test::Input::Multipart</b>(3).</p>

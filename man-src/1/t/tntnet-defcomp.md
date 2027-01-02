---
title: "tntnet-defcomp(1)"
name: "tntnet-defcomp"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tntnet-defcomp/"
description: "tntnet – default components for tntnet(8)"
---

<p>tntnet – default components for tntnet(8)</p>
 <h2>DESCRIPTION</h2>
<p>By default tntnet can just return a http error 404 - not found. To do something meaningful tntnet loads shared libraries with components. By defining suitable mappings in tntnet.xml(7) tntnet loads those components, which does the actual work.</p>

<p>Since in the web world there are some really basic tasks, which every web server should be able to do, tntnet brings some standard components. The shared library, which does that is called <b>tntnet</b> and hence every standard component has a component identifier of <i>componentname</i><b>@tntnet</b>. They are documented here.</p>
 <h3>static</h3>
<p>The most commonly used standard component is <b>static@tntnet</b>. It gives tntnet the ability to deliver files from the file system. For this it uses the <b>pathinfo</b> setting from the mapping in tntnet.xml(7) as a file name and delivers the files. The extension of the files is used to look up the content type. The same mime database is used as in the next component <b>mime@tntnet</b>.</p>

<p><i>Example</i></p>

 
<pre>&lt;mapping&gt;
  &lt;url&gt;(.*)&lt;/url&gt;
  &lt;target&gt;static@tntnet&lt;/target&gt;
  &lt;pathinfo&gt;/var/www/htdocs/$1&lt;/pathinfo&gt;
&lt;/mapping&gt;
</pre> 
<p>This setting configures tntnet as simple web server for static pages.</p>
 <h3>mime</h3>
<p>The component <b>mime@tntnet</b> sets just the content type header. The value is fetched from the argument &quot;contenttype&quot; if set. Otherwise the path info is used to detect the correct content type from the file extension using the configured mime db.</p>
 <h3>empty</h3>
<p>The component <b>empty@tntnet</b> generates just an empty result. By default a http return code OK (200) is set but can be changed with the argument <i>httpcode</i>. Other arguments are interpreted as additional http headers, so that e.g. the content type header can be set.</p>

<p><i>Example</i></p>

 
<pre>&lt;mapping&gt;
  &lt;url&gt;\.js$&lt;/url&gt;
  &lt;target&gt;empty@tntnet&lt;/target&gt;
  &lt;args&gt;
    &lt;ContentType&gt;application/javascript&lt;/ContentType&gt;
  &lt;/args&gt;
&lt;/mapping&gt;
</pre> 
<p>This tells tntnet to reply all requests with a url ending <i>.js</i> with an empty javascript file.</p>
 <h3>unzip</h3>
<p>The component <b>unzip@tntnet</b> reads static data from a zip file. The file name is read from the argument &quot;file&quot; and the actual file from the path info.</p>

<p>If the argument &quot;contenttype&quot; is set, the content type http header is set from that value. Otherwise the path info is used to look up the content type from the file extension using the configured mime db.</p>

<p><i>Example</i></p>

 
<pre>&lt;mapping&gt;
  &lt;url&gt;/thefile/(.*)&lt;/url&gt;
  &lt;target&gt;unzip@tntnet&lt;/target&gt;
  &lt;pathinfo&gt;$1&lt;/pathinfo&gt;
  &lt;args&gt;
    &lt;file&gt;/var/www/thefile.zip&lt;/file&gt;
  &lt;/args&gt;
&lt;/mapping&gt;
</pre> 
<p>Reads file from the specified zip file when the url starts with <b>/thefile/</b>. The actual file in the zip file is read from the rest of the url. The content type header is set according the the file extenxion and the file is sent to the client.</p>
 <h3>redirect</h3>
<p>The component <b>redirect@tntnet</b> just returns with a redirect to another page. The location for the redirect is specified in the <b>&lt;pathinfo&gt;</b> setting.</p>

<p>By default a temporary redirect code (301) is sent, but can be configured by adding a configuration argument &quot;type&quot;. The value of the type can be &quot;temporarily&quot;, &quot;permanently&quot; or a number, which is used.</p>

<p><i>Example</i></p>

 
<pre>&lt;mapping&gt;
  &lt;url&gt;^/$&lt;/url&gt;
  &lt;target&gt;redirect@tntnet&lt;/target&gt;
  &lt;redirect&gt;/login.html&lt;/redirect&gt;
&lt;/mapping&gt;
</pre> 
<p>This setting redirects the client to the index.html file when the root directory is requested.</p>

<p><i>Example for a permanent redirect</i></p>

 
<pre>&lt;mapping&gt;
  &lt;url&gt;^/$&lt;/url&gt;
  &lt;target&gt;redirect@tntnet&lt;/target&gt;
  &lt;redirect&gt;/index.html&lt;/redirect&gt;
  &lt;args&gt;
    &lt;type&gt;permanently&lt;/type&gt;
  &lt;/args&gt;
&lt;/mapping&gt;
</pre> 
<p>This setting redirects the client to the index.html file when the root directory is requested.</p>
 <h3>error</h3>
<p>The error component returns a specific error code to the client when called. The code is specified using the argument <b>&lt;code&gt;</b> and the message using the argument <b>&lt;message&gt;</b>. The message may be omitted in which case a default error code specific text is used.</p>

<p><i>Example</i></p>

 
<pre>&lt;mapping&gt;
  &lt;method&gt;^POST$&lt;/method&gt;
  &lt;target&gt;error@tntnet&lt;/target&gt;
  &lt;args&gt;
    &lt;code&gt;405&lt;/code&gt;
  &lt;/args&gt;
&lt;/mapping&gt;
</pre> 
<p>This setting prevents tntnet to accept POST message.</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Tommi Mäkitalo ⟨tommi@tntnet.org⟩.</p>
 <h2>SEE ALSO</h2>
<p>tntnet-project(1), ecpp(7), ecppc(1), tntnet.xml(7),</p>

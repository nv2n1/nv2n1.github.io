---
title: "OpaL::manipulate(3)"
name: "opal-manipulate"
section: "3"
letter: "o"
url: "/docs/linux/man/3-opal-manipulate/"
description: "OpaL::manipulate – Perl extension for manipulating files."
---

<p>OpaL::manipulate – Perl extension for manipulating files.</p> <h2>SYNOPSIS</h2>
<pre><code>  use OpaL::manipulate qw(functions);</code></pre><p>No functions or variables are exported automaticly so you have to specify them here.</p><h2>DESCRIPTION</h2>
<p>OpaL::manipulate is a module for manipulating files.</p>
<p>All functions are autoloaded so they will not be loaded into memory if you have not used them before.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt><b>perlmodifyadvanced</b></dt> 
<dd>It simply applies the script to the file to change its content. You also have to apply a message to tell what you are doing mostly for debugging and if any error occures. The error level tells how critical this action is to the script. <p>USAGE: <br/> &quot;perlmodifyadvanced&quot;(&quot;file&quot;, &quot;script&quot;, <br/> &quot;message&quot;, errorlevel);</p> <p>The errorlevel is optional.</p> </dd> 
<dt><b>perlmodify</b></dt> 
<dd>It simply fixes some stuff in the script string and then calls perlmodifyadvanced. <p>USAGE: <br/> &quot;perlmodify&quot;(&quot;file&quot;, &quot;script&quot;, <br/> &quot;message&quot;, errorlevel);</p> <p>The errorlevel is optional.</p> </dd> 
<dt><b>perlmodify_insertafter</b></dt> 
<dd>This function searches for something (regular expression). It if is found it inserts the text after it. But it will never insert the text twice. <p>You also have to apply a message to tell what you are doing mostly for debugging and if any error occures. The error level tells how critical this action is to the script.</p> <p>USAGE: <br/> &quot;perlmodify_insertafter&quot;(&quot;file&quot;, &quot;find&quot;, &quot;text&quot;, <br/> &quot;message&quot;, errorlevel);</p> <p>The errorlevel is optional.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Ola Lundqvist &lt;ola@inguza.com&gt;</p> <h2>REQUIRES</h2>
<p><b>OpaL::action</b>, <b>OpaL::read</b>.</p> <h2>SEE ALSO</h2>
<p>OpaL::action</p>
<p>OpaL::read</p>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p>

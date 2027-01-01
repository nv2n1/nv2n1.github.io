---
title: "XML::Handler::Sample(3)"
name: "xml-handler-sample"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-handler-sample/"
description: "XML::Handler::Sample – a trivial PerlSAX handler"
---

<p>XML::Handler::Sample – a trivial PerlSAX handler</p> <h2>SYNOPSIS</h2>
<pre><code> use XML::Parser::PerlSAX;
 use XML::Handler::Sample;
 $my_handler = XML::Handler::Sample-&gt;new;
 XML::Parser::PerlSAX-&gt;new-&gt;parse(Source =&gt; { SystemId =&gt; 'REC-xml-19980210.xml' },
                                  Handler =&gt; $my_handler);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;XML::Handler::Sample&quot; is a trivial PerlSAX handler that prints out the name of each event it receives. The source for &quot;XML::Handler::Sample&quot; lists all the currently known PerlSAX handler methods.</p>
<p>&quot;XML::Handler::Sample&quot; is intended for Perl module authors who wish to look at example PerlSAX handler modules. &quot;XML::Handler::Sample&quot; can be used as a template for writing your own PerlSAX handler modules. &quot;XML::Handler::Sample&quot; is in the Public Domain and can be used for any purpose without restriction.</p> <h2>AUTHOR</h2>
<p>Ken MacLeod, ken@bitsko.slc.ut.us</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>PerlSAX.pod</b>(3)</p>

---
title: "XML::SAX::Exception(3)"
name: "xml-sax-exception"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-sax-exception/"
description: "XML::SAX::Exception – Exception classes for XML::SAX"
---

<p>XML::SAX::Exception – Exception classes for XML::SAX</p> <h2>SYNOPSIS</h2>
<pre><code>  throw XML::SAX::Exception::NotSupported(
          Message =&gt; "The foo feature is not supported",
          );</code></pre><h2>DESCRIPTION</h2>
<p>This module is the base class for all SAX Exceptions, those defined in the spec as well as those that one may create for one's own SAX errors.</p>
<p>There are three subclasses included, corresponding to those of the SAX spec:</p>

<pre>  XML::SAX::Exception::NotSupported
  XML::SAX::Exception::NotRecognized
  XML::SAX::Exception::Parse
</pre>
<p>Use them wherever you want, and as much as possible when you encounter such errors. SAX is meant to use exceptions as much as possible to flag problems.</p> <h2>CREATING NEW EXCEPTION CLASSES</h2>
<p>All you need to do to create a new exception class is:</p>

<pre>  @XML::SAX::Exception::MyException::ISA = ('XML::SAX::Exception')
</pre>
<p>The given package doesn't need to exist, it'll behave correctly this way. If your exception refines an existing exception class, then you may also inherit from that instead of from the base class.</p> <h2>THROWING EXCEPTIONS</h2>
<p>This is as simple as exemplified in the SYNOPSIS. In fact, there's nothing more to know. All you have to do is:</p>

<pre>  throw XML::SAX::Exception::MyException( Message =&gt; 'Something went wrong' );
</pre>
<p>and voila, you've thrown an exception which can be caught in an eval block.</p>

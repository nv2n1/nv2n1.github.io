---
title: "Catmandu::Fix::Has(3)"
name: "catmandu-fix-has"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-has/"
description: "Catmandu::Fix::Has – helper class for creating Fix-es with (optional) parameters"
---

<p>Catmandu::Fix::Has – helper class for creating Fix-es with (optional) parameters</p> <h2>SYNOPSIS</h2>
<pre><code>    package Catmandu::Fix::foo;
    use Moo;
    use Catmandu::Fix::Has;
    has greeting =&gt; (fix_arg =&gt; 1);   # required parameter 1
    has message  =&gt; (fix_arg =&gt; 1);   # required parameter 2
    has eol      =&gt; (fix_opt =&gt; 1 , default =&gt; sub {'!'} ); # optional parameter 'eol' with default '!'
    sub fix {
        my ($self,$data) = @_;
        print STDERR $self-&gt;greeting . ", " . $self-&gt;message . $self-&gt;eol . "\n";
        $data;
    }
    1;</code></pre><h2>PARAMETERS</h2>
<dl> 
<dt>fix_arg</dt> 
<dd>Required argument when set to 1. The Fix containing the code fragment below needs two arguments.  <pre>    use Catmandu::Fix::Has;
    has message =&gt; (fix_arg =&gt; 1); # required parameter 1
    has number  =&gt; (fix_arg =&gt; 1); # required parameter 2
    </pre> <p>When the fix_arg is set to 'collect', then all arguments are read into an array. The Fix containing the code fragment below needs at least 1 or more arguments. All arguments will get collected into the &quot;messages&quot; array:</p>  <pre>    use Catmandu::Fix::Has;
    has messages =&gt; (fix_arg =&gt; 'collect'); # required parameter
    </pre> </dd> 
<dt>fix_opt</dt> 
<dd>Optional named argument when set to 1. The Fix containing the code fragment below can have two optional arguments &quot;message: ...&quot;, &quot;number: ...&quot;:  <pre>    use Catmandu::Fix::Has;
    has message =&gt; (fix_opt =&gt; 1); # optional parameter 1
    has number  =&gt; (fix_opt =&gt; 1); # optional parameter 2
    </pre> <p>When the fix_opt is set to 'collect', then all optional argument are read into an array. The Fix containing the code fragment below needs at least 1 or more arguments. All arguments will get collected into the &quot;options&quot; array:</p>  <pre>    use Catmandu::Fix::Has;
    has options =&gt; (fix_opt =&gt; 'collect'); # optional parameter
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Catmandu::Fix</p>

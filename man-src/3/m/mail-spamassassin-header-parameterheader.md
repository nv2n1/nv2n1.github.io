---
title: "Mail::SpamAssassin::Header::ParameterHeader(3)"
name: "mail-spamassassin-header-parameterheader"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-header-parameterheader/"
description: "Mail::SpamAssassin::Header::ParameterHeader – a header with an optional main value and subsequent name=value pairs"
---

<p>Mail::SpamAssassin::Header::ParameterHeader – a header with an optional main value and subsequent name=value pairs</p> <h2>SYNOPSIS</h2>
<pre><code>    my $header = Mail::SpamAssassin::Header::ParameterHeader-&gt;new('text/plain; charset="utf-8"');
    print $header-&gt;value; # text/plain
    print $header-&gt;parameter('charset'); # utf-8</code></pre><h2>DESCRIPTION</h2>
<p>This class is used internally by SpamAssassin to parse headers that contain a main value followed by name=value pairs.</p> <h2>METHODS</h2>
<dl> 
<dt>new($value,[$opts])</dt> 
<dd>Creates a new instance of the class. Accepts the raw header value as a string and an optional hash reference of options. <p>The following options are available:</p> </dd>
</dl> <dl> 
<dt>keep_comments (0|1) default: 0</dt> 
<dd>If set to a false value (default), all comments will be removed from the header value. Otherwise, comments will be preserved.</dd>
</dl> 
<dl> 
<dt><b>value()</b></dt> 
<dd>Returns the main value of the header.</dd> 
<dt><b>parameters()</b></dt> 
<dd>Returns a list of parameter names.</dd> 
<dt>parameter($name)</dt> 
<dd>Returns the value(s) of the parameter with the given name. If there are multiple parameters with the same name, and the method is called in scalar context, only the first value is returned. If called in list context, all values are returned.</dd>
</dl>

---
title: "Locale::XGettext::Util::Flag(3)"
name: "locale-xgettext-util-flag"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-xgettext-util-flag/"
description: "Locale::XGettext::Util::Flag – A Flag Specification Used By xgettext"
---

<p>Locale::XGettext::Util::Flag – A Flag Specification Used By xgettext</p> <h2>SYNOPSIS</h2>
<pre><code>    use Locale::XGettext::Util::Flag;
    $keyword = Locale::XGettext::Flag-&gt;new(function =&gt; '__x',
                                           arg =&gt; 1,
                                           flag =&gt; 'perl-brace-format',
                                           no =&gt; 0,
                                           pass =&gt; 0);</code></pre><h2>DESCRIPTION</h2>
<p>The module encapsulates a keflagyword specification for xgettext like string extractors. It is only interesting for authors of extractors based on Locale::XGettext.</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt><b>new ARGS</b></dt> 
<dd>Creates a new flag definition. <b>ARGS</b> must be a has (or a sequence of key-value pairs) with the following items:</dd>
</dl> <dl> 
<dt><b>function</b></dt> 
<dd>The name of the function resp. keyword. This is mandatory.</dd> 
<dt><b>arg</b></dt> 
<dd>An integer <b>N</b> greater than 0 for the argument number.</dd> 
<dt><b>flag</b></dt> 
<dd>The name of the flag to be applied, for example &quot;perl-brace-format&quot; or &quot;no-perl-brace-format&quot;. A possible prefix of &quot;no-&quot; or &quot;pass-&quot; is stripped off and interpreted accordingly but only if &quot;pass&quot; or &quot;no&quot; were not explicitly specified.</dd> 
<dt><b>no</b></dt> 
<dd>The entry should be marked with &quot;no-FLAG&quot; instead of &quot;FLAG&quot;.</dd> 
<dt><b>pass</b></dt> 
<dd>As if &quot;pass-FLAG&quot; had been specified on the command-line. This is ignored by Locale::XGettext.</dd>
</dl> 
<dl> 
<dt><b>newFromString COMMAND_LINE_ARG</b></dt> 
<dd><b>COMMAND_LINE_ARG</b> has the same semantcis as the argument to &quot;--flag&quot; of <b><a href="/docs/linux/man/1-xgettext/">xgettext</a></b>(1). Note that a prefix of &quot;pass-&quot; is ignored by Locale::XGettext!</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>function</b></dt> 
<dd>Get the function name for the keyword.</dd> 
<dt><b>arg</b></dt> 
<dd>Get the position of the argument.</dd> 
<dt><b>flag</b></dt> 
<dd>The flag (for example &quot;perl-brace-format&quot;, &quot;c-format&quot;, etc.)</dd> 
<dt><b>no</b></dt> 
<dd>True if entry should be marked as &quot;no-FLAG&quot;.</dd> 
<dt><b>pass</b></dt> 
<dd>True if flag was preceded by &quot;pass-&quot;. Ignored by Locale::XGettext.</dd> 
<dt><b>dump</b></dt> 
<dd>Dump the flag definition into a string suitable for an argument to the xgettext option '--flag'.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2016-2017 Guido Flohr &lt;guido.flohr@cantanea.com&gt;, all rights reserved.</p> <h2>SEE ALSO</h2>
<p>Locale::XGettext, <b><a href="/docs/linux/man/1-xgettext/">xgettext</a></b>(1), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p>

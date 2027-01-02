---
title: "Parse::ErrorString::Perl::ErrorItem(3)"
name: "parse-errorstring-perl-erroritem"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-errorstring-perl-erroritem/"
description: "Parse::ErrorString::Perl::ErrorItem – a Perl error item object"
---

<p>Parse::ErrorString::Perl::ErrorItem – a Perl error item object</p> <h2>DESCRIPTION</h2>
<p>Each object contains the following accessors (only &quot;message&quot;, &quot;file&quot;, and &quot;line&quot; are guaranteed to be present for every error):</p>
<dl> 
<dt>type</dt> 
<dd>Normally returns a single letter identifying the type of the error. The possbile options are &quot;W&quot;, &quot;D&quot;, &quot;S&quot;, &quot;F&quot;, &quot;P&quot;, &quot;X&quot;, and &quot;A&quot;. Sometimes an error can be of either of two types, in which case a string such as &quot;&quot;S|F&quot;&quot; is returned in scalar context and a list of the two letters is returned in list context. If &quot;type&quot; is empty, you can assume that the error was not emitted by perl itself, but by the user or by a third-party module.</dd> 
<dt>type_description</dt> 
<dd>A description of the error type. The possible options are:  <pre>    W =&gt; warning
    D =&gt; deprecation
    S =&gt; severe warning
    F =&gt; fatal error
    P =&gt; internal error
    X =&gt; very fatal error
    A =&gt; alien error message
    </pre> <p>If the error can be of either or two types, the two types are concactenated with &quot;&quot; or &quot;&quot;. Note that this description is always returned in English, regardless of the &quot;lang&quot; option.</p> </dd> 
<dt>message</dt> 
<dd>The error message.</dd> 
<dt>file</dt> 
<dd>The path to the file in which the error occurred, possibly truncated. If the error occurred in a script, the parser will attempt to return only the filename; if the error occurred in a module, the parser will attempt to return the path to the module relative to the directory in @INC in which it resides.</dd> 
<dt>file_abspath</dt> 
<dd>Absolute path to the file in which the error occurred.</dd> 
<dt>file_msgpath</dt> 
<dd>The file path as displayed in which the error message.</dd> 
<dt>line</dt> 
<dd>Line in which the error occurred.</dd> 
<dt>near</dt> 
<dd>Text near which the error occurred (note that this often contains newline characters).</dd> 
<dt>at</dt> 
<dd>Additional information about where the error occurred (e.g. &quot;&quot;at EOF&quot;&quot;).</dd> 
<dt>diagnostics</dt> 
<dd>Detailed explanation of the error (from perldiag). If the &quot;lang&quot; option is specified when constructing the parser, an attempt will be made to return the diagnostics message in the appropriate language. If an explanation is not found in the localized perldiag, the default perldiag will also be searched. Returned as raw pod, so you may need to use a pod parser to render into the format you need.</dd> 
<dt>stack</dt> 
<dd>Callstack for the error. Returns a list of Parse::ErrorString::Perl::StackItem objects.</dd>
</dl>
<p># Copyright 2008-2013 The Padre development team as listed in Padre.pm. # LICENSE # This program is free software; you can redistribute it and/or # modify it under the same terms as Perl 5 itself.</p>

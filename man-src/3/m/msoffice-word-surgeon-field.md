---
title: "MsOffice::Word::Surgeon::Field(3)"
name: "msoffice-word-surgeon-field"
section: "3"
letter: "m"
url: "/docs/linux/man/3-msoffice-word-surgeon-field/"
description: "MsOffice::Word::Surgeon::Field – internal representation for a MsWord field"
---

<p>MsOffice::Word::Surgeon::Field – internal representation for a MsWord field</p> <h2>DESCRIPTION</h2>
<p>This is used internally by MsOffice::Word::Surgeon for storing a MsWord field.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $field = MsOffice::Word::Surgeon::Field(
    xml_before  =&gt; $xml_string,
    code        =&gt; $code_instruction_string,
    result      =&gt; $xml_fragment,
    status      =&gt; 'begin',
  );
</pre>
<p>Constructor for a new field object. Arguments are :</p>
<dl> 
<dt>xml_before</dt> 
<dd>A string containing arbitrary XML preceding that field in the complete document. The string may be empty but must be present.</dd> 
<dt>code</dt> 
<dd>A code containing the instruction string for that field. If the instruction string contains embedded fields, these are represented through the &quot;show_embedded_field&quot; in MsOffice::Word::Surgeon syntax -- by default, just a pair of curly braces.</dd> 
<dt>result</dt> 
<dd>An XML fragment corresponding to the last update of that field in MsWord.</dd> 
<dt>status</dt> 
<dd>One of &quot;begin&quot;, &quot;separate&quot;, or &quot;end&quot;. <p>Status &quot;begin&quot; or &quot;separate&quot; are intermediate, used internally during the parsing process. Normally all fields are in &quot;end&quot; status.</p> </dd>
</dl> <h3>add_to_code</h3>
<p>While parsing fields, additional field instruction fragments are added through this method</p> <h3>add_to_result</h3>
<p>While parsing fields, additional XML fragments belonging to the field result are added through this method</p> <h3>type</h3>
<p>The first instruction in the &quot;code&quot; part, eg &quot;REF&quot;, &quot;QUOTE&quot;, &quot;ASK&quot;, &quot;DOCPROPERTY&quot;, etc. Note : in the Microsoft Word Object Model, the &lt;https://learn.microsoft.com/en-us/office/vba/api/word.field.type|Field.Type&gt; attribute is an integer value in an enumerated type. Here the attribute is just an uppercase string. Lists of valild field types can be found in the Word documentation.</p> <h2>AUTHOR</h2>
<p>Laurent Dami, &lt;dami AT cpan DOT org&lt;gt&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2024 by Laurent Dami.</p>
<p>This program is free software, you can redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p>

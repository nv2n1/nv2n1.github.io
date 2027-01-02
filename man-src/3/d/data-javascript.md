---
title: "Data::JavaScript(3)"
name: "data-javascript"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-javascript/"
description: "Data::JavaScript – Dump perl data structures into JavaScript code"
---

<p>Data::JavaScript – Dump perl data structures into JavaScript code</p> <h2>SYNOPSIS</h2>
<pre><code>  # Compatibility mode
  {
    use Data::JavaScript;                     # Use defaults
  
    my @code =  jsdump('my_array',  $array_ref); # Return array for formatting
    my $code =  jsdump('my_object', $hash_ref);  # Return convenient string
    my $html = hjsdump('my_stuff',  $reference); # Convenience wrapper
  };</code></pre><h2>DESCRIPTION</h2>
<p>This module is mainly intended for CGI programming, when a perl script generates a page with client side JavaScript code that needs access to structures created on the server.</p>
<p>It works by creating one line of JavaScript code per datum. Therefore, structures cannot be created anonymously and need to be assigned to variables. However, this format enables dumping large structures.</p>
<p>The module can output code for different versions of JavaScript. It currently supports 1.1, 1.3 and you specify the version on the &quot;use&quot; line like so:</p>

<pre>  use Data::JavaScript {JS=&gt;1.3};          # The new default
  use Data::JavaScript {JS=&gt;1.1};          # Old (pre module v1.10) format
</pre>
<p>JavaScript 1.3 contains support for UTF-8 and a native &quot;undefined&quot; datatype. Earlier versions support neither, and will default to an empty string '' for undefined values. You may define your own default--for either version--at compile time by supplying the default value on the &quot;use&quot; line:</p>

<pre>  use Data::JavaScript {JS=&gt;1.1, UNDEF=&gt;'null'};
</pre>
<p>Other useful values might be 0, &quot;null&quot;, or &quot;NaN&quot;.</p> <h2>EXPORT</h2>
<p>In addition, althought the module no longer uses Exporter, it heeds its import conventions; &quot;qw(:all&quot;), &quot;()&quot;, etc.</p>
<dl> 
<dt>jsdump('name', \$reference, [$undef]);</dt> 
<dd>The first argument is required, the name of JavaScript object to create. <p>The second argument is required, a hashref or arrayref. Structures can be nested, circular referrencing is supported (experimentally).</p> <p>The third argument is optional, a scalar whose value is to be used en lieu of undefined values when dumping a structure.</p> <p>When called in list context, the function returns a list of lines. In scalar context, it returns a string.</p> </dd> 
<dt>hjsdump('name', \$reference, [$undef]);</dt> 
<dd>hjsdump is identical to jsdump except that it wraps the content in script tags.</dd>
</dl> <h2>EXPORTABLE</h2>
<dl> 
<dt>__quotemeta($str)</dt> 
<dd>This function escapes non-printable and Unicode characters (where possible) to promote playing nice with others.</dd>
</dl> <h2>CAVEATS</h2>
<p>Previously, the module eval'd any data it received that looked like a number; read: real, hexadecimal, octal, or engineering notations. It now passes all non-decimal values through as strings. You will need to &quot;eval&quot; on the client or server side if you wish to use other notations as numbers. This is meant to protect people who store ZIP codes with leading 0's.</p>
<p>Unicode support requires perl 5.8 or later. Older perls will gleefully escape the non-printable portions of any UTF-8 they are fed, likely munging it in the process as far as JavaScript is concerned. If this turns out to be a problem and there is sufficient interest it may be possible to hack-in UTF-8 escaping for older perls.</p> <h2>LICENSE</h2>
<ul> <li>Thou shalt not claim ownership of unmodified materials.</li> <li>Thou shalt not claim whole ownership of modified materials.</li> <li>Thou shalt grant the indemnity of the provider of materials.</li> <li>Thou shalt use and dispense freely without other restrictions.</li>
</ul>
<p>Or if you truly insist, you may use and distribute this under ther terms of Perl itself (GPL and/or Artistic License).</p> <h2>SEE ALSO</h2>
<p>Data::JavaScript::LiteObject, Data::JavaScript::Anon, CGI::AJAX</p> <h2>AUTHOR</h2>
<p>Maintained by Jerrad Pierce &lt;jpierce@cpan.org&gt;</p>
<p>Created by Ariel Brosh &lt;schop cpan.org&gt;. Inspired by WDDX.pm JavaScript support.</p>

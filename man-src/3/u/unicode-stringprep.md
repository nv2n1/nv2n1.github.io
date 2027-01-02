---
title: "Unicode::Stringprep(3)"
name: "unicode-stringprep"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode-stringprep/"
description: "Unicode::Stringprep – Preparation of Internationalized Strings (RFC 3454)"
---

<p>Unicode::Stringprep – Preparation of Internationalized Strings (RFC 3454)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Unicode::Stringprep;
  use Unicode::Stringprep::Mapping;
  use Unicode::Stringprep::Prohibited;
  my $prepper = Unicode::Stringprep-&gt;new(
    3.2,
    [ { 32 =&gt; '&lt;SPACE&gt;'},  ],
    'KC',
    [ @Unicode::Stringprep::Prohibited::C12, @Unicode::Stringprep::Prohibited::C22,
      @Unicode::Stringprep::Prohibited::C3, @Unicode::Stringprep::Prohibited::C4,
      @Unicode::Stringprep::Prohibited::C5, @Unicode::Stringprep::Prohibited::C6,
      @Unicode::Stringprep::Prohibited::C7, @Unicode::Stringprep::Prohibited::C8,
      @Unicode::Stringprep::Prohibited::C9 ],
    1, 0 );
  $output = $prepper-&gt;($input)</code></pre><h2>DESCRIPTION</h2>
<p>This module implements the <i>stringprep</i> framework for preparing Unicode text strings in order to increase the likelihood that string input and string comparison work in ways that make sense for typical users throughout the world. The <i>stringprep</i> protocol is useful for protocol identifier values, company and personal names, internationalized domain names, and other text strings.</p>
<p>The <i>stringprep</i> framework does not specify how protocols should prepare text strings. Protocols must create profiles of stringprep in order to fully specify the processing options.</p> <h2>FUNCTIONS</h2>
<p>This module provides a single function, &quot;new&quot;, that creates a perl function implementing a <i>stringprep</i> profile.</p>
<p>This module exports nothing.</p>
<dl> 
<dt><b>new($unicode_version, </b><b>$mapping_tables</b><b>, </b><b>$unicode_normalization</b><b>, </b><b>$prohibited_tables</b><b>, </b><b>$bidi_check</b><b>, </b><b>$unassigned_check</b><b>)</b></dt> 
<dd>Creates a &quot;bless&quot;ed function reference that implements a stringprep profile. <p>This function takes the following parameters:</p> </dd>
</dl> <dl> 
<dt>$unicode_version</dt> 
<dd>The Unicode version specified by the stringprep profile. <p>Currently, this parameter must be 3.2 (numeric).</p> </dd> 
<dt>$mapping_tables</dt> 
<dd>The mapping tables used for stringprep. <p>The parameter may be a reference to a hash or an array, or &quot;undef&quot;. A hash must map Unicode codepoints (as integers, e. g. 0x0020 for U+0020) to replacement strings (as perl strings). An array may contain pairs of Unicode codepoints and replacement strings as well as references to nested hashes and arrays.</p> <p>Unicode::Stringprep::Mapping provides the tables from RFC 3454, Appendix B.</p> <p>For further information on the mapping step, see RFC 3454, section 3.</p> </dd> 
<dt>$unicode_normalization</dt> 
<dd>The Unicode normalization to be used. <p>Currently, &quot;undef&quot;/'' (no normalization) and 'KC' (compatibility composed) are specified for <i>stringprep</i>.</p> <p>For further information on the normalization step, see RFC 3454, section 4.</p> <p>Normalization form KC will also enable checks for some problem sequences for which the normalization can't be implemented in an interoperable way.</p> <p>For more information, see &quot;CAVEATS&quot; below.</p> </dd> 
<dt>$prohibited_tables</dt> 
<dd>The list of prohibited output characters for stringprep. <p>The parameter may be a reference to an array, or &quot;undef&quot;. The array contains <b>pairs</b> of codepoints, which define the <b>start</b> and <b>end</b> of a Unicode character range (as integers). The end character may be &quot;undef&quot;, specifying a single-character range. The array may also contain references to nested arrays.</p> <p>Unicode::Stringprep::Prohibited provides the tables from RFC 3454, Appendix C.</p> <p>For further information on the prohibition checking step, see RFC 3454, section 5.</p> </dd> 
<dt>$bidi_check</dt> 
<dd>Whether to employ checks for confusing bidirectional text. A boolean value. <p>For further information on the bidi checking step, see RFC 3454, section 6.</p> </dd> 
<dt>$unassigned_check</dt> 
<dd>Whether to check for and prohibit unassigned characters. A boolean value. <p>The check must be used when creating <i>stored</i> strings. It should not be used for <i>query</i> strings, increasing the chance that newly assigned characters work as expected.</p> <p>For further information on <i>stored</i> and <i>query</i> strings, see RFC 3454, section 7.</p> </dd>
</dl> <p>The function returned can be called with a single parameter, the string to be prepared, and returns the prepared string. It will die if the input string cannot be successfully prepared because it would contain invalid output (so use &quot;eval&quot; if necessary).</p>
<p>For performance reasons, it is strongly recommended to call the &quot;new&quot; function as few times as possible, i. e. exactly once per <i>stringprep</i> profile. It might also be better not to use this module directly but to use (or write) a module implementing a profile, such as Authen::SASL::SASLprep.</p> <h2>IMPLEMENTING PROFILES</h2>
<p>You can easily implement a <i>stringprep</i> profile without subclassing:</p>

<pre>  package ACME::ExamplePrep;
  use Unicode::Stringprep;
  use Unicode::Stringprep::Mapping;
  use Unicode::Stringprep::Prohibited;
  *exampleprep = Unicode::Stringprep-&gt;new(
    3.2,
    [ \@Unicode::Stringprep::Mapping::B1, ],
    '',
    [ \@Unicode::Stringprep::Prohibited::C12,
      \@Unicode::Stringprep::Prohibited::C22, ],
    1,
  );
</pre>
<p>This binds &quot;ACME::ExamplePrep::exampleprep&quot; to the function created by &quot;Unicode::Stringprep-&gt;new&quot;.</p>
<p>Usually, it is not necessary to subclass this module. Sublassing this module is not recommended.</p> <h2>DATA TABLES</h2>
<p>The following modules contain the data tables from RFC 3454. These modules are automatically loaded when loading &quot;Unicode::Stringprep&quot;.</p>
<ul> <li>Unicode::Stringprep::Unassigned  <pre>  @Unicode::Stringprep::Unassigned::A1  # Appendix A.1
    </pre> </li> <li>Unicode::Stringprep::Mapping  <pre>  @Unicode::Stringprep::Mapping::B1     # Appendix B.1
  @Unicode::Stringprep::Mapping::B2     # Appendix B.2
  @Unicode::Stringprep::Mapping::B2     # Appendix B.3
    </pre> </li> <li>Unicode::Stringprep::Prohibited  <pre>  @Unicode::Stringprep::Prohibited::C11 # Appendix C.1.1
  @Unicode::Stringprep::Prohibited::C12 # Appendix C.1.2
  @Unicode::Stringprep::Prohibited::C21 # Appendix C.2.1
  @Unicode::Stringprep::Prohibited::C22 # Appendix C.2.2
  @Unicode::Stringprep::Prohibited::C3  # Appendix C.3
  @Unicode::Stringprep::Prohibited::C4  # Appendix C.4
  @Unicode::Stringprep::Prohibited::C5  # Appendix C.5
  @Unicode::Stringprep::Prohibited::C6  # Appendix C.6
  @Unicode::Stringprep::Prohibited::C7  # Appendix C.7
  @Unicode::Stringprep::Prohibited::C8  # Appendix C.8
  @Unicode::Stringprep::Prohibited::C9  # Appendix C.9
    </pre> </li> <li>Unicode::Stringprep::BiDi  <pre>  @Unicode::Stringprep::BiDi::D1        # Appendix D.1
  @Unicode::Stringprep::BiDi::D2        # Appendix D.2
    </pre> </li>
</ul> <h2>CAVEATS</h2>
<p>In Unicode 3.2 to 4.0.1, the specification of UAX #15: Unicode Normalization Forms for forms NFC and NFKC is not logically self-consistent. This has been fixed in Corrigendum #5 (&lt;http://unicode.org/versions/corrigendum5.html&gt;).</p>
<p>Unfortunately, this yields two ways to implement NFC and NFKC in Unicode 3.2, on which the Stringprep standard is based: one based on a literal interpretation of the original specification and one based on the corrected specification. The output of these implementations differs for a small class of strings, all of which can't appear in meaningful text. See UAX #15, section 19 &lt;http://unicode.org/reports/tr15/#Stability_Prior_to_Unicode41&gt; for details.</p>
<p>This module will check for these strings and, if normalization is done, prohibit them in output as it is not possible to interoperate under these circumstandes.</p>
<p>Please note that due to this, the <i>normalization</i> step may cause the preparation to fail. That is, the preparation function may die even if there are no prohibited characters and no checks for bidi sequences and unassigned characters, which may be surprising.</p> <h2>AUTHOR</h2>
<p>Claus Faerber &lt;CFAERBER@cpan.org&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2007-2009 Claus Faerber.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Unicode::Normalize, RFC 3454 (&lt;http://www.ietf.org/rfc/rfc3454.txt&gt;)</p>

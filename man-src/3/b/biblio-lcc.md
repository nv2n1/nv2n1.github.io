---
title: "Biblio::LCC(3)"
name: "biblio-lcc"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biblio-lcc/"
description: "Biblio::LCC – parse and normalize LC-style call numbers"
---

<p>Biblio::LCC – parse and normalize LC-style call numbers</p> <h2>SYNOPSIS</h2>
<pre><code>    use Biblio::LCC;
    $normalized = Biblio::LCC-&gt;normalize('PS3573.A472242 A88 1998');
    ($begin, $limit) = Biblio::LCC-&gt;normalize_range('E184.5-E185');
    @parts = Biblio::LCC-&gt;parse($call_number);
    $call_number = Biblio::LCC-&gt;add($class, $offset);</code></pre><h2>DESCRIPTION</h2>
<p><b>Biblio::LCC</b> parses Library of Congress classification ranges and call numbers and normalizes them into a form suitable for a straight ASCII sort.</p> <h2>PUBLIC METHODS</h2>
<dl> 
<dt><b>normalize</b>(<i></i><i>$call_number</i><i></i>)</dt> 
<dd> <pre>    $normalized = Biblio::LCC-&gt;normalize('PS3573.A472242 A88 1998');
    </pre> <p>Convert an LC-style class (e.g., 'PS' or 'E184.5') or call number (e.g., 'PS3573.A472242 A88 1998') into a string that may be compared to other normalized call numbers (see <b>normalize_range</b> below).</p> </dd> 
<dt><b>normalize_range</b>(<i></i><i>$call_number_range</i><i></i>)</dt> 
<dd> <pre>    ($begin, $limit) = Biblio::LCC-&gt;normalize_range('E184.5-E185');
    </pre> <p>Parse a call number range, producing a pair of strings <i>B</i> and <i>L</i> such that a call number falls within the range if and only if its normalized form, in a straight lexicographic ASCII comparison, is greater than or equal to <i>B</i> and strictly less than <i>L</i>.</p> <p>The range may be specified in one of three ways:</p> </dd>
</dl> <dl> 
<dt><i>call number</i> <b>-</b> <i>call number</i></dt> 
<dd>A pair of call numbers; the range includes the beginning call number, the ending call number, and any call numbers that have the ending call number as a prefix. <p>For example, the (unnormalized) range &quot;AS131-AS142&quot; encompasses any class or call number from &quot;AS131&quot; up to <b>but not including</b> &quot;AS143&quot;</p> <p>In this form, the alphabetic string that begins the second call number may be omitted, so (for example) &quot;E184.5-185&quot; is equivalent to &quot;E184.5-E185&quot;.</p> <p>Space is optional around the hyphen.</p> </dd> 
<dt><i>call number</i></dt> 
<dd>A single class or call number, in unnormalized form. This is equivalent to a pair in which each call number is the same. For example, the unnormalized range &quot;QA141.5.A1&quot; encompasses call numbers from &quot;QA141.5.A1&quot; up to but not including &quot;QA141.5.A2&quot;.</dd> 
<dt><i>call number</i> &lt; <i>call number</i></dt> 
<dd>A pair of call numbers; the range includes the first call number and any call number up and not including the ending call number. <p>For example, the unnormalized range &quot;DT6.7&lt;DT7&quot; includes everything greater than &quot;DT6.7&quot; and less than &quot;DT7&quot;.</p> <p>In this form, the alphabetic string that begins the second call number may be omitted, as in the form of range that uses a hyphen to separate the parts.</p> <p>Space is optional around the less-than sign (&lt;).</p> </dd>
</dl> 
<dl> 
<dt><b>parse</b>(<i></i><i>$call_number</i><i></i>)</dt> 
<dd> <pre>    ($alpha, $int, $frac, $rmdr) = Biblio::LCC-&gt;parse($call_number);
    </pre> <p>Split an LC call number into alphabetic, integer, decimal fraction, and remainder (i.e., everything else).</p> </dd> 
<dt><b>add</b>(<i></i><i>$class</i><i></i>, <i></i><i>$offset</i><i></i>)</dt> 
<dd> <pre>    $call_number = Biblio::LCC-&gt;add($class, $offset);
    </pre> <p>Add an offset (e.g., '180.3') to a base LC class (e.g., 'GN1600') to produce another LC class (e.g., 'GN1780.3').</p> <p>The base class may have only alphabetic and integer parts; an exception will be thrown if it has a fractional part (e.g., as in 'GN1600.1') or a remainder (e.g., as in 'GN1600 R5').</p> </dd>
</dl> <h2>HOW IT WORKS</h2>
<p>Call numbers are first analyzed into four parts. For example, take the call number <b>GB1001.72.M32 E73 1988</b>.</p>
<dl> 
<dt><b>alpha</b></dt> 
<dd> <pre>    GB
    </pre> <p>The one to three alphabetic characters that begin the call number.</p> </dd> 
<dt><b>integer</b></dt> 
<dd> <pre>    1001
    </pre> <p>An integer from 1 to 9999 that follows.</p> </dd> 
<dt><b>fraction</b></dt> 
<dd> <pre>    72
    </pre> <p>Digits that follow a decimal point after the integer part.</p> </dd> 
<dt><b>remainder</b></dt> 
<dd> <pre>    M32 E73 1988
    </pre> <p>Everything that follows.</p> </dd>
</dl>
<p>The LC Classification allows for a wide range of possible call numbers that do not fall into the simple (alpha, integer, fraction, remainder) model that this module implements. For example, the following are all valid call numbers:</p>
<dl> 
<dt><b>E514.5 17th .S76 1986</b> =item <b>G3804.N4:3B7 K142t</b> =item <b>G3824.Y6C5 s50 .W5</b></dt> 

</dl>
<p>It may be that in some cases further analysis, and fully correct sorting, are not possible without hardcoded knowledge of the LC classification. In many cases, however, a more sophisticated parsing model, while more complex, would result in better normalization.</p> <h2>BUGS</h2>
<p>There are no known bugs. Please report bugs on this module's RT page: &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Biblio-LCC&gt;.</p> <h2>TO DO</h2>
<p>Implement a &quot;new&quot; method and rewrite other methods so they may be used as class <b>or</b> instance methods.</p>
<p>Special handling of &quot;special&quot; call numbers (e.g., in the Gs).</p>
<p>Allow caller to specify prefixes to strip (e.g., &quot;Folio&quot;).</p>
<p>Parse straight from the 050 or 090 field of a MARC record.</p>
<p>Better error reporting.</p> <h2>AUTHOR</h2>
<p>Paul Hoffman (nkuitse AT cpan DOT org)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2008 Paul M. Hoffman.</p>
<p>This is free software, and is made available under the same terms as Perl itself.</p>

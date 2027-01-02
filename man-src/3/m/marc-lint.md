---
title: "MARC::Lint(3)"
name: "marc-lint"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marc-lint/"
description: "MARC::Lint – Perl extension for checking validity of MARC records"
---

<p>MARC::Lint – Perl extension for checking validity of MARC records</p> <h2>SYNOPSIS</h2>
<pre><code>    use MARC::File::USMARC;
    use MARC::Lint;
    my $lint = new MARC::Lint;
    my $filename = shift;
    my $file = MARC::File::USMARC-&gt;in( $filename );
    while ( my $marc = $file-&gt;next() ) {
        $lint-&gt;check_record( $marc );
        # Print the title tag
        print $marc-&gt;title, "\n";
        # Print the errors that were found
        print join( "\n", $lint-&gt;warnings ), "\n";
    } # while</code></pre><p>Given the following MARC record:</p><pre><code>    LDR 00000nam  22002538a 4500
    040    _aMdSSJTT
           _cMdSSJTT
    040    _aMdSSJTT
           _beng
           _cMdSSJTT
    100 14 _aWall, Larry.
    110 1  _aO'Reilly &amp; Associates.
    245 90 _aProgramming Perl /
           _aBig Book of Perl /
           _cLarry Wall, Tom Christiansen &amp; Jon Orwant.
    250    _a3rd ed.
    250    _a3rd ed.
    260    _aCambridge, Mass. :
           _bO'Reilly,
           _r2000.
    590 4  _aPersonally signed by Larry.
    856 43 _uhttp://www.perl.com/</code></pre><p>the following errors are generated:</p><pre><code>    1XX: Only one 1XX tag is allowed, but I found 2 of them.
    100: Indicator 2 must be blank but it's "4"
    245: Indicator 1 must be 0 or 1 but it's "9"
    245: Subfield _a is not repeatable.
    040: Field is not repeatable.
    260: Subfield _r is not allowed.
    856: Indicator 2 must be blank, 0, 1, 2 or 8 but it's "3"</code></pre><h2>DESCRIPTION</h2>
<p>Module for checking validity of MARC records. 99% of the users will want to do something like is shown in the synopsis. The other intrepid 1% will overload the &quot;MARC::Lint&quot; module's methods and provide their own special field-level checking.</p>
<p>What this means is that if you have certain requirements, such as making sure that all 952 tags have a certain call number in them, you can write a function that checks for that, and still get all the benefits of the MARC::Lint framework.</p> <h2>EXPORT</h2>
<p>None. Everything is done through objects.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>No parms needed. The &quot;MARC::Lint&quot; object is little more than a list of warnings and a bunch of rules.</p> <h3><b>warnings()</b></h3>
<p>Returns a list of warnings found by &quot;check_record()&quot; and its brethren.</p> <h3><b>clear_warnings()</b></h3>
<p>Clear the list of warnings for this linter object. It's automatically called when you call &quot;check_record()&quot;.</p> <h3>warn( $str [, $str...] )</h3>
<p>Create a warning message, built from strings passed, like a &quot;print&quot; statement.</p>
<p>Typically, you'll leave this to &quot;check_record()&quot;, but industrious programmers may want to do their own checking as well.</p> <h3>check_record( $marc )</h3>
<p>Does all sorts of lint-like checks on the MARC record <i></i><i>$marc</i><i></i>, both on the record as a whole, and on the individual fields &amp; subfields.</p> <h3>check_<i>xxx</i>( $field )</h3>
<p>Various functions to check the different fields. If the function doesn't exist, then it doesn't get checked.</p> <h3><b>check_020()</b></h3>
<p>Looks at 020$a and reports errors if the check digit is wrong. Looks at 020$z and validates number if hyphens are present.</p>
<p>Uses Business::ISBN to do validation. Thirteen digit checking is currently done with the internal sub <b>_isbn13_check_digit()</b>, based on code from Business::ISBN.</p>
<p>TO DO (check_020):</p>

<pre> Fix 13-digit ISBN checking.
</pre> <h3>_isbn13_check_digit($ean)</h3>
<p>Internal sub to determine if 13-digit ISBN has a valid checksum. The code is taken from Business::ISBN::as_ean. It is expected to be temporary until Business::ISBN is updated to check 13-digit ISBNs itself.</p> <h3>check_041( $field )</h3>
<p>Warns if subfields are not evenly divisible by 3 unless second indicator is 7 (future implementation would ensure that each subfield is exactly 3 characters unless ind2 is 7--since subfields are now repeatable. This is not implemented here due to the large number of records needing to be corrected.). Validates against the MARC Code List for Languages (&lt;http://www.loc.gov/marc/&gt;) using the MARC::Lint::CodeData data pack to MARC::Lint (%LanguageCodes, %ObsoleteLanguageCodes).</p> <h3>check_043( $field )</h3>
<p>Warns if each subfield a is not exactly 7 characters. Validates each code against the MARC code list for Geographic Areas (&lt;http://www.loc.gov/marc/&gt;) using the MARC::Lint::CodeData data pack to MARC::Lint (%GeogAreaCodes, %ObsoleteGeogAreaCodes).</p> <h3>check_245( $field )</h3>
<pre> -Makes sure $a exists (and is first subfield).
 -Warns if last character of field is not a period
 --Follows LCRI 1.0C, Nov. 2003 rather than MARC21 rule
 -Verifies that $c is preceded by / (space-/)
 -Verifies that initials in $c are not spaced
 -Verifies that $b is preceded by :;= (space-colon, space-semicolon, space-equals)
 -Verifies that $h is not preceded by space unless it is dash-space
 -Verifies that data of $h is enclosed in square brackets
 -Verifies that $n is preceded by . (period)
  --As part of that, looks for no-space period, or dash-space-period (for replaced elipses)
 -Verifies that $p is preceded by , (no-space-comma) when following $n and . (period) when following other subfields.
 -Performs rudimentary article check of 245 2nd indicator vs. 1st word of 245$a (for manual verification).
 Article checking is done by internal _check_article method, which should work for 130, 240, 245, 440, 630, 730, and 830.
</pre> <h3>_check_article</h3>
<p>Check of articles is based on code from Ian Hamilton. This version is more limited in that it focuses on English, Spanish, French, Italian and German articles. Certain possible articles have been removed if they are valid English non-articles. This version also disregards 008_language/041 codes and just uses the list of articles to provide warnings/suggestions.</p>
<p>source for articles = &lt;http://www.loc.gov/marc/bibliographic/bdapp-e.html&gt;</p>
<p>Should work with fields 130, 240, 245, 440, 630, 730, and 830. Reports error if another field is passed in.</p> <h2>SEE ALSO</h2>
<p>Check the docs for MARC::Record. All software links are there.</p> <h2>TODO</h2>
<ul> <li>Subfield 6 <p>For subfield 6, it should always be the 1st subfield according to MARC 21 specifications. Perhaps a generic check should be added that warns if subfield 6 is not the 1st subfield.</p> </li> <li>Subfield 8. <p>This subfield could be the 1st or 2nd subfield, so the code that checks for the 1st few subfields (check_245, check_250) should take that into account.</p> </li> <li>Subfield 9 <p>This subfield is not officially allowed in MARC, since it is locally defined. Some way needs to be made to allow messages/warnings about this subfield to be turned off (or otherwise deal with records using/allowing locally defined subfield 9).</p> </li> <li>008 length and presence check <p>Currently, 008 validation is not implemented in MARC::Lint, but is left to MARC::Errorchecks. It might be useful if MARC::Lint's basic validation checks included a verification that the 008 exists and is exactly 40 characters long. Additional 008-related checking and byte validation would remain in MARC::Errorchecks.</p> </li> <li>ISBN and ISSN checking <p>020 and 022 fields are validated with the &quot;Business::ISBN&quot; and &quot;Business::ISSN&quot; modules, respectively. Business::ISBN versions between 2 and 2.02_01 are incompatible with MARC::Lint.</p> </li> <li>check_041 cleanup <p>Splitting subfield code strings every 3 chars could probably be written more efficiently.</p> </li> <li>check_245 cleanup <p>The article checking in particular.</p> </li> <li>Method for turning off checks <p>Provide a way for users to skip checks more easily when using check_record, or a specific check_xxx method (e.g. skip article checking).</p> </li>
</ul> <h2>LICENSE</h2>
<p>This code may be distributed under the same terms as Perl itself.</p>
<p>Please note that these modules are not products of or supported by the employers of the various contributors to the code.</p>

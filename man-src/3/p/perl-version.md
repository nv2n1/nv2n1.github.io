---
title: "Perl::Version(3)"
name: "perl-version"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-version/"
description: "Perl::Version – Parse and manipulate Perl version strings"
---

<p>Perl::Version – Parse and manipulate Perl version strings</p> <h2>VERSION</h2>
<p>This document describes Perl::Version version 1.019</p> <h2>SYNOPSIS</h2>
<pre><code>    use Perl::Version;
    # Init from string
    my $version = Perl::Version-&gt;new( '1.2.3' );
    # Stringification preserves original format
    print "$version\n";                 # prints '1.2.3'
    # Normalised
    print $version-&gt;normal, "\n";       # prints 'v1.2.3'
    # Numified
    print $version-&gt;numify, "\n";       # prints '1.002003'
    # Explicitly stringified
    print $version-&gt;stringify, "\n";    # prints '1.2.3'
    # Increment the subversion (the third component)
    $version-&gt;inc_subversion;
    # Stringification returns the updated version formatted
    # as the original was
    print "$version\n";                 # prints '1.2.4'
    # Normalised
    print $version-&gt;normal, "\n";       # prints 'v1.2.4'
    # Numified
    print $version-&gt;numify, "\n";       # prints '1.002004'
    # Refer to subversion component by position ( zero based )
    $version-&gt;increment( 2 );
    print "$version\n";                 # prints '1.2.5'
    # Increment the version (second component) which sets all
    # components to the right of it to zero.
    $version-&gt;inc_version;
    print "$version\n";                 # prints '1.3.0'
    # Increment the revision (main version number)
    $version-&gt;inc_revision;
    print "$version\n";                 # prints '2.0.0'
    # Increment the alpha number
    $version-&gt;inc_alpha;
    print "$version\n";                 # prints '2.0.0_001'</code></pre><h2>DESCRIPTION</h2>
<p>Perl::Version provides a simple interface for parsing, manipulating and formatting Perl version strings.</p>
<p>Unlike version.pm (which concentrates on parsing and comparing version strings) Perl::Version is designed for cases where you'd like to parse a version, modify it and get back the modified version formatted like the original.</p>
<p>For example:</p>

<pre>    my $version = Perl::Version-&gt;new( '1.2.3' );
    $version-&gt;inc_version;
    print &quot;$version\n&quot;;
</pre>
<p>prints</p>

<pre>    1.3.0
</pre>
<p>whereas</p>

<pre>    my $version = Perl::Version-&gt;new( 'v1.02.03' );
    $version-&gt;inc_version;
    print &quot;$version\n&quot;;
</pre>
<p>prints</p>

<pre>    v1.03.00
</pre>
<p>Both are representations of the same version and they'd compare equal but their formatting is different.</p>
<p>Perl::Version tries hard to guess and recreate the format of the original version and in most cases it succeeds. In rare cases the formatting is ambiguous. Consider</p>

<pre>    1.10.03
</pre>
<p>Do you suppose that second component '10' is zero padded like the third component? Perl::Version will assume that it is:</p>

<pre>    my $version = Perl::Version-&gt;new( '1.10.03' );
    $version-&gt;inc_revision;
    print &quot;$version\n&quot;;
</pre>
<p>will print</p>

<pre>    2.00.00
</pre>
<p>If all of the components after the first are the same length (two characters in this case) and any of them begins with a zero Perl::Version will assume that they're all zero padded to the same length.</p>
<p>The first component and any alpha suffix are handled separately. In each case if either of them starts with a zero they will be zero padded to the same length when stringifying the version.</p> <h3>Version Formats</h3>
<p>Perl::Version supports a few different version string formats.</p>
<dl> 
<dt> 1, 1.2</dt> 
<dd>Versions that look like a number. If you pass a numeric value its string equivalent will be parsed:  <pre>    my $version = Perl::Version-&gt;new( 1.2 );
    print &quot;$version\n&quot;;
    </pre> <p>prints</p>  <pre>    1.2
    </pre> <p>In fact there is no special treatment for versions that resemble decimal numbers. This is worthy of comment only because it differs from version.pm which treats actual numbers used as versions as a special case and performs various transformations on the stored version.</p> </dd> 
<dt> 1.2.3, 1.2.3.4</dt> 
<dd>Simple versions with three or more components.</dd> 
<dt> v1.2.3</dt> 
<dd>Versions with a leading 'v'.</dd> 
<dt> 5.8, 5.08, 5.008006</dt> 
<dd>Fielded numeric versions. If a version string has a single decimal point, it extracts digits in groups of three after the decimal point. If there are fewer than three digits in the final group, the field is left-padded with zeros to make it three digits (for example, 5.8 becomes 5.008 and 5.08 becomes 5.008 too). This is opposite of how Perl and CPAN has historically treated versions by right padding groups of three on. <p>For example</p>  <pre>    my $version = Perl::Version-&gt;new( 1.002003004005006 );
    print $version-&gt;normal;
    </pre> <p>prints</p>  <pre>    v1.2.3.4.5.6
    </pre> </dd> 
<dt>vstring</dt> 
<dd>Perls later than 5.8.1 support vstring format. A vstring looks like a number with more than one decimal point and (optionally) a leading 'v'. The 'v' is mandatory for vstrings containing fewer than two decimal points. <p>Perl::Version will successfully parse vstrings</p>  <pre>    my $version = Perl::Version-&gt;new( v1.2 );
    print &quot;$version\n&quot;;
    </pre> <p>prints</p>  <pre>    v1.2
    </pre> <p>Note that stringifying a Perl::Version constructed from a vstring will result in a regular string. Because it has no way of knowing whether the vstring constant had a 'v' prefix it always generates one when stringifying back to a version string.</p> </dd> 
<dt>CVS version</dt> 
<dd>A common idiom for users of CVS is to use keyword replacement to generate a version automatically like this:  <pre>    $VERSION = version-&gt;new( qw$Revision: 2.7 $ );
    </pre> <p>Perl::Version does the right thing with such versions so that</p>  <pre>    my $version = Perl::Version-&gt;new( qw$Revision: 2.7 $ );
    $version-&gt;inc_revision;
    print &quot;$version\n&quot;;
    </pre> <p>prints</p>  <pre>    Revision: 3.0
    </pre> </dd>
</dl>
<p><i>Real Numbers</i></p>
<p>Real numbers are stringified before parsing. This has two implications: trailing zeros after the decimal point will be lost and any underscore characters in the number are discarded.</p>
<p>Perl allows underscores anywhere in numeric constants as an aid to formatting. These are discarded when Perl converts the number into its internal format. This means that</p>

<pre>    # Numeric version
    print Perl::Version-&gt;new( 1.001_001 )-&gt;stringify;
</pre>
<p>prints</p>

<pre>    1.001001
</pre>
<p>but</p>

<pre>    # String version
    print Perl::Version-&gt;new( '1.001_001' )-&gt;stringify;
</pre>
<p>prints</p>

<pre>    1.001_001
</pre>
<p>as expected.</p>
<p>In general you should probably avoid versions expressed either as decimal numbers or vstrings. The safest option is to pass a regular string to Perl::Version-&gt;<b>new()</b>.</p>
<p><i>Alpha Versions</i></p>
<p>By convention if a version string has suffix that consists of an underscore followed by one or more digits it represents an alpha or developer release. CPAN treats modules with such version strings specially to reflect their alpha status.</p>
<p>This alpha notation is one reason why using decimal numbers as versions is a bad idea. Underscore is a valid character in numeric constants which is discarded by Perl when a program's source is parsed so any intended alpha suffix will become part of the version number.</p>
<p>To be considered alpha a version must have a non-zero alpha component like this</p>

<pre>    3.0.4_001
</pre>
<p>Generally the alpha component will be formatted with leading zeros but this is not a requirement.</p> <h3>Component Naming</h3>
<p>A version number consists of a series of components. By Perl convention the first three components are named 'revision', 'version' and 'subversion':</p>

<pre>    $ perl -V
    Summary of my perl5 (revision 5 version 8 subversion 6) configuration:
    (etc)
</pre>
<p>Perl::Version follows that convention. Any component may be accessed by passing a number from 0 to N-1 to the component or increment but for convenience the first three components are aliased as revision, version and subversion.</p>

<pre>    $version-&gt;increment( 0 );
</pre>
<p>is the same as</p>

<pre>    $version-&gt;inc_revision;
</pre>
<p>and</p>

<pre>    my $subv = $version-&gt;subversion;
</pre>
<p>is the same as</p>

<pre>    my $subv = $version-&gt;component( 2 );
</pre>
<p>The alpha component is named 'alpha'.</p> <h3>Comparison with version.pm</h3>
<p>If you're familiar with version.pm you'll notice that there's a certain amount of overlap between what it does and this module. I originally created this module as a mutable subclass of version.pm but the requirement to be able to reformat a modified version to match the formatting of the original didn't sit well with version.pm's internals.</p>
<p>As a result this module is not dependent or based on version.pm.</p> <h2>INTERFACE</h2>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd>Create a new Perl::Version by parsing a version string. As discussed above a number of different version formats are supported. Along with the value of the version formatting information is captured so that the version can be modified and the updated value retrieved in the same format as the original.  <pre>    my @version = (
        '1.3.0',    'v1.03.00',     '1.10.03', '2.00.00',
        '1.2',      'v1.2.3.4.5.6', 'v1.2',    'Revision: 3.0',
        '1.001001', '1.001_001',    '3.0.4_001',
    );
    for my $v ( @version ) {
        my $version = Perl::Version-&gt;new( $v );
        $version-&gt;inc_version;
        print &quot;$version\n&quot;;
    }
    </pre> <p>prints</p>  <pre>    1.4.0
    v1.04.00
    1.11.00
    2.01.00
    1.3
    v1.3.0.0.0.0
    v1.3
    Revision: 3.1
    1.002000
    1.002
    3.1.0
    </pre> <p>In each case the incremented version is formatted in the same way as the original.</p> <p>If no arguments are passed an empty version intialised to 'v0' will be constructed.</p> <p>In order to support CVS version syntax</p>  <pre>    my $version = Perl::Version-&gt;new( qw$Revision: 2.7 $ );
    </pre> <p>&quot;new&quot; may be passed an array in which case it concatenates all of its arguments with spaces before parsing the result.</p> <p>If the string can't be parsed as a version &quot;new&quot; will croak with a suitable error. See DIAGNOSTICS for more information.</p> </dd>
</dl> <h3>Accessors</h3>
<dl> 
<dt>&quot;component&quot;</dt> 
<dd>Set or get one of the components of a version.  <pre>    # Set the subversion
    $version-&gt;component( 2, 17 );
    # Get the revision
    my $rev = $version-&gt;component( 0 );
    </pre> <p>Instead of a component number you may pass a name: 'revision', 'version', 'subversion' or 'alpha':</p>  <pre>    my $rev = $version-&gt;component( 'revision' );
    </pre> </dd> 
<dt>&quot;components&quot;</dt> 
<dd>Get or set all of the components of a version.  <pre>    # Set the number of components
    $version-&gt;components( 4 );
    # Get the number of components
    my $parts = $version-&gt;components;
    # Get the individual components as an array
    my @parts = $version-&gt;components;
    # Set the components from an array
    $version-&gt;components( [ 5, 9, 2 ] );
    </pre> <p>Hmm. That's a lot of interface for one subroutine. Sorry about that.</p> </dd> 
<dt>&quot;revision&quot;</dt> 
<dd>Alias for component( 0 ). Gets or sets the revision component.</dd> 
<dt>&quot;version&quot;</dt> 
<dd>Alias for component( 1 ). Gets or sets the version component.</dd> 
<dt>&quot;subversion&quot;</dt> 
<dd>Alias for component( 2 ). Gets or sets the subversion component.</dd> 
<dt>&quot;alpha&quot;</dt> 
<dd>Get or set the alpha component of a version. Returns 0 for versions with no alpha.  <pre>    # Set alpha
    $version-&gt;alpha( 12 );
    # Get alpha
    my $alp = $version-&gt;alpha;
    </pre> </dd> 
<dt>&quot;is_alpha&quot;</dt> 
<dd>Return true if a version has a non-zero alpha component.</dd> 
<dt>&quot;set&quot;</dt> 
<dd>Set the version to match another version preserving the formatting of this version.  <pre>    $version-&gt;set( $other_version );
    </pre> <p>You may also set the version from a literal string:</p>  <pre>    $version-&gt;set( '1.2.3' );
    </pre> <p>The version will be updated to the value of the version string but will retain its current formatting.</p> </dd>
</dl> <h3>Incrementing</h3>
<dl> 
<dt>&quot;increment&quot;</dt> 
<dd>Increment a component of a version.  <pre>    my $version = Perl::Version-&gt;new( '3.1.4' );
    $version-&gt;increment( 1 );
    print &quot;$version\n&quot;;
    </pre> <p>prints</p>  <pre>    3.2.0
    </pre> <p>Components to the right of the incremented component will be set to zero as will any alpha component.</p> <p>As an alternative to passing a component number one of the predefined component names 'revision', 'version', 'subversion' or 'alpha' may be passed.</p> </dd> 
<dt>&quot;inc_alpha&quot;</dt> 
<dd>Increment a version's alpha component.</dd> 
<dt>&quot;inc_revision&quot;</dt> 
<dd>Increment a version's revision component.</dd> 
<dt>&quot;inc_subversion&quot;</dt> 
<dd>Increment a version's subversion component.</dd> 
<dt>&quot;inc_version&quot;</dt> 
<dd>Increment a version's version component.</dd>
</dl> <h3>Formatting</h3>
<dl> 
<dt>&quot;normal&quot;</dt> 
<dd>Return a normalised representation of a version.  <pre>    my $version = Perl::Version-&gt;new( '5.008007_01' );
    print $version-&gt;normal, &quot;\n&quot;;
    </pre> <p>prints</p>  <pre>    v5.8.7_01
    </pre> </dd> 
<dt>&quot;numify&quot;</dt> 
<dd>Return a numeric representation of a version. The numeric form is most frequently used for versions of Perl itself.  <pre>    my $version = Perl::Version-&gt;new( '5.8.7_1' );
    print $version-&gt;numify, &quot;\n&quot;;
    </pre> <p>prints</p>  <pre>    5.008007_001
    </pre> </dd> 
<dt>&quot;stringify&quot;</dt> 
<dd>Return the version formatted as closely as possible to the version from which it was initialised.  <pre>    my $version = Perl::Version-&gt;new( '5.008007_01' );
    $version-&gt;inc_alpha;
    print $version-&gt;stringify, &quot;\n&quot;;
    </pre> <p>prints</p>  <pre>    5.008007_02
    </pre> <p>and</p>  <pre>    my $version = Perl::Version-&gt;new( '5.8.7_1' );
    $version-&gt;inc_alpha;
    print $version-&gt;stringify, &quot;\n&quot;;
    </pre> <p>prints</p>  <pre>    5.8.7_2
    </pre> </dd>
</dl> <h3>Comparison</h3>
<dl> 
<dt>&quot;vcmp&quot;</dt> 
<dd>Perform 'spaceship' comparison between two version and return -1, 0 or 1 depending on their ordering. Comparisons are semantically correct so that  <pre>    my $v1 = Perl::Version-&gt;new( '1.002001' );
    my $v2 = Perl::Version-&gt;new( '1.1.3' );
    print ($v1-&gt;vcmp( $v2 ) &gt; 0 ? 'yes' : 'no'), &quot;\n&quot;;
    </pre> <p>prints</p>  <pre>    yes
    </pre> </dd>
</dl> <h3>Overloaded Operators</h3>
<dl> 
<dt>&quot;&lt;=&gt;&quot; and &quot;cmp&quot;</dt> 
<dd>The &quot;&lt;=&gt;&quot; and &quot;cmp&quot; operators are overloaded (by the vcmp method) so that comparisons between versions work as expected. This means that the other numeric and string comparison operators also work as expected.  <pre>    my $v1 = Perl::Version-&gt;new( '1.002001' );
    my $v2 = Perl::Version-&gt;new( '1.1.3' );
    print &quot;OK!\n&quot; if $v1 &gt; $v2;
    </pre> <p>prints</p>  <pre>    OK!
    </pre> </dd> 
<dt>&quot;&quot; (stringification)</dt> 
<dd>Perl::Version objects are converted to strings by calling the stringify method. This usually results in formatting close to that of the original version string.</dd>
</dl> <h3>Constants</h3>
<dl> 
<dt>&quot;REGEX&quot;</dt> 
<dd>An unanchored regular expression that matches any of the version formats supported by Perl::Version. Three captures get the prefix part, the main body of the version and any alpha suffix respectively.  <pre>    my $version = 'v1.2.3.4_5';
    my ($prefix, $main, $suffix) = ($version =~ Perl::Version::REGEX);
    print &quot;$prefix\n$main\n$suffix\n&quot;;
    </pre> <p>prints</p>  <pre>    v
    1.2.3.4
    _5
    </pre> </dd> 
<dt>&quot;MATCH&quot;</dt> 
<dd>An anchored regular expression that matches a correctly formatted version string. Five captures get any leading whitespace, the prefix part, the main body of the version, any alpha suffix and any trailing spaces respectively.  <pre>    my $version = '  v1.2.3.4_5  ';
    my ($before, $prefix, $main, $suffix, $after)
                 = ($version =~ Perl::Version::MATCH);
    print &quot;|$before|$prefix|$main|$suffix|$after|\n&quot;;
    </pre> <p>prints</p>  <pre>    | |v|1.2.3.4|_5| |
    </pre> </dd>
</dl> <h2>DIAGNOSTICS</h2> <h3>Error messages</h3>
<dl> 
<dt>&quot;Illegal version string: %s&quot;</dt> 
<dd>The version string supplied to &quot;new&quot; can't be parsed as a valid version. Valid versions match this regex:  <pre>    qr/ ( (?i: Revision: \s+ ) | v | )
          ( \d+ (?: [.] \d+)* )
          ( (?: _ \d+ )? ) /x;
    </pre> </dd> 
<dt>&quot;new must be called as a class or object method&quot;</dt> 
<dd>&quot;new&quot; can't be called as a normal subroutine. Use  <pre>    $version_object-&gt;new( '1.2.3' );
    </pre> <p>or</p>  <pre>    Perl::Version-&gt;new( '1.2.3' );
    </pre> <p>instead of</p>  <pre>    Perl::Version::new( '1.2.3' );
    </pre> </dd> 
<dt>&quot;Unknown component name: %s&quot;</dt> 
<dd>You've attempted to access a component by name using a name that isn't recognised. Valid component names are 'revision', 'version', 'subversion' and 'alpha'. Case is not significant.</dd> 
<dt>&quot;Can't compare with %s&quot;</dt> 
<dd>You've tried to compare a Perl::Version with something other than a version string, a number or another Perl::Version.</dd> 
<dt>&quot;Can't set the number of components to 0&quot;</dt> 
<dd>Versions must have at least one component.</dd> 
<dt>&quot;You must specify a component number&quot;</dt> 
<dd>You've called component or increment without specifying the number (or name) of the component to access.</dd> 
<dt>&quot;Component %s is out of range 0..%s&quot;</dt> 
<dd>You've attempted to increment a component of a version but you've specified a component that doesn't exist within the version:  <pre>    # Fails
    my $version = Perl::Version-&gt;new( '1.4' );
    $version-&gt;increment( 2 );
    </pre> <p>Slightly confusingly you'll see this message even if you specified the component number implicitly by using one of the named convenience accessors.</p> </dd>
</dl> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>Perl::Version requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>No non-core modules.</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>Please report any bugs or feature requests to the GitHub issues queue:</p>

<pre>        https://github.com/briandfoy/perl-version/issues
</pre> <h2>AUTHOR</h2>
<p>This module is currently maintained by brian d foy &quot;&lt;briandfoy@pobox.com&gt;&quot;.</p>
<p>Andy Armstrong &quot;&lt;andy@hexten.net&gt;&quot;</p>
<p>Hans Dieter Pearcey &quot;&lt;hdp@cpan.org&gt;&quot;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright © 2007-2021, Andy Armstrong &quot;&lt;andy@hexten.net&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>

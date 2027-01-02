---
title: "Debian::DEP12(3)"
name: "debian-dep12"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debian-dep12/"
description: "Debian::DEP12 – interface to Debian DEP 12 format"
---

<p>Debian::DEP12 – interface to Debian DEP 12 format</p> <h2>SYNOPSIS</h2>
<pre><code>    use Debian::DEP12;
    my $meta = Debian::DEP12-&gt;new;
    $meta-&gt;set( 'Bug-Database',
                'https://github.com/merkys/Debian-DEP12/issues' );
    $meta-&gt;validate;</code></pre><h2>DESCRIPTION</h2>
<p>Debian::DEP12 is an object-oriented interface for Debian DEP 12 format, also known as debian/upstream/metadata. Primary focus of the initial development is the validation and fixing of DEP 12 data.</p>
<p>DEP 12 is in draft state and the development is happening in its wiki page (&lt;https://wiki.debian.org/UpstreamMetadata&gt;). Thus Debian::DEP12 attempts to keep up with the DEP 12 specification. To keep track, the UTC timestamp of DEP 12 wiki page is stored in $DEP12_VERSION class variable.</p>
<p>Contributions welcome!</p> <h2>METHODS</h2> <h3>new( $what )</h3>
<p>Creates a new Debian::DEP12 instance from either YAML, Text::BibTeX::Entry or Text::BibTeX::File instances, or plain Perl hash reference with DEP 12 fields and their values.</p> <h3><b>fields()</b></h3>
<p>Returns an array of fields defined in the instance in any order.</p> <h3>get( $field )</h3>
<p>Returns value of a field.</p> <h3>set( $field, $value )</h3>
<p>Sets a new value for a field. Returns the old value.</p> <h3>delete( $field )</h3>
<p>Unsets value for a field. Returns the old value.</p> <h3><b>to_YAML()</b></h3>
<p>Returns a string with YAML representation.</p> <h3><b>validate()</b></h3>
<p>Performs checks of DEP 12 data in the instance and returns an array of validation messages as instances of Debian::DEP12::ValidationWarning.</p> <h2>SEE ALSO</h2>
<p>For the description of DEP 12 refer to &lt;https://dep-team.pages.debian.net/deps/dep12/&gt;.</p> <h2>AUTHORS</h2>
<p>Andrius Merkys, &lt;merkys@cpan.org&gt;</p>

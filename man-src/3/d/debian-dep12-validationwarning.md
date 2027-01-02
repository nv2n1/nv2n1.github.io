---
title: "Debian::DEP12::ValidationWarning(3)"
name: "debian-dep12-validationwarning"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debian-dep12-validationwarning/"
description: "Debian::DEP12::ValidationWarning – validaton warning class"
---

<p>Debian::DEP12::ValidationWarning – validaton warning class</p> <h2>SYNOPSIS</h2>
<pre><code>    use Debian::DEP12::ValidationWarning;
    my $warning = Debian::DEP12::ValidationWarning-&gt;new(
        'value \'%(value)s\' is better written as \'%(suggestion)s\'',
        {
            field =&gt; 'Bug-Submit',
            value =&gt; 'merkys@cpan.org',
            suggestion =&gt; 'mailto:merkys@cpan.org',
        }
    );
    print STDERR "$warning\n";</code></pre><h2>DESCRIPTION</h2>
<p>Debian::DEP12::ValidationWarning is used to store the content of validation warning in a structured way. Currently the class is based on Text::BibTeX::Validate::Warning, but may be decoupled in the future.</p> <h2>METHODS</h2> <h3>new( $message, $fields )</h3>
<p>Takes Text::sprintfn-compatible template and a hash with the values for replacement in the template. Three field names are reserved and used as prefixes for messages if defined: &quot;file&quot; for the name of a file, &quot;key&quot; for the index inside list and &quot;field&quot; for DEP12 field name. Field &quot;suggestion&quot; is also somewhat special, as Debian::DEP12 may use its value to replace the original in an attempt to clean up the DEP12 entry.</p> <h3><b>fields()</b></h3>
<p>Returns an array of fields defined in the instance in any order.</p> <h3>get( $field )</h3>
<p>Returns value of a field.</p> <h3>set( $field, $value )</h3>
<p>Sets a new value for a field. Returns the old value.</p> <h3>delete( $field )</h3>
<p>Unsets value for a field. Returns the old value.</p> <h2>AUTHORS</h2>
<p>Andrius Merkys, &lt;merkys@cpan.org&gt;</p>

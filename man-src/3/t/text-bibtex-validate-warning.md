---
title: "Text::BibTeX::Validate::Warning(3)"
name: "text-bibtex-validate-warning"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-bibtex-validate-warning/"
description: "Text::BibTeX::Validate::Warning – validaton warning class"
---

<p>Text::BibTeX::Validate::Warning – validaton warning class</p> <h2>SYNOPSIS</h2>
<pre><code>    use Text::BibTeX::Validate::Warning;
    my $warning = Text::BibTeX::Validate::Warning-&gt;new(
        'value \'%(value)s\' is better written as \'%(suggestion)s\'',
        {
            field =&gt; 'month',
            value =&gt; '1',
            suggestion =&gt; 'Jan',
        }
    );
    print STDERR "$warning\n";</code></pre><h2>DESCRIPTION</h2>
<p>Text::BibTeX::Validate::Warning is used to store the content of validation warning (as emitted by Text::BibTeX::Validate) in a structured way. Overloads are defined to stringify and to compare instances of the class.</p> <h2>METHODS</h2> <h3>new( $message, $fields )</h3>
<p>Takes Text::sprintfn-compatible template and a hash with the values for replacement in the template. Three field names are reserved and used as prefixes for messages if defined: &quot;file&quot; for the name of a file, &quot;key&quot; for BibTeX key and &quot;field&quot; for BibTeX field name. Field &quot;suggestion&quot; is also somewhat special, as Text::BibTeX::Validate may use its value to replace the original in an attempt to clean up the BibTeX entry.</p> <h3><b>fields()</b></h3>
<p>Returns an array of fields defined in the instance in any order.</p> <h3>get( $field )</h3>
<p>Returns value of a field.</p> <h3>set( $field, $value )</h3>
<p>Sets a new value for a field. Returns the old value.</p> <h3>delete( $field )</h3>
<p>Unsets value for a field. Returns the old value.</p> <h3><b>to_string()</b></h3>
<p>Return a string representing the warning.</p> <h2>AUTHORS</h2>
<p>Andrius Merkys, &lt;merkys@cpan.org&gt;</p>

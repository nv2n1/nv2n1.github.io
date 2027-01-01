---
title: "CPAN::Changes::Entry(3)"
name: "cpan-changes-entry"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-changes-entry/"
description: "CPAN::Changes::Entry – A change entry in a CPAN Changes file"
---

<p>CPAN::Changes::Entry – A change entry in a CPAN Changes file</p> <h2>SYNOPSIS</h2>
<pre><code>  my $entry = CPAN::Changes::Entry-&gt;new(
    text    =&gt; 'A change entry'
    entries =&gt; [
      'A sub-entry',
      'Another sub-entry',
    ],
  );</code></pre><h2>DESCRIPTION</h2>
<p>A changelog is made up of one or more releases. This object provides access to all of the key data that embodies a release including the version number, date of release, and all of the changelog information lines.</p> <h2>ATTRIBUTES</h2> <h3>text</h3>
<p>The text of the change entry.</p> <h3>entries</h3>
<p>An array ref of sub-entries under this change entry.</p> <h3>line</h3>
<p>The line number that the change entry starts at.</p> <h2>METHODS</h2> <h3>serialize</h3>
<p>Returns the changes entry in string form.</p> <h3>clone</h3>
<p>Returns a new release object with the same data. Can be given any attributes to set them differently in the new object.</p> <h3>has_entries</h3>
<p>Returns true if there are sub-entries for this entry.</p> <h3>find_entry</h3>
<p>Accepts a string or a regex, returns a matching sub-entry object.</p> <h3>add_entry</h3>
<p>Adds a changes sub-entry. Accepts a changes sub-entry object or a string.</p> <h3>remove_entry</h3>
<p>Given a string or a changes entry object, removes the entry from the release.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>CPAN::Changes</dd>
</dl> <h2>AUTHORS</h2>
<p>See CPAN::Changes for authors.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See CPAN::Changes for the copyright and license.</p>

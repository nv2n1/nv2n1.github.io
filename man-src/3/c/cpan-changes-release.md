---
title: "CPAN::Changes::Release(3)"
name: "cpan-changes-release"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-changes-release/"
description: "CPAN::Changes::Release – A release in a CPAN Changes file"
---

<p>CPAN::Changes::Release – A release in a CPAN Changes file</p> <h2>SYNOPSIS</h2>
<pre><code>  my $release = CPAN::Changes::Release-&gt;new(
    version =&gt; '0.01',
    date    =&gt; '2015-07-20',
  );
  $release-&gt;add_entry('This is a change');</code></pre><h2>DESCRIPTION</h2>
<p>A changelog is made up of one or more releases. This object provides access to all of the key data that embodies a release including the version number, date of release, and all of the changelog information lines.</p> <h2>ATTRIBUTES</h2> <h3>version</h3>
<p>The version number of the release.</p> <h3>date</h3>
<p>The date for the release.</p> <h3>note</h3>
<p>The note attached to the release.</p> <h3>entries</h3>
<p>An array ref of entries in the release.</p> <h3>line</h3>
<p>The line number that the release starts at.</p> <h2>METHODS</h2> <h3>serialize</h3>
<p>Returns the changes entry for the release in string form.</p> <h3>clone</h3>
<p>Returns a new release object with the same data. Can be given any attributes to set them differently in the new object.</p> <h3>has_entries</h3>
<p>Returns true if there are changes entries in this release.</p> <h3>find_entry</h3>
<p>Accepts a string or a regex, returns a matching entry object.</p> <h3>add_entry</h3>
<p>Adds a changes entry. Accepts a changes entry object or a string.</p> <h3>remove_entry</h3>
<p>Given a string or a changes entry object, removes the entry from the release.</p> <h2>LEGACY METHODS</h2> <h3>changes</h3> <h3>add_changes</h3> <h3>set_changes</h3> <h3>clear_changes</h3> <h3>groups</h3> <h3>add_group</h3> <h3>delete_group</h3> <h3>delete_empty_groups</h3> <h3>get_group</h3> <h3>attach_group</h3> <h3>group_values</h3> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>CPAN::Changes</dd>
</dl> <h2>AUTHORS</h2>
<p>See CPAN::Changes for authors.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See CPAN::Changes for the copyright and license.</p>

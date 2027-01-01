---
title: "CPAN::Changes(3)"
name: "cpan-changes"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-changes/"
description: "CPAN::Changes – Parser for CPAN style change logs"
---

<p>CPAN::Changes – Parser for CPAN style change logs</p> <h2>SYNOPSIS</h2>
<pre><code>  use CPAN::Changes;
  my $changes = CPAN::Changes-&gt;load('Changes');
  $changes-&gt;release('0.01');</code></pre><h2>DESCRIPTION</h2>
<p>It is standard practice to include a Changes file in your distribution. The purpose the Changes file is to help a user figure out what has changed since the last release.</p>
<p>People have devised many ways to write the Changes file. A preliminary specification has been created (CPAN::Changes::Spec) to encourage module authors to write clear and concise Changes.</p>
<p>This module will help users programmatically read and write Changes files that conform to the specification.</p> <h2>METHODS</h2> <h3>new ( %args )</h3>
<p>Creates a <b>CPAN::Changes</b> object.</p>
<p><i>%args</i><i></i></p>
<dl> 
<dt>preamble</dt> 
<dd>The preamble section of the changelog.</dd> 
<dt>releases</dt> 
<dd>An arrayref of CPAN::Changes::Release objects.</dd>
</dl> <h3>load ( $filename, %args )</h3>
<p>Creates a new <b>CPAN::Changes</b> object by parsing the given file via CPAN::Changes::Parser.</p> <h3>load_string ( $filename, %args )</h3>
<p>Creates a new <b>CPAN::Changes</b> object by parsing the given string via CPAN::Changes::Parser.</p> <h3>preamble ( [ $preamble ] )</h3>
<p>Gets or sets the preamble section.</p> <h3>releases ( [ @releases ] )</h3>
<p>Gets or sets the list of releases as CPAN::Changes::Release objects.</p> <h3>add_release ( @releases )</h3>
<p>Adds the given releases to the change log. If a release of the same version exists, it will be overwritten.</p> <h3>delete_release ( @versions )</h3>
<p>Removes the given versions from change log.</p> <h3>find_release ( $version )</h3>
<p>Finds a release with the given version.</p> <h3>reversed</h3>
<p>Returns a new <b>CPAN::Changes</b> object with the releases in the opposite order.</p> <h3>clone ( %attrs )</h3>
<p>Returns a new &quot;CPAN::Changes&quot; object with the given attributes changed.</p> <h3>serialize ( %options )</h3>
<p>Returns the change log as a string suitable for saving as a <i>Changes</i> file.</p>
<dl> 
<dt>width</dt> 
<dd>The width to wrap lines at. By default, lines will be wrapped at 75 characters.</dd> 
<dt>styles</dt> 
<dd>An array reference of styles to use when outputting the entries, one for each level of change. The first entry is used for the release entry itself. <p>The styles can be either a single character to prefix change lines or two characters to use as a prefix and suffix.</p> </dd> 
<dt>indents</dt> 
<dd>An array reference of indent strings to use when outputting the entries.</dd> 
<dt>reverse (legacy)</dt> 
<dd>If true, releases will be output in reversed order.</dd> 
<dt>group_sort (legacy)</dt> 
<dd>A code reference used to sort the groups in the releases.</dd>
</dl> <h2>LEGACY METHODS</h2> <h3>delete_empty_groups</h3>
<p>Removes empty groups.</p> <h3>release</h3>
<p>An alias for find_release.</p> <h2>AUTHOR</h2>
<p>haarg - Graham Knop (cpan:HAARG) &lt;haarg@haarg.org&gt;</p> <h2>CONTRIBUTORS</h2>
<p>Brian Cassidy &lt;bricas@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2011-2015 the CPAN::Changes &quot;AUTHOR&quot; and &quot;CONTRIBUTORS&quot; as listed above.</p> <h2>LICENSE</h2>
<p>This library is free software and may be distributed under the same terms as perl itself. See &lt;http://dev.perl.org/licenses/&gt;.</p>

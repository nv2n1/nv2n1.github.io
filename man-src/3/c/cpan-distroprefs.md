---
title: "CPAN::Distroprefs(3)"
name: "cpan-distroprefs"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-distroprefs/"
description: "CPAN::Distroprefs – read and match distroprefs"
---

<p>CPAN::Distroprefs -- read and match distroprefs</p> <h2>SYNOPSIS</h2>
<pre><code>    use CPAN::Distroprefs;
    my %info = (... distribution/environment info ...);
    my $finder = CPAN::Distroprefs-&gt;find($prefs_dir, \%ext_map);
    while (my $result = $finder-&gt;next) {
        die $result-&gt;as_string if $result-&gt;is_fatal;
        warn($result-&gt;as_string), next if $result-&gt;is_warning;
        for my $pref (@{ $result-&gt;prefs }) {
            if ($pref-&gt;matches(\%info)) {
                return $pref;
            }
        }
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module encapsulates reading Distroprefs and matching them against CPAN distributions.</p> <h2>INTERFACE</h2>
<pre>    my $finder = CPAN::Distroprefs-&gt;find($dir, \%ext_map);
    while (my $result = $finder-&gt;next) { ... }
</pre>
<p>Build an iterator which finds distroprefs files in the tree below the given directory. Within the tree directories matching &quot;m/^[._]/&quot; are pruned.</p>
<p>%ext_map is a hashref whose keys are file extensions and whose values are modules used to load matching files:</p>

<pre>    {
        'yml' =&gt; 'YAML::Syck',
        'dd'  =&gt; 'Data::Dumper',
        ...
    }
</pre>
<p>Each time &quot;$finder-&gt;next&quot; is called, the iterator returns one of two possible values:</p>
<ul> <li>a CPAN::Distroprefs::Result object</li> <li>&quot;undef&quot;, indicating that no prefs files remain to be found</li>
</ul> <h2>RESULTS</h2>
<p>find() returns CPAN::Distroprefs::Result objects to indicate success or failure when reading a prefs file.</p> <h3>Common</h3>
<p>All results share some common attributes:</p>
<p><i>type</i></p>
<p>&quot;success&quot;, &quot;warning&quot;, or &quot;fatal&quot;</p>
<p><i>file</i></p>
<p>the file from which these prefs were read, or to which this error refers (relative filename)</p>
<p><i>ext</i></p>
<p>the file's extension, which determines how to load it</p>
<p><i>dir</i></p>
<p>the directory the file was read from</p>
<p><i>abs</i></p>
<p>the absolute path to the file</p> <h3>Errors</h3>
<p>Error results (warning and fatal) contain:</p>
<p><i>msg</i></p>
<p>the error message (usually either $! or a YAML error)</p> <h3>Successes</h3>
<p>Success results contain:</p>
<p><i>prefs</i></p>
<p>an arrayref of CPAN::Distroprefs::Pref objects</p> <h2>PREFS</h2>
<p>CPAN::Distroprefs::Pref objects represent individual distroprefs documents. They are constructed automatically as part of &quot;success&quot; results from find().</p>
<p><i>data</i></p>
<p>the pref information as a hashref, suitable for e.g. passing to Kwalify</p>
<p><i>match_attributes</i></p>
<p>returns a list of the valid match attributes (see the Distroprefs section in CPAN)</p>
<p>currently: &quot;env perl perlconfig distribution module&quot;</p>
<p><i>has_any_match</i></p>
<p>true if this pref has a 'match' attribute at all</p>
<p><i>has_valid_subkeys</i></p>
<p>true if this pref has a 'match' attribute and at least one valid match attribute</p>
<p><i>matches</i></p>

<pre>  if ($pref-&gt;matches(\%arg)) { ... }
</pre>
<p>true if this pref matches the passed-in hashref, which must have a value for each of the &quot;match_attributes&quot; (above)</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

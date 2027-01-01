---
title: "Perl::Critic::Statistics(3)"
name: "perl-critic-statistics"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-statistics/"
description: "Perl::Critic::Statistics – Compile stats on Perl::Critic violations."
---

<p>Perl::Critic::Statistics – Compile stats on Perl::Critic violations.</p> <h2>DESCRIPTION</h2>
<p>This class accumulates statistics on Perl::Critic violations across one or more files. NOTE: This class is experimental and subject to change.</p> <h2>INTERFACE SUPPORT</h2>
<p>This is considered to be a non-public class. Its interface is subject to change without notice.</p> <h2>METHODS</h2>
<dl> 
<dt>new()</dt> 
<dd>Create a new instance of Perl::Critic::Statistics. No arguments are supported at this time.</dd> 
<dt>&quot; accumulate( $doc, \@violations ) &quot;</dt> 
<dd>Accumulates statistics about the $doc and the @violations that were found.</dd> 
<dt>modules()</dt> 
<dd>The number of chunks of code (usually files) that have been analyzed.</dd> 
<dt>subs()</dt> 
<dd>The total number of subroutines analyzed by this Critic.</dd> 
<dt>statements()</dt> 
<dd>The total number of statements analyzed by this Critic.</dd> 
<dt>lines()</dt> 
<dd>The total number of lines of code analyzed by this Critic.</dd> 
<dt>lines_of_blank()</dt> 
<dd>The total number of blank lines analyzed by this Critic. This includes only blank lines in code, not POD or data.</dd> 
<dt>lines_of_comment()</dt> 
<dd>The total number of comment lines analyzed by this Critic. This includes only lines whose first non-whitespace character is &quot;#&quot;.</dd> 
<dt>lines_of_data()</dt> 
<dd>The total number of lines of data section analyzed by this Critic, not counting the &quot;__END__&quot; or &quot;__DATA__&quot; line. POD in a data section is counted as POD, not data.</dd> 
<dt>lines_of_perl()</dt> 
<dd>The total number of lines of Perl code analyzed by this Critic. Perl appearing in the data section is not counted.</dd> 
<dt>lines_of_pod()</dt> 
<dd>The total number of lines of POD analyzed by this Critic. Pod occurring in a data section is counted as POD, not as data.</dd> 
<dt>violations_by_severity()</dt> 
<dd>The number of violations of each severity found by this Critic as a reference to a hash keyed by severity.</dd> 
<dt>violations_by_policy()</dt> 
<dd>The number of violations of each policy found by this Critic as a reference to a hash keyed by full policy name.</dd> 
<dt>total_violations()</dt> 
<dd>The total number of violations found by this Critic.</dd> 
<dt>statements_other_than_subs()</dt> 
<dd>The total number of statements minus the number of subroutines. Useful because a subroutine is considered a statement by PPI.</dd> 
<dt>average_sub_mccabe()</dt> 
<dd>The average McCabe score of all scanned subroutines.</dd> 
<dt>violations_per_file()</dt> 
<dd>The total violations divided by the number of modules.</dd> 
<dt>violations_per_statement()</dt> 
<dd>The total violations divided by the number statements minus subroutines.</dd> 
<dt>violations_per_line_of_code()</dt> 
<dd>The total violations divided by the lines of code.</dd>
</dl> <h2>AUTHOR</h2>
<p>Elliot Shank &quot;&lt;perl@galumph.com&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2011 Elliot Shank.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>

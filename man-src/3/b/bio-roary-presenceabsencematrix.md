---
title: "Bio::Roary::PresenceAbsenceMatrix(3)"
name: "bio-roary-presenceabsencematrix"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-presenceabsencematrix/"
description: "Bio::Roary::PresenceAbsenceMatrix – Create a matrix with presence and absence"
---

<p>Bio::Roary::PresenceAbsenceMatrix – Create a matrix with presence and absence</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<pre><code>Create a matrix with presence and absence. Since its computationally intensive to generate the inputs, calculate them once in the GroupStatistics module and pass them through.
use Bio::Roary::PresenceAbsenceMatrix;
   my $obj = Bio::Roary::PresenceAbsenceMatrix-&gt;new(
     annotate_groups_obj =&gt; $annotate_groups_obj,
     output_filename     =&gt; 'gene_presence_absence.Rtab',
     sorted_file_names   =&gt; $sorted_file_names,
     groups_to_files     =&gt; $groups_to_files,
     num_files_in_groups =&gt; $num_files_in_groups,
     sample_headers      =&gt; $sample_headers,
   );
   $obj-&gt;create_matrix_file;</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>

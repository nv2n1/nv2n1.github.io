---
title: "gmod_add_organism.pl(1)"
name: "gmod_add_organism-pl"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmod_add_organism-pl/"
description: "$0 – Adds an entry to the organism table"
---

<p>$0 – Adds an entry to the organism table</p> <h2>SYNOPSIS</h2>
<pre><code>  % gmod_add_organism.pl [options]</code></pre><h2>COMMAND-LINE OPTIONS</h2>
<pre> --name_only      Check just for a name, and return a 1 if present
 --common_name
 --genus
 --species
 --abbreviation
 --comment
 --dbprofile      Specify a gmod.conf profile name (otherwise use default)
</pre> <h2>DESCRIPTION</h2>
<p>This script will insert an entry into the Chado organism table. The combination genus and species is required to be unique. If either of those items are not provided, or if that combination is already in the database, the script will exit without doing anything. Technically, those are the only two things required, but it is strongly suggested that you provide a common_name and abbreviation.</p>
<p>The --name_only option is intended for use primarily at install time, to check the database for the existence of an entry in the organism table with a given common_name. If it is present, it prints &quot;1&quot; and exits, otherwise it prints &quot;0&quot; and exits. The options --common_name must be used in conjunction with --name_only.</p> <h2>AUTHOR</h2>
<p>Scott Cain &lt;scain@cpan.org&gt;</p>
<p>Copyright (c) 2011</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

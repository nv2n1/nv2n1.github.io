---
title: "odf_set_fields(1)"
name: "odf_set_fields"
section: "1"
letter: "o"
url: "/docs/linux/man/1-odf_set_fields/"
description: "odf_set_fields – Set names & values for user-defined fields"
---

<p>odf_set_fields – Set names &amp; values for user-defined fields</p> <h2>USAGE</h2>
<p>odf_set_fields &lt;filename&gt; -options</p> <h2>SYNOPSIS</h2>
<p>Sample script updating or creating 4 user-defined fields of an ODF file and adding new keywords. Existing keywords are preserved. Old user-defined fields names and values are deleted and replaced. The revision number of the document is incremented by 1.</p><p>The keywords must be passed as a comma-separated list through the -keywords option.</p><p>The user-defined fields/options are : -contact -organization -status -diffusion</p><p>Examples:</p><p>odf_set_fields foo.odt -contact "Donald Duck" -organization "Genicorp"</p><p>odf_set_fields foo.odt -status "Complete" -keywords "software, office"</p>

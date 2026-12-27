---
title: "Memoize::AnyDBM_File(3)"
name: "memoize-anydbm_file"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memoize-anydbm_file/"
description: "Memoize::AnyDBM_File – glue to provide EXISTS for AnyDBM_File for Storable use"
---

<p>Memoize::AnyDBM_File – glue to provide EXISTS for AnyDBM_File for Storable use</p> <h2>DESCRIPTION</h2>
<p>This class does the same thing as AnyDBM_File, except that instead of NDBM_File itself it loads Memoize::NDBM_File if NDBM_File lacks EXISTS support.</p>
<p>Code which requires perl 5.37.3 or newer should simply use AnyBDM_File directly.</p>

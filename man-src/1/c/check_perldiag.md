---
title: "check_perldiag(1)"
name: "check_perldiag"
section: "1"
letter: "c"
url: "/docs/linux/man/1-check_perldiag/"
description: "check_perldiag – check a localized version of perldiag for consistency"
---

<p>check_perldiag – check a localized version of perldiag for consistency</p> <h2>SYNOPSIS</h2>
<p>From the command line:</p><pre><code>        check_perldiag POD2::FR::perldiag</code></pre><h2>DESCRIPTION</h2>
<p>This script compares a translated version of perldiag with the default perldiag installed with perl. It compares each error message in the two files and tells you if they do not match. A warning is issued if the two files contain a different number of error messages defined.</p>

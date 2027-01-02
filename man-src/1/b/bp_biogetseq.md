---
title: "bp_biogetseq(1)"
name: "bp_biogetseq"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp_biogetseq/"
description: "bp_biogetseq – sequence retrieval using OBDA registry"
---

<p>bp_biogetseq – sequence retrieval using OBDA registry</p> <h2>DESCRIPTION</h2>
<p>This script retrieves sequences from the source defined by users registry setup. The current alternatives are from a local indexed file, sql database or over the web.</p> <h2>USAGE</h2>
<pre>  Usage: bp_biogetseq --dbname embl --format embl
                   --namespace acc id [ ids... ]
         * dbname defaults to embl
         * format defaults to embl
         * namespace defaults to 'acc' ['id', 'acc', 'version']
         * unnamed arguments are ids in the given namespace
</pre>

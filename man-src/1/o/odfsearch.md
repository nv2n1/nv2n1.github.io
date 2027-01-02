---
title: "odfsearch(1)"
name: "odfsearch"
section: "1"
letter: "o"
url: "/docs/linux/man/1-odfsearch/"
description: "odfsearch – Text selection and copy from one document to another using callback"
---

<p>odfsearch – Text selection and copy from one document to another using callback</p> <h2>SYNOPSIS</h2>
<p>This sample script extracts the content of every text element (paragraph, header, list item) in a source document matching a given pattern (string or regex), and appends it as a new paragraph to a target document. The target document must exist.</p><p>The target document must exist (it can be an empty document or a template).</p><p>usage : odfsearch target_file source_file "search_string"</p>

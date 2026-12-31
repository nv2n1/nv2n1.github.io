---
title: "qtranslate_matrix_f(3)"
name: "qtranslate_matrix_f"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qtranslate_matrix_f/"
description: "qtranslate_matrix, qtranslate_matrix_f – Optimised routine for translating an already generated matrix. Allegro game programming library."
---

<p>qtranslate_matrix, qtranslate_matrix_f – Optimised routine for translating an already generated matrix. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void qtranslate_matrix(MATRIX *m, fixed x, fixed y, fixed z);
void qtranslate_matrix_f(MATRIX_f *m, float x, float y, float z);</code></pre><h2>DESCRIPTION</h2>
<p>Optimised routine for translating an already generated matrix: this simply adds in the translation offset, so there is no need to build two temporary matrices and then multiply them together.</p>
 <h2>SEE ALSO</h2>
<p><b>get_translation_matrix</b>(3alleg4)</p>

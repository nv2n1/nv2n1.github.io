---
title: "libpuzzle(3)"
name: "libpuzzle"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libpuzzle/"
description: "libpuzzle – compute comparable signatures of bitmap images."
---

<p><code>puzzle_init_cvec</code>, <code>puzzle_init_dvec</code>, <code>puzzle_fill_dvec_from_file</code>, <code>puzzle_fill_cvec_from_file</code>, <code>puzzle_fill_cvec_from_dvec</code>, <code>puzzle_free_cvec</code>, <code>puzzle_free_dvec</code>, <code>puzzle_init_compressed_cvec</code>, <code>puzzle_free_compressed_cvec</code>, <code>puzzle_compress_cvec</code>, <code>puzzle_uncompress_cvec</code>, <code>puzzle_vector_normalized_distance</code> – compute comparable signatures of bitmap images.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;puzzle.h&gt;
int
puzzle_init_context(PuzzleContext *context);
int
puzzle_free_context(PuzzleContext *context);
int
puzzle_init_cvec(PuzzleContext *context, PuzzleCvec *cvec);
int
puzzle_init_dvec(PuzzleContext *context, PuzzleDvec *cvec);
void
puzzle_fill_dvec_from_file(PuzzleContext *context, PuzzleDvec * dvec, const char *file);
void
puzzle_fill_cvec_from_file(PuzzleContext *context, PuzzleCvec * cvec, const char *file);
void
puzzle_fill_cvec_from_dvec(PuzzleContext *context, PuzzleCvec * cvec, const PuzzleDvec *dvec);
void
puzzle_free_cvec(PuzzleContext *context, PuzzleCvec *cvec);
void
puzzle_free_dvec(PuzzleContext *context, PuzzleDvec *cvec);
void
puzzle_init_compressed_cvec(PuzzleContext *context, PuzzleCompressedCvec * compressed_cvec);
void
puzzle_free_compressed_cvec(PuzzleContext *context, PuzzleCompressedCvec * compressed_cvec);
int
puzzle_compress_cvec(PuzzleContext *context, PuzzleCompressedCvec * compressed_cvec, const PuzzleCvec * cvec);
int
puzzle_uncompress_cvec(PuzzleContext *context, PuzzleCompressedCvec * compressed_cvec, PuzzleCvec * const cvec);</code></pre><p>double puzzle_vector_normalized_distance(PuzzleContext *context, const PuzzleCvec * cvec1, const PuzzleCvec * cvec2);, const int fix_for_texts</p><h2>DESCRIPTION</h2>
<p>The Puzzle library computes a signature out of a bitmap picture. Signatures are comparable and similar pictures have similar signatures.</p>
<p>After a picture has been loaded and uncompressed, featureless parts of the image are skipped (autocrop), unless that step has been explicitely disabled, see puzzle_set(3)</p> <h2>LIBPUZZLE CONTEXT</h2>
<p>Every public function requires a <var>PuzzleContext</var> object, that stores every required tunables.</p>
<p>Any application using libpuzzle should initialize a <var>PuzzleContext</var> object with <code>puzzle_init_context</code>() and free it after use with <code>puzzle_free_context</code>() PuzzleContext context;</p>
<p>puzzle_init_context(&amp;context); <br/> ... puzzle_free_context(&amp;context);</p> <h2>DVEC AND CVEC VECTORS</h2>
<p>The next step is to divide the cropped image into a grid and to compute the average intensity of soft‐edged pixels in every block. The result is a <var>PuzzleDvec</var> object.</p>
<p><var>PuzzleDvec</var> objects should be initialized before use, with <code>puzzle_init_dvec</code>() and freed after use with <code>puzzle_free_dvec</code>()</p>
<p>The <var>PuzzleDvec</var> structure has two important fields: <var>vec</var> is the pointer to the first element of the array containing the average intensities, and <var>sizeof_compressed_vec</var> is the number of elements.</p>
<p><var>PuzzleDvec</var> objects are not comparable, so what you usually want is to transform these objects into <var>PuzzleCvec</var> objects.</p>
<p>A <var>PuzzleCvec</var> object is a vector with relationships between adjacent blocks from a <var>PuzzleDvec</var> object.</p>
<p>The <code>puzzle_fill_cvec_from_dvec</code>() fills a <var>PuzzleCvec</var> object from a <var>PuzzleDvec</var> object.</p>
<p>But just like the other structure, <var>PuzzleCvec</var> objects must be initialized and freed with <code>puzzle_init_cvec</code>() and <code>puzzle_free_cvec</code>()</p>
<p><var>PuzzleCvec</var> objects have a vector whoose first element is in the <var>vec</var> field, and the number of elements is in the <var>sizeof_vec</var> field</p> <h2>LOADING PICTURES</h2>
<p><var>PuzzleDvec</var> and <var>PuzzleCvec</var> objects can be computed from a bitmap picture file, with <code>puzzle_fill_dvec_from_file</code>() and <code>puzzle_fill_cvec_from_file</code>()</p>
<p><i>GIF</i> , <i>PNG</i> and <i>JPEG</i> files formats are currently supported and automatically recognized.</p>
<p>Here's a simple example that creates a <var>PuzzleCvec</var> objects out of a file. PuzzleContext context; PuzzleCvec cvec;</p>
<p>puzzle_init_context(&amp;context); puzzle_init_cvec(&amp;context, &amp;cvec); puzzle_fill_cvec_from_file(&amp;context, &amp;cvec, &quot;test-picture.jpg&quot;); <br/> ... puzzle_free_cvec(&amp;context, &amp;cvec); puzzle_free_context(&amp;context);</p> <h2>COMPARING VECTORS</h2>
<p>In order to check whether two pictures are similar, you need to compare their <var>PuzzleCvec</var> signatures, using <code>puzzle_vector_normalized_distance</code>()</p>
<p>That function returns a distance, between 0.0 and 1.0. The lesser, the nearer.</p>
<p>Tests on common pictures show that a normalized distance of 0.6 (also defined as <var>PUZZLE_CVEC_SIMILARITY_THRESHOLD</var> ) means that both pictures are visually similar.</p>
<p>If that threshold is not right for your set of pictures, you can experiment with <var>PUZZLE_CVEC_SIMILARITY_HIGH_THRESHOLD</var> , <var>PUZZLE_CVEC_SIMILARITY_LOW_THRESHOLD</var> and <var>PUZZLE_CVEC_SIMILARITY_LOWER_THRESHOLD</var> or with your own value.</p>
<p>If the <var>fix_for_texts</var> of <code>puzzle_vector_normalized_distance</code>() is <i>1</i> , a fix is applied to the computation in order to deal with bitmap pictures that contain text. That fix is recommended, as it allows using the same threshold for that kind of picture as for generic pictures.</p>
<p>If <var>fix_for_texts</var> is <i>0</i> , that special way of computing the normalized distance is disabled. PuzzleContext context; PuzzleCvec cvec1, cvec2; double d;</p>
<p>puzzle_init_context(&amp;context); puzzle_init_cvec(&amp;context, &amp;cvec1); puzzle_init_cvec(&amp;context, &amp;cvec2); puzzle_fill_cvec_from_file(&amp;context, &amp;cvec1, &quot;test-picture-1.jpg&quot;); puzzle_fill_cvec_from_file(&amp;context, &amp;cvec2, &quot;test-picture-2.jpg&quot;); d = puzzle_vector_normalized_distance(&amp;context, &amp;cvec1, &amp;cvec2, 1); if (d &lt; PUZZLE_CVEC_SIMILARITY_THRESHOLD) { <br/> puts(&quot;Pictures are similar&quot;); } puzzle_free_cvec(&amp;context, &amp;cvec2); puzzle_free_cvec(&amp;context, &amp;cvec1); puzzle_free_context(&amp;context);</p> <h2>CVEC COMPRESSION</h2>
<p>In order to reduce storage needs, <var>PuzzleCvec</var> objects can be compressed to 1/3 of their original size.</p>
<p><var>PuzzleCompressedCvec</var> structures hold the compressed data. Before and after use, these structures have to be passed to <code>puzzle_init_compressed_cvec</code>() and <code>puzzle_free_compressed_cvec</code>()</p>
<p><code>puzzle_compress_cvec</code>() compresses a <var>PuzzleCvec</var> object into a <var>PuzzleCompressedCvec</var> object.</p>
<p>And <code>puzzle_uncompress_cvec</code>() uncompresses a <var>PuzzleCompressedCvec</var> object into a <var>PuzzleCvec</var> object. PuzzleContext context; PuzzleCvec cvec; PuzzleCompressedCvec c_cvec; <br/> ... puzzle_init_compressed_cvec(&amp;context, &amp;c_cvec); puzzle_compress_cvec(&amp;context, &amp;c_cvec, &amp;cvec); <br/> ... puzzle_free_compressed_cvec(&amp;context, &amp;c_cvec); The <var>PuzzleCompressedCvec</var> structure has two important fields: <var>vec</var> that is a pointer to the first element of the compressed data, and <var>sizeof_compressed_vec</var> that contains the number of elements.</p> <h2>RETURN VALUE</h2>
<p>Functions return <i>0</i> on success, and <i>-1</i> if something went wrong.</p> <h2>AUTHORS</h2>
<p>Frank DENIS libpuzzle at pureftpd dot org</p> <h2>ACKNOWLEDGMENTS</h2>
<p>Xerox Research Center H. CHI WONG Marschall BERN David GOLDBERG Sameh SCHAFIK</p> <h2>SEE ALSO</h2>
<p>puzzle_set(3) puzzle-diff(8)</p>

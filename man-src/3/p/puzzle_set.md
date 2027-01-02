---
title: "puzzle_set(3)"
name: "puzzle_set"
section: "3"
letter: "p"
url: "/docs/linux/man/3-puzzle_set/"
description: "puzzle_set – set tunables for libpuzzle functions."
---

<p><code>puzzle_set_max_width</code>, <code>puzzle_set_max_height</code>, <code>puzzle_set_lambdas</code>, <code>puzzle_set_p_ratio</code>, <code>puzzle_set_noise_cutoff</code>, <code>puzzle_set_contrast_barrier_for_cropping</code>, <code>puzzle_set_max_cropping_ratio</code>, <code>puzzle_set_autocrop</code> – set tunables for libpuzzle functions.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;puzzle.h&gt;
int
puzzle_set_max_width(PuzzleContext *context, unsigned int width);
int
puzzle_set_max_height(PuzzleContext *context, unsigned int height);
int
puzzle_set_lambdas(PuzzleContext *context, unsigned int lambdas);
int
puzzle_set_p_ratio(PuzzleContext *context, double p_ratio);
int
puzzle_set_noise_cutoff(PuzzleContext *context, double noise_cutoff);
int
puzzle_set_contrast_barrier_for_cropping(PuzzleContext *context, double barrier);
int
puzzle_set_max_cropping_ratio(PuzzleContext *context, double ratio);
int
puzzle_set_autocrop(PuzzleContext *context, int enable);</code></pre><h2>DESCRIPTION</h2>
<p>While default values have been chosen to be ok for most people, the <code>puzzle_set_*</code>() functions are knobs to fit the algorithm to your set of data and to your applications.</p> <h2>LAMBDAS</h2>
<p>By default, pictures are divided in 9 x 9 blocks.</p>
<p><i>9</i> is the <i>lambdas</i> value, and it can be changed with <code>puzzle_set_lambdas</code>()</p>
<p>For large databases, for complex images, for images with a lot of text or for sets of near‐similar images, it might be better to raise that value to <i>11</i> or even <i>13</i></p>
<p>However, raising that value obviously means that vectors will require more storage space.</p>
<p>The <i>lambdas</i> value should remain the same in order to get comparable vectors. So if you pick <i>11</i> (for instance), you should always use that value for all pictures you will compute a digest for. <code>puzzle_set_p_ratio</code>()</p>
<p>The average intensity of each block is based upon a small centered zone.</p>
<p>The &quot;p ratio&quot; determines the size of that zone. The default is 2.0, and that ratio mimics the behavior that is described in the reference algorithm.</p>
<p>For very specific cases (complex images) or if you get too many false positives, as an alternative to increasing lambdas, you can try to lower that value, for instance to 1.5.</p>
<p>The lowest acceptable value is 1.0.</p> <h2>MAXIMUM SIZES</h2>
<p>In order to avoid CPU starvation, pictures won't be processed if their width or height is larger than 3000 pixels.</p>
<p>These limits are rather large, but if you ever need to change them, the <code>puzzle_set_max_width</code>() and <code>puzzle_set_max_height</code>() are available.</p> <h2>NOISE CUTOFF</h2>
<p>The noise cutoff defaults to 2. If you raise that value, more zones with little difference of intensity will be considered as similar.</p>
<p>Unless you have very specialized sets of pictures, you probably don't want to change this.</p> <h2>AUTOCROP</h2>
<p>By default, featureless borders of the original image are ignored. The size of each border depends on the sum of absolute values of differences between adjacent pixels, relative to the total sum.</p>
<p>That feature can be disabled with <code>puzzle_set_autocrop</code>(<var>0</var>) Any other value will enable it.</p>
<p><code>puzzle_set_contrast_barrier_for_cropping</code>() changes the tolerance. The default value is 5. Less shaves less, more shaves more.</p>
<p><code>puzzle_set_max_cropping_ratio</code>() This is a safe‐guard against unwanted excessive auto‐cropping.</p>
<p>The default (0.25) means that no more than 25% of the total width (or height) will ever be shaved.</p> <h2>RETURN VALUE</h2>
<p>Functions return <i>0</i> on success, and <i>-1</i> if something went wrong.</p> <h2>SEE ALSO</h2>
<p>libpuzzle(3) puzzle-diff(8)</p>

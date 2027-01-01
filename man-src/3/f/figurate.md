---
title: "figurate(3)"
name: "figurate"
section: "3"
letter: "f"
url: "/docs/linux/man/3-figurate/"
description: "math::figurate – Evaluate figurate numbers"
---

<p>math::figurate – Evaluate figurate numbers</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6 9</p><p>package require math::figurate 1.0</p><p>::math::figurate::sum_sequence n</p><p>::math::figurate::sum_squares n</p><p>::math::figurate::sum_cubes n</p><p>::math::figurate::sum_4th_power n</p><p>::math::figurate::sum_5th_power n</p><p>::math::figurate::sum_6th_power n</p><p>::math::figurate::sum_7th_power n</p><p>::math::figurate::sum_8th_power n</p><p>::math::figurate::sum_9th_power n</p><p>::math::figurate::sum_10th_power n</p><p>::math::figurate::sum_sequence_odd n</p><p>::math::figurate::sum_squares_odd n</p><p>::math::figurate::sum_cubes_odd n</p><p>::math::figurate::sum_4th_power_odd n</p><p>::math::figurate::sum_5th_power_odd n</p><p>::math::figurate::sum_6th_power_odd n</p><p>::math::figurate::sum_7th_power_odd n</p><p>::math::figurate::sum_8th_power_odd n</p><p>::math::figurate::sum_9th_power_odd n</p><p>::math::figurate::sum_10th_power_odd n</p><p>::math::figurate::oblong n</p><p>::math::figurate::pronic n</p><p>::math::figurate::triangular n</p><p>::math::figurate::square n</p><p>::math::figurate::cubic n</p><p>::math::figurate::biquadratic n</p><p>::math::figurate::centeredTriangular n</p><p>::math::figurate::centeredSquare n</p><p>::math::figurate::centeredPentagonal n</p><p>::math::figurate::centeredHexagonal n</p><p>::math::figurate::centeredCube n</p><p>::math::figurate::decagonal n</p><p>::math::figurate::heptagonal n</p><p>::math::figurate::hexagonal n</p><p>::math::figurate::octagonal n</p><p>::math::figurate::octahedral n</p><p>::math::figurate::pentagonal n</p><p>::math::figurate::squarePyramidral n</p><p>::math::figurate::tetrahedral n</p><p>::math::figurate::pentatope n</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Sums of numbers that follow a particular pattern are called figurate numbers. A simple example is the sum of integers 1, 2, ... up to n. You can arrange 1, 1+2=3, 1+2+3=6, ... objects in a triangle, hence the name triangular numbers:</p> <pre>       *
       *  *
       *  *  *
       *  *  *  *
       ...
</pre><p>The <b>math::figurate</b> package consists of a collection of procedures to evaluate a wide variety of figurate numbers. While all formulae are straightforward, the details are sometimes puzzling. <i>Note:</i> The procedures consider arguments lower than zero as to mean &quot;no objects to be counted&quot; and therefore return 0.</p><h2>PROCEDURES</h2>
<p>The procedures can be arranged in a few categories: sums of integers raised to a particular power, sums of odd integers and general figurate numbers, for instance the pentagonal numbers.</p>
<dl> 
<dt><b>::math::figurate::sum_sequence</b> <i>n</i></dt> 
<dd>Return the sum of integers 1, 2, ..., n.</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Highest integer in the sum</dd>
</dl> 
<dl> 
<dt><b>::math::figurate::sum_squares</b> <i>n</i></dt> 
<dd>Return the sum of squares 1**2, 2**2, ..., n**2.</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Highest base integer in the sum</dd>
</dl> 
<dl> 
<dt><b>::math::figurate::sum_cubes</b> <i>n</i></dt> 
<dd>Return the sum of cubes 1**3, 2**3, ..., n**3.</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Highest base integer in the sum</dd>
</dl> 
<dl> 
<dt><b>::math::figurate::sum_4th_power</b> <i>n</i></dt> 
<dd>Return the sum of 4th powers 1**4, 2**4, ..., n**4.</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Highest base integer in the sum</dd>
</dl> 
<dl> 
<dt><b>::math::figurate::sum_5th_power</b> <i>n</i></dt> 
<dd>Return the sum of 5th powers 1**5, 2**5, ..., n**5.</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Highest base integer in the sum</dd>
</dl> 
<dl> 
<dt><b>::math::figurate::sum_6th_power</b> <i>n</i></dt> 
<dd>Return the sum of 6th powers 1**6, 2**6, ..., n**6.</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Highest base integer in the sum</dd>
</dl> 
<dl> 
<dt><b>::math::figurate::sum_7th_power</b> <i>n</i></dt> 
<dd>Return the sum of 7th powers 1**7, 2**7, ..., n**7.</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Highest base integer in the sum</dd>
</dl> <dl> 
<dt><b>::math::figurate::sum_8th_power</b> <i>n</i></dt> 
<dd>Return the sum of 8th powers 1**8, 2**8, ..., n**8.</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Highest base integer in the sum</dd>
</dl> 
<dl> 
<dt><b>::math::figurate::sum_9th_power</b> <i>n</i></dt> 
<dd>Return the sum of 9th powers 1**9, 2**9, ..., n**9.</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Highest base integer in the sum</dd>
</dl> 
<dl> 
<dt><b>::math::figurate::sum_10th_power</b> <i>n</i></dt> 
<dd>Return the sum of 10th powers 1**10, 2**10, ..., n**10.</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Highest base integer in the sum</dd>
</dl> 
<dl> 
<dt><b>::math::figurate::sum_sequence_odd</b> <i>n</i></dt> 
<dd>Return the sum of odd integers 1, 3, ..., 2n-1</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Highest integer in the sum</dd>
</dl> 
<dl> 
<dt><b>::math::figurate::sum_squares_odd</b> <i>n</i></dt> 
<dd>Return the sum of odd squares 1**2, 3**2, ..., (2n-1)**2.</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Highest base integer in the sum</dd>
</dl> 
<dl> 
<dt><b>::math::figurate::sum_cubes_odd</b> <i>n</i></dt> 
<dd>Return the sum of odd cubes 1**3, 3**3, ..., (2n-1)**3.</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Highest base integer in the sum</dd>
</dl> 
<dl> 
<dt><b>::math::figurate::sum_4th_power_odd</b> <i>n</i></dt> 
<dd>Return the sum of odd 4th powers 1**4, 2**4, ..., (2n-1)**4.</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Highest base integer in the sum</dd>
</dl> 
<dl> 
<dt><b>::math::figurate::sum_5th_power_odd</b> <i>n</i></dt> 
<dd>Return the sum of odd 5th powers 1**5, 2**5, ..., (2n-1)**5.</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Highest base integer in the sum</dd>
</dl> 
<dl> 
<dt><b>::math::figurate::sum_6th_power_odd</b> <i>n</i></dt> 
<dd>Return the sum of odd 6th powers 1**6, 2**6, ..., (2n-1)**6.</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Highest base integer in the sum</dd>
</dl> 
<dl> 
<dt><b>::math::figurate::sum_7th_power_odd</b> <i>n</i></dt> 
<dd>Return the sum of odd 7th powers 1**7, 2**7, ..., (2n-1)**7.</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Highest base integer in the sum</dd>
</dl> <dl> 
<dt><b>::math::figurate::sum_8th_power_odd</b> <i>n</i></dt> 
<dd>Return the sum of odd 8th powers 1**8, 2**8, ..., (2n-1)**8.</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Highest base integer in the sum</dd>
</dl> 
<dl> 
<dt><b>::math::figurate::sum_9th_power_odd</b> <i>n</i></dt> 
<dd>Return the sum of odd 9th powers 1**9, 2**9, ..., (2n-1)**9.</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Highest base integer in the sum</dd>
</dl> 
<dl> 
<dt><b>::math::figurate::sum_10th_power_odd</b> <i>n</i></dt> 
<dd>Return the sum of odd 10th powers 1**10, 2**10, ..., (2n-1)**10.</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Highest base integer in the sum</dd>
</dl> 
<dl> 
<dt><b>::math::figurate::oblong</b> <i>n</i></dt> 
<dd>Return the nth oblong number (twice the nth triangular number)</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Required index</dd>
</dl> 
<dl> 
<dt><b>::math::figurate::pronic</b> <i>n</i></dt> 
<dd>Return the nth pronic number (synonym for oblong)</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Required index</dd>
</dl> 
<dl> 
<dt><b>::math::figurate::triangular</b> <i>n</i></dt> 
<dd>Return the nth triangular number</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Required index</dd>
</dl> 
<dl> 
<dt><b>::math::figurate::square</b> <i>n</i></dt> 
<dd>Return the nth square number</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Required index</dd>
</dl> 
<dl> 
<dt><b>::math::figurate::cubic</b> <i>n</i></dt> 
<dd>Return the nth cubic number</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Required index</dd>
</dl> 
<dl> 
<dt><b>::math::figurate::biquadratic</b> <i>n</i></dt> 
<dd>Return the nth biquaratic number (i.e. n**4)</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Required index</dd>
</dl> 
<dl> 
<dt><b>::math::figurate::centeredTriangular</b> <i>n</i></dt> 
<dd>Return the nth centered triangular number (items arranged in concentric squares)</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Required index</dd>
</dl> 
<dl> 
<dt><b>::math::figurate::centeredSquare</b> <i>n</i></dt> 
<dd>Return the nth centered square number (items arranged in concentric squares)</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Required index</dd>
</dl> 
<dl> 
<dt><b>::math::figurate::centeredPentagonal</b> <i>n</i></dt> 
<dd>Return the nth centered pentagonal number (items arranged in concentric pentagons)</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Required index</dd>
</dl> 
<dl> 
<dt><b>::math::figurate::centeredHexagonal</b> <i>n</i></dt> 
<dd>Return the nth centered hexagonal number (items arranged in concentric hexagons)</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Required index</dd>
</dl> 
<dl> 
<dt><b>::math::figurate::centeredCube</b> <i>n</i></dt> 
<dd>Return the nth centered cube number (items arranged in concentric cubes)</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Required index</dd>
</dl> 
<dl> 
<dt><b>::math::figurate::decagonal</b> <i>n</i></dt> 
<dd>Return the nth decagonal number (items arranged in decagons with one common vertex)</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Required index</dd>
</dl> 
<dl> 
<dt><b>::math::figurate::heptagonal</b> <i>n</i></dt> 
<dd>Return the nth heptagonal number (items arranged in heptagons with one common vertex)</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Required index</dd>
</dl> 
<dl> 
<dt><b>::math::figurate::hexagonal</b> <i>n</i></dt> 
<dd>Return the nth hexagonal number (items arranged in hexagons with one common vertex)</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Required index</dd>
</dl> 
<dl> 
<dt><b>::math::figurate::octagonal</b> <i>n</i></dt> 
<dd>Return the nth octagonal number (items arranged in octagons with one common vertex)</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Required index</dd>
</dl> 
<dl> 
<dt><b>::math::figurate::octahedral</b> <i>n</i></dt> 
<dd>Return the nth octahedral number (items arranged in octahedrons with a common centre)</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Required index</dd>
</dl> 
<dl> 
<dt><b>::math::figurate::pentagonal</b> <i>n</i></dt> 
<dd>Return the nth pentagonal number (items arranged in pentagons with one common vertex)</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Required index</dd>
</dl> 
<dl> 
<dt><b>::math::figurate::squarePyramidral</b> <i>n</i></dt> 
<dd>Return the nth square pyramidral number (items arranged in a square pyramid)</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Required index</dd>
</dl> 
<dl> 
<dt><b>::math::figurate::tetrahedral</b> <i>n</i></dt> 
<dd>Return the nth tetrahedral number (items arranged in a triangular pyramid)</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Required index</dd>
</dl> 
<dl> 
<dt><b>::math::figurate::pentatope</b> <i>n</i></dt> 
<dd>Return the nth pentatope number (items arranged in the four-dimensional analogue of a triangular pyramid)</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Required index</dd>
</dl>  <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>math :: figurate</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>figurate numbers, mathematics</p> <h2>CATEGORY</h2>
<p>Mathematics</p>

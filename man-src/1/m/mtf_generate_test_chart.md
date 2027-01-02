---
title: "mtf_generate_test_chart(1)"
name: "mtf_generate_test_chart"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mtf_generate_test_chart/"
description: "mtf_generate_test_chart – generate test charts for evaluating lens sharpness"
---

<p>mtf_generate_test_chart – generate test charts for evaluating lens sharpness</p> <h2>SYNOPSIS</h2>
<pre><code>mtf_generate_test_chart [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>mtf_generate_test_chart</b> generates scalable vector graphics (SVG) files containing test charts for evaluating digital camera lens performance (sharpness) as well as autofocus accuracy / fine-tuning. <b>mtf_generate_test_chart</b> should be used to generate suitable test charts for use with the <b>mtf_mapper</b> tool.</p> <h2>OPTIONS</h2>
<p><b>-o</b> <i>filename</i></p>
<p>Specify output file name (default is <i>chart.svg</i>).</p>
<p><b>-s</b> <i>a4|A4|a3|A3|a2|A2|a1|A1|a0|A0</i></p>
<p>Specify page size of the chart.</p>
<p><b>-t</b> <i>perspective|grid|halfgrid|thirdgrid|lensgrid|mfperspective|focus</i></p>
<p>Specify chart type. The <i>perspective</i> chart is for evaluating autofocus behaviour, and is intended to be photographed at an angle, typically 45 degrees.</p><p>The <i>lensgrid</i> chart is intended to evaluate lens sharpness across the focal plane, and should be photographed perpendiculary. This chart type is suitable for many <b>mtf_mapper</b> output options, including <b>-a</b>, <b>-s</b>, <b>-q</b>, and <b>--lensprofile</b>. The circular fiducial markers also allow this chart type to be used for iteratively adjusting the chart orientation (to position it perpendicular to the camera’s optical axis) using <b>mtf_mapper</b>'s <b>--chart-orientation</b> output mode.</p>
<p>The <i>grid</i> chart is similar to the <i>lensgrid</i> chart, but it is an older design, and it is strongly recommended that you use the <i>lensgrid</i> chart instead. Similar grid-style charts, but with fewer target rectangles, can be generated using the <i>halfgrid</i> and <i>thirdgrid</i> types.</p>
<p>The <i>focus</i> chart is a single-purpose chart type designed to measure the position (distance) of peak focus. This chart must be photographed at an angle (45 degrees recommended), and requires manual focusing. The <b>--focus</b> output option of <b>mtf_mapper</b> is specifically intended for this chart type.</p>
<p>The <i>mfperspective</i> chart is another special chart type designed to visualize the intersection of the &quot;<i>plane of best focus</i>&quot; and the test chart, which should be tilted at around 45 degrees. The <b>--mfprofile</b> output option of <b>mtf_mapper</b> is specifically intended for this chart type.</p> <p><b>-d</b> <i>distance</i></p>
<p>Specify the desired viewing distance from the chart for perspective mode. Distance is in mm, measured from the reference edge on the chart, to the camera focal plane.</p>
<p><b>-h</b></p>
<p>Displays usage information.</p> <h2>AUTHOR</h2>
<p><b>Frans van den Bergh</b> &lt;fvdbergh@gmail.com&gt;</p>
<p>Author.</p>

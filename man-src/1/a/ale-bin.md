---
title: "ale-bin(1)"
name: "ale-bin"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ale-bin/"
description: "ale – a synthetic capture engine and renderer"
---

<p>ale – a synthetic capture engine and renderer</p> <h2>SYNOPSIS</h2>
<p>ale [OPTIONS] original-frame [supplemental-frames ...] output-file</p><p>ale [HELP OPTIONS]</p><p>ale --version</p><h2>DESCRIPTION</h2>
<p><b>ALE</b> is a free software synthetic capture engine and renderer accepting, as input, a sequence of image frames, and producing, as output, rendered images, registration data, and 3D models (currently experimental).</p>
 <h2>EXAMPLES</h2>
<p><b>ale --hu</b></p>
<p>Print the help page on program usage.</p>
<p><b>ale 001.ppm 002.ppm 003.ppm out.ppm</b></p>
<p>Render output file <b>out.ppm</b> from inputs <b>001.ppm</b>, <b>002.ppm</b>, and <b>003.ppm</b>.</p>
<p><b>ale --scale 2 001.ppm 002.ppm 003.ppm out.png</b></p>
<p>Render output file <b>out.png</b> at 2x scale.</p>
<p><b>ale --perturb-upper=0 --trans-load=a.t --projective frame*.png out.png</b></p>
<p>Render output file <b>out.png</b> from inputs <b>frame*.png</b>, using projective transformations as described in the file <b>a.t</b>.</p>
<p><b>ale --3dv 0 out.png --projective frame*.png null:</b></p>
<p>Render output file <b>out.png</b> from inputs <b>frame*.png</b>, using a 3D scene model to determine transformations.</p>
<p><b>ale --visp last:sinc*lanc:6 sf:0 out/ .jpg in/*.jpg null:</b></p>
<p>Render a video stream from files <b>in/*.jpg</b> to the directory <b>out/</b>, stabilizing to the first frame, with a lanczos-windowed sinc filter.</p> <h2>USAGE</h2>
<p><b>ale</b> is a wrapper script that calls the executable <b>ale-bin</b> after extracting exposure EXIF information from image files (when the <b>exiftool</b> utility is available) and converting from raw formats (when the <b>dcraw</b> utility is available).</p>
<p>When <b>ale-bin</b> has been linked with ImageMagick, input and output files may be of any kind supported by ImageMagick. Otherwise, only PPM files can be read and written by <b>ale-bin</b>.</p>
 <h2>OPTIONS</h2>
<p><i>OPTIONS</i> are summarized via built-in help pages (see <b>HELP OPTIONS</b> below). More detailed manuals describing options and internal algorithms are available for certain versions of ALE. See <b>SEE ALSO</b> below for more details on other manuals.</p>
 <h2>HELP OPTIONS</h2>
<p>A listing of available help options can be obtained by invoking <b>ale --hu</b>.</p>
 <h2>ENVIRONMENT</h2>
<p>The wrapper script <b>ale</b> recognizes the following environment variables:</p>
<p><b>ALE_BIN</b></p>
<p>ALE executable to use.</p>
<p><b>DCRAW</b></p>
<p>dcraw raw extraction tool to use.</p>
<p><b>EXIF_UTILITY</b></p>
<p>EXIF extraction utility to use.</p>
<p><b>ALE_COUNT_THREADS</b></p>
<p>Displays statistics on thread counts when set to a non-zero value.</p>
<p><b>PAGER</b></p>
<p>Text pager to use (e.g., for displaying help pages).</p> <h2>SEE ALSO</h2>
<p>More detailed manuals for certain versions of ALE are distributed with source packages, and may also be available from:</p>
<p>http://auricle.dyndns.org/ALE/manuals/</p>

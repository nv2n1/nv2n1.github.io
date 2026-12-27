---
title: "text2image(1)"
name: "text2image"
section: "1"
letter: "t"
url: "/docs/linux/man/1-text2image/"
description: "text2image – generate OCR training pages."
---

<p>text2image – generate OCR training pages.</p> <h2>SYNOPSIS</h2>
<pre><code>text2image --text FILE --outputbase PATH --fonts_dir PATH [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p>text2image(1) generates OCR training pages. Given a text file it outputs an image with a given font and degradation.</p> <h2>OPTIONS</h2>
<p><i>--text FILE</i></p>
<p>File name of text input to use for creating synthetic training data. (type:string default:)</p>
<p><i>--outputbase FILE</i></p>
<p>Basename for output image/box file (type:string default:)</p>
<p><i>--fontconfig_tmpdir PATH</i></p>
<p>Overrides fontconfig default temporary dir (type:string default:/tmp)</p>
<p><i>--fonts_dir PATH</i></p>
<p>If empty it use system default. Otherwise it overrides system default font location (type:string default:)</p>
<p><i>--font FONTNAME</i></p>
<p>Font description name to use (type:string default:Arial)</p>
<p><i>--writing_mode MODE</i></p>
<p>Specify one of the following writing modes. <i>horizontal</i> : Render regular horizontal text. (default) <i>vertical</i> : Render vertical text. Glyph orientation is selected by Pango. <i>vertical-upright</i> : Render vertical text. Glyph orientation is set to be upright. (type:string default:horizontal)</p>
<p><i>--tlog_level INT</i></p>
<p>Minimum logging level for tlog() output (type:int default:0)</p>
<p><i>--max_pages INT</i></p>
<p>Maximum number of pages to output (0=unlimited) (type:int default:0)</p>
<p><i>--degrade_image BOOL</i></p>
<p>Degrade rendered image with speckle noise, dilation/erosion and rotation (type:bool default:true)</p>
<p><i>--rotate_image BOOL</i></p>
<p>Rotate the image in a random way. (type:bool default:true)</p>
<p><i>--strip_unrenderable_words BOOL</i></p>
<p>Remove unrenderable words from source text (type:bool default:true)</p>
<p><i>--ligatures BOOL</i></p>
<p>Rebuild and render ligatures (type:bool default:false)</p>
<p><i>--exposure INT</i></p>
<p>Exposure level in photocopier (type:int default:0)</p>
<p><i>--resolution INT</i></p>
<p>Pixels per inch (type:int default:300)</p>
<p><i>--xsize INT</i></p>
<p>Width of output image (type:int default:3600)</p>
<p><i>--ysize INT</i></p>
<p>Height of output image (type:int default:4800)</p>
<p><i>--margin INT</i></p>
<p>Margin round edges of image (type:int default:100)</p>
<p><i>--ptsize INT</i></p>
<p>Size of printed text (type:int default:12)</p>
<p><i>--leading INT</i></p>
<p>Inter-line space (in pixels) (type:int default:12)</p>
<p><i>--box_padding INT</i></p>
<p>Padding around produced bounding boxes (type:int default:0)</p>
<p><i>--char_spacing DOUBLE</i></p>
<p>Inter-character space in ems (type:double default:0)</p>
<p><i>--underline_start_prob DOUBLE</i></p>
<p>Fraction of words to underline (value in [0,1]) (type:double default:0)</p>
<p><i>--underline_continuation_prob DOUBLE</i></p>
<p>Fraction of words to underline (value in [0,1]) (type:double default:0)</p>
<p><i>--render_ngrams BOOL</i></p>
<p>Put each space-separated entity from the input file into one bounding box. The ngrams in the input file will be randomly permuted before rendering (so that there is sufficient variety of characters on each line). (type:bool default:false)</p>
<p><i>--output_word_boxes BOOL</i></p>
<p>Output word bounding boxes instead of character boxes. This is used for Cube training, and implied by --render_ngrams. (type:bool default:false)</p>
<p><i>--unicharset_file FILE</i></p>
<p>File with characters in the unicharset. If --render_ngrams is true and --unicharset_file is specified, ngrams with characters that are not in unicharset will be omitted (type:string default:)</p>
<p><i>--bidirectional_rotation BOOL</i></p>
<p>Rotate the generated characters both ways. (type:bool default:false)</p>
<p><i>--only_extract_font_properties BOOL</i></p>
<p>Assumes that the input file contains a list of ngrams. Renders each ngram, extracts spacing properties and records them in output_base/[font_name].fontinfo file. (type:bool default:false)</p> <h2>USE THESE FLAGS TO OUTPUT ZERO-PADDED, SQUARE INDIVIDUAL CHARACTER IMAGES</h2>
<p><i>--output_individual_glyph_images BOOL</i></p>
<p>If true also outputs individual character images (type:bool default:false)</p>
<p><i>--glyph_resized_size INT</i></p>
<p>Each glyph is square with this side length in pixels (type:int default:0)</p>
<p><i>--glyph_num_border_pixels_to_pad INT</i></p>
<p>Final_size=glyph_resized_size+2*glyph_num_border_pixels_to_pad (type:int default:0)</p> <h2>USE THESE FLAGS TO FIND FONTS THAT CAN RENDER A GIVEN TEXT</h2>
<p><i>--find_fonts BOOL</i></p>
<p>Search for all fonts that can render the text (type:bool default:false)</p>
<p><i>--render_per_font BOOL</i></p>
<p>If find_fonts==true, render each font to its own image. Image filenames are of the form output_name.font_name.tif (type:bool default:true)</p>
<p><i>--min_coverage DOUBLE</i></p>
<p>If find_fonts==true, the minimum coverage the font has of the characters in the text file to include it, between 0 and 1. (type:double default:1)</p>
<p>Example Usage: ``` text2image --find_fonts \ --fonts_dir /usr/share/fonts \ --text ../langdata/hin/hin.training_text \ --min_coverage .9 \ --render_per_font \ --outputbase ../langdata/hin/hin \ |&amp; grep raw | sed -e <i>s/ :.*/&quot; \\/g</i> | sed -e <i>s/^/ &quot;/</i> &gt;../langdata/hin/fontslist.txt ```</p> <h2>SINGLE OPTIONS</h2>
<p><i>--list_available_fonts BOOL</i></p>
<p>List available fonts and quit. (type:bool default:false)</p> <h2>HISTORY</h2>
<p>text2image(1) was first made available for tesseract 3.03.</p> <h2>RESOURCES</h2>
<p>Main web site: <b>https://github.com/tesseract-ocr</b> Information on training tesseract LSTM: <b>https://tesseract-ocr.github.io/tessdoc/TrainingTesseract-4.00.html</b></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-tesseract/">tesseract</a>(1)</p> <h2>COPYING</h2>
<p>Copyright (C) 2012 Google, Inc. Licensed under the Apache License, Version 2.0</p> <h2>AUTHOR</h2>
<p>The Tesseract OCR engine was written by Ray Smith and his research groups at Hewlett Packard (1985-1995) and Google (2006-2018).</p>
